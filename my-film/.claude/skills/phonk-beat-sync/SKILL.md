---
name: phonk-beat-sync
description: "Use when a Short uses the director's phonk (or any supplied) track: log its rights, cut the 60 s section, measure a frame-accurate beat map (beatmap.py), and lock cuts, hits, caption pops and squash to beats, bars and the drop. Never synthesise phonk, never download music."
---

# Phonk beat sync

> Only for trait battles and lane Shorts. Stories have no music (director, 2026-12-23).

## Rules (from the director)
- The track is **the MP3 the director provides** for that Short. Never synthesise phonk (`scripts/make-phonk.mjs` is retired for Shorts), never download or rip a song.
- No track supplied = **missing required asset**: ask for it once, keep building picture and voice on a provisional 120 BPM grid meanwhile.
- Log rights in `src/films/<name>/MUSIC_LICENSE.md`: file, sha256, where the director got it, licence (NCS / royalty-free with terms / commercial). Commercial phonk will likely get a **Content ID claim** (monetisation goes to the rights holder, Short may be muted or blocked in some countries). Say so in the director report. When the song is only available as a YouTube in-app sound, deliver the Short without it plus exact "Add sound" start time (as done for Obsession).

## 1. Pick the section and cut the cue
```
ffprobe -v error -show_entries format=duration -of csv=p=0 TRACK.mp3
D:/studio/venvs/audio/Scripts/python -I studio/tools/music/analyse.py TRACK.mp3        # bpm, energy per second, drop candidates
```
Choose a 60 s window whose **drop lands at 35-45 s** (the story's turn) and that starts on a downbeat with energy (the hook needs drive from frame 0). Then:
```
ffmpeg -ss <start> -t 60 -i TRACK.mp3 -af "volume=-12dB,afade=t=in:d=0.05,afade=t=out:st=57.5:d=2.5" -ar 48000 public/music/<name>_cue.wav
```

## 2. Beat map (tested)
```
D:/studio/venvs/audio/Scripts/python -I .claude/skills/phonk-beat-sync/beatmap.py public/music/<name>_cue.wav --fps 30 --out src/films/<name>/beatmap.json
```
Outputs `bpm, beat_s, beats_f, bars_f, drops_f, breaks_f, energy_1s`. Verified 2026-12-14: montagem cue 130.0 BPM, beats within 14 ms and drop 24.01 s vs recorded 24.0 s; The Raven 117.99 vs 117.97 BPM, phase within ~2 frames. Drop/break picks are approximate (Raven break 40.24 s vs recorded 39.67 s): confirm them by ear before locking cuts. If BPM looks halved/doubled re-run with `--bpm-hint 140`. Confirm bar phase with `studio/tools/music/kick_phase.py cue.wav beatmap.json` when hits must be frame-exact.

## 3. Sync rules (import beatmap.json into timeline.ts)
- **Cuts** on bars (`bars_f`), montage cuts on beats. Never cut off-grid during the music's heavy part.
- **Hits** (short stop, shake, impact sound, no flash) on `drops_f[0]` and on downbeats; anticipate by 1-2 frames (the eye leads the ear).
- **Squash/stretch, counter pops, caption word pops**: on beats; small `spring()` with the peak on the beat frame.
- **Break** (`breaks_f`): the emotional low; drop the music bed under voice there.
- Voice lines start just after a downbeat, never on top of the drop.
- Mix: music -18..-14 LUFS-ish under voice (duck 6-8 dB while voice plays via per-frame volume), voice clear on top; master -14 LUFS, true peak <= -1 dBTP (`scripts/yt-export.mjs`).

## 4. Check
Render a 6 s range around the drop (`npx remotion render <id> out/x.mp4 --frames=N-M`), listen and scrub; record in Obsidian `Cinematic Film Studio/11 Skills Upgrade Log` what worked or failed.

## Lessons (FDD Short, 2026-12-14)
- The brief said "select licensed phonk" and no MP3 was attached, so the NCS library was used (Blade Fury). Log it in MUSIC_LICENSE.md and offer the swap.
- beatmap.py gave 120.17 BPM with jitter of about 124 ms and a phase about 80 ms off. kick_phase.py on a hand-written 120 BPM grid put the kicks within 5 ms. When a track is quantised (most phonk is), trust the low-band kicks and an integer grid.
- Cut the cue on a bar line and end it on a bar line inside a high-energy section, so the Shorts loop flows back into the hook.
