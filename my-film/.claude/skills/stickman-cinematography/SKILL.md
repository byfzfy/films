---
name: stickman-cinematography
description: "Use when a film has animation: stick / Stickman and cameras are planned: standard side and corner views, figure size on a phone, tracking runs and climbs, push-in on work, pull-back that changes the meaning, orbit and low angle as own choice, lanes with own cameras, room for the score board."
---

# Camera for stick figures

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again: cinematic 3D stick figures, first reference MindFrame Animation. For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
The picture must stay readable at the size of a thumb and still feel like a film.

## When to use
When `cam=` is written. General rules: `cinematic-camera`, `shot-composition`, `scene-continuity`.

## Techniques
**1. Standard**: from the side or three quarters into a corner, height of the chest. A walk seen from the front says nothing.

**2. Size of the figure**: 25 to 45 % of the height in scenes, never below 10 % (lanes, crowds).

**3. Moves and their reason**

| Move | When |
|---|---|
| `track` | he covers distance; stays at about half of the width, room in front |
| `push` | the work gets harder, a decision comes nearer |
| `pull` or `travel` back | what the work has become; who else is there |
| `orbit` | somebody shows off, or the other side changes the meaning |
| low angle | the task is bigger than he is, or he has become bigger |
| `hold` | he moves so much that the camera must not |

Orbit and low angle were not found in the watched Shorts except one swing; the director wants them. So they need a reason each time.

**4. Follow the thing that matters.** When the light rolls away, the camera goes with the light.

**5. Tall with a score board**: heads below 27 % of the height, feet above 78 %. Aim above the heads.

**6. Lanes**: every lane has its own camera, same size of figure in all, all move at the same calm speed.

## How we do it
```python
cam=track("Y", "why", off=(1.1, -3.7, .25), h=.95, lens=42)
cam=orbit("T", "why", -40, 26, r=4.7, h=1.12, z=(-.2, .25), lens=36)
```
All moves: `studio/blender/cinema.py`. `why` is not optional.

## Examples from our films
- `studio/blender/zzsticktall/shots.py`, scene `show`: half a circle around the one who wants to be looked at.
- `studio/blender/zzstickwide/shots.py`, scene `top`: starts low and near, ends far away, and only there we see that three others follow. Scene `gym`: still camera.

## Common mistakes
- Heads behind the score board. `data` reports it now.
- Three pushes in a row.
- Similar size and angle on both sides of a cut: it looks like a jump.

## Quality checks
1. `python -X utf8 studio/tools/cuts.py <film> --probe`
2. `blender -b --factory-startup -P studio/tools/scene_audit.py -- <film>`. Its line "the camera does not move at all" is wrong for orbits and pushes toward a person: it measures how the target moves in the picture.
3. Sheet of all scenes at 200 px width.

## Sources
- `research/controls-styles/watched/STICKMAN.md` part A4, `studio/blender/cinema.py`

## Proven
- On pictures: each move above was drawn and looked at (2026-12-23).
- With viewers: nothing. No film in this style has been published (2026-12-23).

## Experimental
- Sizes for lanes with a board come from one film.
