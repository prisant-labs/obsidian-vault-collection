# Architecture Decision Records

This directory holds the architecture decision records (ADRs) for the obsidian-vault-collection project. Each record documents a decision that was already made during planning, capturing context, considered alternatives, and consequences for provenance.

ADRs use [MADR v4](https://adr.github.io/madr/) format. All records here have status **accepted**.

## Index

| Number | Title | Status |
|--------|-------|--------|
| [ADR-0001](0001-single-monorepo.md) | Single monorepo over multi-repo or submodules | accepted |
| [ADR-0002](0002-dual-license-mit-code-cc0-content.md) | Dual license: MIT for code, CC0 for content | accepted |
| [ADR-0003](0003-zips-are-ci-built-release-artifacts.md) | Distribution zips are CI-built release assets, never committed | accepted |
| [ADR-0004](0004-pin-lf-line-endings.md) | Pin LF line endings for reproducibility | accepted |
| [ADR-0005](0005-machine-readable-answer-key-per-testing-vault.md) | A machine-readable answer key (manifest.json) per testing vault | accepted |
| [ADR-0006](0006-terminology-testing-vaults-not-fixtures.md) | Terminology: testing vaults, never fixtures | accepted |
| [ADR-0007](0007-generator-is-source-of-truth.md) | The generator is the source of truth; vaults are vendored output | accepted |
| [ADR-0008](0008-phased-dual-audience-release-sequencing.md) | Phased dual-audience release sequencing (testing-first) | accepted |
| [ADR-0009](0009-authored-vaults-use-a-separate-ci-lane.md) | Authored vaults use a separate CI lane | accepted |
| [ADR-0010](0010-vault-family-directory-naming.md) | Vault-family directories use a "-vaults" suffix | accepted |
| [ADR-0011](0011-release-gated-on-full-validation.md) | The release is gated on the full validation set via a reusable workflow | accepted |
