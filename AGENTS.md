# AGENTS.md

Operating instructions for any AI agent (or human) working in this repository. Open-standard file; Claude-specific notes are in `CLAUDE.md`, which overlays this.

## What this repo is

A single, openly licensed collection of Obsidian vaults serving two audiences:

- **Developer testing vaults** (`testing-vaults/`): deterministic, answer-keyed vaults for testing Obsidian plugins against real parsing edge cases. The differentiator.
- **End-user starter vaults** (`methodology-vaults/`, `role-vaults/`): hand-crafted PKM methodology and role starters.

All three vault families have shipped: testing vaults (`testing-vaults/`), methodology vaults (`methodology-vaults/`), and role vaults (`role-vaults/`). See `docs/ARCHITECTURE.md` for the system view and `docs/agentic/operating-model.md` for how agents collaborate on this repo.

## Golden rules (do not violate)

1. **Terminology: "testing vaults", never "fixtures."** This is a hard project rule. Do not introduce the word "fixture" anywhere in tracked files.
2. **The generator is the source of truth.** `testing-vaults/` vaults are deterministic output of `scripts/generate_tester_vaults.py` (base seed 2026). Never hand-edit generated vault content. To change a vault, change the generator and regenerate.
3. **After any generator change, regenerate and diff.** Run the generator and confirm the only differences are the ones you intended. Reproducibility is a shipped guarantee.
4. **Never commit zip archives.** Distribution zips are built in CI and attached to GitHub Releases. `*.zip` is gitignored; keep it that way.
5. **LF line endings only.** `.gitattributes` pins LF so vault content is byte-identical across platforms. Do not introduce CRLF; do not disable the attribute.
6. **Answer keys must stay honest.** Every testing vault carries a `manifest.json` answer key. If you change vault content, the manifest must be regenerated so CI's assertion passes.
7. **No em dashes or en dashes** in any file (project-wide writing rule). Use " - ", commas, or restructured sentences.

## Layout

```
testing-vaults/            deterministic testing vaults (scale-20, scale-200, scale-2000, scale-20000)
methodology-vaults/        hand-authored PKM methodology starters (PARA, Zettelkasten, Maps of Content, GTD)
role-vaults/               hand-authored role/domain starters (student, writer, researcher, software-developer)
scripts/            the generator and validation/orchestration scripts
docs/               published documentation (architecture, guides, ci, agentic, decisions)
.github/            CI workflows, issue/PR templates
_local/             planning + working material (gitignored; not part of the product)
LICENSE-CODE        MIT (applies to scripts/ and .github/)
LICENSE-CONTENT     CC0 1.0 (applies to vault content under testing-vaults/, methodology-vaults/, and role-vaults/)
```

## Common tasks

**Regenerate all testing vaults:**

```
python scripts/generate_tester_vaults.py
```

Writes to `testing-vaults/scale-<n>/`. Base seed is 2026; per-tier seed is `seed + size`.

**Regenerate specific tiers:**

```
python scripts/generate_tester_vaults.py --sizes 20 200
```

**Validate locally:**

```
python scripts/verify_manifests.py       # answer-key assertion
```

**Open a vault:** in Obsidian, "Open folder as vault" and select a `testing-vaults/scale-*` folder.

## Adding or changing a vault

1. Testing vaults: change the generator, regenerate, confirm the diff, regenerate the manifest.
2. Starter vaults (methodology/role): follow `docs/guides/authoring-a-new-vault.md` and the per-vault README schema.
3. Run local validators. Open a PR. CI runs lint, link resolution, answer-key assertion, and reproducibility. A maintainer reviews for fidelity before merge.

## Commit conventions

- Imperative subject line; body explains *why*, not just what.
- One logical change per commit where practical.
- Work lands on a working branch, not `main`, until a release is ready to tag.
- Include the Co-Authored-By trailer for agent-authored commits.

## Licensing

Code (`scripts/`, `.github/`) is MIT (`LICENSE-CODE`); vault content and documentation prose are CC0 1.0 (`LICENSE-CONTENT`). Methodology and role names are descriptive references, not endorsements; cite the canonical source and state independence. Never commit real personal data - sample content is fictional.
