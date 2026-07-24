# CI Plan

Reference and rationale for continuous integration in this repository: the gates, the tools that run them, the events that trigger them, and why each is scoped the way it is. Audience is maintainers and agents. For the golden rules these gates enforce, read [`AGENTS.md`](../../AGENTS.md); for the Claude Code overlay, read [`CLAUDE.md`](../../CLAUDE.md); for how CI sits in the wider verification ladder, read [`operating-model.md`](../agentic/operating-model.md).

## Where this comes from

The gate set is defined by the E-01 (v0.1 testing vault foundation) implementation plan. That plan is internal working material and lives in the gitignored `_local/` tree, so it is not linked here; this document is the published, tracked description of the same design. CI is the automated backstop at the bottom of the verification ladder in [`operating-model.md`](../agentic/operating-model.md): self-check, then adversarial review, then integration review, then CI. Nothing reaches CI expecting CI to be the first reader.

The gates map to acceptance criteria in E-01: the validate gates satisfy AC-7 (answer-key assertion) and AC-8 (lint, link, reproducibility); the release pipeline satisfies AC-9 (per-vault release zips). The validate workflow and `verify_manifests.py` are delivered in E-01 Phase 3 (CI validation gates); the release workflow is delivered in E-01 Phase 4 (release pipeline).

## Two workflows, two triggers

CI is split into two GitHub Actions workflows under `.github/workflows/`, separated by what they are for.

| Workflow | File | Trigger | Purpose |
|----------|------|---------|---------|
| Validate | `.github/workflows/validate.yml` | `push` and `pull_request` | Run the four correctness gates on every change |
| Release | `.github/workflows/release.yml` | `push` of a tag matching `v*` | Build one zip per vault and attach the zips to the GitHub Release |

Validate runs continuously so that no branch or pull request advances without passing the gates. Release runs only at a tag, because building and publishing distribution archives is a release-time act, not a per-commit one.

## Design principles

Three decisions shape the whole CI surface.

1. **Lint and link checks run on documentation only, by design.** Testing vaults deliberately contain markdown that violates lint rules and links that do not resolve. That deliberate breakage is the product: it is what a plugin developer parses against. Linting vault notes would produce permanent false failures or a growing wall of suppressions that drowns the real signal. Correctness of vault content is instead guaranteed by the answer-key and reproducibility gates, whose authority is each vault's `manifest.json`. This is the resolution recorded as E-01 plan decision D1 (docs-only lint scope), Option A. It also sets the precedent that the v0.2 edge-case vaults will need.

2. **Third-party actions are pinned to commit SHAs.** Every non-first-party action reference in both workflows is pinned to a full commit SHA, not a floating tag like `@v4`. A mutable tag can be repointed at new code after review; a SHA cannot. Pinning removes that supply-chain surface from a workflow that has permission to publish releases.

3. **Zips are never committed.** Distribution archives are built in CI and attached to GitHub Releases only. `*.zip` is gitignored and `.gitattributes` marks `*.zip` as binary. Committing zips would bloat history irreversibly with binary blobs and create a second, drift-prone source of truth beside the generated vault folders. The release workflow is the only place a zip is produced, and it produces them into the Actions runner, not the repository.

## The validate gates

`validate.yml` runs four jobs on every `push` and `pull_request`. Each is independent, so a failure names the specific gate that failed.

### 1. Markdown lint (docs only)

- **What:** style and structure linting of repository documentation.
- **Tool:** `markdownlint-cli`.
- **Scope:** `README.md`, `CONTRIBUTING.md`, and `testing-vaults/*/README.md`. Vault note bodies are excluded.
- **Why:** prose quality matters where humans read for guidance. It does not matter, and would actively misfire, over notes engineered to break parsers. See design principle 1 above.

### 2. Local link resolution (docs only)

- **What:** verify that internal links in documentation resolve to real targets.
- **Tool:** `lychee` in offline mode, or `remark-validate-links`.
- **Scope:** the same docs-only set as the lint job. Vault note content is excluded.
- **Why:** broken links in published docs are a real defect; broken links inside edge-case vault folders are intentional content whose source of truth is `manifest.json`. Resolution is local only (no network fetches), so the gate is deterministic and does not fail on transient external outages.

### 3. Answer-key assertion

- **What:** confirm that every vault's shipped answer key still matches the vault content.
- **Tool:** `python scripts/verify_manifests.py`.
- **How:** the script walks each `testing-vaults/scale-*/` folder and recomputes the four counted fields, `noteCount`, `expectedTagCount`, `rawRegexTagCount`, and `linkCount`, using the same parsing rules as the generator (it imports the shared logic from [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py) rather than reimplementing it). It compares each recomputed value against the value stored in that vault's `manifest.json`, prints any mismatching field per vault, and exits non-zero on any mismatch.
- **Why:** the answer keys are the differentiator of this collection - a developer trusts the count in `manifest.json` as ground truth. This gate keeps the key honest: if content and key ever disagree, CI turns red and names the field. `expectedTagCount` follows Obsidian's tag rule that a tag must contain at least one non-numerical character (for example, `#1984` is not a valid tag but `#y1984` is), while `rawRegexTagCount` is a naive `#\S+` census kept alongside it to document the difference (Obsidian Help, cited in the E-01 strategy brief verified-facts table under `_local/`; confidence high).

### 4. Reproducibility

- **What:** prove that the committed vaults are exactly what the generator produces today.
- **Tool:** the generator plus a git diff. Run `python scripts/generate_tester_vaults.py --out <tmp>/regen`, then `git diff --no-index testing <tmp>/regen/testing`.
- **Pass condition:** zero differences. Any diff fails the job.
- **Why:** determinism is a shipped guarantee, not a hope. This gate is what makes "the generator is the source of truth" enforceable: a hand-edit to any `testing-vaults/` note, or a generator change that was not followed by a regenerate, shows up here as a diff. LF-only line endings pinned in `.gitattributes` protect this gate from a false diff between a Windows developer checkout and the Linux CI runner.

## The release workflow

`release.yml` triggers on a pushed tag matching `v*`. Tagging is a deliberate human action; the workflow reacts to it.

For each `testing-vaults/scale-*/` vault folder, the workflow reads `vaultVersion` from that vault's `manifest.json` and builds one archive named `testing-vaults-<vault>-v<semver>.zip`, where `<vault>` is the folder name and `<semver>` is the vault version. For the v0.1.0 release this yields four archives: `testing-vaults-scale-20-v0.1.0.zip`, `testing-vaults-scale-200-v0.1.0.zip`, `testing-vaults-scale-2000-v0.1.0.zip`, and `testing-vaults-scale-20000-v0.1.0.zip`. Each zip is rooted so that unzipping yields the vault folder directly, ready for Obsidian's "Open folder as vault". All archives are attached to the GitHub Release for the tag via a SHA-pinned release action.

The zips exist only as Release assets and as transient files on the Actions runner. None is committed to the repository, consistent with design principle 3.

## Trigger summary

| Event | Workflow that runs | Gates or actions |
|-------|-------------------|------------------|
| `push` to any branch | Validate | markdown lint, link resolution, answer-key assertion, reproducibility |
| `pull_request` | Validate | same four gates |
| `push` of a `v*` tag | Release | build one zip per vault, attach all to the GitHub Release |

## Tooling summary

| Gate | Tool | Scope |
|------|------|-------|
| Markdown lint | `markdownlint-cli` | docs only (`README.md`, `CONTRIBUTING.md`, `testing-vaults/*/README.md`) |
| Link resolution | `lychee --offline` or `remark-validate-links` | docs only, same set |
| Answer-key assertion | `python scripts/verify_manifests.py` | all `testing-vaults/scale-*/` |
| Reproducibility | generator plus `git diff --no-index` | all `testing-vaults/` |
| Release zips | zip build plus SHA-pinned release action | all `testing-vaults/scale-*/`, at tag only |

## What CI does not do

CI does not judge vault design fidelity or README prose quality beyond lint; that is the job of the adversarial and integration reviews earlier in the ladder. CI does not lint or link-check vault note bodies, on purpose. CI does not tag or version; a maintainer creates the annotated tag, and the release workflow only reacts to it. CI does not commit anything, including zips.

## Running the gates locally

Contributors can and should run the correctness gates before opening a pull request, so CI confirms rather than discovers:

```
python scripts/verify_manifests.py                       # answer-key assertion
python scripts/generate_tester_vaults.py --out /tmp/regen
git diff --no-index testing /tmp/regen/testing           # reproducibility
```

The lint and link jobs mirror standard `markdownlint-cli` and `lychee`/`remark` invocations over the docs-only set. See [`AGENTS.md`](../../AGENTS.md) for the local validation quickstart and [`CLAUDE.md`](../../CLAUDE.md) for agent-specific notes.

## Related documents

- [`AGENTS.md`](../../AGENTS.md) - golden rules the gates enforce, including terminology, LF pinning, and the zip policy.
- [`CLAUDE.md`](../../CLAUDE.md) - Claude Code overlay and the rules that bite most often.
- [`operating-model.md`](../agentic/operating-model.md) - the verification ladder that CI sits at the bottom of.
- [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py) - the generator, source of truth for vault content and the shared parsing logic.
- `scripts/verify_manifests.py` - the answer-key recomputation the answer-key gate runs (delivered in E-01 Phase 3).
- Licensing: [`LICENSE-CODE`](../../LICENSE-CODE) (MIT, applies to `scripts/` and `.github/`) and [`LICENSE-CONTENT`](../../LICENSE-CONTENT) (CC0 1.0, applies to vault content).
