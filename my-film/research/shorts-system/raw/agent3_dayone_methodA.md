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
