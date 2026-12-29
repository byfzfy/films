---
name: blocky-rendering
description: "Use when a Roblox Style film is drawn: Blender with the classic body (Three.js still has the old look), how to see that the right body was used, preview and full quality, native 60 pictures a second, tall and wide, only changed scenes, going on after a stop, and what to check in the finished pictures."
---

# Drawing a block film

## Purpose
Get real 60 pictures a second in full quality, in a time we can wait for, without filling the memory of this PC.

## When to use
Before a preview or a full render, when a render is slow or stopped, and when somebody asks for the Three.js engine.

## Techniques
1. **Blender is the engine** for Roblox Style: the classic body, the drawn faces, the golden light, the places and the Live Studio view are only there.
2. **Three.js (`src/blocky/`) is not used for Roblox Style films** until it has the same look. It still draws the older people with the big head (decision of 2026-12-23 in `research/roblox-style/PROGRESS.md`). Also not for one scene or a crowd in the back.
3. **Never the engine of the drawn people.** The website stops a Roblox Style film whose `film.py` does not run `blocky/engine.py`.
4. **See that the right body is used.** After `node studio/web/cli.mjs data <film>`, `src/films/<film>/plan.json` says `body` classic and `fallback` null. If `fallback` holds a text, the rig file in `D:/studio/assets/starter-rigs/` is missing: do not make the full render.
5. **Really 60.** Time is counted in steps of 1/30 s, and the half steps are drawn too. No doubled pictures and no calculated in-between pictures.
6. **Preview first**: 540 x 960 with 30 pictures a second. Full quality only after the preview was looked at.
7. **Only changed scenes are drawn again.** Every scene has a fingerprint. A changed word elsewhere costs nothing.
8. **Stop and go on.** Finished pictures stay in `C:/Users/gabri/studio-cache`. Starting the same command again goes on where it stopped.
9. **One render at a time.**
10. **The rig file is only read.** It never goes into OneDrive, the project, a delivery or an upload. A finished video may contain the figure, the file may not be shared.

## How we do it
```
python -X utf8 studio/render/render.py <film> preview|production
```
Shorts are 1080 x 1920, long videos 1920 x 1080 (`"wide": true` in `src/films/<film>/render.json`). Both have 60 pictures a second. The guide of the director's package draws 24; our 60 stays.

Time: with the **old** body a 60 s video was planned with 30 to 41 minutes (measured 2026-12-23, `research/roblox-style/PROGRESS.md`). With the **classic** body, measured the same day with 3 Blender programs at 60 pictures a second: `blockyclassic` (tall, street, 2 people) 688 pictures in 329 s, 2.1 a second; `blockyclassicw` (wide, living room, 3 people) 616 pictures in 403 s, 1.5 a second, while other programs used the card for a part of that time. So a 60 s video takes about 30 to 40 minutes. A film with many people was not timed.

**The graphics memory (8 GB) is the limit, not the programs.** Two renders at once filled it and mine fell from about 2 pictures a second to 4 a minute. Changing only sound or captions needs no Blender: `render.py <film> production --kept` took 33 s.

## Examples from our films
- `src/films/blockyclassic/`: test film with the classic body. It went through the whole line on 2026-12-23; frames of the finished video were looked at.
- `src/films/blockytest/` (tall) and `src/films/blockywide/` (wide): older test films. They say `BODY = "toon"` in their `shots.py`; do not copy that line.

## Common mistakes
- Judging a render by "it ended without an error". Look at the pictures.
- Copying `shots.py` of an old test film with its `BODY` line: the new film silently gets the old people.
- A crowd, a forest and rain in the same scene: too slow and too busy.
- Keeping the cache in OneDrive or on the nearly full D: drive.

## Quality checks
- `studio/editor/qc.py <film> <video>`: size, pictures a second, doubled pictures, loudness, captions.
- Look at the first, the middle and the last picture of every scene, and at strips of the fast ones.
- Compare the number of really different pictures with the number that should be there.
- Program checks are not a review. Say who really looked and who really listened.

## Sources
- Our engine: `studio/blender/blocky/engine.py`, `classic.py`, `stage.py`; renderer: `studio/render/render.py`; licences: `studio/blender/blocky/assets/CREDITS.md`; example with the classic body: `studio/blender/blockyclassic/`
- The look the director wants: `research/roblox-style/GUIDE-KREELUX.md`; decision and state: `research/roblox-style/PROGRESS.md`; brief: `research/roblox-style/BRIEF.md`

## Proven
- Nothing with viewers: no Roblox Style film has been published (2026-12-23). What the test films showed is written in `research/roblox-style/PROGRESS.md`.

## Experimental
- All times and numbers above are working rules of this studio, taken from our normal films and the test films. They are not measured on viewers yet.

## Lessons
`node studio/web/cli.mjs lessons scenes <film>` before the step. New ones with `... learn <category> "<rule>" --evidence "<proof>"`. A lesson without proof stays untested.
