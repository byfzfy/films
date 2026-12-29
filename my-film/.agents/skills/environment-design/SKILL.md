---
name: environment-design
description: "Use when designing or building backgrounds and sets - 2D layered Remotion backgrounds in the dark cartoon look, or Blender block worlds and interiors with procedural sky and volumetric fog - including depth layering, set dressing and keeping files and polycounts within the 8 GB VRAM budget."
---

# Environment design

## Design goals per set
1. Tells **where and when** in one second (silhouettes of key landmarks, time-of-day colour).
2. Supports the **mood** of the scene (value key: high-key happy, low-key tense).
3. Leaves **space for staging**: clear floor area where characters act, contrast behind faces.

## Depth: always 3+ layers
| layer | value | saturation | detail | motion |
|---|---|---|---|---|
| foreground (frame edges) | darkest | medium | low, silhouettes | fastest parallax |
| midground (action) | full range | highest | highest | 1x |
| background | lighter, toward fog/sky colour | lowest | low | slowest (0.2-0.5x) |
Atmospheric perspective: each layer back gets closer to the fog colour.

## 2D in Remotion (house cartoon look)
- Reuse the art kit `src/films/far/toon.tsx` (gradients light top-left, ink outlines, glow props).
- Parallax: translate layers by `cameraX * depthFactor` (0.2 bg, 0.6 mid, 1.0 action, 1.4 fg).
- Rich backgrounds per AGENTS.md: gradient sky, layered silhouettes, warm glows from objects. Nothing flat grey.

## Blender block world (verified recipes in blender-modeling/smoke_test.py)
- Terrain: noise voxel recipe (`blender-modeling`).
- Sky: procedural Sky Texture (no HDRI - downloaded assets are banned):
```python
w = bpy.data.worlds.new("World"); scene.world = w; w.use_nodes = True; nt = w.node_tree
sky = nt.nodes.new("ShaderNodeTexSky"); nt.links.new(sky.outputs["Color"], nt.nodes["Background"].inputs["Color"])
nt.nodes["Background"].inputs["Strength"].default_value = 0.6
```
- Volumetric world fog (depth + god rays from spot/sun lights):
```python
vol = nt.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = 0.02
nt.links.new(vol.outputs[0], nt.nodes["World Output"].inputs["Volume"])
scene.eevee.volumetric_end = 60.0; scene.eevee.volumetric_tile_size = "8"
```
Density 0.005-0.01 = clear day haze, 0.02-0.05 = moody, > 0.1 = thick fog (faces lose contrast).
At 16 render samples fog shows grain; use 64 samples for finals.

## Set dressing checklist
- [ ] One hero prop per set that carries story (lantern, egg, sign).
- [ ] Repetition broken: vary block colour +-5%, rotate props, no identical rows.
- [ ] Practical light sources visible in frame (torch, window, screen) to motivate lighting (`cinematic-lighting`).
- [ ] Scale cues: door 2 units, block 1 unit, character 2 units.
- [ ] Nothing copied from Minecraft or real creators' builds.

## Budget (8 GB VRAM, EEVEE)
- Whole scene < 500k faces; hide off-camera objects for render (`hide_render = True`).
- Large terrains: only visible faces/top layers, or Geometry Nodes instances.
- Keep `.blend` and caches on `D:/studio/blender/`.

## Review
Contact sheet of the set without characters + with characters:
`D:/studio/venvs/audio/Scripts/python -I studio/tools/video_report.py out/x.mp4 --sheet studio/reviews/x-sheet.png`
Score `environment` in `visual-quality-control`.

## AI-generated artwork (director approval 2026-12-13)
AI-generated visual art is allowed for original designs, sheets, animation drawings, backgrounds, textures and VFX (AGENTS.md section 17). Record provenance in the film's ASSET_PROVENANCE.md (tool, model, prompt, references, date, URL, path, sha256, terms). Never franchise look-alikes, real people or named-artist imitation. AI sheets are separated into anime-pack/1 layers, never moved as whole crops.

## Added for Normal films (2026-12-23, base-next)
Only for films whose `film.py` is made from `studio/blender/base-next`. Films made from `studio/blender/base` do not have these keys and modules; never change their engine.
- `studio/blender/places2.py`: kitchen, town and school with a second place behind the window, things in front, and life of their own (cat, steam, curtain, pigeons, passers-by).
- Lines of the place in a dark colour of the place instead of black: the people stand out more (seen on our stills, not tested blind).
- By day the lamps are off. A burning street lamp in sunlight turned the tree beside it yellow-green.
