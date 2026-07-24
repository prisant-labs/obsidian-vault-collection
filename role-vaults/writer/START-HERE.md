# Start Here

Welcome to your fiction writing vault. This note orients you to the layout and
gets you drafting as fast as possible.

## What you have

This vault is organized around how a novelist actually works: scenes and chapters
as prose files, characters and locations as reference cards, a visual story map
for the big picture, and a saved view so you can always see where your draft stands.

## Folder map

| Folder | What goes here |
|--------|---------------|
| `Manuscript/` | Chapter drafts - one file per chapter, longer connected prose |
| `Scenes/` | Scene-level notes with typed frontmatter (status and point of view) |
| `Characters/` | One note per character: background, arc, relationships |
| `Locations/` | Setting cards for every place in your story |
| `Plot/` | Beat sheets, act outlines, timeline notes |
| `Templates/` | Starter templates for new scenes and characters |

## Worked examples included

Two scenes, one character note, and one location note from a fictional novel called
"The Hollow Shore" show how the vault works in practice. Read them, then clear them
and replace with your own project.

- [[Scenes/The Arrival]] - opening scene, status: revised, POV: Mara Okonkwo
- [[Scenes/The Lighthouse at Midnight]] - later scene, status: draft, POV: Mara Okonkwo
- [[Characters/Mara Okonkwo]] - the protagonist's reference card
- [[Locations/The Hollow Shore Village]] - the primary setting

## Where to start

1. Open `Story Map.canvas` to see the three-act arc. This is your top-level view of
   the story shape. Rearrange the cards and add your own plot beats.
2. Open `Scenes by status.base` to see the filtered list of scenes with status as the leading column.
   As you write, update the `status` field on each scene note to track your progress.
3. Use `Templates/Scene Template` when you create a new scene note. The typed
   frontmatter (`type`, `status`, `pov`) keeps the saved view working.
4. Use `Templates/Character Template` for each new character you introduce.

## Typed frontmatter on scene notes

Every scene note carries three frontmatter fields:

```yaml
type: scene
status: draft        # allowed: outline, draft, revised, final
pov: "Character Name"
```

Keep `status` to one of the four allowed values so the Bases view stays accurate.
The `pov` field is a free string - just the character name whose perspective drives
the scene.

## Tips

- Link character and location notes inside your scene notes with wikilinks:
  `[[Characters/Mara Okonkwo]]`, `[[Locations/The Hollow Shore Village]]`.
- The `Plot/` folder is the right place for a master outline or beat sheet before
  you break it into individual scene notes.
- `Manuscript/` works well for chapter-level prose once you have a scene plan.
