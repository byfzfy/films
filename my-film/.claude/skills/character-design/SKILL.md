---
name: character-design
description: "Use when designing or revising a character (original or fan-made SMP persona) for the 2D ToonFigure rig or a blocky 3D Blender model - silhouette, shape language, palette, proportions, turnaround and expression sheet - while obeying the original-designs-only and fan-made rules."
---

# Character design

## Hard rules (producer)
- **Original designs only.** Fan-made Minecraft-SMP characters (Wemmbu, Eggchan, Halastair, Spoke, Null,
  ClownPierce) are real creators' personas: build original blocky or cartoon models inspired by the
  persona's key colours/idea. No ripped Minecraft assets, no skin textures, no copied art.
- Label every film that uses them "fan-made". Never clone the creators' voices.
- No downloaded assets of any kind (CLAUDE.md): everything drawn in code or modelled in Blender.

## Design checklist
1. **Silhouette first**: fill the character solid black at thumbnail size (64 px tall). You must
   recognise who it is and what pose they are in. Change shapes, not colours, until true.
2. **Shape language**: circles = friendly/soft, squares = solid/stubborn, triangles = danger/energy.
   Pick one dominant shape per character.
3. **Proportions** (heads tall): cute 2-2.5, cartoon hero 3-4, blocky Minecraft-like 4 (head 0.5, torso 0.75, legs 0.75 units).
4. **Palette**: 1 dominant + 1 secondary + 1 accent, plus skin/eye colours. Check value contrast
   in greyscale: character vs background differs by >= 30% luminance.
5. **One memorable detail** (hood ears, egg crest, scar, glowing eyes) visible in the wide shot.
6. **Expression range**: neutral, happy, sad, angry, afraid, surprised, determined, sly - 8 heads.

## Shadow / glow characters (lesson from Gemini review of AGAIN)
Outlining each limb separately produced an inappropriate shape between the legs. Fix:
**one unified silhouette path**, then apply the glow/outline to the composite group
(SVG `<g filter=...>` around the merged shape), never per limb.

## 2D (Remotion) - use the existing rigs
- `src/components/ToonFigure.tsx`: clothed rig (hoodie/coat, hair, shoes, eye whites, open mouth/grin). Default for new films.
- `src/components/SkinFigure.tsx`: older blocky rig; keep for legacy films.
- Art kit: `src/films/far/toon.tsx` (T.ink `#0d0a16`, 5-8 px outlines, gradient fills top-left light).
Add new characters as props/presets on these rigs; do not fork a new rig unless the decision record justifies it.

## 3D blocky (Blender) - see `blender-modeling` and `character-rigging`
Parts as separate blocks with pivots at shoulders and hips (verified recipe in
`.claude/skills/blender-modeling/smoke_test.py`, function `block`). Face via texture-free
geometry or shape keys (`facial-animation`).

## Model / turnaround sheet deliverable
- Front, 3/4, side, back at the same scale, ground line drawn.
- Height chart next to the rest of the cast.
- Palette swatches with hex codes.
- Expression sheet (8 heads) and 3 action poses.
Render as stills (`npx remotion still <id> out/design/<who>-turn.png --frame=0` or Blender EEVEE 1920x1080).

## Review
Send the sheet to Gemini: `node studio/tools/gemini_review.mjs image out/design/<who>-turn.png --brief "original fan-made blocky character, check silhouette readability, appeal, anything inappropriate or off-model"`.
Score with the `character_design` rubric in `visual-quality-control` (need >= 8).

## AI-generated artwork (director approval 2026-12-13)
AI-generated visual art is allowed for original designs, sheets, animation drawings, backgrounds, textures and VFX (CLAUDE.md section 17). Record provenance in the film's ASSET_PROVENANCE.md (tool, model, prompt, references, date, URL, path, sha256, terms). Never franchise look-alikes, real people or named-artist imitation. AI sheets are separated into anime-pack/1 layers, never moved as whole crops.
