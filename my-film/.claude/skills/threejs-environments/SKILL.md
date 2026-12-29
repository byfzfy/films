---
name: threejs-environments
description: "Older skill, use environment-design instead. Use when building sets for a 3D Short in code: lit stair tower, city window wall, fog, sky, sunrise, props. Implemented in src/films/gate/Scene.tsx and src/three/env.tsx."
---

> **Replaced by `environment-design`** (2026-12-23). Only for old films drawn with Three.js.

# Environments
- Layers: background colour + `fog` (colour lerps night->dawn with a frame function), far wall plane, tower pillars, 100+ emissive window quads (seeded), main set, floating dust motes (instanced, analytic motion), sun disc fading in.
- Set pieces from boxes + emissive edge strips read as "lit game-engine" cheaply: each stair = box + glowing nosing strip + railing posts every 2nd step.
- Light rig: hemisphere (blue-violet night, warm at dawn), one shadow-casting directional following the hero (shadow camera +-12, mapSize 1024, bias -0.0005), coloured point lights for characters (violet for Echo), lantern light on the hand. Day/night is one scalar `dawn(f)`.
- Performance: instancing for repeated meshes; avoid >1 shadow light; ~100 stairs with 2 meshes each rendered fine at 1080x1920 on the RTX 5060.
- Camera far plane 260 and a big backdrop plane avoid empty edges when the camera pulls back.
