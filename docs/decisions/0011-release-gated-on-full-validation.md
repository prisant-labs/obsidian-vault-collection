---
status: accepted
date: 2026-07-23
deciders: jprisant
---

# ADR-0011: The release is gated on the full validation set via a reusable workflow

## Context and Problem Statement

The release pipeline (`release.yml`) triggers on a `v*` tag and publishes one zip per vault to a GitHub Release. Originally it ran only the answer-key assertion before packaging; the other gates (reproducibility, links, lint, frontmatter, privacy, structure) ran separately in `validate.yml` on push, not as a precondition of publishing. Because the two workflows ran independently on the same tag, a tag placed on a commit that failed any non-answer-key gate could still produce a published Release. An adversarial review of the release path flagged this: publishing is irreversible and outward-facing, so it must not be able to ship content that has not passed every gate. The two separate gate definitions (one in `validate.yml`, one implicit in `release.yml`) were also free to drift apart over time.

## Decision Drivers

- Publishing a Release is outward-facing and effectively irreversible; a bad artifact, once downloaded, cannot be recalled.
- The branch/PR path and the release path must enforce identical checks, with no lighter "release-only" path.
- A single definition of the gate set is easier to keep correct than two that must be manually kept in sync.
- The release job holds `contents: write`, so its third-party action is a supply-chain surface worth minimizing.

## Considered Options

1. Extract the gates into a reusable workflow (`gates.yml`, `on: workflow_call`) called by both `validate.yml` and `release.yml`, with the publish job declaring `needs: gates`.
2. Duplicate the full gate set as steps inside the release job.
3. Use a cross-workflow `workflow_run` dependency to make release wait for validate.
4. Status quo: the release job runs only the answer-key check before publishing.

## Decision Outcome

Chosen option: **1 - a reusable gate workflow**. `gates.yml` is the single source of truth for the seven gates. `validate.yml` calls it on push and pull request; `release.yml` calls it first and the publish job runs only on `needs: gates` success, so a tag on a broken, unreproducible, or privacy-violating commit never yields a published Release. In the same hardening pass, the write-enabled release action (`softprops/action-gh-release`) was pinned from a mutable tag to a full commit SHA. The details are in [`docs/ci/ci-plan.md`](../ci/ci-plan.md).

### Consequences

**Good:**

- The branch and release paths cannot drift: there is exactly one gate definition, and publishing is impossible unless every gate is green on the exact tagged commit.
- The supply-chain surface of the write-enabled release action is reduced to a reviewed, pinned commit.

**Bad:**

- A reusable workflow adds one layer of indirection over inline jobs.
- On a tag push, both `validate.yml` and `release.yml` invoke the gate set, so the gates run twice for that event. The redundancy is minor and preferable to a release path that could skip a gate.

## Pros and Cons of the Options

**Option 1 - reusable workflow:** one gate definition, enforced identically on both paths, with publishing gated on all gates. Chosen.

**Option 2 - duplicate gates in the release job:** closes the enforcement hole but creates a second gate definition that will drift from the branch definition over time - the exact failure mode that let the hole exist. Rejected.

**Option 3 - `workflow_run` dependency:** cross-workflow triggers are awkward for tag events and add coupling and latency without giving a single gate definition. Rejected.

**Option 4 - status quo:** leaves publishing able to ship a commit that failed reproducibility, links, lint, frontmatter, privacy, or structure. Rejected as the defect under review.
