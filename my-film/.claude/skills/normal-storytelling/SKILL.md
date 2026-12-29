---
name: normal-storytelling
description: "Use when the story, script or shot list of a Normal film (animated storytelling with drawn people) is written: one strange rule that touches the hero's body in the first seconds, a calm face, the reason held back, things one can measure without words, an end that stops. Works together with viral-story-formula. Not for Stickman or Roblox Style."
---

# Stories for Normal films

> **First look at the engine.** Look at which engine this film's `film.py` is made from (the first lines of the file say it). The keys `touch`, `ride`, `props`, `gone` and `still`, `acting2.py`, `turntable.py` and the base-next examples exist only in `studio/blender/base-next`; `people2.py`, `props2.py`, `places2.py` and `camera2.py` belong to it too. A film made from `studio/blender/base` (or older) does not have them: never use these keys there and never change its engine; use the rules of this skill with the means of base/ (`studio/blender/cinema.py`, `studio/blender/motion.py`, `studio/blender/rooms/`).

## Purpose
Turn a story into pictures that work without sound: what is shown, in which order, and what is held back.

## When to use
After the idea passed `viral-story-formula` and before `shots.py`. Lines: `cinematic-screenwriting`. Openings: `hook-lab`. This skill only adds what is special for Normal.

## Techniques
- **The impossible thing touches the hero's body within 8 seconds** (in a Short: in the first picture) and the face stays calm.
- **Or: a sensible person does something senseless with an everyday thing.** Show the what at once. Hold the why back, then answer it with something one can draw.
- **A rule about you**, not a scene that happens near you.
- **Make it measurable without words:** a height, a price and a wage, a wave, a square that was full and is empty.
- **A visible crowd that is wrong**, and the same crowd later.
- **One feeling per picture.** The big change of the face comes once.
- **At the highest danger a quiet picture from a kitchen explains it**, then back.
- **Stop on the biggest picture.** No question, no recap, no goodbye.
- Every sentence gets its own picture, and one that only explains is deleted.

## How we do it
Shot list with six columns: words, what one sees with the sound off, who acts and who listens, size (from an eye to a coin), place with hour and weather, what is still held back. Then `shots.py`; the pattern is the `shots.py` of the engine the film is made from (`studio/blender/base/shots.py` or `studio/blender/base-next/shots.py`).

## Examples from our films
- Good idea, clear without sound: `src/films/auto12232/script.json` (the rain erases the father, the umbrella is too small).
- Its weak part: many lines in the same size, light and place, so the turn does not feel like one.

## Common mistakes
- Explaining the rule before it happens.
- Banter between two people as an opening.
- Fast cutting instead of a question that stays open.

## Quality checks
- Read only the column "what one sees". Is the story still there?
- Name the second in which the body is touched, the second in which the why is answered.

## Sources
- `research/controls-styles/MIKO.md`, `research/controls-styles/REFERENCES-WATCHED.md`: what was seen, with film and time (2026-12-23)
- `research/controls-styles/watched/NORMAL-MORE.md`: Niko and Ricks Clips (2026-12-23)
- `studio/knowledge/STORYTELLING_RULES.md`

## Proven
- Nothing yet: no film written with this skill has been published.

## Experimental
- All techniques above. They come from ten films of two creators and four of a third: differences that were seen, not causes.
