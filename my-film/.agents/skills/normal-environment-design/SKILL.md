---
name: normal-environment-design
description: "Use when a place for a Normal film (drawn people in a 3D place) is chosen, built or lit: full rooms and streets with something in front, the stage, a wall, a second place behind the window, small things that tell a story, life in the background, and light that fits the situation (morning, noon, rain by day, evening, night). Not for Stickman or Roblox Style."
---

# Places and light of Normal films

> **First look at the engine.** Look at which engine this film's `film.py` is made from (the first lines of the file say it). The keys `touch`, `ride`, `props`, `gone` and `still`, `acting2.py`, `turntable.py` and the base-next examples exist only in `studio/blender/base-next`; `people2.py`, `props2.py`, `places2.py` and `camera2.py` belong to it too. A film made from `studio/blender/base` (or older) does not have them: never use these keys there and never change its engine; use the rules of this skill with the means of base/ (`studio/blender/cinema.py`, `studio/blender/motion.py`, `studio/blender/rooms/`).

## Purpose
A simple person needs a rich place. And places must differ, otherwise a film looks like one long evening.

## When to use
When the shot list gets its places and looks, and when a review says "empty", "dark" or "always the same". General craft: `environment-design`, `cinematic-lighting`.

## Techniques
- **Five layers:** close to the lens, stage, wall, second place behind window or gap, sky. Miss one and it looks like a theatre.
- **Light follows the story, not a habit.** Write the hour and the weather next to every scene. Dark is for fear and night. A sad scene in full sun is often stronger.
- **Neighbours differ:** outside and inside, warm and cold, bright and dark do not repeat more than twice.
- **Three things that tell of somebody:** height marks on the door post, shoes at the door, a child's drawing on the fridge.
- **Something lives by itself:** a cat, steam, a curtain, a passer-by, pigeons. Small and slow, never next to a face.
- **Lines in a dark colour of the place**, not black. Only people have the darkest line, so they stand out.
- **Reflections** in wet streets, floors and glass, not in a mirror next to people: they are flat drawings.
- **Same place, changed**, instead of a new place, when the story shows time or loss.

## How we do it
- **Every film:** 18 finished places in `studio/blender/rooms/README.md`; put things in front and choose a look per scene.
- **Only a film made from base-next:** `studio/blender/places2.py`: `kitchen`, `town`, `school` with looks of their own. New place there: build it inside `with Room(name), ink("#3b2430"):` and register moving things with `life(...)`.

## Examples from our films
- Thin: the street and the room of `studio/blender/auto12232/world.py`: one wall, no foreground, purple and brown to the end.
- Full: the same scenes in `studio/blender/zznormaltwo/world.py`, pictures in `research/controls-styles/normal_before_after.jpg`.

## Common mistakes
- Street lamps on in sunlight: the tree beside it burns yellow-green.
- Loud shop signs behind heads. The face needs a calm patch.
- A third of a tall picture is empty road. Go nearer or lower.
- Passers-by who cross exactly behind the hero: start them earlier or later (in base-next with `crowd=`).

## Quality checks
- Cover the people with your hand: does the place still say who lives here and what hour it is?
- `python -X utf8 studio/tools/light_check.py <pictures>`; with `--dark` only for scenes that are meant to be dark.
- One still per scene in a row: neighbours must look different at thumb size.

## Sources
- `research/controls-styles/MIKO.md`, `research/controls-styles/REFERENCES-WATCHED.md`: what was seen, with film and time (2026-12-23)
- `research/controls-styles/watched/NORMAL-MORE.md`: Niko and Ricks Clips (2026-12-23)

## Proven
- The three places run in tall and wide with people, rain and moving background (stills looked at, 2026-12-23).

## Experimental
- Brighter films: the director asked for light that fits the situation. In the watched films bright or dark did not separate strong from ordinary ones, so do not expect views from it.
