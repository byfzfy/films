---
name: stickman-quality-control
description: "Use when a film has animation: stick / Stickman and stills, strips, preview or the final video are checked: programs to run and what their lines mean, a list of faults found in this engine, comparison with the reference at phone size, sound check without hearing, and an honest report."
---

# Checking a Stickman film

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again: cinematic 3D stick figures, first reference MindFrame Animation. For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
Find what the engine does wrong before the director sees it, and never claim more than was looked at.

## When to use
After every change of scenes, before production, and on the finished file.

## Techniques
**1. Order**: `data`, stills, strips, cuts, feet, preview with text, mix, production, checks on the file, looking at the file.

**2. Look at strips.** Every scene, pictures 3 to 7 apart. Stills hide sliding, floating and frozen people.

**3. Faults that really happened here**

| Look for | Cause |
|---|---|
| head behind the score board | camera aimed too low |
| somebody stands and then slides | first number in `act` read as arrival |
| lying figure sunk into bed or slope | wrong height, wrong spot |
| camera in the ground on the mountain | world heights |
| thing far from the hand | `hold` point is not where `cling` reaches |
| number stands still although he works | he is missing in `act` of a scene |
| both rivals in step | same clip without `@` and `+` |

**4. Beside the reference.** Same scale, 200 px. Ask: who is clearer, who has more depth, who has more weight? Write down what is still weaker.

**5. Say who looked and who listened.** Programs measure loudness, nobody here hears.

## How we do it
```
blender -b --factory-startup -P studio/tools/scene_audit.py -- <film>
python -X utf8 studio/tools/cuts.py <film> --probe
blender -b --factory-startup -P studio/blender/stick/feet_check.py -- <film>
D:/studio/venvs/audio/Scripts/python.exe -X utf8 studio/editor/qc.py <film> <video>
```
What may be ignored, with a reason: "foot slides" and "jumps in one picture" in a planned fall; "stands still" for somebody who lies after a fall or waits on purpose; "the camera does not move" in an orbit.

## Examples from our films
- `studio/blender/stick/pictures/before_after.jpg`: old flat look beside the new one.
- `studio/blender/stick/pictures/reference.jpg`: our pictures beside pictures of the reference. For our eyes only, never in a film.

## Common mistakes
- Trusting 0 warnings. In `zzsticktall` there were 0 warnings while a board covered the heads; the check was added afterwards.
- Judging the look on a big monitor only.

## Quality checks
1. Every scene seen on a strip, faults written down, repaired, seen again.
2. First picture: trouble, question or score, no empty or dark start.
3. Last picture: an action, no board, no question.
4. Report has a part "what is still weak".

## Sources
- General: `visual-quality-control`, `independent-quality-review`. Reference: `research/controls-styles/watched/STICKMAN.md` part A7

## Proven
- The faults in the table were found with this order on our two test films (2026-12-23).
- With viewers: nothing. No film in this style has been published (2026-12-23).

## Experimental
- Limits for sliding (15 mm) and size (10 %) are ours.

## Arms and legs in a run (2026-12-24)
- shots.py ends with `import stick_body; stick_body.on(globals())`. Without it the elbows of runners bend backwards (measured in 15 of 40 scenes of auto12242). `node studio/web/cli.mjs arms <film>` puts the line there.
- No own hand keys while somebody runs, unless the hand holds something.
- Look at `limbs`: the elbow stays behind the hand and on its side, the left arm goes forward with the right leg, the forearm never flaps alone.
- Measured here: elbows, knees, arms against legs, forearm through the body, sliding feet, statues. Only seen: hands on things, crossed limbs in the drawing order.
