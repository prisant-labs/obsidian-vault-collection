# Repository Structure

**Document type:** Reference (Diataxis). This page is a map: what exists, where it lives, and the rule that governs it. It does not teach you how to do a task (see `AGENTS.md` for that) or explain why the repository is shaped this way (that reasoning lives in gitignored planning material under `_local/`, not in a tracked doc).

**Audience:** contributors and agents who need to find or place a file correctly.

## Top-level layout

```
obsidian-vault-collection/
├── testing-vaults/            Testing vaults: scale-20, scale-200, scale-2000, scale-20000
├── methodology-vaults/      Methodology vaults: PARA, Zettelkasten, Maps of Content, GTD (shipped v0.2.0)
├── role-vaults/              Role vaults: student, writer, researcher, software-developer (shipped v0.3.0)
├── scripts/            Generator + orchestration scripts
│   └── orchestration/    Re-runnable multi-agent documentation workflow
├── docs/               Published, contributor-facing documentation
│   ├── ARCHITECTURE.md   System overview (C4 context / containers / components)
│   ├── architecture/     Structural + explanation refs (this file, determinism, answer-key schema)
│   ├── ci/               CI design (ci-plan.md)
│   ├── guides/           Developer how-to and explanation guides
│   └── agentic/          Operating model and prompt templates for AI-agent contributors
├── .github/            CI workflows, issue/PR templates (see note below)
├── _local/             Planning and working material - gitignored, not part of the product
├── LICENSE-CODE         MIT license text
├── LICENSE-CONTENT      CC0 1.0 Universal license text
├── AGENTS.md            Open-standard operating instructions for any agent or human
├── CLAUDE.md            Claude-specific overlay on AGENTS.md
├── README.md            Repository landing page
├── CONTRIBUTING.md      How to propose and land a vault or a fix
├── CODE_OF_CONDUCT.md   Community conduct standard
├── SECURITY.md          How to report a security concern
├── .gitattributes       Pins LF line endings for reproducibility
└── .gitignore           Excludes _local/, *.zip, and tool/OS cruft
```

## Top-level directories and files

### `testing-vaults/`

**Holds:** the four scale-tier testing vaults shipped in the current release (v0.1.0): `scale-20`, `scale-200`, `scale-2000`, `scale-20000`. Each is a self-contained, deterministic, answer-keyed Obsidian vault built for plugin developers to test against real parsing edge cases.

**Governing rule:** call this family "testing vaults," never "fixtures" - a hard, project-wide terminology rule. Content here is licensed CC0 1.0 (`LICENSE-CONTENT`). Vault content is never hand-edited: it is deterministic output of `scripts/generate_tester_vaults.py`, so a content change means changing the generator and regenerating, then diffing to confirm only the intended output changed. Line endings are pinned to LF by `.gitattributes` so the vaults are byte-identical across platforms. Distribution zips of these vaults are never committed; they are built in CI and attached to GitHub Releases.

### `methodology-vaults/`

**Holds:** four hand-authored PKM methodology starters shipped in v0.2.0: `para/`, `zettelkasten/`, `maps-of-content/`, and `gtd/`. Each vault demonstrates a specific organizational method through realistic, fictional worked examples, and includes a `README.md`, a `START-HERE.md`, a `Templates/` folder, and a canonical source citation. No `manifest.json` is present: authored vaults are not answer-keyed.

**Governing rule:** content is licensed CC0 1.0 (`LICENSE-CONTENT`). Vault content is hand-authored, not generated - never run the generator against these folders. Each vault must pass the authored-vault CI lane (opened-as-vault, typed-frontmatter validation, link resolution, markdown lint, privacy scan).

### `role-vaults/`

**Holds:** four hand-authored role/domain starters shipped in v0.3.0: `student/`, `writer/`, `researcher/`, and `software-developer/`. Each vault includes a realistic folder taxonomy for that role, typed frontmatter schemas (CI-validated), worked sample content using fictional data, and a Bases saved view (a core Obsidian feature, Obsidian 1.9.10 or later).

**Governing rule:** same as `methodology-vaults/` - CC0 content, hand-authored, no `manifest.json`, passes the authored-vault CI lane.

### `scripts/`

**Holds:** `generate_tester_vaults.py`, the deterministic generator that produces everything under `testing-vaults/` (base seed 2026; each tier's seed is the base seed plus that tier's size, so tiers are independent but reproducible). `scripts/orchestration/` holds `author-docs.workflow.mjs` and its own `README.md`: a re-runnable, multi-agent documentation-authoring workflow that fans work out across model tiers per the routing policy in `docs/agentic/operating-model.md`.

**Governing rule:** licensed MIT (`LICENSE-CODE`). Any generator change is followed by a regenerate-and-diff pass before it is committed, since reproducibility of the testing vaults is a shipped guarantee, not an implementation detail.

### `docs/`

**Holds:** published, contributor-facing documentation: `docs/ARCHITECTURE.md` (the system overview, distinct from this repo-structure reference), `docs/architecture/` (this file, `determinism-and-reproducibility.md`, `answer-key-schema.md`, `vault-families.md`, and `distribution-and-releases.md`), `docs/ci/` (`ci-plan.md`), `docs/guides/` (developer how-to and explanation guides), `docs/agentic/` (`operating-model.md`, `prompt-templates.md`), and `docs/decisions/` (MADR v4 decision records, indexed by `docs/decisions/README.md`).

**Governing rule:** organized by the Diataxis taxonomy (tutorial, how-to, reference, explanation), per the "Standards workers follow" section of `docs/agentic/operating-model.md`. Documentation prose is licensed CC0 1.0 (`LICENSE-CONTENT`), alongside vault content, so docs can be reused as freely as the vaults; code (`scripts/`, `.github/`) is MIT (`LICENSE-CODE`).

### `.github/`

**Holds (per `AGENTS.md`):** CI workflows and issue/PR templates.

**Governing rule:** licensed MIT (`LICENSE-CODE`), per the same layout table.

**Present:** `workflows/validate.yml` (the two CI lanes: testing answer-key plus reproducibility, and the authored-vault schema, privacy, links, lint, and structure gates), `workflows/release.yml` (per-vault zips plus CHANGELOG-sourced release notes on a version tag), `ISSUE_TEMPLATE/` issue forms, and `PULL_REQUEST_TEMPLATE.md`.

### `_local/`

**Holds:** planning and working material: strategy briefs and research inputs at the top level, per-effort docs under `_local/efforts/`, the program index and execution-orchestration plan under `_local/planning/`, version-scoped release plans under `_local/release-plans/`, and pre-restructure source snapshots under `_local/source/`.

**Governing rule:** gitignored (`_local/` is listed in `.gitignore`) and explicitly not part of the shipped product. Nothing under `testing-vaults/` or `scripts/` depends on it at runtime. A maintainer's working checkout has this program-management context; a public clone will not. `CLAUDE.md` points to `_local/planning/00_program-index.md` as the program manifest for exactly this reason, flagging that the file is "present only in a working checkout that has planning material."

### `LICENSE-CODE`

**Holds:** the MIT license text.

**Governing rule:** applies to `scripts/` and `.github/`, and by extension any other source code added to the repository.

### `LICENSE-CONTENT`

**Holds:** the CC0 1.0 Universal license text.

**Governing rule:** applies to vault content under `testing-vaults/`, `methodology-vaults/`, and `role-vaults/`, and to any vault families added in future releases. This choice favors frictionless reuse and adoption over attribution requirements; the reasoning behind it is recorded in gitignored planning material, not in a tracked doc.

### `AGENTS.md`

**Holds:** the open-standard operating instructions for any AI agent or human working in this repository: golden rules, the top-level layout, common tasks, how to add or change a vault, commit conventions, and the licensing summary.

**Governing rule:** read first, by any agent or contributor, before any other project doc. Its golden rules are non-negotiable project rules, not suggestions.

### `CLAUDE.md`

**Holds:** the Claude-specific overlay on `AGENTS.md`: pointers to start-here docs, the model-routing policy for Claude Code sessions in this repository (Fable as orchestrator, Opus as senior IC, Sonnet as fast IC), and the project rules that bite most often.

**Governing rule:** read after `AGENTS.md`, never instead of it. It adds Claude-specific instructions and must not duplicate or contradict the golden rules in `AGENTS.md`.

### Other top-level files

- `README.md`: the repository's landing page.
- `CONTRIBUTING.md`: how to propose and land a vault or a fix, and what CI checks.
- `CODE_OF_CONDUCT.md`: the community conduct standard.
- `SECURITY.md`: how to report a security concern.
- `.gitattributes`: pins `* text=auto eol=lf` (with explicit entries for `.md`, `.py`, `.json`, `.yml`, `.yaml`) so vault content is byte-identical across platforms, and marks `.zip`, `.png`, `.pdf` as binary.
- `.gitignore`: excludes `_local/`, `*.zip` (distribution archives are CI-built release assets, never committed), Python cache and OS/editor cruft.

## Per-vault internal shape

Every vault under `testing-vaults/scale-<n>/` follows the same internal shape:

```
testing-vaults/scale-<n>/
├── README.md              Per-vault README, ships inside the vault itself
├── manifest.json          Answer-key file (see note below)
├── 00-Inbox/
├── 01-Projects/
│   ├── Active/
│   └── OnHold/
├── 02-Areas/
├── 03-Resources/
├── 04-Daily/
├── 05-Meetings/
├── 06-Literature/
├── 06-Templates/          Template note that curation tools are expected to exclude
├── 07-People/
├── 08-Archive/
└── 09-EdgeCases/          Tag-parsing edge cases, five subfolders
    ├── hex/                 Hex-color tag notes
    ├── numeric/             Pure-numeric tag notes
    ├── single-char/         Single-character tag notes
    ├── urls/                URL-fragment false-positive notes
    └── orphans/             Orphan-tag notes (each tag used in exactly one note)
```

- **`README.md`** travels inside the vault folder, not only in `docs/`. It carries at-a-glance stats (target note count, folder count, tag token counts), note composition, the per-tier allocation breakdown, the tag edge cases included, usage instructions ("Open folder as vault" in Obsidian), and a provenance statement pointing back to the generator.
- **`manifest.json`** is the answer-key file for the vault. Every testing vault carries one, and a content change to that vault requires regenerating its manifest so CI's answer-key assertion keeps passing. Its fields and their exact operational definitions are documented in `docs/architecture/answer-key-schema.md`.
- **Numbered folders (`00` through `09`)** are a fixed allocation order, defined once in the generator and applied identically across all four scale tiers, so the same relative path means the same thing at every scale: `00-Inbox`, `01-Projects`, `02-Areas`, `03-Resources`, `04-Daily`, `05-Meetings`, `06-Literature`, `07-People`, `08-Archive`, `09-EdgeCases`.
- **`06-Templates`** sits alongside `06-Literature` as a companion folder outside the strict numeric sequence, holding a single template note.
- **`09-EdgeCases/`** is the folder built specifically to exercise tag-parsing edge cases, in five subfolders: `hex/`, `numeric/`, `single-char/`, `urls/`, `orphans/`. What each subfolder is testing for, and the exact counts per tier, are documented per-vault in that vault's own `README.md`.

## Obsidian correctness notes used in this document

This document is a structural reference and mostly avoids asserting Obsidian behavior. Where a folder name implies a parsing claim, here is the one load-bearing fact behind it, cited rather than assumed:

- Obsidian's own tag rule: "Tags must contain at least one non-numerical character. For example, #1984 isn't a valid tag, but #y1984 is." (Obsidian Help; also recorded in the project's verified-facts table under gitignored planning material, `_local/2026-07-02_strategy-brief_obsidian-vault-collection.md`.) This is why `09-EdgeCases/numeric` exists: pure-numeric tokens are deliberately included as bait for parsers that use a naive regex instead of matching Obsidian's own metadata cache.

Any other Obsidian-specific correctness claim (Bases, Canvas, plugin API constraints, hex-tag parsing specifics) belongs in the relevant vault's `README.md` or a dedicated doc, cited to official Obsidian docs or the project's verified-facts table, not asserted here.

## See also

- [`AGENTS.md`](../../AGENTS.md) - golden rules, layout summary, contribution flow.
- [`CLAUDE.md`](../../CLAUDE.md) - Claude-specific overlay.
- [`docs/agentic/operating-model.md`](../agentic/operating-model.md) - how work is planned, routed across model tiers, and verified.
- [`scripts/orchestration/README.md`](../../scripts/orchestration/README.md) - the documentation-authoring harness referenced above.
- [`LICENSE-CODE`](../../LICENSE-CODE) and [`LICENSE-CONTENT`](../../LICENSE-CONTENT) - full license texts.
