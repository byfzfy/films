---
name: professional-sound-design
description: "Use when building or fixing a film's soundtrack mix - synthesised sound effects, ambience beds, stems (dialogue, music, sfx, ambience), ducking music under dialogue, panning by screen position, 48 kHz conversion and mix levels before mastering. Includes ffmpeg ducking and pan recipes verified on real project files."
---

# Professional sound design and mix

## Sources (rules)
- Sound effects are **synthesised in code**: `node scripts/make-sfx.mjs`, `node scripts/make-sfx2.mjs` -> `public/sfx/*.wav`. No downloaded audio.
- Music: `original-music-production`. Dialogue: `voice-generation`.
- Project WAVs are 44.1 kHz mono; the master is **48 kHz** - resample in the mix (`aresample=48000`).

## Stems (always keep them separate until the master)
| stem | contents | mix level guide (before master) |
|---|---|---|
| dialogue | voices, centred or panned to speaker | peaks around -6 dBFS, the anchor |
| music | score/beds | -18 to -24 dB under dialogue while speaking |
| sfx | hits, foley, UI | transients near dialogue level, never masking words |
| ambience | room tone, wind, crowd | -30 to -40 dBFS, continuous (no dead silence) |
Export stems as `D:/studio/stems/<film>/{dialogue,music,sfx,ambience}.wav` when mixing outside Remotion.

## Ducking music under dialogue (-6 to -10 dB)
Verified 2026-12-13 on `public/music/battle.wav` + `public/voice/far-n-9.wav`: music level during the
line went from -17.9 dB to -25.3 dB (**7.4 dB duck**); with no voice the music was unchanged (-19.0 / -19.0).
```
ffmpeg -i music.wav -i dialogue.wav -filter_complex "[1:a]aresample=48000,apad,asplit=2[sc][vo];[0:a]aresample=48000[m];[m][sc]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=350[duck];[duck][vo]amix=inputs=2:duration=first:normalize=0[mix]" -map "[mix]" -ar 48000 mix.wav
```
Gotcha (found in testing): without `apad` + `duration=first` the output is cut to the dialogue length (3.8 s instead of 24 s).
threshold 0.02 / ratio 10 ducked 15 dB (too much); 0.1 / 4 only 4 dB. Inside Remotion, duck by
keying `<Audio volume={(f) => ...}>` down 0.35-0.5 (-9 to -6 dB) over 6-10 frames around each line.

## Pan by screen position (constant power)
x = -1 (left edge) .. +1 (right edge); angle = (x + 1) * pi / 4; L = cos(angle), R = sin(angle).
x = +0.5 -> L 0.383, R 0.924. Verified on `public/sfx/crack.wav`: channel RMS -28.2 dB L / -20.6 dB R.
```
ffmpeg -i crack.wav -af "aresample=48000,pan=stereo|c0=0.383*c0|c1=0.924*c0" crack_right.wav
```
Dialogue: keep within x = +-0.3 (centre-ish) so it survives phone speakers; sfx follow the action fully.

## Sync rules
- Impact sfx on the exact impact frame (frame N, never N+2). Footsteps on contact frames (`minecraft-animation` cycle frames 1 and 7).
- Whoosh starts 3-6 frames before the motion peak.
- Every cut between locations changes ambience with a 6-15 frame crossfade.

## Layering a hit
transient (click/crack 0-30 ms) + body (thump 30-200 ms) + tail (debris/rumble 200-800 ms). Low cut below 40 Hz on everything except deliberate booms.

## Mix QC before mastering
1. `D:/studio/venvs/audio/Scripts/python -I studio/tools/audio_report.py mix.wav --json studio/reviews/<film>-mix.json` - no clipping runs, no unintended silence >= 1 s, no abrupt cuts.
2. `speech_check.py` on the mixed dialogue section: WER should be the same as on the clean stem (if it rises, the mix masks words).
3. Gemini audio review of the mix (balance, harshness) - perceptual only.
4. Master with `node scripts/yt-export.mjs out/<film>.mp4` (two-pass loudnorm -14 LUFS / -1.5 dBTP, 48 kHz) and re-check the printed after-values: -14..-16 LUFS, <= -1 dBTP.
Score `sfx`, `mix` in `visual-quality-control`.

## Licensed SFX allowed (2026-12-13)
Licensed SFX from reputable sources (for example Pixabay sound effects under the Pixabay Content License) may be downloaded. Record each one in the film's LICENSES.md (URL, author, licence, file). Synthesised SFX are still fine and remain the default for simple hits.
