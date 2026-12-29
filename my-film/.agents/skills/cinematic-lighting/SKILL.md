---
name: cinematic-lighting
description: "Use when lighting a shot or scene - three-point and motivated practical lighting, key/fill ratios, colour temperature contrast, rim light for silhouettes, EEVEE light and volumetric settings in Blender 5.2, or gradient/glow lighting in the 2D Remotion cartoon look."
---

# Cinematic lighting

Gemini scored lighting 2/10 on AGAIN: flat, unmotivated. Lighting must tell where light comes
from and what the scene feels like.

## Three-point + practical (verified: smoke_test.py step three_point_lights)
```python
def light(name, kind, energy, loc, rgb, size=1.0):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = rgb
    if kind == "AREA": ld.size = size
    ob = bpy.data.objects.new(name, ld); ob.location = loc; scene.collection.objects.link(ob)
    t = ob.constraints.new("TRACK_TO"); t.target = subject; t.track_axis, t.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
light("Key",  "AREA", 400, (3, -3, 4),   (1.0, 0.92, 0.8), 2.0)   # warm, 45 deg side, 45 deg up
light("Fill", "AREA",  80, (-4, -2, 2),  (0.7, 0.8, 1.0), 4.0)    # cool, opposite side, big & soft
light("Rim",  "SPOT", 600, (-1, 4, 3.5), (0.6, 0.8, 1.0))         # behind, separates silhouette
light("Lantern", "POINT", 60, (1.2, -0.6, 1.0), (1.0, 0.55, 0.2)) # practical: the visible source
```
Energies are for a 2-unit character at ~5 units; scale with distance squared.

## Ratios (key : fill)
| ratio | mood |
|---|---|
| 2:1 | comedy, daylight, friendly |
| 4:1 | drama (default for this channel) |
| 8:1+ | noir, horror, the shadow character |
Rim at 1-2x key energy for night scenes; rim colour = the motivated back source (moon = cool, fire = warm).

## Motivation
Every light answers "what in the world makes this?" - window, lantern, screen, fire, sky. Put the
practical in frame when possible. Warm/cool contrast (orange key from a lantern, blue fill from the
night) is the house look; avoid white light everywhere.

## EEVEE settings (Blender 5.2)
- `scene.eevee.taa_render_samples` = 16 drafts, 64 finals.
- Shadows on per light: `light.use_shadow = True` (default). Soft shadows from larger `size` / `shadow_soft_size`.
- Volumetric light beams: world volume fog (`environment-design`) + spot/sun lights; `light.volume_factor` scales a light's contribution to fog.
- Toon materials ignore subtle gradients: the ColorRamp threshold (0.35) decides where the shadow edge falls - move the key light, not the threshold, to place it.
- `view_transform = "Standard"` for toon; `"AgX"` for the stylized-3D movie look.

## 2D Remotion lighting (house cartoon look, AGENTS.md)
- Gradient fills light top-left -> dark bottom-right, consistent with the scene key.
- Pale highlight strip on the lit edge of props; rim light where a glow hits.
- Glows: radial gradient behind the prop + `filter: drop-shadow(0 0 12px color)` on the prop group, animated flicker 2-5% at 6-10 Hz for fire.
- Night scenes: multiply overlay of deep blue (#1a1840 at 40-60%) + warm pools around practicals.

## Checklist per shot
- [ ] Key direction matches the previous shot of the same scene (continuity).
- [ ] Face eyes have a catchlight (small bright spot) in CUs.
- [ ] Subject is the brightest / highest-contrast area in frame.
- [ ] Silhouette separated from background (rim or background value difference >= 30%).
- [ ] No pure black crushed faces unless intentional; check with a still at frame N.
