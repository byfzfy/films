---
name: stickman-trait-battles
description: "Use when a film has animation: stick / Stickman and traits compete: choosing rivals that need different ways, one task, behaviour table, who fails by what, the turn from character and not from luck, phonk beats, live score, and endings without a closing question."
---

# Trait against trait

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again: cinematic 3D stick figures, first reference MindFrame Animation. For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
A battle in which everybody loses or wins because of who he is.

## When to use
For battles with two to four traits. Rules, score and lanes: `stickman-competition-design`. Movement of each trait: `stickman-animation`.

## Techniques
**1. The task asks the question.** Choose it so that a strength becomes a weakness: speed on a task that needs rhythm, talent on one that lasts.

**2. Rivals that solve it differently.** Write per person: how he starts, what he does at the obstacle, what costs him, where he ends. Two equal lines: remove one.

**3. The favourite leads first.** The one who will win is unremarkable in the first half, but the viewer can see why he is not getting tired.

**4. Everybody fails by his own trait.** Motivation speeds up and gets caught. Talent looks at the audience. Never by a stone out of nowhere.

**5. The turn lies on the drop** of the track, and it is an action.

**6. The fallen ones stay in the picture or on the board**, crossed out.

**7. Not always Discipline.** Sometimes Laziness finds the lever, sometimes Fear is right. Otherwise everybody knows the end in the first second.

**8. End**: the last one still does it. Stop there, no question. The question belongs into the pinned comment.

## How we do it
```python
from stick_beats import beat, bar, drop, reps
act=dict(M=[(0, "rope@1.25"), (drop(), "ropemiss")])
HUD = [dict(k="score", who="D", keys=reps(SHOTS, LENGTH, "D"))]
```
Music only when the director uploaded a song for this film: `stickman-music`, `beatmap.json`. Without it the film runs on a silent grid of 130 beats a minute and stays without music.

## Examples from our films
- `studio/blender/zzsticktall/shots.py`: jumping rope on pillars. Motivation jumps too fast and is caught on the drop, Talent shows tricks and misses later, Discipline lands on every beat.

## Common mistakes
- Same task, only different speed.
- Labels instead of behaviour.
- The task of a well known film again: a year on a bar, a mine with diamonds, stones with insults. Find another.

## Quality checks
1. Without labels: who is who after five seconds?
2. Could two rivals swap their ends? Then it is luck.
3. Does every point happen in the picture?

## Sources
- `research/controls-styles/watched/STICKMAN-2.md`, older recipes `stickman-rivalry-shorts`

## Proven
- Older battles of ours with another look: "Stayed to watch" values in `CLAUDE.md` section 18, 2026-12-21. They say nothing about the new look.
- With viewers: nothing. No film in this style has been published (2026-12-23).

## Experimental
- Turn on the drop, favourite first: seen in films of others, not measured by us.
