---
name: cinematic-lighting
description: "Use when lighting or colouring a set or scene in Blender EEVEE: key, soft and edge light, lamps that are really there, beams, blinds, haze, contact shadows, night, colour grade, equal brightness from scene to scene, and which EEVEE settings do what. Includes the light helpers of studio/blender/cinema.py."
---

# Light and colour

## Purpose
Light says where we are, what time it is, what we feel, and where to look.

## When to use
When a place is built, when a mood changes inside the story, and when people look pasted on.

## Techniques
1. **Every light has an owner** in the place: lamp, window, fire, moon, screen. If nothing makes it, take it out.
2. **Main light and soft light.** Friendly scene about 2 to 1, tense 4 to 1, scary 8 to 1. Darker soft side, not brighter main side.
3. **Edge light** only on the outer line of a dark person, from the side of the real source.
4. **Warm against cold.** One warm source in a cold place pulls the eye. Keep skin in one colour family over the whole film.
5. **Night is not black.** Dark parts lean to blue-violet, lit parts to orange, leave detail on the floor, keep faces the lightest thing.
6. **Shape.** Blinds, a door gap, leaves: light with a shape makes a place real and gives moving people something to walk through.
7. **Air.** Two or three thin veils between the layers. What is far gets paler and closer to the sky colour.
8. **Contact.** A dark, soft spot exactly under every sole and every prop. It decides whether things float.
9. **Change of light = change of story.** Let it happen inside the scene (0.6 to 1.2 s) when the words say it.
10. **Same place, same light.** Direction, colour and brightness stay from scene to scene until the story changes them.
11. **Fire and lamps** flicker less than 15 % up and down.

## How we do it
A mood is one line in `LOOKS` of `world.py` (sky, sun, main light, edge, shadow colour). A scene names it, or fades between two: `look=("day", "noon", -.2, 1.0)`.
```python
# needs Blender, the template (base/) and its world.py
AIR["room"] = [shaft((-2.4, .9, 2.6), (.2, .2, 0), .7, 1.6, "#ffd9a0", .14),      # sun through the window, dust in the air
               haze(2.6, "#7fa0d8", .16), haze(5.0, "#7fa0d8", .24)]               # two veils: depth
slats = stripes(-2.5, 1.1, 1.7, 1.3, 1.5, n=8)                                      # blinds: real stripes on wall and people
GRADE = ("#8fa6ff", "#ffe2b8", 1.06, 1.04)                                          # cool shadows, warm lights, a little contrast
```
- `lit_people()` lets the drawn people take the real light of the set (`lit=(.85, 1., .3)` in a mood: how much, neutral level, how much colour stays in full shadow). Older films draw people with their own colour only, so shaped light did not reach them.
- **What the EEVEE switches do** (from the Blender manual): *ray tracing* sees only what is in the picture; surfaces rougher than its threshold use *Fast GI*. Fast GI as "Ambient Occlusion" is the fast one (we use it, distance 1.4 m: soft contact), as "Global Illumination" light also bounces, and costs more. *Real fog* costs memory and grain and throws no shadows onto things; `shaft()` and `haze()` cost almost nothing. A spot lamp's size does not soften the edge of its cone.
- Many lamps with shadows need `shadow_pool_size = "1024"`, or shadows vanish.

## Examples from our films
- Mood from story: `studio/blender/shadow/shots.py:95` (`rule`): day turns to noon while the words say it.
- One lamp as the plot: `studio/blender/shadow/shots.py:121` to `:126`: the closer the lamp, the bigger the shadow.
- Warm lab against orange street: `studio/blender/strength/film.py` (table `LK`): three moods for the whole film.
- Clock and lamps go together: `studio/blender/fallup/shots.py:153` (`boiler`): `lamps=(1.6, 1, 1, 1)`.

## Common mistakes
- Fill light everywhere: everything readable, nothing important.
- Edge light around every arm and leg.
- Shadow under a person in the air, or feet with a gap to their shadow.
- Night scene judged on a bright monitor. Check on a phone at half brightness.
- Changing the grade to save a badly lit scene.

## Quality checks
- `python -X utf8 studio/tools/light_check.py <pictures> --dark` measures a dark room: middle brightness 24 to 42 of 255, 30 to 58 % nearly black, 0.3 to 4 % very bright.
- What each setting costs in seconds per picture: `studio/render/BENCHMARK.md`, part "Light in dark rooms".
```
python -X utf8 studio/tools/scene_look.py <film>      # too dark, burned out, jumps in brightness from scene to scene
```
- Squint, or shrink the still to 60 pixels: the face or the thing must be the first spot you see.
- Read the Blender log for "missing shadows" after every render.

## Sources
- Blender manual 5.x, EEVEE: ray tracing, volumes, limitations (bundled manual, read 2026-12-23): `manual/render/eevee/render_settings/raytracing.rst`, `volumes.rst`, `limitations/limitations.rst`
- StudioBinder, lighting ratios: https://www.studiobinder.com/blog/lighting-ratios (search summary 2026-12-23, page not opened; two ways to count a ratio exist)
- `research/studio-upgrade/creators/ricks-rooms.md`: brightness and colours of dark rooms, measured from frames
- `studio/render/BENCHMARK.md` (own measurements)

## Proven
- Contact shadow under the sole, edge light only outside, flicker under 15 %, shadow pool 1024: each fixed a fault we saw.

## Experimental
- Lit people, beams, blinds, veils and the grade (new 2026-12-23, compared with the old look only by the studio itself).
- The light ratios for mood.
