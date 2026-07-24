---
status: accepted
date: 2026-07-23
deciders: jprisant
---

# ADR-0010: Vault-family directories use a "-vaults" suffix

## Context and Problem Statement

The collection has three vault families. They originally lived in `testing/`, `methodologies/`, and `roles/`. At a repository root, `testing/` is ambiguous - it reads like a folder of test code, not a folder of vaults - and the three names share no convention. More importantly, the directory layout is part of the collection's public API: users pull a vault with `degit <repo>/<path>`, and the release pipeline derives zip names from the family folder. Before the repository went public, the layout needed a consistent, self-describing naming standard, because renaming it after people depend on the paths is far more disruptive than doing it once up front.

## Decision Drivers

- The degit paths and release-zip names are a public contract; they should be stable from the first public commit.
- `testing/` at the root is ambiguous with test code; the family names should read as vault families.
- The project's own terminology is "testing vaults", "methodology vaults", "role vaults" (see [ADR-0006](0006-terminology-testing-vaults-not-fixtures.md)); the directory names should match the words already in use.
- With only three families, forcing them to sort-cluster under a shared prefix buys nothing.

## Considered Options

1. Suffix: `testing-vaults/`, `methodology-vaults/`, `role-vaults/`.
2. Prefix: `vaults-testing/`, `vaults-methodologies/`, `vaults-roles/`.
3. Parent directory: `vaults/testing/`, `vaults/methodologies/`, `vaults/roles/`.
4. Leave the names as-is, or disambiguate `testing/` only.

## Decision Outcome

Chosen option: **1 - the "-vaults" suffix**. Each family folder is `<family>-vaults/`, kebab-casing the "X vaults" phrase the project already uses, so a path reads naturally (`degit <repo>/testing-vaults/scale-200`) and needs no mental translation. The release pipeline names each zip after its family folder (`testing-vaults-<vault>-v<version>.zip`). The rename was made in one coordinated change and locked in before the public flip, so the layout is a stable v1.0 contract.

### Consequences

**Good:**

- The layout is self-describing and matches the collection's vocabulary, and it became the public API from day one rather than churning after release.

**Bad:**

- The rename was a cross-cutting change: directory moves plus every functional reference (the generator's output path and README text, the gate scripts' directory constants and schema keys, both workflows, and the markdownlint globs) and roughly thirty documentation files. It also required a `GENERATOR_VERSION` bump, since the generated per-vault READMEs carry the degit path and zip name.
- Releases cut before the rename (`v0.1.0`-`v0.3.0`) keep their old-form zip names, because their tags point at pre-rename commits. They are left as accurate historical snapshots; the new naming applies from the next release forward.

## Pros and Cons of the Options

**Option 1 - suffix `-vaults`:** matches the established terminology, reads naturally in a degit path, stays flat, and is a coherent standard across all three families. Chosen.

**Option 2 - prefix `vaults-`:** a shared leading token makes the families sort together, but it inverts the natural phrase into a form nobody says, and sort-clustering is worthless at three directories. Rejected.

**Option 3 - parent `vaults/` directory:** the cleanest pure grouping and it preserves the family tokens (so zip names would not change), but it deepens every degit path a level and is a larger departure from the flat layout. A reasonable alternative; not chosen because the flat suffix reads better and the family folders were already flat. Rejected.

**Option 4 - leave as-is or rename only `testing/`:** disambiguating one folder is not a standard, and leaving the ambiguous `testing/` at the root of a public repository invites confusion with test code. Rejected.
