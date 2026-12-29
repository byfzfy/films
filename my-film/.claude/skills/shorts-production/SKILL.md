---
name: shorts-production
description: "Use when making a YouTube Short (9:16, up to 180 s) for this channel: fixed facts, pacing table, caption and safe-zone numbers, the difference between story Shorts and battle Shorts, and the quick checks. The order of steps for every film is in autonomous-film-production."
---

# Shorts

> **Every Short, Normal and Roblox Style:** also work through the skill `shorts-retention-strategy` (eight questions before production, review of the finished video, lessons in `studio/knowledge/shorts-mastery.json`).

## Purpose
A Short sends people to a long video. It must stop the thumb, tell one story, and end when the story ends.

## When to use
For every tall video. Long videos have priority (`CLAUDE.md` section 22). The bunny show has its own skill, `mommy-shorts`.

## Techniques
**Fixed facts:** 1080x1920, 60 pictures a second, 180 s at most, best 25 to 50 s. Up to 180 s is allowed since 2026-12-23 (director) when the story needs it; every extra second must earn its place. A tall video of at most 180 s is a Short: the format decides, never the length alone. No black bars. -14 LUFS, peak at -1 dBTP or lower. 2D drawn people in a 3D world, no stick figures. Own narrator, recorded and licensed sounds.

| | Story Short | Battle Short |
|---|---|---|
| Music | none | phonk supplied by the director (`phonk-beat-sync`) |
| Text on screen | captions only | one question all the time, names, score |
| Length | 25 to 50 s | 18 to 45 s |
| Turn | at half to two thirds, by 0:35 | on the drop |

| Time | Job |
|---|---|
| 0 to 2 s | The impossible or the worst thing is already happening. Strong movement in the first half second |
| 2 to 8 s | What is wrong, for whom, what will be lost |
| 8 to 35 s | Every 1.5 to 3 s something new that matters. A break in the pattern about every 10 s |
| by 35 s | The turn |
| last 4 s | The line that changes the meaning. Then stop: no card, no question, no goodbye |

**Never:** white flash, fade-in, "X seconds earlier", title over the first picture of a story, zoom or shake on every cut.

**Captions:** 1 to 3 words, Bangers about 104 px, white with dark line, key word yellow, not in the lowest 22 % and the right 12 %.

## How we do it
```
python -X utf8 studio/render/render.py <film> preview
python -X utf8 studio/render/render.py <film> production
python -X utf8 -I scripts/hook-check.py out/<film>-final/<video>.mp4
D:/studio/venvs/audio/Scripts/python -I studio/editor/qc.py <film> <video>
```
Newest Short to copy from: `studio/blender/shadow/` and `src/films/shadow2/`; new films start from `studio/blender/base/`.
Delivery: `youtube-packaging`.

## Examples from our films
- Story: `src/films/shadow2/` (53 s, 37 scenes, no music).
- Battle: `studio/blender/penalty/lanes.py` ("10 Shots", 74.6 % stayed, Studio 2026-12-21).

## Common mistakes
- A long story squeezed into a minute: people and events lose their introduction.
- Three ideas in one Short.
- The same trap with other colours.

## Quality checks
- Muted test and sound-only test (`hook-lab`), all checks in `visual-quality-control`.
- One person retells the story in two sentences.

## Sources
- `CLAUDE.md` sections 14 and 18 to 21; `studio/knowledge/SHORTS_ANALYTICS.json`

## Proven
- Openings with question, rivals and score; no flash, no rewind (our own numbers, few videos).

## Experimental
- The whole story format without music and without title text: waits for its first numbers.
