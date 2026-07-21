---
status: accepted
date: 2026-07-20
deciders: JP Prisant
---

# ADR-0007: The generator is the source of truth; vaults are vendored output

## Context and Problem Statement

The testing vaults contain thousands of notes with structured tags, links, and frontmatter. If contributors can edit vault content directly, the answer key (`manifest.json`) will diverge from reality and the reproducibility guarantee will break. A clear rule is needed about who or what owns vault content.

## Decision Drivers

- The answer key is only trustworthy if the vault content was produced by the generator under known inputs. A hand edit invalidates that claim.
- Reproducibility is a shipped guarantee, not an implementation detail. Plugin developers depend on it to trust the counts.
- CI enforces reproducibility by regenerating on Linux and diffing; any hand edit would cause a non-zero diff and block the gate.

## Considered Options

1. Generator is the sole source of truth; vault content is never hand-edited.
2. Generator produces a starter set; contributors may hand-edit vault content for specific edge cases.
3. Vaults are hand-authored with no generator; counts are maintained manually.

## Decision Outcome

Chosen option: **1 - generator is sole source of truth**. The testing vault family is entirely deterministic output of `scripts/generate_tester_vaults.py`. A content change means changing the generator, regenerating, and confirming with a diff that only the intended output changed. The CI reproducibility gate enforces this on every PR.

This rule applies only to the generated testing family. The later methodology and role vault families are authored content and are not subject to it.

### Consequences

**Good:**

- Answer keys are always consistent with vault content by construction.
- The reproducibility CI gate catches regressions automatically.
- The generator's seed and config produce a deterministic, auditable history.

**Bad:**

- Introducing a new edge case requires a generator change rather than a one-line file edit. The cost is deliberate: it keeps the answer key honest.

## Pros and Cons of the Options

**Option 2 - allow hand edits for edge cases:** pragmatic in the short term but erodes the reproducibility guarantee and invalidates the answer key. Rejected.

**Option 3 - hand-authored vaults:** not reproducible and not answer-keyable at scale. Rejected.
