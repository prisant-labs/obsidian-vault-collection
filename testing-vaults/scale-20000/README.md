# scale-20000

Synthetic Obsidian vault sized at ~20000 notes, built to test tag-curation
(and general) plugins. Part of the tiered scale testing vaults (20 / 200 / 2000 / 20000).

## What this vault is
This is deterministic, synthetic content: not real notes. It exists so a plugin
(especially a tag-parsing or tag-curation plugin) has a fixed, known input to run
against, with a machine-readable answer key in manifest.json. Every file here is
output of scripts/generate_tester_vaults.py; nothing is hand-authored, and the
vault is regenerated rather than edited.

## At a glance
- Target note count: ~20000
- Notes (excludes template and this README): 20000
- Folders: 58 (including deep nesting)
- Expected tag count (Obsidian metadataCache semantics): 2609
- Raw regex tag count (naive scan, incl. false positives): 2661
- Wikilinks (total): 20000
- Unique display tokens (frontmatter + inline, no glued fragments): 2653
- Hierarchical tag tokens present: 32
- Valid hex-color tags present: 120
- Pure-numeric tokens present: 44
- Single-character tokens present: 16
- Most frequent tags: #daily (22400), #reference (8320), #idea (6257)

## Scaffolding and folder overview
The same folder shape is used at every scale tier, so a given relative path means
the same thing at 20 notes and at 20000.
- 00-Inbox, 01-Projects, 02-Areas, 03-Resources, 04-Daily, 05-Meetings,
  06-Literature, 07-People, 08-Archive: ordinary PARA-style content areas, with
  nested subfolders and a few deliberately deep paths.
- 06-Templates: a single template note that curation tools are expected to exclude.
- 09-EdgeCases: the tag-parsing edge cases, in five subfolders - hex, numeric,
  single-char, urls, orphans.
- Misc and Junk, _attachments: catch-all and attachment folders a real vault grows.

## Note composition
Each note has YAML frontmatter tags plus a richer body: a heading, 3-5
paragraphs of filler, an inline-tag line, a links section, and a hex color
sample. Roughly 30% of notes also carry a misspelled tag.

## Allocation (approximate, this tier)
- Standard notes: 10000
- Daily notes (carry high-frequency #daily): 2400
- Hex-color notes (09-EdgeCases/hex): 2000
- Pure-numeric notes (09-EdgeCases/numeric): 1000
- Single-char notes (09-EdgeCases/single-char): 1000
- URL-fragment notes (09-EdgeCases/urls): 1200
- Orphan-tag notes (09-EdgeCases/orphans): 2400

## Tag edge cases included
- Hierarchical tags up to 4 levels: project/active/2025, area/health/fitness/strength, topic/ai/llm/local, status/inprogress/blocked
- Misspelled tags: recieve, seperate, definately, maintainance, plus misspelled hierarchical (projcet/active, aera/health, topci/ai/llm)
- Hex-color tags: valid (#FF5733), 3-char shorthand attempts, all-digit hex (invalid in Obsidian), and CSS-context colors that should NOT parse
- Pure numeric tags (#2024, #42, #404): Obsidian ignores these, but naive regex parsers catch them
- Single-character tags (#a, #x, #1, #_)
- URL # fragments (plain, markdown links, code spans) as false-positive bait
- Orphan tags: each used in exactly one note
- A template note in 06-Templates/ that curation tools usually exclude

## How to use it
- Open as a vault: in Obsidian choose "Open folder as vault" and select this
  folder. Larger tiers take longer to index on first open.
- Pull just this folder with degit, without cloning the whole repository:
  `npx degit prisant-labs/obsidian-vault-collection/testing-vaults/scale-20000`
- Or download the release zip `testing-vaults-scale-20000-v0.1.0.zip`
  from the GitHub Release and unzip it; it unpacks straight to this vault folder.

## Context primer and parser caveat
This vault deliberately plants tokens on both sides of Obsidian's tag rule. In
Obsidian, a tag must contain at least one non-numerical character: purely numeric
tags (#2024) and all-digit hex (#123456) do NOT register, while hex-with-letters
(#FF5733) and single chars (#a) DO. URL fragments (docs#installation) and code
spans (`color:#fff`) are not tags either. manifest.json records both counts:
expectedTagCount (what Obsidian's metadataCache registers) and rawRegexTagCount
(what a naive #token scan matches). Assert your plugin against expectedTagCount;
the gap between the two is exactly the false positives this vault plants.

Source note: the Obsidian tag rule stated above is drawn from Obsidian Help and
recorded in this project's verified-facts table; it is not asserted from memory.
The counts in this README and in manifest.json are computed by the generator and
recomputed by CI, so they stay honest against the content.

## Version and changelog
- vaultVersion: 0.1.0
- generatorVersion: 1.0.2
- Obsidian version tested against: not verified in-app (generated content) (2026-07-21)

### 0.1.0 - 2026-07-21
- Initial generated release of the scale-20000 testing vault, including its
  manifest.json answer key (noteCount, expectedTagCount, rawRegexTagCount,
  linkCount, seed, generatorVersion, configHash, vaultVersion).

## Provenance
Generated deterministically by scripts/generate_tester_vaults.py at the pinned
base seed. The script is the source of truth; this vault is reproducible output.
Do not hand-edit: change the generator and regenerate.
