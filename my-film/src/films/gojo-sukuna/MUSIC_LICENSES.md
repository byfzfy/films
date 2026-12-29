# Music shortlist and licences (verified 2026-12-13)

**Licence for all five (NCS usage policy, https://ncs.io/usage-policy, read 2026-12-13):**
- Free for independent creators in their own YouTube videos, Shorts included. Monetising is allowed (ad revenue).
- Editing is allowed only as "cutting it to fit". No remixing, releasing or uploading the music on its own.
- Credit: on YouTube Shorts, tag **@nocopyrightsounds #ncs**. Putting the full credit in the description is also recommended.
- A licence is needed for brands, games, and film/TV outside online platforms.

| # | Track | Artist | BPM / key (NCS) | Page | Style notes | Downloaded |
|---|---|---|---|---|---|---|
| 1 | **Montagem Toma** (CHOSEN) | MXZI, SK3TCH01, X972 | 130 / C# minor | https://ncs.io/montagemtoma | Brazilian funk / montagem phonk, dark minor key, big drop. 7.2M Spotify streams | yes |
| 2 | The Raven | ATSMXN, XTOM | 119 / D minor | https://ncs.io/theraven | dark, cinematic phonk with a long build | yes |
| 3 | Blade Fury | VØJ, ATSMXN | 120 / F minor | https://ncs.io/bladefury | aggressive drift phonk, hard contrast drop | yes |
| 4 | BANDIDO FUNK | Emin Nilsen, Kamran747 | 131 / F minor | https://ncs.io/bandidofunk | Brazilian funk, dark | no (NCS limit: 3 downloads a day without sign-in) |
| 5 | Kapoeira Phonk | HXDES, DYNAMIS | 130 / G minor | https://ncs.io/kapoeiraphonk | Brazilian phonk, percussive | no (same limit) |

**Downloaded files** (official ncs.io download button, browser, no sign-in) in `D:/studio/assets/music/ncs/`:
- `MXZI, SK3TCH01, X972 - Montagem Toma.mp3`, sha256 `7e42140df9357eb7256fc6c5e6ccf5fd308938757eaeec314a71e9a82ce9c7fd`
- `ATSMXN, XTOM - The Raven [NCS Release].mp3`, sha256 `ecdd6be68df237b6de42adec7ac85ba999caac1111c85323fe1ef3d142d10dbc`
- `VØJ & ATSMXN - Blade Fury [NCS Release].mp3`, sha256 `862214905cdd4afe1fb4f66549bb56e80118c7e788c712b2304f85d2b047afda`

**Credit for the chosen track** (NCS's own text, as shown on download):
```
Song: MXZI, SK3TCH01, X972 - Montagem Toma
Music provided by NoCopyrightSounds
Free Download/Stream: https://ncs.io/montagemtoma
```
Shorts tags: @nocopyrightsounds #ncs

**Per-track check (each track page read 2026-12-13):**
- All five pages show the same standard NCS terms: not allowed are "releasing or selling the music on its own, or changing it beyond cutting it to fit".
- No per-track exceptions were found.
- Exact credits:
  - Song: MXZI, SK3TCH01, X972 - Montagem Toma / Music provided by NoCopyrightSounds / Free Download/Stream: https://ncs.io/montagemtoma
  - Song: ATSMXN, XTOM - The Raven [NCS Release] / Music provided by NoCopyrightSounds / Free Download/Stream: https://ncs.io/theraven
  - Song: VØJ & ATSMXN - Blade Fury [NCS Release] / Music provided by NoCopyrightSounds / Free Download/Stream: https://ncs.io/bladefury
  - Song: Emin Nilsen & Kamran747 - BANDIDO FUNK [NCS Release] / Music provided by NoCopyrightSounds / Free Download/Stream: https://ncs.io/bandidofunk
  - Song: HXDES, DYNAMIS - Kapoeira Phonk [NCS Release] / Music provided by NoCopyrightSounds / Free Download/Stream: https://ncs.io/kapoeiraphonk

**How the cue was made (cut and gain only, within "cutting it to fit"):**
- Body: source 20.321 s to 49.859 s = exactly 16 bars. The track's main drop (44.321 s) lands on 24.000 s = frame 576.
- Tail: the pickup beat, source 19.859 s to 20.321 s, joined with a 10 ms crossfade. The cue therefore ends on exactly the sample before its own start, and the 719 to 0 Shorts loop is sample-continuous (verified). The one musical edit sits at 29.538 s (frame 709, under the white-out dissolve).
- Gain -10 dB (the original is mastered at -3.7 LUFS / +1.7 dBTP). No fades.
- Result `public/music/montagem_toma_cue.wav`: 30.000 s, -13.6 LUFS, -7.2 dBTP.
- Bar phase verified with `studio/tools/music/kick_phase.py`: the kicks on bars 0 / 89 / 177 / 399 / 443 / 487 / 532 / 665 sit within 25 ms of the grid. The other bars carry syncopated funk kicks, so the grid is correct.
- Beat map: `src/films/gojo-sukuna/beatmap.json` (130 BPM, a bar every 1.846 s, about 44.3 frames).

**Other sources checked:**
- Pixabay Music (https://pixabay.com/music/search/phonk/): the Pixabay Content License allows commercial use and editing without attribution. The phonk results are mostly single-uploader library tracks (for example Sub_Clair, The_Mountain). NCS was preferred on provenance (a curated label release with named artists), stream counts and a clear creator policy. The tracks were NOT compared by ear.
- YouTube Audio Library: needs the channel owner's YouTube Studio sign-in, so it was not searched. The director can check it.

**Selection basis (honest):** chosen on objective data (energy curve, drop position, tempo, key, style tags, stream counts) because no perceptual audio review is available: Gemini audio is broken and Claude cannot hear. The director should listen to confirm.

## Director's preferred track: KIL KROOK, "revolt (slowed)" (checked 2026-12-13)
- Official upload by the artist channel: https://www.youtube.com/watch?v=OIO5s7bFqc0 ("KIL KROOK - revolt (slowed)", 153 s, about 101K views). It is also on Spotify (https://sptfy.bio/kil) and Apple Music (https://music.apple.com/us/artist/kil-krook/1617147755).
- **Licence status: no public licence for use in third-party videos was found.** The video description, the web search and the NCS/Pixabay catalogues show none. It is a normal commercial release, so all rights are reserved by the artist and distributor.
- **YouTube Shorts library:** commercial releases are usually selectable in the Shorts editor. Fan edits using it exist on YouTube (Dexter, Suits and FNAF edits). That availability can only be confirmed in the YouTube app by the channel owner. Using it through the Shorts library is YouTube's licence, not ours, and it applies only inside YouTube.
- **Audio for sync analysis:** ripping it from YouTube or Spotify is NOT authorised, so it was not done. Authorised routes: the director buys the track (for example iTunes / Apple Music purchase, Bandcamp if listed) and places the file in `D:/studio/assets/music/kilkrook/`, for private sync analysis only. Or the artist grants written permission (the artist's Discord is linked in the official description).
- **Plan when the file is supplied:**
  1. Rebuild the beat map with `studio/tools/music/` (BPM, downbeats, strongest 30 s window, the climax at 24 s).
  2. Re-time the shots.
  3. Export (a) a sync preview with the song, for private review only, and (b) a publishing version with animation + SFX and no music, so the director adds the official song in the YouTube Shorts editor at the same offset.
- **Fallback if it cannot be used:** keep NCS "Montagem Toma", or the closer slowed-dark candidates already downloaded: The Raven (119 BPM, D minor), Blade Fury (120 BPM, F minor).
