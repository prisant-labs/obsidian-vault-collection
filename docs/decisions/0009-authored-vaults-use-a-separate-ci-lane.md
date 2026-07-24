---
status: accepted
date: 2026-07-22
deciders: JP Prisant
---

# ADR-0009: Authored vaults use a separate CI lane

## Context and Problem Statement

The collection hosts two distinct vault families: generated testing vaults and hand-authored methodology and role vaults. Their notions of "correct" differ fundamentally. A single CI lane cannot validate both families without either accepting failures that are intentional in one family or rejecting content that is valid in the other.

## Decision Drivers

- A methodology or role vault has no generator, no `manifest.json`, and no reproducible byte-count to assert against.
- A testing vault deliberately contains malformed markdown and dangling wikilinks as parser bait; those properties would trigger failures in an authored-content lint and link-resolution lane.
- CI must give a clear, actionable signal for each family, not a mixed result that requires contributors to interpret which failures apply to their work.

## Considered Options

1. Two lanes scoped by family - one for testing vaults (answer-key and reproducibility), one for authored vaults (schema, privacy, links, lint).
2. One unified lane covering all vault families.
3. Give authored vaults answer keys and a reproducibility gate as well.

## Decision Outcome

Chosen option: **1 - two lanes scoped by family**. `validate.yml` runs the answer-key and reproducibility jobs against `testing-vaults/` only, and the frontmatter-schema, privacy, link, and lint jobs against the authored families. `scripts/validate_frontmatter.py` and `scripts/scan_privacy.py` implement the authored lane.

### Consequences

**Good:**

- Each family is held to the standard that actually applies to it, with no cross-contamination of correctness criteria.

**Bad:**

- Two lanes and two script sets to maintain; contributors must know which family they are adding to (see `docs/guides/authoring-a-new-vault.md`).

## Pros and Cons of the Options

**Option 1 - two lanes scoped by family:** each lane's pass/fail signal is unambiguous for the family it covers. Chosen.

**Option 2 - one unified lane:** a unified lane must either tolerate the intentional malformed content in testing vaults (weakening authored-vault checks) or reject it (producing false failures on testing vaults). The families' correctness criteria are mutually incompatible. Rejected.

**Option 3 - authored vaults with answer keys:** authored prose is not generated from a seed and is not meaningfully byte-reproducible or count-assertable. Adding a manifest to a hand-authored vault would require manual maintenance, defeating the purpose of a machine-readable contract. Rejected.
