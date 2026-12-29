---
name: threejs-physics
description: "Use when objects must fall, collide or be knocked in a 3D Short: Rapier baked ahead of time with a fixed timestep so Remotion can seek any frame. Implemented in src/three/physics.ts (bakePhysics/useBakedPhysics)."
---
# Physics, deterministic
- Never step physics live per rendered frame (parallel render workers would desync). **Bake**: create the Rapier world (`@dimforge/rapier3d-compat`), step with fixed `dt=1/30` (or 1/60 with 2 substeps) for N frames, store `[pos, quat]` per body per frame, cache by key, wrap in `delayRender/continueRender`.
- Sample the cache with `frame` (clamp); apply to meshes in render. Same seed -> same result in every worker.
- Use physics for debris, falling props, cloth-like bits; keep hero motion authored (clips + path) so timing locks to the beat map.
- Particles that do not interact (sparks, dust) use `src/three/fx.tsx` `Burst`: seeded instanced meshes, position = analytic ballistic function of age. Keep particle `size` <= 0.06 for Burst near the camera or it blocks the frame (verified).
