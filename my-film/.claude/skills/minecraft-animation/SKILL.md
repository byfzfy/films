---
name: minecraft-animation
description: "Older skill, use advanced-character-animation instead. Use when animating blocky Minecraft-style (fan-made SMP) characters and worlds - walk/run cycles of rigid limbs, block-world staging, hit/jump/mining actions - in Blender (EEVEE) or in the Remotion SkinFigure/ToonFigure rigs, while keeping designs original and free of ripped Minecraft assets."
---

> **Replaced by `advanced-character-animation`** (2026-12-23). Only for the old block films.

# Minecraft-style animation (original blocky look)

## Legal / producer rules
Original block models only (`character-design`). No Minecraft textures, skins, sounds or logos.
Fan-made label in the video and description. Sounds: licensed recordings (`studio/sound/`).

## Why blocky animation looks cheap - and the fixes
| cheap look | fix |
|---|---|
| limbs swing like pendulums, body rigid | add 1-2 unit body bob and 3-5 degree torso counter-rotation |
| feet slide on the ground | IK feet locked during contact (foot_ik keys hold position) |
| constant speed | ease in/out on every key; holds 6-12 frames on accents |
| head locked to torso | head lags the turn by 2-3 frames (overlap) |
| no weight on landing | 2-3 frame squash on the body (scale z 0.9, x/y 1.05), then recover |

## Walk cycle at 30 fps: 12 frames per full cycle (two steps)
Rigid-limb walk (verified keys in smoke_test.py, step walk_cycle_keys):
| frame | left leg | right leg | arms | body |
|---|---|---|---|---|
| 1 | contact, forward +30 deg | contact, back -30 deg | opposite to legs | lowest (down) |
| 4 | passing (vertical), foot up 0.08 | passing | vertical | highest (up) |
| 7 | contact, back | contact, forward | swap | down |
| 10 | passing | passing, foot up | vertical | up |
| 13 = 1 | loop | | | |
- Arms swing opposite to legs, 60-80% of the leg angle.
- Body: down on contact frames, up on passing (bob 0.04-0.06 units for a 2-unit character).
- Add a Cycles F-curve modifier so the cycle loops; move the root forward at stride length per cycle
  (stride = 2 x foot travel) so feet do not slide.
- **Run**: 8-frame cycle, both feet off the ground on frames 3 and 7, lean torso 10-15 degrees forward, arms bent and wider.

## Rigid limb swing in code (Remotion SkinFigure / ToonFigure)
```ts
const f = useCurrentFrame();
const cycle = 12;                              // 8 for a run
const t = (f % cycle) / cycle;                 // 0..1
const leg = Math.sin(t * Math.PI * 2) * 30;    // degrees
const bob = Math.abs(Math.cos(t * Math.PI * 2)) * -4; // px, lowest at contact
```
Rotate legs `leg` / `-leg`, arms `-leg*0.7` / `leg*0.7` around the hip/shoulder pivots.

## Actions
- **Mining / hitting**: anticipation 6-8 frames (arm back), strike 2-3 frames, impact frame with
  camera shake 2-4 px and block particles, follow-through 6 frames, hold 8.
- **Jump**: crouch 4-6 frames (squash), launch 2 frames (stretch <= 1.2), hang 4-6 frames at apex, land squash 2-3 frames, recover 6.
- **Look/turn**: eyes first (frame 0), head (2-3 frames later), torso (5-6 frames later).

## Block-world staging
- Terrain from noise (`blender-modeling`), camera low (0.6-1.2 units) for heroic wides.
- Break the grid: vary block colours by +-5% value so walls do not look like wallpaper.
- Fog (`environment-design`) for depth; warm practicals (torches/lanterns) as story lights.

## QC for blocky animation
Render a 2-second segment and check sequential frames (every frame 1-24) for foot sliding,
popping (a limb jumping > 30 degrees in one frame), and parts detaching. Then `video_report.py` for frozen stretches.
