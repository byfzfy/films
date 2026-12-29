---
name: stickman-visual-metaphors
description: "Use when a film has animation: stick / Stickman and an idea must become a picture without words: one object that carries the meaning, rules for how it changes, planted early, changed by action, tests for clarity, and pictures that are used up."
---

# One thing that carries the idea

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again: cinematic 3D stick figures, first reference MindFrame Animation. For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
Turn a word like discipline into a thing that can be carried, lost and found.

## When to use
For films without dialogue and whenever a label or a sentence has to explain the scene.

## Techniques
**1. One thing per film.** It has a rule: *it becomes brighter with everything hard he does.* Write the rule down before the scenes.

**2. It can do four things**: grow, shrink, be lost, be shared. Use at least three.

**3. It costs something to have it.** It has weight, takes a hand, must be fed.

**4. He changes it by doing, never by feeling.** Cause and change in the same picture.

**5. The opposite has a body too**, somebody comfortable in the same room.

**6. Show the rule twice small, then once big.** The third time it surprises.

**7. The last picture shows what it means for others.** Then stop.

| Idea | Used up | A fresh thing to try |
|---|---|---|
| discipline | chain, mountain with a flag alone | a small light, a path worn into a floor, a wall with one brick a day |
| laziness | sofa monster | a coat that gets heavier the longer it is worn |
| distraction | phone with claws | a balloon at the belt, one more every hour |
| past | shadow, ball and chain | luggage he packs himself |
| comparison | mirror | a window in which the neighbour is always further |

## How we do it
A thing with light: `lit={"lantern": [(0, .3), (2, 1.2)]}` and `hold` with `"hangR"`. Own things go into `world.py`. Growing: `size`, colour out of a body: `grey`.

## Examples from our films
- `studio/blender/zzstickwide/shots.py`: the light. Almost out in the storm, a spark beside the bed, brighter at the desk, in the gym, in the rain; lost in the fall, found again; at the top others come with small lights of their own.

## Common mistakes
- Two metaphors in one film.
- A thing that changes and nobody sees why.
- A sign with the word on it.
- A flag and a summit as the only end: we use them only because the others are the end, not the flag.

## Quality checks
1. Show five stills to somebody: can he say the rule of the thing?
2. Take the thing away: does the story still work? Then it is decoration.
3. Is the change visible at 200 px?

## Sources
- `research/controls-styles/watched/STICKMAN.md` part 5

## Proven
- On stills the light can be followed through all nine scenes (looked at by us, not by strangers).
- With viewers: nothing. No film in this style has been published (2026-12-23).

## Experimental
- The table of fresh things: ideas, none is made except the light.
