---
name: hook-lab
description: "Use to write, score and test openings: five hooks per video, eight scores, what our own Shorts showed about the first seconds, tests at 24 h, 48 h, 7 and 30 days, and how to read swipe-away and the retention curve without inventing numbers. Covers anti-swipe work and audience psychology."
---

# Hook lab

## Purpose
Find the opening with the best chance, and learn from real viewers afterwards.

## When to use
Before a script is recorded, before the first scene is built, and at every number check after an upload.

## Techniques
**What makes people stop:** something already goes wrong, they understand it in half a second, and one question stays open. **What keeps them:** the answer comes nearer, gets more expensive, and is worth it.

**Five hooks, five different kinds.** Never five wordings of one idea.
1. The impossible thing is happening ("You are falling into the sky").
2. The rule and its problem in one breath ("Strong enough to lift a car. Only one problem.").
3. A loss or a betrayal ("Yours ripped itself off your feet, and ran.").
4. A clock or a count the eye can follow.
5. Two or more sides, a question and a score (battle Shorts only).

**Eight scores, 1 to 5, each with one sentence why:** first picture clear, trouble at once, curiosity, feeling, movement, clear without sound, reason to stay, strength of the ending it promises. A score below 3 anywhere sends the hook back. These are our estimates, never "predicted views".

**The first two seconds**
- 0.0 s: the event is running. No title, no fade, no flash, no logo, no "imagine".
- 0.0 to 0.5 s: a strong movement in the middle of the picture.
- by 1.0 s: the first sentence says what is wrong, to "you".
- by 2.0 s: a second event, or a face that reacts.
- The hook must promise the real ending. A hook the story does not pay back loses the viewer twice.

## How we do it
`src/films/<film>/hooks.json` holds the five with `line`, `picture`, `type`, the scores and `why` for the chosen one (example: `src/films/strength/hooks.json`).
```
python -X utf8 -I scripts/hook-check.py out/<film>-final/<video>.mp4         # first picture, movement in 0.5 s, no flash
python -X utf8 studio/tools/learn.py due                                     # which videos need numbers now
python -X utf8 studio/tools/learn.py add "<title>" 24h stayed=61 viewed=78 views=1200
```
**Reading the numbers**
- `Stayed to watch` judges the opening. `Average percentage viewed` counts only the people who stayed: it judges the rest.
- Flat curve: they watch to the end. Dip: they left or skipped; the cause is mostly two or three lines before. Peak: watched again or shared.
- Under about 1,000 views write "too early".
- One change per test. Write the question, the change and the end date into `studio/knowledge/tests.json` before the upload.

## Examples from our films
| Short | Stayed (Studio, 2026-12-21/22) | Opening |
|---|---|---|
| 10 Shots | 74.6 % | question, named rivals, live score, first shot already flying |
| Boulder | 59.1 % | question and four rivals already pushing |
| Trap | 44.5 % | small falling figures |
| Flood | 43.0 % | flash and rewind |
| No Shadow | 36.6 % | title and captions together |
| Bridge | 34.2 % | flash and rewind |
- New style, no numbers yet: `studio/blender/shadow/shots.py:82` (a blow on picture 0, the shadow tears at 1 s), `studio/blender/fallup/shots.py:87`, and the first scene of Strength (film still in work).

## Common mistakes
- Explaining the world before showing it.
- Starting on the moment before the trouble.
- Two things to look at in the first second.
- Choosing the hook that sounds best. Read it without sound: only the picture.
- Blaming the topic after one weak Short.

## Quality checks
- Muted test: show the first two seconds without sound to somebody who knows nothing (or Gemini, with a fixed question). They must say who, where and what is wrong.
- Sound-only test: does the first sentence make you want the next?
- `hook-check.py` must pass. A pass means the known mistakes are missing, nothing more.

## Sources
- YouTube Help: Shorts "stayed to watch" and how views are counted, https://support.google.com/youtube/answer/12220281; audience retention curves, https://support.google.com/youtube/answer/9314415 (read 2026-12-23)
- Our YouTube Studio, 2026-12-21 and 2026-12-22: `studio/knowledge/SHORTS_ANALYTICS.json`
- One creator's report on 16 videos: "My Shorts Were Stuck at 1,200 Views" (YouTube twPFzwcJNhY, watched 2026-12-22)

## Proven
- With our viewers: question, rivals and score in the first picture (best Short); flash and rewind (two of the worst). Few videos, so a pattern and not a law.
- In our Shorts above 900 views, "stayed" and views moved together (correlation 0.8).

## Experimental
- Impossible opening without title text, two events in the first second, an ending that runs into the beginning. Tests `shadow-opening` and `loop-ending` wait for numbers.
