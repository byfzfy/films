---
name: autonomous-film-production
description: "Use when asked to make a whole film, long or short, from idea to finished files, or to go on with one: the order of steps, which skill belongs to each step, what file each step leaves, and when to ask the director. Also holds check_skills.py, the check for all project skills. Shorts details are in shorts-production."
---

# A whole film, step by step

## Purpose
Every step leaves a file, so work can stop anywhere and go on tomorrow.

## When to use
"Make a video about ...", "go on with the film". Read `PRODUCTION_STATE.md`, `AGENTS.md` (sections 18 to 24) and `node studio/web/cli.mjs brief` first.

## Techniques
**Decide alone:** idea, script, pictures, voices, cover, fixes. **Ask the director for:** permissions, logins, money, a missing song for a battle Short, a real blocker. **Never:** upload, publish or change the channel.

| Step | Read these skills | Leaves |
|---|---|---|
| 1 Research | video-research, production-learning | sources with dates |
| 2 Idea | viral-story-formula, hook-lab | one sentence, five hooks in `hooks.json` |
| 3 Script | cinematic-screenwriting | `script.json`, stranger test passed |
| 4 Voice | emotional-voice-direction, voice-generation | `voice.json`, voice files |
| 5 Scenes on paper | professional-film-director, shot-composition | job, feeling and look-at of every scene |
| 6 Places and people | environment-design, cinematic-lighting, character-design | `world.py` |
| 7 Movement | advanced-character-animation, facial-animation, cinematic-camera, scene-continuity | `shots.py`, `film.py -- <out> data` without warnings |
| 8 Effects | cinematic-vfx | dust, sparks, hits in `shots.py` |
| 9 Draft and preview | resource-management | whole film once in rough form |
| 10 Check and fix | visual-quality-control, scene-continuity | list of faults, fixed and checked again |
| 11 Sound | professional-sound-design | `sound.json`, mix |
| 12 Captions and cut | shorts-editing, remotion-editing | composition |
| 13 Final | resource-management, visual-quality-control | video, `qc.json`, reviews |
| 14 Cover and texts | youtube-thumbnail-system, youtube-packaging | folder `out/<film>-final` |
| 15 Learn | production-learning | lessons, what the film used, tests |

Before each step read what the studio knows: `node studio/web/cli.mjs lessons story|voice|scenes|sound|edit|render|check|pack`.

## Several agents at once (website, since 2026-12-23)
New videos of the website are made by a crew; `CONTRACT.md` ("Parallel production") has the details, Live > Agents shows it.
- **Plan first, then split.** One director writes the plan, the rooms, the people and a simple first version of every scene. Only then up to four animators take neighbouring scenes.
- **One file per agent.** An animator writes only `studio/blender/<film>/parts/<batch>.py`. A program tests it in Blender and joins it into `shots.py`. Never edit `shots.py` while a crew works.
- **One agent checks all cuts at the end.** People who draw separately end and begin in different poses: in the first real run five of eight cuts needed a repair.
- **Beside the scenes:** sound, captions, titles and covers. **Not beside each other:** two heavy jobs on the graphics card.
- Do not split what depends on itself, such as the story, or fewer than about six scenes.
Switch off: setting `crew` = 0. Mommy Shorts are still made one step after another.

## How we do it
New films copy `studio/blender/base/` to `studio/blender/<film>/` and change only `shots.py` and `world.py`; rooms come from `studio/blender/rooms/`. Older engines stay as they are.
```
node studio/web/cli.mjs lessons scenes long
node studio/tools/inspect.mjs <film> --quick
python -X utf8 studio/render/render.py <film> preview
```

## Examples from our films
- Whole set of files: `src/films/fallup/` (long) and `src/films/shadow2/` (Short).
- State between two days: `PRODUCTION_STATE.md`.

## Common mistakes
- Drawing before the script passed the stranger test.
- Polishing scene 3 while scene 30 does not exist.
- Waiting for an approval nobody asked for, or calling something approved that nobody saw.
- One huge final render as the first look at the film.

## Quality checks
- Delivery only with: whole film watched, faults fixed or named, sources for facts, licences written down.
- `D:/studio/venvs/audio/Scripts/python -I .claude/skills/autonomous-film-production/check_skills.py .claude/skills` after changing skills.
- After three tries without progress: tell the director honestly, with choices.

## Sources
- `AGENTS.md` sections 15 and 18 to 24, `research/studio-upgrade/BRIEF.md`

## Proven
- Files per step: productions were stopped and continued several times without loss.

## Experimental
- Reading lessons automatically before every step (since 2026-12-23).
