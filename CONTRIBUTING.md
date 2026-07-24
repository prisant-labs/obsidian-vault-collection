# Contributing to the Obsidian Vault Collection

Thanks for considering a contribution. This repo ships three families of Obsidian vaults - deterministic, answer-keyed testing vaults for plugin developers, plus hand-authored methodology and role starters for end users - along with the generator, validators, and docs behind them. This file covers how to propose and land a change. For the full operating rules (golden rules, layout, common tasks) see `AGENTS.md`; that file is canonical and this one summarizes it for contributors.

## Ways to contribute

- **Report a bug**: a testing vault does not match its `manifest.json` answer key, a link is broken, the generator errors out, or the docs are wrong or unclear.
- **Propose a new edge case**: a tag shape, front matter oddity, or link pattern that a plugin author would want covered, added to the generator for an existing scale tier.
- **Fix or extend the generator**: `scripts/generate_tester_vaults.py` is the source of truth for everything under `testing-vaults/`.
- **Add or improve validators**: scripts that check manifest honesty, link resolution, or reproducibility.
- **Improve documentation**: this file, `AGENTS.md`, `docs/agentic/operating-model.md`, or per-vault READMEs (these are generator output, so change the generator, not the README directly).
- **Add or improve an authored vault**: follow `docs/guides/authoring-a-new-vault.md`.

## Repo layout

See `AGENTS.md` for the canonical layout and golden rules. In short:

```
testing-vaults/        deterministic testing vaults (scale-20, scale-200, scale-2000, scale-20000)
methodology-vaults/    hand-authored PKM methodology starters (PARA, Zettelkasten, Maps of Content, GTD)
role-vaults/           hand-authored role/domain starters (student, writer, researcher, software-developer)
scripts/    the generator and validation/orchestration scripts
docs/       published documentation
_local/     planning material (gitignored, not part of the product)
```

## Local setup

Requirements: Python 3.8 or later. The generator uses only the standard library, so there is nothing to install.

```
git clone <your fork or this repo>
cd obsidian-vault-collection
python3 --version   # confirm 3.8+
python3 scripts/generate_tester_vaults.py   # builds all four tiers into testing-vaults/
```

Obsidian itself is optional for contributing to the generator or docs. If you want to manually sanity-check a vault, open it in Obsidian via "Open folder as vault" and select a `testing-vaults/scale-*` folder.

## The contribution flow

1. **Fork** the repo (or create a branch directly if you have write access).
2. **Branch** with a descriptive name off the current working branch, not `main`. Per `AGENTS.md`, work lands on a working branch until a release is ready to tag.
3. **Make your change.**
   - If you touched the generator, regenerate all four tiers and diff the output to confirm the only differences are the ones you intended. Reproducibility is a shipped guarantee, so unexpected diffs are a signal something is wrong.
   - Never hand-edit files under `testing-vaults/`. If a vault needs to change, change the generator and regenerate.
4. **Regenerate manifests** if vault content changed, so each `manifest.json` answer key stays honest.
5. **Run local validators** before opening a PR. As the answer-key and validator work lands, this includes an answer-key assertion script (for example `python scripts/verify_manifests.py`, once published) alongside any lint or link checks available at the time.
6. **Commit** with an imperative subject line and a body that explains why, not just what. One logical change per commit where practical.
7. **Open a PR** describing the change and its motivation, linking any related issue.

## What CI checks

CI runs against every PR:

- **Lint**: style checks for Python and Markdown (docs and authored vaults).
- **Links**: internal links across docs and vault READMEs resolve to real files.
- **Answer-key assertion**: each vault's `manifest.json` matches what a reference pass over that vault actually produces.
- **Reproducibility**: regenerating from the committed seed reproduces the committed output byte-for-byte.
- **Typed-frontmatter schema**: required frontmatter fields are present and correctly typed in authored vaults (applies to methodology and role vault changes).
- **Privacy scan**: no real personal data in authored vault content (applies to methodology and role vault changes).
- **Structure check**: each authored vault opens as a vault - has a `README.md` and at least two Markdown notes (applies to authored vault changes).

## Review + merge

A maintainer reviews for fidelity, not just green CI: does the change preserve determinism, does it use the correct terminology, is the manifest still honest after the change. Expect review comments if a PR touches the generator without a regeneration diff attached. Merges land on the working branch; releases are tagged from there once a batch of changes is ready to ship.

## The golden rules

These come straight from `AGENTS.md` and are the fastest way to get a PR rejected if broken:

- **"Testing vaults," never "fixtures."** Do not introduce the word "fixture" anywhere in tracked files.
- **The generator is the source of truth.** Never hand-edit generated vault content; change the generator and regenerate.
- **Never commit zip archives.** Distribution zips are built in CI and attached to GitHub Releases. `*.zip` is gitignored.
- **LF line endings only.** `.gitattributes` pins LF so vault content is byte-identical across platforms.
- **Keep manifests honest.** If vault content changes, the manifest changes with it.

## Licensing

Code (`scripts/`, `.github/`) is MIT, per `LICENSE-CODE`. Vault content (`testing-vaults/`, `methodology-vaults/`, and `role-vaults/`) is CC0 1.0, per `LICENSE-CONTENT`. By submitting a PR you agree your contribution is licensed under the same terms as the part of the repo it touches.

A Developer Certificate of Origin (DCO) style sign-off is optional: you may add a `Signed-off-by: Your Name <you@example.com>` line to your commits to certify you have the right to submit the change under these licenses. It is not currently enforced by CI, but it is welcome.

Never commit real personal data. Sample content in testing vaults is fictional.
