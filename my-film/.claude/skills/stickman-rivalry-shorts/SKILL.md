---
name: stickman-rivalry-shorts
description: "Use as a recipe collection for battle Shorts with stick figures (style stick / Stickman): talking rivals with counters, lanes, obstacle courses, voices per trait and speaker-coloured captions, learned from the director's reference Shorts and our older films. Stickman is a selectable style again since 2026-12-23; the look, the engine and the endings of new films come from stickman-production and stickman-trait-battles, the flat code kit here only remakes old films."
---

> **Stickman is a selectable style again** (director, 2026-12-23), now as cinematic 3D figures. Start with `stickman-production`. From this page use the formats, voices and beats. Replaced for new films: section 3 (flat kit in `src/films/discipline/`), the near-black Shadow with a violet outline (another channel's figure looks like that; ours is a dark violet figure with a hood) and every ending with a question. For films with style `stick` that wish of the director stands above older lines that say stick figures are not used any more.

# Stickman rivalry Shorts

Read `REFERENCES.md` first for what the director liked in the 4 reference videos. **Learn the format, never copy their characters, scenes, text or audio.** Everything is drawn in code (Remotion SVG). No AI video, no downloads (CLAUDE.md).

## 1. Pick a format (all 1080x1920; 30 fps by default, 60 fps if the brief asks)
| Format | Length | Score shown | Voice | Ending |
|---|---|---|---|---|
| **A. Talking rivals** (rep battle, race, eating contest, exam) | 45-60 s | counters over heads, pop on each rep | yes: 8-14 short in-character lines | twist rival appears and acts |
| **B. Lanes: "X with HATERS / at 3 AM..."** | 35-50 s | each lane's own tower, bar or pile | none or 1-2 lines; music carries it | the last one still working; stop there, no question |
| **C. Obstacle course / climb** (Discipline Adapts is this) | 15-60 s | meter or step numbers + floating label | optional 4-8 lines | the adapter finishes, the brute-forcer fails |

## 2. Cast (colour = identity; keep it the same in every film)
| Trait | Colour | Prop / tell | Voice role (make-cast.py) | Personality in lines |
|---|---|---|---|---|
| Discipline | icy blue `#8fe3ff` | headband | `discipline` am_michael 0.94 | calm, 2-4 words, never boasts |
| Ego | gold `#ffcf3f` | crown, plays to the crowd | `ego` am_puck 1.06 | cocky, then panics |
| Anger | red `#ff4a3d` | steam, red aura that grows | `anger` am_fenrir 0.98 | clipped shouting |
| Talent | purple `#b07cff` | hands behind head | `talent` bm_fable 1.02 | bored, effortless |
| Lust | pink `#ff6fb5` | heart eyes, floating heart | `lust` af_bella 1.0 | dreamy |
| Shadow / hidden rival | dark violet `#4b3f86` | hood, stands where the light ends | `shadow` am_onyx 0.8 | slow, 3-4 words |
| Motivation / Obsession (lanes) | yellow / violet | | narrator or none | |
Hero = Discipline unless the story says otherwise. Glow is the event: brighten the speaker's glow, drain a loser's colour toward white as they fade (Ref 1).

## 3. Old flat code kit (`src/films/discipline/`, only for remaking old films)
- `rig.tsx`: `Stickman` with two-bone IK legs and arms (bent knees, planted feet), gradient head, ink outline, per-character glow, faces (brows, eyes incl. heart/x/focus, mouths), props (crown, headband). `CHARS` holds the colours.
- `course.ts`: every obstacle is a **pure function of the frame** (swing angle, board tilt, drum rotation), and the beat grid (`beat(n)`, `bar(k)`). Story timing then becomes exact.
- `actors.ts`: per-character segment lists: `idle`, `run`, `jump`, `tumble`, `inNet`, `custom`. Landing recoil and stomps are built in.
- `timeline.ts`: shots (camera a to b, follow), meter, status board, captions, hits (shake, speed lines), SFX.
- `DisciplineShort.tsx`: arena background (stands, jumbotron, sweeping spotlights), HUD (live scoreboard + meter), captions, freeze stamp, end text.
- QC: `node scripts/qc-stills.mjs <id> out/<name>-qc 0.4 <frames...>` then `python -X utf8 scripts/qc-sheet.py sheet.png f*.png`. For a collision check, bundle a small script with esbuild (example in the Discipline session: bob versus body distance per frame).
- Rep counters (format A): spring pop on each change, as in `Meter`. A tick SFX on each rep, on the beat.
- Lanes (format B): render N copies of a lane component, each `translateY(i * laneH)`, with its own label and colour. Same event times in every lane, different reaction function.

## 4. Voices (format A needs them)
1. Write lines in `src/films/<name>/cast.json` (`prefix`, optional `roles` override, `lines: [{id, role, text}]`). 1-3 s each, 8 words max, numbers spelled out, **no profanity** (Ref 1 had one; we don't).
2. `tools/piper/venv/Scripts/python scripts/make-cast.py src/films/<name>/cast.json` → `out/speech/<prefix>-<id>.wav`
3. `bash scripts/speech-post.sh`, then copy `out/speech-tmp/<prefix>-*.wav` to `public/voice/`.
4. Verify every line: `D:/studio/venvs/audio/Scripts/python -I studio/tools/speech_check.py --batch check.json --dir out/speech-tmp`. Rewrite any line with WER > 0.1 (tested: "Okay. Again." was heard as "Okayed again", so it became "Fine. Again.").
5. Density like Ref 1: about 1.5 words a second overall, with gaps of 1-2 s so the phonk breathes. Place a line 4-12 frames after its caption appears. Duck the music 6-8 dB under the voice.

## 5. Captions
- Bangers, cream with a thick ink stroke. **Speaker-coloured** (ego gold/orange, discipline ice, anger red, shadow violet, narrator cream with a yellow keyword). 1-3 words per pop for narration, or the whole short line for dialogue (max 8 words).
- Keep out of the bottom 22% and the right 12%. Top band (y ~260) when the HUD is top-left, or bottom-centre above y 1480 when there is no HUD.

## 6. Story beats (60 s)
Hook 0-3 s (the most extreme moment, or a freeze with a big stat) → everyone starts (3-8 s) → the hero fails once, learns (8-22 s) → rivals fail by their trait, one by one, each on a beat (22-34 s) → the drop at 33-40 s: the leader shows off and the twist hits → the hero's payoff in one wide shot (46-56 s) → one reaction, then stop. No board, no question; a question goes into the pinned comment.

## 7. Music and delivery
Only a song the director uploaded for this film (`stickman-music`), otherwise no music. `node scripts/yt-export.mjs out/<name>.mp4 --fps 60` (or 30). Then the five deliverables (CLAUDE.md §15).
