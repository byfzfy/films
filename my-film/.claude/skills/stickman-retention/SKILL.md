---
name: stickman-retention
description: "Use when a film has animation: stick / Stickman and must hold viewers: first second with all rivals in action, one running measure, something new every one to three seconds, lanes and split panels, timing of effort, hit and fall, time jumps without black cards, endings, and a check of the finished video in pictures."
---

# Keeping viewers in a stick figure film

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again (3D stick figures, first reference MindFrame Animation). For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
Turn a clear situation into a film nobody leaves, second by second.

## When to use
While writing the shot list, and again on the finished video. General order for every Short: `shorts-retention-strategy`. Story: `stickman-storytelling`. When they disagree, `CLAUDE.md` wins.

What we know: pictures and public views of one channel. How long people watched is private, so **every "why" here is judgement**.

## Techniques

**1. First picture is already the middle.** All figures visible, all at work, danger there, question or title readable. Light on in picture 0. (Most films we watched start black for 0.1 to 0.2 s, the weak and the strong ones; we do not, by rule.) First movement by 0.13 s, first strain or mistake by 1 s.
- Weak starts we saw: two men stand and talk; two tiny figures stand still; the win shown first.

**2. One arrangement for the whole Short.** Eleven of the 13 Shorts with 1M views or more stay in one situation. Tension grows inside it. If the situation must change, the hero, the goal and the measure stay.

**3. One measure always runs.** Number, water, height, pile, light, distance. At any second one look tells who is ahead. It never jumps without a reason and never lies.

**4. Something new every 1 to 3 s**, and only one new thing at a time: a word, a figure that stops, new weather, a near picture, a tool that breaks. In lanes one figure speaks, the others go on working in their own rhythm.

**5. Lanes and panels.**

| Figures | Arrangement (tall) | Figure height |
|---|---|---|
| 4 | four wide lanes on top of each other | at least 10 % of the picture |
| 3 | side by side at one thing, or three lanes | 15 to 25 % |
| 2 | two panels on top of each other, or two storeys in one place | 13 to 22 % |
| 1 | follow or room | 11 to 30 %, near 35 to 45 % |

Each lane has its own camera. It comes nearer when its figure decides something. The one who stops stays, grey.

**6. Effort needs time, release is short.** Measured, in seconds:

| Part | Time |
|---|---|
| wind-up normal / first big one | 0.13 to 0.27 / 0.5 |
| contact, pose stands still | 0.2 to 0.27 for the big hit, 0.03 to 0.07 for normal ones |
| slow tip after the big hit | 0.6 to 0.7 |
| fall flat | 0.3 |
| lying still before getting up | 0.3 to 0.5 |
| run / walk, per step | 0.33 / about 0.4 |
| eager / equal repetition | 0.3 / 0.5 to 0.6 |

Only one or two big hits in a film. A hit on everything is a hit on nothing.

**7. Time jumps inside the picture.** Snow falls, the path is worn, the pile is smaller, the number runs. No black card with "days later".

**8. The camera earns its move.** Goes along with work, comes nearer when something is decided, goes back when we shall see what has become of it. One big swing at most, only when it changes what we understand.

**9. Change of place** in 0.3 to 0.4 s: past a dark edge, with the movement, or a hard cut on the same pose.

**10. The end is the best picture.** The turn in the last quarter. After it 2 to 4 s, no text that explains, no question, no card. If the last pose fits the first, let it run round.

## How we do it
1. Shot list with four columns: second, what is new, what the measure shows, who acts.
2. Mark every gap longer than 3 s. Fill it with a consequence, not with an effect.
3. Preview, then strips: `studio/tools/cuts.py <film> --probe`, stills at 0, 0.5, 1, then every second.
4. Look small: one picture as wide as a phone lane.
5. `python -X utf8 -I scripts/hook-check.py <file>`, `studio/tools/retention.py`, then the review in `shorts-retention-strategy`.

## Examples
Made up: the lighthouse from `stickman-storytelling`. 0.0 four fires burn, four piles, wind. 0.8 the big fire eats half its pile. 4.0 first joke of Motivation. 9.0 he sits in the dark; the ship appears, only we see it. 15.0 snow, piles smaller, Obsession carries his chair in. 24.0 storm, three towers dark. 28.0 near: three logs, a hand, a small flame. 31.0 wide: the ship turns. End.

## Examples from our films
Only the two unpublished test films `studio/blender/zzsticktall/shots.py` and `studio/blender/zzstickwide/shots.py` (2026-12-23). They show what the engine can do and prove nothing about viewers.

## Common mistakes
- Title alone in the first second.
- Two texts at the same time, or speech in two lanes.
- All figures in step. It looks like a copy, and it is.
- Shake for a second. Shift one or two pictures and stop.
- Better movement to save a plan without a question. To our eyes the weak films we watched move just as well (judgement).
- White or negative pictures in the first second, or more than two in a row.

## Quality checks
1. Picture 0: lit, all figures, action, goal. Yes to all four.
2. Any second without sound: who is ahead?
3. Longest stretch without something new: 3 s or less, except one chosen silence.
4. Feet do not slide in any strip.
5. Lowest 22 % and right 12 % free of text and heads in tall films.
6. No question, no card, no recap at the end.
7. Who listened, who looked: write it down. Estimates are called estimates.

## Sources
- `research/controls-styles/watched/STICKMAN.md`, parts A4 to A6, 4 and 6 (2026-12-23)
- "Stayed to watch" of our older films: `CLAUDE.md` section 18

## Proven
- **Nothing of ours in this new style yet** (2026-12-23).

## Experimental
- 1 to 3 s rule, sizes, all beat times. After an upload compare "Stayed to watch" and average percentage viewed (`production-learning`).

## Lessons learned
None from a film yet. `node studio/web/cli.mjs learn retention "Stickman: <rule>" --evidence "<film, number, date>" --film <film>`
