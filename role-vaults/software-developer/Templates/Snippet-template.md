---
type: snippet
language: python
tags: [python]
---

# [Snippet title - what it does in plain English]

<!--
Title convention: describe what the snippet does, not the pattern name.
"Retry a function call with exponential backoff" beats "Retry decorator."
Language tag in frontmatter drives filtering; add technology tags as needed:
[python, async, aws-lambda] or [typescript, react, hooks].
-->

## Description

<!--
Two to four sentences. What does this code do? What problem does it solve?
No jargon that is not defined here - write for yourself six months from now.
-->

...

## When to use

<!--
The conditions under which you would actually reach for this snippet.
Be specific about the scenario, not the pattern:
"Use when calling a third-party HTTP API that returns 429 or 503 transiently
and where retrying after a short delay succeeds."
-->

...

## When NOT to use

<!--
Constraints and anti-patterns. When does this snippet break down or hurt?
"Do not use when the operation is not idempotent - retrying a payment charge
without deduplication causes double-charges."
-->

...

## Prerequisites / dependencies

<!--
What must be installed or imported? What version constraints apply?
-->

- ...

## Code

<!--
Paste the complete, runnable snippet. Include imports.
If the snippet has configuration knobs, show them at the top with sensible defaults.
-->

```python
# Replace 'python' above and in frontmatter with the actual language.

def example():
    pass
```

## Example usage

<!--
A short, concrete call-site example showing the snippet in context.
-->

```python
# example call
```

## See also

<!--
Related snippets, ADRs, or documentation links.
-->

- ...
