# Choosing a Methodology

**Document type:** Explanation / how-to (Diataxis). **Goal:** understand the four methodology starter vaults in this collection and pick the one that fits your situation.

**Audience:** anyone setting up a personal knowledge management system in Obsidian who wants a concrete starting point and a clear reason to start with one method over another.

## These methods are not mutually exclusive

PARA, Zettelkasten, Maps of Content, and GTD each solve a different problem. They are complementary, not competing, and many practitioners blend two or more. The starter vaults are designed so you can adopt one and grow from there, or open two side by side and compare how they feel. If you are new to all four, pick the one whose core problem matches your current pain point and revisit the others once your first vault is running.

## GTD - Getting Things Done

**The problem it solves:** your mind is full of open loops - tasks, commitments, and intentions you are trying to hold in your head. That cognitive load makes it harder to focus on the work in front of you.

**Who it fits:** people whose main pain point is task and commitment management: the sense of things falling through the cracks, or the anxiety of not knowing what you have agreed to do. It suits anyone with a high volume of incoming requests and multiple parallel projects.

**What it looks like in Obsidian:** a small set of canonical lists (Inbox, Next Actions, Someday/Maybe, Waiting For), one note per active project, and a weekly review ritual. The folder structure stays flat and process-driven rather than topic-driven. Frontmatter carries status fields (`status`, `context`, `due`) so you can filter and sort your action lists.

**Canonical source:** David Allen, *Getting Things Done: The Art of Stress-Free Productivity* (2001; revised edition 2015, Penguin Books; ISBN 978-0-14-312737-4). "Getting Things Done" and "GTD" are registered trademarks of the David Allen Company.

**Vault:** [methodology-vaults/gtd](../../methodology-vaults/gtd) - start with [START-HERE.md](../../methodology-vaults/gtd/START-HERE.md).

## PARA - Projects, Areas, Resources, Archive

**The problem it solves:** you have reference material scattered across apps and folders, and you spend too much time deciding where something belongs or hunting for it later.

**Who it fits:** people who manage ongoing work across multiple projects and areas of responsibility and want a single, consistent organizational principle for everything. It pairs especially well with project-based work and suits people who think in terms of outcomes.

**What it looks like in Obsidian:** four top-level folders numbered in actionability order (1-Projects, 2-Areas, 3-Resources, 4-Archive). Everything you capture goes into exactly one of those four buckets. The numbered prefix keeps folders sorted by how actionable their contents are, so your most urgent material is always at the top. The organizing question is always the same: how actionable is this right now?

**Canonical source:** Tiago Forte, *The PARA Method: Simplify, Organise and Master Your Digital Life* (Profile Books, 2023). Forte's original web introduction is at [fortelabs.com/blog/para](https://fortelabs.com/blog/para/).

**Vault:** [methodology-vaults/para](../../methodology-vaults/para) - start with [START-HERE.md](../../methodology-vaults/para/START-HERE.md).

## Zettelkasten - The Slip-Box

**The problem it solves:** you read and take notes but the notes do not connect to each other, so you cannot build on what you have read and your collection sits idle rather than generating new thinking.

**Who it fits:** writers, researchers, and thinkers who want to develop ideas over time - people who are trying to produce original output (essays, articles, research, books) rather than just store reference material. It rewards a slower, more deliberate note-taking practice.

**What it looks like in Obsidian:** a flat collection of atomic permanent notes, each with a timestamp ID filename (for example `202607221015 - Habits are formed through cue-routine-reward loops.md`), a single contained idea, a references section, and wikilinks to related notes. Index or structure notes serve as entry points into clusters of connected ideas. There are no topic folders; navigation flows through links, not hierarchy.

**Canonical source:** Sonke Ahrens, *How to Take Smart Notes* (2017; ISBN 978-1542866507), which translates Niklas Luhmann's original card-index practice into a contemporary workflow. The community site [zettelkasten.de](https://zettelkasten.de) is an active practitioner reference.

**Vault:** [methodology-vaults/zettelkasten](../../methodology-vaults/zettelkasten) - start with [START-HERE.md](../../methodology-vaults/zettelkasten/START-HERE.md).

## Maps of Content

**The problem it solves:** your vault is growing and navigation is getting unwieldy. You have many notes but no clear way to move through them or see how topics relate.

**Who it fits:** people who already have (or expect to have) a large, link-rich vault and want navigable structure without imposing rigid folders. It works well as a navigational layer on top of an existing vault and suits people who prefer to curate connections rather than enforce filing rules.

**What it looks like in Obsidian:** a HOME note at the top links to thematic hub notes called Maps of Content (MOCs). Each MOC curates and links to the atomic notes on its theme. As your vault grows, you add notes anywhere and then surface them in the appropriate MOC. You are building a navigational layer, not a filing system - the structure emerges from curation rather than being imposed up front.

**Popularized by:** Nick Milo through his Linking Your Thinking (LYT) framework at [linkingyourthinking.com](https://linkingyourthinking.com). The generic MOC and HOME note pattern is not affiliated with, endorsed by, or produced by Nick Milo, Linking Your Thinking, or Ideaverse.

**Vault:** [methodology-vaults/maps-of-content](../../methodology-vaults/maps-of-content) - start with [START-HERE.md](../../methodology-vaults/maps-of-content/START-HERE.md).

## Quick decision aid

| If your main need is... | Start with |
|---|---|
| Managing tasks and commitments without things falling through the cracks | GTD |
| Organizing all your information by how actionable it is, across projects and areas | PARA |
| Building a connected network of atomic ideas to support writing or research | Zettelkasten |
| Navigating a growing vault through curated hub notes rather than deep folders | Maps of Content |

If none of these feels like a clear match, start with PARA. It is the most broadly applicable and imposes the least up-front discipline: four folders, one rule (actionability), and you can layer anything else on top later.

## Combining methods

The four methods compose. Common pairings:

- **PARA + Zettelkasten:** PARA provides the top-level folder structure, organizing everything by actionability. Zettelkasten provides the note-writing practice for developing individual ideas, typically inside the Resources folder. PARA tells you where a note lives; Zettelkasten tells you how to write it and what to link it to.
- **Maps of Content layered over anything:** MOCs are a navigation technique, not a storage system. You can add a HOME note and thematic MOCs on top of a PARA or Zettelkasten vault as it grows without reorganizing anything you already have.
- **GTD + PARA:** GTD handles the action management side (Next Actions, Projects lists, weekly review); PARA handles reference storage. Together they cover both the action and the knowledge sides of personal productivity without the methods competing for the same territory.

Start with one. Add a second when you know why you need it.

## See also

- [AGENTS.md](../../AGENTS.md) - repository golden rules and layout.
- [methodology-vaults/para](../../methodology-vaults/para) - PARA starter vault.
- [methodology-vaults/zettelkasten](../../methodology-vaults/zettelkasten) - Zettelkasten starter vault.
- [methodology-vaults/maps-of-content](../../methodology-vaults/maps-of-content) - Maps of Content starter vault.
- [methodology-vaults/gtd](../../methodology-vaults/gtd) - GTD starter vault.
