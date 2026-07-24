# Start here

Welcome to the software-developer role starter vault. This vault is a minimal,
working structure for a developer keeping a technical second brain in Obsidian:
architecture decisions, debugging logs, reusable code snippets, and active
project notes.

## What is in this vault

```
ADRs/               Architecture decision records - one note per decision.
                    Typed frontmatter (type, status, date) powers the Open ADRs view.

Debugging-Logs/     Structured investigations and post-mortems.
                    One note per incident or debugging session.

Snippets/           Reusable code fragments with enough context to use them later.
                    One note per snippet, tagged by language.

Projects/           Lightweight project notes tying ADRs, logs, and snippets together.

Templates/          Leaf templates. Duplicate one to start a new note.
                    - ADR-template.md
                    - Debugging-Log-template.md
                    - Snippet-template.md

Open ADRs.base      Saved view: all ADRs with status "proposed" or "accepted".
                    Open it to see decisions still in play.
```

## Getting started

**Step 1 - Browse the worked examples.** Four fictional examples show the
intended shape for each note type:

- [[ADR-001-adopt-postgres-over-sqlite]] - an accepted architecture decision
- [[2026-06-15-connection-pool-exhaustion]] - a resolved debugging session
- [[python-retry-with-backoff]] - a reusable Python snippet
- [[payments-service-rewrite]] - a project note tying the others together

**Step 2 - Open the saved view.** Click `Open ADRs.base` at the vault root to
see the Bases view that lists ADRs still in play. This view reads the `status`
and `date` fields from each ADR note's frontmatter.

**Step 3 - Create your first note.** Go to `Templates/`, duplicate the template
for the note type you need, and move the copy to the right folder. Fill in the
frontmatter and the sections. The templates include guidance comments that
disappear in Reading mode.

**Step 4 - Delete the worked examples** once they have served their purpose as
references.

## The key note type: ADRs

ADRs are the anchor of this vault. Every significant technical decision you make
gets one: what you decided, why, and what follows from it. The `status` field
(`proposed`, `accepted`, `superseded`, `rejected`) tracks each decision's
lifecycle, and the Open ADRs view surfaces the decisions still in play. When you
revisit an old decision and replace it, set the old ADR's status to `superseded`
and link to the new one - the history is the point.

## Adding templates to Obsidian

To use the Templates folder with Obsidian's built-in Templates plugin, go to
Settings > Core plugins > Templates and set the Template folder location to
`Templates`. Then use the "Insert template" command (Ctrl/Cmd + P) to insert a
template into the current note, or duplicate the template file manually in the
file browser.
