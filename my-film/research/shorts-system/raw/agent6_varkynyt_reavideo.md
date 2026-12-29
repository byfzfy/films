# Agent 6 - Varkynyt (channel name on YouTube: "Varkyn", handle @Varkynyt), Method B: rea-video

Collected 2026-12-19. Sources: 10 downloaded Shorts in `D:/studio/research/videos/varky/` (AV1 608x1080, 30 fps, as downloaded by yt-dlp; originals are 1080x1920), `D:/studio/research/shorts/selection.json` + `Varkynyt.json` (23 Shorts, views as of 2026-12-19, subs 65,000 per selection.json), `yt-dlp --skip-download` descriptions (`D:/studio/research/agents/a6/meta.txt`), ffmpeg/numpy measurements by me, and rea-video output in `D:/studio/research/agents/a6/out/<id>/` (VIDEO.md, report.html, breakdown.json, stems/).

Label convention: **OBSERVED** (video + time, or measured) / **INFERRED**. "no data" where unknown.

## 0. Headline correction (important for the studio)

The brief called Varkynyt "3D-looking". It is **not 3D**. All 10 videos are **2D stickman animation** (flat tube-limbed stickmen with a gradient/glow rim, layered 2D sets). OBSERVED in every contact sheet. The newest one (Dec 19, "The Rematch") moves to a polished **cel-shaded / anime-inspired 2D** look, still not 3D. rea-video's pixel statistics called these "code render" / "3D render" / "AI video" (35-72% confidence) - wrong in all 10; only my visual review fixed it (see section 7).

Videos analysed (all 10: 5 most popular + 5 most recent, no duplicates):

| date | id | views (2026-12-19) | dur | format | note |
|---|---|---|---|---|---|
| 12-02 | oKhoUx_J-KQ | 30,750,086 | 35s | 4 horizontal lanes, prison | #1 hit, ~0.97% likes (298,064) |
| 12-04 | pA3OAR7Aee8 | 9,475,241 | 49s | lanes, burning building | Motivation -> PURPOSE twist |
| 12-09 | hFXSsazuXYw | 4,245,923 | 42s | lanes, shredder | recent set |
| 12-01 | 5-CYiHu6ibU | 4,260,480 | 36s | lanes, collapsing bridge | |
| 11-27 | 34TmfBZfnHY | 2,024,697 | 37s | 4 vertical columns, elevator | earliest layout |
| 12-15 | O9dyrnjhzUQ | 1,927,722 | 35s | lanes, spike wall + gate | |
| 11-29 | -F5r6R4B-1A | 1,331,247 | 39s | lanes, treasure behind wall | |
| 12-12 | gyo09AhZfVc | 1,247,662 | 60s | lanes, sinking ship | longest |
| 12-18 | WwjB05wJZ6Y | 267,167 | 49s | lanes, bomb on train | 1 day old at collection |
| 12-19 | 4doUL4m-5BM | 5,325 | 57s | single full-frame anime fight | <1 day old, no judgement possible |

Channel stats (Varkynyt.json, 23 Shorts, 2026-11-13..12-19): total 60,528,914 views, median 430,693, max 30,750,086, min 5,325. Median before Dec 1 (15 videos) 404,168; median from Dec 1 (8 videos) 3,086,822. (Computed by me from the file; recent ones are still accruing views.)

## 1. Format: the template that scales ("lane format")

OBSERVED (oKhoUx contact sheet 0-35 s, first frame):
- 9:16. Top ~13%: title in two lines ("WHO ESCAPES" white / "PRISON?" orange), Bangers/Impact-like heavy sans, thick black outline. From 12-04 a tiny **"VARKYN" mascot** (white-outline stickman with slit eyes) sits on the title at top right (absent in 11-27, 11-29, 12-01, 12-02).
- Middle ~75%: **4 stacked horizontal lanes**, identical set per lane, each with a coloured header chip: MADNESS (lime green), OBSESSION (red), DISCIPLINE (blue), MOTIVATION (yellow). Each character plays the same obstacle differently. Bottom ~8%: empty black (keeps YouTube UI clear).
- Earliest videos (11-27 elevator) use **4 vertical columns** plus 2-up pair cuts for close-ups (cuts at 0.7, 6.7, 28.9 s by scene-detect). From 11-29 onwards lanes are horizontal and continuous. INFERRED: horizontal lanes won because side-scrolling action reads at 608px width.
- Lane header evolves: ranking suffix "1ST/2ND/3RD", "6 SAVED" counters, "BATTERED/EXHAUSTED/INTACT/FELL" end states (observed 12-01, 12-04, 12-09).
- Ending (35 s videos): title swaps to "WHICH ONE ARE YOU?" with "YOU?" in orange (oKhoUx 34.0-35.0 s, elevator 33 s, bridge 34 s).

## 2. Aspect-by-aspect

**Animation style / frame rate.** OBSERVED: 30 fps delivered; motion probe (`fpsprobe.py`, mean abs frame diff at 152x270): 99.9% of frames differ from the previous one in oKhoUx (99.4% elevator, 99.1% rematch) => animation is **full-rate motion, not on-twos**. Hard cuts essentially absent in lane videos: scene-detect (>0.35) found 0 cuts in bomb, ship, fire; 4 in elevator. Only the two lane-state events in oKhoUx (at 18.9 s and 26.3 s) produce frame-diff spikes. Mix of pose-to-pose ragdoll physics falls and cycle animation (run cycles). INFERRED: made as 2D vector/rig animation, possibly with physics-driven ragdolls (Rematch limbs stretch like rubber-hose with squash, persistent damage marks).

**Character modelling / rigging / software.** OBSERVED: stickman = circle head + tube limbs, solid hue per mindset, soft gradient and outer glow rim (lime #9BFF2E-ish, red, blue, yellow; exact hex not measured). Limbs bend with 1 joint per limb (elbow/knee) and visible joint rounding. No outlines on the lane stickmen; Rematch bruiser has thin dark outline and flat tone shading. INFERRED software: not measurable. Candidates: Unity/Unreal-style 2D runtime, After Effects with rig plugin (DUIK), Blender Grease Pencil / orthographic cameras, Spine/Rive, or stick-fight style physics tools. Evidence for **layered sets with real-time-looking light** (cones, glow) fits After Effects or a game engine; I cannot tell. The UI chips (progress bars, "HOLD TO SEPARATE" green progress UI, timers 00:44 -> 00:01) look game-like. no data on actual tool.

**Faces / lip sync.** OBSERVED: lane stickmen have **no faces and no mouths**; emotion is carried by pose, posture, and in-lane **caption bubbles** ("Easy! I've got this!", "Why won't it work?!", "HAHAHA!", "I don't need this arm anyway."). No lip sync needed. The Rematch (12-19) adds a **close-up face**: red head with white slit eyes, brow slashes, specular highlight (final shot "Again." at ~55-57 s). Mascot has white slit eyes.

**Body movement / physics.** OBSERVED: ragdoll falls (Obsession and Discipline fall under water in oKhoUx 8-12 s), chain physics (ankle shackle swings), rigid-body debris (bricks, planks, crates in bridge/ship/fire), dismemberment gag (Madness "I don't need this arm anyway", 11.6-13.3 s; Madness leaves a leg/arm and keeps going), burst particle debris. Fire flames are sprite cycles with glow. INFERRED: physics sim for debris, hand-keyed for hero actions.

**Camera / cinematography.** OBSERVED: lanes use **locked side-on cameras with slow horizontal pans** following the character (set scrolls), small zoom/punch-in when something happens (spark close-ups). Ship video rotates the whole set when the ship tilts (diagonal floors, from frame 0). Rematch has real camera work: **whip pans, punch-ins, push-ins, close-ups**; scene-detect >0.12 finds events at 1.4, 6.7, 8.2, 19.8, 21.1, 32.6, 45.8, 50.8, 51.2, 52.1, 56.0 s (~1 event / 4.4 s), tool shot-split gave 18 shots. Extreme close-up on Discipline's muscle inset when lifting the gate (gate video ~15 s).

**Environments.** OBSERVED, per video: flooded prison cell (brick wall tiles, hanging coat hanger, barred door, water), burning building (fire sprites, rubble, night city), shredder corridor (hazard stripes, steel, red glow), collapsing bridge (night sky, rope bridge, bats), falling elevator shaft (floor numbers FL xx, cable, sparks), spike corridor with gate, treasure vault (gold/bills), sinking ship (rotating interior, red emergency lights, green EXIT signs), train carriage (sunset windows). Rematch: grey concrete arena with cracked wall, debris triangles, perspective floor and floor-shadow ellipse. Backgrounds are **detailed enough to look 3D-ish** but are layered 2D with parallax (INFERRED).

**Lighting / shadows / reflections.** OBSERVED: low-key dark sets, each with one motivated colour (red alarm on ship/shredder, warm lamp in prison, gold glow on treasure, orange fire, sunset in train) + soft light cones (prison, spike corridor) + glowing rim on characters; water surface line in prison with partial reflection of the stickman (oKhoUx first frame: reflections under feet in water). Door-open light floods lanes warm yellow (oKhoUx 31-35 s). No ray tracing; shadow = flat dark ellipse (Rematch). INFERRED: compositing glow with additive/screen blend.

**Materials / textures.** OBSERVED: brick wall tile with 2-3 tone variation, concrete, wood plank, steel plate with scratches, ice cube (ship Discipline lane), gold coin piles. Characters are untextured gradient. Looks like hand-painted or procedurally-generated tiles (INFERRED).

**Rendering technique.** INFERRED: 2D composite; no motion blur on lanes except speed smears in Rematch. Delivery 1080x1920 30 fps; AV1 608x1080 sample bitrate ~0.44-0.92 Mbps (YouTube's re-encode).

**VFX / particles.** OBSERVED: sparks (elevator, spike gate), water splash, debris shards (cracks as vector lines in Rematch and gate wall), bat flock (bridge), screen "power-up" cards: black background + big outlined word **INSANITY** (green) or **MANIA** (red) or **PURPOSE** (white flash) for ~1 s (oKhoUx 18.9-20.1 s; bridge no; fire ~9 s MANIA, ~34 s PURPOSE; ship ~30 s; shredder INSANITY ~35 s; bomb ~16 s). These cards double as the **mid-video twist beat**.

**Transitions / editing cadence.** OBSERVED: lane videos are one continuous take each lane; "editing" is the state change at 18.9 and 26.3 s plus the title swap at the end. Rematch cadence ~4.4 s between camera events. Elevator uses pair cuts. Text bubbles pop for 0.7-1.7 s (oKhoUx subtitle table, 15 lines, 2.0-29.4 s) with hard in/out or type-on, white with black outline, yellow for emphasis words.

**Sound design + music sync.** OBSERVED/MEASURED: **no voiceover, no TTS in any of the 10** (rea-video voice ratio 0.04-0.05; vocals stem mean -19 dBFS is leakage of music; I listened to nothing, measured only). One **music bed** runs 0 to ~end in all: tempo 129.2 BPM (alternatives 64.6/258.4), C major per tool, beat grid identical across videos (0.453, 0.906, 1.37, 1.834, 2.299 s ...). I measured normalised cross-correlation of the first 20 s of the music stems vs oKhoUx at lag 0: hFXS 0.87, pA3 0.90, 5-CY 0.89, 34Tmf 0.90, gyo09 0.84, O9dy 0.84, Wwj 0.90, Rematch 0.61 => **the same backing track is reused in 9 of 10 Shorts** (the treasure video -F5r6R4B-1A is different: 114.8 BPM, corr 0.07). Genre not verified (tool says "stock library leaning", 63%); source unconfirmed. SFX are sparse (tool found only 2-3 hits per video; Rematch effects stem found 30 events): impacts/pops are mixed low. Mastering is **extremely hot**: integrated loudness **-3.8 to -4.2 LUFS** in 9 videos (limiter, peaks ~0 dBFS; oKhoUx measured peak +2.0 dBFS true-peak-ish) vs **-10.4 LUFS in the Rematch** (the one that changed). INFERRED: loud master is a retention tactic; YouTube does not normalise downward in the raw stream but the player attenuates.

**Narration.** none (observed). Story is told by lane action + in-scene caption bubbles + title/description. In description each mindset gets one sentence of strategy.

**Story structure and twist.** OBSERVED recurring script: (1) title poses a survival question, (2) all four start simultaneously with timer/hazard already active, (3) 0-8 s: Motivation "easy!" then fails, (4) mid (14-20 s): **power-up twist** card (Madness -> INSANITY / Obsession -> MANIA / Motivation -> PURPOSE), (5) 25-33 s: success/fail ranking labels per lane, (6) end card "WHICH ONE ARE YOU?" or "WHO PERFORMED BEST?". Fixed character logic: Motivation starts fast and quits; Discipline is methodical; Obsession brute force and relentless; Madness plays rule-breaking (mutilates itself, uses hazard against hazard). The 9.4M twist (12-04): Motivation quits, transforms into PURPOSE and saves 6 people while others rank by escape order ("Escaping First Isn't Winning").

**First 1-3 s hook.** OBSERVED: no intro/black; title visible in the very first frame, all four lanes already in action, hazard moving (water rising, shredder spinning, timer 00:44). The first caption/line appears at 2.0 s (oKhoUx "Stupid chain."). Rematch opens mid-fight with no title and a bruiser winding up (0-1 s), then a "OBSESSION - THE REMATCH" lockup at ~1.5 s.

**Retention techniques.** OBSERVED: (a) 4-way comparison forces re-watching to follow all lanes; (b) shared timer/progress bar (bridge red bar, bomb 00:44 -> 00:01); (c) ranking labels are withheld to the last third; (d) twist card at ~half; (e) end question as comment prompt (likes ~0.97%, comments 3,400 on 30.7M video, from yt-dlp 2026-12-19); (f) in-lane text keeps captions on-screen for those watching muted. INFERRED: the final "which one are you" drives comments/identification.

**Loops.** OBSERVED: no seamless loop in lane videos (ends on title swap/black); Rematch ends on "Again." (red face) which thematically loops to the opening punch; not seamless in pixels (end card at 56.0 s cut).

**Titles / descriptions / hashtags.** OBSERVED (yt-dlp): tags field empty in all (no meta tags). Titles: heavy "Motivation vs Discipline vs Obsession vs Madness: <hook>" for 12-01, 12-02, 12-09, 12-18 (the 3 biggest Shorts of the 4 use this template; the 12-04 9.4M one: "Escaping First Isn't Winning - Which Mindset Truly Won?"); question titles ("Would You Turn Back on a Sinking Ship?", "Who Reaches The Treasure Behind The Wall?"). All end with `#shorts` (except some). Every description = 2-4 lines recap of each mindset's strategy + question + the same 10-hashtag block: `#motivationvsdiscipline #selfimprovement #discipline #motivation #ego #animation #mindset #madness #animatedmotivation #stickman` (`#growth` extra on 11-29; `#obsession #stickman` variants on 12-19). Categories: Film & Animation. Description is not hooking by itself; SEO + question.

**Upload cadence / view patterns** (Varkynyt.json). 23 Shorts between 2026-11-13 and 2026-12-19: daily to 2x/day Nov 13-Dec 2 (about 1.0/day), then every 2-3 days (Dec 4, 9, 12, 15, 18, 19). Duration median 35 s (range 27-60 s); longer (49-60 s) more recent. Views: median 430,693; the 30.7M hit (12-02, 35 s, prison) is 51% of all channel views. Nov 13-26 batch median 404,168 views for 15 vids, vs median 3,086,822 for the 8 from 12-01. Variance is huge (5K to 30.7M): INFERRED browse-feed/test-and-expand behaviour; no analytics available (retention/AVD: **no data**).

## 3. Popular vs recent

| aspect | popular (12-02, 12-04, 12-01, 11-27, 11-29) | recent (12-09, 12-12, 12-15, 12-18, 12-19) |
|---|---|---|
| duration | 35-49 s (median 37) | 35-60 s (median 49) |
| layout | lanes (11-27 columns) | lanes; 12-19 full-frame fight |
| mascot | none on 11-27, 11-29, 12-01, 12-02; present from 12-04 | present in all lane videos; in 12-19 it is an in-scene cameo |
| sets | simple 2D, one prop idea | richer: rotating ship, sunset train, UI prompts, timers, rubble |
| power-up cards | MANIA/INSANITY/PURPOSE | same, plus mid-video secondary character (Purpose) |
| music | one reused 129 BPM bed (9 of 10 total) | same bed (12-19 mixed much quieter, -10.4 LUFS) |
| loudness | -3.8 to -4.2 LUFS | -3.8 to -3.9, 12-19 -10.4 |
| views | 1.3M-30.7M | 5K-4.2M (age-limited, 12-18 and 12-19 are < 2 days old) |
| risk | - | 12-12 at 60 s, 12-15 and 12-18 below the 12-04 peak; **format fatigue is possible but no retention data** |

## 4. rea-video evaluation

**Install state.** `D:/studio/venvs/reavideo/Scripts/rea-video` (v0.1.0). Models cached in `C:/Users/gabri/.cache/rea-video/models` (YuNet face model downloaded at first run). Works offline after that.

**Commands used (exact, per video):**
```
export PATH="/c/Users/gabri/Downloads/new/ffmpeg/bin:$PATH"
R=D:/studio/venvs/reavideo/Scripts/rea-video
$R --lang en survey <mp4> -o out/<id>              # only tried on oKhoUx (see below)
$R --lang en decompose <mp4> -o out/<id> --ocr-lang en
$R --lang en review out/<id>                       # writes review_tasks.json + review_answers.json
# I fill review_answers.json (script fill.py), labels must be anim_2d etc.
$R --lang en apply-review out/<id> --by claude-a6
$R --lang en summary out/<id>/breakdown.json
```
**Time / RAM (one job at a time, other agents running the same tool).** decompose wall times (timing.txt): oKhoUx 328 s (first run: model downloads), pA3 296 s, 5-CY 155 s, hFXS 193 s, 34Tmf 355 s, gyo09 227 s, O9dy 257 s, -F5r 189 s, Wwj 319 s, 4doU 326 s => total ~44 min for 10 videos (35-60 s each; roughly 4-8x real time). Peak RAM per tool process: 1.1-1.7 GB working set (observed with Get-Process; 3 tool processes of other agents ran concurrently, free RAM stayed ~9.7 GB of 32). Fine on this PC; CPU only.

**What worked.**
- Audio analysis: BPM/beat grid, music presence, loudness stats, stem separation (`stems/music.wav`) - this let me prove the music bed is the same across videos (cross-correlation I ran on the stems).
- Subtitle/caption timeline extraction with OCR (oKhoUx: 15 lines with timings, style, entrance type - correct against frames: "Stupid chain." 2.0 s etc.).
- Per-shot cuts when real cuts exist (Rematch -> 18 shots; elevator 4 shots).
- The `review` -> `apply-review` loop is usable by an agent that can see images; the final verdict then reads "2D animation 99-100%" with story/cast/aspect fields merged.
- Report packaging (VIDEO.md + video/*.md) is compact and token-cheap.

**What failed / limits.**
- **Classification without visual review is wrong for this channel.** Initial verdicts: code_render 35-72%, cg_3d 40-67%, ai_video 37-39% - none said 2D animation (confidence 0.35-0.72). The tool says itself that 2D animation cannot be measured. It would have misled any pipeline that trusted it.
- **Split-screen lanes are one shot**: with four lanes the tool reports 1 shot / 1 cast; the in-lane events at 18.9 s and 26.3 s are not cut points. No per-lane analysis.
- **Sound effects**: found 2-3 hits/video but the audible per-hit sounds are not classified ("pop", "—" for on-screen event), many quiet SFX are probably missed (tool itself says so).
- **Music source**: "stock library leaning 63%" is a prior, not evidence; the tool cannot know it is the same track across videos.
- No VLM configured: the `survey` path (5+ rounds of image-answer JSON per video) is too heavy for 10 videos. I did survey round 1 on oKhoUx, then skipped it; decompose alone cuts by pixel detector and the survey is not required.
- `--lang en` OK. `--ocr-lang en` reads captions; coloured-lane header chips were counted as 'text labels' (48 in pA3), noise.
- Hot loudness: tool reports -5.5 dBFS RMS/0 dBFS peak but not LUFS; I measured LUFS with ffmpeg ebur128.
- The tool treats review labels strictly (`anim_2d`, not `animation_2d`; first apply-review skipped my shot until I corrected).

**Verdict.** rea-video is good as an automated *audio + packaging + cut-list extractor* and as a structured notebook for a seeing agent; it is not a source of truth for "how was it made" on stylised 2D content. Use ffmpeg probes (fps, loudness) and contact sheets in parallel.

## 5. Top 10 reproducible techniques (with parameters)

1. **Lane format**: 1080x1920 canvas; top 0-13% title (2 lines, 1st white, 2nd orange `#FF9F1C`-ish, heavy outline); lanes y 13%-90%, 4 equal rows ~19% each, coloured header chip (`MADNESS #9BFF2E`, `OBSESSION #FF3B4A`, `DISCIPLINE #3A7BFF`, `MOTIVATION #FFC21A`, approximate), bottom 8-10% empty. Colours observed, hex estimated by eye.
2. **Same hazard, 4 behaviours**: one set rebuilt in 4 instances (Remotion `<Series>` with lane component taking a "mindset" param); each lane animates the same timeline beats (start, fail/plan, twist, finish).
3. **Hook frame 0**: title visible, hazard active (timer, water level), first caption at 2.0 s; no intro.
4. **Power-up card twist at 45-55% runtime**: ~1 s black card, 2-3 word outlined word (INSANITY / MANIA / PURPOSE), then character appears as black body with coloured outline (glow). Also used as "secondary lane colour change" (2 lanes).
5. **Ranking labels** appended to lane header chips when a lane finishes (1ST/2ND/3RD, "N SAVED"); end state words; final title swap to "WHICH ONE ARE YOU?" (YOU? orange) at ~34 s.
6. **Silent narration, caption bubbles**: 0.7-1.7 s lines, 20-31 px caption height at 608px sample (2.0-2.9% of frame height), white with black stroke; keywords yellow; hard-in/hard-out or type-on; one line each ~2-3 s.
7. **Reused 129 BPM music bed starting at 0**, mixed hot (-3.8 LUFS); ours should target -14 LUFS per CLAUDE.md; keep the *beat-locked* idea (twist on bar boundary: at 129.2 BPM a bar = 1.858 s, 4 bars = 7.43 s; their twist at 18.9 s = bar 10.2 - not clearly locked; **not verified**).
8. **Continuous scrolling side-on camera per lane**, no cuts; subtle zoom/punch-in on impacts; ship tilt = rotate whole lane group (diagonal floors).
9. **Physics-driven props**: debris/rubble pieces as rigid polygons, planks falling, flames as sprite loops with additive glow; ragdoll for failed characters, `spring()` squash on landings; dismemberment gag (Madness).
10. **Packaging**: title `Motivation vs Discipline vs Obsession vs Madness: <scenario>` (or a question), `#shorts`, fixed 10-hashtag block (`#motivationvsdiscipline #selfimprovement #discipline #motivation #ego #animation #mindset #madness #animatedmotivation #stickman`), 2-4 line recap per mindset + a question at the end of the description; category Film & Animation; 35-49 s sweet spot among their hits.
(Recent evolution to try: Rematch-style single-scene anime fight with whip-pan camera, white slit-eye close-up, "Again." loop line; ~4.4 s per camera event; mix -10 LUFS.)

## 6. Per-video OBSERVED log (short)

- oKhoUx 12-02 prison: chain on ankle, water rising; Madness mutilates, Discipline uses hanger and drowns, Motivation greys out (quits ~15 s); INSANITY card 18.9 s; key found, door light 31 s; end labels INSANITY 2ND, MANIA/OBSESSION 3RD, DISCIPLINE 1ST (only Discipline reaches it first). Hook: title + 4 lanes frame 0.
- pA3 12-04 fire: MANIA 1ST, Madness 2nd, Discipline 3rd "1 SAVED", PURPOSE "6 SAVED".
- hFXS 12-09 shredder: INSANITY jams the machine with a metal bar; 1ST Obsession, 2ND Discipline, 3RD Motivation.
- 5-CY 12-01 bridge: red progress bars under lanes, bats, guard gate "You're not allowed through yet." end states.
- 34Tmf 11-27 elevator: vertical columns, 2-up cuts, sparks, result words CRUSHED/ALIVE.
- gyo09 12-12 ship: rotating set, opening caption "Let's see what they've learned." (0-1 s), Purpose again, 60 s.
- O9dy 12-15 gate: spike wall + gate; Mania card "I MUST get through!"; end "WHO PERFORMED BEST?".
- -F5r 11-29 treasure: different music (114.8 BPM); wall cracks as black vein lines; no mascot.
- Wwj 12-18 bomb: shared countdown 00:44 -> 00:01; UI prompts; sunset train windows.
- 4doU 12-19 rematch: new anime-fight format, 18 tool shots, hard camera moves, white slit-eye mascot says "You won. Rest."

## 7. Gaps and uncertainty

- Software/engine: no data (no behind-the-scenes, no metadata; YouTube tags empty). Everything about rigs/tools is INFERRED.
- Genre of the music bed unverified (I did not listen; measured only BPM/correlation). "Phonk" is not established; tool says stock-library (63%, weak prior). Track identity/licence: no data. Their rights status is unknown.
- Retention/AVD, CTR, traffic sources: no data (no Studio access). Reasons for the 30.7M outlier are INFERRED (prison scenario + Madness mutilation gag + 35 s length), not proven.
- 12-18 and 12-19 are < 2 days old: their views cannot be compared. The new Rematch format's performance is unknown.
- Hex colours estimated from sheets, not sampled. Sample videos are AV1 608x1080 (YouTube re-encode), so fine texture detail and original resolution are lost.
- Lane header text, caption sizes are from a 608-px-wide copy.
- rea-video survey rounds not performed for 9 of 10 videos; scene detection is pixel-based. Review text (descriptions) is mine, from contact sheets at ~0.25-0.3 fps and a few full frames; fast action between samples was not inspected frame by frame, except oKhoUx and the Rematch spot frames (9.5 s, 20 s).
- No claim of "frame-by-frame" analysis beyond motion statistics: I did not step through frames.

Artifacts: `D:/studio/research/agents/a6/` (out/<id>/report.html, VIDEO.md, review_answers.json, sheets/*.jpg contact sheets, timing.txt, fpsprobe.py, fill.py).
