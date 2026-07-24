# GTD Starter Vault

A faithful, minimal, worked interpretation of David Allen's Getting Things Done methodology for Obsidian.

## What this vault is

This vault is a bare-but-worked GTD starter. It demonstrates the canonical GTD workflow - Capture, Clarify, Organize, Reflect, Engage - using core Obsidian features only, with no community plugins required. You get a working folder structure, illustrative example notes showing items moving through the GTD flow, and templates to build from.

This is a method skeleton, not a production GTD system. Read `About-this-starter.md` for the full explanation of what is and is not included, and where community plugins fit when you are ready to go further.

## Scaffolding and folder overview

- `START-HERE.md` - orientation to the GTD method and this vault's layout
- `About-this-starter.md` - scope statement: skeleton only, not a production setup
- `Inbox.md` - capture everything here first; process regularly
- `Next-Actions.md` - your master list of doable next actions, organized by context
- `Someday-Maybe.md` - ideas and items you may want to act on someday
- `Waiting-For.md` - items you have delegated or are waiting on someone else to complete
- `Weekly-Review.md` - the weekly review ritual that keeps the system current
- `Projects/` - one note per active project (anything requiring more than one action)
- `Examples/` - four worked example notes showing the GTD flow with illustrative fictional content
- `Templates/` - starting points for new action notes and project notes

## How to use it

1. In Obsidian, choose "Open folder as vault" and select the `gtd/` folder.
2. Read `START-HERE.md` for an orientation to the GTD method and to this vault's layout.
3. Browse the worked examples in `Examples/` and the project note in `Projects/` to see typed frontmatter and the GTD lists in use.
4. Start capturing in `Inbox.md`. Process items into `Next-Actions.md`, `Projects/`, or `Someday-Maybe.md`.
5. Run the `Weekly-Review.md` ritual each week to empty your inbox and update your lists.
6. Use the templates in `Templates/` when creating your own notes.

To pull just this folder without cloning the full repository:

```
npx degit prisant-labs/obsidian-vault-collection/methodology-vaults/gtd
```

## Context primer

**GTD (Getting Things Done)** is a personal productivity methodology created by David Allen. The core premise is that your mind is for having ideas, not for holding them. Every open loop - every unwritten task, commitment, or intention - drains cognitive energy. By capturing every open loop into a trusted external system and processing it through a clear workflow, you free up that energy for focused work.

The five stages of GTD:

- **Capture** - collect everything into a single Inbox as it arises, with zero filtering
- **Clarify** - process each Inbox item: is it actionable? What is the next physical action?
- **Organize** - place each clarified item in the right list (Next Actions, Projects, Someday/Maybe, Waiting For, or Reference)
- **Reflect** - review your lists regularly; the Weekly Review is the cornerstone of the system
- **Engage** - choose your next action with confidence, knowing your system is complete and current

**Canonical source:** David Allen, *Getting Things Done: The Art of Stress-Free Productivity* (2001; revised edition 2015, Penguin Books). ISBN 978-0-14-312737-4.

## Independence statement

This vault is an independent interpretation of the GTD method, created for the Obsidian Vault Collection project. It is not affiliated with, authorized by, or endorsed by **David Allen** or the **David Allen Company** (davidco.com). "Getting Things Done" and "GTD" are registered trademarks of the David Allen Company. This vault is a fan-authored educational scaffold that cites the canonical source; no proprietary content has been reproduced or redistributed. For the authoritative treatment of the method, read the canonical source listed above.

## Version and changelog

- vaultVersion: 0.1.0
- Obsidian version tested against: not verified in-app at authoring time (2026-07-22)

### 0.1.0 - 2026-07-22

- Initial authored release of the GTD starter vault. Includes five GTD lists (Inbox, Next Actions, Someday/Maybe, Waiting For, Weekly Review), a Projects folder with one worked example project, four worked example notes in Examples/, two templates (Action Note, Project Note), and the About-this-starter explainer.
