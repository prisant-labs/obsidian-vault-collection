# Architecture

How the Obsidian Vault Collection is put together. This is the spine; deeper topics link out to `docs/architecture/*`. Framed loosely on the C4 model (context, containers, components).

## Context

The product is a repository, not a running service. It publishes three families of Obsidian vaults and the tooling that keeps them honest:

- **Plugin developers** consume **testing vaults**: deterministic, answer-keyed vaults with documented edge cases, to assert their plugins against Obsidian's real behavior.
- **End users** consume **methodology** and **role** starter vaults: faithful, minimal, worked starting points. Methodology starters shipped in v0.2.0; role starters shipped in v0.3.0.
- **Contributors and AI agents** extend the collection through a validated contribution flow.

There is no backend. Distribution is GitHub (browse, `degit`, and per-vault release zips). A downstream generator and a Claude skill are demand-gated, out-of-tree tracks.

## Containers

| Container | Path | What it is |
|-----------|------|------------|
| Testing vaults | `testing-vaults/` | Deterministic, answer-keyed vaults (`scale-20/200/2000/20000` today). Vendored output of the generator. |
| Generator | `scripts/generate_tester_vaults.py` | The source of truth for generated content. Deterministic (base seed 2026). |
| Validation + orchestration scripts | `scripts/` | `verify_manifests.py` (answer-key assertion), `check_links.py` (link resolution), `validate_frontmatter.py` (typed-frontmatter schema), `scan_privacy.py` (privacy scan), `generate_tester_vaults.py` (reproducibility), and `orchestration/` (the multi-agent doc harness). |
| CI | `.github/workflows/` | Validation on push/PR; release zip building on tag. |
| Documentation | `docs/`, root `*.md` | Human, architectural, and agentic docs. |
| Planning | `_local/` (gitignored) | Program-management material; not part of the product. |

Starter families (`methodology-vaults/`, `role-vaults/`) are hand-crafted rather than generated. The methodology family shipped in v0.2.0; the role family shipped in v0.3.0.

## Components and key flows

### Generation flow (testing vaults)

The generator seeds per tier (`seed + size`), builds an identical folder shape at every scale, populates notes with a probabilistic tag mix plus concentrated edge cases in `09-EdgeCases/`, then writes a per-vault `README.md` and a `manifest.json` answer key. The generator is authoritative: vaults are regenerated, never hand-edited. Detail: `docs/architecture/determinism-and-reproducibility.md`.

### Answer-key flow (trust)

Each testing vault ships a `manifest.json` recording ground-truth counts under Obsidian's real semantics (metadataCache) alongside the naive-regex count, plus reproducibility metadata (seed, generator version, config hash). CI re-derives the counts and asserts them; a mismatch fails the build. Schema and field definitions: `docs/architecture/answer-key-schema.md`.

### Validation flow (CI)

On push and pull request: markdown lint and local link resolution (docs and authored vaults, because testing vault notes deliberately violate lint rules and contain intentionally broken links), the answer-key assertion, and a reproducibility check that regenerates and diffs against the committed tree. On tag: one zip per vault is built and attached to the GitHub Release. Detail: `docs/ci/ci-plan.md`.

### Distribution flow

Committed vault folders support browsing and `degit`; CI-built release zips support one-click download. Zips are never committed (they would bloat git history irreversibly), and line endings are pinned to LF so downloaded content is byte-identical across platforms. Detail: `docs/architecture/distribution-and-releases.md`.

## Cross-cutting concerns

- **Determinism** is a shipped guarantee, enforced by the reproducibility CI gate and LF pinning (`.gitattributes`).
- **Correctness/authenticity**: Obsidian behavior claims trace to official docs; answer keys are the machine-checkable form of that correctness.
- **Licensing**: MIT for code (`LICENSE-CODE`), CC0 1.0 for content (`LICENSE-CONTENT`).
- **Terminology**: the developer family is "testing vaults", never "fixtures".
- **Agentic maintenance**: large authoring and refactoring passes run through the operating model in `docs/agentic/operating-model.md`.

## Decisions

Architecture decisions are recorded as ADRs under `docs/decisions/` (MADR v4). Load-bearing ones: monorepo layout, dual licensing, CI-built (not committed) zips, LF pinning, the answer-key convention, generator-as-source-of-truth, and phased dual-audience sequencing.

## Map of the docs

- Reference: `docs/architecture/repository-structure.md`, `docs/architecture/answer-key-schema.md`, `docs/architecture/vault-families.md`
- Explanation: `docs/architecture/determinism-and-reproducibility.md`, `docs/architecture/distribution-and-releases.md`
- CI: `docs/ci/ci-plan.md`
- Agentic: `docs/agentic/operating-model.md`, `docs/agentic/prompt-templates.md`
- How-to and tutorials: `docs/guides/`
- Decisions: `docs/decisions/`
