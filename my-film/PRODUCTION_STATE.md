# RESUME HERE (2026-12-23, afternoon)

Never upload or publish. Nothing below has been published by the assistant.

1. **Long video "What If You Fell Up One Second Longer Every Day?"** (`fallup`): finished, all checks passed, sent to the director, not published. `out/fallup-final/`. Master copy `D:/studio/fallup/final6.mp4`.
2. **Strength Short**: finished, sent, not published. `out/strength-final/`.
3. **Mommy episode 1** (`underbed`): finished, sent, not published. `out/underbed-final/`. The second show (people, storytime) exists on paper only.
4. **Shadow Short** (`shadow2`): finished. `out/shadow-final/`.
5. **Website StudioCraft** (`studio/web`, port 4860): tests `studio/web/test/{research,remote,run,live,edit,make,match,refs}.mjs`; `remote` fails when it runs next to the others. Do not edit website files while they run.
6. **ChatGPT**: works on this PC. The public door (port 4861) is off; opening it needs the director's yes.
7. **Research** (2026-12-23): `studio/web/lib/{sources,market,research,evidence,daily}.mjs`. Windows task "StudioCraft daily research" runs `studio/web/daily.mjs` at 4:00 (log `D:/studio/web-data/daily.log`, reports `studio/knowledge/daily/`). The only full run so far was on 2026-12-23 at 15:35; no run at 4:00 had happened when this was written (2026-12-23, 23:40). Free sources only; vidIQ has 4 credits until 2027-01-15.

---

# OLDER (2026-12-22, 20:58): Shadow Short, final version

The app was reopened while two jobs were running. Check first whether they are still alive or finished; do not start a second copy.
1. **Final render, 1080x1920, 60 fps.** About 2406 pictures were in the newest shot folders when this was written. Same command continues where it stopped (finished pictures are kept):
   `python -X utf8 studio/render/render.py shadow2 production --out D:/studio/sh2/final/FINAL_SHORT.mp4`
2. **Blind test v8 against v9** of six scenes (fire, timer, noon, eyes, face, blow). Clips `D:/studio/sh2/p9/pair/*_o.mp4` and `*_n.mp4`, result `D:/studio/sh2/p9/pair/result.json`. Missing scenes: run `studio/tools/pair_review.mjs` again for those only, with another output file.
3. Then: `studio/editor/qc.py`, `studio/tools/retention.py`, `scripts/hook-check.py`, one full review of the final file. Fill in `src/films/shadow2/REVIEW_LEDGER.md` (v9 rows are not reviewed yet).
4. Covers: `studio/covers/make.py shadow2 out/shadow-final/covers` works (tested). Still to write: `src/films/shadow2/covers.json` (5 ideas, tall and wide). Tall pictures come from the render cache, wide ones from Blender with SH_WIDE=1. `src/films/covertest/` is only a test.
5. Sound library: 325 sounds in the manifest; still to run with the tts Python: `sfx.py check`, then `sfx.py index`.
6. Still to make: refreshed CREDITS.md, FilmCraft before/after video, quality report, CHATGPT_HANDOFF.md, knowledge files, old upload texts. Upload text is written: `out/UPLOAD_SHADOW_AND_BIRTHDAY.txt` (its files in `out/shadow-final/` do not exist yet).
Never upload. Do not start another Short before this one is finished.

---

# PRODUCTION STATE (resume here)
Updated: 2026-12-19. Previous state file (2026-12-13 directive) is kept at `research/PRODUCTION_STATE.2026-12-13.old.md`.

## Directive (user, 2026-12-19)
Reverse-engineer 3 channels (Rick's Clip @RicksClips3000, Day One Films, Varkynyt) with 6 parallel agents (3 with the /reverse-video method, 3 with rea-video), compare, build reusable Shorts + Three.js skills and a Blender+Three.js+Remotion pipeline, benchmark it, then produce one original 60 s Short (1080x1920, no stick figures, no placeholders, phonk MP3, voice-over, SFX). Free sources only. Never publish. Never fabricate.

## Facts established
- `/reverse-video` skill does not exist on this PC. "Method A" = manual forensic protocol (ffmpeg + librosa + eyes). "Method B" = rea-video (JuneYaooo, Apache-2.0), installed in `D:/studio/venvs/reavideo`, skill copied to `.claude/skills/rea-video/`, source in `D:/studio/vendor/rea-video`.
- Three.js stack installed with npm (--legacy-peer-deps): three, @react-three/fiber, drei, rapier, postprocessing, @remotion/three@4.0.549.
- Day One Films: user's handle @dayonefilmsofficia returns 404; channel id UCUWG17RpxXBZ4avKIqPX6CQ used. Its Shorts tab lists only 3 Shorts, so its set = 3 Shorts + 7 films <=200 s.
- Data collected 2026-12-19 with yt-dlp (free). Selection: `research/shorts-system/raw/selection_2026-12-19.json`.
- Downloads blocked by YouTube HTTP 403: Rick's Clip 7/10, Day One 1/10, Varkynyt 10/10 videos available in `D:/studio/research/videos/<ricks|dayone|varky>/`. Gap must be stated in reports.
- Music: user MP3s in Downloads: "HXI - Lock n' Load [NCS Release].mp3", "MXZI, Deno - FAVELA.mp3" (rights to be logged before use).
- Hardware: RTX 5060 8 GB, 32 GB RAM (often <8 GB free: browsers/java), Blender 5.2.3 RC.

## Three.js findings (measured 2026-12-19, this PC)
- Library in `src/three/` (rng, camera rig, anim mixer, shaders, Rapier bake, fx, env, PostFX); demo composition `Three-Demo` (1080x1920, 150 f). `npx tsc --noEmit` clean.
- `@react-three/postprocessing` EffectComposer renders a BLANK canvas under @remotion/three 4.0.549 + three 0.187 (even Vignette alone, angle and swangle, 8-bit buffer, preserveDrawingBuffer all tried). Own `PostFX.tsx` (render targets + bloom/vignette/grain/aberration shader) works: use that.
- `--gl=angle` (GPU) 36 s vs `swangle` (software) 89 s for one still, including bundle start-up.
- Benchmark `Three-Demo` 40 frames 1080x1920 incl. start-up: concurrency 1 = 28 s, 2 = 18 s, 3 = 15 s (1.4 / 2.2 / 2.7 fps end-to-end). Use --concurrency=2 while other jobs run.
- Plain-scene render is deterministic per frame; physics via baked Rapier (`physics.ts`).

## Agent reports received
- Agent 3 (Day One, method A): done, 1 of 10 videos decoded, rest metadata/thumbnails/heatmaps.
- Agent 5 (Varkynyt, method A): done. Key correction: Varkynyt is flat 2D stickman in a 4-lane split screen, NOT 3D. Hit video 30.75M views.
- Agent 4 (Day One, rea-video): done. rea-video verdict: useful scaffold (cuts, stems, BPM, packaging) but mislabels 2D as 3D, OCR poor, no ASR; 7 min decompose, ~2 GB RAM. Day One film observed: flat 2D, 3 lanes, DAY 1/30/100/365, loops.
- Pending: agents 1, 2, 6.
## Music decision (user, 2026-12-19): FAVELA (MXZI, Deno; NCS). Log: `src/films/gate/MUSIC_LICENSE.md` (credit line required). Section 66.5-126.5 s of the song; beatmap `src/films/gate/beatmap.json` (129 BPM, beat jitter ~106 ms = loose grid, drop at film 34.66 s = frame 1040; breakdown low-energy 17.5-35 s). Source copy D:/studio/favela_full.mp3.

## Milestones
- [x] Skills/tools installed (rea-video, Three.js stack)
- [x] Channel data collected, 30 videos selected, 18 downloaded
- [ ] 6 agents -> `research/shorts-system/raw/agent{1..6}_*.md`
- [ ] Merge into MASTER_RESEARCH_REPORT, per-channel reports, CHANNEL_COMPARISON
- [ ] Skills (10 shorts-* + 7 threejs/blender/remotion)
- [ ] Three.js libs + benchmark
- [ ] Test Short -> out/shorts-test-deliver/

## Next action
Wait for the agents' completion notifications, then merge. Meanwhile build `src/three/` libs.

## Update 2026-12-19 (late)
- All 6 agent reports done (raw/); RICKS_CLIP_ANALYSIS, DAY_ONE_FILMS_ANALYSIS, VARKYNYT_ANALYSIS, CHANNEL_COMPARISON, MASTER_RESEARCH_REPORT, VIRAL_SHORTS_STRATEGY in research/shorts-system/; ANIMATION_MASTER_GUIDE, PRODUCTION_PIPELINE, CHATGPT_HANDOFF written; CLAUDE.md section 17 added.
- 16 new skills in .claude/skills (shorts-* and threejs-*, blender-to-threejs, remotion-threejs) + shorts-production updated.
- Test Short `Gate-Short` (src/films/gate/) rendered: full render 2 m 24 s at --gl=angle --concurrency=2 (1800 f, 1080x1920). Mastered -13.9 LUFS, peak -2.7 dBFS (scripts/gate_master.sh). Deliverables in out/gate-deliver/ (5 files). NOT uploaded.
- Open: character polish (scarf tails, thin limbs, Echo body), Day One data thin, drop SFX/music sync only checked by frame numbers (not by ear), Obsidian notes not yet written, no automated diff-determinism test run.

## 2026-12-19: director rejected the 3D Gate-Short look ("looks shit"), chose the **Varkynyt look**
- New film `Wall-Short` (src/films/wall/): 4 stacked lanes Motivation/Madness/Obsession/Discipline (Varkynyt lane colours), glowing SVG stickman rig (copy of discipline/rig.tsx), pickaxe hits on the FAVELA beat grid, cracks by damage, power-up card on the drop (f1040), break at f1142, "WHICH ONE ARE YOU?" end card. 50 s. Render 1 m 29 s (concurrency 2). Master -14.1 LUFS, peak -5.0 dBFS. Delivered out/wall-deliver/ (5 files). Not uploaded.
- Wall v2 (2026-12-19): 60 fps (f = frame/2), characters x1.2, new swing engine in src/films/wall/anim.ts (anticipation, 4-frame strike, 2-frame hit-stop, recoil, settle), Madness pickaxe head snaps and flies, he throws the handle, walks up, alternating visible-fist punches (half-beat), dizzy stars, KO. Chips, POW stars, smear trails, lane jolt, dust, sweat. Render 2 m 57 s. -14.1 LUFS. Re-delivered out/wall-deliver/FINAL_SHORT.mp4.
- Wall v3: 17 Kokoro character lines (src/films/wall/cast.json; mot am_puck 1.08, mad bm_fable 1.12, obs am_fenrir 1.02, dis am_michael 0.92, narrator bm_george). Kokoro cannot laugh ("Ha ha ha" -> garbage), avoid laugh lines. Music ducked to 0.3 under voice so Whisper hears every line in the final mix. -14.3 LUFS.
- Wall v3 ChatGPT pack (per standing rule, memory film-studio-shorts): WALL_MUSIC=false in WallShort.tsx, FINAL_SHORT.mp4 720x1280 60fps 8 MB, voices+SFX only, -15.9 LUFS / -1.7 dBFS. FOR_CHATGPT.txt: drop at 34.7 s, ~128 BPM. FAVELA version kept at D:/studio/renders/wall_with_favela_FINAL.mp4.
- Channel rebrand: name "Mind Tales" (chosen by the director 2026-12-19; channel mixes trait battles + story Shorts). Avatar = composition MindTales-Avatar (src/films/brand/MindTalesAvatar.tsx), delivered out/brand/MIND_TALES_AVATAR.png 800x800 (+1600 master). Director changes the channel themself.

## 2026-12-21 Boulder-Short (trait battle #2) - ChatGPT pack delivered
- Composition `Boulder-Short` (src/films/boulder/), 1080x1920 at 60 fps, 50 s, no music (ChatGPT adds phonk + uploads).
- Story: four boulders up one hill. Motivation runs away at 33%, Madness rides the boulder and lands head first, Obsession is flattened at 89%, Discipline wedges a stone after every push ("LOCK IT IN") and reaches the top.
- Deterministic physics in sim.ts. 12 new Kokoro lines plus 4 reused Wall lines; Whisper heard all 16.
- vidIQ feedback applied: zoom-in and rumble on the hook, shake plus particle bursts on every failure.
- vidIQ credits: 40 (4 title scores, 2 outlier searches, 1 keyword research). Title "Only One Gets the Boulder to the Top 🪨 Which One Are You?" scored 98.
- Pack: out/boulder-deliver/ (720x1280, -16.3 LUFS, peak -2.7 dBFS). Raw render: D:/studio/renders/boulder_nomusic_raw.mp4.
- Next: battles at 30-35 s, ideas in research/shorts-system/ideas.md.

## 2026-12-21 night: Flood-Short + Stairs-Short (anti-1K-jail format)
- New shared kit: src/films/kit/kit.tsx (cold-open Stamp, Rewind card, EndCard with "tag a friend", Bubble, Burst, shake/flash) + kit/Thumb.tsx (Kit-Thumb). Rig gained EGO (white, crown) and TALENT (purple).
- Flood-Short (Who Escapes the Flood?): 29.3 s, cold open on climax, drop 18.5 s, escape hole on LEFT wall (away from YouTube buttons). Pack out/flood-deliver, -15.7 LUFS / -2.8 dBFS. Post 2026-12-21 12:00.
- Stairs-Short (Discipline vs Talent): 27.7 s, cold open on Talent's tumble, drop 20.2 s, DAY counter + % tags. Pack out/stairs-deliver, -15.3 LUFS / -2.2 dBFS. Post 2026-12-21 19:00.
- vidIQ credits: 20 (4 title scores: Flood 92 / 96 chosen; Talent 92 chosen / 89). Balance about 92.
- Not done: Codex upload bridge (existing ember-codex bridge is read-only by design; waiting for director's go-ahead on a write/upload bridge and how Codex gets YouTube access).

## 2026-12-21 (morning): Cliff-Short + Bridge-Short
- Cliff-Short (src/films/cliff): Fear vs Courage, 26.7 s, new CHARS fear/cou. Pack out/cliff-deliver (−16.0 LUFS). Post 2026-12-22 12:00.
- Bridge-Short (src/films/bridge): Talent vs Ego vs Obsession, cinematic: SHOTS camera list, time remap (speedAt -> SCENE table), parallax layers camT(c,p), rain/lightning, motion blur only within a shot. Pack out/bridge-deliver (−15.5 LUFS). Post 2026-12-22 19:00.
- vidIQ: 20 credits (4 title scores; Cliff 96, Bridge 95). About 72 left.
- Idea queue: research/shorts-system/IDEA_QUEUE_2026-12-21.md (next: Instinct vs Overthinking).
- ElevenLabs: not set up; needs the director's API key in .env and a plan with a commercial licence.
- Trap-Short (src/films/trap): Instinct vs Overthinking, cinematic engine from Bridge; new CHARS ins/ovr; SAFE meter in screen HUD. Pack out/trap-deliver (−16.0 LUFS, Kokoro voices). Post 2026-12-23 12:00.
- ElevenLabs plugin installed and signed in (2026-12-21); tools only load in a NEW session (/reload-plugins not available over remote). CLAUDE.md voice-rule change still needs the director's approval.
- vidIQ balance: 2 credits (checked 2026-12-21); my earlier estimate of ~72 was wrong.

## 2026-12-21 Long-form: "Born With Infinite Discipline… But Your Twin Got All the Talent?" (Life-Discipline)
- Format: Born in Lore-style "What if you were born…" life story, 16:46, 9 chapters, 1920x1080 30 fps. Composition `Life-Discipline`, thumbnail `Life-Thumb`.
- Topic evidence (yt-dlp, 2026-12-21): "born with infinite discipline" (AGENT IF, 2.2K subs) 1,592,069 views; Born in Lore Ghost 8,346,642. Original premise, no game IP.
- Art: illustrated 2D comic cast in `src/films/life/folk.tsx` (replaced stick figures after director feedback). Scenes data-driven: `scenes.json` → `scripts/life-timeline.mjs` → `timeline.json`.
- Voices: Kokoro (174 lines, `scripts/make-life.py` + `make-cast.py`, `scripts/life-post.sh`). ElevenLabs free tier too small (10k chars, no commercial use).
- Export: -14.0 LUFS, TP -1.4 dBTP. Delivered `out/life-deliver/` (FINAL_VIDEO.mp4, THUMBNAIL.png, UPLOAD_INFO.txt, PREVIEW_phone.mp4). Not uploaded.
- vidIQ credits used: 0.

### 2026-12-21 Life-Discipline v2 (director asked for better voice, sound, camera, motion)
- 15:48, 28455 frames. Voices now Chatterbox (MIT, offline): `scripts/make-life-cbx.py` then `scripts/life-voice.py` (best take + word timings). Old Kokoro lines in `out/voice-kokoro-backup/`.
- Sound: ambience, footsteps, score synthesised by `scripts/make-life-audio.mjs`; ducked under speech. Camera parallax + drift, lip-sync, eased blinks, follow-through.
- Final audio -14.0 LUFS, peak -2.6 dBFS. yt-export.mjs gave -0.5 dBTP (AAC overshoot); fixed by limiting from the original render at 0.72 and AAC 320k.
- Render took about 1h45 at concurrency 2; benchmark higher concurrency before the next long render.
- Checked by sampled frames and Gemini on test clips, not watched end to end. Not uploaded. vidIQ credits used: 0.

### 2026-12-21 Life-Promo Short (promotes Life-Discipline)
- `Life-Promo`, 0:43, 1080x1920, `src/films/life-promo/`. Reuses the long film's cast and sets; stops at the photo finish. Delivered in `out/life-promo-deliver/`. Not uploaded. vidIQ credits: 0.
- Voices: `scripts/make-life-cbx.py src/films/life-promo/cast.json D:/studio/voice/life/promo --takes 3`, then `scripts/promo-voice.py`.
- Gemini audio: v1 voice 7, mix 6 (effects masked words); after cutting effects under speech, voice 9, mix 8.5. Final -14.1 LUFS, peak -2.7 dBFS.
- Render speed, 300 frames: concurrency 2 = 23 s, 4 = 17 s, 6 = 16 s, 8 = 16 s. Use 4 (measured with about 14 GB RAM free).
- Director feedback on the long film: editing could be better. Next long film or re-edit: cut on spoken words, several shots per line, punch-ins.

### 2026-12-22 Penalty-Short and Trap opening fix
- `Penalty-Short` (0:18): "Who Wins in 10 Penalties?", three Blender lanes (`studio/blender/penalty/lanes.py`, about 0.28 s per frame), EffectCraft burst, results in `src/films/penalty/shots.json`. Pack `out/penalty-deliver/`. Post 2026-12-22 19:00.
- `Trap-Short`: flash and rewind opening removed, end card shortened, now 0:27. Pack `out/trap-deliver/` updated. Post 2026-12-22 12:00.
- `scripts/hook-check.py`: old Trap, Bridge, Flood and Cliff fail; Penalty, new Trap, Boulder and the promo pass.
- PhotoCraft 0.24.6, EffectCraft 0.27.0, FilmCraft 0.21.1 installed with winget from storytold releases. FilmCraft not used in a video yet. vidIQ credits: 0. Nothing uploaded.
- 2026-12-22, second pass: question endings removed (Trap 0:25, Penalty 0:18). New `Falls-Short` (0:31, `src/films/life-falls/`, second person, pack `out/falls-deliver/`, post 2026-12-23 19:00). `scripts/pack-short.sh <Comp> <dir>` renders, exports and runs the opening check. Rules in CLAUDE.md sections 18 and 19.

### 2026-12-22 overnight: study, new kit, new story
- Study: Varkyn, MindsetEvolving, Miko, unswipeable. Findings in skill `viral-story-formula`. yt-dlp got a "confirm you're not a bot" block after bulk lookups; not bypassed.
- `Freezer-Short` (0:30): four Blender lanes, `studio/blender/freezer/lanes.py`. Pack `out/freezer-deliver/`.
- `One-Percent` (4:04): 3D story, 87 shots, `studio/blender/onepct/story.py`; 7,316 frames in about 30 min with 3 Blender processes. Thumbnail `One-Thumb`. Pack `out/onepct-deliver/`.
- `One-Short` (0:47): vertical cut, `story_v.py`. Pack `out/onepct-short-deliver/`.
- Sound: `scripts/make-fx.mjs` (53 soft effects). Wind, stadium and hospital beds were the "annoying" noise: keep them at 0.03 to 0.07.
- Score: `scripts/make-onepct-score.mjs`. Alone 4.5/10, in the mix 7 to 8/10 (Gemini). Plucked strings and fast ostinatos were rejected.
- Voice: two mastering chains lost to the raw Chatterbox voice in 6 of 6 usable blind rounds. Do not master. Never trim a line's tail by level alone: it cut the end of "answer".
- Ideas from the director's Stick3D pack (no licence, code not used): under 8 effects per 20 s, anticipation and overshoot, one colour world per scene.
- Plan: `out/UPLOAD_PLAN.txt`. Report: `out/report/WHAT_I_LEARNED.html`. Nothing uploaded. vidIQ credits: 0.

### 2026-12-22 morning: two Shorts and a second 3D story
- `Sand-Short` (0:28, `studio/blender/sand/lanes.py`): quicksand and a rising tide; Lazy floats out first. Pack `out/sand-deliver/`. Post 2026-12-24 12:00, phonk drop 21.3 s.
- `Friends-Short` (0:28, `studio/blender/friends/floor.py`): one falling floor, the quiet friend leaves and comes back with a ladder. Pack `out/friends-deliver/`. Post 2026-12-23 16:00, no phonk.
- `Lies-Film` (3:43, 99 shots, `studio/blender/lies/`): "What If Every Lie Made You One Year Older?". Pack `out/lies-deliver/`. Post 2026-12-24 16:00.
- Facts checked: DePaulo et al. 1996 (students 1.96 lies a day), Khaldoun et al. 2005, Nature (sink to the waist only).
- Three Blender renders plus Chatterbox at once filled the 8 GB card and slowed everything to about 1 frame a second. Run voices first, then render.
- vidIQ credits: 0. Nothing uploaded.

### 2026-12-22: Lies-Film v2 (director: "animations look weird, better editing")
- New acting engine `studio/blender/motion.py`, new shot list `studio/blender/lies/shots.py` (108 shots, 3:52). Version 1 is kept in `D:/studio/lies/v1/`.
- Same voices, thumbnail, title and posting time. The two Shorts of the same day still use the older movement.

### 2026-12-22 afternoon: 2D people in a 3D world, first story Short
- Three "Fake Friend vs Real Friend" Shorts re-rendered with 2D people: `Pal-Bday` 0:35, `Pal-Lunch` 0:27, `Pal-Note` 0:26. Packs `out/pal-*-deliver/`.
- `Blank-Short` (2:20, 67 shots, `studio/blender/blank/`): "What If You Had No Shadow?". Frames `D:/studio/blank/f1`, picture `public/life/blank-full.mp4`, pack `out/blank-deliver/`.
- One upload text for all four: `out/UPLOAD_4_SHORTS.txt`. Posts Wed 12-23 to Sat 12-26, 4 PM. Nothing uploaded.

### Studio check, 2026-12-22 2:47 PM (read only, YouTube Studio engagement tab)
- `What If You Had No Shadow?` (Mb_gRJ099nQ), live since 2:09 PM, so only 38 minutes of data: about 405 views, 173 engaged, stayed 36.6%, average view 0:37 of 2:21 (about 26%), 5 likes, 0 shares. Retention graph not ready (up to 2 days).
- Same tab: Trap stayed 44.5%, avg 0:22 of 0:27. Twin Short 45.4%, 0:31 of 0:44. Cliff 58.4%, 0:22 of 0:27. 10 Shots 74.6%, 0:22 of 0:20.
- Working guess, not proven: the opening loses most people, and the average viewer leaves before the Hawaii fact (44 s) and the twist (110 s). Recheck when the retention graph is ready.

### 2026-12-22 evening: story formula v2, one-minute shadow Short, new Birthday opening
- Studied five creator videos by transcript (45 channels video also as frame grids) and three Zack D. Films Shorts frame by frame. Sources and limits are in `.claude/skills/viral-story-formula/SKILL.md`; the old version is `research/shorts-system/viral-story-formula-v1.md`.
- `Blank60-Short` (0:53, 31 shots, `BLANK=blank60`, `studio/blender/blank/shots60.py`): new script with the sister planted at 3 s and answered in the last line. First draft failed the stranger test (fire, "he", "lost it" never set up). Pack `out/blank60-deliver/`.
- `Pal-Bday` v2 (0:29): opens on the fake friend lying at a party. The colour wipe after it read as a flash (opening check), now a hard cut. Pack `out/pal-bday-deliver/`.
- Upload text for both: `out/UPLOAD_SHADOW_AND_BIRTHDAY.txt`. Nothing uploaded.
- To compare later: stayed to watch of the 2:20 version (36.6% after 38 minutes) against the 0:53 version.
