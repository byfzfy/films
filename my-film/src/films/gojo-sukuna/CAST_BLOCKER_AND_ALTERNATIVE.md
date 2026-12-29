# Cast blocker: the ChatGPT reference sheets (2026-12-13)

**Status: BLOCKED. Waiting for the director's decision. Nothing from these sheets has been converted, traced or cropped into assets.**

## What was supplied
- Two AI-generated anime character reference sheets made with ChatGPT. Each includes a full-body turnaround, expressions, eye close-ups, hair views, costume breakdowns and action poses.
- The director asked to treat them as references and to convert approved artwork into anime-pack/1 layers.

## Why they cannot be used
**Sheet 1 reproduces Gojo Satoru** (Jujutsu Kaisen, (c) Gege Akutami / Shueisha):
- white, messy, upswept hair;
- glowing pale-blue eyes, with a dedicated iris close-up;
- a **black blindfold being pulled down from the eyes** (his signature reveal);
- an all-black high-collar outfit.

**Sheet 2 reproduces Ryomen Sukuna in Megumi's body ("Meguna")**:
- black hair with red ends;
- **red tattoo markings on the face, under the eyes and on the forehead**, and the same markings on the arms;
- red eyes;
- a black sleeveless top under a white wrap robe with a red sash;
- crimson slash energy.

- The combination of traits in each sheet identifies the franchise character. Renaming them, or the art being AI-generated, does not change that. This is the same restriction reported since report v1.
- **Second issue (the director's decision): AI-generated art.** Studio rules (CLAUDE.md, the ARTIST_GUIDE.md "Rights" section) say all visual assets are made in-house or by a licensed artist, with no AI-generated art.
  - The director can change that rule for their own channel.
  - Even then, art derived from a franchise character stays unusable.

## Supported alternative (for approval; not applied)
- The sheets set a useful **quality and complexity target**: line art, proportions, layered costumes, turnaround coverage and expression range. Generic design elements that no franchise owns can stay. Only the identifying traits must go.

| | Keep (generic) | Replace (identifying) | Proposed replacement (approval needed) |
|---|---|---|---|
| **BLUE duelist** | tall, lean proportions; long dark layered coat with straps, belts, buckled boots, wide trousers; a calm, smug attitude; the eye-reveal *beat* as a story idea | white spiky hair; glowing blue eyes; the black blindfold | ash-brown or dark-teal hair, tied back or long; normal (non-glowing) grey eyes that light up only through the VFX; the reveal becomes a **hood pulled back** or a **cracked mask** |
| **RED duelist** | athletic build; white wrap robe with torn hem, red sash, wide black trousers, wrapped shins, sandals; a feral grin; crimson slash VFX | facial, forehead and body tattoo markings; black hair with red ends combined with red eyes | **no skin markings**; the crimson glyphs exist only on his weapon and in the VFX; hair a single colour (for example ash-white or deep brown) or bound up; amber eyes |

- **Who draws the final art:** the pipeline accepts layered artwork from any authorised source (`src/anime/ARTIST_GUIDE.md`, validated by `scripts/check-character-pack.mjs`).
  - **Option A:** a commissioned 2D artist draws the approved designs as layered packs. This gives the best quality and clear rights.
  - **Option B:** if the director changes the no-AI rule, an AI sheet of an approved, non-franchise design could be separated into layers. That needs cleanup and new drawings of the hidden parts, and the rights are less certain.
  - Code-drawn art (the current stand-in) cannot reach the target quality.

## Decisions needed from the director
1. Approve, or edit, the alternative trait changes above. A new original design brief is also fine.
2. Choose the art source: Option A (commissioned artist) or Option B (AI sheets of approved original designs, which changes the studio rule).
