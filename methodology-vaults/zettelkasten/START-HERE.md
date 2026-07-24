# Start Here

Welcome to the Zettelkasten starter vault. This note orients you to the method and to the layout of this vault.

---

## What is Zettelkasten?

Zettelkasten is a note-taking method built around one discipline: each note holds exactly one idea, and every note connects to other notes by explicit links. Over time, a network of ideas grows that can surprise you by generating new connections - associations you did not plan when you wrote the individual notes.

The method was developed by Niklas Luhmann, a German sociologist who produced an extraordinary body of work with the aid of a physical card index containing some 90,000 slips. The modern workflow described by Sonke Ahrens in "How to Take Smart Notes" (2017) brings the same discipline into digital tools.

---

## The three things that make it work

### 1. Atomic permanent notes

Each note makes one claim or captures one idea. The atomic constraint is the hardest discipline to maintain - the instinct is to keep adding related points to the same note. Resist it. If a second idea is worth recording, give it its own note and link back.

A good atomic note:

- Has a title that states its claim (not just a topic heading like "Memory")
- Can be read and understood without reference to the note that prompted it
- Is written in your own words, not quoted text
- Points outward to related notes with `wikilinks`

### 2. Unique IDs

Every permanent note carries a unique identifier. The most common convention today is a timestamp in `YYYYMMDDHHmm` format, embedded in the filename - for example `202607221015 - Habits are formed through cue-routine-reward loops.md`. The ID appears in the `id:` frontmatter field too, so it survives a file rename.

The ID gives you a stable reference point. Even if you later rename or split a note, the ID in the original note's `id:` field records where the idea lived.

### 3. Dense linking

Links are the value. A permanent note that links to nothing contributes little; one that links to three or four related notes enriches the network. When you write a new note, ask: what else in my slip-box connects to this idea? Add a link in both directions when you can.

---

## Index and structure notes

A single entry point into a cluster of related notes is called a structure note or index note. It does not itself contain a new idea; instead, it maps a set of permanent notes and makes the cluster navigable.

This vault includes one structure note, `Index - Habit Formation.md`, which lists and briefly annotates the four example permanent notes. As your own note collection grows, you will find that structure notes emerge naturally when a topic cluster becomes hard to navigate without a map.

---

## How this vault is laid out

```
zettelkasten/
  README.md                          - repository metadata, context primer, independence statement
  START-HERE.md                      - this file
  Index - Habit Formation.md         - structure note: entry point into the example cluster
  202607221015 - Habits are formed through cue-routine-reward loops.md
  202607221030 - Keystone habits create cascading behavioral change.md
  202607221045 - Implementation intentions increase habit follow-through.md
  202607221100 - Habit stacking pairs new behaviors with existing ones.md
  Templates/
    Atomic Note Template.md          - copy this when creating a new permanent note
```

---

## Getting started with your own notes

1. Open `Index - Habit Formation.md` and read through the four example notes, following the links between them.
2. When you are ready to write a new permanent note, open `Templates/Atomic Note Template.md`, copy its structure, and create a new file named `YYYYMMDDHHmm - Your idea title.md` (replace with the current timestamp and your idea).
3. Fill in the `id:` frontmatter field with the same timestamp, write your one idea, and add links to any related notes you already have.
4. Return to existing notes that connect to your new one and add a link back to it from them.

The network grows in both directions. That reciprocal linking is what makes Zettelkasten different from a simple note archive.
