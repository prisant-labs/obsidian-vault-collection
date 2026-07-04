# Orchestration harness

Re-runnable multi-agent workflows that build and maintain this repository's documentation, following the model-routing policy in `docs/agentic/operating-model.md`.

## What is here

- `author-docs.workflow.mjs` - fans out documentation authoring across Opus and Sonnet subagents, reviews correctness-bearing docs adversarially with Opus, and returns a manifest for the orchestrator to integrate. It does not commit; the orchestrator (Fable) verifies and commits.

## How it works

The workflow takes a **batch** of artifact specs. Each spec declares:

- `path` - repo-relative output path
- `model` - `opus` (reasoning-heavy / correctness-bearing) or `sonnet` (structured / templatable)
- `review` - whether an Opus adversarial review runs after authoring
- `role`, `audience`, `purpose`, `spec` - the brief the authoring subagent follows

It runs as a pipeline: each artifact is authored by its routed model and, if `review` is set, immediately reviewed by Opus, with no barrier between artifacts. The return value lists what was authored, which files a reviewer flagged for revision, and every subagent manifest.

The workflow script itself has no filesystem access; the subagents it spawns do the file writing (via the Write tool) and reading. This is why each artifact spec carries an absolute output path built from `args.repoRoot`.

## Running it

This is a Claude Code Workflow script. Run it with the `Workflow` tool:

```
Workflow({
  scriptPath: "scripts/orchestration/author-docs.workflow.mjs",
  args: { repoRoot: "<absolute path to this repo>" }   // omit args.batch to use the built-in default batch
})
```

Pass `args.batch` to author a different set of documents; the built-in default is the v0.1 human/architecture/CI documentation wave. Because the run is deterministic in structure, it can be resumed with `resumeFromRunId` if interrupted.

## Extending

- Add a new wave by passing a fresh `args.batch`.
- Keep `review: true` for any doc that carries a correctness claim (Obsidian behavior, schemas) or is user-facing.
- The routing rule is fixed policy: route by the dominant demand of the task (judgment -> orchestrator, correctness -> Opus, structure -> Sonnet). See `docs/agentic/operating-model.md`.

## Guardrails the harness enforces in every dispatch

- "Testing vaults", never "fixtures".
- No em dashes or en dashes.
- Obsidian correctness claims must be cited or marked unverified.
- Subagents return a compact manifest, not prose.
