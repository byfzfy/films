# Rick's Clip (@RicksClips3000) analysis (collected 2026-12-19)
249K subscribers (yt-dlp). Method A = manual protocol (agent 1); Method B = rea-video (agent 2). 7 of 10 selected videos decoded; the three not downloaded (HTTP 403) are `uvpU0esVoKc`, `VS1Z_Q-Klt8` (the channel's #1, 36.7M views) and `Mz72MuPgnGY` (metadata + heatmap only). Files are 608x1080 (one 360x640) so fine texture and font identification are not possible.

## Where the two methods agree
- O: 60 s narrated explainers; speech starts at 0.00 s at ~200-237 wpm with near-zero pauses; masters measure ~-14.0 LUFS (that is also what YouTube's normalisation would produce, so it is not proof of intent).
- O: flat 2D doodle/cut-out characters (white circle head, near-black outline) in a camera-moving 3D-style scene; motion on ones; no lip-sync, characters only pose.
- O: script skeleton: paradox in the first sentence -> escalation with numbers -> reveal in the last 15-20 s -> punchline/payoff; no CTA; no seamless loops.
- O: channel pivot on 2026-10-07 from 6-31 s gag clips (median 184K) to ~60 s explainers (35 videos, median 8.12M, 15 above 10M, max 36.7M). Descriptions equal the title; no hashtags/tags. The last 5 (Nov-Dec) got only 1.3-1.9M after a 14-day gap; cause unknown (age, topic, cadence, algorithm are all confounded).
## Where they disagree (unresolved, do not rely on either)
- **Music bed:** agent 1 observed a low music bed under the speech (RMS between words ~half of RMS in words) and "impact/whoosh on camera whips"; agent 2's stem separation found **no music bed** and only quiet caption-pop dings. BPM: no data.
- **Render engine:** agent 1 guesses a real-time engine (Unreal-style, moderate); agent 2 splits roughly 45% AI image-to-video backgrounds / 35% engine render / 20% other (an estimate). rea-video itself called everything "3D 98-100%" and one video "live action 86%": discard those labels.
- **Cut cadence:** agent 1 counts 2-12 hard cuts but a new composition every ~1.5-3 s (camera moves); agent 2 reports its own camera/transition detections. Treat 45-75 frames per composition as the working target.

## What was measured about the tools
rea-video decompose 186-450 s per video, 3.1-3.5 GB peak RAM, no GPU; useful parts: stems, ASR, captions, camera, transitions. Its production-method verdicts are unreliable.

---
# Appendix A: Agent 1 report (method A, verbatim)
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


---
# Appendix B: Agent 2 report (rea-video, verbatim)
# Agent 2 - Rick's Clip (@RicksClips3000) reverse-engineered with rea-video (METHOD B)

Collected 2026-12-19. Source files: `D:/studio/research/videos/ricks/*.mp4` (7 videos). Per-video rea-video output (VIDEO.md, report.html, breakdown.json, stems/, storyboard.jpg, asr, review_answers.json): `D:/studio/research/agents/a2/<video-id>/`. Extra metadata (yt-dlp, free): `D:/studio/research/agents/a2/meta/<id>.json`.

Labels: OBSERVED = seen/measured in a cited video or in yt-dlp data; INFERRED = my interpretation. Timestamps are seconds into the video.

## 0. Honest scope notes (read first)

- Videos analysed (7): `fRiuArwaa5E` The Spike Effect (2026-12-07, 60 s, 1.88M views), `R-mWVMM-LAs` Flying Thunder (2026-11-17, 59 s), `7dGWuCeZ8Ic` Prisoner/Bank (2026-11-20, 55 s), `NpRAk-5VKlo` Astronaut flush (2026-11-22, 61 s), `7xS87iActkU` Perfect Railroads (2026-11-01, 65 s, 35.1M views), `0m6G8pDtzNs` Job Nobody Wants in Japan (2026-10-22, 61 s, 19.7M), `PL-Yro2meY4` Idea Zone (2026-10-11, 39 s, 17.0M).
- GAP: 3 of the intended 10 are NOT downloaded (YouTube 403 in the earlier collection; I did not retry): `VS1Z_Q-Klt8` (#1 most popular, 36.7M), `Mz72MuPgnGY` (Storm Oil, 18.1M), `uvpU0esVoKc` (WWI tree, 0.51M). Their metadata (title, views, likes, heatmap) was fetched with yt-dlp, but no visual/audio analysis exists for them.
- The scripted parts of my workflow, which weaken the "VLM" evidence: (a) the survey cut rounds were answered by a script that accepted the tool's own cut detections (I viewed overview sheets but did not recount cuts); (b) the keyframe-round `look` answer was a fixed guess ("cg_3d") injected by script, not a per-shot judgement; (c) the review answers carry one channel-level label estimate per video, stamped on all shots; the per-shot text descriptions come from storyboard sheets, ASR and timeline and are least certain where a shot is a dissolve (shots with vague descriptions, e.g. fRiu #3, #9, #14-#16, #19-#20). Treat rea-video's merged "verdict" lines in report.html as NOT reliable (see section A). My own call is in section 2.
- No audio was listened to by a human or a model; everything about sound comes from stem separation, waveform heuristics and ASR text.
- Tool shot counts undercount scene changes (e.g. 7xS: tool says 15 shots; its overview sheet shows far more scene changes, mostly soft transitions). Do not use "cuts/min" below as true editing pace; use it as a lower bound.

## A. rea-video evaluation

Install state: venv `D:/studio/venvs/reavideo`, CLI `D:/studio/venvs/reavideo/Scripts/rea-video`. ffmpeg must be on PATH (`C:/Users/gabri/Downloads/new/ffmpeg/bin`). Set `PYTHONUTF8=1`.

Commands that worked (Git Bash):
```
rea-video --lang en survey <mp4> -o <out>            # repeat until status "done" (3 invocations: overview, zoom, keyframes)
rea-video --lang en decompose <mp4> -o <out> --ocr-lang en
rea-video --lang en asr --lang en <out>/stems/vocals.wav     # only needed before sherpa-onnx was installed
rea-video --lang en review <out>                     # writes review_tasks.json + review_answers.json template
rea-video --lang en apply-review <out> --by claude-agent2
```
One-time fix: `D:/studio/venvs/reavideo/Scripts/python -m pip install sherpa-onnx` (7 s) enabled local ASR + speaker diarization; first use downloaded the SenseVoice model (~160 MB) and a ~35 MB diarization model. After that `decompose` runs ASR automatically (the first video fRiuArwaa5E was decomposed before this, so its ASR is in `asr.json`, not in breakdown.json). Audio-separation ONNX models (UVR-MDX, ~214 MB cache total) were already present in `~/.cache/rea-video`.

Time (wall clock, one job at a time): survey 3 rounds ~1.5 min (20-35 s each). decompose: fRiu 450 s (60 s video), 7xS 419 s (65 s), 0m6G 424 s (60 s), PL 310 s (39 s), R-mWV 288 s, 7dGW 186 s, NpRA 206 s (incl. ASR). Roughly 3-7 s of compute per second of video, dominated by per-shot analysis and stem separation. ASR alone on a 60 s vocal stem: 52 s including the model download.
RAM: sampled `tasklist` on python.exe every 5 s (`ram_python.log`). Peak single python process ~3.1 GB in my log (3.45 GB seen in an earlier manual snapshot); machine-wide python total peaked at ~4.0 GB and includes other agents' python processes, so it over-states rea-video. ffmpeg child processes stayed under ~200 MB. Fits the 32 GB box with huge margin; the 8 GB GPU is not needed (CPU ONNX).

What it did well:
- Deterministic extraction that is genuinely useful and free: stem separation (vocals/music/effects), ASR with per-sentence prosody (speech rate, f0, loudness), OCR'd caption timeline (word-by-word subtitle in/out times, style: white text, black outline, hard in/out), SFX candidate list, measured per-shot camera trajectory (push_in / pull_out / pan), cut + transition typing (dissolve / zoom / whip / flash with durations), `video/*.md` token-cheap packs.
- The "agent as VLM" loop works mechanically (survey/review JSON files) and forces looking at every shot sheet.

What it did badly:
- Render-method classification is not trustworthy for this content. With no VLM the tool says "3D render 98-100%"; after my review it produced "live action or AI 86% + 3D 14%" and a "real material: live footage" claim for 7xS and even flipped a cartoon railroad shot to `live_action` (fusion rule keeps only the tool's top two classes unless the tool is weak). I disclose, not fix: do not carry "live footage" into analysis; there is none in the seven videos.
- Cut detection undercounts soft transitions and long dissolves (see section 0).
- Survey/review are expensive in agent tokens for little added information when the style is homogeneous.
- SFX detection looks like an artefact: "ding"/"pop" events are almost all time-matched to caption word pops, at -33 to -38 dB mean on the effects stem. I treat them as low-confidence candidates only.
- "TTS 64%" voice call is a waveform heuristic, not proof.

Worth using in our pipeline? Use only the deterministic parts: `stems` + `asr` (script, speech rate, pitch), the packaging/caption timeline, camera_traj and cut/transition timing. Skip survey/review/apply-review for stylised animation; it adds tokens, not truth. Our own pipeline equivalents: ffprobe/ffmpeg for loudness, scene cuts, Whisper-class ASR.

## B. What was measured per video (tool + my checks)

| id | dur | tool shots | camera_traj share (tool) | ASR words/min | voice f0 median | music stem | notes |
|---|---|---|---|---|---|---|---|
| PL-Yro2meY4 | 39 s | 8 | push_in 8/8 | ~223 | ~198 Hz | none detected (0.15 ratio, no BPM) | dark single-bulb room, gauge graphic |
| 0m6G8pDtzNs | 60.5 s | 21 | push_in 17, pull 3, pan 1 | ~220 | ~182 | none (0.17) | toon-outline office |
| 7xS87iActkU | 65.2 s | 15 | push 10, pull 3, static 1, pan 1 | ~202 | ~202 | none (0.05) | red canyon railway |
| R-mWVMM-LAs | 59 s | 12 | push 8, pan 3, pull 1 | ~216 | ~205 | none (0.05) | night samurai camp |
| 7dGWuCeZ8Ic | 55.3 s | 12 | push 8, pull 3, pan 1 | ~232 | ~209 | none (0.0) | prison/vault + cutaways |
| NpRAk-5VKlo | 61.2 s | 19 | push 11, pull 4, static 3, pan 1 | ~199 | ~204 | none (0.07) | space station, UI in-world (file is 360x640 H.264) |
| fRiuArwaa5E | 60.2 s | 23 | push 12, pull 5, pan 4, tilt 1, static 1 | ~224 (from asr.json) | ~190 | none (0.15) | taxi city |

OBSERVED loudness of the delivered files (ffmpeg ebur128, YouTube-delivered copies): integrated -14.0 to -14.1 LUFS in six, -15.6 in the oldest (PL); true peak -1.3 to -2.9 dBFS. This equals YouTube's normalisation target, so it tells nothing about the creator's master level.

## 1. Aspect-by-aspect findings

**Frame-by-frame animation style.** OBSERVED: characters are 2D doodle figures (round white head, thick black outline, dot eyes, noodle limbs, simple cel-shaded clothes), placed in a 3D-looking world. No smooth in-betweening is visible on faces; expressions switch between a few discrete states (grin, closed-eye smile, smirk, flat brows, sweat drop, wide eyes). Frame-rate of the character layer ("on 2s/3s") not measurable because the camera moves every frame. INFERRED: character layer is a layered puppet/sprite animation with expression swaps, not full frame-by-frame.

**Character modelling and rigging.** INFERRED: no 3D character rig; characters read as 2D sprites that are scaled/moved with the camera. OBSERVED in 7xS (35.2-35.7 s, 17 frames): the foreground conductor keeps a nearly fixed screen position and size while the 3D background parallaxes behind him, i.e. his layer is a screen-space overlay; in fRiu (15.4-15.9 s) the chief shrinks together with the taxi during a pull-back, i.e. that character is transformed with the scene camera. Both behaviours coexist.

**Faces and lip sync.** OBSERVED: no phoneme-level lip sync. In 7xS 35.2-35.7 s the mouth is a held grin while the word captions change. Acting = brows + eyelids + mouth swap. All speech is a single off-screen narrator.

**Body movement / physics.** OBSERVED: simple limb swings, crouch-and-saw (7xS 0-3 s), hands-on-wheel gags (fRiu 56-60 s). Props follow believable motion (rolling bomb in R-mWV, tumbleweed in 7xS). Cartoon physics is deliberate in payoffs: locomotive bends like a noodle and tumbles in 7xS 59.5-63 s.

**Camera / cinematography.** OBSERVED (tool-measured): 60-70% of shots are slow push-ins; pull-outs and pans fill the rest; nearly no static shots (static only on final tags in NpRAk). A 3D-like virtual camera orbits/dollies every shot. Framings: opening close-up of face or hero prop (PL 0-4 s, fRiu 0-1 s), then wide establishing, then medium/over-shoulder. Handheld shake used once per video as an accent (7xS 28.6-31.2 s, PL 10.6-23.9 s).

**Environments.** OBSERVED: a different dressed set per story (red-canyon railway, Japanese office, samurai night camp, prison+bank vault, space station, brick-and-neon city). Readable signage and props carry the story (days-since-last-crash counter in fRiu 32-39 s, FIRE button in 0m6G 0-3 s, NO GO / OFF COURSE screens in NpRAk). Cutaway cross-sections explain mechanisms (7dGW 12-18 s and 47-49 s; NpRAk 33-40 s). Environments are detailed but frequently soft in texture (asphalt in fRiu is blurry).

**Lighting / shadows / reflections.** OBSERVED: strong golden-hour or moonlit key with bloom and sun flare (fRiu 32 s scoreboard; R-mWV moon + fire pools), cool/warm split, vignette, volumetric haze. Characters receive contact shadows in several shots (7xS crouch on rail). Reflections: glossy cars, vault door.

**Materials / textures.** OBSERVED: stylised-realistic hard surfaces (brake discs, brass vault, bricks) vs flat doodle characters; the toon-outline look in 0m6G applies outlines to props too.

**Rendering technique - which engine?** UNRESOLVED. I assign (INFERRED, low confidence): ~45% AI image-to-video backgrounds built from stylised 3D-looking stills plus a composited 2D doodle layer; ~35% real-time engine or DCC render (Unreal/Unity/Blender-type) of asset-pack sets plus 2D sprites; ~20% other/mixed. Evidence FOR engine/stable render: fRiu 15.4-15.9 s taxi number reveals 22 -> 220 -> 2207 consistently during the pull-back; readable consistent signage; native 30 fps with no 24->30 pulldown in every shot (tool: dup_ratio 0); stable repeated props. Evidence FOR AI video: 7xS canyon-wall striation texture crawls (about 35 s and 60-62 s); locomotive and track deform like noodles; smoke plumes morph; soft low-resolution asphalt; some garbled sign strings found by OCR (fRiu 4.5 s). Things that would settle it and that I could not check: original uploads (not YouTube transcodes), behind-the-scenes info from the creator.

**VFX / particles.** OBSERVED: explosions/mushroom clouds (7xS 62-65 s, R-mWV 57-59 s with a 0.4 s white flash), ice-crystal glitter cloud (NpRAk 40-42 s), steam/smoke plumes, sparks on sword hit (R-mWV 33-35 s), tumbleweed, dust. Count-up flip counter (fRiu 32-39 s: digits 2, 5, 7, 12, 15, 20, 30).

**Transitions / editing.** OBSERVED: mix of hard cuts and soft transitions: dissolves 0.1-0.4 s (and a few 1.5-1.9 s), zoom-through, whip pan (NpRAk 17.7 s), slide (7dGW), flash (R-mWV). Tool cut rates 12-23 per minute (lower bound), mean shot 2.6-4.9 s; shot length varies, with one long "thesis" shot near the end (0m6G 10.9 s; 7xS 16.9 s tool shot).

**Sound design + music sync.** OBSERVED: voice present for 57-86% of duration; stem separation finds no clear music bed (music stem mean -31 to -34 dBFS vs voice -17 dBFS; tool BPM: no data). INFERRED: there is either no music or an extremely quiet bed; no beat-synced editing can be shown ("cuts_on_onset" is chance-level per tool). SFX: tool lists 18-30 per video, types ding/pop/click/whoosh, nearly all aligned to caption word pops; effects stem is very quiet; treat as light caption-pop sound design, low confidence. Compare with our phonk requirement: this channel does NOT use a beat-driven music edit.

**Voice-over delivery.** OBSERVED: one continuous narrator, starts at 0.0-0.2 s (no pre-roll), roughly 200-230 words per minute by ASR count, f0 median ~180-210 Hz, level stable, the rate rises slightly in lists and dips for the twist. Source: tool says TTS 64% / human 27% (waveform heuristic only, INFERRED; I could not listen). No character voices.

**Storytelling / script structure** (paraphrased; ASR is unproofread). Pattern in all seven: (1) first sentence states an absurd or paradoxical action or claim (hook), (2) "you see" explanation of context in 5-12 s, (3) a named protagonist (young engineer, rookie astronaut, prisoner) and a rule or rival, (4) 2-3 escalation beats with concrete numbers (39 feet, 30 days, 10,000 samurai), (5) mechanism reveal reframing the hook in the final 10-20 s, (6) ends on the punchline or payoff with no CTA and no outro. Second person address in 0m6G. Length 39-65 s, ~190-230 words.

**First 1-3 s hooks.** OBSERVED: narration starts at frame 0 over a close-up or the key prop; caption word 1 appears at 0.0-0.1 s; hook sentences (unproofread ASR, <15 words): "He dug a tunnel under his prison cell..." (7dGW), "He rolled the bomb into the enemy camp, but made sure it wouldn't go off" (R-mWV), "If you flush the toilet on a spaceship, ..." (NpRAk), "It's impossible to get fired in Japan, ..." (0m6G). Pattern: counter-intuitive statement + visual of the strange object within 1 s.

**Retention techniques.** OBSERVED: withheld explanation until the last third; rule of constant camera motion; word-by-word captions (1-2 words, bottom third, white with black outline, hard-in/hard-out, typically 0.1-0.6 s each); in-world number/UI props; a visual change every ~3 s. yt-dlp "most replayed" heatmap is rewatch density, not retention: all 10 videos show a monotone decay with the first 1-2 s at 1.0 and 0.3-0.5 by about 1.3 s and ~0 by mid-video, and no mid-video replay peaks (OBSERVED 2026-12-19). It therefore shows heavy replay of the opening, consistent with viewers swiping back or auto-loop, but does not show audience retention.

**Seamless loops.** OBSERVED: none. First and last frames of all 7 videos differ (checked side by side), and final captions do not visually match opening ones. Weak INFERRED verbal loop: several endings can run into the opening sentence ("...instead of the balls." then "If you fall asleep holding two steel balls" in PL), but the heatmap gives no end-of-video replay bump (value ~0 in the last bins, 0.1 in NpRAk and WWI-tree).

**Titles / descriptions / hashtags.** OBSERVED (yt-dlp, 10 sampled videos): description text equals the title; no hashtags in descriptions; no tags exposed. Titles are short (3-8 words), curiosity or "Why ..." framing: "Why Perfect Railroads Don't Work", "The Job Nobody Wants in Japan", "The Spike Effect", "Why Astronauts Can't Flush in Space". The July gag-era titles used emoji (skull, crying-laughing). Titles in the new format do not use emoji in the sampled list.

**Upload cadence and view patterns** (60 Shorts in `RicksClips3000.json`, collected 2026-12-19). OBSERVED: two eras. Era 1: 2026-07-02 to 2026-07-13 (+ 1 on 08-01): 25 videos, median duration 11 s, median 184,294 views, max 4.59M (The Wishing Well). Era 2 from 2026-10-07: 35 videos, median 60 s, median 8.12M views, 15 of 35 above 10M, 31 above 1M, max 36.7M. A 67-day gap preceded Oct 7 (and 19 days before it). Cadence in Oct-Nov: mostly one per day, sometimes two (4 days with 2 uploads), every 1-3 days. After 2026-11-22 there is a 14-day gap, then 12-06 and 12-07. Recent uploads (11-17 onward: 1.3-1.9M, 0.51M, 1.26M) are far below the Oct-mid Nov range (6-36M), but they are also younger (12-32 days); lifetime views/day of 11-17..11-22 videos (~47-60k) is below the 11-01..11-15 videos (150-730k), so a real slowdown is possible but not proven. Upload weekdays are spread evenly (no weekday pattern). Likes/views 1.2-3.4%.

## 2. One-call hypothesis for the production system (INFERRED)

Layered composite: (a) a background plate with an always-moving virtual camera, stylised-realistic game look with bloom; (b) a 2D doodle character layer with swapped expressions, keyed to follow the camera in some shots and fixed in screen space in others; (c) in-world UI/number props animated separately; (d) word-by-word caption layer; (e) continuous narration with sparse effects, no music bed; (f) editorial grammar: hook, rule, escalation, reveal.

## 3. Top 10 reproducible techniques (with parameters)

1. Narration from frame 0: first word at 0.0-0.2 s, no intro; hook sentence <=14 words containing an impossible action and a concrete object; show the object in the first frame.
2. Script skeleton 190-230 words for 55-65 s (about 3.3-3.8 words/s): hook, "you see" context by ~6-12 s, rule/rival, 2-3 numeric escalations, reveal in last 15-20 s, end on punchline with no CTA.
3. Camera never static: slow push-in on ~65%, pull-out ~15%, pans ~10%; 2-3 s average shot, one long 8-17 s "thesis" shot near the end; one handheld-shake accent per video.
4. Transitions: mostly hard cuts plus 0.1-0.4 s dissolves, occasional 1.5-2 s zoom-through, one whip pan, a 0.4 s white flash into the explosion payoff.
5. Captions: 1-2 words, bottom third (about 62-70% down the frame), white bold with thick black outline, ~44-53 px line height at 608x1080 (4-5% of frame height), hard in/out, each word 0.1-0.6 s, synced to ASR word times; numbers/keywords occasionally appear as larger styled text.
6. Character system: single doodle design language (round white head, 4-6 px black outline, dot eyes, thin black limbs), 4-6 expression states, per-story costume colours; no lip sync; place layer with camera-follow or screen-space.
7. Environment kit per story: one hero set with 6-10 readable props with legible text (counter, sign, button), warm key + cool fill + bloom, vignette; cutaway cross-sections to explain mechanisms.
8. In-world number/UI devices as retention beats: flip counter (2 -> 30), gauges, radio, phone map, screening lane.
9. Payoff VFX at 90-100% of runtime: explosion/mushroom cloud (0.4 s flash), ice/spark particles; end on the payoff or one reaction shot, <=2 s tail.
10. Sound: narrator at about -17 dBFS mean, delivered ~-14 LUFS / peak about -1.5 to -2.9 dBTP (YouTube-normalised); quiet caption-pop "ding/pop" effects at -33 to -38 dB mean; no music bed. If we add phonk we depart from this channel's pattern and must do it deliberately.

## 4. Gaps and uncertainty

- Rendering engine unresolved (section 1); per-shot labels are channel-level estimates; rea-video's merged verdicts are unreliable; 7xS merged output wrongly shows "live action 86%".
- 3 videos missing (including the #1 hit). Metadata only.
- No listening: voice TTS-vs-human, music presence, SFX types are heuristics. Music could be a very quiet bed (-31 to -34 dBFS stem) or separation leakage.
- Cut rates are lower bounds; true editing density is higher.
- Likes/comments: for 0m6G, 7xS, VS1Z, Mz72, PL comment counts are rounded by YouTube. Views changed slightly between selection.json and yt-dlp fetch (minutes apart).
- Heatmap is replay intensity, not retention; no real retention or CTR data without the channel owner's Studio.
- Recent-vs-popular comparison is age-confounded.
- Seven Shorts is a small sample; the July gag era (25 videos, 6-31 s) was not downloaded or analysed visually, only titles/durations/views.
