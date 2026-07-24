# Researcher / Academic Starter Vault

A realistic, minimal, worked starter for graduate students and postdocs managing a research workflow in Obsidian.

## What this vault is

This vault is a bare-but-worked research starter. It demonstrates a grad-research workflow - tracking literature, logging experiments, managing projects, and drafting writing - using core Obsidian features and the built-in Bases view for a reading queue. You get a working folder structure, illustrative example notes with fictional content, and templates to build from.

This is a research skeleton, not a production lab system. The scope is grad-student and postdoc research only; for undergraduate coursework (courses, assignments, exam prep) see the Student vault instead.

**Zotero is optional.** The vault is fully usable without Zotero or any reference-manager plugin. If you already use Zotero, you can add a Zotero-to-Obsidian integration (such as the Zotero Integration community plugin) and point it at the `Literature/` folder; the existing frontmatter schema is compatible. Nothing in the vault requires it.

## Scaffolding and folder overview

- `START-HERE.md` - orientation to the vault and the research workflow it models
- `Literature/` - one note per paper, with typed frontmatter (type, authors, year, status)
- `Experiments/` - experiment logs and protocol notes
- `Projects/` - one note per active research project or collaboration
- `Writing/` - draft sections, abstracts, and writing notes
- `Archives/` - completed experiments, closed projects, old drafts
- `Templates/` - starting points for literature notes and experiment logs
- `Papers to read.base` - a Bases saved view listing unread and in-progress papers from `Literature/`

## How to use it

1. In Obsidian, choose "Open folder as vault" and select the `researcher/` folder.
2. Read `START-HERE.md` for an orientation to the workflow and layout.
3. Browse the worked examples in `Literature/`, `Experiments/`, and `Projects/` to see typed frontmatter in action.
4. Open `Papers to read.base` to see the reading queue view, which is driven by the `status` field on your literature notes.
5. Use `Templates/Literature Note.md` for every new paper you add to `Literature/`.
6. Use `Templates/Experiment Log.md` for every new experiment you log.

To pull just this folder without cloning the full repository:

```
npx degit prisant-labs/obsidian-vault-collection/role-vaults/researcher
```

## Context primer

A grad-research Obsidian workflow typically revolves around four activities:

**Literature** - reading and annotating papers, tracking what you have read and what is in your queue. The `Literature/` folder holds one note per paper; the `status` field (to-read, reading, read) feeds the Bases reading queue view. Zotero can optionally export metadata here.

**Experiments** - logging what you ran, when, with which parameters, and what the results showed. The `Experiments/` folder holds one note per run or protocol. Experiment logs are narrative, not a lab notebook replacement, but they keep your methods auditable and your results findable when you write up.

**Projects** - coordinating multiple experiments or collaborators around a shared research goal. A project note holds context, goals, open questions, and links to the relevant literature and experiment logs.

**Writing** - capturing draft text, outlines, and notes toward publications or a thesis. The `Writing/` folder holds draft sections and working notes; it is not a manuscript editor, but it is where ideas solidify before they move into a document.

`Archives/` holds anything that is closed or superseded. Moving completed work there keeps the active folders clean.

## Version and changelog

- vaultVersion: 0.1.0
- Obsidian version tested against: not verified in-app at authoring time (2026-07-23)

### 0.1.0 - 2026-07-23

- Initial authored release of the Researcher / Academic starter vault. Includes Literature, Experiments, Projects, Writing, and Archives folders; two literature notes, one experiment log, and one project note with illustrative fictional content; two templates (Literature Note, Experiment Log); and a Bases saved view (Papers to read.base) for the reading queue.
