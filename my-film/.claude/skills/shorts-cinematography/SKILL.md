---
name: shorts-cinematography
description: "Older skill, use cinematic-camera and shot-composition instead. Use for the shot plan of a vertical Short: shot list table with frame ranges, lens, move and purpose; the implementation lives in threejs-cinematography."
---

> **Replaced by `cinematic-camera` and `shot-composition`** (2026-12-23). Kept for its details and for old films. Where the two disagree, the new one is right.

# Shot plan
Write `src/films/<name>/SHOTLIST.md` with rows `frame range | anchor | move | fov | purpose | caption`. Rhythm: calm (wide, 90-140 f) -> build (shorter, lower angle) -> montage (45 f) -> hit (short stop + shake, no flash) -> payoff (low angle hero) -> last picture that fits the first one (no end card). Keep 17-20 shots per 60 s. Implement with `threejs-cinematography`.
