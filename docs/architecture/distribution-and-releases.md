# Distribution and Releases

**Document type:** Reference / Explanation (Diataxis). This page describes how the collection reaches users - what channels exist, what the release pipeline does step by step, and why the rules are what they are.

**Audience:** plugin developers, PKM users, and contributors who want to consume a vault or understand how a release is cut.

## Distribution channels

Three channels exist for getting a vault from this collection.

### Browse the repository in place

Every vault is a tracked folder in the repository. Testing vaults live under `testing-vaults/`, methodology starters under `methodology-vaults/`, and role starters under `role-vaults/`. You can browse any vault's notes directly on GitHub without cloning, which is useful for a quick preview before pulling.

- Testing vaults: `testing-vaults/scale-20`, `testing-vaults/scale-200`, `testing-vaults/scale-2000`, `testing-vaults/scale-20000`
- Methodology starters: `methodology-vaults/para`, `methodology-vaults/zettelkasten`, `methodology-vaults/maps-of-content`, `methodology-vaults/gtd`
- Role starters: `role-vaults/student`, `role-vaults/writer`, `role-vaults/researcher`, `role-vaults/software-developer`

### Pull a single vault with degit

[degit](https://github.com/Rich-Harris/degit) copies a subdirectory of a GitHub repository without fetching its full history. To pull a single vault:

```
npx degit prisant-labs/obsidian-vault-collection/<family>/<vault>
```

Examples:

```
npx degit prisant-labs/obsidian-vault-collection/testing-vaults/scale-20
npx degit prisant-labs/obsidian-vault-collection/methodology-vaults/para
```

The result is the vault folder's contents in your current directory, with no `.git` directory. This is the fastest path to a single vault without cloning the full repository. A vault's `README.md` and all notes arrive exactly as they appear in the repository.

### Download a release zip from GitHub Releases

Each GitHub Release attaches one zip per vault, built by the CI release pipeline. Zip names follow a consistent pattern:

- `testing-vaults-<vault>-v<version>.zip` for testing vaults (example: `testing-vaults-scale-20-v0.1.0.zip`)
- `methodology-vaults-<slug>-v<version>.zip` for methodology starters (example: `methodology-vaults-para-v0.2.0.zip`)
- `role-vaults-<slug>-v<version>.zip` for role starters

Each zip unpacks to its vault folder, matching what degit delivers. Release zips are versioned, stable references suitable for pinning in your own test suite. Find them on the [Releases page](https://github.com/prisant-labs/obsidian-vault-collection/releases) on GitHub.

## Release process

A GitHub Release is created and populated by pushing an annotated `v*` tag to the repository. The tag triggers [`.github/workflows/release.yml`](../../.github/workflows/release.yml), which runs four steps in sequence.

### Step 1 - run the full validation gate set

Before any packaging, the workflow calls `gates.yml` via a `needs:` dependency, running all seven gates (answer-key assertion, reproducibility, typed-frontmatter schema, privacy, structure, markdown lint, and link resolution) on the tagged commit. Only when every gate passes does the build-and-release job start. A failure in any gate aborts the release before any zip is built.

### Step 2 - build one zip per vault

After verification, the workflow builds a zip for every vault in every family.

**Testing vaults:** for each directory under `testing-vaults/scale-*/`, the workflow reads the `vaultVersion` field from `manifest.json` and builds `testing-vaults-<vault>-v<version>.zip`. The archive is built from inside the `testing-vaults/` directory so it unpacks to `<vault>/`, the same structure degit delivers.

**Methodology starters:** for each directory under `methodology-vaults/*/`, the workflow reads a `vaultVersion:` line from that vault's `README.md` (falling back to `0.1.0` if none is found) and builds `methodology-vaults-<slug>-v<version>.zip`. The archive unpacks to `<slug>/` for the same reason.

**Role starters:** for each directory under `role-vaults/*/`, the workflow reads a `vaultVersion:` line from that vault's `README.md` and builds `role-vaults-<slug>-v<version>.zip`. The archive unpacks to `<slug>/` for the same reason.

All zips land in a temporary `dist/` directory that exists only for the duration of the workflow run. They are never committed to the repository.

### Step 3 - extract the release notes

The workflow strips the leading `v` from the tag name to get the version string (tag `v0.1.0` becomes version `0.1.0`). It then extracts the matching section from [`CHANGELOG.md`](../../CHANGELOG.md) using an `awk` rule that looks for a line matching `## [<version>]` and collects lines until the next `## [` heading. The extracted text becomes the GitHub Release body.

### Step 4 - attach to the GitHub Release

The workflow uses `softprops/action-gh-release` to attach all `dist/*.zip` files and the extracted release notes to the GitHub Release that the tag created. The step is configured with `fail_on_unmatched_files: true`, so a build that produces no zips fails rather than silently creating an empty release.

## The no-committed-zips rule

Distribution zips are never committed to the repository. The root `.gitignore` excludes `*.zip` project-wide. This rule is recorded in [ADR-0003](../decisions/0003-zips-are-ci-built-release-artifacts.md).

The reasoning: binary files committed to git permanently bloat repository history, and there is no clean way to remove them later without rewriting history. GitHub Releases provide a first-class, versioned, CDN-backed distribution channel for binary assets. Because the answer key is verified before any archive is published, the build step is not purely mechanical - it is a correctness gate as well as a packaging step.

The practical consequence: you cannot get a release zip by cloning the repository or checking out a tag. Zips are available only from the [GitHub Releases page](https://github.com/prisant-labs/obsidian-vault-collection/releases) or via degit.

## Versioning

### Repository version

The repository follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html). A release is cut by pushing an annotated `v*` tag, for example `v0.1.0`. The tag is the authoritative version identifier for the release as a whole. It determines which CHANGELOG section becomes the release notes, and it appears in the `v<version>` portion of every attached zip filename.

### Per-vault version

Each vault carries its own version, independent of the repository tag.

- Testing vaults record `vaultVersion` in `manifest.json` (example: `"vaultVersion": "0.1.0"`).
- Methodology starters record a `vaultVersion:` line in their per-vault `README.md`.

The per-vault version is what appears in the zip filename (`testing-vaults-scale-20-v0.1.0.zip`). It does not have to match the repository tag, though in practice initial releases of each family set vault versions to match the repository version. This lets individual vaults evolve independently across repository releases.

### Tag-to-CHANGELOG mapping

The release pipeline maps a repository tag to its CHANGELOG section by stripping the leading `v` and looking for `## [<version>]` in [`CHANGELOG.md`](../../CHANGELOG.md). The CHANGELOG follows [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) format: each released version has a heading like `## [0.1.0] - 2026-07-21` followed by categorized change lists. The `awk` script in the release workflow collects lines from that heading until the next `## [` heading, producing the release-notes body.

Every release tag must have a corresponding section in the CHANGELOG. A tag whose version is absent from the CHANGELOG produces an empty release body.

## See also

- [`README.md`](../../README.md) - the repository landing page, with per-vault degit commands and a table of vault counts.
- [`CHANGELOG.md`](../../CHANGELOG.md) - the full release history, organized by version.
- [`docs/decisions/0003-zips-are-ci-built-release-artifacts.md`](../decisions/0003-zips-are-ci-built-release-artifacts.md) - ADR-0003: the architectural decision behind the no-committed-zips rule.
- [`.github/workflows/release.yml`](../../.github/workflows/release.yml) - the release workflow source.
- [`docs/architecture/repository-structure.md`](repository-structure.md) - where every file and folder lives.
- [`docs/architecture/answer-key-schema.md`](answer-key-schema.md) - the `manifest.json` fields and their exact definitions.
