---
name: cinematic-vfx
description: "Use when adding effects: dust, sparks, embers, rubble, cracks, beams, trails, impact, hit-stop, shake, motion blur, weather and force arrows, made in Blender or with src/studio/Particles3D.tsx, and to decide when an effect should be left out."
---

# Effects

## Purpose
An effect shows a cause or a consequence. If the scene is clear without it, leave it out.

## When to use
On a contact, a break, a landing, a change of the world. Never as decoration and never to hide weak animation.

## Techniques
| Event | Picture | Time |
|---|---|---|
| hit | everybody stops 2 to 4 ticks after contact, small shake, dust from the contact point | stop 0.07 to 0.13 s, shake gone in 0.4 s |
| heavy landing | body squashes, dust ring low over the floor, near things jump | dust 0.4 to 0.6 s |
| break | crack line first, then pieces, then dust | crack 0.1 s earlier |
| fire, embers | few, slow, rising, from the fire only | life 1 to 2 s |
| rain, snow, leaves | two sizes in two depths, same wind for all | always on in that place |
| fast swing | motion blur, `blur=.45` to `1` | only that scene |

- **One readable cause.** A burning beam says more than three clouds of dust.
- **Order:** cause, contact, stop, reaction, dust, silence. Dust before contact looks like magic.
- **Falling things** fall at 9.8 m/s² (`height = 4.9 x time²`), bounce once at about a third of the height, and stay where they are for the rest of the film.
- **Brightness:** no flash of the whole picture. Light up the thing, not the screen.
- **At most one big effect per scene,** and quiet scenes between them.

## How we do it
```python
# in a scene of shots.py
extra = dict(hit=[.70], hitk=1.1,                     # shake at 0.70 s, a little stronger
             stop=[(.70, 3)],                         # everybody holds for 3 ticks
             puff=[(.70, .8, -.5, .04, .8)],          # dust: second, x, y, height, size
             blur=.45, shiver=dict(Y=.012))           # motion blur; trembling hands
```
```tsx
// Remotion: sparks and dust on the real Blender camera (src/studio/Particles3D.tsx)
<Particles3D cam={camera} air="dust" bursts={[{f: 412, p: [0.8, -0.5, 0.04], kind: "slam"}]} />
```
Kinds: `slam`, `snap`, `catch`, `suck`, `rise`, `touch`, `lamp`. Air: `embers`, `dust`, `motes`, `none`. Everything is a function of the frame (`random(seed)`), never `Math.random()`.

Blender particle systems with "Halo" do not show in EEVEE; use small objects (tested 2026-12-13). Simulations must be drawn in order, so our engine uses formulas instead.

## Examples from our films
- Blow with stop: `studio/blender/shadow/shots.py:125` (`punch`): `stop=[(.07, 4)]`, then the flight in `:126`.
- Landing: `studio/blender/fallup/shots.py:218` (`land`): shake and dust exactly at 0.70 s, when the back touches the floor.
- Shoe on the road: `studio/blender/fallup/shots.py:139` (`shoe`): no effect at all. The empty street does the work.
- Drawn dust: `studio/blender/base/film.py` (section "drawn dust"): round clouds that shoot out, slow down and shrink.

## Common mistakes
- Dust everywhere: two reviews could not tell why somebody ran.
- The same rubble in two scenes: a jump back in time.
- Shake on words or on every cut.
- Motion blur with 3 samples: ghost copies. Use 6.
- Glow so strong that hands disappear.

## Quality checks
- Strip from 3 pictures before to 12 after the event, every picture.
- Is the contact, the dust and the sound on the same picture? `sound_look.py` measures the sound.
- Take the effect out once. If nobody misses it, it stays out.
- `scripts/hook-check.py` fails on flashes in the first five seconds.

## Sources
- Blender manual 5.x, EEVEE motion blur: position, shutter, steps, samples (bundled manual, read 2026-12-23): `manual/render/eevee/render_settings/motion_blur.rst`
- `studio/render/BENCHMARK.md`, reviews in `src/films/shadow2/`

## Proven
- Beam instead of dust, rubble once, six blur samples, freeze only after contact: each one fixed a fault that was seen.

## Experimental
- Weather in two depths and jumping props have not been used in a finished film.
