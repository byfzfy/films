# GOJO VS SUKUNA: Cinematic 3D Animation (fan-made Short)

Status: **PLAN, waiting on the producer.** No model, benchmark or Short has been approved.
Created 2026-12-13. Owner: the director/producer. Shot list: `SHOTLIST.md` (same folder).

---

## 0. Decisions: where this brief overrides the house rules

The house rules (CLAUDE.md, skills, QUALITY_STANDARDS.md) were written for the 16:9 cartoon channel.
**Where this brief is explicit, the brief wins for this film only.** Each override is recorded here:

| # | House rule | This film | Why |
|---|---|---|---|
| D1 | 1920x1080, 30 fps, 2-3 min, letterbox, 360-frame TitleCard, Bangers subtitles | **1080x1920, 24 fps, 30.0 s = 720 frames.** No letterbox, no title card, no subtitles, no counters | YouTube Shorts brief |
| D2 | Ember / Echo cast, 2D SkinFigure, dark cartoon look | **3D anime cel look (Blender), Gojo + Meguna** | Brief |
| D3 | `character-design`: "original designs only" | **Recognisable fan-made models** of existing characters. The film is labelled "fan-made, not affiliated with Gege Akutami / Shueisha / MAPPA" | Brief overrides explicitly |
| D4 | §8 / licence gate: no downloaded music | **Default: an original phonk bed synthesised in code** (`scripts/make-music.mjs`). A licensed track is used only if the producer supplies it or approves it by name and licence | Ensures the music is safe for monetisation. Downloading also needs the producer's yes |
| D5 | No voices in this Short | No dialogue, no TTS | Brief |
| D6 | Reference images | The anime screenshots and fan art (including the watermarked `@horiiyyy` piece) are **study references only**. They may appear in the *internal* approval showcase as side-by-side comparisons. They never appear in the published Short and are never used as textures | Copyright and the original artists' rights |
| D7 | Brief: opening shot of Gojo removing his blindfold | Canon: he wears **no blindfold** in Shinjuku Showdown | **Proposal:** a removable blindfold prop for shots 1-2 only. He drops it, and from then on he matches the Shinjuku look. **Flagged for the producer** |
| D8 | Superseded brief items (Gojo's uniform, Yuji-Sukuna with a red hood) | **Not built.** Meguna only. A Yuji-Sukuna asset is not created ("save if created") | Final brief update |

Monetisation note (an honest risk, not a blocker): the characters belong to their rights holders. An
original fan animation rarely triggers Content ID, because nothing in it is copied footage or audio.
The rights holder can still claim it or take it down. That decision is the producer's.

---

## 1. Character design references

Primary reference: the producer's attached images. Secondary: arc-level wiki descriptions, which disagree on small details.
Where the secondary sources disagree, the attached images win.

### Gojo Satoru: Shinjuku Showdown look
- **Hair:** white with a soft lavender shade in the shadows. For most of the film he wears no blindfold, so the hair **falls down** over the forehead: long, tapered, slightly messy locks that cover part of the eyes (reference image 3). Shots 1-2 (D7) have the blindfold pushing the hair up into spikes, which is the "flip" moment when it comes off.
- **Eyes, the hero feature:** Six Eyes. Large anime iris, gradient from pale cyan at the top to deep electric blue, a starburst of fine radial streaks, a small dark pupil, two specular catch-lights, long white lashes. An emission-driven glow is driven by a `six_eyes_glow` control.
- **Face:** a slim oval, a narrow chin, a minimal nose (a shadow wedge only), thin lips, a confident smirk as the default expression.
- **Outfit:**
  - a **fitted black long-sleeve shirt** (crew or slight mock neck);
  - **loose white training pants**, gathered at the ankle, with a black belt/cord threaded through the waist;
  - **black martial-arts slippers**.
- **Build:** tall, about 7.5 heads, long limbs, broad but lean shoulders.
- **Aura:** blue cursed energy: cyan-white core, blue rim, soft particles drifting up.

### Ryomen Sukuna (Megumi vessel, "Meguna")
- **Hair:** black, **sea-urchin spikes** jutting in every direction (reference images 4-6), pushed slightly forward compared with Megumi's.
- **Markings, the hero feature:** black lines, built as decals or texture masks on the face UVs and never as geometry noise:
  - forehead: the trident or "crown" mark (image 5);
  - under each eye: two curved lines sweeping toward the cheekbones;
  - across the bridge of the nose: a horizontal band;
  - cheeks: angular lines toward the jaw;
  - a band of lines down the neck.
- **Secondary eyes:** a second, smaller pair of red slit eyes just below the main eyes, sitting inside the under-eye markings. They are **driven by a control (0 = closed line, 1 = open)**, so they can open on a story beat.
- **Main eyes:** narrowed, red-amber iris, small pupils, heavy upper lids.
- **Face:** Megumi's sharp, angular jaw. The default expression is a cold half-lidded stare. The "hero" expression is a **wide, intimidating grin with bared teeth**.
- **Outfit:**
  - a white kimono with black edging, tied with a black belt;
  - a **black high-collar undershirt** visible at the neck (image 4);
  - a **black haori** worn open over the kimono;
  - white hakama-style slacks;
  - black sandals.
- **Build:** about 7 heads, slightly shorter and more compact than Gojo, with a sharper silhouette (triangles).
- **Aura:** red cursed energy: deep crimson, dark core, ember sparks, and smoke that curls downward. It contrasts with Gojo's upward, airy blue.

### Shape language and contrast
| | Gojo | Meguna |
|---|---|---|
| Dominant shape | soft curves and long vertical lines (calm, effortless) | triangles and spikes (danger) |
| Palette | black + white + **electric blue** | white + black + **crimson** |
| Energy motion | rises, swirls, clean rings | falls, cracks, slashes |
| Value in silhouette | dark top, light legs | light body, dark hair and haori |

---

## 2. Character model requirements (the acceptance criteria)

The brief says to reject anything generic, low-poly, blocky or unfinished. A model is **not shown for approval** until it passes every item:

- **Topology:** a quad-based head with edge loops around the eyes and mouth, so it deforms cleanly. Subdivision level 1-2 at render.
- **Face:** anime proportions. Eyes sit at the vertical middle of the head; jaw, chin and nose read correctly in profile and 3/4. Faces use **custom normals** so the cel shading on the face stays clean (the usual anime "face normal transfer" trick).
- **Eyes:** separate eye meshes per side:
  - iris textures procedural (gradient, radial streaks, catch-lights);
  - **individual aim controls** (`eye.L` / `eye.R` bones) plus a shared look-at target;
  - a lid rig: blink, squint and wide shape keys per side.
- **Facial rig:**
  - shape keys: brows (up, down, angry, sad) per side; smile, smirk, grin with teeth, snarl, open jaw; the vowels A, I, U, E, O (not used here, but they keep the asset reusable);
  - Meguna also gets the secondary-eye open control;
  - every key is driven from **custom properties on a `face_ctrl` bone**.
- **Hair:** sculpted **anime clump meshes**: 25-40 tapered, curved strands, each with its own cel-shaded material and anisotropic highlight band. Spring-bone or soft-body secondary motion on the tips.
- **Body:** a natural anatomical base with **five-finger hands**: four joints per finger, a thumb with three bones.
- **Rig:** a Rigify human metarig, so the rig has IK/FK limbs, a spine, a neck, fingers and a root. Plus face controls. Skin weights tested in extreme poses.
- **Clothing:**
  - separate cloth meshes with modelled folds (sleeve bunching, pant gathers, kimono layering);
  - cloth simulation **baked per shot** for the loose pants, kimono sleeves and haori;
  - fallback: lattice- or bone-driven secondary motion.
- **Materials:** a cel shader (Shader to RGB, then a 2-3 band ramp), with a rim-light band and a shadow tint that is never grey (warm purple for Gojo, cool blue-black for Meguna). An inverted-hull outline with per-object thickness, plus Line Art for creases if it reads better.
- **Consistency:** each character lives in **one library .blend**, linked (not copied) into every shot, so every shot shows the same model.
- **Library:** `D:/studio/assets/characters/gojo_shinjuku/gojo.blend` and `D:/studio/assets/characters/meguna/meguna.blend`, each with a `README.md` (controls, scale, licence) and an entry in `ASSET_MANIFEST.json`.

### The real risk: how the models get built (needs the producer's decision)

The studio's existing 3D work (`studio/blender/lib.py`, prototype B) is box-and-blob characters. That is far below this bar. Scripting a recognisable anime face, hair and hands from nothing is **the single riskiest item in this production**.

| Route | What it is | Licence / rules | Quality expected | Time | Risk |
|---|---|---|---|---|---|
| **A. Fully procedural in bpy** | Head, body, hair and hands built by script: subdivided base meshes, curve-based hair clumps, shape keys, Rigify | Zero licence risk; fits CLAUDE.md as written | Medium. Recognisable only through costume, hair and markings; faces may look generic | 3-5 sessions | **High risk of exactly the "generic" result the brief rejects** |
| **B. MPFB2 (MakeHuman) base body + custom work** | Open-source human base mesh with good topology, hands and a skeleton. All anime hair, faces, eyes, clothing and shaders are made by us | Add-on is GPL, MakeHuman assets CC0 (**to be verified before install**). Needs a download | Good bodies and hands; the face still needs heavy re-shaping into anime style | 2-4 sessions | Medium |
| **C. VRoid Studio to VRM, then imported into Blender** | Anime-native character creator: hair, face, eyes and blendshapes. The VRM add-on (MIT) imports it into Blender, and we rebuild outfits, markings and shaders there | VRoid terms let creators own and commercially use their models (**to be verified**). Needs downloads, and VRoid is a GUI app the producer would operate, or I drive it by screen control | **Highest anime fidelity per hour**: anime hair, blendshapes and individual eye controls come almost for free | 1-3 sessions | Low-medium |

**Recommendation: C for the faces, hair and eye rigs, with the outfits, markings, cel shading, aura and rig finishing done in Blender by us.** B is the fallback, and A runs anyway as the zero-download baseline.
Routes B and C break CLAUDE.md's "no downloaded assets" rule, although the brief allows "appropriately licensed" assets. They also need installs. So this is **the one question for the producer** (end of document).

**Gate before anything else:** a **single-head feasibility still** at 1080x1920 for each route tried:
- Gojo's head and shoulders with hair, eyes, cel ramp and outline;
- scored with the `character_design` and `faces` rubrics in `visual-quality-control` (the bar is 8/10);
- an independent Gemini review placed side by side with reference image 3.

Only the winning route goes on to full bodies.

---

## 3. Environment design: damaged Shinjuku at night

- **Layout:** a wide intersection between mid-rise buildings. A cracked asphalt crossing, toppled signs, a bent traffic light, a crater.
- **Buildings:** modular procedural blocks with window grids. About 15% of windows are lit warm, plus a few flickering broken neon signs.
  - Sign text is generic shapes or pseudo-glyphs. No real brands.
  - Facades are sheared, with exposed floors and hanging rebar.
- **Ground:** a cracked asphalt shader (Voronoi cracks), puddles reflecting the neon and the aura colours, debris chunks, dust.
- **Sky:**
  - a deep navy-to-violet gradient, a pale moon behind thin haze, volumetric fog low to the ground;
  - city glow on the horizon;
  - distant smoke columns lit from below.
- **Depth layers:** foreground debris (out of focus), the fighters in the midground, the building canyon behind them, and a skyline silhouette at the back.
- **Reuse:** one environment library .blend (`D:/studio/assets/environments/shinjuku_night/`), so every shot frames the same set.
- **Budget:** instanced buildings and decimated distant geometry, kept under about 2 M triangles in view so EEVEE fits in 8 GB of VRAM.

---

## 4. Storyboard (the beats)

The Short is 720 frames, split into four 192-frame acts (except the last). A dashed line is a cut.

| Act | Frames | Seconds | Beat | Feeling |
|---|---|---|---|---|
| I | 0-191 | 0-8 | **Awakening.** Extreme close-up: Gojo's hands pull the blindfold down; the hair falls; the Six Eyes open and glow | Quiet power, awe |
| II | 192-383 | 8-16 | **The rival.** Smash cut to rubble and red smoke. Meguna stands in the ruined crossing; the markings catch the neon; the secondary eyes open; the grin. Cross-cut: Gojo's smirk, blue against red | Dread, rivalry |
| III | 384-575 | 16-24 | **Clash.** Stylised exchanges: blue rings repel red slashes, energies collide, the camera whips, debris lifts | Speed, escalation |
| IV | 576-719 | 24-30 | **Climax.** On the music drop: Gojo's hollow purple-style violet orb (a stylised blend of blue and red) against a red domain flare. White-out, then a match-cut back to the frame-0 close-up, so the video loops seamlessly | Release, loop |

The action is stylised and **non-graphic**: no blood and no injuries. Impacts are light, wind, shockwaves and debris.

---

## 5. Shot list: see `SHOTLIST.md`

---

## 6. Camera movements

- **Lenses:** 85-135 mm equivalent for the faces (compressed, intimate); 24-35 mm for the action (dynamic, wide); 18 mm for the low hero angle on Meguna.
- **Vertical framing (9:16):**
  - the eyes sit on the upper third (y ≈ 640 of 1920);
  - nothing important in the bottom 15%, where the Shorts UI and captions sit;
  - nothing important in the right edge strip, where the like/comment buttons sit.
- **Moves:** a slow push-in in act I; a low crane up to reveal Meguna in act II; whip pans, snap zooms and handheld shake in act III; a slow orbit plus speed-ramp in act IV.
- **Depth of field:** shallow in the close-ups (f/1.8-2.8 in EEVEE), deeper in the wides.
- **Continuity:** a 180-degree line, with Gojo screen-left and Meguna screen-right. It is broken on purpose only at the act IV orbit.
- Speed ramps are done in Blender with time-remapped keyframes. Remotion does not stretch the frames, so there are no doubled frames.

## 7. Animation direction

- **Gojo:** relaxed, minimal effort. Hands in pockets, a head tilt, tiny economical gestures; power is shown by stillness.
- **Meguna:** predatory. A head cocked down, shoulders loose, sudden sharp moves, the grin builds slowly.
- **The 12 principles:**
  - anticipation before every strike (3-6 frames at 24 fps);
  - overshoot and settle;
  - smears and stretched frames on the fast swings (rendered as motion-blurred or stretched poses);
  - the hair and cloth follow through on every move.
- **Anime timing:** key poses held on twos (12 drawings per second) in the stylised action; ones in the camera moves; a 2-4 frame **hold before impact**.
- **Faces:** a blink every 2-4 s, micro eye darts, breathing. No frozen stretch longer than 1 s (QC rule).
- **Rig tests before animation:**
  - a walk, a punch-pose sequence, a head turn, finger curls;
  - 8 expressions for each character.

## 8. Lighting direction

- **Base:** cold moonlight from above-back (a pale blue rim) plus a very dim navy fill. The night stays dark, "dark is the default".
- **Motivated colour:** Gojo is keyed by his own blue aura (cyan key from below and front); Meguna by red (crimson rim and under-light).
  - In two-shots the two colours **split the frame**: blue left, red right.
  - The neon signs add magenta and amber spill.
- **Cel lighting:** a 2-band ramp, plus a hard rim band driven by the Shader-to-RGB "rim" mask. Faces use a dedicated face key so the nose and eye shadows stay clean.
- **Lighting tests in the showcase:** neutral studio, moonlight, blue aura key, red aura key, and the split blue/red.
- **Exposure:** the glow comes from the Bloom/Glare compositor. Highlights are held below clipping so the skin stays readable.

## 9. VFX direction (all procedural, made in Blender)

| Effect | Build |
|---|---|
| Six Eyes glow | an emission ramp on the iris, a glare streak, small light particles |
| Blue energy (Infinity / Blue) | rotating ring meshes with a Fresnel emission shader, a spiralling particle swarm, a heat-distortion style ripple (compositor displace) |
| Red energy (Sukuna) | crimson slash planes with an animated alpha wipe (the "Cleave/Dismantle" feel), sparks, smoke volumes curling down |
| Collision | a white flash on frame 1 (2-4 frames), a shockwave ring, debris rising in low gravity, the camera shake key |
| Climax orb | a violet orb (blue + red), a swirl shell, a glare starburst, then a white-out |
| Atmosphere | volumetric fog, dust motes, smoke columns, floating embers |

Flashes are kept short and are not strobed (no more than 3 bright flashes per second, for photosensitivity safety).

## 10. Music synchronisation

- **Track:** an original phonk instrumental (D4) at **120 BPM** in a minor key. Elements:
  - a cowbell melody;
  - a distorted 808 bass;
  - a Memphis-style drum pattern (a trap hat roll and a snare on 3);
  - a sub-drop before the climax.
- **Grid at 24 fps:** 1440 / 120 = **12 frames per beat, 48 frames per bar**.

| Frame | Bar | Seconds | Music | Picture |
|---|---|---|---|---|
| 0 | 1 | 0 | low drone, reversed cowbell rising | ECU, blindfold |
| 144 | 4 | 6 | riser | eyes open |
| 192 | 5 | 8 | **beat in** (kick plus 808) | smash cut to Meguna |
| 288 | 7 | 12 | cowbell melody | secondary eyes open |
| 384 | 9 | 16 | **full drums**, hats double | first clash |
| 528-575 | 12 | 22-24 | silence break, a 1-bar riser | hold before the drop, a beat of black |
| 576 | 13 | 24 | **DROP** | climax orb or domain flare |
| 672 | 15 | 28 | outro filter sweep | white-out |
| 719 | 15 | 30 | tail matched to the bar 1 drone | match-cut to frame 0 (loop) |

- **SFX:** synthesised in code (a `make-sfx` recipe): energy hums, whooshes, impacts, debris, wind, distant sirens, the blindfold cloth rustle.
- **Mix:**
  - -14 LUFS, true peak ≤ -1.5 dBTP (`scripts/yt-export.mjs`);
  - the music is kept under the hits by 2-3 dB sidechain-style ducking;
  - the loop seam (frame 719 to 0) is crossfaded so the sound has no click.
- **Review:**
  - **technical analysis**: `audio_report.py` (loudness, true peak, clipping, abrupt cuts) and onset detection, to check that the hits land within ±1 frame of the picture cuts;
  - **perceptual review**: Gemini listens to the mix and gives its opinion;
  - the report keeps the two apart, with each labelled as which it is. Gemini timestamps run 1-2.5 s early, so they are used for perception only.

## 11. Rendering strategy

- **Engine:** EEVEE (Blender 5.2.3) at 24 fps.
  - Drafts: 540x960, 16 samples.
  - Finals: 1080x1920, 64 samples, Bloom/Glare in the compositor.
- **Per shot:** each shot is its own scene or file. Output is a resumable PNG sequence (`use_overwrite = False`, placeholders) to `D:/studio/blender/gojo-sukuna/<shot>/####.png`.
- **One heavy job at a time.** `preflight.py --job blender` before each render.
  - The Blender GUI (with the MCP add-on) is open now and holds VRAM. Use it for inspection and scene building; close it before heavy headless renders.
- **Assembly:**
  - Remotion composition `GojoSukuna` at 1080x1920, 24 fps, 720 frames: PNG sequences per shot, the music and SFX placed on frames, a light grade and vignette;
  - `npx remotion render GojoSukuna out/gojo-sukuna.mp4`;
  - then `node scripts/yt-export.mjs out/gojo-sukuna.mp4`.
- **QC loop for every deliverable:**
  - `video_report.py` (resolution, fps, frozen frames, black frames, contact sheet);
  - frame strips viewed by eye at several timestamps;
  - Gemini perceptual review;
  - `qc_gate.py` scorecard: every category needs at least 8, or it is not shown as approvable.
- **Time estimate (EEVEE, RTX 5060):** about 3-8 s per final frame, so 720 frames is about 1-1.5 h of final rendering, plus cloth bakes. Drafts are about 4x faster.

---

## Milestones and gates

1. **Feasibility head still** (Gojo), with the route chosen. Internal gate: QC score of at least 8 on the faces and character design.
2. **Character approval showcase** (one continuous video, 1080x1920, about 60-90 s):
   - front, side, back, 3/4;
   - face close-ups and 8 expressions each;
   - 360° turntables;
   - 5 lighting tests;
   - rig and movement tests;
   - side-by-side comparisons with the references (internal only, D6).
   - **PRODUCER GATE 1.**
3. **Opening-scene benchmark:** shots 1-3 (0-8 s) at final quality, with the music sketch. **PRODUCER GATE 2.**
4. Acts II-IV, assembly, mix, QC, YouTube export, packaging (title, tags, fan-made label).
5. Assets saved to the library and the manifest; lessons recorded (`production-learning`, vault note).

## Open question for the producer
**Which route for building the models?** C (VRoid Studio base, then finished in Blender; recommended), B (MPFB2 base), or A (fully procedural, no downloads, higher risk of a generic look). B and C need me to download and install software. I'll name each file, its source and its size before downloading.
