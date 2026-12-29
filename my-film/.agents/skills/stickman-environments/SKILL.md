---
name: stickman-environments
description: "Use when a film has animation: stick / Stickman and a place is chosen, lit or built: nine finished 3D places, three layers of depth, one warm lamp in a cool dark world at the goal, haze, contact shadow, wet reflections, things that move by themselves, own places, and readable figures in the dark."
---

# Places for stick figures

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again: cinematic 3D stick figures, first reference MindFrame Animation. For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
A simple figure needs a real place: depth, light and weather tell where and how hard it is.

## When to use
When `set=` and `look=` are chosen, and before a new place is built.

## Techniques
**1. Front, middle, back.** Something near the lens, the stage with one thing to work on, then wall, houses, sky. Haze separates them.

**2. Cool dark world, one warm light, and it stands where the goal is.** Seen in nearly all watched films. The light may also be carried.

**3. The figure is the brightest or the clearest shape.** Behind him a calm area. Then the ink line does the rest.

**4. Eight to fifteen things that explain the place in half a second.** A gym is a bar, a bag, dumbbells, a clock.

**5. Something moves by itself**: rain, curtain, dust in the lamp, embers, leaves, water.

**6. Small soft shadow under the feet, always.** Mirrors only on wet or polished ground.

**7. The same place changes with the story**: morning, night, weather, worn floor. That is cheaper and says more than a new place.

## How we do it
```python
dict(set="gym", look="night", ...)      # moods: night late lamp rain cold dawn sunset day stage ember
```
bedroom, gym, street, track, mountain, hall, office, pit, empty: `studio/blender/stick/pictures/places.jpg`, code `studio/blender/stick/stick_places.py`, moods `studio/blender/stick/stick_looks.py`. Own places go into `world.py` of the film, see `studio/blender/zzsticktall/world.py`. Lamps in hands: `lit=`.

## Examples from our films
- `studio/blender/zzstickwide/shots.py`: the office uses the mood `late`: everything off, only what he brought gives light.
- `studio/blender/zzsticktall/world.py`: three pillars over lava, built from parts of `pit`.

## Common mistakes
- Furniture between camera and hands.
- Everything equally bright. On a phone nobody finds the figure.
- Looking past the end of a set: check the edges in wide pictures.
- On the mountain the ground climbs: `track` follows, `push` and `travel` need real heights.

## Quality checks
1. Picture at 200 px: where are we, who is it, where is the goal?
2. `python -X utf8 studio/tools/light_check.py <pictures> --dark`
3. Corners of the picture: no hole in the set.

## Sources
- `research/controls-styles/watched/STICKMAN.md` parts A2 and A3 (light values measured)

## Proven
- On pictures: nine places drawn, looked at beside pictures of the reference (`studio/blender/stick/pictures/places.jpg`).
- With viewers: nothing. No film in this style has been published (2026-12-23).

## Experimental
- Our places have fewer things and simpler surfaces than the newest films of the reference. More detail is the next step, not a finished one.
