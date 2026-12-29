# Music licence: Focus vs Distraction vs Discipline
- No MP3 was supplied with this request. The brief says "Select professionally produced, appropriately licensed dark slowed phonk", so a track from the studio's verified NCS library was used.
- Track: VØJ & ATSMXN - Blade Fury [NCS Release]. Page: https://ncs.io/bladefury. Licence verified 2026-12-13 (see `src/films/gojo-sukuna/MUSIC_LICENSES.md`, row 3).
- NCS terms: free for YouTube, Shorts and monetised videos with credit. The only edit allowed is cutting to fit, which is all that was done here.
- Original: `D:/studio/assets/music/ncs/VØJ & ATSMXN - Blade Fury [NCS Release].mp3`, sha256 `862214905cdd4afe1fb4f66549bb56e80118c7e788c712b2304f85d2b047afda`.
- Cue: `public/music/blade_fury_fdd_cue.wav`. Source 38.246 s to 98.246 s, -10 dB, 10 ms fade-in, 30 ms fade-out. It ends on a bar line inside the drop, so the Shorts replay loop lands back on drop energy.
- Grid: 120 BPM, a beat of exactly 15 frames. `kick_phase.py` puts the kicks within 5 ms of frame 60k. Drop-2 is at frame 1380 (46.0 s).
- To swap in a director-supplied MP3: re-cut it with the same method, re-run `beatmap.py`, then re-time `timeline.ts`.
- Credit:
```
Song: VØJ & ATSMXN - Blade Fury [NCS Release]
Music provided by NoCopyrightSounds
Free Download/Stream: https://ncs.io/bladefury
```
Shorts tags: @nocopyrightsounds #ncs
