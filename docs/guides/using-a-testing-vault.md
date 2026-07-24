# Using a Testing Vault

**Document type:** How-to (Diataxis). **Goal:** get one of this collection's testing vaults, open it in Obsidian, and assert your plugin's behavior against its `manifest.json` answer key.

**Audience:** plugin developers testing an Obsidian plugin against real parsing edge cases.

## 1. Pick a tier

Four scale tiers ship under `testing-vaults/`. Each tier has the same folder shape and the same mix of tag, link, and edge-case content, just scaled to a different note count, so you can test one feature at several sizes without changing anything else.

| Tier | Folder | Approx. notes | Use it for |
|---|---|---|---|
| Small | `testing-vaults/scale-20` | 20 | Fast iteration during development: a quick check that a parsing or curation feature runs correctly at all, small enough to read by eye. |
| Medium | `testing-vaults/scale-200` | 200 | Functional testing: enough folders, tags, and links to exercise real code paths without a slow index. |
| Large | `testing-vaults/scale-2000` | 2,000 | A size closer to what an active vault actually accumulates: confirms behavior holds once content is no longer trivially small. |
| X-Large | `testing-vaults/scale-20000` | 20,000 | Performance and stress testing: indexing time, graph rendering, and metadata-cache behavior under load. |

A reasonable default workflow: build and debug against Small, confirm correctness against Medium, then check Large and X-Large before you ship, so you catch both correctness bugs and scale regressions.

## 2. Get the vault

Either method gives you the same folder; pick whichever is more convenient.

**Option A: download the release zip.** Each shipped vault has one zip attached to its GitHub Release, named `testing-vaults-<tier>-v<version>.zip` (for example `testing-vaults-scale-2000-v0.1.0.zip`). Download it and unzip it. The archive is rooted so unzipping produces the vault folder directly, ready to open.

**Option B: `degit` just that folder.** If you do not want the whole repository, pull a single tier:

```
npx degit <owner>/obsidian-vault-collection/testing-vaults/scale-2000 scale-2000
```

Replace `<owner>` with this repository's GitHub organization or username, and `scale-2000` with whichever tier you picked. `degit` copies the folder without git history, which is faster than cloning the whole repository for a one-vault test.

## 3. Open it as a vault in Obsidian

In Obsidian, choose **Open folder as vault** and select the folder you downloaded or degited. Any folder can be opened as a vault this way; Obsidian needs no marker file and generates its own `.obsidian/` configuration on first open. Larger tiers take longer to index the first time you open them.

## 4. Read manifest.json

Every shipped testing vault carries a `manifest.json` in its root: this is the answer key. It records what the generator produced, so your plugin or test suite has an exact value to check itself against instead of eyeballing the vault. The exact operational definition of each field lives in [`docs/architecture/answer-key-schema.md`](../architecture/answer-key-schema.md).

| Field | Meaning |
|---|---|
| `noteCount` | Total number of markdown notes in the vault. |
| `expectedTagCount` | Number of unique tag tokens Obsidian's own metadata cache registers as tags. This applies Obsidian's actual tag rule, not a naive scan; see step 5 below. |
| `rawRegexTagCount` | Number of unique tag-shaped tokens a naive `#([\w/-]+)` regex would match, with no rule applied. Deliberately larger than `expectedTagCount`: the gap is the false positives (pure numbers, all-digit hex codes, URL fragments) this vault plants on purpose. |
| `linkCount` | Total count of internal links generated across the vault's notes. |
| `seed` | The RNG seed used to generate this tier: the base seed (`2026`) plus the tier's note-count target. For example, scale-200 is seeded `2226`, scale-2000 is seeded `4026`. |
| `generatorVersion` | Which version of `scripts/generate_tester_vaults.py` produced this vault, so you can confirm the vault content and its manifest came from the same generator run. |
| `configHash` | A hash of the serialized generation configuration, so you can detect a change in generation parameters independent of the generator's version string. |
| `vaultVersion` | This vault's own SemVer, matching the version embedded in its release zip name (`testing-vaults-<tier>-v<vaultVersion>.zip`). |

## 5. Assert against expectedTagCount, not the raw regex count

This is the fact that matters most if you are testing a tag-parsing or tag-curation plugin: **assert against `expectedTagCount`, not `rawRegexTagCount`.**

Obsidian's own tag rule: "Tags must contain at least one non-numerical character. For example, #1984 isn't a valid tag, but #y1984 is." (Obsidian Help; also recorded in this project's verified-facts table under gitignored planning material, `_local/2026-07-01_claude-research_implement-obsidian-vault-collection.md`.) Concretely, that rule means:

- Purely numeric tags, like `#2024`, do not register as tags in Obsidian.
- All-digit hex-looking tags, like `#123456`, likewise do not register. This follows from the same rule but is not spelled out as its own worked example in Obsidian's documentation, so treat it as inferred rather than a directly stated fact (medium confidence, not high).
- Hex tags that contain at least one letter, like `#FF5733`, do register.
- Single-character tags, like `#a`, do register.

This testing vault plants both sides of that line on purpose, concentrated in `09-EdgeCases/hex`, `09-EdgeCases/numeric`, and `09-EdgeCases/single-char`. If your plugin reads tags the way Obsidian's metadata cache does, your count should land on `expectedTagCount`. If it instead counts every `#token`-shaped string with a regex, it will land closer to `rawRegexTagCount`, and the difference between the two tells you exactly which tokens your plugin is wrongly treating as tags, or wrongly excluding.

## See also

- [`AGENTS.md`](../../AGENTS.md) - golden rules, layout, and the determinism guarantee behind these vaults (content changes come from the generator, never a hand-edit).
- [`docs/architecture/repository-structure.md`](../architecture/repository-structure.md) - full per-vault folder shape, including what each `09-EdgeCases/` subfolder is for.
- [`docs/architecture/determinism-and-reproducibility.md`](../architecture/determinism-and-reproducibility.md) - how the seed and reproducibility guarantee work in detail.
- [`docs/ci/ci-plan.md`](../ci/ci-plan.md) - how CI recomputes and asserts every `manifest.json` field.
- [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py) - the generator itself, the source of truth for every tier.
- [`LICENSE-CONTENT`](../../LICENSE-CONTENT) - CC0 1.0, covering vault content, so you can copy or adapt these vaults freely.
