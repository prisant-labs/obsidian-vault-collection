---
status: accepted
date: 2026-07-20
deciders: JP Prisant
---

# ADR-0006: Terminology: testing vaults, never fixtures

## Context and Problem Statement

The developer-facing vault family needs a consistent name across documentation, code, directory names, and contributor communication. Two candidates surfaced during planning: "testing vaults" and "fixtures." Using both interchangeably would confuse contributors and leave the corpus name ambiguous in search results and community discussion.

## Decision Drivers

- Maintainer preference: "testing vaults" is concrete and describes what the content is (real Obsidian vaults used for testing) rather than borrowing a testing-framework term that implies a different mental model.
- The target audience (Obsidian plugin developers) is more familiar with "vault" than with "fixture" as a unit of test infrastructure.
- Consistency across tracked files makes the rule enforceable by a terminology sweep before commit.

## Considered Options

1. "Testing vaults" as the canonical name in all tracked files.
2. "Fixtures" as the canonical name.
3. Allow both terms interchangeably.

## Decision Outcome

Chosen option: **1 - testing vaults**. Every tracked file uses "testing vaults" to refer to the developer-facing vault family. The word "fixtures" appears only inside statements of this rule (such as this ADR and the governing rule in `AGENTS.md` and `CLAUDE.md`). The directory is named `testing-vaults/`, not `fixtures/`.

### Consequences

**Good:**

- Terminology is consistent and searchable across the repository and community channels.
- The rule is simple enough to enforce by a pre-commit grep sweep.

**Bad:**

- Contributors familiar with "fixture" from other testing frameworks must learn the project-specific term. The consequence is minor and one-time.

## Pros and Cons of the Options

**Option 2 - fixtures:** familiar in testing contexts but generic and less descriptive of an Obsidian vault. Rejected on maintainer preference and audience clarity grounds.

**Option 3 - allow both:** creates ambiguity in search, documentation, and conversation. Rejected.
