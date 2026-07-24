# For Plugin Developers: Why These Testing Vaults Exist

**Document type:** Explanation (Diataxis). **Goal:** understand why this repository's testing vaults exist, what they cover today, and how the answer-key idea is meant to work.

**Audience:** plugin developers who want the reasoning behind the `testing-vaults/` family, not the operating steps.

If you build an Obsidian plugin that touches tags, links, frontmatter properties, Bases, or Canvas, you eventually have to answer a question your unit tests cannot answer for you: does my plugin agree with what Obsidian itself does on the edge cases? This guide explains why the `testing-vaults/` family in this repository exists, what it covers today, and how the answer-key idea is meant to work once you are testing against it.

This is an explanation document, not a step-by-step how-to. For the mechanics of picking a tier, getting a vault, and asserting against its answer key, see [`docs/guides/using-a-testing-vault.md`](using-a-testing-vault.md). For the full per-vault folder map, see [`docs/architecture/repository-structure.md`](../architecture/repository-structure.md).

## The problem: no deterministic, answer-keyed test corpus

Plugin developers who need to validate parsing logic (tag extraction, link resolution, frontmatter property handling, and eventually Bases queries and Canvas files) have historically had two options, and both are weak:

- **Hand-roll a few sample notes.** Fast to write, but ad hoc: there is no shared baseline across projects, no documented edge-case coverage, and no way to know whether your sample notes actually exercise the cases that break naive parsers.
- **Test against your own real vault.** Realistic, but not reproducible or shareable: it changes over time, it is not deterministic, and it usually is not annotated with what the "correct" answer is supposed to be for any given note.

Neither option gives you a corpus that is both deterministic (the same input every time, for every contributor and every CI run) and answer-keyed (a machine-readable statement of what the correct output should be, so you can assert against it instead of eyeballing it). That combination, deterministic generation plus a ground-truth answer key, is what this repository's testing vaults are built to provide.

Vault content in this repository is licensed CC0 1.0 (see [`LICENSE-CONTENT`](../../LICENSE-CONTENT) at the repo root), specifically so you can vendor a testing vault directly into your own plugin's test suite without an attribution requirement.

## What the testing family covers today

The current release, v0.1.0, ships four scale-tier testing vaults under `testing-vaults/` (`scale-20`, `scale-200`, `scale-2000`, `scale-20000`), each generated deterministically by [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py) from a fixed base seed (2026; the per-tier seed is the base seed plus the tier's note-count target). Because the generator is the source of truth, every tier can be reproduced byte-for-byte by re-running it, and any hand-edit to vault content is, by project rule, a bug to be fixed by changing the generator instead. The full mechanics of that guarantee, seeding, LF pinning, and the ordering hazards that could break it, are covered in [`docs/architecture/determinism-and-reproducibility.md`](../architecture/determinism-and-reproducibility.md).

The four tiers share the same folder structure and edge-case design (mapped in full in [`docs/architecture/repository-structure.md`](../architecture/repository-structure.md)), so you can validate correctness at a small size and then check performance and stability at larger sizes without changing what you are testing for. Every note combines YAML frontmatter tags with a body built from a heading, a few paragraphs, an inline-tag line, a links section, and a hex-color sample, and each tier reserves a `09-EdgeCases` folder for the tag-parsing edge cases below.

### Why these specific edge cases

The edge cases are not random filler; each one exists because it is a documented or well-known way a tag parser diverges from what Obsidian itself does:

- **Hierarchical tags**, nested up to four levels deep (for example `project/active/2025` or `topic/ai/llm/local`), because nested-tag handling is a common place plugins special-case incorrectly.
- **Misspelled tags**, including misspelled hierarchical tags, to test fuzzy or typo-tolerant matching without those typos being mistaken for intentional new tags.
- **Hex-color tags**, both valid (letters plus digits, such as `#FF5733`) and all-digit (such as `#123456`), plus three-character shorthand attempts, as deliberate false-positive bait: a color code looks tag-shaped to a regex but is not always a tag Obsidian recognizes.
- **Pure-numeric tokens** (such as `#2024` or `#42`), which a naive regex parser will happily match but which are not valid Obsidian tags (see the rule below).
- **Single-character tokens** (such as `#a` or `#x`), which are valid tags despite their brevity, a boundary naive length-based filtering can get wrong.
- **URL fragments** in plain text, markdown links, and code spans (for example `example.com/page#section`), included as false-positive bait for parsers that match on any bare `#` character regardless of context.
- **Orphan tags**, each used in exactly one note, to test how a plugin handles low-frequency tokens rather than only the high-frequency common case.
- **A template note** inside the templates folder, which curation tools are generally expected to exclude from their tag census, a common oversight when a plugin walks every markdown file indiscriminately.

### What Obsidian actually does with these tokens

The load-bearing rule behind the numeric and hex cases is documented, not assumed. Per Obsidian's official help: "Tags must contain at least one non-numerical character. For example, #1984 isn't a valid tag, but #y1984 is." ([Obsidian Help, Tags](https://help.obsidian.md/tags); also recorded in this project's verified-facts table under gitignored planning material, `_local/2026-07-02_strategy-brief_obsidian-vault-collection.md`, not shipped in a public clone). That rule is why a purely numeric token such as `#2024` does not register as a tag in Obsidian's own metadata cache, even though a `#\S+`-style regex will match it every time.

The all-digit hex case (`#123456`) follows from that same rule by inference rather than being called out as its own documented example, so treat it as a reasonable extrapolation to verify against your installed Obsidian build, not as separately confirmed canon (medium confidence, not high). This is exactly the kind of gap the answer-key idea below is meant to close: instead of every plugin author re-deriving or re-guessing the rule, the vault's answer key states the verdict for each token once, so you can assert against it directly.

The practical test this setup enables: run your plugin's parser over a tier, then compare its tag count and per-token verdicts to what Obsidian's own `app.metadataCache` would report. If your plugin's count is higher than the metadata-cache count, it is probably matching on raw regex rather than Obsidian's actual tag rule, and the edge-case folder tells you exactly which tokens are causing the drift.

## The answer-key idea: assert against ground truth, not against a guess

A testing vault is only as useful as your ability to check your plugin's output against it programmatically. The answer-key idea is that every testing vault carries a `manifest.json` alongside its `README.md`: a machine-readable ground truth, produced by the same deterministic generator run that produced the vault content, stating things like note counts, the tag count Obsidian's metadata cache would report, the raw-regex tag count a naive parser would report, and link counts. The exact field-by-field schema is documented in [`docs/guides/using-a-testing-vault.md`](using-a-testing-vault.md); the mechanism that keeps it honest (CI recomputing every field on each push) is documented in [`docs/ci/ci-plan.md`](../ci/ci-plan.md).

With that file in hand, a plugin's test suite (or this repository's own CI) can walk a vault, recompute the same counts, and assert equality instead of a human eyeballing whether the numbers look right. A mismatch means one of two things: either the vault drifted from the generator (a reproducibility bug in this repository), or your plugin's parsing logic disagrees with Obsidian's on a specific token, which is precisely the signal you are testing for.

As of this writing, `manifest.json` answer keys are being added to each testing vault as part of the current code phase. Until a given vault's manifest lands, its edge-case counts are still documented in that vault's own `README.md` (see the "At a glance" section in, for example, `testing-vaults/scale-20/README.md`), and the vault itself is still fully deterministic: you can regenerate it yourself with the pinned seed and diff the result to confirm nothing has drifted. Check each vault's README version and changelog section for its current status.

## What is coming

v0.1.0 is deliberately scoped to the four scale tiers with their tag edge cases. Once that foundation is trustworthy (answer keys landed, CI asserting on them), the natural next testing surfaces are:

- **A dedicated link and graph edge-case vault**: orphan notes, broken links, circular references, and alias resolution, each with a per-link answer key (source, target, type, whether it resolves).
- **A dedicated frontmatter and properties edge-case vault**: the standard property types (text, list, number, checkbox, date, date and time, plus link properties), and the now-removed singular `tag`, `alias`, and `cssclass` keys, which Obsidian deprecated in favor of the plural `tags`, `aliases`, and `cssclasses` list forms.
- **A Bases testing vault**: Bases is a core Obsidian plugin that provides database-like views over your notes' properties, letting you filter, sort, and view files as tables, lists, cards, or maps ([Obsidian Help, Bases](https://help.obsidian.md/bases)). Because Bases syntax is still young and evolving, a testing vault for it needs its `.base` file syntax re-verified against the current Obsidian release before it ships.
- **A Canvas testing vault**: Obsidian's Canvas feature is built on JSON Canvas, an open, MIT-licensed specification at version 1.0 ([jsoncanvas.org](https://jsoncanvas.org)), so a Canvas testing vault can target a stable, frozen schema rather than a moving target.

None of these are scheduled to a specific release yet. They are listed here so you know the direction, not as a commitment with a date attached.

## How to request coverage

If there is a specific Obsidian parsing edge case your plugin depends on that is not yet represented in a testing vault, the way to ask for it is a GitHub issue on this repository: [prisant-labs/obsidian-vault-collection/issues/new](https://github.com/prisant-labs/obsidian-vault-collection/issues/new).

A dedicated issue template for coverage requests is planned (tracked alongside the other CI and repo-hygiene files under `.github/`) but not yet in place, so until it lands, a plain issue works as long as it includes:

- The plugin behavior you are trying to validate.
- The specific Obsidian parsing edge case involved (tag, link, frontmatter property, Bases, or Canvas), with a concrete example if you have one.
- Your proposed ground-truth expectation for that case, if you already know what Obsidian is supposed to do with it, along with a source if you have one.

That is the same information a maintainer needs to extend the generator and the answer key together, which keeps the vaults deterministic and the answer keys honest.

## See also

- [`AGENTS.md`](../../AGENTS.md) - the project's golden rules, including why the generator is the source of truth and why answer keys must stay honest.
- [`CLAUDE.md`](../../CLAUDE.md) - Claude-specific overlay on how this repository's documentation and code are produced and reviewed.
- [`docs/agentic/operating-model.md`](../agentic/operating-model.md) - the review process (including adversarial review of correctness-bearing artifacts) that this guide and the vaults themselves went through before shipping.
- [`docs/guides/using-a-testing-vault.md`](using-a-testing-vault.md) - the how-to companion to this guide: picking a tier, getting a vault, and asserting against `manifest.json`.
- [`docs/architecture/repository-structure.md`](../architecture/repository-structure.md) - the full repository and per-vault folder map.
- [`docs/architecture/determinism-and-reproducibility.md`](../architecture/determinism-and-reproducibility.md) - why the vaults are byte-for-byte reproducible, which is what makes the answer key trustworthy.
- [`docs/ci/ci-plan.md`](../ci/ci-plan.md) - how CI enforces the answer-key and reproducibility guarantees on every push.
- [`LICENSE-CONTENT`](../../LICENSE-CONTENT) - CC0 1.0, covering vault content.
