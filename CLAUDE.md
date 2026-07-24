# CLAUDE.md

Claude-specific overlay for this repository. Read `AGENTS.md` first - it holds the golden rules and layout that apply to every agent. This file adds only what is specific to working here with Claude Code.

## Start here

- `AGENTS.md` - golden rules, layout, common tasks, contribution flow.
- `docs/agentic/operating-model.md` - how work is split across Fable (orchestrator), Opus (senior IC), and Sonnet (fast IC), and how the orchestration harness runs.
- `_local/planning/00_program-index.md` - the program manifest (gitignored; present only in a working checkout that has planning material).

## Model routing when working with Claude Code here

This program is built with a deliberate division of labor. If you are orchestrating multi-step work in this repo:

- **Highest-level planning, synthesis, and integration** stays with the orchestrator (Fable). Do not delegate the decision of whether an artifact is done.
- **Reasoning-heavy authoring and code** (specs, ADRs, the answer-key schema, the generator, CI) route to **Opus**.
- **Structured, templatable, mechanical work** (guides, boilerplate, formatting, per-vault READMEs, CHANGELOG scaffolding) routes to **Sonnet**.
- Verify adversarially: correctness-bearing artifacts get an Opus review pass before they are trusted.

The re-runnable harness that encodes this is `scripts/orchestration/author-docs.workflow.mjs`; see `scripts/orchestration/README.md`.

## Project rules that bite most often

- **"Testing vaults", never "fixtures."** Sweep your output before committing.
- **No em dashes or en dashes** anywhere. This mirrors JP's global rule and is enforced by a PreToolUse hook in JP's environment; keep outputs clean regardless.
- **Determinism is a guarantee.** Any generator change is followed by regenerate + reproducibility diff. Never hand-edit `testing-vaults/` content.
- **Zips are never committed.** CI builds them.

## Skills and tooling

- Planning artifacts in this program use the jp-library skill formats (`jp-spec`, `jp-implementation-plan`, `jp-release-plan`, `jp-strategy-brief`). Match those output shapes when producing new planning docs.
- Obsidian correctness claims (tag parsing, Bases, Canvas, plugin constraints) are verified in the strategy brief's facts table under `_local/`; cite it or official Obsidian docs rather than asserting from memory.
