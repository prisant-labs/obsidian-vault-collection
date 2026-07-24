# software-developer

A minimal, worked Obsidian starter vault for a software developer keeping a
technical second brain: architecture decision records, debugging logs, reusable
code snippets, and active project notes.

## What this vault is

This is a role starter for software developers. It provides a folder structure
anchored by the note types a developer reaches for most often - ADRs, debugging
logs, and snippets - plus a Projects area for active work. The leaf templates
carry the vault's distinctiveness; the folder spine follows from them.

Open it, use the worked examples as shape references, fill in your own content,
and delete the examples when they are no longer useful.

## Scaffolding and folder overview

```
ADRs/               Architecture decision records. One note per decision.
                    Typed frontmatter (type: adr, status, date) drives the
                    Open ADRs saved view.

Debugging-Logs/     Structured investigations and post-mortems.
                    One note per incident or debugging session.

Snippets/           Reusable code fragments with enough context to use them
                    later. One note per snippet, tagged by language.

Projects/           Lightweight project notes that tie ADRs, logs, and
                    snippets together for an active body of work.

Templates/          Leaf templates for ADRs, debugging logs, and snippets.
                    Duplicate a template to start a new note.

Open ADRs.base      Bases saved view: ADRs with status proposed or accepted.
```

## How to use it

1. Open in Obsidian via "Open folder as vault."
2. Browse the worked examples to see the intended note shapes (START-HERE.md
   links to all four).
3. Open `Open ADRs.base` to see the saved view listing decisions still in play.
4. Duplicate a template from `Templates/`, move the copy to the right folder,
   and fill in the sections.
5. Delete the worked examples once they have served their purpose as references.

For templates to work with Obsidian's built-in Templates plugin, set the
template folder to `Templates` under Settings > Core plugins > Templates.

## Context primer

**ADRs** are the key note type. An architecture decision record captures a
technical choice - what was decided, why, and what follows from it - at the
moment it was made, so future teammates can reconstruct the reasoning without a
meeting. The `status` field (`proposed`, `accepted`, `superseded`, `rejected`)
tracks each decision's lifecycle. The Open ADRs saved view surfaces decisions
still in play; superseded and rejected ADRs stay in the vault as history.

**Debugging logs** keep a structured record of non-trivial investigations:
symptom, environment, investigation trail, root cause, fix, and follow-up.
Written at resolution time, they form a searchable library of past incidents.

**Snippets** are reusable code fragments with enough context to actually reuse
them later: language, a plain-English description, the code, when to use it,
and when not to. Tagged by language for filtering.

**Projects** are lightweight notes that tie the other note types together for
an active body of work: current status, the relevant ADRs and debugging logs,
team contacts, and key links.

## Version and changelog

- vaultVersion: 0.1.0
- Obsidian version tested against: 1.9.10 or later (2026-07-23)

### 0.1.0 - 2026-07-23

- Initial release. Includes ADR, Debugging-Log, and Snippet leaf templates;
  four worked fictional examples (ADR, debugging log, snippet, project note);
  and an Open ADRs Bases saved view.
