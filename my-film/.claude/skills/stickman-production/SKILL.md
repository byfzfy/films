---
name: stickman-production
description: "Use when a project has the style stick / Stickman, from the idea to the finished video: which engine and files belong to it, the working order, which stickman skill for which step, lanes or story, phonk or no music, commands, drawing times, and how to make sure no other style is used by mistake."
---

# Making a Stickman film

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again: cinematic 3D stick figures, first reference MindFrame Animation. For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
One way from idea to finished file that uses the 3D stick engine and nothing else.

## When to use
First, whenever `src/films/<film>/style.json` says `stick`. It points to the skill for each step.

## Techniques
**1. Three styles, three engines.** Normal, Roblox Style and Stickman never replace each other. If something is missing in the stick engine, say so and stop; do not finish the film with another engine.

**2. Choose the form first.** It decides sound, format and cost.

| Form | Read | Sound | Picture |
|---|---|---|---|
| battle, lanes, live score | `stickman-trait-battles`, `stickman-competition-design` | the song the director uploaded (`stickman-music`), else sounds only | tall, lanes |
| survival, one falls after the other | the same, `stickman-physics` | uploaded song or only sounds | tall, one place |
| personal story, day counter | `stickman-discipline-stories` | no music | tall or wide |
| film without words | `stickman-visual-metaphors` | no music | wide |

**3. Order.** Idea and story (`stickman-storytelling`), last picture, people (`stickman-character-design`), place (`stickman-environments`), scenes with movement (`stickman-animation`) and camera (`stickman-cinematography`), sound, picture check (`stickman-quality-control`), render, check again.

**4. Few places, much movement.** Every new place costs building time in Blender and explains itself anew. One to three places for a Short.

**5. Lanes cost time.** Every lane is a whole picture of its own.

## How we do it
```
studio/blender/<film>/film.py + shots.py     copy studio/blender/zzstickdemo/
src/films/<film>/  style.json script.json voice.json sound.json render.json Overlay.tsx
python -X utf8 studio/render/render.py <film> draft|preview|production
```
- Everything about fields and commands: `studio/blender/stick/README.md`. What the website relies on: `studio/blender/stick/CONTRACT.md`.
- Without a voice: `script.json` with empty `segments` and `LENGTH` in shots.py.
- Mix and check run with the audio Python: `D:/studio/venvs/audio/Scripts/python.exe -X utf8 studio/editor/mix.py <film>`, then `studio/editor/qc.py`.

## Examples from our films
- `studio/blender/zzsticktall/shots.py`: 26 s battle, tall, three lanes, live score, 6 scenes.
- `studio/blender/zzstickwide/shots.py`: 38 s story without a word, wide, 9 scenes in 5 places.

## Common mistakes
- Copying a film.py of another style: then the wrong engine draws. `data` must print `STYLE stick`.
- Adding music by yourself. Only a song the director uploaded for this film (`music.json`) may be in it, in every kind of story: skill `stickman-music`. Never make or download one.
- Rendering in full quality before anybody looked at strips.

## Quality checks
1. `data` prints `STYLE stick` and 0 warnings, or only planned falls.
2. `src/films/<film>/film.json` carries `"style": "stick"`.
3. Preview seen on strips, then `stickman-quality-control`.

## Sources
- `studio/blender/stick/README.md`, `studio/blender/stick/CONTRACT.md`
- What was watched: `research/controls-styles/watched/STICKMAN.md`, `research/controls-styles/watched/STICKMAN-2.md`

## Proven
- Technically: both test films went through data, stills, preview, mix and check (2026-12-23).
- With viewers: nothing. No film in this style has been published (2026-12-23).

## Experimental
- The order above and the table of forms: our plan, not tested on viewers.
