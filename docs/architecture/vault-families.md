# Vault Families

**Document type:** Explanation (Diataxis). This page explains the vault-family taxonomy: what makes each family distinct, why each family is validated differently, and why the two CI lanes cannot be merged into one. For a structural map of where each family lives on disk, see [`docs/architecture/repository-structure.md`](repository-structure.md). For the exact fields in the testing vault answer key, see [`docs/architecture/answer-key-schema.md`](answer-key-schema.md). For how CI enforces the distinction, see [`docs/ci/ci-plan.md`](../ci/ci-plan.md).

**Audience:** contributors, plugin developers, and agents who need to understand why a vault belongs to one family and not another, or why the validation approach for one family cannot be applied to another.

## The three families

The repository ships three vault families.

| Family | Directory | Status | Content source |
|--------|-----------|--------|---------------|
| Testing vaults | `testing-vaults/` | Shipped (v0.1.0) | Generator (`scripts/generate_tester_vaults.py`) |
| Methodology vaults | `methodology-vaults/` | Shipped (v0.2.0) | Hand-authored |
| Role vaults | `role-vaults/` | Shipped (v0.3.0) | Hand-authored |

All vault content, across all families, is licensed CC0 1.0 Universal (`LICENSE-CONTENT`). That applies to notes, folders, and templates in every family, now and in future releases.

## Testing vaults (`testing-vaults/`)

Testing vaults are **machine-generated, deterministic, and answer-keyed**. They exist for a single purpose: to give Obsidian plugin developers a realistic corpus with a verifiable ground truth to assert against.

The v0.1.0 release ships four scale tiers: `scale-20`, `scale-200`, `scale-2000`, and `scale-20000`. Every vault is produced by `scripts/generate_tester_vaults.py` from a fixed seed (the base seed 2026 plus each tier's note-count target), so the output is byte-identical across environments and reruns. Line endings are pinned to LF by `.gitattributes` to protect that byte identity across platforms.

### The answer-key moat

Each testing vault carries a `manifest.json` at its root. The manifest is the answer key: a set of fields a plugin developer can assert against without running any Obsidian instance. Two fields define the core differentiation:

- **`expectedTagCount`** - unique tags that would register in Obsidian's `metadataCache`, computed with a negative lookbehind to exclude URL fragments and inline code-span content, and filtered by Obsidian's documented rule that a tag must contain at least one non-numerical character (for example, `#1984` is not valid, but `#y1984` is).
- **`rawRegexTagCount`** - unique tokens a naive `#([\w/-]+)` regex matches, with no lookbehind, no code-span stripping, and no validity filter. It is always greater than or equal to `expectedTagCount`.

The gap between `rawRegexTagCount` and `expectedTagCount` is the false-positive surface: the tokens a naive regex picks up that Obsidian's own parser would reject. A plugin that matches `rawRegexTagCount` rather than `expectedTagCount` is not wrong by accident; it will be wrong in production because Obsidian itself does not count those tokens. The manifest provides both numbers so a developer can measure which side of the line their implementation falls on.

The full schema with operational definitions for every field is in [`docs/architecture/answer-key-schema.md`](answer-key-schema.md).

### Internal shape

```
testing-vaults/scale-<n>/
  README.md         per-vault stats, edge-case inventory, usage instructions
  manifest.json     answer key (noteCount, expectedTagCount, rawRegexTagCount, linkCount, seed, ...)
  00-Inbox/
  01-Projects/
  02-Areas/
  03-Resources/
  04-Daily/
  05-Meetings/
  06-Literature/
  06-Templates/
  07-People/
  08-Archive/
  09-EdgeCases/     hex/, numeric/, single-char/, urls/, orphans/
```

`manifest.json` is the only file in this family that has no equivalent in the authored families. Its presence is what makes a vault a testing vault.

### Terminology

Always call this family "testing vaults." Never call them "fixtures." This is a hard project-wide terminology rule, not a style preference. "Fixtures" implies static, passive test data. "Testing vaults" is accurate: they are complete, deterministic, scale-tiered corpora built to exercise plugin parsers at real scale with known ground truth.

## Methodology vaults (`methodology-vaults/`)

Methodology vaults are **hand-authored, faithful, minimal worked starters** for established PKM methods. They exist for a different audience: someone who wants to adopt a method in Obsidian and needs a realistic but minimal starting point, not a parser corpus.

The v0.2.0 release ships four methodology starters:

- **PARA** (`methodology-vaults/para/`) - Tiago Forte's Projects/Areas/Resources/Archive system, organized around actionability as the single sorting principle. [README](../../methodology-vaults/para/README.md).
- **Zettelkasten** (`methodology-vaults/zettelkasten/`) - Luhmann's slip-box method: atomic permanent notes with timestamp IDs, densely linked through a structure note. [README](../../methodology-vaults/zettelkasten/README.md).
- **Maps of Content** (`methodology-vaults/maps-of-content/`) - Nick Milo's MOC and HOME note pattern, where hub notes give a growing vault navigable structure without deep folder hierarchies. [README](../../methodology-vaults/maps-of-content/README.md).
- **GTD** (`methodology-vaults/gtd/`) - David Allen's Getting Things Done workflow: Capture, Clarify, Organize, Reflect, Engage, with core list notes and a weekly review ritual. [README](../../methodology-vaults/gtd/README.md).

### What "faithful and minimal" means

Each starter cites its canonical source and includes an independence statement. The intent is to interpret a method's publicly described principles faithfully at the smallest scale that still demonstrates the method working. A PARA vault has the four PARA categories with worked example notes. A Zettelkasten vault has atomic notes with timestamp IDs linked across a structure note. The starters are not production vaults for real personal data; they are walked examples a person can read through and then adapt.

### No generator, no answer key

No methodology vault contains a `manifest.json`. There is no generator and no census to assert against. This is an explicit design choice, not an omission.

A methodology vault's content is a deliberate editorial act: the worked examples, note titles, frontmatter schemas, and linking patterns are chosen to illustrate the method. Generating them from a seeded RNG would produce content that looks realistic but means nothing. Hand-authoring is how you get a Zettelkasten note cluster on habit formation that models atomic note discipline and dense linking, rather than random filler text that happens to carry wikilinks.

### Internal shape

Each methodology vault ships with a consistent set of orientation material, but the precise folder structure follows the method rather than a fixed generator template.

```
methodology-vaults/<method>/
  README.md         canonical source citation, independence statement, version
  START-HERE.md     orientation to the method and to this vault
  <method folders>  structure varies by method (PARA uses 1-Projects/, 2-Areas/, ...)
  Templates/        one or more blank note templates
  <example notes>   hand-written worked examples with fictional content
```

No `manifest.json`. No numbered edge-case subfolders. No procedurally generated note bodies.

## Role vaults (`role-vaults/`)

Role vaults are **hand-authored, domain-specific starters** organized around a person's role or life context rather than a PKM method. Where a methodology vault teaches how to organize notes, a role vault gives a realistic starting structure for a specific use case.

The v0.3.0 release ships four starters: Student (`role-vaults/student`), Writer/Novelist (`role-vaults/writer`), Researcher/Academic (`role-vaults/researcher`), and Software Developer (`role-vaults/software-developer`). Each includes a realistic folder taxonomy for that role, typed frontmatter schemas where the role implies them (CI-validated), worked sample content using fictional data, and a Bases saved view (a core Obsidian feature, Obsidian 1.9.10 or later) a person in that role would run regularly.

Role vaults are hand-authored for the same reason methodology vaults are: content chosen to demonstrate realistic practice in a domain cannot be produced from a seed.

## Why the families have two CI lanes

**This is the central architectural point of this document.** A testing vault and an authored vault cannot share a CI lane, because correctness means something different in each family.

### What testing vault correctness requires

For a testing vault, correctness is a claim about counts and byte identity. The vault is correct if:

1. The note count, tag counts, and link count in `manifest.json` match the values recomputed from the vault's actual content on every push (the answer-key assertion gate).
2. The vault is byte-identical to what `scripts/generate_tester_vaults.py` produces today with the same seed (the reproducibility gate).

These two gates together make the answer key trustworthy. A developer who pulls `testing-vaults/scale-200/` and reads `manifest.json` can rely on those numbers because CI would have turned red if content and key had ever diverged.

### What authored vault correctness requires

For an authored vault, correctness is a claim about usability and structural integrity. An authored vault is correct if:

1. It opens in Obsidian as a vault (the directory structure is valid).
2. Frontmatter types are consistent with whatever schema the vault's method or role implies (typed-frontmatter validation).
3. Internal links (wikilinks and markdown links) resolve within the vault (link-resolution check).
4. The markdown in the vault's README and orientation notes is lint-clean (markdown lint).
5. No real personal data appears in worked examples; all content is fictional (privacy scan).

### Why the lanes cannot merge

There are two directions of incompatibility, and each breaks in the opposite direction.

**The testing vault lane cannot absorb authored vaults.** The reproducibility gate requires byte-identical output from the generator. An authored vault has no generator. The answer-key assertion requires a `manifest.json` with an `expectedTagCount`. An authored vault carries no `manifest.json`. Applying either gate to an authored vault fails immediately.

**The authored vault lane cannot absorb testing vaults.** The markdown lint gate is deliberately scoped away from `testing-vaults/` (see `.markdownlint-cli2.jsonc`). Testing vaults contain markdown that violates lint rules by design: the edge-case notes in `09-EdgeCases/` exist precisely because they are parser bait. Linting vault note bodies would produce permanent false failures, not real quality signal. Similarly, the link-resolution gate verifies that internal links resolve. Testing vault notes contain deliberate dangling wikilinks; orphan-tag notes and cross-note links are written to exercise parser behavior, not to be navigable. Requiring link resolution in testing vault content fails by design.

Stated plainly: a testing vault is correct when it is a valid and challenging parser target. An authored vault is correct when it is a valid and usable human starting point. Those definitions are incompatible, and they require different gates.

## Per-family shape at a glance

| Property | Testing vaults | Methodology vaults | Role vaults |
|----------|---------------|-------------------|-------------|
| Content source | Generator script | Hand-authored | Hand-authored |
| `manifest.json` | Required (answer key) | Never present | Never present |
| START-HERE note | No (README only) | Yes | Yes |
| Worked examples | Procedurally generated | Hand-written for clarity | Hand-written for realism |
| Frontmatter | Tag-pool driven | Method-appropriate | Role-appropriate |
| Dangling links | Deliberate (parser bait) | Not present | Not present |
| Malformed markdown | Deliberate (parser bait) | Not present | Not present |
| CI lane | Answer-key + reproducibility | Opens-as-vault + schema + privacy + links + lint | Same as methodology |

## Licensing

All vault content is CC0 1.0 Universal across every family. The CC0 waiver covers every note, folder, and template in `testing-vaults/`, `methodology-vaults/`, and `role-vaults/`. The full license text is in [`LICENSE-CONTENT`](../../LICENSE-CONTENT) at the repository root.

Scripts and CI configuration are MIT (`LICENSE-CODE`). Documentation prose, including this file, is also CC0.

## See also

- [`docs/architecture/repository-structure.md`](repository-structure.md) - where each family lives on disk, the per-vault internal shape, and the top-level layout.
- [`docs/architecture/answer-key-schema.md`](answer-key-schema.md) - the full `manifest.json` schema and operational definitions for every field.
- [`docs/ci/ci-plan.md`](../ci/ci-plan.md) - the three CI workflows (gates.yml, validate.yml, release.yml) and the seven gates; explains the lint-scope design principle and the reproducibility gate.
- [`AGENTS.md`](../../AGENTS.md) - golden rules: terminology, LF pinning, zip policy, and contribution flow.
- [`LICENSE-CONTENT`](../../LICENSE-CONTENT) - the CC0 1.0 Universal license text.
