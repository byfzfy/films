# Day One Films: analysis (collected 2026-12-19)
Channel id UCUWG17RpxXBZ4avKIqPX6CQ (the handle @dayonefilmsofficia given by the user returns 404). 127K subscribers at collection (yt-dlp). Method A = manual forensic protocol (agent 3); Method B = rea-video (agent 4).

## Sample and its limits (read first)
- Intended 10 (5 recent + 5 popular); the Shorts tab lists only 3 Shorts, so the set was 3 Shorts + 7 films <= 200 s.
- **Only 1 video could be decoded** (the 50 s Short "Motivation vs Discipline vs Obsession", 2026-11-25). The other 9 returned HTTP 403 from YouTube on every retry. For all 10 we have thumbnails, descriptions, tags, chapters and (5 of them) replay heatmaps.
- Every production claim below therefore rests on ONE Short. Treat it as a hypothesis, not a channel profile.

## Synthesis (both agents agree unless noted)
**OBSERVED in the one Short**
- Flat 2D, dark night-street look, three stacked lanes (MOTIVATION / DISCIPLINE / OBSESSION) with pill badges and live MILES counters; one locked camera, 3 hard cuts in 50 s.
- Time-skip structure DAY 1 / 30 / 100 / 365, ends on "WHICH ONE ARE YOU?" and loops back to DAY 1. Counters are arithmetically consistent (15 mi x 365 d = 5,475).
- A red-rimmed shadow antagonist "speaks" only through on-screen lowercase text. No voice-over detected (inferred, not listened to).
- Run cycle ~9-10 frames per stride on ones at 30 fps (agent 3); agent 4: static text re-renders every 3rd frame with sub-pixel jitter, the Obsession lane animates every frame, the Motivation lane holds frames in pairs.
- Audio: -17.8 LUFS, -4.6 dBTP, heavy low end; tempo uncertain (agent 3: 112/56/120; agent 4: ~112 BPM).
**OBSERVED from metadata (all 10 + channel list)**
- Channel started 2026-09-27, ~1 upload per 2.6 days; first film DISCIPLINE = 7.5M views = 50.7% of views in the 29-video list; median 73,839. Since 11-24 most uploads got 12K-62K.
- Titles: second-person accusations ending in a full stop. Thumbnails: one illustrated close-up face lit by a single colour, 2-4 giant white outlined words. Descriptions: short logline + hashtags (+ a community CTA); one description credits a motion template vendor.
- Heatmaps decay from the start; the Short's peaks at the very end (replay of the loop).
**Not observable** (no data): 3D vs 2D for the long films, rigging, render engine, lip-sync, voice, sound-effect design.

## Agent verdict on tools
rea-video mislabelled the 2D look as 3D/code (corrected by manual review), OCR failed on the stylised font, no ASR. Decompose took ~7 min, ~2.1 GB RAM.

---
# Appendix A: Agent 3 report (method A, verbatim)
# Agent 3 - Day One Films - Method A (manual forensic protocol with ffmpeg / PIL / librosa)

Collected 2026-12-19. Channel id UCUWG17RpxXBZ4avKIqPX6CQ, 127K subs (selection.json). Free sources only.
Labels: OBSERVED = measured or seen in the named file/metadata; INFERRED = my reasoning, not verified.

## 0. SAMPLE SIZE WARNING (read first)
- Only ONE video was actually watched/decoded: `D:/studio/research/videos/dayone/20261125_Mp8H3Gcs8Ro.mp4` ("Motivation vs Discipline vs Obsession", 50 s, AV1, **608x1080** 30 fps, ~372 kbps video, Opus 48 kHz stereo). Every claim about motion, animation, camera, sound and editing rests on this ONE video.
- Second download attempt (DISCIPLINE 8atK0pF4oJY, Lust Is Killing You WVBLVdNaJvo, `--js-runtimes node`, `--sleep-requests 5`, `b[height<=720]`) = HTTP 403 again, not retried further.
- For all 10 videos I did get: public thumbnails (1280x720 jpg) + info.json (title, description, tags, chapters, likes, comments) and, for 5 of them, the YouTube "most replayed" heatmap. Packaging/retention-shape claims rest on these 10.
- The Shorts tab lists only 3 Shorts; the other 9 study videos are 2.5-3.3 min landscape-style films. The Short I decoded is NOT representative of the films' look (see section 2).

## 1. Channel positioning (metadata)
- OBSERVED: niche = self-improvement/psychology as animated "short films" (discipline, dopamine, lust/NoFap, overthinking, procrastination, heartbreak). Category mostly "Film & Animation". First pool video dated 2026-09-27 (DISCIPLINE, 7,502,176 views at pull, 130,648 likes, 3,100 comments); `DayOneFilms_long.json` has no earlier uploads, so channel is ~3 months old inside this data ("no data" on anything earlier).
- OBSERVED, DISCIPLINE and DOPAMINE descriptions: "Every frame, sound and note of music in this film was made from scratch." (claim by channel; not verified by me). Later descriptions: "I made this film with Motionbase" (4UVfDJT3hRk, 2026-12-17; motionbase.dev) and "Want to learn how to make videos like this? Join my Skool community" (skool.com/dayonefilms) -> the channel monetises a how-to-make-these community. INFERRED: production now partly tool/AI-assisted and templated; I cannot verify the toolchain.
- OBSERVED view distribution (29 videos, file DayOneFilms_long.json, list actually contains items up to 551 s): total 14,785,133 views, median 73,839, top video = 50.7% of all views, only 12 of 29 videos >=100K. One viral hit (DISCIPLINE 7.5M) plus a few 360K-3.6M outliers (Lust Is Killing You 3,631,611; Discipline (Short, 2026-10-08) 2,606,802; Motivation Will Fail You 364,953; What Happens When You Quit Lust 387,606; YOUR BRAIN IS FRIED 438,954; DOPAMINE 696,909). Typical video after the first month: 30K-100K. Median of uploads since 2026-11-01 = 62,442.
- Upload cadence (OBSERVED dates): 29 long + 3 Shorts between 2026-09-27 and 2026-12-17 (82 days) = about one upload every 2.6 days; daily or near-daily in Sep 27 - Oct 26; roughly 2-3 per week in Nov-Dec. Shorts are rare (3 total: 2026-10-08, 11-04, 11-25), so the channel is a long-ish-film channel, not a Shorts channel.

## 2. The one Short I decoded: "Motivation vs Discipline vs Obsession" (2026-11-25, 60,619 views, 1,897 likes, 102 comments; ratio ~3.1% likes/views)
### 2.1 Layout and style (OBSERVED, frames at 1 fps, contact sheet `agents/a3/fr/sheet1.png`)
- Native file 608x1080 (9:16). Nothing important in top ~12% or bottom ~20%: content rows 132-859 of 1080 (measured), bottom 20% is pure black = YouTube UI safe zone. Title text "DAY 1 / DAY 30 / DAY 100 / DAY 365" sits at y~100 (about 9% from top), centred.
- Split screen of **three horizontal lanes** (each ~243 px tall on the 1080 frame, ~22% of height), each lane = same character running on a street, labelled with a pill badge top-left ("MOTIVATION" amber, "DISCIPLINE" blue, "OBSESSION" red) and a big mileage counter ("0 MILES" ... "22,642 MILES").
- Style = **2D flat vector / cut-out**, dark: near-black backgrounds (#0b0b0b, #121116, #1d1b1b), silhouetted arched doorways/buildings with faint lit rectangular windows and a warm floor glow pool, thin horizon line. Character = cream ghost-pale body (median #dddacf), simple eyes/brows, no neck, noodle limbs, dark outline. Obsession lane shifts to blue night/rain with speed streaks at Day 30+. Shadow antagonist = black silhouette with **red rim outline + glowing red slit eyes** (red text #e45041 for its lines "you can't do this.", "stop.", "that's enough for today.", "THAT'S ENOUGH."). DONE tick text green (#78ce93). Discipline badge blue (#6fa4d9).
- Palette summary (OBSERVED by pixel median): bg #0b0b0b-#1d1b1b, body #dddacf, danger red #e45041, success green #78ce93, info blue #6fa4d9, badge amber ~#cfa955. Text font: counters/Day in a heavy rounded display face (looks like Bangers/Comic-like), shadow lines in a handwritten comic font.
### 2.2 Animation (OBSERVED)
- Run cycle: frame-difference analysis of lane 2 over 120 frames (1-5 s): no held frames (0/119 consecutive pairs under 0.3 mean-abs-diff), so it is animated **on ones at 30 fps** (smooth), cycle period about 9-10 frames (~0.31 s), the leg-pump dip at frames 0,10,19,28,37,46,55. A very fast jog; body lean differs by lane (motivation: upright then slump; discipline: steady; obsession: forward-leaning, angrier brow). INFERRED: procedural/rig-driven loop (cheap to produce, identical period).
- Character state changes are posed, not rigged-in-3D: collapse to sitting/slumped pose (motivation lane, Day 1 ~9-13 s, then permanently greyed and translucent from Day 100 -> "ghost" at Day 365, reading as "gave up"), "DONE" tick pose (discipline), hunched, gritted-teeth face (obsession; faces change brow only).
- Lip sync: none (no speech, text only). Faces: brows + eye shape + mouth line, 3-4 expressions.
- 3D: none observed (all flat, lighting is painted gradients/glow pools). Camera: **locked**, no push-ins or pans; motion comes from parallax-scrolling background and counters.
### 2.3 Editing and cut cadence (OBSERVED)
- Scene-change detector at threshold 0.08 found only 3 cuts (14 s, 23 s, 33 s) and none at 0.25: **the video is effectively one continuous shot** with time-skip captions (DAY 1 at ~2 s, DAY 30 at ~19 s, DAY 100 at ~29 s, DAY 365 at ~39-40 s, "WHICH ONE ARE YOU?" ~45-47 s, back to "DAY 1" ~48-50 s). Cadence of state change = a counter tick every ~0.5-1 s (counters speed up: obsession 0 -> 22,642 miles).
- Title card at 0-2 s: white "Same guy. 3 choices." + red "365 days." (the premise is the hook; no VO).
- Loop (OBSERVED): final 2 s return to "DAY 1" with all three lanes reset and walking -> loops into the start (premise card is lost on loop but the Day 1 frame matches). Ending question "WHICH ONE ARE YOU?" with "YOU?" in red = comment bait; description repeats "Tell me in the comments".
- Data detail (OBSERVED): Discipline lane ends at 5,475 miles = 15 miles x 365 days exactly; motivation ends at 13 miles (stopped after day 1-2); the numbers are internally consistent -> scripted counters, not decoration.
### 2.4 Story structure (OBSERVED) - 50 s
0-2 s premise card; 2-15 s Day 1 (all run; motivation lane gets shadow "you can't do this." ~6-8 s and sits; obsession shadow says "stop." ~16 s; discipline "that's enough for today." ~14 s then tick DONE); 19-29 s Day 30 (motivation: "tomorrow."; discipline 450; obsession 1,369 in rain, shadow "you're tired."); 29-39 s Day 100 ("I'll start Monday."; obsession 5,662 crouched, shadow "stay down."); 39-45 s Day 365 ("it's too late now."; obsession 22,360, shadow "THAT'S ENOUGH." grabs him); 45-47 s question; 48-50 s reset to Day 1. Moral is implicit: discipline > obsession (burnout) > motivation (quits). One twist (the obsession lane is *also* losing), rendered with a shadow that talks.
### 2.5 Sound (OBSERVED + INFERRED)
- Loudness (ffmpeg loudnorm, whole file): integrated **-17.8 LUFS**, true peak **-4.6 dBTP**, LRA 2.1 LU -> quieter than the -14 LUFS Shorts target; very flat dynamics.
- Spectral energy (librosa): strongly low-end weighted (20-150 Hz mean power +28.6 dB vs -5.4 dB at 5-10 kHz), spectral centroid ~1.8 kHz. Tempo estimate 112 BPM (beat_track says 56, tempogram median 112) - low confidence; loudness envelope dips every ~15-16 s (0.5 s RMS values bottom at ~-25/-26 dB at ~1 s, 16 s, 31-32 s, 47 s, 62 s... in the 0.5 s grid) = a loop/phrase of about 16 s (8 bars at 120 BPM would be 16 s - INFERRED, not confirmed).
- No spoken voiceover detected (energy sits in bass/low-mid; no formant pattern; story is delivered by on-screen text). INFERRED, not confirmed by speech detection. SFX individual hits not isolated (no stem separation run).
- Music genre: dark, bass-heavy ambient/phonk-adjacent beat (INFERRED from spectrum only; I did not identify the track).

## 3. What the other 9 videos show (packaging only - NOT watched)
### 3.1 Thumbnails (OBSERVED, `agents/a3/thumbs/sheet.png`)
- Thumbnail look differs strongly from the in-video 2D flat look: illustrated, painterly-shaded **close-up face** (dark circles under eyes, sweat/tears), lit by one coloured source (phone orange glow, TV purple, red alarm clock, pink dopamine bubbles), bed/room scenes, very dark ground.
- Text: 2-4 word giant white Bangers-style words with thick dark outline and drop shadow, top of frame, one emotional claim ("THE PRICE OF LUST.", "DOPAMINE.", "YOU'RE ROTTING.", "I'LL DO IT LATER.", "LIFE WASTED.", "TRAPPED IN YOUR HEAD.", "LET GO.", "DAY 1."). Pairs with period at end of sentence. The two shorts-era thumbs (8atK0pF4oJY DAY 1 + 5:00 alarm; Mp8H3Gcs8Ro) use the in-video HUD instead. INFERRED: thumbnails are AI-assisted illustrations (they look unlike the video frames).
- Thumbnail format ratio: all 1280x720 landscape even for the Short.
### 3.2 Titles, descriptions, tags (OBSERVED)
- Titles: either "NAME | An Animated Short Film" (Sep-Oct: DISCIPLINE, DOPAMINE, READY, ROOTS, LONELINESS...) or a second-person accusation sentence with full stop ("Lust Is Killing You.", "Stop Saying Later.", "You Live More In Your Head Than In Real Life.", "She's Not Coming Back.", "YOUR BRAIN IS FRIED"). The sentence-with-period style post-dates the "| An Animated Short Film" style. Best performers: "DISCIPLINE | An Animated Short Film" (7.50M), "Lust Is Killing You." (3.63M).
- Descriptions: 1-3 line story logline written in past tense, then moral line, then CTA to Skool community or "Tell me in the comments", 4-5 hashtags (#discipline #motivation #animation #shortfilm #selfimprovement). DISCIPLINE and DOPAMINE have **chapter timestamps** (8 and 12 chapters) with story-beat names ("The mirror", "Rock bottom", "Day 1", "The grind", "The final fight", "The summit", "Day one, or one day").
- Tags: DISCIPLINE/Dopamine/Discipline-short have none; later videos carry 8-12 tags, e.g. 'animation', 'short film', 'motivation', 'discipline', 'self improvement' + topic keyword ('anxiety', 'nofap', 'procrastination').
- Likes: DISCIPLINE 130,648 / 7,502,176 = 1.7%; Discipline Short 211,035 / 2,606,824 = 8.1%; DOPAMINE 15,415 / 696,909 = 2.2%; YOUR BRAIN IS FRIED 5,289 / 438,960 = 1.2%; Lust Is Killing You 37,102 / 3,631,632 = 1.0%; Mp8H3Gcs8Ro 1,897 / 60,619 = 3.1%.
### 3.3 Retention shape (OBSERVED, YouTube "most replayed" heatmap, 100 buckets, 1.0 = most replayed; heatmap is replay interest, not retention)
- All 5 heatmaps peak at the very start (bucket 0 = 1.0) and decay steeply: DISCIPLINE 1.0 -> 0.14 by bucket ~21 (~33 s), second hump ~0.44-0.57 at buckets 31-38 (~50-60 s = "Rock bottom -> Day 1" turn), end hump 0.37-0.39 at bucket ~83-84; ~0.01 by ~1:45 (bucket 65-67).
- Discipline (Short, TLBR9uUSXXc): starts 0.19, dips to ~0, then ramps to **1.0 at the very end** (bucket 99) = people replay the ending / loop; a loop-driven short.
- DOPAMINE: strong mid peak 1.0 at buckets 44-48 (~70-77 s = "The dark screen / Every high has a crash").
- YOUR BRAIN IS FRIED: second hump 0.54-0.73 at buckets 51-60 (~81-95 s); third 0.38-0.45 at buckets 87-91 (~138-145 s).
- Lust Is Killing You: 1.0 at start, 0.5 plateau, hump 0.50 at buckets ~83-88 (~165-176 s).
- INFERRED: climax/turn at roughly 30-60% of runtime holds the audience; the first 15-20 s is the weakest and must carry the hook.

## 4. Aspects requested but not observable with the data I have
- 3D modelling/rigging, render engine, camera work in the long films, lighting in the long films, facial lip sync in dialogue scenes, voice-over delivery/emotion, SFX design, music in long films, transitions in long films: **no data** (videos not downloaded). The Short suggests 2D vector with procedural cycles; the thumbnails suggest a different (illustrated) look; I cannot say what the films themselves look like.

## 5. Top reproducible techniques (concrete parameters)
1. **Three-lane split HUD (A/B/C comparison).** 608x1080 -> scale to 1080x1920: lanes ~22.5% height each (~432 px at 1920), content band 12%-80% of height (y 230-1536 at 1920), black bottom 20%+ (y>1536) and top ~12%. Pill badge top-left of each lane (outlined, 2 px, hue-coded: #cfa955 amber, #6fa4d9 blue, #e45041 red), big white counter + small "MILES" caps. Same character in all lanes -> viewer instantly "gets" it.
2. **Time-skip day headers** at DAY 1 / 30 / 100 / 365 (4 beats, ~9-10 s each = frames 60-300, 570-870, 870-1170, 1170-1350); counters tick every 15-30 frames and accelerate; lane values consistent with a stated rule (15 mi x 365 = 5,475).
3. **Run cycle** 9-10 frames per stride (0.31 s) on ones at 30 fps; parallax street background scrolling; vary posture per trait (upright / steady / forward lean).
4. **Shadow antagonist**: black body #050505 with red outline #e45041 and red slit eyes, speaks one lowercase 2-4 word line in red at lane top; enters on a story beat (6-8 s, 14-17 s, 30-35 s, 44 s), the hero slumps (motivation), ignores (discipline) or fights (obsession). Maps onto the studio's "Echo" in violet.
5. **One continuous locked shot**, 0-3 hard cuts in 50 s; story told by state change + captions, not cuts. Cheap but low retention risk because the HUD keeps changing every 0.5-1 s (INFERRED).
6. **Premise card in the first 2 s** ("Same guy. 3 choices. 365 days." white + red), final comment-bait question with 1 red word ("WHICH ONE ARE YOU?"), and a visual loop to Day 1 (frames 1440-1500 return to opening pose/state).
7. **Audio**: low-end-heavy dark beat, ~112-120 BPM (uncertain), flat dynamics; the channel's own file is -17.8 LUFS / -4.6 dBTP - the studio should master hotter (-14 LUFS, <= -1 dBTP) per CLAUDE.md section 14, not copy this.
8. **Packaging**: 2-4 word accusation title ending with a period; description = 2-line past-tense logline + moral + 4-5 hashtags + CTA; chapter timestamps on films; 1280x720 thumbnail with giant outlined white Bangers-type text at top over a lit close-up face (orange phone glow / red clock / purple TV).
9. **Content pattern**: reuse the proven premise ("discipline") - the two top performers are the first DISCIPLINE film and a re-cut Short of it; topic fit (self-control / lust / phone) beat polish: median video is 62-74K, so the hit rate is topic/title-driven rather than visual-quality-driven (INFERRED from a 29-video sample).

## 6. Gaps and uncertainty - videos NOT downloaded (all HTTP 403)
- 4UVfDJT3hRk "She's Not Coming Back." (181 s, 2026-12-17, 12,084 views) - metadata+thumbnail only.
- 80Xk-RqnDJA "You Live More In Your Head..." (152 s, 2026-12-09, 35,691) - metadata+thumbnail only.
- X54sb9N05NA "Stop Saying Later." (195 s, 2026-12-03, 62,442) - metadata+thumbnail only.
- hf_l9_--DYA "GTA 6 Will Ruin Your Life" (161 s, 2026-11-29, 32,042) - metadata+thumbnail only.
- 8atK0pF4oJY "DISCIPLINE | An Animated Short Film" (158 s, 2026-09-27, 7,502,081) - 403 even on the retry; metadata, chapters, heatmap, thumbnail only.
- WVBLVdNaJvo "Lust Is Killing You." (200 s, 2026-10-18, 3,631,611) - 403 on retry; metadata+heatmap+thumbnail only.
- TLBR9uUSXXc "Discipline" Short (158 s, 2026-10-08, 2,606,802) - not downloaded; metadata+heatmap+thumbnail only.
- iOSajvozN78 "DOPAMINE" (160 s, 2026-09-30, 696,909) - metadata, chapters, heatmap, thumbnail only.
- URwzQvDxKCQ "YOUR BRAIN IS FRIED" (159 s, 2026-11-24, 438,954) - metadata+heatmap+thumbnail only.
- Not attempted: storyboard frames (`sb0`-`sb3` formats exist for Mp8H3Gcs8Ro, optional); stem separation / SFX detection; speech-to-text.
- Uncertain: BPM (112 vs 56 vs 120), whether any voiceover exists in the Short, the toolchain behind the thumbnails and the films, Day One's "made from scratch" claim.
- Files: `D:/studio/research/agents/a3/` (meta/*.info.json, meta/*.jpg thumbnails, thumbs/sheet.png, fr/sheet1.png, fr/four.png).


---
# Appendix B: Agent 4 report (rea-video, verbatim)
# Agent 4: Day One Films via rea-video (Method B)

Collected 2026-12-19. Channel UCUWG17RpxXBZ4avKIqPX6CQ, 127K subs (selection.json). Outputs: D:/studio/research/agents/a4/ (out/ = rea-video job, meta/ = yt-dlp info + thumbnails, f/ = my frames).
Labels: OBSERVED (video+time or measurement), INFERRED (my judgement), NO DATA.

## 0. Sample-size warning
Only ONE video could be analysed frame-level: Mp8H3Gcs8Ro "Motivation vs Discipline vs Obsession" (50 s, 608x1080 AV1, 30 fps, 2026-11-25). The other 9 returned HTTP 403 on the original run and on one retry (3 popular/recent films, `--js-runtimes node --sleep-requests 5 -f "b[height<=720]"`; stopped as instructed). For the other 9 I have only metadata, descriptions, tags, chapters, "most replayed" heatmaps and thumbnails. Every production claim below about the films is therefore single-video evidence (the Short) unless it cites metadata/thumbnails. The 50 s Short is a different format from the 2-3 min films, so it may not represent the channel's main look.

## 1. Analysis of the one analysed Short (Mp8H3Gcs8Ro)

**Animation style (OBSERVED, whole video): 2D flat animation.** Pale off-white bean-shaped character (head fused to body, no neck, noodle limbs, half-lidded/gritted eyes), flat fills, soft gradient light pools, comic-style hand-lettered font. No 3D shading, no AI morphing seen. rea-video's pixel statistics first said cg_3d/code_render (47-51%); my visual review overrode to anim_2d (0.85). It remains "single image reader, to confirm". Cannot tell 2D-in-AE/Rive/Spine from code-driven vector animation (INFERRED: rig-based or tool-based, rather than frame-by-frame redrawn).

**Structure (OBSERVED):** 3 stacked horizontal lanes (MOTIVATION orange tag, DISCIPLINE blue, OBSESSION red), each with a live "N MILES" counter, same character in each. Big white "DAY n" title top centre. Timeline: 0-1.9 s "Same guy. 3 choices. / 365 days." (365 days in red); 2-14 s DAY 1; 14-23 s DAY 30; 23-33 s DAY 100; 33-~46 s DAY 365; ~46-47 s "WHICH ONE ARE YOU?" (YOU red); ~48-50 s DAY 1 again with all three walking = loop to the opening frame state. Only 3 hard cuts (14.0, 23.0, 33.0 s) in 50 s, each is a day-counter time jump; shot lengths 14/9/10/17 s. Motion happens inside long locked shots, not through cutting.
Story beats: Motivation sits and turns grey after day 1 (13 miles forever, text "it's too late now.", "I'll start Monday.", zzz); Discipline walks steady, green check + "DONE" daily (5,475 miles at day 365 = 15 mi x 365); Obsession runs (speed lines) to 22k+ miles, chased by a black humanoid with red rim light and slit eyes whose red lowercase lines say "stop." / "you're tired." / "stay down." / "THAT'S ENOUGH.", collapses at day 100, bandaged knee at day 365. Arithmetic is internally consistent (OBSERVED counters).

**Characters/faces (OBSERVED):** acting is done with brows + half-lid eyes + posture (bored/determined/angry/gritted teeth); no mouth lip-sync, as there is no dialogue. Shadow figure = antagonist/inner voice, speaks only via on-screen text.

**Body movement (OBSERVED + measured):** walk/run cycles, slump-sit, crouch-collapse. Per-lane animation timing measured on a bright-pixel mask over frames 0-420: Obsession lane changes every frame (0% held frames); Discipline 15% held; Motivation 28% held, with identical-frame runs of exactly 2 (animation on threes, 10 fps). Caveat: mask can include scrolling window lights; this is INFERRED as deliberate "frantic = smoother/faster, lazy = choppy" timing, not confirmed.
**Line boil (OBSERVED, measured):** static title/HUD text re-renders only every 3rd frame (485 of 530 changes at frame index mod 3 = 2; gap pattern 3,3,3), with 0.1-0.9 px sub-pixel jitter (phase correlation). So a global hand-drawn "wobble/boil on threes" filter sits on top of everything (INFERRED: AE Wiggle/Turbulent Displace or similar) while characters move on ones/twos/threes by lane. Cheap, very reusable trick.

**Camera (OBSERVED):** locked-off split screen, zero camera moves. Depth only from background parallax scroll inside each lane (building silhouettes, lamp posts, lit tan windows scrolling past a character who stays at a fixed x). Speed lines on the Obsession lane at day 30/365.

**Environment/lighting (OBSERVED):** night street, arched building silhouettes, tan/amber window squares, warm floor light pools under lamps, strong vignette, near-black frame. Day 30-100: cold blue tint + rain streaks on the Discipline and Obsession lanes. Red rim glow only on the shadow. Colour coding: orange/blue/red accents per lane. Bottom ~20% of the 1920 px frame is left empty dark (YouTube Shorts UI safe zone, OBSERVED).
**Materials/render (INFERRED):** flat vector fills, soft glow = additive/blur layers, light grain absent in static areas (static regions had max diff 1 on non-boil frames). Render technique guess: After Effects/Motionbase-style 2D comp or a code-driven vector scene exported 1080x1920. Not Blender.

**VFX (OBSERVED):** speed lines, rain overlay, red rim glow, check-mark + "DONE" pop, zzz sleep text, knee bandage as progress prop, number counters ticking. Counter text pops accompanied by "ding" SFX (rea-video found dings at 5.5, 8.9, 34.5, 37.8, 48.0 s; low confidence).

**Sound (rea-video + OBSERVED levels):** no voice-over (vocals stem mean -35 dB; ASR not installed; I did not listen to audio, so a faint voice/grunt near 39-40 s flagged by the tool is unverified). Music bed on 99% of runtime, ~112 BPM, F major (tool estimate; may be 56 or 225), 67% of cuts land on a beat (tool, chance ~26%), section changes 6.5/33/44.5 s. Source of music NOT determinable (tool: stock 52%, AI 30%, known song 17%). Loudness mean -18.5 dBFS, peak -6.2. Channel descriptions of long films claim "Every frame, sound and note of music in this film was made from scratch" (OBSERVED text in 8atK0pF4oJY and iOSajvozN78 descriptions; unverifiable).

**Hook (OBSERVED):** 0-1.9 s text only: "Same guy. 3 choices. 365 days." over three walkers at 0 miles; first counters tick at 1.5 s. No voice. Immediately a game-like scoreboard.
**Retention devices (INFERRED from OBSERVED structure):** three parallel lanes force looking back and forth; running counters; day-jump cuts every ~10 s; antagonist text lines; the red "YOU"; open-ended question; description CTA "Which one are you? Tell me in the comments."
**Loop (OBSERVED):** last 2 s returns to DAY 1 with all three walking at the start-state layout, only counters differ (Motivation 13 vs 0 miles), so it is a near-loop, not pixel-identical (starting frame says "Same guy. 3 choices." text which is absent at the end).
**Performance of this Short (metadata, collected 2026-12-19):** 60,619 views, 1,897 likes, 102 comments; ~3.1% like/view.

## 2. Packaging, cadence, performance (metadata, all 10; yt-dlp --skip-download, 2026-12-19)

| id | date | dur | views | likes | title |
|---|---|---|---|---|---|
| 8atK0pF4oJY | 2026-09-27 | 158 s 16:9 | 7,502,321 | 130,651 | DISCIPLINE \| An Animated Short Film |
| WVBLVdNaJvo | 2026-10-18 | 200 s 16:9 | 3,631,647 | 37,103 | Lust Is Killing You. |
| TLBR9uUSXXc | 2026-10-08 | 158 s 9:16 | 2,606,856 | 211,037 | Discipline #animation #shortfilm #discipline |
| iOSajvozN78 | 2026-09-30 | 160 s 16:9 | 696,909 | 15,415 | DOPAMINE \| An Animated Short Film |
| URwzQvDxKCQ | 2026-11-24 | 159 s 16:9 | 438,964 | 5,291 | YOUR BRAIN IS FRIED |
| X54sb9N05NA | 2026-12-03 | 195 s | 62,443 | 1,259 | Stop Saying Later. |
| Mp8H3Gcs8Ro | 2026-11-25 | 50 s 9:16 | 60,619 | 1,897 | Motivation vs Discipline vs Obsession #animation... |
| 80Xk-RqnDJA | 2026-12-09 | 152 s | 35,691 | 653 | You Live More In Your Head Than In Real Life. |
| hf_l9_--DYA | 2026-11-29 | 161 s | 32,070 | 586 | GTA 6 Will Ruin Your Life |
| 4UVfDJT3hRk | 2026-12-17 | 181 s | 12,084 | 215 | She's Not Coming Back. |

- Cadence (OBSERVED dates): 4 uploads Sep 27-Oct 18 (the three hits + DOPAMINE), then 11-24, 11-25, 11-29, 12-03, 12-09, 12-17: roughly every 4-8 days. Only 10 of >=23 pool videos seen, so cadence is incomplete.
- Pattern (OBSERVED): the first 4 films (Sep-Oct) got 0.7M-7.5M; every film since 11-24 except YOUR BRAIN IS FRIED got 12K-62K. Strong decay after the early breakout (cause NO DATA; I will not guess). The 9:16 re-upload "Discipline" (2.6M) has a 8.1% like ratio vs 1.7% for the 16:9 original (7.5M).
- Titles: two formats: (a) "WORD | An Animated Short Film" (early) and (b) short second-person accusation sentence ending in a period: "Lust Is Killing You.", "Stop Saying Later.", "You Live More In Your Head...", "GTA 6 Will Ruin Your Life" (trend-jacking), plus tag-only vertical title "Discipline #animation #shortfilm #discipline".
- Thumbnails (OBSERVED, 10 viewed): one huge white rounded outlined hand-lettered word/phrase with period at top ("DOPAMINE.", "LET GO.", "I'LL DO IT LATER.", "LIFE WASTED."), a single close-up of the pale bean-head character in emotional distress (sweat, tears, dark eye bags) lit by one coloured light source (phone orange/pink, TV purple, clock red), dark near-black background. Thumbnail art is glossy shaded painterly (INFERRED: AI-image-generated or heavily rendered), clearly different from the flat 2D look inside the Short. For old ones: "DAY 1." + angry face + red 5:00 alarm clock.
- Descriptions: 1-2 hook lines, a moral punchline line, hashtags (4-6) at the end, CTA "Want to learn how to make videos like this? Join my Skool community, link in bio: skool.com/dayonefilms". 4UVfDJT3hRk says "I made this film with Motionbase (motionbase.dev)" (OBSERVED; a tool, I did not research it). Long films add chapters (8 for DISCIPLINE, 12 for DOPAMINE, titles like "Rock bottom", "Day 1", "The summit", "Day one, or one day") that double as the story outline (OBSERVED).
- Tags: 7-12 plain keywords incl. niche terms (animation, short film, discipline, motivation, self improvement, topic terms like "nofap", "no nut november", "gta 6"). Early hits had empty tags and category "People & Blogs".
- "Most replayed" heatmap (relative, not retention, OBSERVED): films start at 1.0 and decay (0.5-0.6 by ~10 s); TLBR9uUSXXc (vertical) is inverted: lowest at start, highest at last seconds (1.0 at 157 s) = people rewatch/loop the ending; DOPAMINE peaks 74-77 s (mid-film crash scene). Heatmap normalised per video; can't compare across videos.
- Story structure of long films (from chapter titles/descriptions, INFERRED): daily-routine hook, rock bottom, "Day 1" turn, montage grind, final fight vs inner enemy, summit, closing "day one, or one day" line. Subject = self-improvement psychology; one clear archetype problem per film (phone, lust, procrastination, overthinking, gaming, breakup).
- Voice-over in the long films: NO DATA (no video downloaded). Descriptions imply narrated or text-driven; not verified.

## 3. rea-video evaluation

**Install/state:** tool 0.1.0 in D:/studio/venvs/reavideo; ASR extra not installed (so no speech transcript); no VLM (I acted as VLM, `--lang en`).
**Exact commands (cwd D:/studio/research/agents/a4):**
1. `rea-video --lang en survey <mp4> -o out` -> writes overview.task.json + overview.jpg; I wrote overview.answer.json (`{"filled":true,"shots_estimate":{"answer":4,"range":[4,6]},"gaps":{"g04":"cut .8","g07":"cut .8","g10":"cut .8"}}`); re-ran same command; then answered detail/kf_01.answer.json (`{"look":"anim_2d .7","shots":{}}`); re-ran -> status done (4 shots, 48 key frames). ~8 s per survey call.
2. `rea-video --lang en decompose <mp4> -o out` (no --vlm): 7 min 0 s wall clock. Stems separation (model already cached) and OCR/packaging run in the background; shot analysis ~35 s; frame/layer rendering ~1.5 min; the rest mostly packaging/OCR. Peak RAM: only one sample, a 2.1 GB python working set while running (no continuous monitoring, so peak unknown); GPU 2.9 GB of 8 GB was already in use by other processes. Fine for one job at a time.
3. `rea-video --lang en review out`, fill review_answers.json, `rea-video --lang en apply-review out --by agent4-claude` (seconds).
**Worked:** survey->keyframe loop is sane and fast; clean hard-cut detection (3 cuts exact at 14/23/33 s); stems (vocals/music/effects) and the "no voice, music bed" call; beat/BPM/key and cut-on-beat percentage; packaging layer timeline with per-text SFX anchoring; per-shot contact sheets/strips handy to read; VIDEO.md token-lean layered output; apply-review fusion made my 2D call stick.
**Failed/weak:** (a) pixel statistics mislabelled flat 2D as cg_3d/code_render at 47-51% (as the docs warn); (b) OCR on a stylised comic font + dark background produced garbage (Chinese glyphs "费", "人", counter values like "17","19" for mile counts; 48 text labels, 83 rows) so the "text timeline" is unusable without a human check; (c) no speech recognition without the ASR extra, no transcript; (d) the "boil on threes" and per-lane fps findings were NOT detected by the tool; I found them with my own OpenCV frame-diff scripts (the tool has no frame-cadence analysis for 2D); (e) SFX detection low-confidence (5 dings labelled; I couldn't verify by ear); (f) repeated ASCII-only-unfriendly Chinese text in some task files (instructions are Chinese even with --lang en; reports are English); (g) multi-lane split-screen is treated as 1 subject, so per-lane insights need manual work; (h) review_answers template is huge (83 text rows) and mostly irrelevant.
**Verdict:** useful as an automated scaffold (cuts, stems, BPM, packaging timing, sharable report.html/VIDEO.md) but all creative/production-technique conclusions came from my own viewing plus custom scripts. Single-video use only here.

## 4. Top reproducible techniques (with parameters)

1. **Split-lane scoreboard story** (OBSERVED): 3 horizontal lanes of ~20% frame height each starting at y~215/1080 (lane height ~215 px, gaps ~5 px), pill tags with coloured 2 px outline + 24 px bold label, big white counter (about 45 px) + small grey unit. Same character model in each lane, one parameter changes behaviour. Remotion: one `<Lane variant>` component driven by `getState(day)`.
2. **Day-counter time jumps instead of narration** (OBSERVED): DAY 1 -> 30 -> 100 -> 365 -> 1, titles at y~150, about 54 px tall, white, hard in/out, 3 hard cuts at 14/23/33 s of a 50 s piece (shot lengths 14/9/10/17 s). Counters tick linearly between jumps; keep the arithmetic consistent.
3. **Sub-pixel line boil on threes** (OBSERVED): apply a 10 fps re-seeded displacement (0.1-0.9 px, uncorrelated per step) to UI text and flat vector shapes in Remotion (hold a seed for 3 frames: `Math.floor(frame/3)`; SVG feTurbulence/feDisplacementMap, scale ~1).
4. **Per-character timing as characterisation** (INFERRED from measured hold rates): quit/lazy character animated on threes (28% repeated frames), driven one on ones; use `Math.floor(frame/hold)` per lane.
5. **Antagonist as red-rimmed black silhouette with text-only lines** (OBSERVED): black fill, 2-3 px red glow outline, red slit eyes, lowercase red 2-3 word lines near head ("stop.", "you're tired.", "stay down.", "THAT'S ENOUGH.") - no VO needed. Our CLAUDE.md "Echo" is the same idea, so it is already ours; do not copy their look.
6. **Environment mood by colour state** (OBSERVED): same street, tint shifts warm amber (day 1) to cold navy + rain streaks (day 30-100) per lane; accent light only from window squares and lamp pools.
7. **Ending question + loop** (OBSERVED): "WHICH ONE ARE YOU?" with the key word red in last ~4 s then back to DAY 1 state; description repeats the question for comments.
8. **Safe zone** (OBSERVED): content block occupies the top ~80% of 1920 px; bottom 20% empty.
9. **Packaging formula** (OBSERVED from 10 videos): thumbnail = huge white outlined 1-3 word accusation with period + single close-up of the same character in distress lit by one coloured prop glow; title = second-person accusation sentence ending in a period; description = 1-2 hook lines + moral line + 4-6 hashtags + question CTA; chapters on long films as a story outline.
10. **Same IP, two aspect ratios** (OBSERVED): a 9:16 version of "Discipline" (2.6M) got ~3x the likes-per-view of the 16:9 original; consider vertical re-cuts of strongest films (causation not proven).
11. **Music-bed-only, no VO** works for a 50 s Short (OBSERVED): ~112 BPM bed, on-screen text carries narration, dings on counter pops (~5 hits in 50 s), cuts on beats ~67% (tool estimate).

## 5. Gaps and uncertainty
- 1 of 10 videos analysed; 9 films/Shorts lack any frame/audio evidence (HTTP 403). Voice-over, lip-sync, long-film camera moves, 3D vs 2D in films, loop behaviour of films: NO DATA.
- The thumbnails look 3D/painterly while the one Short is flat 2D: the long films may use a different (richer) render style than the Short; cannot tell from this sample.
- Tool claims about music source, BPM (could be 56/225), SFX types and the packaging OCR text are unverified/low confidence; no audio listening by me.
- Per-lane fps and "boil on threes" are my measurements on one 50 s clip, compression (AV1 transcode by YouTube) may affect the exact numbers; boil mod-3 evidence is strong (485/530) though.
- Views decay and the 9:16 vs 16:9 like ratio are correlations from public counts at one date; no analytics, no retention curves (the heatmap is "most replayed", relative).
- "Made with Motionbase" appears in one description only; not researched; "made from scratch" claim unverified.
- Shorts tab lists only 3 Shorts, so "Shorts study" is mostly long films by necessity.
