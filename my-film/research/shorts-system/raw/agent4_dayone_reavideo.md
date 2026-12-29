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
