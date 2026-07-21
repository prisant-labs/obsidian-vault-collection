---
status: accepted
date: 2026-07-20
deciders: JP Prisant
---

# ADR-0004: Pin LF line endings for reproducibility

## Context and Problem Statement

The generator runs on whatever platform the developer uses (commonly Windows or macOS) and CI runs on Linux. If line endings differ between runs, the SHA-256 `configHash` and any byte-level diff of vault files will diverge even when the logical content is identical, breaking the reproducibility guarantee that is central to the project's value proposition.

## Decision Drivers

- The answer key (`manifest.json`) contains a `configHash` derived from the serialized generation config. Byte-identical output across platforms is required for this value to be stable.
- The CI reproducibility gate regenerates vaults on Linux and diffs against the committed content; a line-ending mismatch would cause a false failure.
- LF is the canonical format for text files in git and on Linux CI runners.

## Considered Options

1. Pin `eol=lf` in `.gitattributes` and write `newline='\n'` explicitly in the generator.
2. Allow native per-OS line endings (CRLF on Windows, LF on Linux/macOS).
3. Rely on `git config core.autocrlf` per developer, with no repository-level enforcement.

## Decision Outcome

Chosen option: **1 - pin LF via .gitattributes and generator**. `.gitattributes` sets `* text=auto eol=lf` (or per-extension equivalents) so git normalizes on checkout. The generator explicitly passes `newline='\n'` when writing files.

### Consequences

**Good:**

- Vaults are byte-identical across Windows, macOS, and Linux.
- The CI reproducibility gate produces zero diff for correct generator runs.
- `configHash` is stable across platforms.

**Bad:**

- Windows developers editing vault content directly (which the generator rule forbids anyway) may see editors warn about LF-only files. No practical impact given that vault content is never hand-edited.
