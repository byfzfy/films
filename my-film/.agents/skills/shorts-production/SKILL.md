---
name: shorts-production
description: "Use when making a YouTube Short end to end, autonomously: research -> original story -> script with hook -> 1080x1920 (up to 180 s) animation in the dark cartoon look with Kokoro voiceover, animated synced captions, the director's phonk track beat-synced, pro mix, satisfying ending -> QC on real renders -> thumbnail -> the five upload files. Also holds the Shorts animation and retention playbook."
---

# Shorts production (autonomous studio)

> **Every Short, Normal and Roblox Style:** also work through the skill `shorts-retention-strategy` (eight questions before production, review of the finished video, lessons in `studio/knowledge/shorts-mastery.json`).

> **Studio system since 2026-12-22 (AGENTS.md section 21).** The order of work, tools and deliverables in AGENTS.md section 21 replace the pipeline below where they differ (recorded sounds, own narrator, five covers, one upload txt).

The director does not review scripts, storyboards, designs, thumbnails or previews. Do research, production, QC and fixes alone. Research uses free sources only (no vidIQ credits, TubeLab or paid APIs, and never ask for them). Only stop for: permissions, credentials, a **missing phonk MP3**, or a real blocker. Never upload, publish or change the channel.

## Spec (every Short)
- `<Composition>` 1080x1920, 30 fps, 180 s at most, best 25 to 50 s. Up to 180 s is allowed since 2026-12-23 (director) when the story needs it; every extra second must earn its place. A tall video of at most 180 s is a Short: the format decides, never the length alone. No letterbox bars.
- Dark cartoon look from AGENTS.md (toon kit, SkinFigure, Bangers, light from objects, vignette). Stick-figure/noodle-limb characters with expressive brows.
- Kokoro voiceover (`voice-generation`, roles in AGENTS.md §9), animated synced captions, the director's phonk (`phonk-beat-sync`), synthesised SFX, mix -14 LUFS / <= -1 dBTP.
- Strong hook in the first 1-2 s, one story, one twist, satisfying ending (loop back to the opening image when it fits).

## Pipeline
1. **Research** - `video-research` (free path). Pick the top-ranked original idea. Log to Obsidian 09.
2. **Script** - `yt-script` (`hookscore.py` on 5 hooks, keep the best >= 70) + `cinematic-screenwriting`. ~110-140 spoken words for 60 s. Write `src/films/<name>/SHOTLIST.md` with frame ranges.
3. **Music** - director's MP3 -> `phonk-beat-sync` (rights log, 60 s cue, `beatmap.json`). Story turn on the drop (35-45 s).
4. **Voice** - `voice-generation` (Kokoro), `speech-post.sh`, ffprobe each line < its caption window. Word timings for captions (`audio-understanding` / `lip-sync`).
5. **Animate** - `src/films/<name>/` with one `timeline.ts` (lines, captions, beats, hits, SFX, voices). Use the playbook below.
6. **QC on real renders** - stills at key frames, 6 s range renders around the hook, drop and ending, then the full render; `video-analysis`, `visual-quality-control` (qc_gate), `independent-quality-review`. Fix and re-render until it passes. Resource rules: `resource-management` (32 GB PC: `--concurrency=2` first, up to 4 only if > 6 GB RAM stays free; close Studio while rendering; one render at a time; drafts at `--scale=0.6666666666666666`).
7. **Thumbnail** - `youtube-thumbnail-system` (3 internal candidates, deliver 1; Shorts cover 1080x1920 + cover frame in the video).
8. **Package** - `youtube-packaging` (Shorts section): `out/<name>-deliver/` with exactly FINAL_SHORT.mp4, THUMBNAIL.png, YOUTUBE_TITLE.txt, YOUTUBE_TAGS.txt, YOUTUBE_DESCRIPTION.txt. Send those five with SendUserFile. Notes, reports and candidates stay internal (`_internal/`, Obsidian).
9. **Learn** - `production-learning`: verified improvements and failed approaches into Obsidian `06 Reviews and Lessons` / `11 Skills Upgrade Log`.

## Retention pacing (60 s)
| Time | Job |
|---|---|
| 0-2 s | Hook: the most extreme image of the story + a caption question/claim. Motion in frame 0, no fade-in, no logo. |
| 2-8 s | Stakes: who wants what, the counter/tag that will change. |
| 8-35 s | Build: a visual change every 1.5-3 s (cut, push-in, counter jump, prop), montage pairs on beats. Pattern interrupt every ~8 s. |
| 35-45 s | Turn on the phonk drop: the big hit (flash, shake, speed lines, impact). |
| 45-56 s | Payoff/resolution, slower, music break under voice. |
| 56-60 s | Ending: one big word or image; loop to the opening if possible. No 12 s title card (AGENTS.md §10 is for long-form): max 3-4 s ending card. |

## Animation playbook (mapped to skills)
- **Stick-figure acting, walk/run, body language, interaction**: `advanced-character-animation` + `facial-animation`. Walk = 2 steps per beat at running tempo, contact poses on beats; anticipation 3-6 frames before every big action; overlap on limbs (noodle lag 2-3 frames); reactions in the other character 4-8 frames after the action.
- **Transitions**: hard cuts on bars; whip/smear (motion-blur streak 3-4 frames) or match-cut on shape for montage; flash-cut only on hits.
- **Competition/progression**: counters (`DayCounter`, `RepPop` in `src/components/UI.tsx`: spring overshoot on each change, tick SFX), tags above heads, progress bars/towers that grow on beats, side-by-side split for rivals.
- **Cameras**: `cinematic-camera`. Slow push-in on emotion, punch-in (scale 1.0 -> 1.15 in 4 frames) on beats, shake decays in 8-12 frames. 9:16 framing: subject in the upper-middle third, captions in the top or middle band, keep the bottom 22% clear.
- **Lighting**: `cinematic-lighting`, AGENTS.md §3 (Glow + FloorPool).
- **VFX**: `cinematic-vfx` (Shatter, sparks, speed lines, glow pulses on beats).
- **Captions**: `remotion-captions` + word timings. 1-3 words on screen, Bangers ~110-140 px, white with ink stroke, keyword in yellow `#ffe14a`, pop in on the word (scale 0.8 -> 1.08 -> 1 over 5 frames), middle-upper band, never under the YouTube UI.
- **Beat sync**: `phonk-beat-sync` rules.
- **Voice sync**: lines placed 4-12 frames after their caption appears; mouths from `lip-sync`.


## 3D pipeline (Blender + Three.js + Remotion), added 2026-12-19
Blender builds characters/props (GLB, `blender-to-threejs`); Three.js (R3F) renders the lit world, camera, shaders, particles (`threejs-*`, `remotion-threejs`); Remotion times everything to the frame, mixes audio and renders. Sub-skills: shorts-research, shorts-script, shorts-animation, shorts-cinematography, shorts-sound-design, shorts-editing, shorts-thumbnail, shorts-seo, shorts-quality-control. Reference implementation: composition `Gate-Short` (`src/films/gate/`).
