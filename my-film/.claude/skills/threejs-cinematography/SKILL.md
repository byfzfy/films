---
name: threejs-cinematography
description: "Older skill, use cinematic-camera instead. Use when planning and coding camera work for a 3D Short in Three.js/Remotion: shot list as data, camera-as-animator moves, anchors, fov, deterministic shake, hard cuts every 45-75 frames. Implemented in src/films/gate/timeline.ts (SHOTS, camAt) and src/three/camera.tsx."
---

> **Replaced by `cinematic-camera`** (2026-12-23). Only for old films drawn with Three.js.

# Camera = the animator (Rick's Clip lesson)
- A **shot** is data: `{f0, anchor, p0,p1 (camera offset start/end), l0,l1 (look-at offset), fov0, fov1?, shake?}`. `camAt(f,...)` picks the shot, eases with smoothstep, adds noise shake. Cuts happen at shot boundaries (hard cut, no blend).
- Cadence: new composition every 45-75 frames; whip/impact shots 20-40 frames; one long hold (100-140 frames) for the emotional beat. Max 2 very close shots in a row.
- Framing for 1080x1920: character in the **upper 60%** (captions live at ~68% height, nothing in the bottom 22% / right 12%). Aim the look target slightly *below* the character to push him up.
- Distances that worked at fov 34-46: 5.5-8 units for full body; <4 units fills the frame and gets blocked by rails/particles (rejected). Low-angle (camera y -0.5, look up) for menace, high-angle (y +4) for fatigue.
- fov interpolation bug to avoid: `fov = fov0 + ((fov1 ?? fov0) - fov0) * t`.
- Drop/impact: 0.45 amplitude shake decaying with `exp(-age/7)`, chromatic aberration spike, no flash of the whole picture.
- Verify with a 16-frame contact sheet (`remotion still` every ~100 frames + ffmpeg hstack/vstack) before any full render.
