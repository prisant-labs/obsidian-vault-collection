# Agentic Operating Model

How this repository is built and maintained with a team of AI agents. This is the published, contributor-facing description; the internal program-management view lives outside the tracked tree.

The model is simple: **one orchestrator plans and integrates; worker agents execute in parallel; correctness-bearing work is reviewed adversarially before it is trusted.**

## Roles

| Role | Model tier | Responsibility |
|------|-----------|----------------|
| **Orchestrator** | Fable | Holds the whole program in view. Owns planning, cross-document coherence, integration, decision gates, and commits. Never delegates the judgment of whether an artifact is done. |
| **Senior IC** | Opus | Reasoning-heavy authoring and code: specifications, architecture detail, decision records, the answer-key schema, the generator and CI, and adversarial review passes. |
| **Fast IC** | Sonnet | Structured, templatable, mechanical work: guides, contribution and conduct docs, per-vault READMEs, changelog scaffolding, and formatting/lint/link normalization. |

## Routing rule

Route by the dominant demand of the task, not by the document's name.

- Global coherence / judgment / final call -> Orchestrator.
- Correctness under nuance / domain reasoning / review -> Senior IC.
- Structure from a clear template / bulk drafting / mechanical transform -> Fast IC.

Tie-breakers: a template-shaped doc that carries a load-bearing correctness claim is drafted by the Fast IC and reviewed by the Senior IC; a reasoning-shaped doc that is mostly assembly is drafted by the Fast IC and reviewed by the Senior IC.

## Verification ladder

1. **Self-check** by the authoring agent against an explicit definition of done.
2. **Adversarial review** (Senior IC) for specs, decision records, schemas, correctness-bearing docs, and code: a reviewer tries to refute correctness or completeness; findings drive a revise pass.
3. **Integration review** (Orchestrator) for cross-document consistency: terminology (no "fixtures"), naming, links, dates, license posture.
4. **CI gates** as the automated backstop: markdown lint, link resolution, answer-key assertion, reproducibility, typed-frontmatter validation, privacy scan, and structure check (for authored vaults).

Nothing is called done on first draft.

## The orchestration harness

Fan-out authoring is driven by a re-runnable workflow at `scripts/orchestration/author-docs.workflow.mjs`, documented in `scripts/orchestration/README.md`. It maps an artifact list to worker agents with per-agent model assignments, runs the review stage, and returns a manifest of what was produced. It is invoked once per wave; a wave is the human review checkpoint.

Each dispatched unit carries: the repository context it needs, the standard or template to follow, the exact output path, and a definition of done. Workers return a compact manifest (path, one-line summary, self-assessment), not prose.

## Standards workers follow

- Documentation taxonomy: Diataxis (tutorial / how-to / reference / explanation).
- Architecture framing: C4 model (context / container / component).
- Decisions: MADR v4 under `docs/decisions/`.
- Versioning: SemVer; changelog in Keep a Changelog format.
- Writing: no em dashes or en dashes; "testing vaults", never "fixtures".

## For human contributors

You do not need to use this model to contribute. It describes how the maintainer runs large authoring and refactoring passes efficiently. Ordinary contributions follow `CONTRIBUTING.md`: fork, change, run local validators, open a PR, and CI plus a maintainer review apply the same quality bar the agent verification ladder does.
