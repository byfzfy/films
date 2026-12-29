# Animation master guide (3D toon Shorts, Blender + Three.js + Remotion)
Everything here was implemented and rendered in `Gate-Short` (2026-12-19). "Observed" = seen in the reference channels; "tested" = verified in our renders.

1. **What the references do (observed):** the world, light and camera carry the production value; characters stay simple and readable. We keep that and add real 3D toon characters.
2. **Characters (tested):** Blender jointed-empty rigs, thick ink hull outline, amber Ember / violet-outline Echo, 9 clips (idle, run, climb, tired, jump, shock, doubt, victory, loom). Export NLA tracks to GLB. Three-quarter yaw (-0.55 rad) shows faces.
3. **Motion:** pose = f(frame). Path function drives position; clip speed derives from path velocity; footstep SFX derive from path. Crossfade 8-14 frames.
4. **Camera (tested):** shot list as data, 17-18 shots / 60 s, cut every 45-140 frames, low/high angles, deterministic shake on impacts. Keep hero in the upper 60% for captions.
5. **Light (tested):** one hemisphere + one shadow directional + coloured point lights; hero lantern PointLight on the hand joint; emissive windows/steps feed the bloom. `dawn(f)` scalar swaps the palette at the reversal.
6. **Story as light:** lantern intensity curve (steady -> flicker -> dead -> burst on the drop -> warm). Echo scale 1.25 -> 2.45 -> 0.27 mirrors doubt.
7. **VFX:** seeded instanced bursts (size <= 0.06), bloom surge, 2-5 frame flash capped at 0.4, chromatic aberration spike, camera shake.
8. **Post:** custom `PostFX.tsx` (bloom, vignette, grain, aberration, flash). EffectComposer from @react-three/postprocessing is blank under this stack.
9. **Sync:** music drop frame 1040 = impact SFX = flash = lantern burst = Echo shrink start = shot 1034/1075 cut.
10. **Rejected / failed:** closeups < 4 units (blocked by rails), 70 large particles (blocked frame), full-white flash, EffectComposer, stick figures.
