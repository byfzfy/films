---
name: blocky-lighting
description: "Use when lighting a Roblox Style scene: the warm golden look as first choice, a key, fill and rim light for every person, sky pictures, the 12 finished moods, lamps that burn or go out, dark scenes that stay readable on a phone, and how to measure a picture."
---

# Light for block worlds

## Purpose
Blocks have flat sides. Without good light they look like a menu picture. Warm light, an own light for each face and a bright edge make them look like a film.

## When to use
When a scene gets its `look`, when the mood of the story turns, and when people melt into the background.

## Techniques
1. **Warm golden light is the normal case.** `gold` is what a scene gets when it names no look: low warm sun, evening sky, exposure +.19, a soft glow. Take another mood only when the story asks for it, and come back.
2. **`gold` is not `golden`.** `golden` is the older mood; with the classic body it has the same sky picture, but other sun, fog and lights. All moods: gold morning day golden dusk night storm indoor_day indoor_evening lab cave dark.
3. **Every person has three own lights**, set by the program:

| Light | Where | What it does |
|---|---|---|
| key | 45 degrees beside the camera, above the head | one bright and one softer side, the face stays readable |
| fill | other side of the camera, low, weak | the dark side never gets black. In `gold` it is cool violet |
| rim | behind, high | a bright edge that separates the person from the wall |

They touch only this person, stand on the side the face looks to and keep that side for the whole scene. You do not place them.
4. **Skies** are pictures we painted ourselves with `studio/blender/blocky/assets/make_sky.py`, in `studio/blender/blocky/assets/sky/`: `evening_gold` for `gold` and `golden`, `day_blue`, `morning_soft` and `dusk_violet` for day, morning and dusk. Only the shapes of the clouds come from a free picture (Poly Haven, CC0). Four downloaded Poly Haven skies lie beside them; no mood uses one directly. The program turns the sky so that its sun stands where our sun lamp stands.
5. **Rooms have their own two warm looks** (since 2026-12-23): `room_day` for classroom, hallway, kitchen and hospital, `room_evening` for bedroom and living room. With `room_evening` build the room with `sun=False`. `indoor_day` and `indoor_evening` are the older, cooler ones and stay for the old body. Seen on stills of all rooms and in `blockyclassicw`.
6. **Warm against cold.** A cool fill or a blue window makes the warm light look warm. All orange looks dull.
7. **Lamps have names.** `lamps=dict(night=0)` switches one off in a scene. A lamp that goes out on a word is a story event. The three lights of the people do not go out with it: change the look at the same moment too. Tried in stills of the bedroom (2026-12-23) with `lamps=dict(night=0, ceiling=0)`: both lamps go dark and so does the light on the floor, but walls and person stay easy to see. For real darkness take a darker look as well.
8. **Dark is not black.** The face stays the brightest thing or stands in front of the brightest thing.
9. **Air.** The fog in a mood makes far things paler. That is why the people stand out.
10. **The same place keeps its light** until the story changes it.
11. **No white flash**, also not for a hit. Use a short brighter lamp or sparks.

## How we do it
```python
dict(look="gold")                                                    # part of a scene; or leave it out
dict(look="indoor_evening", lamps=dict(night=[(0, 1), (1.2, 0)]))    # the lamp dies at 1.2 s
dict(look=("indoor_day", "dark", 1.1, 1.5))                          # from one mood to the other between two seconds
```
A new mood is one line in `LOOKS` of `world.py`, copied from `studio/blender/blocky/looks.py` and changed. `people` holds strength and colour of key, fill and rim, `expo` the exposure, `glow` the soft glow, `hdr` the name of the sky. A mood without `people` gets three lights worked out from its other colours. The general rules are in the skill `cinematic-lighting`.

## Examples from our films
- `studio/blender/blockyclassic/` is lit with `gold`. Seen on its stills of 2026-12-23 (`C:/Users/gabri/studio-cache/classic/t1/`): both faces stay readable, also the dark skin; the near faces have an orange edge. After those stills `gold` was changed twice on the same day: it got our own evening sky (blue with orange clouds, `assets/sky/evening_gold.hdr`), then less sun and rim light, because a yellow shirt had turned peach. Before and after: `studio/blender/blocky/pictures/classic_gold_before_after.jpg`. The finished video of `blockyclassic` still shows the stronger version.
- With and without the three lights: `C:/Users/gabri/studio-cache/classic/proof3.jpg`. The upper row has them, the lower row (old body) has not: its faces are visibly darker.

## Common mistakes
- Warm everywhere without anything cool.
- The sun of the sky picture on the other side than the shadows. The program prevents it; it comes back when a new mood gets a sky and its `dir` is changed by hand in one scene only.
- `indoor_evening` with sun beams from the window: use `sun=False` when you build the room.
- Every lamp at full strength.
- A night scene that was only looked at large and bright.
- Faces so orange that a sick or frightened skin tone is lost. Then lower the colour of `people`, not the whole scene.

## Quality checks
- `python -X utf8 studio/tools/light_check.py <pictures> --dark` for dark scenes.
- `python -X utf8 studio/tools/scene_look.py <film>`: jumps in brightness from scene to scene.
- Every person in the still: is there a bright edge, and is the face readable on its dark side?
- Shrink the picture to 60 pixels: the first spot you see must be the face or the thing that matters.
- Read the Blender log for "missing shadows": three lights per person are many. Twelve people in one street scene gave no such line in a still (2026-12-23, full size, wide). More than twelve was not tried; for crowds use the crowd of the places.

## Sources
- `studio/blender/blocky/looks.py` (all moods), `studio/blender/blocky/stage.py` (sky, key, fill, rim), `studio/blender/blocky/engine.py`
- Skies and licence: `studio/blender/blocky/assets/CREDITS.md`
- Golden light and three lights per person: `research/roblox-style/GUIDE-KREELUX.md`

## Proven
- Nothing with viewers: no Roblox Style film has been published (2026-12-23).

## Experimental
- The strengths and colours of `gold` were chosen by eye on test pictures. That golden light in every scene does not get boring over 5 minutes is not tested.

## Lessons
`node studio/web/cli.mjs lessons scenes <film>` before the step. New ones with `... learn <category> "<rule>" --evidence "<proof>"`. A lesson without proof stays untested.
