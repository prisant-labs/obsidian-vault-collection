# zettelkasten

A starter vault demonstrating the Zettelkasten method: atomic permanent notes, unique IDs, and dense linking. Part of the [Obsidian Vault Collection](https://github.com/prisant-labs/obsidian-vault-collection) methodology family.

## What this vault is

This is a bare-but-worked Zettelkasten starter. It contains four example permanent notes on a single theme (habit formation), an index structure note that serves as an entry point into that note cluster, a template for creating new atomic notes, and orientation material to help you understand the method before you write your own notes.

The content is illustrative sample content - it exists to show how the method works in practice, not to serve as a reference on habit science. The habit-formation ideas it draws on are real and established; each example note cites its source in a References section, so the vault models the source-tracking discipline the method depends on.

## Scaffolding and folder overview

- `START-HERE.md` - read this first; explains the method and how this vault is laid out
- `Index - Habit Formation.md` - a structure note mapping the example note cluster
- `202607221015 - Habits are formed through cue-routine-reward loops.md` - example permanent note
- `202607221030 - Keystone habits create cascading behavioral change.md` - example permanent note
- `202607221045 - Implementation intentions increase habit follow-through.md` - example permanent note
- `202607221100 - Habit stacking pairs new behaviors with existing ones.md` - example permanent note
- `Templates/` - Atomic Note Template; set this folder as your template source in Obsidian settings

## How to use it

**Open as a vault:** in Obsidian, choose "Open folder as vault" and select this folder.

**Pull just this folder** with degit, without cloning the whole repository:

```
npx degit prisant-labs/obsidian-vault-collection/methodology-vaults/zettelkasten
```

Once the vault is open, start with `START-HERE.md`. Then open `Index - Habit Formation.md` to see what a structure note looks like, and follow the `wikilinks` between the example permanent notes to see how ideas connect across notes.

When you are ready to write your own notes, open `Templates/Atomic Note Template.md`, copy its structure, and give your new note a timestamp ID filename in the format `YYYYMMDDHHmm - Your idea title.md` (for example `202609151430 - Spaced repetition distributes practice over time.md`).

## Context primer

Zettelkasten (German: slip-box) is a method developed by the German sociologist Niklas Luhmann (1927-1998), who used a physical card index to produce more than 70 books and 400 scholarly articles over his career. The modern description most widely followed today is Sonke Ahrens's "How to Take Smart Notes" (2017, Sönke Ahrens; ISBN 978-1542866507), which translates Luhmann's practice into a contemporary workflow accessible to anyone. The community site zettelkasten.de (https://zettelkasten.de) provides extensive practical guidance and is an active reference for practitioners.

The core insight is that ideas grow when they connect to existing notes, not when they sit isolated in folders. Writing forces understanding; a densely linked slip-box becomes a thinking partner rather than a mere archive.

## Independence statement

This vault is an independent interpretation of the Zettelkasten method, created for the Obsidian Vault Collection project. It is not affiliated with, endorsed by, or sponsored by Sonke Ahrens, the publishers of "How to Take Smart Notes", or the operators of zettelkasten.de. The canonical descriptions of the method are Ahrens's book and the zettelkasten.de site; this vault is a starter that interprets those descriptions for use in Obsidian. All worked example content is illustrative only.

## Version and changelog

- vaultVersion: 0.1.0
- Obsidian version tested against: 1.8.x (2026-07-22)

### 0.1.0 - 2026-07-22

- Initial authored release of the Zettelkasten starter vault. Includes four worked permanent notes on the theme of habit formation, an index structure note, an atomic note template, START-HERE orientation, and this README.
