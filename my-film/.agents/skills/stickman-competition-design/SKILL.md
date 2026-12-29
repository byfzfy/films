---
name: stickman-competition-design
description: "Use when a film has animation: stick / Stickman and a contest is planned: a rule that is clear in one second, lanes or one arena, live score that only counts what is seen, growing danger, who goes out when, tall layout with board and labels, and no dead time."
---

# Building the contest

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again: cinematic 3D stick figures, first reference MindFrame Animation. For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
The viewer must know at every moment who leads, what the rule is and what comes next.

## When to use
For every film with points, rounds, lanes or survivors.

## Techniques
**1. The rule fits on the title.** Four words at most: what kills or what counts.

**2. Lanes or one place?**

| | Lanes (`views`) | One place |
|---|---|---|
| good for | same task, comparing rhythm | they disturb each other, falls, crowds |
| limit | 2 to 4 | 3 to 5 people |
| cost | one picture per lane | one picture |

**3. A number may only rise when the point is seen.** Count from the movement, never by hand.

**4. It gets harder in steps the viewer can see**: water higher, pillar smaller, beat faster.

**5. Plan of leaving.** First out before the middle, second in the last third. Between them somebody nearly goes out.

**6. The lead changes at least once.** If not, show why the leader is in danger.

**7. Every 1 to 3 seconds something new**, but only in one lane at a time.

**8. Tall layout**: title at the top, board to 27 % of the height, people between 27 and 78 %, nothing important lower or in the right 12 %.

## How we do it
`views=[dict(area=(0, 0, .333, 1), act=, cam=), ...]`, `HUD` kinds title score count timer bar dots out names say: `studio/blender/stick/README.md`.
`data` warns when a number changes without its person in the picture and when heads are behind the board. `free=1` switches the first warning off for one entry; use it only when the counting goes on in a scene that shows somebody else.

## Examples from our films
- `studio/blender/zzsticktall/shots.py`: six scenes, three lanes, then two lanes after the first is out. Scores come from `reps`.

## Common mistakes
- Score boxes over the heads.
- Everybody in the same rhythm.
- A score that jumps while the lane is empty.

## Quality checks
1. Stop anywhere: who leads, what is the rule?
2. `data` without warnings about `HUD`.
3. Compare three numbers with the counted movement on the strip.

## Sources
- `research/controls-styles/watched/STICKMAN.md` parts 2 and 4, `studio/blender/stick/stick_beats.py`

## Proven
- Technically: numbers and movement agree in `zzsticktall`, because both come from the same source.
- With viewers: nothing. No film in this style has been published (2026-12-23).

## Experimental
- Times for the first and second one to leave.
