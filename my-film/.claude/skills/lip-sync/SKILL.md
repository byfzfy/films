---
name: lip-sync
description: "Use when syncing mouths to dialogue - getting word timings from speech_check.py --words, converting them to a frame-accurate viseme track with words_to_visemes.py (8-shape set, mouth leads audio by 1-2 frames), driving the ToonFigure mouth or Blender shape keys, and verifying sync with sequential frames. Gemini rated AGAIN lip sync 1/10; this is the fix path."
---

# Lip sync

## Viseme set (8 mouths)
| viseme | sounds | shape |
|---|---|---|
| rest | silence | closed, relaxed |
| AI | a, i (father, my) | wide open, jaw down |
| E | e, ee, y (bed, see) | open, wide corners |
| O | o (go) | round, medium open |
| U | oo, u, w (you, we) | small round, pushed forward |
| MBP | m, b, p | lips pressed closed (must hit or it reads wrong) |
| FV | f, v | lower lip under top teeth |
| L | l, th | open, tongue up behind teeth |

## Pipeline (tested 2026-12-13)
```
PY=D:/studio/venvs/audio/Scripts/python
# 1. word timings (faster-whisper, CPU)
$PY -I studio/tools/speech_check.py public/voice/<id>.wav --words studio/<film>/<id>.words.json
# 2. visemes at 30 fps, mouth 2 frames early, clip placed at its film start time
$PY -I .claude/skills/lip-sync/words_to_visemes.py studio/<film>/<id>.words.json studio/<film>/<id>.visemes.json --fps 30 --lead 2 --offset <clip_start_seconds>
```
Real run on `public/voice/far-n-9.wav` (6 words): `{"words": 6, "keys": 9, "min_hold_frames": 2, "flicker_keys_lt2f": 0, "lead_frames": 2, "uses": {"AI": 1, "E": 3, "MBP": 2, "O": 1, "rest": 2}}`.
Output keys: `[{"frame": 0, "viseme": "MBP"}, {"frame": 2, "viseme": "AI"}, ...]` - one key per change.
The mapping is grapheme-based (spelling, not phonemes): good for cartoon mouths; numbers and odd
spellings map to a generic E. Fix individual keys by hand when an M/B/P closure is missing.

## Timing rules
- Mouth shape appears **1-2 frames before** the sound (light reaches eyes before sound; late mouths look dubbed). `--lead 2` default; use 1 for fast speech.
- Every shape holds **>= 2 frames** (the script enforces it; flicker reads as chatter).
- M/B/P must fully close for at least 1-2 frames even in fast speech.
- Pauses > 0.15 s close to rest; long pauses add a blink or breath (`facial-animation`).
- Don't animate every letter: keep the vowels and closures; drop weak consonants.
- Jaw/head: small head nod on stressed syllables; the body gesture starts 3-5 frames before the stressed word.

## Driving the rig
- **Remotion ToonFigure**: load the visemes JSON (import or `staticFile` + fetch in `calculateMetadata`), find the last key with `frame <= currentFrame - sequenceStart`, map viseme -> mouth path. The rig already has open mouth and grin; add the remaining shapes as SVG paths of the same outline style.
- **Blender**: one shape key per viseme (`facial-animation`), keyframe value 1.0 at the key frame and 0.0 on the neighbours (2-frame blend), or swap mouth-block objects for blocky heads.

## Verification (never sign off on one screenshot)
1. Render the dialogue shot at 720p.
2. Strip of 12 sequential frames starting at a word with M/B/P:
   `ffmpeg -y -ss <t> -i out/shot.mp4 -vf "scale=480:-1,tile=4x3" -frames:v 1 D:/studio/tmp/lips_<t>.png`
   Check: lips closed on the M/B/P frame, open on the vowel after.
3. Repeat at 3+ timestamps across the scene (start, middle, end), including fast lines.
4. Gemini video review with a brief naming the lines: `node studio/tools/gemini_review.mjs video out/shot.mp4 --brief "check lip sync of Eggchan's lines; mouths should lead audio slightly"` - perceptual only; take timings from the words JSON.
5. Score `lip_sync` >= 8 in `visual-quality-control` with the strips + Gemini file as evidence.
