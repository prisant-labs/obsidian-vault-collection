# Choosing a Role Vault

**Document type:** Explanation / how-to (Diataxis). **Goal:** understand the four role starter vaults in this collection and pick the one that matches how you actually work.

**Audience:** anyone setting up a personal knowledge management system in Obsidian who wants a starting structure shaped around their day-to-day role, not around an abstract method.

## Role vaults and methodology vaults work together

The four role vaults - Student, Writer, Researcher, and Software Developer - each provide a folder structure and note types shaped around a specific kind of work. They are a different axis of choice from the methodology vaults (PARA, Zettelkasten, Maps of Content, GTD). A role vault answers "what is the shape of your work?"; a methodology vault answers "how do you want to organize and move through your notes?". You can start with a role vault and adopt any methodology on top of it. If you are new to both, start with the role vault and add a methodology once your vault is running.

## Student

**Who it is for:** undergraduates tracking courses, assignments, and reading. The vault is scoped to coursework: courses, assignments, reading notes, and exam prep. If you are running a graduate research workflow, the Researcher vault is the better fit.

**Folder taxonomy:** `Courses/` holds one note per course; `Assignments/` holds one note per assignment; `Reading/` holds reading notes on assigned texts; `Exam-Prep/` holds condensed review notes keyed to upcoming exams; `Templates/` holds starting-point templates for assignments and courses.

**Key note type and saved view:** assignment notes carry four typed frontmatter properties (`type`, `course`, `status`, `due`). The `status` field accepts `todo`, `in-progress`, `submitted`, or `graded`. The `Assignments to do.base` saved view filters to assignments that are not yet graded and displays the `due` date as the leading column, giving you a live work queue sorted by urgency.

**What it looks like in practice:** open a course note to find the syllabus summary and links to its assignments; create a new assignment from the template, set a due date and status, and it appears automatically in the Bases view. As work is submitted and graded, update the status field and the note drops out of the queue.

**Vault:** [role-vaults/student](../../role-vaults/student) - start with [START-HERE.md](../../role-vaults/student/START-HERE.md).

## Writer

**Who it is for:** fiction writers and novelists organizing a long-form writing project. The vault is scoped to novel drafting and short fiction; it does not cover academic writing, non-fiction, or screenwriting.

**Folder taxonomy:** `Manuscript/` holds chapter drafts; `Scenes/` holds scene-level notes; `Characters/` holds one note per character; `Locations/` holds setting and world-building notes; `Plot/` holds outlines and beat sheets; `Templates/` holds scene and character templates.

**Key note type and saved view:** scene notes carry three typed frontmatter properties (`type`, `status`, `pov`). The `Scenes by status.base` saved view filters to the `Scenes/` folder and displays `status` as the leading column, letting you see at a glance what is drafted, in revision, or not yet started. The vault also ships a Canvas story map (`Story Map.canvas`) for visualizing the narrative arc across acts.

**What it looks like in practice:** sketch your characters and locations in their own folders, write scene notes that link to the characters who appear in them, and track your draft progress through the Bases view. Use the Canvas story map to see the arc of the whole project and spot structural gaps.

**Vault:** [role-vaults/writer](../../role-vaults/writer) - start with [START-HERE.md](../../role-vaults/writer/START-HERE.md).

## Researcher

**Who it is for:** graduate students and postdocs managing a research workflow - tracking literature, logging experiments, coordinating projects, and drafting writing. The vault is scoped to grad-student and postdoc research; for undergraduate coursework, see the Student vault.

**Folder taxonomy:** `Literature/` holds one note per paper; `Experiments/` holds experiment logs and protocol notes; `Projects/` holds one note per active research project or collaboration; `Writing/` holds draft sections and working notes; `Archives/` holds completed experiments and closed projects; `Templates/` holds starting-point templates for literature notes and experiment logs.

**Key note type and saved view:** literature notes carry typed frontmatter (`type`, `authors`, `year`, `status`), where `status` takes values `to-read`, `reading`, or `read`. The `Papers to read.base` saved view filters to unread and in-progress papers in `Literature/`, giving you a live reading queue. The vault is compatible with Zotero integration if you already use a reference manager, though Zotero is not required.

**What it looks like in practice:** add a paper to `Literature/` from the template, set its status to `to-read`, and it appears in your reading queue. As you read and annotate, update the status and link the literature note to the relevant project note and experiment logs. Move completed work to `Archives/` to keep active folders clean without losing history.

**Vault:** [role-vaults/researcher](../../role-vaults/researcher) - start with [START-HERE.md](../../role-vaults/researcher/START-HERE.md).

## Software Developer

**Who it is for:** software developers keeping a technical second brain - capturing architecture decisions, debugging investigations, and reusable code alongside lightweight notes for active projects.

**Folder taxonomy:** `ADRs/` holds one architecture decision record per technical choice; `Debugging-Logs/` holds structured investigations and post-mortems; `Snippets/` holds reusable code fragments tagged by language; `Projects/` holds lightweight notes that tie the other note types together for an active body of work; `Templates/` holds templates for ADRs, debugging logs, and snippets.

**Key note type and saved view:** ADR notes carry typed frontmatter (`type: adr`, `status`, `date`), where `status` takes values `proposed`, `accepted`, `superseded`, or `rejected`. The `Open ADRs.base` saved view surfaces decisions with status `proposed` or `accepted`, so you can see at a glance which choices are still in play. Superseded and rejected ADRs stay in the vault as historical record.

**What it looks like in practice:** when you make a technical choice, open an ADR from the template, record what was decided and why, and set status to `accepted` - it appears in the Open ADRs view. As a debugging session runs, capture symptoms, environment, investigation trail, root cause, and fix in a Debugging Log. Snippets accumulate in `Snippets/` with enough context to be useful months later, tagged by language so they are filterable.

**Vault:** [role-vaults/software-developer](../../role-vaults/software-developer) - start with [START-HERE.md](../../role-vaults/software-developer/START-HERE.md).

## Quick decision aid

| If you are... | Start with |
|---|---|
| An undergrad managing courses and assignments | Student |
| Writing fiction with characters, scenes, and a narrative arc | Writer |
| A grad student or postdoc managing a literature corpus, experiments, and projects | Researcher |
| A developer capturing architecture decisions, debugging logs, and snippets | Software Developer |

If your work genuinely spans two roles - for example, a grad student who also writes fiction - open both vaults and run them separately. They do not need to merge.

## A note on Obsidian Bases

The saved views in all four role vaults (`.base` files) use Obsidian Bases, a core feature that requires Obsidian 1.9.10 or later. If you open a `.base` file and see no content, check your Obsidian version. The rest of each vault - folders, notes, templates, and Canvas files - works with any current Obsidian version.

## Combining role vaults with methodology vaults

A role vault tells you what goes in your vault and where; a methodology vault tells you how to organize the flow of your notes. They compose well. Common pairings:

- **Student + GTD:** use the Student vault's `Assignments/` folder as the action list for your coursework domain. GTD's weekly review discipline keeps your `status` fields current and ensures nothing slips through without being logged.
- **Writer + Zettelkasten:** take atomic idea notes and link them through your `Characters/` and `Plot/` notes to develop thematic threads. Zettelkasten's link-first practice adds conceptual depth to the vault's scene-tracking structure.
- **Researcher + PARA:** use PARA's four buckets as the organizing layer above the Researcher folder structure. Active research projects go in 1-Projects; standing research areas go in 2-Areas; the `Literature/` corpus goes in 3-Resources; closed experiments move to 4-Archive.
- **Software Developer + Maps of Content:** add a HOME note and thematic MOCs (for example, a "Backend Architecture" MOC or a "Languages" MOC) as navigational hubs that link across your ADRs, Debugging Logs, and Snippets without changing the folder structure you already have.

Start with one role vault and no methodology. Add a methodology when you notice a specific friction point that it would address.

## See also

- [AGENTS.md](../../AGENTS.md) - repository golden rules and layout.
- [docs/guides/choosing-a-methodology.md](choosing-a-methodology.md) - companion guide for choosing among the four methodology starter vaults.
- [role-vaults/student](../../role-vaults/student) - Student starter vault.
- [role-vaults/writer](../../role-vaults/writer) - Writer starter vault.
- [role-vaults/researcher](../../role-vaults/researcher) - Researcher starter vault.
- [role-vaults/software-developer](../../role-vaults/software-developer) - Software Developer starter vault.
