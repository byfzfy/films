---
name: blender-to-threejs
description: "Use when Blender-modelled characters/props must run in Three.js: jointed empties with rigid meshes, per-clip NLA tracks, backface-culled outline hulls, glTF export flags, copy to public/models. Script: studio/blender/gate/build_char.py."
---
# Blender -> GLB (tested on Blender 5.2.3)
Run headless: `"$BLENDER" -b --factory-startup -P studio/blender/gate/build_char.py -- D:/studio/blender/gate` then copy `*.glb` to `public/models/`.
- Rig style: jointed **empties** (hips, spine, head, shoulders, elbows, hips, knees, scarf tails, lantern) with rigid mesh children (no skinning). Smaller files (~500 KB) and exact outlines.
- Animations: create one Action per clip, push to an NLA track **named after the clip**; export `export_animation_mode='NLA_TRACKS'`. Do **not** call `animation_data_clear()` between clips (deletes earlier tracks); set `animation_data.action = None`.
- Outline: duplicate mesh, flip normals, scale by `ot` (0.055), dark material with `use_backface_culling=True`.
- Echo: near-black body + emissive violet hull (strength 2.2).
- Channel counts in the GLB are lower than joints because constant channels are dropped; that is fine.
- Facing +X, swing = negative Y rotation. Verify with `src/three/CharTest.tsx` (composition `Char-Test`) showing every clip.
- Known polish items: scarf tails read as thin streaks, limbs thin; adjust meshes in build_char.py, not in Three.
