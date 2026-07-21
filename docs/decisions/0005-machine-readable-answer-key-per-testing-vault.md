---
status: accepted
date: 2026-07-20
deciders: JP Prisant
---

# ADR-0005: A machine-readable answer key (manifest.json) per testing vault

## Context and Problem Statement

Plugin developers using the testing vaults need to assert that their parser produces the right counts for a given vault. Without a machine-readable reference, they write their own expected values by hand, which drifts as the vaults evolve and defeats the purpose of a shared test corpus.

## Decision Drivers

- The project's primary differentiator is automatable correctness assertions for plugin developers, not just vault content.
- The gap between `expectedTagCount` (Obsidian `metadataCache` semantics) and `rawRegexTagCount` (naive regex) is the exact surface a parser plugin author needs to verify; surfacing it as named fields makes the distinction explicit and contractual.
- A machine-readable key allows CI to verify vaults without reimplementing the counting logic.

## Considered Options

1. Ship `manifest.json` per vault with structured fields for counts, seed, versions, and config hash.
2. Embed counts in `README.md` only, as human-readable prose.
3. Provide no expected counts; let plugin developers derive their own baselines.

## Decision Outcome

Chosen option: **1 - manifest.json per vault**. Each testing vault's root contains `manifest.json` with fields: `noteCount`, `expectedTagCount`, `rawRegexTagCount`, `linkCount`, `seed`, `generatorVersion`, `configHash`, and `vaultVersion`. The schema is documented in `docs/architecture/answer-key-schema.md` as a public contract.

### Consequences

**Good:**

- Plugin developers can assert against a stable, versioned contract.
- CI (`scripts/verify_manifests.py`) re-derives every field using the generator's own census functions, so the key and the vault cannot drift.
- The `expectedTagCount` vs. `rawRegexTagCount` distinction encodes Obsidian's real tag rules and is not buried in prose.

**Bad:**

- The schema is a public contract; any field rename or semantic change is a breaking change requiring a major version bump.

## Pros and Cons of the Options

**Option 2 - README-only counts:** human-readable but not machine-checkable and prone to copy-paste drift. Rejected.

**Option 3 - no expected counts:** eliminates the contract burden but also eliminates the project's core value. Rejected.
