# Character artwork delivery guide (anime-pack/1)

The studio's animation system plays any character supplied as a **pack**. Artwork is kept completely separate from animation, environments, effects and music. Replacing a pack changes the look only; every shot keeps working.

## What the artist delivers
- **Folder:** `public/characters/<character-id>/`, containing the drawings plus `character.json`.
- **One canvas for everything:** every layer is drawn on the same canvas, for example 1200x2400 px for a full body, standing 3/4 view. Export **full canvas, no trimming**: "Export layers as files" in Clip Studio Paint, Photoshop or Krita.
- **File formats:** transparent **PNG** (preferred), WebP or SVG. Line art can be any colour and style; this is where the professional quality comes from.
- **Separate layers**, so they can rotate around joints. The minimum set:
  - **Body:** torso, neck, head (face base), upper arm, forearm, hand (per side), thigh, shin with foot (per side). Leave about 30 px of overlap at every joint, drawn as a rounded end, so the joints never open up when posed.
  - **Hair:** back mass, side locks, fringe, as separate layers so they can sway.
  - **Cloth that moves:** coat tails, scarf, sleeves or ribbons. Each is either one layer (it sways) or a **numbered sequence of drawings** (frame-by-frame, played on twos).
  - **Eyes:** eye whites (open, half, closed); iris and pupil as their own layer, which slides for eye-look and is clipped by the eye whites; lids and lashes (open, half, closed).
  - **Brows:** neutral, angry, sad, surprised.
  - **Mouths:** neutral, smile, open, grit, o. Add more for lip-sync if wanted.
  - **Hands:** relaxed, fist, open (more are welcome).
- **Optional full-body frame-by-frame actions:** numbered whole-figure drawings (for example `slash_0001.png` and up), listed as a pose `sequence`. Use these for moves a cut-out rig cannot sell.

## character.json
- Use `public/characters/test-a/character.json` as the template.
- Each layer lists:
  - its file (`src`, `variants` or `frames`);
  - its `parent`, the layer it hangs from;
  - its `pivot`, the joint centre in canvas px;
  - optional motion `channels` (sway and breathing for hair and cloth);
  - `look` for irises and `maskBy` for clipping.
- `expressions` map names to layer variants. `poses` hold either joint rotations (a pose library) or a drawn `sequence`.
- **Required:** `credit.artist` and `credit.licence`, which must state that the studio may use the artwork in monetised videos. Set `status` to `proposal` until the director approves, then `approved`.

## Check before use
```
node scripts/check-character-pack.mjs <character-id>
```
- It checks that every file exists and is canvas-sized, that parents and masks exist, that expressions and poses use real layers and variants, and that the licence is filled in.
- Then open Remotion Studio and preview with **Anime-Pack-Preview** (set `packId`). That composition walks through every pose and expression.

## Rights
Only original artwork: in-house, licensed from an artist, or AI-generated under CLAUDE.md section 17 (provenance recorded in the film's ASSET_PROVENANCE.md, usage terms checked). No franchise characters or look-alikes, no real people, no imitation of a named living artist.
