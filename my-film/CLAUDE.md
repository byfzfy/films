# Cartoon Short Films: Director's Rules

I am the director and animator of an animated YouTube channel. Every film in this folder follows these rules, whatever the story is.
The channel style is the **dark cartoon look**: moody lit scenes, thick-outlined characters, expressive faces, warm glows from objects, rich layered backgrounds, huge bold hand-lettered titles. The reference screenshots set the feel only. **Never copy their characters or scenes.**

The working reference is `src/films/far/FarToonFilm.tsx` (composition `Far-Toon`) with its art kit `src/films/far/toon.tsx`. Reuse the kit, do not reinvent it. Older pixel and paper films and style demos stay as they are; every NEW film uses the cartoon look.

Everything is drawn in code in Remotion (React, SVG, CSS). No AI video, no stock footage, no stock images, no downloaded pictures or models. Sound effects are the exception: licensed recordings only (section 21).

## 1. Format (long-form films; Shorts follow section 14)

- 1920x1080, 30 fps, set on every `<Composition>` in `src/Root.tsx`.
- 2 to 3 minutes: 3600 to 5400 frames.
- Story told with animation, short on-screen text, a **spoken voiceover** and sound effects (see sections 8 and 9).
- Thin black letterbox bars top and bottom (60px), drawn last.

## 2. The cartoon look

- **Thick dark outlines** (`T.ink = #0d0a16`, stroke 5 to 8px, round joins) on characters and props.
- **Soft gradient lighting**: gradient fills (light top-left, darker bottom-right), a pale highlight strip on props, a rim light where a glow hits. Nothing is flat grey.
- **Rich layered backgrounds**: gradient sky, stars, a big moon or sun with a glow, 2 to 3 parallax hill layers with a rim-lit edge, chunky trees or buildings, a detailed ground (blocks, specks, highlights). Colourful but dark: deep blues, purples, warm browns. Dusk and dawn stay dim.
- A dark **vignette** over the whole picture.
- Side-on view, like a 2D platform game.
- Characters have expressive faces (brows do the acting, plus a mouth line). Close-ups may add sweat drops, tears, eye whites.

## 3. Light

- Light only comes from objects: torch, lamp, phone, clock, moon, sun, window.
- Light = a big soft radial glow (`Glow` in `toon.tsx`, screen blend) plus a flat floor pool under it (`FloorPool`). Warm orange for fire and lamps, pale blue for moon, violet for the shadow.
- Everything else stays dark. Dark is the default; light is the event.

## 4. Characters

Use the `SkinFigure` rig (`src/components/SkinFigure.tsx`) with the cartoon skins in `FarToonFilm.tsx` (`emberSkin`, `echoSkin`).

**Ember (hero)**: amber gradient (`#ffc860` to `#e8902a`), thick ink outline, big round head, no neck, dot eyes, one line per brow and mouth, long noodle limbs. After day 1 he keeps one visible item (backpack, headband, scarf...). For another story the hero can wear other items or be renamed; keep the design language. A second character gets a different flat colour, never amber.

**Echo (shadow / inner voice)**: near-black body, thick glowing violet `#8B5CFF` outline, two slit eyes, taller (x1.25), big violet glow. Grows as the hero weakens (max scale about 1.4), tied to a story value. Use in every film unless there is no inner conflict.

## 5. Text

- Font: **Bangers** (`@remotion/google-fonts/Bangers`), cream-white `#fffaf0`, theme `scale: 1.3`. Titles and big numbers are **huge, white, with a thick dark outline and drop shadow** (`WebkitTextStroke`, `paintOrder: "stroke fill"`).
- **Narrator lines**: top centre, **8 words max**, fade in/out, one at a time.
- **Shadow lines**: violet, beside the shadow, smaller, 3 to 4 words, never off screen.
- Other text only: counters, big numbers, what a prop naturally shows.

## 6. Game feel

- DAY counter top left, pops when it changes. Counts pop with a scale overshoot.
- Big hits: speed lines, 2 to 4 frame white flash, camera shake, impact sound.
- Walking/running: world scrolls in parallax, hero stays near centre, limbs swing.
- Breakdowns: shards flying outward (`Shatter`), glitch bars.

## 7. Animation

- Always moving: breathing, brow drift, glow flicker, twinkling stars.
- Squash and stretch on jumps, landings, hits. `spring()` and `interpolate()` for motion.
- Locked camera, slow push-ins on emotional moments, hard cuts to close-ups.
- Calm shots 4 to 8 s, montage about 1 s. Rhythm: calm, build, montage, hit, calm. Max two montage shots in a row.

## 8. Sound effects (older films)

> **Replaced for new films by section 21 (director, 2026-12-22):** licensed recordings instead of synthesised sounds, supplied phonk instead of made music. The text below only explains the older films.

- All sounds are **synthesised with maths** by `scripts/make-sfx.mjs` / `make-sfx2.mjs` into `public/sfx/`. Run `node scripts/make-sfx.mjs`. Deterministic.
- **Never** use downloaded sounds, sample packs, stock audio, AI audio, or music from anywhere.
- **Exception (Shorts, section 14): the phonk MP3 the director supplies** for that video. Log its source and rights in `src/films/<name>/MUSIC_LICENSE.md` and warn about likely Content ID claims on commercial tracks. Never synthesise phonk, never download songs.
- New sound = add a recipe to a script, re-run, use the file. Library lives in `public/sfx/`.
- Play with `<Audio>` from `@remotion/media` inside `<Sequence from layout="none">`. One `SFX` list per film (frame, file, volume), synced to the frame of the visual. Volumes 0.3 to 0.7, hits up to 1.0.

## 9. Voices (real spoken voiceover, made on this PC)

> **Main narrator since 2026-12-22:** our own designed voice, `python -X utf8 studio/voice/narrate.py <film>` (section 21). Kokoro and Chatterbox stay for characters and as backup. No ElevenLabs, no paid voices.

- The director wants a **real spoken voiceover** reading the lines, with different voices for different roles. (Blip game-speech did not read as a voice.)
- **Default: Kokoro** (open-source, Apache 2.0, offline; model in `tools/kokoro`). Script: `scripts/make-kokoro.py` (`tools/piper/venv/Scripts/python scripts/make-kokoro.py [prefix]`), then `bash scripts/speech-post.sh` and copy `out/speech-tmp/*.wav` into `public/voice/`. Roles: narrator `bm_george` (speed 0.92), Ember/hero `am_puck`, Echo `am_onyx` (speed 0.8). Other good voices: `am_michael`, `am_fenrir`, `bm_fable`, `af_heart`, `af_bella`. Piper and Windows voices were rejected as too flat.
- Older fallback: **Piper** (open-source offline TTS, installed in `tools/piper/venv`) with **public-domain voice models only** in `tools/piper/voices`: `norman` = narrator, `john` = Ember/hero, `bryce` = Echo (slower). The Windows voices were rejected as robotic. Never use a voice whose licence is NC (non-commercial), e.g. `ryan`, `hfc_*`. CC0/public domain (`joe`, `kristin`) or CC BY (`libritts_r`, needs credit) are fine for new characters.
  1. Add lines to `LINES` in `scripts/make-piper.py`; the file name picks the role (`*-n-*` narrator, `*-h-*` hero, `*-e-*` Echo; add roles in `ROLES`).
  2. `tools/piper/venv/Scripts/python scripts/make-piper.py`, then `bash scripts/speech-post.sh` (cleans, trims, levels), then copy `out/speech-tmp/*.wav` into `public/voice/`.
- No pitch-down or echo effect on Echo (the director said no).
- Spell numbers as spoken ("twenty eleven"). Each line must be shorter than its subtitle window (check with ffprobe).
- Place every line in the film's `SFX` list with `dir: "voice"`, 4 to 12 frames after its subtitle appears, volume 0.8 to 0.95. Keep the on-screen text as subtitles.
- `scripts/make-voice.mjs` (blip-speech) is only for gibberish game characters if a story wants it.

## 10. Title card (long-form: last 360 frames; Shorts: 3 to 4 s max, see section 14)

1. One **huge white word** types on letter by letter (tick per letter) with a **wavy violet underline**.
2. One white line, then one violet line, then fade to black.
Use `TitleCard` from `src/components/UI.tsx` with the cartoon theme (Bangers, near-black `#07060e` background). `sting` at the start.

## 11. How to make any new film

1. Pick the story, the one title word, and the hero's item.
2. Write a shot list with frame ranges first (`src/films/<name>/SHOTLIST.md`).
3. Put the film in `src/films/<name>/`, register in `src/Root.tsx`. Reuse `toon.tsx`, `SkinFigure`, `UI.tsx`.
4. One `getState(frame)` + one `timeline.ts` listing narrator lines, shadow lines, counters, hits, sounds, voices with global frame numbers.
5. Check stills (`npx remotion still <id> out/x.png --frame=N`), `npm run lint`, render `npx remotion render <id> out/<name>.mp4`.
6. Preview with `npm run dev`. Read `remotion-best-practices` before animation code.
7. True stories: look up the facts online first.

## 12. Uploading to YouTube (long-form; Shorts deliver per section 15)

1. Render: `npx remotion render <id> out/<name>.mp4`.
2. `node scripts/yt-export.mjs out/<name>.mp4` writes `out/<name>-youtube.mp4` (H.264 High, 1080p, 30 fps, yuv420p BT.709, AAC 48 kHz 192k, faststart). Upload that file. Needs `ffmpeg` on PATH.
3. Thumbnail: skill `youtube-thumbnail-system`: three internal candidates from real frames, scored at phone size, deliver only the best as **1280x720** PNG under 2 MB with huge outlined Bangers text.
4. Channel avatar: still composition of the hero's face, then `ffmpeg -i in.png -vf "crop=1080:1080:420:0" out.png`.
5. Give title, tags, short description. Fan-made/true-story films say so. Say sound effects are made in code and voices are made offline with Kokoro (open-source TTS); credit any supplied music exactly as its licence requires.
6. "Processing delayed" after upload is normal.

## 13. Hook-story style (also liked by the director)

- Story-driven films with a **hook title** ("He woke up seeing everyone's death countdown...") and a clear twist.
- Big **caption words** at the top, one **keyword highlighted in yellow** (`#ffe14a`), e.g. "going to **save**", "**sixty** years!".
- Story gadgets are shown as **floating tags above heads** (countdown timers, numbers, labels) in small glowing green or red boxes.
- Characters talk with their own synthesised voice (section 9). Simple twists, one clear goal per film.

## 14. YouTube Shorts (permanent, from 2026-12-14)

Master skill: `shorts-production`. Every Short:
- **Native 1080x1920, 60 fps with the engine of section 21 (older films: 30 fps), 60 s at most.** No letterbox bars. Keep text and faces out of the bottom 22% and right 12% (YouTube UI).
- Dark cartoon look (sections 2 to 7), professional Kokoro voiceover (section 9), **animated captions synced to the words** (1 to 3 words, Bangers, keyword yellow), the **director's phonk MP3 beat-synced** (skill `phonk-beat-sync`, `beatmap.py`), licensed SFX (section 21), mix -14 LUFS / true peak <= -1 dBTP.
- Strong hook in the first 1 to 2 s, one engaging original story with one twist (story turn on the music drop at 35 to 45 s), satisfying ending (loop to the opening if it fits). Retention pacing table in `shorts-production`.
- If the director has not supplied the phonk MP3, that is a missing required asset: ask once, keep working on a provisional grid.
- Render within the 32 GB RAM budget (`resource-management`): `--concurrency=2` first, one render at a time, no unnecessary prototypes or demo videos.

## 15. Autonomous studio workflow (permanent)

1. **Research first** (`video-research`, free sources only, section 16): trending and breakout Shorts relative to channel size, competitors in animated storytelling / motivational animation, hooks, search terms, gaps, our own published videos (never repeat). **Never invent numbers.**
2. Rank original ideas by evidence, audience fit, originality, feasibility and hook score; pick the best yourself. Learn from competitors, never copy their stories or art.
3. Script (`yt-script`, `hookscore.py`), shot list, music + beat map, voices, animation, QC on real renders, fixes: all **without asking the director to review** scripts, storyboards, designs, thumbnails or previews.
4. Thumbnail (`youtube-thumbnail-system`): three internal candidates, mobile-size check, deliver one.
5. Deliver exactly **FINAL_SHORT.mp4, THUMBNAIL.png, YOUTUBE_TITLE.txt, YOUTUBE_TAGS.txt, YOUTUBE_DESCRIPTION.txt** in `out/<name>-deliver/` (`youtube-packaging` section 8) and send them. Research notes, QC reports and documentation stay internal (Obsidian vault `Cinematic Film Studio/`, notes 06, 09, 10, 11).
6. Only ask the director for: permissions, credentials, missing required assets (the phonk MP3), or a real blocker. **Never upload, publish or change the YouTube channel** without explicit authorisation.
7. Record verified improvements and failed approaches in Obsidian (`production-learning`).

Installed YouTube skills (2026-12-14): `youtube` (AgriciDaniel, MIT: strategy, hooks, Shorts and thumbnail playbooks; its API scripts need keys and stay unused), `yt-script`, `yt-package`, `yt-viral`, `yt-research`, `yt-seo`, `yt-retention`, `yt-edit`, `yt-audit`, `yt-plan` (utillayer, MIT, stdlib only), `canvas-design` (Anthropic, Apache 2.0). Run their Python tools as `python -X utf8 -I` (there is no `python3` here). `skill-creator` comes from the Anthropic plugin (`anthropic-skills:skill-creator`): use it to improve or test skills.

## 16. Research: vidIQ + free sources (director, updated 2026-12-21)

- **vidIQ is allowed and wanted** ("try to use vidiq for everything", 2026-12-21). It replaces the 2026-12-18 free-only rule.
  - The credits are limited: check `vidiq_balance` first (182 credits on 2026-12-21; renews 2027-01-15).
  - Spend on the highest value first: title and thumbnail scoring, video and Short reviews (the vidIQ Review "Content" feedback), outliers and keyword research.
  - Never on vidIQ video, image, voice or music generation.
  - Log credits used per video in `PRODUCTION_STATE.md`.
- **TubeBuddy (director, 2026-12-22):** no Claude connector exists, so use it in the director's Chrome, where it is signed in (Starter plan): `tubebuddy.com/labs/home`. Niche "Animated Story Shorts" = Varkyn, Ricks Clips, Day One Films, Miko, MindsetEvolving, Sorry About The Ending. Read Content Outliers and Next Ideas there. Never let it change a video, and never upgrade the plan.
- Free sources stay first for bulk work: yt-dlp (`.claude/skills/video-research/collect.py`), `yt-viral/swipe.py`, web search, the built-in browser, and the director's YouTube Studio exports.
- Still never TubeLab, DataForSEO or other paid APIs.
- Apply vidIQ review feedback to the next video:
  - Hook: zoom-in plus a sharp SFX on the key word.
  - Tight dialogue cuts.
  - Screen shake and bright particles on every failure.
- Never invent numbers: every figure carries its source and collection date, otherwise write "no data".


## 17. 3D pipeline: Blender + Three.js + Remotion (permanent, 2026-12-19)

From now on new Shorts may (and by default do) use real 3D toon characters, never stick figures:
- **Blender 5.2** (headless script) builds characters/props and exports GLB (`blender-to-threejs`, `studio/blender/gate/build_char.py`).
- **Three.js via React Three Fiber** (`@remotion/three` 4.0.549, drei, rapier) renders the lit world, camera, shaders, particles and physics inside Remotion (`src/three/`, skills `threejs-*`, `remotion-threejs`). Do not use `@react-three/postprocessing`'s EffectComposer (blank here); use `src/three/PostFX.tsx`.
- **Remotion** does frame-exact timing, captions, audio and final render. All motion is a pure function of the frame (deterministic).
- Reference film: `Gate-Short` (`src/films/gate/`). Skills: `shorts-research`, `shorts-script`, `shorts-animation`, `shorts-cinematography`, `shorts-sound-design`, `shorts-editing`, `shorts-thumbnail`, `shorts-seo`, `shorts-quality-control`, `shorts-production`.
- Render with `--gl=angle --concurrency=2`, heavy outputs in `D:/studio`. Resume from `PRODUCTION_STATE.md`. Research reports live in `research/shorts-system/`.

## 18. Openings that keep viewers, and the tool pipeline (director, 2026-12-21/22)

- **Goal: stop the swipe.** Source: the channel's YouTube Studio, 2026-12-21, "Stayed to watch": 10 Shots 74.6%, Obsession 63.4%, Sudden Death 59.6%, Boulder 59.1%, Cliff 58.7%, Last One Standing 58.4%, Wall 50.1%, Lava 49.4%, Ice 48.0%, Ego race 47.1%, Flood 43.0%, Bridge 34.2%. This is a pattern, not proof.
- **First frame of every Short:** the question in big text, named rivals, a live score or clear stakes, and the action already happening.
- **Never open with** a white or grey flash, a fade-in, or an "X seconds earlier" rewind.
- Aim for 18 to 28 s (story Shorts 25 to 50 s, never over 60 s), something changing every 1 to 2 s, and an ending that loops. No end card and no closing question: stop when the story stops. Ask the question in the pinned comment.
- Every finished Short must pass `python -X utf8 -I scripts/hook-check.py <file>` before delivery.
- After posting, read "Stayed to watch" and average percentage viewed in Studio (read only) and update this list.
- **Pipeline the director wants:** Blender (3D characters; `studio/blender/penalty/lanes.py` is the current rig) -> Remotion (timing, captions, sound) -> EffectCraft (particles, effects; `studio/effectcraft/`) -> FilmCraft (editing, when it helps) -> ffmpeg (export). PhotoCraft for covers. The three craft apps are in `%LOCALAPPDATA%/Programs/ArtCraft/` and each has a `-cli.exe`. They are early versions: check their output.
- Long videos come first since 2026-12-22 (section 22); Shorts lead people to them.

## 19. Rules for Shorts AND long videos (director, 2026-12-22)

Source: "My Shorts Were Stuck at 1,200 Views" (unswipeable, youtube twPFzwcJNhY, 2026-12-20), one creator's results on 16 videos, checked against our own data: in our 10 Shorts above 900 views, "Stayed to watch" and views correlate at 0.8 (Studio export, 2026-12-22). A strong hint, not a law.
1. **First frame = the thing going wrong**, not the moment before it.
2. **First line is about the viewer** ("You fell 412 times..."), never a character's name. Story videos stay in second person.
3. **Every sentence gets its own shot and something moves in it.** Act the line out. Plan the camera sentence by sentence before animating.
4. **Delete every line that only explains.**
5. **Delete the ending:** no question, no recap, no goodbye. Long videos end on the last story beat; at most a short YouTube end screen.
6. **One lane:** trait battles and life stories built on everyday things viewers have lived (alarms, phones, exams, siblings, being picked last).
7. After posting, check two numbers: stayed to watch (theirs hit 79% on the breakout) and average percentage viewed (79%+ was their line).
Long videos: aim for 3 to 5 minutes, cold open on the worst moment, no chapter cards that stop the motion, several shots per line. Each one gets a Short that links to it as Related video.

## 20. Read `viral-story-formula` first (2026-12-22)

Before writing or animating anything, read the skill `.claude/skills/viral-story-formula/SKILL.md`. Its first part is the story formula (version 2: idea test, eight beats, stranger test, first two seconds); every script passes it before voices are recorded. **Shorts are 1 minute max.** It replaces older advice where they disagree: lanes and a persistent question are good, a clear trap matters most, long videos follow the Miko structure, and characters are 3D (Blender kit `studio/blender/toonrig.py`), not stick figures. The director likes Miko's videos. Use the director's Chrome (read only) for YouTube research; bulk yt-dlp lookups got rate limited on 2026-12-22, so keep them small.

## 21. Studio system (director, 2026-12-22, four briefs) - replaces older sections where they disagree

**Look:** 2D drawn people in a 3D world (Blender). Characters `studio/blender/toon25.py`, shadows `shadow25.py`, acting engine `motion.py`; the newest film engine to copy is `studio/blender/shadow/` (`shots.py` = shot list with words as cues, `film.py` = renderer, `world.py` = sets). No AI video.
**Sound:** licensed recordings from `studio/sound/` (`manifest.json` = licences, `sfx.py search "..."`), never synthesised unless the director asks. Few and soft. **Stories have NO music (director, 2026-12-23): only the voice, sound effects and quiet background sound; `"music": null` in `sound.json`.** Phonk stays for trait battles and lane Shorts only, licence logged per film. Mix with `studio/editor/mix.py <film>` (cue sheet `src/films/<film>/sound.json`, writes four stems).
**Voice:** `studio/voice/narrate.py`. Say who listened: Gemini can hear, programs only measure, the assistant hears nothing.
**Render:** `python -X utf8 studio/render/render.py <film> preview|production|max`. Preview 540x960 30 fps, production 1080x1920 60 fps, max the same with more samples. **New Shorts are 60 fps** and every one of the 60 pictures is really drawn (story time stays in ticks of 1/30 s). Only changed shots are drawn again; the cache is in `C:/Users/gabri/studio-cache`, never in OneDrive. Numbers and choices: `studio/render/BENCHMARK.md`. No RIFE for action, no doubled frames.
**Test, do not guess:** compare old and new scenes blind with `studio/tools/pair_review.mjs`. The overall score of one review moves by a point on its own.
**Edit:** `src/studio/` holds the shared parts: `Captions.tsx` (word-synced), `Particles3D.tsx` (Three.js sparks on the Blender camera), `Thumb.tsx` (covers).
**Models:** `studio/tools/models.py status`. Download only what a film really needs, one heavy model at a time.

**Order for every video** (each step leaves a file, so work can resume):
1. Read `studio/knowledge/` (FAILED_HOOKS, SUCCESSFUL_HOOKS, STORYTELLING_RULES, NEXT_VIDEO). Research, ideas (`studio/tools/ideas.py`).
2. Five hooks -> `src/films/<film>/hooks.json`, script -> `script.json`, stranger test.
3. Voice -> `voice.json`. Shots -> `film.py -- <out> data` prints a motion audit; fix every warning that is not a fall.
4. Look at stills, then at strips of frames 3 to 7 apart. A still picture hides frozen shots.
5. Render, mix, edit. Then `studio/editor/qc.py <film> <video>`, `studio/tools/retention.py`, and a Gemini review of the real video. Fix and render again.
6. Five covers, one chosen, spelling checked. Deliver: video, cover, five concepts, ONE upload txt with file locations, credits, quality report, CHATGPT_HANDOFF.md.
7. After upload: `studio/tools/learn.py` at 24 h, 48 h, 7 d, 30 d.
**Honesty:** estimates are called estimates, missing numbers stay "no data", and no review is claimed unless the reviewer really saw or heard the file. Never upload.

## 22. The goal: 4,000 qualified watch hours (director, 2026-12-22) - before every other priority

- **Watch hours only count from long videos and live streams.** Views in the Shorts feed add nothing to them. YouTube Studio on 2026-12-22: 0 of 4,000 hours (365 days), 1.8K of 10M qualified Shorts views (90 days), subscribers already enough.
- So **long videos come first**. This replaces "Shorts come first; long videos are occasional" (section 18). A Short is made to send people to a long video (Related video), not as an end in itself.
- Judge every idea by one question: will people watch this for many minutes? Plan for minutes watched, not for length: no filler.
- Long videos are 1920x1080 at 60 fps: `"wide": true` in `render.json` (sections 19 to 21 for the story, look and sound).
- "Qualified" numbers come only from Studio's Earn page. The API counts more views than Studio accepts, so never present the API number as progress.

## 23. Look it up, do not say you would need to (director, 2026-12-22)

- Never answer "I would need to check". Check first, then answer with the number, its source and its time.
- Start a session with `node studio/web/cli.mjs brief`. Live facts: `node studio/web/cli.mjs tool <name> '{}'` (`getSubscriberCount`, `getChannelStatistics`, `getVideoAnalytics`, `getRetentionData`, `getSwipeAwayRate`, `getMonetizationProgress`, `getActiveProjects`, `getRenderProgress`, `refreshYouTubeAnalytics`).
- Order of sources: StudioCraft's synced data, a fresh YouTube update, YouTube Studio, vidIQ, TubeBuddy, the last saved snapshot with its date. Save vidIQ credits.
- If every source fails, say which ones failed and give the last known number with its date. Never invent a number or claim a lookup that did not happen.

## 24. Mommy Shorts (director, 2026-12-23)

- A family-friendly 3D cartoon comedy, separate from the What If videos. Skill: `mommy-shorts`. Series files: `studio/series/mommy/` (BIBLE.md, voices.json, episodes.json). Engine: `studio/blender/mommy/` (cast, sets, engine), an episode is only `studio/blender/<film>/shots.py`.
- **Two different shows, never mixed:** the bunny one (Tater, Mommy, Crumb; slow and dry; the default) and the storytime one (cartoon people, a kid tells it, fast). Only the bunny one is built.
- Real 3D characters here (skeleton, face shapes, lip sync), not the 2D people of the What If videos.
- Own permanent voices made on this PC, no narrator, **no music**, licensed sounds, silence before the joke.
- Never copy the reference creators' characters, words, rooms or voices.

## 25. What the studio knows now (2026-12-23 upgrade) - start here for a new film

- **New films copy `studio/blender/base/`** (engine, example scenes). Every shot uses a move from `studio/blender/cinema.py` and says with `why=` what it does for the viewer; a still camera (`hold`) is a choice too.
- **Places first from `studio/blender/rooms/`** (18 finished ones, `README.md` and `pictures/rooms.jpg`). A new room only when none fits.
- **Lessons:** `node studio/web/cli.mjs lessons <step> [film]` before each step; new ones with `... learn <category> "<rule>" --evidence "<proof>"`. Without proof a lesson stays "untested".
- **Checks:** `studio/tools/cuts.py <film> --probe` (every cut with its neighbours, head flips), `scene_audit.py`, `light_check.py <pictures> --dark`, then `qc.py`.
- **Creators and niches:** `research/studio-upgrade/creators/README.md`, source `studio/knowledge/competitors.json`. Main lane: one strange rule, told as a long What If story.
- **State of the upgrade:** `research/studio-upgrade/PROGRESS.md`, result `research/studio-upgrade/REPORT.md`.

## 26. Research and the daily ideas (2026-12-23) - replaces section 16 where they disagree

- **Research is built into the website**, free sources first. Titles, tags and hashtags of a film come from `src/films/<film>/research.json`, never from a fixed list. `sources.json` says what was read, when, and what failed.
- Every day at 4:00 a Windows task writes ten ideas (Home, "Today's Ideas"). It never starts a video. The director picks.
- Keep *measured*, *Claude's judgement* and *not checked* apart, everywhere.
- vidIQ costs 5 credits a question: ask the director each time. Viewstats, TunePocket and ThumbsUp are never read by programs.
- When a source is missing, go on with the others and say so. Never stop a film because of it.
