---
name: blender-modeling
description: "Use when building 3D models or scenes in Blender 5.2 for the studio - blocky original characters, props, voxel terrain, cel-shaded toon materials with inverted-hull outlines - headless from the command line or through the Blender MCP tools. Contains smoke_test.py, a verified recipe file that exercises every bpy snippet used by the 3D skills."
---

# Blender modeling (Blender 5.2.3 LTS RC, EEVEE)

## Run Blender
```
BLENDER="blender"   # on PATH (5.2.3, folder on the Desktop)
"$BLENDER" -b --factory-startup -P script.py -- <args>      # headless, args after --
```
- Engine id is `'BLENDER_EEVEE'`. Write renders and .blend files to `D:/studio/blender/`, not OneDrive.
- Before rendering: `python .claude/skills/resource-management/preflight.py --job blender` (audio venv). Never render while a TTS/Whisper model is loaded.
- MCP alternative: `mcp__Blender__execute_blender_code` (assign `result = {...}` to return data). Use it for inspection of the live GUI scene; use headless scripts for repeatable builds.

## Verified recipe file
`.claude/skills/blender-modeling/smoke_test.py` builds every recipe below and renders a check frame.
```
"$BLENDER" -b --factory-startup -P .claude/skills/blender-modeling/smoke_test.py -- D:/studio/blender/smoke.png
```
Real result 2026-12-13 (7 s wall time):
`SMOKE {"terrain_faces": 6810, "voxel_terrain": "OK", "block_character": "OK", "shape_keys": "OK", "armature_ik": "OK", "walk_fcurves": 6, "walk_cycle_keys": "OK", "three_point_lights": "OK", "sky_and_fog": "OK", "camera_dof": "OK", "particles": "OK", "mean_luma": 0.431, "render": "OK", ...}`
What verified means: every step ran without error on 5.2.3 and the render was inspected by eye
(character, outlines, cel bands, terrain and particle dots visible). Fog, DOF and the IK pose were not
checked individually. If you change a recipe, re-run this and keep every step OK. Any snippet not in this file is unverified.

## Block part with a joint pivot (shoulder / hip)
```python
me = bpy.data.meshes.new(name); bm = bmesh.new()
bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
me.transform(Matrix.Diagonal((sx, sy, sz, 1)))
me.transform(Matrix.Translation((0, 0, -sz / 2)))   # origin at the top face = the joint
ob = bpy.data.objects.new(name, me); ob.location = joint_xyz; bpy.context.scene.collection.objects.link(ob)
```
Blocky proportions in units: head 0.5 cube centred at z=1.75, torso 0.5x0.25x0.75 (z 0.75-1.5),
arms 0.25x0.25x0.75 hanging from shoulders at z=1.5, x=+-0.375, legs from hips at z=0.75, x=+-0.125.
Rotating the object now swings the limb from the joint.

## Cel (toon) material: Shader to RGB + constant ramp (EEVEE only)
Diffuse BSDF -> Shader to RGB -> ColorRamp (`interpolation = "CONSTANT"`, stop 0.0 shadow = 45% of
base colour, stop 0.35 lit = base colour) -> Emission -> Output. Set
`scene.view_settings.view_transform = "Standard"` so AgX does not desaturate flat colours.
See `toon_mat()` in smoke_test.py.

## Inverted-hull outline
```python
m = bpy.data.materials.new("Outline"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (0.05, 0.04, 0.09, 1)
o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o.inputs["Surface"])
m.use_backface_culling = True
obj.data.materials.append(m)
mod = obj.modifiers.new("Outline", "SOLIDIFY")
mod.thickness = -0.03; mod.use_flip_normals = True; mod.offset = 1.0
mod.material_offset = len(obj.data.materials) - 1
```
Thickness 0.02-0.04 for a 2-unit character at 50 mm; keep the armature modifier ABOVE solidify.

## Voxel terrain from noise
```python
from mathutils import noise, Vector, Matrix
for x in range(N):
  for y in range(N):
    h = int(2 + 3 * (noise.noise(Vector((x*0.12, y*0.12, 0))) + 0.5))
    for z in range(max(0, h-2), h):   # top 2 layers only
        bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation((x, y, z)))
```
24x24 gave 6810 faces. Frequency 0.08-0.15 = rolling hills; > 0.3 = noisy. For big worlds
(> 64x64) use Geometry Nodes instancing instead of real cubes.

## Modeling quality checklist
- [ ] Scale: 1 unit = 1 block = 1 m; character 2 units tall.
- [ ] Origins at joints for limbs, at the base for props (so they sit on the ground at z=0).
- [ ] Apply scale before rigging (`bpy.ops.object.transform_apply(scale=True)`) if you scaled objects rather than mesh data.
- [ ] No textures from Minecraft or skins - colours from materials only.
- [ ] Silhouette check: render with all materials black against white.
- [ ] Polycount: character < 5k faces, whole scene < 500k for EEVEE on 8 GB.

## Anime cel kit (verified 2026-12-13, `studio/blender/anime_kit.py`, test `studio/blender/test_neutral_head.py`)
- **A closed inverted-hull outline shadows the whole object.** Symptom: skin stuck in the shadow band under every light while thin hair locks light fine. Fix (in `_outline_mat`): mix the outline Emission with a Transparent BSDF on Light Path "Is Shadow Ray". Verified by eye, sheet_v1 vs sheet_v2 in `D:/studio/blender/gojo-sukuna/tests/neutral/`.
- **The cel ramp ignores light colour.** Shader to RGB -> BW -> ramp loses hue. Fix: divide the Shader-to-RGB colour by its max channel and multiply the ramp (`tint`, 0.6-0.85). Moon, blue, red and split presets now read differently (lights_v3.png).
- Procedural iris: build the eye mesh at **unit radius and scale the object**. Object-space radius thresholds otherwise put everything inside the pupil.
- Area lights: aim them with `to_track_quat("-Z", "Y")` toward the target (`aim=` in `_light`). Hand-typed Euler angles pointed the aura keys away from the face.
- Lighting presets: `K.LIGHTS = studio, moon, aura_blue, aura_red, split`.
- Hair locks: `studio/blender/anime_hair.py` (`build`, presets `fringe_down`, `spikes_up`). Known gap: scalp shows in profile; add an under-cap mesh or more crown locks.
