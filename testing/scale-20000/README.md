# TesterVault-20000

Synthetic Obsidian vault sized at ~20000 notes, built to test tag-curation
(and general) plugins. Part of the tiered TesterVault set (20 / 200 / 2000 / 20000).

## At a glance
- Target note count: ~20000
- Folders: 58 (including deep nesting)
- Unique tag tokens (incl. deliberate false positives): 2654
- Hierarchical tag tokens present: 32
- Valid hex-color tags present: 120
- Pure-numeric tokens present: 44
- Single-character tokens present: 16
- Most frequent tags: #daily (22400), #reference (8320), #idea (6257)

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

## Important parser note
In Obsidian, purely numeric tags (#2024) and all-digit hex (#123456) do NOT
register as tags, while hex-with-letters (#FF5733) and single chars (#a) DO.
The unique-token count above includes intentional false positives so you can
verify whether your plugin matches Obsidian's metadata cache or its own regex.

## Usage
Unzip, then in Obsidian choose "Open folder as vault" and select this folder.
Larger tiers take longer to index on first open.

## Provenance
Generated deterministically by generate_tester_vaults.py (fixed seed). The
script is the source of truth; this vault is reproducible output.
