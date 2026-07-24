# Start Here

Welcome. This vault is a worked starter for graduate researchers and postdocs managing literature, experiments, projects, and writing in Obsidian. This note orients you to the workflow and to the vault's layout.

## Who this vault is for

This vault is scoped to **grad-student and postdoc research**: tracking papers, running experiments, managing research projects, and writing up results.

It is *not* designed for undergraduate coursework (courses, assignments, syllabi, exam prep). If that is your use case, the Student vault is a better fit.

## The four pillars of this vault

### 1. Literature

Every paper gets a note in `Literature/`. The note carries typed frontmatter so Obsidian knows the authors, year, and your reading status:

```
---
type: literature
authors: "Okonkwo, M.; Ruiz, D."
year: 2024
status: to-read
---
```

The `status` field drives the reading queue view (`Papers to read.base`), which surfaces everything you have not yet finished. Allowed values are `to-read`, `reading`, and `read`.

**Zotero is optional.** You can fill in literature notes by hand, or you can connect Zotero to export metadata into this folder automatically. The vault works the same way either way.

### 2. Experiments

Every experiment run or protocol gets its own note in `Experiments/`. The goal is a plain-language record: what you ran, the key parameters, what happened, and what you concluded. This is not a replacement for a formal lab notebook, but it makes your methods searchable and your results findable when you write up.

Use `Templates/Experiment Log.md` as the starting point.

### 3. Projects

A project note in `Projects/` coordinates everything around a shared research goal: the hypothesis, open questions, links to relevant literature, and pointers to the experiment logs that feed it. Create one project note per research thread or collaboration.

### 4. Writing

The `Writing/` folder holds draft text, outlines, and working notes toward a paper, thesis chapter, or conference abstract. It is a staging ground, not a manuscript editor. Move text here when it is solid enough to start shaping.

## Folder layout at a glance

| Folder or file | Purpose |
|----------------|---------|
| `Literature/` | One note per paper; typed frontmatter (type, authors, year, status) |
| `Experiments/` | Experiment logs and protocol notes |
| `Projects/` | One note per active research project |
| `Writing/` | Draft sections, abstracts, working notes |
| `Archives/` | Completed experiments, closed projects, old drafts |
| `Templates/` | Literature Note and Experiment Log templates |
| `Papers to read.base` | Bases view: papers in Literature/ where status is not "read" |

## About the examples

All example notes in this vault use illustrative fictional content: fictional author names, paper titles, institution names, and @example.edu addresses. No real personal data appears anywhere. Browse the examples to see the frontmatter conventions before creating your own notes.

## Next steps

1. Open `Papers to read.base` to see the reading queue and understand how the `status` field connects to the view.
2. Browse `Literature/` to see two example literature notes with typed frontmatter.
3. Browse `Experiments/` and `Projects/` to see how those note types are structured.
4. Add your first paper: copy `Templates/Literature Note.md`, place it in `Literature/`, and fill in the frontmatter.
5. When you start an experiment, copy `Templates/Experiment Log.md` and drop it in `Experiments/`.
