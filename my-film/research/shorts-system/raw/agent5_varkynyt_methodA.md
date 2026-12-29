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
