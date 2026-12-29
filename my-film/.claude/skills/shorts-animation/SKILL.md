---
name: shorts-animation
description: "Older skill, use advanced-character-animation and facial-animation instead. Use to animate a Short in 3D: character clips from Blender GLB, path-driven locomotion, expressive timing, squash/stretch, light as story, particles at hits, what to avoid (stick figures, sliding feet)."
---

> **Replaced by `advanced-character-animation` and `facial-animation`** (2026-12-23). Kept for its details and for old films. Where the two disagree, the new one is right.

# Animation

> **Studio system since 2026-12-22 (CLAUDE.md section 21).** People are 2D drawings in a 3D world: `studio/blender/toon25.py`, `shadow25.py`, shot list and renderer in `studio/blender/shadow/`. `film.py -- <out> data` prints a motion audit. Then look at full-size crops of feet, hands and faces: strips hide floating feet and loose lines.
- Old 3D films only: characters from `blender-to-threejs`. New films use 2D drawn people. No stick figures, no placeholder boxes in a final render.
- Locomotion = path function `x(f)` + clip speed from path velocity; stairs use `bodyZ(x)` so the body lifts smoothly onto each step (smooth(fr-0.6)/0.4).
- Emotion via clip choice and light: tired -> doubt -> shock -> run -> victory. The lantern intensity curve is the heartbeat of the story (steady, flicker, dead, burst on drop).
- Echo's scale is the story value: 1.25 -> 2.45 as doubt grows, shrinks to 0.27 after the reversal.
- Every hit: no flash; a short stop after contact, camera shake, particles (size <= 0.06), impact SFX on the same frame.
- Verify with contact sheets and by checking feet land on step tops at the SFX frames.
