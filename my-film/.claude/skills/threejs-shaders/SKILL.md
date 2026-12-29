---
name: threejs-shaders
description: "Use for toon materials, outlines, dissolve, aura and the custom post-processing chain (bloom, vignette, grain, aberration) in Three.js under Remotion. Includes the verified finding that @react-three/postprocessing renders blank under @remotion/three 4.0.549 and the working PostFX.tsx replacement."
---
# Shaders and post
- **Do not use `@react-three/postprocessing` EffectComposer here**: tested blank canvas (Vignette alone, Bloom +/- mipmapBlur, frameBufferType, preserveDrawingBuffer, angle and swangle) with @remotion/three 4.0.549 + three 0.187. Use `src/three/PostFX.tsx`: own render targets, bright pass, 2x separable blur, composite (vignette, grain, aberration, flash), `useFrame` priority 1. Props: `bloom, threshold, vignette, grain, aberration, flash`. @remotion/three renders with `frameloop:"never"` and advances frames itself.
- Toon look: `MeshStandardMaterial` + backface-culled **inverted-hull outline** meshes built in Blender (`use_backface_culling=True` so glTF `doubleSided=false`). Emissive violet outline for Echo (strength ~2.2; 6.0 whites out).
- `src/three/shaders.tsx`: `useToonMaterial`, `makeDissolve(progress)`, `makeAura`. Pass time as a uniform computed from the frame.
- Light sources only from objects (lantern PointLight attached to the hand joint, windows as emissive quads with `toneMapped={false}`). Keep bloom threshold ~0.72 so only emissive things glow.
- Grain/noise must be seeded by frame, not time.
