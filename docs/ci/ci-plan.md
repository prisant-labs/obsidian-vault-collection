# CI Plan

Reference and rationale for continuous integration in this repository: the gates, the tools that run them, the events that trigger them, and why each is scoped the way it is. Audience is maintainers and agents. For the golden rules these gates enforce, read [`AGENTS.md`](../../AGENTS.md); for the Claude Code overlay, read [`CLAUDE.md`](../../CLAUDE.md); for how CI sits in the wider verification ladder, read [`operating-model.md`](../agentic/operating-model.md).

## Where this comes from

The gate set began with the E-01 (v0.1 testing vault foundation) implementation plan and grew a second lane when the authored vault families landed (E-02 methodology starters, E-03 role starters). That planning material is internal and lives in the gitignored `_local/` tree; this document is the published, tracked description of the same design. CI is the automated backstop at the bottom of the verification ladder in [`operating-model.md`](../agentic/operating-model.md): self-check, then adversarial review, then integration review, then CI. Nothing reaches CI expecting CI to be the first reader.

## One gate set, two entry points

CI is defined in three workflow files under `.github/workflows/`, but there is only one set of gates.

| File | Trigger | Role |
|------|---------|------|
| `gates.yml` | `workflow_call` (reusable) | The single source of truth: defines all seven gate jobs. Runs nothing on its own. |
| `validate.yml` | `push`, `pull_request` | Calls `gates.yml`. The branch-and-pull-request path. |
| `release.yml` | `push` of a `v*` tag | Calls `gates.yml` first (as a `needs:` dependency), then builds and publishes the release. |

Extracting the gates into a reusable workflow means the branch path and the release path run identical checks and cannot drift. The release job that has permission to publish assets does not start until every gate is green on the exact tagged commit, so a tag on a broken, unreproducible, or privacy-violating commit never produces a published Release. Python is pinned to 3.12 everywhere the gates run, to match the interpreter the committed testing vaults were generated with, since reproducibility depends on a stable random sequence.

## Design principles

Four decisions shape the whole CI surface.

1. **Lint and link checks cover documentation and the authored vault families, never the generated testing vaults.** Testing vaults deliberately contain malformed Markdown and links that do not resolve. That breakage is the product: it is the parser bait a plugin developer tests against. Linting it would produce permanent false failures or a growing wall of suppressions that drowns the real signal. Correctness of testing vault content is guaranteed instead by the answer-key and reproducibility gates, whose authority is each vault's `manifest.json`. This is the resolution recorded as E-01 plan decision D1 (docs-plus-authored lint scope).

2. **Third-party actions are pinned to commit SHAs.** Every non-first-party action reference is pinned to a full commit SHA, not a floating tag like `@v2`. A mutable tag can be repointed at new code after review; a SHA cannot. This matters most for the release action, which runs with `contents: write`.

3. **Zips are never committed.** Distribution archives are built in CI and attached to GitHub Releases only. `*.zip` is gitignored and `.gitattributes` marks it binary. Committing zips would bloat history irreversibly with binary blobs and create a second, drift-prone source of truth beside the vault folders. This is recorded in [ADR-0003](../decisions/0003-zips-are-ci-built-release-artifacts.md).

4. **The release path enforces the same gates as the branch path.** Publishing is gated on the full gate set passing on the tagged commit, through the shared `gates.yml`. There is no lighter "release-only" check that could let an unvalidated commit ship.

## The seven gates

`gates.yml` runs seven independent jobs, so a failure names the exact gate. Two guard the generated testing lane, three the authored lane, and two span documentation and authored vaults.

1. **Answer-key assertion** (testing lane) - `python scripts/verify_manifests.py`. Walks each `testing-vaults/scale-*/` folder and recomputes the four counted fields (`noteCount`, `expectedTagCount`, `rawRegexTagCount`, `linkCount`) by importing the generator's own census rather than reimplementing it, then compares each against that vault's `manifest.json` and exits non-zero on any mismatch. `expectedTagCount` follows Obsidian's rule that a tag must contain at least one non-numeric character (`#1984` is not a valid tag, `#y1984` is), while `rawRegexTagCount` is a naive `#\S+` census kept alongside it to document the difference.

2. **Reproducibility** (testing lane) - the generator plus a git diff. Regenerates `testing-vaults/` from the pinned seed and requires it byte-identical to the committed content; any diff, or an added or removed file, fails the job. A hand-edit to a generated note, or a generator change not followed by a regenerate, shows up here. The LF pin in `.gitattributes` keeps a Windows developer checkout and the Linux runner byte-identical.

3. **Typed-frontmatter schema** (authored lane) - `python scripts/validate_frontmatter.py`. Validates each authored vault's key note type against a per-vault schema registry keyed by vault path: allowed enum values, `YYYY-MM-DD` date fields, and the fields a governed key note must carry (a typed-but-empty note fails rather than silently dropping out of the vault's saved views).

4. **Privacy** (authored lane) - `python scripts/scan_privacy.py`. Fails on likely-real personal data: emails outside the reserved documentation domains (`example.com` and the like) and phone numbers outside the reserved 555-01xx range. It scans every text file the vault ships, including `.base` saved views and `.canvas` files, and does not strip code spans, so contact data hidden in a snippet or a saved view is caught rather than published.

5. **Structure** (authored lane) - each authored vault opens as a vault: it has a `README.md` and at least two Markdown notes.

6. **Markdown lint** (docs and authored vaults) - `npx markdownlint-cli2@0.23.1` over documentation and the authored vault families per `.markdownlint-cli2.jsonc`. Generated `testing-vaults/` content is excluded (see principle 1).

7. **Link resolution** (docs and authored vaults) - `python scripts/check_links.py`. Resolves relative Markdown links (docs and authored vaults) and `[[wikilinks]]` (authored vaults) to real targets. Resolution is local only, no network fetches, so the gate is deterministic. `testing-vaults/` content is excluded.

## The release workflow

`release.yml` triggers on a pushed tag matching `v*`. Tagging is a deliberate human action; the workflow reacts to it.

It first runs the full gate set (`gates.yml`). Only if every gate passes does the build-and-release job run. For each vault across all three families it builds one zip, rooted so unzipping yields the vault folder directly:

- `testing-vaults-<vault>-v<version>.zip`, version from `manifest.json`.
- `methodology-vaults-<slug>-v<version>.zip` and `role-vaults-<slug>-v<version>.zip`, version from a `vaultVersion:` line in each vault's `README.md`.

It extracts the release notes from the matching `CHANGELOG.md` section and attaches the zips and notes to the GitHub Release via a SHA-pinned release action, configured with `fail_on_unmatched_files: true` so a build that produced no zips fails rather than silently creating an empty release. The zips exist only as Release assets and transient runner files; none is committed.

## Trigger summary

| Event | Workflow | What runs |
|-------|----------|-----------|
| `push` to any branch | validate | all seven gates (via `gates.yml`) |
| `pull_request` | validate | the same seven gates |
| `push` of a `v*` tag | release | the seven gates, then build and publish per-vault zips |

## Tooling summary

| Gate | Tool | Scope |
|------|------|-------|
| Answer-key | `python scripts/verify_manifests.py` | `testing-vaults/scale-*` |
| Reproducibility | generator plus `git diff` | `testing-vaults/` |
| Frontmatter | `python scripts/validate_frontmatter.py` | `methodology-vaults/`, `role-vaults/` |
| Privacy | `python scripts/scan_privacy.py` | authored vaults (`.md`, `.base`, `.canvas`) |
| Structure | shell (`README.md` plus at least two notes) | each authored vault |
| Markdown lint | `markdownlint-cli2@0.23.1` | docs plus authored vaults |
| Link resolution | `python scripts/check_links.py` | docs plus authored vaults |
| Release zips | `zip` plus SHA-pinned `softprops/action-gh-release` | all families, at tag only |

## What CI does not do

CI does not judge vault design fidelity or README prose quality beyond lint; that is the job of the adversarial and integration reviews earlier in the ladder. It does not lint or link-check generated testing vault content, on purpose. It does not tag or version; a maintainer creates the annotated tag, and the release workflow only reacts to it. It does not commit anything, including zips.

## Running the gates locally

Run the gates before opening a pull request, so CI confirms rather than discovers:

```
python scripts/verify_manifests.py                              # answer-key
python scripts/generate_tester_vaults.py --out /tmp/regen
git diff --no-index testing-vaults /tmp/regen                   # reproducibility
python scripts/check_links.py                                   # links
python scripts/validate_frontmatter.py                          # frontmatter
python scripts/scan_privacy.py                                  # privacy
npx --yes markdownlint-cli2                                     # lint
```

See [`scripts/README.md`](../../scripts/README.md) for what each script does.

## Related documents

- [`AGENTS.md`](../../AGENTS.md) - golden rules the gates enforce, including terminology, LF pinning, and the zip policy.
- [`CLAUDE.md`](../../CLAUDE.md) - Claude Code overlay and the rules that bite most often.
- [`operating-model.md`](../agentic/operating-model.md) - the verification ladder that CI sits at the bottom of.
- [`scripts/README.md`](../../scripts/README.md) - the tooling index.
- [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py) - the generator, source of truth for testing vault content and the shared census logic.
- Licensing: [`LICENSE-CODE`](../../LICENSE-CODE) (MIT, applies to `scripts/` and `.github/`) and [`LICENSE-CONTENT`](../../LICENSE-CONTENT) (CC0 1.0, applies to vault content).
