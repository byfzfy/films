# Varkynyt: analysis (collected 2026-12-19)
Channel @Varkynyt. 23 Shorts in 37 days (metadata via yt-dlp). 10 Shorts analysed (5 most recent + 5 most popular, all downloaded; files are 608x1080 AV1 re-encodes so fine detail is limited). Method A = manual protocol (agent 5), Method B = rea-video (agent 6).

## Synthesis (both agents agree)
- **It is not 3D.** All 10 are flat 2D stickman animation with glow, gradient figures and painted backdrops; the newest (12-19 "The Rematch") is a cel/anime-style 2D fight. rea-video's own verdicts (3D, code render, AI video at 35-72%) were wrong on all 10 until frames were reviewed.
- **Fixed template:** title block in the top ~13%, four stacked lanes (Madness `#A0E920`, Obsession `#FC3436`, Discipline `#317BFF`, Motivation `#FFC117`, hex read by eye) living through one hazard at the same time, black bar at the bottom ~8%; almost no cuts; motion at true 30 fps, no on-twos. Title and running hazard on screen from frame 0. No voice-over; text is short caption bubbles. Mid-video ~1 s black "power-up" card (INSANITY / MANIA / PURPOSE) as the twist; ranking labels; end card "WHICH ONE ARE YOU?".
- **Hit anatomy (Prison, 2026-12-02, 30.75M views, ~half of the 60.5M total):** no description text, only hashtags; music drop at 4.62 s, transformation card at 18.9 s, door-open payoff at 26.3 s. Does not loop. Only the 35 s Shorts hit big; a 60 s ship video got 1.25M.
- **Music:** the same ~129.2 BPM bed from t=0 in 9 of 10 videos (stem correlation 0.84-0.94 vs the hit), 48-53% of energy below 80 Hz; one video uses a different track (114.8 BPM). Genre/source not confirmed (measured, not listened).
- **Loudness:** 9 of 10 at -3.8 to -4.2 LUFS, true peaks to +2 dBFS (clipped). Do NOT copy: we master at -14 LUFS / -1 dBTP. Rematch is -10.4 LUFS.
- **Packaging:** the 3 biggest hits share the title template "Motivation vs Discipline vs Obsession vs Madness: <scenario>"; tags empty; every description ends with the same 10-hashtag block. Median 430,693 views across 23 Shorts.
- Only 2 of 10 loop seamlessly. The 12-19 Rematch breaks the template (single full-frame cinematic, "Again." cliffhanger; 5,325 views at collection, too young to judge).
- **Gaps:** software/engine, retention, velocity, music source, hex colours (by eye), event times +-1 s.

## Agent verdict on tools
rea-video decompose 155-355 s per video, 1.1-1.7 GB RAM each, 44 min total; good for audio/captions/cut lists, cannot see split-screen lanes (reports one shot) and misclassifies 2D styles.

---
# Appendix A: Agent 5 report (method A, verbatim)
# Agent 5 - Varkyn ("Varkynyt") - Method A (manual forensic: ffprobe/ffmpeg/librosa/eyes)
Collected 2026-12-19. Work dir: D:/studio/research/agents/a5/ (contact sheets `*/combo.png`, `vid_stats.json`, `audio_stats.json`, scripts an.py/au.py/cor.py/drop.py).
Labels: OBSERVED = measured/seen in the file (video + time). INFERRED = my reasoning. NO DATA = not obtainable free.
Source files are 608x1080 AV1 + Opus downloads (not the original 1080x1920 master), 30 fps CFR.

## 0. Correction to the brief (most important)
The brief says "3D-looking, real 3D". **OBSERVED: it is NOT 3D.** All 10 videos are flat 2D vector-style stick-figure animation (round-head stickmen, glow outlines, gradient shading, painted/vector backgrounds, soft light cones). No perspective camera, no mesh shading, no PBR reflections. Water "reflection" = mirrored flipped copy of the figure under a wavy white waterline (oKho 12 s). Probable tools (INFERRED): 2D rig/skeletal engine (Unity/Godot 2D, Spine/Unity, or Blender Grease Pencil/2D) + After-Effects-style compositing; ragdoll-like physics for falling/crate/debris (INFERRED from 2D rigid-body look). AI-video: not indicated (clean geometry, deterministic repeated assets, consistent identity). The newest video (4doUL4m, 2026-12-19) is also 2D but with a much more cinematic, hand-animated "anime-inspired" look (see 6).
Channel name on YouTube is "Varkyn" (handle @Varkynyt). Subs 65000 (source: selection.json, 2026-12-19).

## 1. Dataset (source: selection.json + Varkynyt.json, 2026-12-19; likes/comments from yt-dlp same day)
| date | id | title (short) | dur | views | likes | comm | setting |
|---|---|---|---|---|---|---|---|
|11-27|34TmfBZfnHY|Trapped in a Falling Elevator|36.7|2,024,697|NA|315|elevator shaft|
|11-29|-F5r6R4B-1A|Who Reaches The Treasure Behind The Wall?|38.5|1,331,247|17,750|470|wall + treasure, hammers|
|12-01|5-CYiHu6ibU|...Falling Bridge. Who makes it out?|35.6|4,260,480|54,157|622|rope bridge|
|12-02|oKhoUx_J-KQ|MvDvOvM: Who Escapes First?|35.0|**30,750,086**|298,066|3,400|prison|
|12-04|pA3OAR7Aee8|Escaping First Isn't Winning - Which Mindset Truly Won?|48.5|9,475,241|169,483|2,000|burning building|
|12-09|hFXSsazuXYw|MvDvOvM: The Shredder|41.8|4,245,923|52,064|647|shredder corridor|
|12-12|gyo09AhZfVc|Would You Turn Back on a Sinking Ship?|59.8|1,247,662|27,440|585|ship|
|12-15|O9dyrnjhzUQ|The Gate Only Opens Once. Who Walks Through First?|35.0|1,927,722|24,234|564|gate + spikes|
|12-18|WwjB05wJZ6Y|MvDvOvM: Who Survives The Bomb?|48.5|267,167|4,178|104|train + bomb|
|12-19|4doUL4m-5BM|Obsessions Training: The Rematch|56.6|5,325 (hours old)|235|31|boxing/arena, single hero|
Like rate: oKho 0.97%, pA3O 1.79%, hFXS 1.23%, O9dy 1.26%, WwjB 1.56%, -F5r 1.33%. (computed from yt-dlp 2026-12-19)
Cadence (23 Shorts, Varkynyt.json): first in window 2026-11-13, last 12-19: 23 Shorts in 37 days = ~0.62/day, bursts of 2/day (11-17, 11-19, 11-29). Views (all 23): median ~430k; range 5.3k (new) to 30.75M. Only 3 of 23 >5M. Hit chain: 11-27 (2.0M) -> 12-01 (4.3M) -> 12-02 (30.75M) -> 12-04 (9.5M, "follow-up/part 2" of the hit). After the hit, 3 following uploads 1.2-4.2M then 267k (12-18). The 12-18 video fell off a lot (267k at 1 day, same template as the hit) - NO DATA on why (could be age: 1 day old; INFERRED not necessarily failure).
Evolution of titles (OBSERVED): Nov: "Motivation vs Ego vs Obsession vs Discipline", "Digging for Buried Treasure, Who Gets There First?" (trait list + goal). Late Nov-Dec: template "Motivation vs Discipline vs Obsession vs Madness: <Scenario>. Who ...?" 4 times; plus question-hook titles w/o trait list ("Would You Turn Back on a Sinking Ship?"). Always `#shorts`; one adds `#varkyn`.
Metadata: tags field EMPTY on all checked (yt-dlp tags = []). Description (OBSERVED): 3-6 lines of plot summary naming each trait's strategy, ends with a question ("Which one are you?" / "Who would you trust on the train?"), then the SAME hashtag block: `#motivationvsdiscipline #selfimprovement #discipline #motivation #ego #animation #mindset #madness #animatedmotivation #stickman` (+`#growth` once, +`#obsession` on the rematch). 34Tm/5-CY/oKho have description = hashtags only (the 30.75M hit has NO prose description). Category: Film & Animation.

## 2. Format & layout (OBSERVED, oKhoUx first frame; same in all 9 "grid" videos)
- Canvas 9:16. Layout in 1080-px-high units (x = same ratio): top title block y 0-~140 (13%) on near-black #04050e; **4 horizontal lanes**, each ~213 px high (y 140-352, 352-565, 565-778, 778-990), thin 1-2 px divider lines; bottom ~90 px (8%) pure black #000000 (reserved for the Shorts UI).
- Lane order top->bottom: Madness (lime #a0e920), Obsession (red #fc3436), Discipline (blue #317bff), Motivation (amber #ffc117). Small dot + ALL-CAPS label top-left of each lane in the trait colour (sampled from figure fill; labels use the same colours).
- Title: 2 lines, bold geometric sans (looks like Montserrat/Inter ExtraBold, not a hand font), line 1 white, line 2 orange (#ff9a1f-ish, sampled pixel was antialiased) with black outline/drop shadow, centred y~50-100 px. Present from frame 0 in the whole video. Later videos add a small "VARKYN" watermark + black stick logo top-right (from 12-04 on).
- Subtitles: small white sans text with dark stroke, near the speaking figure inside the lane (not bottom). Character "dialogue" in first person ("Easy! I've got this!", "I don't need this arm anyway.", "Stop. Think."). Trait-coloured captions for the transformation moments.
- End card (last ~1.5 s): title swaps to "WHICH ONE ARE YOU?" with "YOU?" in yellow/orange; lane labels gain rank badges ("INSANITY - 2ND", "MANIA - 3RD", "DISCIPLINE - 1ST").
- 4 simultaneous parallel timelines = the whole concept: same scenario, four behaviours, viewer compares. (INFERRED: each lane is a separate camera/scene render of the same set with a different performance, composited as 4 crops.)
- Newest video 4doUL4m breaks the template (see 6).

## 3. Per-video structure and cut cadence (OBSERVED unless stated; times from frame-diff + contact sheets)
The grid videos have almost NO editorial cuts (ffmpeg scene>0.25: 0-4 hits; 76x135 frame-diff spikes >12: only at transformation flashes). Cadence is **continuous action in 4 lanes with ~8-12 "events" per video**, not cutting. Event rhythm ~ every 3-5 s one lane does something dramatic.
**Hit oKho (35.0 s, 1050 f):**
- 0-4.6 s: intro; music low-passed/quiet (-12 dB RMS per second), title already on, four stickmen standing then start pulling chain (hook = visible peril from f0 + the question).
- 4.62 s: music "drop" (+12.3 dB RMS jump). Bass-onsets start at 5.1 s. First dialogue caption ~2.5-4 s ("Stupid chain."), Motivation "Easy! I've got this!" ~5.5 s.
- 5-18 s: parallel attempts; chains, water rising (waterline mesh animates; lane colour desaturates to GREY when a trait "fails/quits" - Motivation turns grey at ~9 s and stays grey until the end).
- 12 s: Madness "I don't need this arm anyway." (self-mutilation joke), Obsession smashes chain -> dust puff + crack lines.
- 18.8-18.9 s: **transformation beat**: music dips (-1.7 dB step) while lanes cut to BLACK with giant neon-outline word ("INSANITY" for Madness, "MANIA" for Obsession) and the figure becomes an outline-only glowing version (black fill, neon stroke). Video frame diff spike at 18.87 s. 
- 26.3 s: door opens - hard cut/flash (diff spikes at 26.30/26.37) to warm yellow light spilling from door; ranks assigned.
- 26.4-33.5 s: payoff: Discipline 1st, Insanity 2nd, Mania 3rd, Motivation grey/fell.
- ~33.5-35.0: end card "WHICH ONE ARE YOU?" (last 1.5 s). Ends hard on card; first/last frame diff = 31 (not a loop).
Other grid videos follow the same skeleton (duration 35-49 s): problem scenario setup -> parallel attempts -> trait quits (grey) -> at ~60% a transformation (Madness->Insanity black card, Obsession->Mania, Motivation->Purpose in 12-04 with white flash + glowing-white figure that saves 6 people) -> escape/outcome -> end card.
Cut times (frame diff >12 at 76x135): 5-CY 26.8, 29.9; pA3O 11.43 (Purpose/ flash), 33.9; hFXS 29.83 (Insanity black card); gyo0 36.47 (Purpose white flash); O9dy 0.5-0.73 (zoom stutter into cracked gate, "snap zooms" on the title/impact); WwjB 0.6 and 48.0.
**Elevator 34Tm (36.7 s)**: cold open with NO title: snapping cable close-up + white starburst impact in f0-0.7 s (rapid diffs 0.53-1.07 s), then the 4-lane title "WHO SURVIVES THE FALL?" appears ~2.7 s. Last frame == first frame (diff 1.53) = **seamless loop**. Layout here is 4 vertical columns not horizontal lanes (4 elevators side by side), and from 11 s the camera is full-lane close-ups.
**Treasure wall -F5r (38.5 s)**: first/last frame near-identical (diff 0.75) -> loop: ends on the starting title card/pose.
**gyo0 (59.8 s, longest of the grid format)**: whole ship rotates in lanes (tilt ~20-45 deg), crates slide (physics), glass-water bursts; at ~36.5 s Purpose flash; underwater second half. Retention was lower (1.25M).
Titles' "slow second half": longer videos (48-60 s) did worse than 35 s (30.75M@35 s, 4.26M@36 s, 4.25M@42 s, 1.93M@35 s, 1.25M@60 s) - but confounded by scenario and date (INFERRED weak).

## 4. Animation, rig, motion (OBSERVED + INFERRED)
- **Frame rate of motion: true 30 fps** (consecutive-frame duplicate fraction 0.0-6%, meandiff per frame 0.8-8 on 0-255 gray). NOT animation on twos. 
- Character: stickman: sphere head, tapered/fat limbs ("noodle" 2-segment limbs), thickness varies slightly (the lime Madness in oKho 0-1 s has ~7 px limbs at 608 px width), gradient-shaded fill with a pale highlight and a soft darker rim; dark outline absent on main four, present on white "passengers/crowd" grey extras (WwjB, pA3O) who are flat grey stickmen = crowd rig reuse.
- Faces: **no mouths, no eyes on the main four** (dot-less heads), emotion is carried by pose + captions. The only face is the "Varkyn" black logo stick (white slit eyes) and, in the 12-19 video, red hero with white slit eyes + brow slash scars (close-up "Again." frame 56 s).
- Lip sync: none (no mouths; no voice). 
- Motion style: clean physically plausible: run cycle with lean, kneel, crawl, lift; impacts have squash-less rigid hits + particles (sparks, dust, debris), screen-space chain physics (verlet-looking chain in oKho 8-12 s), water waves animated lines, ragdoll fall on death.
- Physics (OBSERVED): chain links, hammer swings, boxes sliding down tilted ship deck, crate stacking in fire, bridge planks breaking with rope. Rigid-body 2D engine (INFERRED Box2D/Unity 2D/Godot). 
- Transformation VFX: black card + glowing outline-only figure (neon stroke, black fill), huge title word with same outline; flicker/glitch (chromatic RGB split at WwjB ~16 s). 
- VFX particles: sparks (elevator/shredder), dust puffs + crack decals (prison wall), embers+fire (burning), bubbles (underwater), light-cone volumetrics (fake: soft white gradient triangle with alpha), radial white starburst (elevator 0.7 s), motion trails on fast runs (WwjB 0.1 s "speed blur trail").
## 5. Environment, light, materials, render look
- Each scenario = a 2D side-view "diorama" strip (prison brick wall with chain/hanger/pipe waterfall, rope bridge over abyss, burning office, shredder corridor, spike gate, tilted ship, train carriage with sunset window). One set per video, ~8-12 hand-placed props. Parallax is minimal; camera is **locked side view** inside each lane with occasional 1.2-2.5x slow pushes/zooms (O9dy zoom on the gate; elevator shaft vertical scroll).
- Palette: desaturated dark blue-grey base (wall #272735, bg #04050e) with ONE saturated trait colour + warm practical lights (orange bulb, fire, sunset, yellow door glow #ffe27a-ish). Value: luma mean ~21-47/255 (dark); the new video 62/255.
- Light: fake volumetric cones, glow around lamps, additive bloom on neon figures, rim-light (water surface line), warm bounce when door opens. Shadows: soft contact blobs (none under extras). Reflections: mirrored figure copy in water.
- Materials: painted brick texture with subtle noise/crack decals; no PBR. 
## 6. The 12-19 video "The Rematch" (format shift) - OBSERVED
56.6 s, 1697 f, AV1; **single full-frame 9:16 scene, no grid, no title block** ("OBSESSION" tag with arrow in the first second, "THE REMATCH" card at ~5 s), red hero stickman with scar marks vs a grey armoured "Bruiser" (black mitts, visor, gold-accent "upgrade" armour in 2nd half, glowing floor ring, wireframe/hologram "analysis" overlay at ~11 s). Real cinematography: dolly/handheld close-ups, camera shake, impact frames with white slash VFX, cracked wall/rubble particles, depth of field (blurred BG, fg red edge in "r_20" shot), speed lines, 100+ frame-diff spikes = rapid cuts: **>130 high-motion frames between 7-14 s and 41-49 s** (cut cluster 9.2-14.9 s = ~35 cuts/frames flagged). Text beats: "You won. Rest." (VARKYN logo stick) -> "Level 11..." -> "Again." extreme close-up with white slit eyes (cliffhanger/loop concept, last frame black). Audio mix much quieter and dynamic (-10.4 LUFS vs ~-3.9; RMS swings -22..-7 dB) and same music track at lower level (corr 0.615 to the shared bed). Views at time of capture 5,325 (hours old; NO DATA to compare).
INFERRED: channel is testing a story/anime episodic format (series "Obsession" with levels) as follow-up to the viral trait-battle. Higher production cost.

## 7. Sound (OBSERVED, librosa/ebur128)
- **All 8 of 9 grid-videos share the SAME music bed, sample-aligned from t=0** (waveform correlation vs hit 0.884-0.942, lag 0.000 s; -F5r (11-29) is a different track, tempo 117.5 bpm, corr -0.006). Dec 19 video: same bed at lower gain (corr 0.615). So one purchased/produced loop reused for 3 weeks.
- Tempo 129.2 BPM (beat 0.4644 s; bar 1.858 s; half-time feel possible - INFERRED electronic/phonk-ish bass music; heavy sub energy: 48-53% of spectral energy < 80 Hz, only 0.1% > 8 kHz => dark, muffled, 808/bass-heavy, sidechain-pumpy).
- Structure: 0-4.6 s quiet filtered intro; **drop at 4.62 s (+12.3 dB)**; small dips at 18.76 s and 32.88 s (-1.7 dB) timed to the transformation black card and to the final act; ends ~-8 to -10 dB fade at last 1-2 s.
- Loudness: integrated **-3.8 to -4.2 LUFS** (extremely loud/clipped; true peak +1.9...+2.5 dBFS = over 0 dBTP) on all 9 grid videos; LRA 0.9-2.6 LU. The rematch: -10.4 LUFS, LRA 4.3, peak +1.3 dBFS. YouTube normalises down; a -4 LUFS master gets turned down ~10 dB.
- Voice: **NO narration or character voices detected** (captions deliver all dialogue; no mouths). INFERRED (could not "listen"; corr 0.9 to a pure music bed leaves little room for speech).
- SFX: present (impact thuds, sparks, water, "whoosh") layered over the bed - residual energy ~10-15% (corr 0.89-0.94). Mixed with music, not separated (NO DATA on library).
- Onset rate 2.2-3.8 /s.
- Music-to-picture: transformation card (18.87 s) coincides with the dip at 18.76 s; the drop at 4.62 s coincides with the first visible "action" (figures start pulling at 4-5 s). Cuts not strictly on the beat grid in sampled events (18.87 s = beat index 40.6, 26.3 s = 56.6) - i.e. **not beat-quantised** (OBSERVED weak: 2-3 points).

## 8. Hook & retention techniques (OBSERVED unless marked)
1. Title text is the hook and promise from frame 0 ("WHO ESCAPES PRISON?"), a question with 4 contestants visible: viewer's own prediction -> "which one is me?" 
2. Immediate peril + motion in the first second (chain, rising water, cable snapping, fire).
3. Split-screen of four parallel results = rewatch value (you cannot watch four lanes at once) -> replays, comment fights (3,400 comments on hit; pinned-style ranking debate) (INFERRED).
4. Personified traits with fixed colours + labels = instantly readable "characters" with no voice/no language (global audience).
5. Mid-video escalation + twist: trait "quits" (greys out) / "transforms" (neon outline + black flash) at ~50-60% of runtime.
6. End card question "WHICH ONE ARE YOU?" with rank badges -> comment prompt; "Escaping First Isn't Winning" 12-04 turns it into a moral twist (Purpose saves 6) = best like-rate (1.79%).
7. Seamless loop on 2/10 (34Tm, -F5r), not the hit.
8. Same music track for all: audio "brand" + aligned drop at ~4.6 s.
9. Series title template + #motivationvsdiscipline hashtag block => algorithmic clustering (INFERRED).
## 9. Series/production-reuse implications (INFERRED, strong)
- Production is **templated**: one 4-lane compositor, one palette, one type system, one music bed, stock stickman rig with 4 skins, one "scenario diorama" per video. Cost per video is the diorama + 4 performances. Reusable: lane grid, label/rank system, transformation card, grey-out shader, crowd extras, water, fire, chain, debris.
- Scenario list indicates disaster/escape-room ideas; every scenario has one "mechanical gimmick" per trait that expresses its personality (Discipline uses the environment, Obsession brute-forces, Madness inverts, Motivation quits).
- Weak spots: audio is clipped at -4 LUFS; same track = Content-ID/fatigue risk; descriptions inconsistent; tags empty.
## 10. Top 10 reproducible techniques (parameters @30 fps)
1. **4-lane split canvas 1080x1920**: title safe block 0-250 px (13%), lanes at y=250,630,1010,1390 each 380 px tall (4x380=1520), bottom 150 px black (8%). Trait colours Madness #A0E920, Obsession #FC3436, Discipline #317BFF, Motivation #FFC117; bg #04050E; wall #272735. (derived from 1080-high measurements x1.78).
2. Title from frame 0: 2 lines, ExtraBold sans, line 1 white, line 2 orange (#FF9A1F), stroke 6 px black; swap to "WHICH ONE ARE YOU?" for the last 45 f (1.5 s) with yellow keyword and rank badges.
3. Event grid: no scene cuts; one "event" every 90-150 f (3-5 s); 8-12 events per 35 s; peak "transformation" at ~55-60% (f 570-600 of 1050): 12-frame black flash + glowing outline figure + 120-px outline word.
4. Quit/fail = desaturate lane to grey (saturation 0.0, value 0.55) over 12-20 f and keep grey.
5. True 30 fps motion (no "on twos"); physics-based chain/crate/debris via Rapier/Box2D; impact = 3-5 f hit-stop + dust puff + crack decal.
6. Music: single 129-130 bpm bass-heavy loop, 4.6 s filtered intro (~-12 dB) then drop at f138 (4.6 s = 10 beats @129.2) + dips at 18.8 s and 32.9 s; keep brand-consistent but vary track (we have licensed phonk MP3 from director).
7. Loudness: they run -4 LUFS clipped (do NOT copy). Use -14 LUFS / -1 dBTP per our CLAUDE.md; the perceived loudness on YouTube will be the same after normalisation.
8. Captions: first-person 1-3-word quips in-lane, 24-30 px at 608 wide (~44 px at 1080), white with 3 px black stroke, 20-45 f display; trait-coloured for transformations.
9. Hook: peril + title in frame 0; first movement within 5-8 f; first caption by 60-75 f; drop at 4.6 s.
10. Series title template: "<Trait A> vs <B> vs <C> vs <D>: <Scenario>. Who ...?" or question-only ("Would You Turn Back on a Sinking Ship?") + `#shorts`; fixed hashtag block of 10; description 3-5 lines with each trait's strategy + question; leave no tags (they did) or add 5-8 tags (we should).
Bonus (new format): single-hero cinematic with 30-40 cuts/pushes in action clusters, impact-frame slash, hologram overlay, "Level N" cliffhanger; mix -10 LUFS.
## 11. What we can build in Blender / Three.js / Remotion
- Remotion: 4-lane grid compositor (4 `<Sequence>` each in a clipped 380 px div), title/rank/caption components, transformation card, grey-out filter (`filter: saturate(0)`), end card; deterministic timeline JSON per video; `@remotion/media` Audio with music bed + SFX; fits our existing toon.tsx kit.
- Three.js/R3F (ortho camera, MeshToonMaterial/rim shader, outline shader) for the diorama and capsule-limb stick figures with AnimationMixer or procedural IK; Rapier for chains, crates, ragdoll, debris; bloom + glow for neon outlines; deterministic by `useCurrentFrame`. Great fit since Varkyn is 2D-look (cheaper than real 3D).
- Blender: build once a stickman rig (spheres + tapered capsules, Rigify-lite) and export GLB with mocap-style cycles (run, crawl, lift, fall); bake water/fire sprites; 2D-in-3D look possible via Grease Pencil if we want painted style for the "cinematic" format. 
- Our twist: our own cast/colours, our own scenarios; keep the proven grid mechanic but add a voice/narration or a loop ending to differentiate (no loop on their hit; no voice at all). Per CLAUDE.md we use dark cartoon look + Kokoro voice; the stickman grid fits `stickman-rivalry-shorts` skill.
## 12. Gaps and uncertainty
- Downloads are 608x1080 AV1 (not master): cannot measure true render resolution, noise, exact font; colours sampled with compression error (title orange sample failed on antialias).
- I cannot listen: speech/narration absence and SFX types are INFERRED from spectral/correlation analysis. Did not separate stems.
- Engine/software (Unity/Godot/Blender/AE) = INFERRED from look only; no metadata (AV1 re-encode strips).
- View velocity (views per hour) and retention graphs: NO DATA. Subscriber/view growth per video unknown; hit 30.75M causes unknown (INFERRED: prison setting + first-ever "Who Escapes" title + the 4-lane format + loop of comments).
- The 23-Shorts list gives only title/views/duration/date; shorts older than 11-13 not collected; "popular" ranking uses current views.
- Scene-cut detection is weak on these videos because of continuous motion; event times came from contact sheets (0.5 s spacing first 5 s, 2 s after) so +/-1 s.
- The Dec 19 video's performance is too early to judge format shift.


---
# Appendix B: Agent 6 report (rea-video, verbatim)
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
