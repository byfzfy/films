---
name: threejs-animation
description: "Older skill, use advanced-character-animation instead. Use when animating 3D characters or props in Three.js inside Remotion: GLB AnimationMixer driven by the Remotion frame, clip segment lists with crossfades, procedural motion, deterministic rendering. Tested in src/three/Character.tsx and anim.ts."
---

> **Replaced by `advanced-character-animation`** (2026-12-23). Only for old films drawn with Three.js.

# Three.js animation (deterministic, frame-driven)
Rule: **every pose is a pure function of `useCurrentFrame()`**. Never use `useFrame` clocks, `Date`, `Math.random`, or `requestAnimationFrame` for anything that appears in the render.
- Load: `useGLTF(staticFile("models/ember.glb"))`, then `SkeletonUtils.clone(scene)` per instance (shared materials are fine). Preload with `useGLTF.preload`.
- Mixer: `new AnimationMixer(root)`; for each clip action call `action.play(); action.paused = true`; each frame set `action.time = loopTime` and `action.weight`, then `mixer.update(0)`. Do not let the mixer advance by delta.
- Segment lists: `Seg{from, clip, loop?, speed?, blend?}`; the active segment's time = `((f - from)/30) * speed` (modulo clip length when looping, clamped otherwise); during `blend` frames after a segment starts, crossfade weights from the previous segment (smoothstep). See `src/three/Character.tsx`.
- Gameplay speed matching: derive `speed` from path velocity (`emberX(f+1)-emberX(f-1)`) so feet match the stairs; footstep SFX come from the same path (`Math.floor(x)` changes).
- Facing: set `rotation.y` from a frame function (Ember faces +X; yaw -0.55 gives a three-quarter view toward a side camera).
- Squash/stretch and secondary motion: scale root by `1 + a*exp(-t/τ)`; scarf/tails are jointed empties in the GLB, animated in Blender.
- Authoring (Blender): per-clip NLA tracks named after the clip; exporter `export_animation_mode='NLA_TRACKS'`. See `blender-to-threejs`.
Checks: render two frames twice and diff PNGs (must be identical); scrub backwards in Studio and the pose must match.
