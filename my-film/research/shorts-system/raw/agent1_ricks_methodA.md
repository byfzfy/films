# Agent 1 - Rick's Clip (@RicksClips3000) - Method A (manual forensic protocol)

Collected/analysed 2026-12-19. Tools: ffprobe/ffmpeg (scene select, ebur128), PIL/numpy, librosa, faster-whisper small.en (local ASR), yt-dlp metadata. Work files: `D:/studio/research/agents/a1/` (contact sheets `*/hook.png`, `*/body.png`, `*/tail.png`, `audio.json` with word timestamps, `tools/*.py`).
Labels: **OBSERVED** = seen/measured (file+time cited), **INFERRED** = my guess (reason given). Channel: 249K subs at 2026-12-19 (task brief). The /reverse-video skill does not exist; rea-video CLI not used (Agent 2).

## 0. Corpus
Analysed (7 of 10, local files `D:/studio/research/videos/ricks/`):
| id | date | views (selection.json, 2026-12-19) | len | file facts |
|---|---|---|---|---|
| fRiuArwaa5E The Spike Effect | 2026-12-07 | 1,878,847 | 60.2 s | AV1 608x1080 30fps |
| R-mWVMM-LAs Samurai Flying Thunder | 11-17 | 1,901,905 | 59.1 | same |
| 7dGWuCeZ8Ic Prisoner/Bank tunnel | 11-20 | 1,351,387 | 55.3 | same |
| NpRAk-5VKlo Astronauts can't flush | 11-22 | 1,258,200 | 61.2 | H.264 **360x640** 30fps (low-res download; fine detail unreliable) |
| 7xS87iActkU Perfect Railroads | 11-01 | 35,147,749 | 65.2 | AV1 608x1080 |
| 0m6G8pDtzNs Job Nobody Wants in Japan | 10-22 | 19,683,037 | 60.5 | AV1 608x1080 |
| PL-Yro2meY4 Brain's Secret Idea Zone | 10-11 | 16,994,757 | 39.1 | AV1 608x1080 |

**Gap (not downloaded, YouTube 403; metadata only):** uvpU0esVoKc "The Strangest Tree of World War I" (2026-12-06, 510,896 v, 67 s); VS1Z_Q-Klt8 "The Ancient Jar That Warned an Empire" (2026-10-19, 36,685,618 v, 65 s - the channel's top video); Mz72MuPgnGY "Why Sailors Carried Storm Oil" (2026-10-30, 18,074,069 v, 65 s). Nothing about their visuals/audio is claimed.
Note: downloaded masters are 608x1080 (downscaled by YouTube format), so true upload is probably 1080x1920 (INFERRED, standard Shorts).

## 1. Technical facts (OBSERVED, ffprobe/ebur128)
- All 30 fps constant. Integrated loudness **-14.0 to -14.1 LUFS** in 6 of 7 (-15.6 on the 39 s brain video); true peak -1.3 to -2.9 dBFS; LRA 1.5-3.5 LU (very flat dynamics). So master is ~-14 LUFS / peak about -1.5 dBTP.
- Durations 55-65 s (39 s outlier). Speech starts at 0.00 s in every video (ASR first word = 0.0).
- Scene-cut detector (ffmpeg scene>0.12): only 2-12 hard cuts per video (e.g. bank video: 1 at 32.5 s; railroad: 0.03, 3.7, 44.0, 57.7, 64.2). Most "shots" are one continuous moving virtual camera, or transitions are whip/zoom blends that don't register as cuts. Cut rate therefore is NOT the retention mechanism; **a visual change every ~1.5-2.5 s via camera move/scene swap is** (contact sheets at 1 frame/2 s show a different framing/location in nearly every cell).

## 2. Animation style / frame rate / rendering
- **OBSERVED: hybrid 2D-in-3D.** Characters are flat 2D cut-out cartoons (big circular white head, thick near-black outline `#050010`, one flat-colour torso "pill" with 1-2 simple details, thin black noodle limbs, hair/hat as flat shapes) placed inside a **fully 3D, physically lit, game-engine-looking world** (see `20261207_fRiuArwaa5E/hook.png`: cars, city, road, signage; `20261101_7xS87iActkU/body.png`: canyon, bridge, locomotive, rails with real depth of field).
- Characters get tinted/shaded by scene lighting (head sampled `#c4c1c5`-`#d1ced4` inside car interior in h3.png, near white in sun) -> INFERRED they are textured planes/cards in the 3D scene receiving light/tonemapping, not a post overlay. They also yaw/tilt in perspective (billboard-like tilt toward camera; seen in railroad hook frames).
- Environment variants: realistic-PBR (spike, railroad, samurai, space, bank) and a **stylised ink-outlined/toon-shaded** look in the Japan office video (outlined furniture, flat colour walls) and the brain video (dark painterly, vignette, cone-light). So the channel keeps one character language and swaps world style per topic.
- **Frame rate of motion (OBSERVED, `tools/mot.py`, 300 frames each):** frame-to-frame difference never ~0 (0 duplicated frames in 3 of 4 clips; 2 in the 4th) -> motion is on **ones (true 30 fps)**, not on-twos. Constant camera motion, median diff 6.7-8.6 grey levels vs 2.9 in the quieter brain video.
- Engine guess (INFERRED, moderate confidence): Unreal Engine / game-engine real-time render (look: bloom, god-rays, soft SSAO, DoF, motion blur, volumetric fire/smoke, nuke-mushroom VFX) with 2D characters animated in a 2D tool (Spine-like or After Effects puppet) and composited. Could also be Blender Eevee/Cycles; the water, crowd cars and long smooth camera flythroughs at 30 fps favour a real-time engine, but I have no hard evidence (no UI, no metadata). Treat as unknown.
- Characters mostly not animated limb-by-limb: poses are held with secondary motion (head bob, squash, arm swing). Faces swap between a small set of expressions (neutral smirk, wide eyes with sweat drop, angry teeth-grit, grin, closed-eye smile, sunglasses, purple "rage" tint with steam). OBSERVED in sheets.

## 3. Character modelling, rigging, faces, lip-sync
- OBSERVED: recurring "everyman" template; role is communicated by **costume only** (striped cap = rookie engineer, bowler = boss, uniform = guard/cop, orange jumpsuit = prisoner, kimono/armour = samurai) and a body colour. Same head/limbs for everyone.
- Faces: eyes = outlined circles or dots, brows = single thick strokes, mouth = line/grin/teeth grid. Emotion is brow + eye shape + sweat drop; no phoneme mouth shapes seen. **No lip-sync detected** - characters do not talk; the off-screen narrator tells the story and characters only pose/react (INFERRED from no mouth-open cycling in sheets; dialogue appears as narrator quoting, e.g. "You're wrecking my railroad!").
- Rig (INFERRED): 2D puppet with detachable head and noodle arms/legs; no skeletal 3D rigging needed.

## 4. Body movement and physics
- OBSERVED: walking/standing poses with spindly legs, jump/squash on reaction (spike video guard hopping), characters sit on props. Physical events (car crashes, explosion, train derailing, spray freezing into ice crystals, vault door, falling balls) are **3D-simulated/engine VFX with real physics**, while characters react with simple poses. Crowds (samurai camp, queue of cars) are many copies of the same card.

## 5. Camera and cinematography
- OBSERVED: the camera is the main animator. Patterns in hook frames: (a) opening already in motion - dolly/orbit around subject, (b) macro low-angle (rails, steering wheel, car interior POV), (c) top-down/aerial flyover to establish geography (parking lot, canyon, city), (d) tilt/whip/zoom into a prop for explanation inserts (spool, jar, phone UI, calendar page), (e) wide/rule-of-thirds on two characters for dialogue beats, (f) very close face for emotion beats.
- Framing keeps the subject in the upper-middle; the lower ~25-30 % is left for captions (caption centre at ~70 % of height, see h3.png).
- Camera speed is high and continuous (see motion diff); no static shots longer than ~2-3 s in the sheets except the quiet brain/office videos (3-4 s holds).
- Explanatory "insert" shots: diegetic UI/props (phone with Inbox (0), wall calendar "NOV FRI 11", countdown sign "DAYS SINCE LAST CRASH", map/GPS app, cork board with red string, depth gauge "AWAKE/LIGHT SLEEP/DEEP SLEEP", X-ray "Currency" screening). Used instead of on-screen text overlays.

## 6. Environment, lighting, materials
- OBSERVED: dense, props-rich sets with recognisable story-specific signage (highway sign "Fifth St Downtown", billboard "See you zoom!", "CANYON SH..." train car, "LASTSTAR" spaceship, "LANE 2 STAFF SCREENING"). Every video has one signature set-piece (car spike wheel, canyon railroad bridge, vault door, spaceship toilet, nuclear-style mushroom).
- Lighting: strong key from sun or practicals, rim light on characters absent (characters flat), coloured ambient (orange canyon vs deep blue office night). Time-of-day change used as a narrative beat (office goes from green-yellow day to blue dusk to show time passing). Heavy bloom/lens flare on metal glints (steering spike sparkle).
- Materials: PBR glossy cars, gravel rail bed, glass towers with reflections; but also painterly/low-poly backdrops (canyon walls with stripey texture, polygonal orange rock). INFERRED: mix of kit-bash/Marketplace-style assets and a few custom hero props.

## 7. VFX / particles
- OBSERVED: explosions (volumetric fireball and mushroom cloud used as the ending "payoff" in 2 of 7 videos: railroad tail.png, samurai tail.png), smoke trails, sparks (sword snap, rail glints), ice crystals/spray particles (space), car debris/yellow shatter pieces, speed blur on moving subjects, white flash frame on hit, god-rays. All fit one visual rule: **one big physical payoff near the end**.

## 8. Transitions and editing
- Hard cuts are rare (see sec.1). Transitions are camera-driven: fast whip/zoom into/out of objects (frame-diff spikes of 20-33 grey levels at e.g. fRiuArwaa5E ~00:00:00.6-00:00:00.7 and in `0m6G8pDtzNs` 25.2 s), morphing through props, and cross-dissolved double exposures (samurai video ~8 s shows two ghosted characters mid-blend).
- Cut cadence (INFERRED from 2-s sheets): a new composition every ~1.5-3 s; ~25-35 distinct setups per 60-s video. Captions are the constant visual rhythm: **1-3 words per caption, ~3.4-4 words/s** (see audio).

## 9. Captions (OBSERVED, h3.png and sheets)
- Bold heavy sans (looks like Montserrat/Arial-Black style), white `#fffaf9`~`#ffffff` fill, black stroke ~4-5 px at 1080 w (~0.5 % of height), slight drop shadow, **lowercase / sentence case**, 1-3 words, no background box, **no keyword colour highlight** seen, centred at ~70 % of frame height, text cap-height ~3.5-4 % of height, always readable on busy 3D scenes. Captions follow narration word by word.
- Our channel rules (yellow keyword) differ; this style is white-only.

## 10. Sound design, music, voice (OBSERVED via ASR + audio analysis)
- Voice: single male narrator, English, **very fast and dense: 201-237 words/min** (words per file: 145-225; 7 files), median inter-word gap ~0 s, max gap 0.3-0.64 s; 2-8 pauses over 0.3 s per video -> effectively continuous speech from 0.00 s to the last 0.1-0.5 s of the file (last word ends 38.6/39.1, 60.2/60.5, 64.9/65.2, 58.8/59.1, 55.2/55.3, 60.8/61.2, 59.9/60.2). The delivery sounds like a modern neural TTS or an actor with heavy compression; I cannot tell which (no data). Light inflection on turns ("You see,", "But why?", questions), no emotional acting.
- Music: a continuous low-level instrumental bed exists (RMS in gaps between words is ~40-55 % of speech RMS, e.g. 0.058 vs 0.111 in brain video); librosa tempo estimates (99-129 BPM) are unreliable under speech and I do not claim a BPM or genre. Not phonk. Mood follows story (tension builds before explosion). Sound effects seen/heard in structure: impacts and whooshes at camera whips, explosion at payoffs (INFERRED; I did not isolate SFX tracks).
- Mix: -14 LUFS integrated, voice dominant, no loudness swings (LRA 1.5-3.5 LU).

## 11. Storytelling and script structure (transcripts from ASR, small.en; minor ASR errors possible e.g. "co -workers")
All 7 share this skeleton (OBSERVED in transcripts):
1. **Cold-open paradox sentence (0-3 s)** stating the finished surprising claim, past tense or conditional: "He saw gaps into a railroad every 39 feet." / "If you flush the toilet on a spaceship, you'll never make it back to Earth." / "It's impossible to get fired in Japan, but companies found something way worse." / "He dug a tunnel under his prison cell, yet it didn't lead out to freedom." / "He rolled the bomb into the enemy camp, but made sure it wouldn't go off." / "If you fall asleep holding two steel balls, you might wake up a genius." (Spike video: "Every car had a spike steering wheel, so people die...")
2. **"You see," pivot** within ~3-6 s: explains the setup in one sentence (present in all 6 transcribed non-spike videos).
3. 2nd-person or named single protagonist, short sentences, simple concrete nouns, one escalating conflict, quoted dialogue lines.
4. A **reversal** around 70-85 % ("Then summer comes, and something weird happens", "Then nothing happens", "Then, one Monday, you walk in, and he's gone").
5. Explanation of the real mechanism ("Well, it's called flying thunder...", "a spaceship toilet doesn't have pipes...", "Japanese law makes it almost impossible to fire someone...").
6. **Last sentence is a punchline image, ends abruptly on a payoff verb** ("...right as a train rolls onto it." / "...it finally reaches the powder." / "...nobody can do nothing forever.") with the visual explosion/impact on the final word. ~200-225 words per 60 s.
- Topics: historical/science curiosities framed as little stories; titles "Why X..." (n=8, median 10.1 M views), "The..." (n=12, 9.5 M), "How..." (n=4, 7.0 M), computed from RicksClips3000.json since 2026-10-01.

## 12. First 1-3 seconds: hook and retention
- OBSERVED: video starts mid-action, no title card, no logo; narrator speaks at frame 0; first caption word appears on frame 0 (hook sheet: "he sawed / gaps / railroad..." at 0.0-1.5 s); camera already moving; protagonist's face visible within 1 s. Visuals show the oddity the sentence describes (cutting gaps into rails, a car with a steering spike).
- Retention techniques (INFERRED from structure, no retention data available): (a) paradox first sentence = open loop closed only at the last line, (b) visual change every ~2 s, (c) word-by-word captions keep eyes on text, (d) dense narration with no breathing room, (e) running mystery re-set at the 40-50 % mark ("But why?"/"Then... something weird happens"), (f) explosion/impact payoff on the final word.
- Loop check (tail.png vs hook.png): final frames end on the payoff shot (explosion, crash, characters watching) - **no visual loop back to the first frame**. The last line is closed, not a loop. In the Spike video the last frames show the "Days since last crash: 30" board with car driving away; opening is a different shot. Verdict: **not looped** (OBSERVED). Hard end at 55-65 s, last word ~0.1-0.5 s before file end -> good for replay-by-autoplay, which is how Shorts behave anyway (INFERRED).

## 13. Titles, description, tags, hashtags, thumbnails
- OBSERVED (yt-dlp, 2026-12-19, 5 videos queried): **description = title only; no hashtags, no tags** (tags list empty). Title style: 3-8 words, title case, curiosity gap with an "implied incident" ("The Spike Effect", "Why Perfect Railroads Don't Work", "The Job Nobody Wants in Japan"). No emojis in explainer era; emojis ("💀😭🤣") used on July gag clips.
- Likes/views (yt-dlp like_count / selection views, same date): Spike 24,928/1,878,847 = 1.3 %; Railroads 619,419/35,147,749 = 1.8 %; Ancient Jar 951,805/36,685,618 = 2.6 %; Brain 441,379/16,994,757 = 2.6 %; comments 649-2,900. (Shorts have no custom thumbnail influence, no data.)

## 14. Upload cadence and performance (RicksClips3000.json, 60 Shorts, collected 2026-12-19)
- Two eras (OBSERVED): **Jul 2026: 25 micro-clips of 6-31 s (gag/skit style, emoji titles)**, median 184,294 views, max 4.59 M ("The Wishing Well"). Then silence (gaps of 19 and 67 days) and a pivot on **2026-10-07 to 35 narrated explainers, median 60 s** (range 31-78), median **8.12 M views**, mean 9.69 M, max 36.7 M. Total channel views in dataset 355.6 M; top 5 = 35.6 %.
- Cadence since Oct 7: Oct 23 uploads, Nov 10, Dec 2. Roughly daily to every 2-3 days in Oct, every 2-3 days in Nov, then a **14-day gap (Nov 22 -> Dec 6)** and two uploads in December. Weekday spread is flat (Sun 12, Thu 10, Fri 9, Sat 9, Wed 9, Mon 7, Tue 4 across all 60). 
- Views by month (median): Oct 9.8 M (n=23), Nov 9.9 M (n=10), Dec 1.2 M (n=2, too young). Last 5 Nov videos (1.3-1.9 M) are also well below the Oct/early-Nov run of 6-35 M; **cause unknown** - could be age of video, topic fatigue, reduced cadence or algorithm shift (INFERRED, not provable here). Length does not separate performance (>=54 s median 8.12 M vs <54 s 8.38 M).

## 15. Top 10 reproducible techniques (parameters at 30 fps)
1. **Frame-0 hook:** narration and first caption on frame 0; no intro, no title card; first sentence <= 14 words, states a paradox (budget 200-225 words per 60 s = 3.4-3.75 words/s).
2. **Open-loop skeleton:** 0-3 s paradox -> "You see," pivot by ~6 s (~frame 180) -> escalation -> reversal at 70-85 % (frames ~1260-1530) -> mechanism explanation -> punchline last word on payoff visual. 1740-1800 frames total.
3. **2D character cut-outs in a lit 3D world:** one head template (white circle ~ 0.18 of frame width, outline `#050010` 5-6 px at 1080 w, flat body colour pill, black noodle limbs). Costumes encode role. Characters tinted by scene light.
4. **Camera as animator:** every shot has camera motion; change composition every 45-75 frames (1.5-2.5 s); ~28-35 setups per Short; hard cuts <= 12, rest are whip/zoom/dolly transitions of 4-8 frames.
5. **Motion on ones at 30 fps**, continuous (no duplicated frames); keep subject upper-middle, captions in the lower third at ~70 % height.
6. **Captions:** 1-3 words, bold heavy sans, `#ffffff` fill, `#000000` stroke ~5 px at 1080 w (+soft shadow), lowercase, centre x, y ~ 0.70 H, appear on the word start frame (±2 frames), no box. (We may add our yellow `#ffe14a` keyword per studio rules.)
7. **Diegetic info inserts:** show facts through props/UI shown in-world (calendar, counter board, phone UI, gauge, cork board) for 30-60 frames instead of text slides.
8. **One signature physical payoff** at the end (explosion, crash, derail, vault); VFX = volumetric fire/smoke + 2-3 frame white flash + camera shake; land it on the last word.
9. **Audio:** single fast narrator 200-225 wpm, near-zero pauses (<= 8 pauses >0.3 s), low steady music bed (level not measured separately; RMS between words is about half of RMS during words), impact/whoosh on camera whips, master **-14 LUFS, true peak <= -1.5 dBTP, LRA <= 3.5 LU**.
10. **Packaging:** 3-8 word curiosity-gap title, empty/identical description, no hashtags (channel evidence only - not proven optimal); batch a series, upload daily, avoid 14-day gaps.

## 16. Gaps and uncertainty
- 3 of 10 videos missing (listed in sec.0), including the channel's #1 (36.7 M) - biggest blind spot.
- Downloads are 608x1080 or 360x640: no fine texture/outline-width/caption-font identification, no engine metadata. Rendering engine unknown.
- No retention graphs, no impressions, no CTR; every retention claim is INFERRED from structure.
- ASR (small.en) may mis-hear names; no music/SFX stem separation done; BPM/genre not measured reliably under speech.
- Voice identity (TTS vs human) unknown. Rights status of their music/assets unknown.
- Scene-cut counts rely on threshold 0.12; camera-whip transitions likely under-counted. Shot counts per video were estimated from 2-s sampling, not frame-exact.
- Views decline in Nov/Dec cannot be attributed to a cause.

## 17. What we can build in Blender / Three.js / Remotion
- **Blender (Eevee Next, RTX 5060 8 GB):** build 8-12 reusable stylised sets with PBR props (kit-bash, original), bake lighting where possible; render beauty passes at 1080x1920 for hero shots; export GLB for real-time reuse. 2D character head/torso/limb pieces drawn as vector planes (SVG-to-mesh or textured quads) with outline shader (inverted-hull or Freestyle) for the 3D-world-with-2D-actors look.
- **Three.js / R3F (@remotion/three):** best match for the channel's core trick: textured planes (our SkinFigure-style 2D cut-outs) inside a lit 3D scene with deterministic camera dolly/orbit curves driven by `useCurrentFrame()`; god-rays, bloom, DoF via postprocessing; Rapier for crash/derail/falling-ball physics (fixed timestep from frame number); GPU particles for explosion/smoke. Character planes should use MeshStandardMaterial with alpha-tested outline textures so scene light tints them.
- **Remotion:** word-timed captions from ASR (faster-whisper small.en -> frame numbers), whip transitions (4-8 frames), SFX layer on camera-whip frames, loudness normalise to -14 LUFS in FFmpeg after render; keep `--concurrency=2`; 3D scenes are the cost driver, so pre-render hero set-pieces in Blender and composite when needed.
- Pipeline recipe: script template (sec.11) -> Kokoro TTS 200-215 wpm -> ASR word timings -> shot list at 45-75 frame cadence -> scene library + camera presets -> captions + SFX -> -14 LUFS master.
- Do not copy their characters, scripts or props; learn the structure only.
