---
name: shorts-sound-design
description: "Use to build and mix the Short's audio: Kokoro narration (+ Echo whisper voice), phonk MP3 cut with fades and ducking, synthesised SFX synced to frames, -14 LUFS / <= -1 dBTP master."
---
# Sound

> **Studio system since 2026-12-22 (AGENTS.md section 21).** Only licensed recordings (`studio/sound/sfx.py search`), never synthesised ones. Mix with `studio/editor/mix.py <film>`, credits with `studio/sound/credits.py <film>`. Music without singing under a story.
- Narration: `scripts/make-gate-voice.py` (Kokoro bm_george 1.07; Echo am_onyx 0.8, no pitch/echo effect), level each file with ffmpeg `silenceremove,loudnorm=I=-16:TP=-1.5`, word timings with faster-whisper (`scripts/gate_words.py` -> `words.json`).
- Music: cut the 60 s section with `ffmpeg -ss 66.5 -t 60` and a 2.5 s fade-out; duck to 0.32 under speech before the drop, 0.55 after; full 0.9 on the drop instrumental. Log rights in `MUSIC_LICENSE.md`.
- SFX: only files from `public/sfx` (synthesised by `scripts/make-sfx*.mjs`). Footsteps from path, whoosh on each cut, impact -2 frames before the drop, sting + zap + grow on the drop.
- Master: render, then `ffmpeg loudnorm` two-pass to -14 LUFS, TP -1.5; verify with `ebur128` (peak <= -1 dBTP).
