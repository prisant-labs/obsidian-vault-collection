# obsidian-vault-collection

An openly licensed, CI-validated collection of Obsidian vaults for two audiences: **plugin developers** who need deterministic, answer-keyed vaults to test against, and **PKM users** who want faithful, minimal starter vaults for a specific method or role.

The testing family shipped in v0.1, the methodology starters in v0.2, and the role vaults in v0.3. See [CHANGELOG.md](CHANGELOG.md).

## Testing vaults (v0.1)

Four scale tiers of the same synthetic vault, each a deterministic Obsidian vault built to exercise tag-parsing and general plugin behavior. Every vault ships a machine-readable answer key (`manifest.json`) so you can assert your plugin against known-correct counts. The gap between `expectedTagCount` (what Obsidian's metadata cache registers) and `rawRegexTagCount` (what a naive `#token` scan matches) is deliberate: it is exactly the set of false positives the vault plants.

| Vault | Notes | Expected tags | Raw regex tags | Links | Pull with degit |
|-------|-------|---------------|----------------|-------|-----------------|
| [`testing-vaults/scale-20`](testing-vaults/scale-20) | 20 | 65 | 96 | 20 | `npx degit prisant-labs/obsidian-vault-collection/testing-vaults/scale-20` |
| [`testing-vaults/scale-200`](testing-vaults/scale-200) | 200 | 181 | 254 | 200 | `npx degit prisant-labs/obsidian-vault-collection/testing-vaults/scale-200` |
| [`testing-vaults/scale-2000`](testing-vaults/scale-2000) | 2000 | 449 | 501 | 2000 | `npx degit prisant-labs/obsidian-vault-collection/testing-vaults/scale-2000` |
| [`testing-vaults/scale-20000`](testing-vaults/scale-20000) | 20000 | 2609 | 2661 | 20000 | `npx degit prisant-labs/obsidian-vault-collection/testing-vaults/scale-20000` |

Each vault also carries its own `README.md` with the full per-tier breakdown. The `manifest.json` fields and their exact definitions are documented in [docs/architecture/answer-key-schema.md](docs/architecture/answer-key-schema.md).

### How to use one

- **Open in Obsidian:** choose "Open folder as vault" and select a `testing-vaults/scale-*` folder. Larger tiers take longer to index on first open.
- **Pull just one vault:** `npx degit prisant-labs/obsidian-vault-collection/testing-vaults/<vault>`, with no full clone.
- **Download a release zip:** from the v0.1.0 Release, each vault is attached as `testing-vaults-<vault>-v<version>.zip` (for example `testing-vaults-scale-20-v0.1.0.zip`), built by CI and never committed to the repo.

New to these? Start with [docs/guides/using-a-testing-vault.md](docs/guides/using-a-testing-vault.md), or [docs/guides/for-plugin-developers.md](docs/guides/for-plugin-developers.md) if you are writing assertions against the answer keys.

## Why the vaults are trustworthy

- **Deterministic.** Every testing vault is byte-for-byte reproducible from a pinned seed by [scripts/generate_tester_vaults.py](scripts/generate_tester_vaults.py). The generator is the source of truth; the vaults are vendored output, never hand-edited.
- **CI-validated.** Every push runs seven gates through one shared, reusable workflow: for the testing vaults, an answer-key assertion (content matches each `manifest.json`) and a reproducibility diff (regeneration is byte-identical); for the authored vaults, typed-frontmatter validation, a privacy scan, and a structural check; and across docs and authored vaults, link resolution and Markdown lint. The release path runs the same gates, so nothing publishes that has not passed. See [docs/ci/ci-plan.md](docs/ci/ci-plan.md).
- **Documented.** Architecture and rationale live in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/architecture/](docs/architecture).

## Methodology vaults (v0.2)

Four hand-authored PKM methodology starters, each a faithful, minimal, worked example of a named method with a START-HERE note, worked examples, templates, a cited canonical source, and an independence statement. Unlike the testing vaults, these are authored (no generator, no answer key); CI checks that they open as vaults, that typed frontmatter validates, that links resolve, and that they carry no real personal data.

| Vault | Method | Good for | Pull with degit |
|-------|--------|----------|-----------------|
| [`methodology-vaults/para`](methodology-vaults/para) | PARA (Tiago Forte) | Organizing everything by how actionable it is | `npx degit prisant-labs/obsidian-vault-collection/methodology-vaults/para` |
| [`methodology-vaults/zettelkasten`](methodology-vaults/zettelkasten) | Zettelkasten (Ahrens / Luhmann) | Building a linked network of atomic ideas | `npx degit prisant-labs/obsidian-vault-collection/methodology-vaults/zettelkasten` |
| [`methodology-vaults/maps-of-content`](methodology-vaults/maps-of-content) | Maps of Content (popularized by Nick Milo) | Navigable hub notes over a growing vault | `npx degit prisant-labs/obsidian-vault-collection/methodology-vaults/maps-of-content` |
| [`methodology-vaults/gtd`](methodology-vaults/gtd) | GTD (David Allen) | Trusted task and project management | `npx degit prisant-labs/obsidian-vault-collection/methodology-vaults/gtd` |

Not sure which fits? See [docs/guides/choosing-a-methodology.md](docs/guides/choosing-a-methodology.md). Each vault also carries its own README and START-HERE note.

## Role vaults (v0.3)

Four hand-authored starter vaults for a specific role or domain, each with a realistic folder taxonomy, typed frontmatter for its key note type, a Bases saved view for a query that role runs (Bases is a core Obsidian feature, Obsidian 1.9.10 or later), and worked fictional examples. Like the methodology vaults these are authored and pass the same CI lane; a role is a person type, not a named method, so they carry no canonical source or independence statement.

| Vault | Role | Good for | Pull with degit |
|-------|------|----------|-----------------|
| [`role-vaults/student`](role-vaults/student) | Student | Undergrad coursework: courses, assignments, reading | `npx degit prisant-labs/obsidian-vault-collection/role-vaults/student` |
| [`role-vaults/writer`](role-vaults/writer) | Writer / Novelist | Fiction: scenes, characters, locations, a story-map Canvas | `npx degit prisant-labs/obsidian-vault-collection/role-vaults/writer` |
| [`role-vaults/researcher`](role-vaults/researcher) | Researcher / Academic | A literature corpus, experiments, and writing | `npx degit prisant-labs/obsidian-vault-collection/role-vaults/researcher` |
| [`role-vaults/software-developer`](role-vaults/software-developer) | Software Developer | ADRs, debugging logs, snippets, projects | `npx degit prisant-labs/obsidian-vault-collection/role-vaults/software-developer` |

Not sure which fits? See [docs/guides/choosing-a-role-vault.md](docs/guides/choosing-a-role-vault.md). Each vault also carries its own README and START-HERE note.

## Licensing

This repository is dual-licensed by path:

- **Code** - everything under `scripts/` and `.github/` - is licensed **MIT** ([LICENSE-CODE](LICENSE-CODE)).
- **Content** - all vault content under `testing-vaults/`, `methodology-vaults/`, and `role-vaults/` (and future vault families) plus the documentation prose under `docs/` - is licensed **CC0 1.0 Universal** ([LICENSE-CONTENT](LICENSE-CONTENT)), so you can reuse it inside a private vault with no attribution burden.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to propose a vault or a fix and which CI checks your change must pass. Testing vault content is generated: change the generator and regenerate, never hand-edit a note. This project calls the developer family "testing vaults", never "fixtures".

## Project docs

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) - system overview.
- [docs/architecture/repository-structure.md](docs/architecture/repository-structure.md) - where everything lives.
- [CHANGELOG.md](CHANGELOG.md) - release history.
