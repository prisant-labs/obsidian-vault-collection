---
status: accepted
date: 2026-07-20
deciders: JP Prisant
---

# ADR-0008: Phased dual-audience release sequencing (testing-first)

## Context and Problem Statement

The project targets two distinct audiences: plugin developers (who need testing vaults with answer keys) and Obsidian knowledge-work practitioners (who need methodology and role-based starter vaults). Building for both simultaneously risks a big-bang stall and delays shipping anything to either audience.

## Decision Drivers

- The testing vault family is the project's differentiating moat: no comparable answer-keyed, scale-tiered corpus exists in the community. Shipping it first establishes credibility and generates early feedback.
- Every release phase should be independently shippable and usable; no phase should block on a future phase to be useful.
- A big-bang approach risks shipping nothing while trying to ship everything.
- The web generator (Repo B) is demand-gated and should not be built speculatively.

## Considered Options

1. Phased release: testing foundation first (v0.1), then methodology starters (v0.2), then role vaults (v0.3), consolidating at v1.0.
2. Big-bang dual-audience MVP: ship testing vaults and methodology starters simultaneously in a first release.
3. Generator-first: build the web generator before releasing any vault content.

## Decision Outcome

Chosen option: **1 - phased, testing-first release**. v0.1 ships the four scale-tier testing vaults with answer keys. v0.2 adds methodology starter vaults, with the specific methodology set selected by a synthetic-demand analysis. v0.3 adds role-based vaults. v1.0 consolidates all families and stabilizes the public API (manifest schema, directory layout, degit paths).

### Consequences

**Good:**

- Plugin developers get a usable, differentiated product at v0.1.
- Each phase is independently shippable; a v0.2 slip does not block v0.1 users.
- Demand signals from v0.1 can inform v0.2 methodology selection.

**Bad:**

- Practitioner-focused users must wait until v0.2 for content relevant to them.
- Development is roadmap-driven, which requires maintaining a public roadmap and communicating phase transitions clearly.

## Pros and Cons of the Options

**Option 2 - big-bang MVP:** reduces wait time for practitioners but increases the risk of shipping nothing on time, and dilutes focus during the initial build. Rejected.

**Option 3 - generator-first:** builds infrastructure before validating demand for the web experience. Rejected as premature; the generator is demand-gated.
