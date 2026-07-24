---
status: accepted
date: 2026-07-20
deciders: JP Prisant
---

# ADR-0001: Single monorepo over multi-repo or submodules

## Context and Problem Statement

The project hosts multiple vault families (testing vaults now; methodologies and roles later), a deterministic generator, shared documentation, and CI workflows. These assets need to be published, browsed, and consumed together. The hosting strategy determines discovery friction, release complexity, and contributor experience.

## Decision Drivers

- Contributors and plugin developers should be able to browse or degit any vault without navigating multiple repositories.
- Cross-family generator changes should be atomic: one commit, one CI run, one review.
- CI configuration and scripts should have a single home.
- The degit workflow (`degit user/repo/testing-vaults/scale-200`) must work without submodule resolution.

## Considered Options

1. Single monorepo with per-family top-level folders.
2. One repository per vault family.
3. A root repository with git submodules for each family.

## Decision Outcome

Chosen option: **1 - single monorepo**. It satisfies every driver above without added tooling. Per-vault release zips and the degit path pattern make selective consumption easy even as the repo grows.

### Consequences

**Good:**

- Atomic cross-family changes land in a single PR.
- One CI pipeline covers all families and shared scripts.
- Browse and degit workflows work with no submodule resolution.

**Bad:**

- The repository will grow large at the top tier (20,000+ files at scale-20000). Mitigated by degit for source consumption and per-vault release zips for binary distribution.
- A future web generator (Repo B) is demand-gated and stays in its own repository; monorepo growth does not absorb it.

## Pros and Cons of the Options

**Option 2 - one repo per family:** clean isolation, but cross-family changes require coordinated multi-repo PRs and the browse experience fragments.

**Option 3 - git submodules:** preserves isolation while allowing a root repo, but submodule resolution breaks the degit workflow and adds friction for casual contributors.
