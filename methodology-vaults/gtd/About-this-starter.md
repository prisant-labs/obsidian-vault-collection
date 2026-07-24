# About This GTD Starter

This note explains exactly what this vault is, what it is not, and where a real-world GTD setup typically goes further.

## What this vault is

This vault demonstrates the GTD method skeleton using **core Obsidian only**. Every note opens and functions with a fresh Obsidian install and no community plugins enabled. The five canonical GTD lists, a Projects folder, worked example notes, and action-note templates are all built from standard Obsidian markdown notes and YAML frontmatter.

The goal is to give you a clear, followable picture of the GTD structure before you decide what to add on top of it.

## What a production GTD setup usually adds

In practice, most Obsidian GTD users reach for one or more community plugins to extend the core method. This vault deliberately omits all of them, but here is where they typically fit:

- **Tasks plugin** - lets you query action notes across your vault into filtered views (for example, "all @computer actions due this week"). Without it, `Next-Actions.md` is a hand-maintained list that you update yourself.
- **Kanban plugin** - provides a board view for visualizing projects or action queues by context.
- **Dataview** - enables dynamic query views over frontmatter fields, replacing or supplementing the hand-maintained lists in this vault.
- **Templater** - extends Obsidian's core templates with dynamic content (inserting today's date, prompting at note creation time).
- **Periodic Notes** - automates the creation of weekly review files with date-stamped filenames.

Adding these plugins is a decision you make after you understand what the plain method gives you. Start here first.

## Where to add plugins later

1. In Obsidian, open Settings > Community plugins and enable community plugins.
2. Browse the community plugin directory and install the plugin you want (for example, Tasks or Kanban).
3. For the Tasks plugin: replace the hand-maintained items in `Next-Actions.md` with a Tasks query block that pulls action notes by their `status` and `context` frontmatter values.
4. For Dataview: write a `dataview` code block that queries the `Projects/` folder by `status` frontmatter to generate a live project list.

The typed frontmatter on action notes in this vault (`type`, `status`, `context`, optional `due`) is designed to be compatible with these plugins when you add them. The schema was chosen with that future use in mind.

## Canonical source and independence

The GTD method is described in: David Allen, *Getting Things Done: The Art of Stress-Free Productivity* (2001; revised edition 2015, Penguin Books).

This vault is not affiliated with, endorsed by, or sponsored by David Allen or the David Allen Company. See `README.md` for the full independence statement.
