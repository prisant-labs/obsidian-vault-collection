# Answer-Key Schema (`manifest.json`)

**Document type:** Reference (Diataxis). Every testing vault under `testing-vaults/scale-<n>/` ships a `manifest.json` in its root: the machine-readable answer key a plugin developer asserts against, and the contract CI re-derives and enforces. This page defines each field precisely enough that an independent implementation could reproduce it.

The definitions below are not aspirational: they describe exactly what [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py) computes, and CI's `verify_manifests.py` recomputes the same values by importing the generator's own census functions (not a reimplementation), so the generator and the checker cannot drift.

## Example

`testing-vaults/scale-20/manifest.json` (keys are emitted sorted):

```json
{
  "configHash": "c333ab0c26a9096bdf6305713601783d4dab8efce298d52692def5ce1964d4d1",
  "expectedTagCount": 65,
  "generatorVersion": "1.0.0",
  "linkCount": 20,
  "noteCount": 20,
  "rawRegexTagCount": 96,
  "seed": 2046,
  "vaultVersion": "0.1.0"
}
```

## Fields

| Field | Type | Summary |
|-------|------|---------|
| `noteCount` | integer | Counted markdown notes in the vault. |
| `expectedTagCount` | integer | Unique tags that register under Obsidian's metadataCache semantics. |
| `rawRegexTagCount` | integer | Unique tokens a naive regex matches (superset of expected). |
| `linkCount` | integer | Total wikilink occurrences across counted notes. |
| `seed` | integer | The per-tier RNG seed used. |
| `generatorVersion` | string | Version of the generator that produced this vault. |
| `configHash` | string | SHA-256 of the serialized generation config. |
| `vaultVersion` | string | The vault's own SemVer (also its release-zip version). |

## Operational definitions

These are the exact rules. "Counted notes" everywhere means: every file whose name ends in `.md`, found by walking the vault tree, **excluding exactly two filenames**, `note-template.md` and `README.md`. The README exclusion is load-bearing: the generator computes the census before it writes `README.md`, so excluding it by name keeps the generator-time count equal to the CI verify-time count (when the README exists on disk).

### `noteCount`

The number of counted notes (as defined above). Both the template note and the vault's own README are excluded.

### `expectedTagCount`

The number of **unique** tokens that register as tags under Obsidian's metadataCache semantics. A token is collected from:

- frontmatter `tags:` list items, and
- inline `#token` occurrences in note bodies where `#` is not glued to a preceding non-space character (negative lookbehind `(?<!\S)`), after inline code spans have been stripped.

The lookbehind and code-span stripping exclude URL fragments (`docs#installation`) and code-span fragments (`` `color:#fff` ``). A collected token then counts only if it contains at least one non-numerical character. This encodes Obsidian's documented rule: "Tags must contain at least one non-numerical character. For example, #1984 isn't a valid tag, but #y1984 is." (Obsidian Help, recorded in the project's verified-facts table.) So `#2024` and all-digit hex like `#123456` do not count; `#FF5733` and `#a` do.

### `rawRegexTagCount`

The number of **unique** tokens a naive parser matches: the union of all frontmatter `tags:` list items and every `#([\w/-]+)` match anywhere in note bodies, with no lookbehind, no code-span stripping, and no validity filter. It therefore includes the deliberate false positives (pure-numeric, all-digit hex, URL fragments, code-span fragments). By construction this set is a superset of the expected set, so `rawRegexTagCount >= expectedTagCount` always holds. The gap between the two is exactly the false-positive surface a plugin author wants to confirm their plugin excludes.

### `linkCount`

The **total** number of `[[wikilink]]` occurrences (regex `\[\[([^\]\n]+?)\]\]`) across all counted notes. This is a total, not a unique count. In the current generator each counted note body emits exactly one `[[...]]-related` link and the template and README emit none, so `linkCount == noteCount` by construction; that identity is a property of today's generator, not part of the schema contract.

### `seed`

The per-tier RNG seed actually used: the base seed (`2026`) plus the tier's note-count target. So scale-20 uses `2046`, scale-200 uses `2226`, scale-2000 uses `4026`, scale-20000 uses `22026`.

### `generatorVersion`

The `GENERATOR_VERSION` constant in the generator (currently `"1.0.0"`). Bump it on any change that alters generated output or the manifest schema, so a vault and its manifest can be traced to one generator revision.

### `configHash`

SHA-256 hex of a stable serialization (`json.dumps(..., sort_keys=True, separators=(",",":"))`) of the generation config that affects output: at least `generatorVersion`, `seed`, `size`, and the structural constants (folder tree, tag pools, filler, orphan words, hot tag, hex pool). It lets a consumer detect a change in generation parameters independently of the version string.

### `vaultVersion`

The vault's own SemVer (`VAULT_VERSION`, currently `"0.1.0"`). It also names the release zip: `testing-vaults-<tier>-v<vaultVersion>.zip`.

## How CI enforces this

`verify_manifests.py` (lands in the CI phase of v0.1.0) walks each `testing-vaults/scale-*/`, imports and calls the generator's census functions to recompute `noteCount`, `expectedTagCount`, `rawRegexTagCount`, and `linkCount`, and asserts each equals the committed `manifest.json`. A mismatch fails the build with the differing field named. Because the checker reuses the generator's functions rather than a parallel regex, the answer key cannot silently drift from the code that produced it. See [`docs/ci/ci-plan.md`](../ci/ci-plan.md).

## Related documents

- [Using a testing vault](../guides/using-a-testing-vault.md) - how a developer asserts against these fields.
- [Determinism and reproducibility](determinism-and-reproducibility.md) - why the counts are stable enough to be an answer key.
- [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py) - `census_vault`, `build_manifest`, and `write_manifest` are the source of truth.
