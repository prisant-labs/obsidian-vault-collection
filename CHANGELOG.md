# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). Vaults also carry their own
per-vault versions, recorded in each vault's `manifest.json` and `README.md`.

## [Unreleased]

Nothing yet.

## [1.0.0] - 2026-07-23

First stable release. This version marks the collection's public API stable under Semantic Versioning: the vault-family directory layout and its `-vaults` naming, the degit paths, the per-testing-vault `manifest.json` answer-key schema, and the two-lane CI contract. All three vault families - testing, methodology, and role - have shipped, and the collection now grows additively without breaking these contracts. Per-vault versions stay independent of this repository version (each vault carries its own `vaultVersion`); a 1.0 repository does not force every vault to 1.0.

### Added

- Public landing README in the standard GitHub idiom: anchored navigation, status / license / count badges, a collapsible table of contents, diagrams of the two-audience shape and the determinism / answer-key flow, per-family catalog tables with degit commands, an at-a-glance table, a repository-structure map, and a release history.
- [ADR-0010](docs/decisions/0010-vault-family-directory-naming.md) records the `-vaults` directory-naming standard, and [ADR-0011](docs/decisions/0011-release-gated-on-full-validation.md) records gating the release on the full validation set via a reusable workflow.

### Changed

- **Vault-family directories renamed to the stable `-vaults` convention:** `testing/` to `testing-vaults/`, `methodologies/` to `methodology-vaults/`, `roles/` to `role-vaults/`. The degit paths and release-zip prefixes follow. `GENERATOR_VERSION` moved to 1.0.2 because the generated per-vault READMEs carry the new degit path and zip name; the counted answer-key fields are unchanged, so the answer keys stay valid. See [ADR-0010](docs/decisions/0010-vault-family-directory-naming.md).
- The seven CI gates were extracted into a single reusable workflow (`.github/workflows/gates.yml`) called by both `validate.yml` and `release.yml`, so the branch path and the release path enforce identical checks and cannot drift. See [ADR-0011](docs/decisions/0011-release-gated-on-full-validation.md).
- The typed-frontmatter gate (`scripts/validate_frontmatter.py`) now requires each governed key note to carry its key field(s): `status` for role key notes, plus `date` for Software Developer ADRs, so a typed-but-empty note fails validation instead of passing and then dropping out of the vault's saved views.

### Security

- The release pipeline now runs the full validation gate set against the tagged commit before publishing any artifact (previously only the testing answer-key check), so a tag on a commit that failed reproducibility, links, lint, frontmatter, privacy, or structure can no longer produce a published Release. See [ADR-0011](docs/decisions/0011-release-gated-on-full-validation.md).
- Pinned the write-enabled release action `softprops/action-gh-release` to a full commit SHA instead of the mutable `@v2` tag, so a retargeted or compromised upstream tag cannot run unreviewed code under `contents: write`.
- The privacy scan (`scripts/scan_privacy.py`) now scans every text file an authored vault ships, note bodies plus `.base` saved views and `.canvas` files, and no longer strips code spans before matching, so a real address or phone number hidden in a canvas, a saved view, or a code block is caught rather than published.

## [0.3.0] - 2026-07-23

The role-vaults release: four hand-authored role and domain starter vaults, each with a Bases saved view and typed frontmatter for its key note type.

### Added

- Role starter vaults under `role-vaults/`: Student, Writer/Novelist, Researcher/Academic, and Software Developer. Each is a hand-authored, realistic, minimal vault with a role-specific folder taxonomy, typed frontmatter for its key note type, a Bases saved view (Obsidian 1.9.10 or later) for a query that role runs, worked fictional examples, templates, and a per-vault README. Unlike methodology vaults, role vaults carry no canonical-source citation or independence statement, since a role is a person type, not a named method.
- The authored-vault CI lane now covers role vaults: `scripts/validate_frontmatter.py` gained a per-vault schema registry (each role's key note type gated on `type`), and `scripts/scan_privacy.py` accepts reserved `example.<tld>` domains and their subdomains while still rejecting look-alike real hosts.
- Guide: `docs/guides/choosing-a-role-vault.md`, helping a user pick among the four role starters.

## [0.2.0] - 2026-07-22

The methodology-starters release: four faithful, minimal PKM method starter vaults, plus a second CI lane for authored content.

### Added

- Methodology starter vaults under `methodology-vaults/`: PARA, Zettelkasten, Maps of Content, and GTD. Each is a faithful, minimal, hand-authored vault with a START-HERE note, worked examples, templates, a cited canonical source, an independence statement, and a per-vault README with version and changelog.
- Authored-vault CI lane, distinct from the testing family's answer-key and reproducibility gates: `scripts/validate_frontmatter.py` (typed-frontmatter schema validation, mandatory for the GTD vault), `scripts/scan_privacy.py` (fails on likely-real personal data), and wikilink resolution added to `scripts/check_links.py` (Templates excluded). Both new gates run as jobs in `validate.yml`.
- Guide: `docs/guides/choosing-a-methodology.md`, helping a user pick among the four methodology starters.

## [0.1.0] - 2026-07-21

The testing-vault foundation: four deterministic, answer-keyed scale-tier vaults, CI validation, and the release pipeline.

### Added

- Testing vaults `testing-vaults/scale-{20,200,2000,20000}`, each with a `manifest.json` answer key: `noteCount`, `expectedTagCount` (Obsidian metadataCache semantics), `rawRegexTagCount` (naive scan, for contrast), `linkCount`, `seed`, `generatorVersion`, `configHash`, `vaultVersion`.
- Deterministic generator `scripts/generate_tester_vaults.py` as the source of truth for testing vaults: base seed 2026, LF-safe writes (`newline="\n"`), and a deterministic census (sorted traversal, explicit tie-breaks).
- Continuous validation via `.github/workflows/validate.yml` on every push and pull request, in four lanes: answer-key assertion (`scripts/verify_manifests.py`, which recomputes each vault's counts by importing the generator's census so the rules cannot drift), generator reproducibility (regenerate and require a byte-identical `testing-vaults/`), local Markdown link resolution (`scripts/check_links.py`), and Markdown lint (`markdownlint-cli2` over docs and authored vaults per `.markdownlint-cli2.jsonc`; generated `testing-vaults/` content is excluded).
- Release pipeline `.github/workflows/release.yml`: on a `v*` tag it verifies the answer keys, builds one zip per testing vault (`testing-vaults-<vault>-v<version>.zip`, unpacking to the vault folder), and attaches them to the GitHub Release. Zips are release assets only, never committed.
- Catalog `README.md`: a per-vault table (counts and degit commands), usage instructions, the license-by-path split, and links into the documentation.
- Contribution hygiene under `.github/`: issue forms (`new-vault`, `bug-report`) and a pull request template.
- Architecture decision records under `docs/decisions/` (MADR v4): the eight foundational decisions (single monorepo, dual license, CI-built zips, LF pinning, machine-readable answer key, terminology, generator as source of truth, phased release sequencing).
- Published documentation: `docs/ARCHITECTURE.md`; architecture references (`repository-structure`, `determinism-and-reproducibility`, `answer-key-schema`); `docs/ci/ci-plan.md`; developer guides (`using-a-testing-vault`, `for-plugin-developers`); the agentic operating model and prompt-template library; `AGENTS.md` and `CLAUDE.md`.
- Community and contribution files: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`.
- Re-runnable multi-agent documentation orchestration harness under `scripts/orchestration/`.
- Dual licensing: MIT (`LICENSE-CODE`) for code; CC0 1.0 (`LICENSE-CONTENT`) for vault content and documentation prose.
- Repository hygiene: `.gitignore` (excludes `_local/`, `*.zip`) and `.gitattributes` (LF pinning for cross-platform byte-identical reproducibility).

### Notes

- Distribution zips are built in CI and attached to GitHub Releases; they are never committed.
- The developer vault family is called "testing vaults", never "fixtures".

[Unreleased]: https://github.com/prisant-labs/obsidian-vault-collection/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/prisant-labs/obsidian-vault-collection/compare/v0.3.0...v1.0.0
[0.3.0]: https://github.com/prisant-labs/obsidian-vault-collection/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/prisant-labs/obsidian-vault-collection/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/prisant-labs/obsidian-vault-collection/releases/tag/v0.1.0
