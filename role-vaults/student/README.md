# Student Role Starter Vault

A minimal, worked starter vault for an undergraduate managing coursework in Obsidian.

## What this vault is

This vault demonstrates a practical undergrad-coursework workflow: tracking courses, managing assignments by due date, taking reading notes, and building exam review material. It uses typed frontmatter on assignment notes and a Bases saved view to surface what is due next.

**Scope: undergrad coursework only.** This vault covers courses, assignments, reading, and exam prep. It does not include research workflows, literature review, citation managers, or paper pipelines. Those belong in the Researcher vault. Keeping the two scopes separate ensures each vault stays recognizable and usable without bloat.

## Scaffolding and folder overview

- `START-HERE.md` - orientation to the vault and the workflow it models
- `Courses/` - one note per course, with syllabus info and links to related notes
- `Assignments/` - one note per assignment; typed frontmatter (type, course, status, due) drives the saved view
- `Reading/` - notes on textbook chapters, articles, and other assigned readings
- `Exam-Prep/` - condensed review notes keyed to upcoming exams
- `Templates/` - Assignment and Course templates to copy when starting something new
- `Assignments to do.base` - a Bases saved view filtering open assignments and displaying due date as the leading column

## How to use it

1. In Obsidian, choose "Open folder as vault" and select the `student/` folder.
2. Read `START-HERE.md` for a tour of the layout and an introduction to the workflow.
3. Browse the worked examples in `Courses/`, `Assignments/`, and `Reading/` to see typed frontmatter in action.
4. Open `Assignments to do.base` to see assignments that are not yet graded, with due date as the leading column (requires Obsidian 1.9.10 or later for Bases support).
5. When you start a new assignment, copy `Templates/Assignment Template.md` into `Assignments/` and rename it.
6. When you add a new course, copy `Templates/Course Template.md` into `Courses/`.

To pull just this folder without cloning the full repository:

```
npx degit prisant-labs/obsidian-vault-collection/role-vaults/student
```

## Context primer

Assignment notes carry four typed properties in their YAML frontmatter:

| Property | Type | Allowed values |
|----------|------|---------------|
| `type` | string | `assignment` |
| `course` | string | free text, e.g. `"CS 101"` |
| `status` | enum | `todo`, `in-progress`, `submitted`, `graded` |
| `due` | date | `YYYY-MM-DD` |

The `status` field must stay within that four-value set; the CI schema gate and the Bases view both depend on it. The `Assignments to do.base` view filters to assignments in `Assignments/` where `status` is not `graded` and displays due date as the leading column.

## Version and changelog

- vaultVersion: 0.1.0
- Obsidian version tested against: not verified in-app at authoring time (2026-07-23)

### 0.1.0 - 2026-07-23

- Initial authored release of the Student role starter vault. Includes Courses, Assignments, Reading, and Exam-Prep folders; one course note, two assignment notes, and one reading note with illustrative fictional content; Assignment and Course templates; and an "Assignments to do" Bases saved view.
