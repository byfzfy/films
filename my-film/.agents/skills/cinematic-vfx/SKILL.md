---
name: cinematic-vfx
description: "Use when adding visual effects - sparks, dust, magic glows, impacts, smoke, screen shake, flashes, corruption/glitch looks - with Blender particles or Remotion/SVG code. Effects must be generated in code (no stock or downloaded VFX) and must serve a story beat; includes timing rules and the shadow-character glow fix."
---

# Cinematic VFX

## Rules
- Generated in code or Blender only. No stock footage, no downloaded VFX packs.
- Each effect serves a beat (impact, magic, danger, reveal). If removing it changes nothing, remove it.
- Shadow character: glow/outline on the **composite silhouette**, never per limb (Gemini found an
  inappropriate shape from per-limb outlines). **No pitch-down/echo** on its voice (producer rule) - VFX only.

## Timing language (30 fps)
| effect | timing |
|---|---|
| impact flash | 1-2 frames white/colour at 60-90% opacity, then decay 4-6 frames |
| hit-stop | freeze 2-4 frames on contact before the reaction |
| screen shake | 2-6 px, 6-10 frames, decaying amplitude |
| sparks | burst over 2-3 frames, live 10-20 frames, gravity pulls down |
| dust puff | 6-10 frames expand, 20-30 frames fade, drifts slowly |
| magic glow | 1-2 s pulse cycle, 5-15% brightness variation |
| smear frame (fast swing) | 1-2 frames stretched shape along the arc |

## Blender particles (verified: smoke_test.py step particles)
```python
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0.2)); em = bpy.context.object
em.modifiers.new("Dust", "PARTICLE_SYSTEM"); p = em.particle_systems[0].settings
p.count = 300; p.frame_start, p.frame_end = 1, 48; p.lifetime = 40
p.normal_factor = 0.4; p.factor_random = 0.3; p.effector_weights.gravity = 0.05
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, location=(0, 0, -50)); dot = bpy.context.object
dot.data.materials.append(emissive_mat); dot.hide_render = True        # Principled Emission Strength 8
p.render_type = "OBJECT"; p.instance_object = dot; p.particle_size = 0.04
em.show_instancer_for_render = False
```
`render_type = "HALO"` does NOT render in EEVEE (it ran without error but showed nothing). OBJECT
instances were confirmed visible in the 2026-12-13 smoke render.
- Sparks: `count` 50-150, `frame_start == frame_end` (burst), `normal_factor` 3-6, gravity 1.0,
  lifetime 12-20, emitter = small sphere at the impact; render as small emissive objects
  (`render_type = "OBJECT"`, `instance_object` = tiny cube with orange Emission strength 5-10).
- Block break: `render_type = "OBJECT"` with small block cubes, gravity 1, `factor_random` 0.5.
- Particles bake per frame: render frame ranges in order, or bake (`bpy.ops.ptcache.bake_all(bake=True)`) before multi-instance rendering.

## Remotion / SVG effects
- Particles: deterministic pseudo-random from `random(seed)` (remotion) so every render is identical:
  `const x = random("spark-" + i) * 200 - 100`. Never `Math.random()` (frames would differ between render threads).
- Glow: SVG `<filter>` with `feGaussianBlur stdDeviation=6-14` + `feMerge` over the source, on the group.
- Shake: `translate(${noise2D('s', f*0.5, 0)*amp}px, ...)` from `@remotion/noise` if installed, else `random()` per frame scaled by decay.
- Glitch/corruption: 2-4 horizontal slices offset 10-40 px for 1-3 frames, RGB split 2-4 px.
- Flash: full-frame `<AbsoluteFill style={{background: "#fff", opacity}}>` with opacity keyed 0 -> 0.8 -> 0 over 1/5 frames.

## Sound pairing
Every visible impact/effect gets a synced sfx (`professional-sound-design`); the sfx lands on the
same frame as the impact flash. Check with `video_report.py` (motion spike second) vs the sfx timestamp.

## QC
- Sequential frames around each effect (impact frame -3 to +10), not one still.
- Effects never cover faces during dialogue.
- Gemini `vfx` score >= 8 with the frame sequence as evidence (`independent-quality-review`).

## AI-generated artwork (director approval 2026-12-13)
AI-generated visual art is allowed for original designs, sheets, animation drawings, backgrounds, textures and VFX (AGENTS.md section 17). Record provenance in the film's ASSET_PROVENANCE.md (tool, model, prompt, references, date, URL, path, sha256, terms). Never franchise look-alikes, real people or named-artist imitation. AI sheets are separated into anime-pack/1 layers, never moved as whole crops.
