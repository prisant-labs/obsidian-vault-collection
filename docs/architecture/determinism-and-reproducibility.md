# Determinism and Reproducibility

This is an explanation document (in Diataxis terms): it exists to help contributors and agents *understand* why the testing vaults are reproducible and how that guarantee is defended, not to walk you through a task. For the step-by-step "how do I regenerate a vault" recipe, see [AGENTS.md](../../AGENTS.md) under Common tasks.

## The guarantee

The developer testing vaults under `testing-vaults/scale-{20,200,2000,20000}` are a shipped, byte-identical reproducibility guarantee. Anyone who checks out the repository and runs the generator on any supported platform gets output that is **byte-for-byte identical** to what is committed. Not "equivalent," not "same tags in a different order" - identical bytes, so that `git diff` reports nothing.

This matters because the vaults exist to be an answer key. A plugin developer runs their tag parser against a vault and compares the result to the vault's `manifest.json` answer key. If the vault a developer downloaded could differ from the vault the manifest was computed against, the answer key would be untrustworthy. Determinism is what makes the answer key honest, and reproducibility is what lets CI prove the committed vaults still match the generator.

## Source of truth: generator, not vaults

The generator at [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py) is the single source of truth. The vault trees under `testing-vaults/` are **vendored output**: they are committed to git for convenience (so consumers can browse, clone, or `degit` without running Python), but they are not authored artifacts. They are a snapshot of what the generator produces.

The practical consequences:

- **Never hand-edit vault content.** A manual edit to a file under `testing-vaults/` is by definition a divergence from the generator, and the reproducibility gate will reject it. To change what a vault contains, change the generator and regenerate.
- **The generator owns the READMEs too.** Each vault's `README.md` is emitted by `write_readme(...)` from computed statistics, so it is part of the reproducible output, not a separately maintained file.
- **Diffs are the review surface.** When you change the generator, the regenerated diff *is* the change under review. A clean, intended diff is the evidence that your change did what you meant and nothing more.

## Seeding model

Determinism starts with pinning the pseudo-random number generator. The generator uses Python's `random` module seeded from two numbers:

- **Base seed: `2026`.** This is the default of the `--seed` argument in `main()`. It is a fixed constant; the committed vaults are the base-seed output.
- **Per-tier seed: `seed + size`.** Inside `generate_vault(...)`, the first line is `random.seed(seed + target)`, where `target` is the note count of the tier (20, 200, 2000, 20000). So scale-20 is generated under seed `2046`, scale-200 under `2226`, and so on.

Adding the tier size to the base seed keeps each tier's stream **independent yet reproducible**: the tiers do not share a single continuous RNG stream (so generating only `--sizes 200` produces the same scale-200 as a full run), and every tier is still a pure function of the pinned base seed. Given the same base seed and the same generator code, every tier reproduces exactly.

Because the whole output is a function of a shared, seeded RNG stream, **the order of random calls is load-bearing.** `pick_tags`, `note_body`, and the per-category loops each consume `random.sample` / `random.choice` / `random.random` draws in a fixed sequence. Reordering those calls, inserting a new draw earlier in the stream, or skipping one shifts every subsequent value and changes the whole vault. That is expected and fine when it is the intended change; it is a silent hazard when it is an accidental side effect of a refactor.

## Why LF line endings are pinned

Byte-identical output across platforms is impossible if git rewrites line endings per platform. On a naive checkout, Windows would materialize files with CRLF (`\r\n`) while Linux CI keeps LF (`\n`). Two defenses keep this from biting. First, the generator opens every output file with `newline="\n"` (see `write_note`, `write_manifest`, and `write_readme`), so Python emits LF on every platform rather than translating to the OS default. Second, `.gitattributes` pins LF so git never converts on checkout. Without the first, a Windows regeneration would write CRLF and differ byte-for-byte from a committed LF file; without the second, git could convert committed LF files to CRLF in a Windows working tree. Together they make the regenerated tree and the checked-out tree identical bytes on any platform.

[`.gitattributes`](../../.gitattributes) removes that variable by pinning LF for every text type the repo ships:

```
* text=auto eol=lf
*.md   text eol=lf
*.py   text eol=lf
*.json text eol=lf
*.yml  text eol=lf
*.yaml text eol=lf
```

`eol=lf` forces LF in the working tree on all platforms, so a Windows developer and Linux CI see the same bytes. Binary types (`*.zip`, `*.png`, `*.pdf`) are marked `binary` so they are never line-ending converted. Do not disable these attributes or add per-file overrides that reintroduce CRLF; the LF pin is part of the reproducibility contract, not a style preference.

## Known determinism hazards to guard

Seeding the RNG is necessary but not sufficient. Several ordering sources outside `random` can make output vary run-to-run or platform-to-platform. Guard all of these when changing the generator.

### 1. `os.walk` traversal order feeding README tie-breaks

`census_vault(root)` walks the vault with `os.walk` and accumulates tag counts. The README's "Most frequent tags" line then takes the top three. If ties among equal-count tags were broken by traversal order, and `os.walk` does not guarantee a stable order across filesystems or platforms, two tags with equal counts could swap positions in the top-3 depending on where the vault is generated, producing a one-line byte diff in the README with no change to the actual content.

This is guarded in the shipped generator: `census_vault` sorts subdirectories in place and iterates `sorted(files)`, and `write_readme` breaks ties with an explicit key (`sorted(items, key=lambda kv: (-kv[1], kv[0]))[:3]`) rather than relying on `Counter.most_common`. Keep the discipline: any code path that turns an unordered traversal into ordered output (READMEs, manifests, statistics) must sort explicitly.

### 2. Set iteration and `PYTHONHASHSEED`

Python `set` iteration order for string elements depends on hash values, and string hashing is randomized per process via `PYTHONHASHSEED`. Iterating a `set` of strings to drive output or to feed RNG calls is therefore nondeterministic **between runs on the same machine**, not just across platforms. The generator currently uses a `set` (`seen` in `build_hex_pools`) only for membership tests, never for iteration, which is safe. Keep it that way: never iterate a set of strings to produce vault content, ordering, or RNG input. If you need an ordered unique collection, sort it or use a list with an explicit dedupe.

### 3. Dict and sample ordering

Two related points:

- **Dicts are insertion-ordered (Python 3.7+), and the generator relies on that.** Structures like `SUB` (folder subtrees) are iterated in `build_folders`, and their insertion order is deterministic, so this is safe today. It stops being safe the moment a dict is built from an unordered source (for example, from a set comprehension, or from `**kwargs` merged in a nondeterministic order). Keep dict construction order explicit.
- **`random.sample` order is deterministic but call-order-sensitive.** `random.sample(pool, k)` returns a fixed sequence for a given RNG state, but the pool must itself be a stably ordered sequence (a list, not a set), and the call must happen at the same point in the RNG stream. Passing a set to `random.sample` was removed in modern Python precisely because it was nondeterministic; always sample from lists like `HIER`, `CLEAN`, `hexv`.

The unifying rule: **the only source of randomness is the seeded RNG. Every other ordering in the pipeline must be explicitly deterministic** (sorted, or insertion-ordered by construction). Any place where an unordered container (`set`, or a dict built from one) leaks into output order or RNG input is a latent reproducibility bug.

## How the reproducibility CI gate works

The reproducibility gate is the automated backstop that proves the committed vaults still equal the generator's output. Its contract is simple:

1. Regenerate into a throwaway location, for example:
   `python scripts/generate_tester_vaults.py --out /tmp/regen`
   (each tier is written to `/tmp/regen/scale-<n>`, mirroring `testing-vaults/scale-<n>`).
2. Diff the regenerated tree against the committed tree:
   `git diff --no-index testing /tmp/regen`
   (both roots hold `scale-*`, so this compares out-root to out-root; there is no nested `testing-vaults/` under the out-root).
3. **Fail the job on any difference.** A non-empty diff means the committed vaults and the generator disagree, which invalidates the answer keys until resolved.

This runs in CI on every pull request as one of the vault-content gates, alongside the answer-key assertion (`verify_manifests.py`, which recomputes each `manifest.json` field and fails on mismatch). Both the CI workflow and `verify_manifests.py` land in the CI phase of the current release; the commands above are the enforced contract they implement. The negative test for the gate is deliberate: hand-edit a single note or manifest field on a throwaway branch and confirm the corresponding job turns red with the specific difference named, then discard the branch. Note that CI regenerates on a single platform, so this gate proves same-platform reproducibility; cross-platform byte-identity additionally rests on the LF pin and the generator's explicit `newline="\n"` writes plus the determinism discipline above, not on CI re-running per platform.

Because vault note bodies intentionally contain malformed markdown and deliberately broken links (that is their purpose as edge cases), markdown lint and link-resolution gates run over documentation only. Vault content correctness is owned entirely by the answer-key and reproducibility gates, not by lint.

## The rule: regenerate and diff before every commit

This is the single operating rule that keeps the guarantee true:

> **Any change to the generator is followed by a regenerate plus diff before the commit that includes it.** Run `python scripts/generate_tester_vaults.py`, then inspect `git diff` over `testing-vaults/` and confirm the only differences are the ones you intended. Commit the generator change and the regenerated vault output together, so the tree is never in a state where the generator and its committed output disagree.

Corollaries:

- Regenerate the `manifest.json` answer keys in the same pass, so CI's answer-key assertion stays green.
- Run the generator twice and confirm byte-identical output (a local determinism smoke test) before trusting a change that touches ordering, hashing, or traversal.
- Never commit a generator change without its regenerated output, and never commit hand-edited vault content without a generator change that produces it.

## Related documents

- [AGENTS.md](../../AGENTS.md) - golden rules (source-of-truth, LF-only, answer-key honesty) and the regenerate/diff common task.
- [CLAUDE.md](../../CLAUDE.md) - Claude-specific overlay; restates that determinism is a guarantee and any generator change is followed by a reproducibility diff.
- [docs/agentic/operating-model.md](../agentic/operating-model.md) - the verification ladder that places CI reproducibility as the automated backstop under adversarial and integration review.
- [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py) - the generator itself: seeding in `generate_vault`, traversal in `tag_census`, and README emission in `write_readme`.

## A note on cited facts

The determinism mechanics above (seeding, LF pinning, traversal order, CI diff) are properties of this repository's own code and configuration and are verifiable directly in the cited files. Where the vaults encode Obsidian tag semantics - for example that a purely numeric token such as `#2024` is not a valid Obsidian tag while `#y2024` is - that claim is drawn from Obsidian Help and recorded in the project's verified-facts table; cite that source rather than asserting tag behavior from memory.
