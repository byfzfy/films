---
name: advanced-character-animation
description: "Use when a body moves: weight, wind-up, follow-through, arcs, timing, walking, running, jumping, falling, landing, gripping, hugging, fighting, balance and breathing, with exact numbers for our Blender people (studio/blender/toon25.py, motion.py and the film template). Covers the twelve principles and the checks against floating, sliding, flickering and frozen people. Faces and eyes are in facial-animation."
---

# Body animation

## Purpose
A viewer without sound knows what the person wants, how heavy things are and what just hit them.

## When to use
Before writing `act=` keys and after the first preview of every film. Also when a review says "stiff", "floats", "slides" or "robotic".

## Techniques
**The twelve principles in our numbers** (time in seconds; the engine counts 1/30 s and draws 60 pictures)

| Principle | What we do |
|---|---|
| Squash and stretch | landing: hip drops to 55 to 65 % for 0.10 s, then back up in 0.25 s. Keep it in the pose, do not scale the body |
| Anticipation | small change 0.13 s (automatic), jump or punch 0.25 to 0.35 s, heavy lift 0.5 s and more |
| Staging | one person acts, the others hold a living pose |
| Key poses first | 2 to 4 poses per scene that tell it as black shapes; then the times; then the softness |
| Follow-through | hands, head and hips swing past and settle (automatic: springs) |
| Overlap | hips start, chest 0.05 s later, hand 0.1 s later, hair last |
| Slow in, slow out | transition 0.10 to 0.18 s is a snap, 0.25 to 0.35 s normal, 0.5 s and more heavy or sad |
| Arcs | a hand passes through a key in the middle, never straight through the body |
| Secondary action | breathing, a tug at the sleeve; smaller than the main thing |
| Timing | same poses, half the time: angry. Double the time: tired |
| Exaggeration | push the key pose, not the way to it |
| Solid drawing, appeal | weight on one leg, shoulders against hips, never a mirror pose |

**Weight.** Hips move over the standing foot before the other foot lifts. The heavier the thing, the wider the feet, the lower the body and the longer the wind-up. Show it with a tug, a rest, a harder tug, then the release.

**Contact.** Grip first, then lift. The hand closes 0.05 to 0.1 s before the thing moves. A grip ends only when the body is already in its next pose.

**Walk and run.** The foot on the ground stands still in the world. `run=` takes its phase from the distance, so it cannot slide. A run needs a start lean and one braking step.

**Jump and landing.** Crouch 0.25 s, off the ground 0.08 s, in the air as long as gravity says (`time = 2 x sqrt(2 x height / 9.8)`), toes first, squash, one step to catch the balance.

**Fall.** Knees, hands, belly: three contacts, not one flat dive. After a hit the head comes last.

**Balance.** After a push: arms out, one quick step, hips lower, then up. Without it the person looks nailed to the floor.

**Hold.** Never the same picture for more than 0.5 s: breath, a finger, a look. Freeze only as a hit-stop, 2 to 4 ticks, and only after the arm has arrived.

## How we do it
An act key is `(second, pose, x, y, facing in degrees, time to get there)`. x to the right, y away from the camera, 0 degrees looks right.
```python
# part of a scene in shots.py: a tug, a rest, a harder tug, the release
act = dict(Y=[(-.3, "goc", -1.14, .1, 0), (.12, "goc2", -1.16, .1, 0, .16), (.50, "goc", -1.12, .1, 0, .20),
              (1.10, "goc2", -1.18, .1, 0, .12), (1.24, "sitfall", -1.60, .1, 0, .28)])
extra = dict(stop=[(.07, 4)], hit=[.07], shiver=dict(Y=.010), run=dict(W=(.02, .66)), noant=1)
```
- `studio/blender/base/film.py:52` `anticipate()`: small wind-up of 24 % the other way when a change takes 0.26 s or less and the person stays in place. Switch off with `noant=1`.
- `studio/blender/base/film.py:102` `follow_through()`: springs on hands, hips, lean and head. Switch off for one person with `stiff=("Y",)` when a hand must stay on a thing.
- `studio/blender/base/film.py:95` `runcycle()`: run on top of any pose.
- `studio/blender/motion.py`: plants feet (`foot_world`), hangs the arms, puts gestures on stressed words (`beats`).

## Examples from our films
- Tug, rest, tug: `studio/blender/shadow/shots.py:83` (`tear`) and `:84` (`rip`).
- Punch in three pictures: `studio/blender/shadow/shots.py:124`, `:125`, `:126` (wind-up, fist on the face, flight through empty space).
- Hug without floating: `studio/blender/shadow/shots.py:130` (`home`): one kneels, one runs in, both rock and breathe.
- Weight: `studio/blender/strength/shots.py` (`drop`) and the scenes before it: trembling under the car, the knees give, the drop.
- Letting go, finger by finger: `studio/blender/fallup/shots.py:141` (`fingers`).

## Common mistakes
- A star jump to dodge. Stay low, turn toward the way out, one foot on the ground.
- `noant` missing in scenes on the floor: the automatic wind-up pushes hands under the road.
- A hug where one person hangs in the air.
- Both arms doing the same thing.
- Judging one still. A frozen scene looks perfect as a still.

## Quality checks
```
blender -b --factory-startup -P studio/blender/<film>/film.py -- D:/studio/<film> data      # warns: hand over 0.34 m or body over 0.26 m per tick, foot slides over 0.022 m
blender -b --factory-startup -P studio/tools/scene_audit.py -- <film> --shots <scene>       # floating, freeze, jump, slide, clipping, hand-over
blender -b --factory-startup -P studio/blender/fallup/flip_audit.py -- D:/studio/x shots 5 all 0   # arms and legs that flicker in front of and behind the body (copy it to the film's folder)
python studio/tools/motion_strip.py strip.png "<folder>/f_%05d.jpg" 8 240 0:48:3             # pictures 3 apart
```
Then look at full-size crops of feet, hands and faces. If a limb flickers, turn the person by 3 to 6 degrees.

## Sources
- `research/studio-upgrade/BRIEF.md`, part 6 (the list the director asked for)
- Animation Mentor and Animator Island on weight and lifting: lower the body first, wider stance, staggered head and arms (search summary 2026-12-23, pages not opened)
- AnimSchool lecture notes, https://blog.animschool.edu/tag/camera-tips/ (read 2026-12-23)

## Proven
- Hug: blind test new against old 4 to 0; "floats" said 4 of 4 times before, 0 of 4 after.
- Punch in three pictures, low dodge, springs, planted feet, fall in three contacts: seen on our frames.
- Pictures 3 frames apart find what stills hide (Shadow v2 opening stood still for 1.8 s).

## Experimental
- The times for jump, squash and balance step are working values. They have not been compared with other values in a blind test.

## Added for Normal films (2026-12-23, base-next)
Only for films whose `film.py` is made from `studio/blender/base-next`. Films made from `studio/blender/base` do not have these keys and modules; never change their engine.
- Contact is worked out last, after all springs (`touch`, `ride`, `props` in `studio/blender/acting2.py` and `studio/blender/props2.py`). Before that, hands drifted off what they held.
- Climbing on a back in beats: hands first, knees, hop, the carrier sinks and gets up late, a hitch. The carried one follows every bounce a little later.
- Two people reach for each other: set the feet first. Adult on one knee and a child: about 1 m between them. With 1.4 m the child tipped over, with 0.6 m the hands lay in the face (seen on our pictures).

## Running arms in Normal films (2026-12-24)
- shots.py ends with `import run_arms; run_arms.on(globals())`: the arms of a runner turn at the shoulder, against the legs, elbows stay bent about 80 degrees and close only forwards. The stock run of the engine stretches the arms backwards as soon as the body leans.
- Own arms in a run (an umbrella, a bag) are made with a hold, and then looked at with `limbs`: in auto12232 the free arms of the child jumped from the back to the front in one picture (scenes dry and awning).
- An elbow that changes its side between two pictures is a fault, also when both pictures look right alone.
