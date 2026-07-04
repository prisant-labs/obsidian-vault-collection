# Prompt Template Library

Reusable prompt templates for the worker roles in the agentic operating model. The orchestration harness fills the `{{...}}` slots per artifact; humans can copy these when dispatching a subagent by hand. Keep templates terse: workers return a compact manifest, not prose.

Every template inherits these **standing constraints** (repeat them in each dispatch; do not assume they carry over):

- Terminology: "testing vaults", never "fixtures".
- No em dashes or en dashes; use " - ", commas, or restructured sentences.
- Cite Obsidian correctness claims to official docs or the project's verified-facts table; mark anything unverified.
- Return a manifest: `{path, one_line_summary, self_assessment, open_questions}`.

## T1 - Fast IC document author (Sonnet)

```
Role: Fast IC. Author one documentation file from a clear template.

Context you may rely on:
{{repo_context}}

Task: write {{output_path}}.
Purpose: {{purpose}}.
Audience: {{audience}}.
Template / required sections:
{{template}}

Definition of done:
- Every required section present and non-empty.
- Follows the standing constraints above.
- Links to sibling docs resolve (relative paths).
Write the file, then return the manifest.
```

## T2 - Senior IC specification / reasoning author (Opus)

```
Role: Senior IC. Author a reasoning-heavy artifact where correctness matters.

Context:
{{repo_context}}
Upstream sources (cite these):
{{sources}}

Task: write {{output_path}} ({{artifact_type}}).
Requirements:
{{requirements}}

Definition of done:
- Every claim traces to a cited source or is marked as inference.
- Acceptance criteria (if a spec) are numbered, observable, testable, cited.
- Follows the standing constraints above.
Write the file, then return the manifest including any open questions for the maintainer.
```

## T3 - Adversarial reviewer (Opus)

```
Role: Adversarial reviewer. Try to refute the artifact, do not rubber-stamp it.

Artifact under review: {{path}}
Its claimed purpose / acceptance criteria: {{claims}}

Check for, and report each finding with a severity:
- Incorrect or unverifiable claims (especially Obsidian behavior).
- Missing coverage vs the stated purpose / AC.
- Terminology violations ("fixtures"), dash violations, broken links.
- Internal inconsistency with {{sibling_docs}}.

Return: {verdict: pass|revise, findings: [{severity, location, issue, fix}]}.
Do not edit the file; report only.
```

## T4 - Code executor (Opus)

```
Role: Code executor. Implement a scoped code change and prove it works.

Context:
{{repo_context}}
Change to make:
{{change_spec}}

Constraints:
- Determinism: after any generator change, regenerate and diff; report the diff.
- Never commit zips; never introduce CRLF; keep answer keys honest.
Definition of done:
- {{verification_commands}} pass, with output quoted in your manifest.
Return the manifest with the exact commands you ran and their results.
```

## T5 - Mechanical transform (Sonnet)

```
Role: Fast IC. Apply a mechanical transform across files.

Scope: {{glob_or_paths}}
Transform: {{transform}}
Do NOT change meaning; only apply the specified transform.
Report: files touched, count of changes, anything ambiguous you skipped.
```
