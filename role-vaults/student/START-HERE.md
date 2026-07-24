# Start Here

Welcome. This vault is a worked starter for undergraduates organizing coursework in Obsidian. This note orients you to the workflow and the vault layout.

## Who this vault is for

This vault is scoped to **undergraduate coursework**: keeping track of courses, assignments, reading, and exam prep.

It is *not* designed for graduate research (literature review, experiment logs, paper drafts, Zotero). If that is your situation, the Researcher vault is a better fit.

## The four folders

### Courses

One note per course in `Courses/`. Each course note holds the syllabus highlights, instructor contact, grading breakdown, and links to the assignments and readings that belong to it. It is your anchor for everything related to that class.

### Assignments

One note per assignment in `Assignments/`. Each note carries typed frontmatter:

```
---
type: assignment
course: "CS 101"
status: todo
due: 2026-09-15
---
```

Update `status` as you work: `todo` when you receive the assignment, `in-progress` once you have started, `submitted` after you turn it in, and `graded` when grades are returned. The "Assignments to do" Bases view reads `status` to show you what still needs attention.

### Reading

One note per reading in `Reading/`. Use it to capture key concepts, questions, and connections from textbook chapters and assigned articles. Keeping reading notes separate from assignment notes lets you link a reading to multiple assignments without duplicating the content.

### Exam Prep

One note per exam (or per topic block) in `Exam-Prep/`. Use this folder to consolidate notes, flag gaps in understanding, and write practice questions. Creating an exam prep note a week before the exam gives you a single reference to review from.

## The saved view

Open **Assignments to do.base** from the vault root. It shows every note in `Assignments/` where `status` is not `graded`, with due date as the leading column. This requires Obsidian 1.9.10 or later (Bases became stable in 1.9.10).

## Folder layout at a glance

| Folder or file | Purpose |
|----------------|---------|
| `Courses/` | One note per course (syllabus, contact, links) |
| `Assignments/` | One note per assignment; typed frontmatter tracks status and due date |
| `Reading/` | Notes on textbook chapters, articles, assigned readings |
| `Exam-Prep/` | Review notes and practice questions for upcoming exams |
| `Templates/` | Assignment and Course templates to copy when starting new work |
| `Assignments to do.base` | Bases view: open assignments, due date as leading column |

## About the examples

All example notes in this vault use illustrative fictional content: fictional course names, professor names, assignment descriptions, and @example.com addresses. No real personal data appears anywhere. Browse the examples to see the frontmatter conventions before creating your own notes.

## Next steps

1. Open `Assignments to do.base` to see the saved view and understand how `status` connects to it.
2. Browse `Assignments/` to see two example assignment notes with typed frontmatter.
3. Browse `Courses/` and `Reading/` to see how those note types are structured.
4. Add your first assignment: copy `Templates/Assignment Template.md` into `Assignments/`, rename it, and fill in the frontmatter.
5. Add your first course: copy `Templates/Course Template.md` into `Courses/`, rename it, and fill in the details.
