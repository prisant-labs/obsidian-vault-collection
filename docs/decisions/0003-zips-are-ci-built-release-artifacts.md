---
status: accepted
date: 2026-07-20
deciders: jprisant
---

# ADR-0003: Distribution zips are CI-built release assets, never committed

## Context and Problem Statement

Plugin developers who want to test against a specific vault scale tier need a convenient download that does not require cloning the entire repository. The question is where those distribution archives live and who builds them.

## Decision Drivers

- Binary files committed to git permanently bloat repository history; there is no clean way to remove them later without rewriting history.
- GitHub Releases provide a first-class, versioned, CDN-backed distribution channel for binary assets.
- degit already handles source-tree consumption for developers who prefer to pull from the repo directly.
- The answer key (`manifest.json`) must be verified before an archive is published, so the build step is not purely mechanical.

## Considered Options

1. Build per-vault zips in CI on a version tag and attach them to the GitHub Release.
2. Commit pre-built zips into the repository under `dist/` or similar.
3. Provide no zips; rely entirely on degit for consumption.

## Decision Outcome

Chosen option: **1 - CI-built release assets**. The release workflow triggers on a version tag, runs `scripts/verify_manifests.py`, builds one zip per scale tier, and attaches all zips to the GitHub Release. A `.gitignore` rule excludes `*.zip` repository-wide.

### Consequences

**Good:**

- Git history stays lean regardless of how many releases are cut.
- Each release zip is version-stamped and linked to a verified answer key.
- Developers can download a single tier without cloning.

**Bad:**

- A release workflow is required before any zip can be distributed. This is acceptable because the project targets deliberate versioned releases, not rolling drops.

> Update (v1.0.0): the release now runs the full validation gate set (see [ADR-0011](0011-release-gated-on-full-validation.md)) and builds one zip per vault across all three vault families, not only the testing scale tiers. The core decision - zips are CI-built Release assets, never committed - is unchanged.

## Pros and Cons of the Options

**Option 2 - commit zips:** eliminates CI dependency but permanently inflates history. Rejected.

**Option 3 - degit only:** works for source consumption but does not serve plugin developers who want a stable, versioned archive to check into their own test suites.
