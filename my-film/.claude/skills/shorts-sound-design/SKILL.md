---
name: shorts-sound-design
description: "Older skill, use professional-sound-design instead. Use to build and mix the Short's audio: Kokoro narration (+ Echo whisper voice), phonk only for battle Shorts, licensed sounds on the exact frame, -14 LUFS / <= -1 dBTP master."
---

> **Replaced by `professional-sound-design`** (2026-12-23). Kept for its details and for old films. Where the two disagree, the new one is right.

# Sound

> **Studio system since 2026-12-22 (CLAUDE.md section 21).** Only licensed recordings (`studio/sound/sfx.py search`), never synthesised ones. Mix with `studio/editor/mix.py <film>`, credits with `studio/sound/credits.py <film>`. No music under a story (director, 2026-12-23).
- Old films only: narration with `scripts/make-gate-voice.py` (Kokoro bm_george 1.07; Echo am_onyx 0.8, no pitch/echo effect), level each file with ffmpeg `silenceremove,loudnorm=I=-16:TP=-1.5`, word timings with faster-whisper (`scripts/gate_words.py` -> `words.json`).
- Music, battle Shorts only: cut the 60 s section with `ffmpeg -ss 66.5 -t 60` and a 2.5 s fade-out; duck to 0.32 under speech before the drop, 0.55 after; full 0.9 on the drop instrumental. Log rights in `MUSIC_LICENSE.md`.
- SFX: licensed recordings from `studio/sound/`. Footsteps from path, whoosh on each cut, impact -2 frames before the drop, sting + zap + grow on the drop.
- Master: render, then `ffmpeg loudnorm` two-pass to -14 LUFS, TP -1.5; verify with `ebur128` (peak <= -1 dBTP).
