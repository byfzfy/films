---
name: stickman-physics
description: "Use when a film has animation: stick / Stickman and things fall, fly, roll, break, swing or hit: gravity numbers, falls off an edge, thrown things, ropes, dust and splinters, hit pause, shake, slow motion, and a deterministic result that is the same in every render."
---

# Weight, falls and blows

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again: cinematic 3D stick figures, first reference MindFrame Animation. For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
Things and bodies must obey the same gravity, and every blow must cost something.

## When to use
When somebody falls, throws, pulls, is hit, or when the danger is a machine or a place.

## Techniques
**1. One gravity.** 9.8 m/s2: .5 s = 1.2 m, 1 s = 4.9 m. A fall that must be read may be slowed, for the whole picture, never only for the body.

**2. A blow in five steps.** Wind-up, contact, everything stands still for 2 to 4 pictures (`stop`), the hit one leaves the ground or bends, dust. Then rest.

**3. Few and soft.** One shake per blow, two or three pictures long. Splinters from the point of contact. No white pictures.

**4. The thing answers.** Stone cracks a little more with every blow, rope tightens, floor gives dust under the feet. Marks stay.

**5. Everything is calculated from the time.** No simulation that depends on the picture before: single scenes can be drawn again and still fit.

**6. Water, lava, weather rise steadily** so that the viewer can guess when it is over.

## How we do it
```python
fall=dict(M=[(t, -4.0)])                         # gravity from second t, use the movement "flail"
hold=dict(ball=[(0, ("D", "R")), (1.2, (2.4, 0, .1), .6, .8)])    # thrown: .6 s, .8 m high
hit=[1.6], hitk=.8, stop=[(1.6, .10)], slow=[(1.7, 2.3, .35)]
fx=[dict(k="dust", t=1.6, at=(0, 0, 0)), dict(k="shards", t=1.6, at=(0, 0, 1))]
```
Effects: `studio/blender/stick/stick_fx.py`.

## Examples from our films
- `studio/blender/zzsticktall/shots.py`, scene `slip`: foot caught in the rope, step over the edge, fall in slow motion, camera goes over the edge with him.
- `studio/blender/zzstickwide/shots.py`, scene `fall`: the lantern flies .6 s, hits, sparks, keeps a weak light.

## Common mistakes
- A body that falls slowly while the dust falls fast.
- Shake in every scene. Then none is a blow.
- `fall` without a step over the edge: he sinks through the stone.

## Quality checks
1. Strip of the blow, every second picture: is there a still moment?
2. Does the thing look different after the blow?
3. Draw one scene twice: same pictures.

## Sources
- `research/controls-styles/watched/STICKMAN.md` part A5 (blows, measured), our engine

## Proven
- On our own pictures: fall, thrown lantern and rope run as calculated (2026-12-23).
- With viewers: nothing. No film in this style has been published (2026-12-23).

## Experimental
- Strength of shake and length of the pause are set by eye.
