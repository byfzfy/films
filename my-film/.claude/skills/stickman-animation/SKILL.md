---
name: stickman-animation
description: "Use when a film has animation: stick / Stickman and somebody moves: walk, run, jump, push, lift, climb, fight, fall, get up, work, win and give up; step and hit times that were counted, weight, planted feet, different rhythm per person, hands on things, and how to find sliding or frozen movement."
---

# Movement of stick figures

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again: cinematic 3D stick figures, first reference MindFrame Animation. For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
Without a face movement is all the acting there is. It must have weight and belong to one person.

## When to use
When `act=` is written, and when a strip looks stiff, floating or sliding.

## Techniques
**1. Times that were counted** (pictures of the watched films; ours are set close to them):

| Movement | Time |
|---|---|
| walk, one step | .46 s (tense .28) |
| run, one step | .31 s, sprint .20 s |
| punch | wind-up .33, strike .05, follows .17, back .20 |
| fall to the ground | about .43 s, then lie still .5 s or longer |
| heavy lift or push | long wait, short release |

**2. The step keeps its time, the length changes.** Faster means longer steps, not whirling legs.

**3. Weight.** The body goes before the arms. Knees give in the first picture after a landing. After an effort: stand still for a moment.

**4. Rivals never move in step.** Other speed, other start, other breaks. The engine already gives every person an own tempo.

**5. Extreme poses.** A pushing body is one slanted line. If the black shape does not tell the verb, the pose is too small.

**6. Fright and thought.** Head turns at once, then hold a second. The hold is the acting.

**7. Always a little life, but not wobbling.** Breathing and weight shifts are built in. A figure that waits longer than two seconds needs a look, a shift or a job.

**8. Getting up is shown.** Never cut from lying to standing.

## How we do it
```python
act=dict(D=[(0, "stand", -2, 0, 0), (.4, "stand", 1.5, 0, 0, 2.2), (2.8, "pushup")], M=[(0, "squat@1.3+.2", 1, .6, 180)])
gait=dict(D="run")   jump=dict(D=[(1.2, .6, .5)])   cling=dict(D=[(2.3, 9, "R", (1.3, -.5, .6))])
```
The second in a line is when somebody **sets off**, the last number how long it takes. All movements: `studio/blender/stick/stick_acts.py`, pictures `studio/blender/stick/pictures/movements.jpg`.

## Examples from our films
- `studio/blender/zzstickwide/shots.py`, scene `fall`: runs, trips, lies still, the light rolls away. Scene `dark`: crawls and takes it (`cling`).
- `studio/blender/zzsticktall/shots.py`: three people with the same rope and three rhythms.

## Common mistakes
- Reading the first number as the moment of arrival. Then everybody stands and slides later.
- A new movement exactly on the cut.
- A distance and a time that ask for a speed nobody has: walk 1.0 to 1.8 m/s, run 2.5 to 4.3.

## Quality checks
1. `data`: `FEET` line and every `MOVE` line.
2. `blender -b --factory-startup -P studio/blender/stick/feet_check.py -- <film>` measures the drawn feet. Below 15 mm in a thirtieth of a second nobody sees it.
3. Strip of every fourth picture of each scene, looked at.

## Sources
- `research/controls-styles/watched/timing.json`, `research/controls-styles/watched/STICKMAN-2.md` (20 rules), `research/controls-styles/watched/STICKMAN.md` part A6

## Proven
- Measured on `studio/blender/zzstickmove/`: 91 looks at a standing foot, middle .6 mm, worst 13 mm (fall and getting up).
- With viewers: nothing. No film in this style has been published (2026-12-23).

## Experimental
- Still guesses: step times of trudge, limp, sneak, march and heavy, sad walk, times of fainting and giving up, parts of kick and uppercut.
