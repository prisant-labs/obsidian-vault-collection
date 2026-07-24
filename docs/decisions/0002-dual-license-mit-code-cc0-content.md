---
status: accepted
date: 2026-07-20
deciders: JP Prisant
---

# ADR-0002: Dual license: MIT for code, CC0 for content

## Context and Problem Statement

The repository mixes two kinds of assets: executable artifacts (scripts, CI workflows, configuration) and content assets (vault notes, documentation prose). These assets have different downstream use cases and different friction profiles around attribution.

## Decision Drivers

- Vault content should be adoptable into a personal Obsidian vault with zero attribution burden. A credit line inside a personal vault is awkward and rarely maintained.
- The major community vault lists (e.g., Obsidian Hub) favor CC0 for shared vaults for the same reason.
- Code and CI configuration warrant a standard open-source license; MIT is widely understood and compatible with nearly every downstream context.
- The two-license split must be unambiguous: every tracked path falls under exactly one license.

## Considered Options

1. Dual license: MIT for `scripts/` and `.github/`; CC0 1.0 Universal for vault content and documentation prose.
2. All-MIT: one license for everything.
3. CC-BY 4.0 for content, MIT for code.

## Decision Outcome

Chosen option: **1 - dual license**. `LICENSE-CODE` (MIT) covers `scripts/` and `.github/`. `LICENSE-CONTENT` (CC0 1.0 Universal) covers everything under `testing-vaults/` and `docs/`, and any other vault or documentation prose.

### Consequences

**Good:**

- Vault content is maximally reusable; no attribution clause to maintain inside a vault.
- Aligns with community norms for shared Obsidian content.
- Code remains under a recognized OSI-approved license.

**Bad:**

- Contributors must understand which license covers their contribution. Addressed in `CONTRIBUTING.md`.
- Provenance for content lives in commit history and notes, not in license terms.

## Pros and Cons of the Options

**Option 2 - all-MIT:** simpler, but the attribution clause (however light) creates friction when vault notes are copied into personal vaults.

**Option 3 - CC-BY for content:** attribution is still required. Rejected for the same friction reason as all-MIT.
