# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). Vaults also carry their own
per-vault versions, recorded in each vault's `manifest.json` and `README.md`.

## [Unreleased]

Foundation work toward the v0.1.0 testing-vault release. See the roadmap for release themes and gates.

### Added

- Testing vaults `testing/scale-{20,200,2000,20000}`, each with a `manifest.json` answer key: `noteCount`, `expectedTagCount` (Obsidian metadataCache semantics), `rawRegexTagCount` (naive scan, for contrast), `linkCount`, `seed`, `generatorVersion`, `configHash`, `vaultVersion`.
- Deterministic generator `scripts/generate_tester_vaults.py` as the source of truth for testing vaults: base seed 2026, LF-safe writes (`newline="\n"`), and a deterministic census (sorted traversal, explicit tie-breaks).
- Continuous validation via `.github/workflows/validate.yml` on every push and pull request, in four lanes: answer-key assertion (`scripts/verify_manifests.py`, which recomputes each vault's counts by importing the generator's census so the rules cannot drift), generator reproducibility (regenerate and require a byte-identical `testing/`), local Markdown link resolution (`scripts/check_links.py`), and Markdown lint (`markdownlint-cli2` over docs and authored vaults per `.markdownlint-cli2.jsonc`; generated `testing/` content is excluded).
- Published documentation: `docs/ARCHITECTURE.md`; architecture references (`repository-structure`, `determinism-and-reproducibility`, `answer-key-schema`); `docs/ci/ci-plan.md`; developer guides (`using-a-testing-vault`, `for-plugin-developers`); the agentic operating model and prompt-template library; `AGENTS.md` and `CLAUDE.md`.
- Community and contribution files: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`.
- Re-runnable multi-agent documentation orchestration harness under `scripts/orchestration/`.
- Dual licensing: MIT (`LICENSE-CODE`) for code; CC0 1.0 (`LICENSE-CONTENT`) for vault content and documentation prose.
- Repository hygiene: `.gitignore` (excludes `_local/`, `*.zip`) and `.gitattributes` (LF pinning for cross-platform byte-identical reproducibility).

### Notes

- Distribution zips are built in CI and attached to GitHub Releases; they are never committed.
- The developer vault family is called "testing vaults", never "fixtures".

[Unreleased]: https://github.com/OWNER/obsidian-vault-collection/commits/main
