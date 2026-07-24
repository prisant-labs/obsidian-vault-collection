# obsidian-vault-collection

An openly licensed, CI-validated collection of Obsidian vaults for two audiences: **plugin developers** who need deterministic, answer-keyed vaults to test against, and **PKM users** who want faithful, minimal starter vaults for a specific method or role.

The testing family shipped in v0.1 and the methodology starters in v0.2; the role vaults are in progress for v0.3. See [CHANGELOG.md](CHANGELOG.md).

## Testing vaults (v0.1)

Four scale tiers of the same synthetic vault, each a deterministic Obsidian vault built to exercise tag-parsing and general plugin behavior. Every vault ships a machine-readable answer key (`manifest.json`) so you can assert your plugin against known-correct counts. The gap between `expectedTagCount` (what Obsidian's metadata cache registers) and `rawRegexTagCount` (what a naive `#token` scan matches) is deliberate: it is exactly the set of false positives the vault plants.

| Vault | Notes | Expected tags | Raw regex tags | Links | Pull with degit |
|-------|-------|---------------|----------------|-------|-----------------|
| [`testing/scale-20`](testing/scale-20) | 20 | 65 | 96 | 20 | `npx degit prisant-labs/obsidian-vault-collection/testing/scale-20` |
| [`testing/scale-200`](testing/scale-200) | 200 | 181 | 254 | 200 | `npx degit prisant-labs/obsidian-vault-collection/testing/scale-200` |
| [`testing/scale-2000`](testing/scale-2000) | 2000 | 449 | 501 | 2000 | `npx degit prisant-labs/obsidian-vault-collection/testing/scale-2000` |
| [`testing/scale-20000`](testing/scale-20000) | 20000 | 2609 | 2661 | 20000 | `npx degit prisant-labs/obsidian-vault-collection/testing/scale-20000` |

Each vault also carries its own `README.md` with the full per-tier breakdown. The `manifest.json` fields and their exact definitions are documented in [docs/architecture/answer-key-schema.md](docs/architecture/answer-key-schema.md).

### How to use one

- **Open in Obsidian:** choose "Open folder as vault" and select a `testing/scale-*` folder. Larger tiers take longer to index on first open.
- **Pull just one vault:** `npx degit prisant-labs/obsidian-vault-collection/testing/<vault>`, with no full clone.
- **Download a release zip:** from the v0.1.0 Release, each vault is attached as `testing-<vault>-v<version>.zip` (for example `testing-scale-20-v0.1.0.zip`), built by CI and never committed to the repo.

New to these? Start with [docs/guides/using-a-testing-vault.md](docs/guides/using-a-testing-vault.md), or [docs/guides/for-plugin-developers.md](docs/guides/for-plugin-developers.md) if you are writing assertions against the answer keys.

## Why the vaults are trustworthy

- **Deterministic.** Every testing vault is byte-for-byte reproducible from a pinned seed by [scripts/generate_tester_vaults.py](scripts/generate_tester_vaults.py). The generator is the source of truth; the vaults are vendored output, never hand-edited.
- **CI-validated.** Every push runs four gates: the answer-key assertion (content matches each `manifest.json`), a reproducibility diff (regeneration is byte-identical), local link resolution, and Markdown lint. See [docs/ci/ci-plan.md](docs/ci/ci-plan.md).
- **Documented.** Architecture and rationale live in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/architecture/](docs/architecture).

## Methodology vaults (v0.2)

Four hand-authored PKM methodology starters, each a faithful, minimal, worked example of a named method with a START-HERE note, worked examples, templates, a cited canonical source, and an independence statement. Unlike the testing vaults, these are authored (no generator, no answer key); CI checks that they open as vaults, that typed frontmatter validates, that links resolve, and that they carry no real personal data.

| Vault | Method | Good for | Pull with degit |
|-------|--------|----------|-----------------|
| [`methodologies/para`](methodologies/para) | PARA (Tiago Forte) | Organizing everything by how actionable it is | `npx degit prisant-labs/obsidian-vault-collection/methodologies/para` |
| [`methodologies/zettelkasten`](methodologies/zettelkasten) | Zettelkasten (Ahrens / Luhmann) | Building a linked network of atomic ideas | `npx degit prisant-labs/obsidian-vault-collection/methodologies/zettelkasten` |
| [`methodologies/maps-of-content`](methodologies/maps-of-content) | Maps of Content (popularized by Nick Milo) | Navigable hub notes over a growing vault | `npx degit prisant-labs/obsidian-vault-collection/methodologies/maps-of-content` |
| [`methodologies/gtd`](methodologies/gtd) | GTD (David Allen) | Trusted task and project management | `npx degit prisant-labs/obsidian-vault-collection/methodologies/gtd` |

Not sure which fits? See [docs/guides/choosing-a-methodology.md](docs/guides/choosing-a-methodology.md). Each vault also carries its own README and START-HERE note.

## Role vaults (v0.3)

Four hand-authored starter vaults for a specific role or domain, each with a realistic folder taxonomy, typed frontmatter for its key note type, a Bases saved view for a query that role runs (Bases is a core Obsidian feature, Obsidian 1.9.10 or later), and worked fictional examples. Like the methodology vaults these are authored and pass the same CI lane; a role is a person type, not a named method, so they carry no canonical source or independence statement.

| Vault | Role | Good for | Pull with degit |
|-------|------|----------|-----------------|
| [`roles/student`](roles/student) | Student | Undergrad coursework: courses, assignments, reading | `npx degit prisant-labs/obsidian-vault-collection/roles/student` |
| [`roles/writer`](roles/writer) | Writer / Novelist | Fiction: scenes, characters, locations, a story-map Canvas | `npx degit prisant-labs/obsidian-vault-collection/roles/writer` |
| [`roles/researcher`](roles/researcher) | Researcher / Academic | A literature corpus, experiments, and writing | `npx degit prisant-labs/obsidian-vault-collection/roles/researcher` |
| [`roles/software-developer`](roles/software-developer) | Software Developer | ADRs, debugging logs, snippets, projects | `npx degit prisant-labs/obsidian-vault-collection/roles/software-developer` |

Not sure which fits? See [docs/guides/choosing-a-role-vault.md](docs/guides/choosing-a-role-vault.md). Each vault also carries its own README and START-HERE note.

## Licensing

This repository is dual-licensed by path:

- **Code** - everything under `scripts/` and `.github/` - is licensed **MIT** ([LICENSE-CODE](LICENSE-CODE)).
- **Content** - all vault content under `testing/`, `methodologies/`, and `roles/` (and future vault families) plus the documentation prose under `docs/` - is licensed **CC0 1.0 Universal** ([LICENSE-CONTENT](LICENSE-CONTENT)), so you can reuse it inside a private vault with no attribution burden.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to propose a vault or a fix and which CI checks your change must pass. Testing vault content is generated: change the generator and regenerate, never hand-edit a note. This project calls the developer family "testing vaults", never "fixtures".

## Project docs

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) - system overview.
- [docs/architecture/repository-structure.md](docs/architecture/repository-structure.md) - where everything lives.
- [CHANGELOG.md](CHANGELOG.md) - release history.
