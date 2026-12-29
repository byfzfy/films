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
