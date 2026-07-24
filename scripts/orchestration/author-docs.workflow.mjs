export const meta = {
  name: 'author-docs',
  description: 'Fan out documentation authoring across Opus/Sonnet subagents, review correctness-bearing docs adversarially with Opus, and return a manifest for the orchestrator to integrate.',
  whenToUse: 'Run once per documentation wave for the Obsidian Vault Collection. Pass args.repoRoot and args.batch (an array of artifact specs); omit args to use the built-in default batch.',
  phases: [
    { title: 'Author', detail: 'each artifact drafted by its routed model (Opus or Sonnet)' },
    { title: 'Review', detail: 'correctness-bearing docs reviewed adversarially by Opus' },
  ],
}

// The orchestration harness for this repository. It encodes the model-routing
// policy from docs/agentic/operating-model.md: reasoning-heavy or correctness-
// bearing artifacts route to Opus; structured/templatable ones route to Sonnet;
// correctness-bearing artifacts additionally get an Opus adversarial review.
//
// Fable (the main loop) owns integration: it verifies the written files, checks
// cross-document consistency, and commits. This script does not commit.

const STANDING = [
  'Terminology: "testing vaults", never "fixtures".',
  'No em dashes or en dashes; use " - ", commas, or restructured sentences.',
  'Cite Obsidian correctness claims to official docs or the project verified-facts table; mark anything unverified.',
  'Write the file with the Write tool at the absolute path given, then return the manifest.',
].join('\n- ')

const repoRoot = (args && args.repoRoot) || '.'

// Default Wave-1 batch. Override by passing args.batch.
const DEFAULT_BATCH = [
  {
    path: 'CONTRIBUTING.md', model: 'sonnet', review: false,
    role: 'Fast IC', audience: 'contributors',
    purpose: 'How to propose and land a vault or a fix.',
    spec: 'Sections: Ways to contribute; Repo layout pointer (AGENTS.md); Local setup (Python 3.8+, no deps); The contribution flow (fork, branch, change, regenerate if generator touched, run validators, PR); What CI checks (lint, links, answer-key assertion, reproducibility); Review + merge; The golden rules (testing vaults not fixtures, never commit zips, LF endings, keep manifests honest); Licensing (MIT code / CC0 content, DCO-style sign-off optional).',
  },
  {
    path: 'CODE_OF_CONDUCT.md', model: 'sonnet', review: false,
    role: 'Fast IC', audience: 'community',
    purpose: 'Community behavior standard.',
    spec: 'Adapt the Contributor Covenant v2.1 structure (Pledge, Standards, Enforcement Responsibilities, Scope, Enforcement, Guidelines, Attribution). Route reports to GitHub issues and the repository private vulnerability reporting channel; do not use an email address.',
  },
  {
    path: 'SECURITY.md', model: 'sonnet', review: false,
    role: 'Fast IC', audience: 'security reporters',
    purpose: 'How to report a security concern.',
    spec: 'Short. Scope note: this repo ships Markdown vault content and Python/CI scripts, no runtime service. What to report (a malicious script, a supply-chain issue in CI actions, data that should not be public). How to report privately. Supported versions = latest release. No bounty.',
  },
  {
    path: 'docs/guides/using-a-testing-vault.md', model: 'sonnet', review: false,
    role: 'Fast IC', audience: 'plugin developers (how-to)',
    purpose: 'Get a testing vault and use its answer key.',
    spec: 'Diataxis how-to. Steps: pick a tier (scale-20/200/2000/20000 and when to use each); download (release zip) or degit the folder; open as a vault in Obsidian; read manifest.json and what each field means (noteCount, expectedTagCount vs rawRegexTagCount, linkCount, seed, generatorVersion, configHash); assert your plugin against expectedTagCount (Obsidian metadataCache semantics) not the raw regex count. Include the key parser fact: purely numeric tags (#2024) and all-digit hex (#123456) do not register; hex-with-letters (#FF5733) and single chars (#a) do.',
  },
  {
    path: 'docs/guides/for-plugin-developers.md', model: 'sonnet', review: false,
    role: 'Fast IC', audience: 'plugin developers (explanation)',
    purpose: 'Why these vaults exist and how they help test a plugin.',
    spec: 'Diataxis explanation. The problem (no deterministic, answer-keyed test corpus for Obsidian plugins). What the testing family covers today (scale tiers with tag edge cases). The answer-key idea (assert against ground truth). What is coming (link/graph, frontmatter, Bases, Canvas testing vaults). How to request coverage (issue template).',
  },
  {
    path: 'docs/architecture/repository-structure.md', model: 'sonnet', review: true,
    role: 'Fast IC', audience: 'contributors + agents (reference)',
    purpose: 'Reference map of the repository.',
    spec: 'Diataxis reference. Annotated tree of top-level dirs (testing-vaults/, scripts/, docs/, .github/, _local/ [gitignored], LICENSE-CODE, LICENSE-CONTENT, AGENTS.md, CLAUDE.md). For each: what it holds and the rule that governs it. Note the per-vault internal shape (README.md, manifest.json, numbered folders, 09-EdgeCases). State that _local/ is gitignored planning material.',
  },
  {
    path: 'docs/architecture/determinism-and-reproducibility.md', model: 'opus', review: true,
    role: 'Senior IC', audience: 'contributors + agents (explanation)',
    purpose: 'Explain the determinism guarantee and how CI enforces it.',
    spec: 'Diataxis explanation. The generator is the source of truth; vaults are vendored output. Seeding model (base seed 2026, per-tier seed = seed + size). Why LF is pinned via .gitattributes (Windows CRLF would break byte-identical reproducibility between Windows dev and Linux CI). Known determinism hazards to guard: os.walk ordering feeding README most_common ties; dict/sample ordering. How the reproducibility CI gate works (regenerate, diff against committed). The rule: any generator change is followed by regenerate + diff before commit. Cite the generator at scripts/generate_tester_vaults.py.',
  },
  {
    path: 'docs/ci/ci-plan.md', model: 'opus', review: true,
    role: 'Senior IC', audience: 'maintainers + agents (reference/explanation)',
    purpose: 'The CI design: gates, tools, triggers, and rationale.',
    spec: 'Reference the gates from the E-01 implementation plan: markdown lint (docs only, because vault notes deliberately violate rules), local link resolution (docs only), answer-key assertion (scripts/verify_manifests.py recomputes counts and asserts against manifest.json), reproducibility (regenerate and diff), and the release workflow (on tag, build one zip per vault named testing-vaults-<vault>-v<semver>.zip and attach to the Release). State triggers (push/PR for validate; tag for release), that third-party actions are pinned to commit SHAs, and that lint/link run on docs only by design. Note zips are never committed.',
  },
]

const batch = (args && args.batch) || DEFAULT_BATCH

const MANIFEST_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['path', 'summary', 'self_assessment'],
  properties: {
    path: { type: 'string', description: 'repo-relative path written' },
    summary: { type: 'string', description: 'one line on what the doc covers' },
    self_assessment: { type: 'string', description: 'does it meet the definition of done; any gaps' },
    open_questions: { type: 'array', items: { type: 'string' } },
  },
}

const VERDICT_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['verdict', 'findings'],
  properties: {
    verdict: { enum: ['pass', 'revise'] },
    findings: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['severity', 'issue'],
        properties: {
          severity: { enum: ['low', 'medium', 'high'] },
          location: { type: 'string' },
          issue: { type: 'string' },
          fix: { type: 'string' },
        },
      },
    },
  },
}

function authorPrompt(a) {
  const abs = `${repoRoot}/${a.path}`
  return [
    `Role: ${a.role}. Author one documentation file for the Obsidian Vault Collection repository.`,
    ``,
    `Repository facts you may rely on:`,
    `- Public repo hosting Obsidian "testing vaults" (deterministic, answer-keyed) for plugin developers. Current release v0.1.0 ships four scale-tier vaults under testing-vaults/scale-{20,200,2000,20000}.`,
    `- Generator: scripts/generate_tester_vaults.py (deterministic, base seed 2026). manifest.json answer keys are added in the current code phase.`,
    `- Licenses: MIT (LICENSE-CODE) for code; CC0 1.0 (LICENSE-CONTENT) for vault content.`,
    `- Sibling docs already exist: AGENTS.md, CLAUDE.md, docs/agentic/operating-model.md.`,
    ``,
    `Write the file at this absolute path using the Write tool: ${abs}`,
    `Purpose: ${a.purpose}`,
    `Audience: ${a.audience}`,
    `Required content:`,
    a.spec,
    ``,
    `Standing constraints:`,
    `- ${STANDING}`,
    ``,
    `Definition of done: every required section present and non-empty; links to sibling docs use correct relative paths; follows the standing constraints. After writing, return the manifest.`,
  ].join('\n')
}

function reviewPrompt(a) {
  const abs = `${repoRoot}/${a.path}`
  return [
    `Role: Adversarial reviewer. Read the file at ${abs} with the Read tool and try to refute it; do not rubber-stamp.`,
    `Its purpose: ${a.purpose}`,
    `Check for: incorrect or unverifiable Obsidian claims; missing coverage vs the purpose; the word "fixture" (a violation); em/en dashes (a violation); broken relative links; inconsistency with AGENTS.md or docs/agentic/operating-model.md.`,
    `Return {verdict, findings:[{severity, location, issue, fix}]}. Do not edit the file; report only.`,
  ].join('\n')
}

log(`author-docs: ${batch.length} artifacts, repoRoot=${repoRoot}`)

const results = await pipeline(
  batch,
  (a) => agent(authorPrompt(a), {
    label: `author:${a.path}`, phase: 'Author', model: a.model, schema: MANIFEST_SCHEMA,
  }).then((m) => ({ artifact: a, manifest: m })),
  (r) => {
    if (!r || !r.artifact.review) return r
    return agent(reviewPrompt(r.artifact), {
      label: `review:${r.artifact.path}`, phase: 'Review', model: 'opus', schema: VERDICT_SCHEMA,
    }).then((v) => ({ ...r, review: v }))
  },
)

const clean = results.filter(Boolean)
return {
  authored: clean.map((r) => r.manifest && r.manifest.path).filter(Boolean),
  needsRevision: clean
    .filter((r) => r.review && r.review.verdict === 'revise')
    .map((r) => ({ path: r.artifact.path, findings: r.review.findings })),
  manifests: clean.map((r) => r.manifest),
}
