---
name: original-music-production
description: "Older skill, use professional-sound-design instead. Use when creating or revising the film score - original music synthesised in code with scripts/make-music.mjs and scripts/audio-lib.mjs (themes, battle and corruption beds), cue spotting against the shot list, tempo-to-frame maths, loop points and stem levels. No downloaded or AI-generated music without producer approval and licence check."
---

> **Replaced by `professional-sound-design`** (2026-12-23). Stories have no music since 2026-12-23. Only for old films, or when the director asks for a tune.

# Original music production

## Source of truth
- `node scripts/make-music.mjs` writes `public/music/*.wav` + `public/music/durations.json`
  (existing: friendship theme, battle and corruption beds; additive sines, envelopes, noise).
- Building blocks in `scripts/audio-lib.mjs`: `make, mix, place, fit, fade, svf, biquad, lowpass, feedbackDelay, reverb, bitcrush, midi, smooth`.
- Never download music; any external model/library needs a licence check and producer approval first.

## Spotting session (before writing notes)
For each scene list: start/end frame, emotion, what the music must do (support, contrast, silence),
and hit points (frames where music must accent). Example:
```
cue 3M1  frames 1800-2700  "the cracked egg"  mood: curious -> dread
hits: 2040 (crack insert) stinger; 2190 (Eggchan's eyes) drop to drone
```
Silence is a cue too - the low point often works best with ambience only.

## Tempo <-> frames at 30 fps
frames per beat = 1800 / BPM. 90 BPM = 20 f/beat (bar of 4 = 80 f). 120 BPM = 15 f/beat (60 f/bar).
100 BPM = 18 f/beat. Choose BPM so key hits land on beats: BPM = 1800 * beats / frames_between_hits.

## Themes and motifs
- One 4-8 note motif per main character; vary it (minor key, slower, higher register) instead of new themes.
- Leitmotif for the threat (shadow character): low drone + dissonant interval (minor second / tritone).
- Keep melodies out of the dialogue frequency band (300 Hz - 3 kHz) while characters speak: use pads/low strings there.

## Arrangement by intensity
| intensity | elements |
|---|---|
| 1-3 calm | pad, single melody, slow tempo |
| 4-6 tension | pulse/ostinato, low drone, sparse percussion |
| 7-9 action | full percussion, bass ostinato, brass-like synth stabs |
| 10 climax | everything + key change or tempo lift, then sudden drop |

## Loops and edits
- Loop beds at bar boundaries; crossfade 50-100 ms at loop points to avoid clicks (`audio_report.py` flags abrupt cuts).
- Fit cue length to the scene with `fit()`; end on a resolved chord or a stinger on the cut.

## Levels and delivery
- Render music at 44.1 kHz mono (current scripts) - resampled to 48 kHz in the mix.
- Music stem sits -18 to -24 dB under dialogue while speaking; duck as in `professional-sound-design`.
- Check each new cue: `D:/studio/venvs/audio/Scripts/python -I studio/tools/audio_report.py public/music/<cue>.wav` - no clipping runs, no abrupt cuts.
- Gemini audio review with brief (mood intended) for perceptual feedback.

## QC
Score `music` in `visual-quality-control`: supports emotion, hits land on frames, no fatigue loops
(> 3 identical repeats with nothing changing), balanced under dialogue.

## Phonk recipe (2026-12-13, `scripts/make-phonk.mjs`, 48 kHz stereo 24-bit, stems + master in `D:/studio/audio/gojo-sukuna/`)
- Elements:
  - 808 = sine with a downward slide, plus a tanh-driven parallel "growl" copy high-passed at 260 Hz, so the bass reads on phones;
  - cowbell = two squares at f and f x 1.4823, band-passed at 1.6 f, saturated, low-passed at 5.5 kHz, ping-pong dotted-8th delay plus reverb;
  - sidechain pump on the pad and bells;
  - hats with velocity and ±4 ms timing jitter.
- **The Chamberlin SVF goes unstable near its clamp** (f >= 2 - 1/q). It rang near Nyquist and put true peak at +2.5 dBTP while the sample peak sat at -2.4 dBFS. Clamp f to 0.9 x (2 - 1/q). Never filter the whole master at a "bypass" cutoff.
- Saturated content has inter-sample overs a cubic estimate misses by about 2 dB. Master with ffmpeg two-pass loudnorm (I=-14, TP=-1.5, linear). Result: -13.9 LUFS / -2.4 dBTP.
- Gemini perceptual review of v1: music 5/10 (thin dry cowbell, white-noise risers, rigid grid, no drop escalation). The v2 fixes are in the script; v2 is still unreviewed, because Gemini failed twice to receive the audio.
- `audio_report` still flags `boomy_sub` (about 65% under 60 Hz). Phonk is bass-heavy by design; judge it by listening, not by this flag alone.
- The Gemini audio review only works on files inside the project folder (`out/review/*.mp3`); D: paths come back CANNOT_HEAR.

## DIRECTOR CORRECTION 2026-12-13: licensed music first
- Stop synthesising whole tracks for productions; `scripts/make-phonk.mjs` stays only as an archive.
- Use professionally produced licensed tracks (NCS, Pixabay Music, YouTube Audio Library), following the verification and recording rules in CLAUDE.md section 16.
- The recipes here are only for old films or when the director asks for a made sound.
