---
name: scene-continuity
description: "Use whenever two scenes follow each other or one scene was changed: what must match across a cut (place, side, hands, damage, clock, light, count of people), how to hide or show a jump in time, and how to check the scene before and after a changed one."
---

# Continuity between scenes

## Purpose
The viewer never thinks "wait, where did that come from?".

## When to use
While writing the shot list, after every change of a scene, and before the final render.

## Techniques
**Must be the same on both sides of a cut** (same place, same moment):
1. Where each person stands and which way they face.
2. Which side of the picture they are on. Cross the line only with a scene that shows the crossing.
3. What each hand holds, and that it still holds it.
4. Damage and dirt: torn gloves, missing shoe, hole in the roof. It never heals.
5. Clock, light mood, weather, shadows.
6. Number of people and things. Whoever speaks to somebody shares at least one picture with them.
7. Direction and speed of a movement that goes on.

**Allowed to change:** size of the picture, lens, a small cheat of the position that nobody can see.

**When something must jump** choose one: show the way (run, fall); let the next picture be the plain result of the last (hand lets go, then the shoe on the road); jump in time and make it obvious (other light, other clothes, "Night twelve").

**If not everything fits,** keep the feeling, then the story, then the rhythm; give up the exact space first (Walter Murch's order).

**A changed scene changes its neighbours.** Look again at the last picture of the scene before and the first picture of the scene after.

## How we do it
Keep the state in one place and hand it to every scene, instead of typing it again. Fell Up does it with constants and flags: positions `RX, YR, ML`, `gloves=1`, `roof="hole"`, `clock=9.0135` (`studio/blender/fallup/shots.py:211`).
```python
# state that every scene of one place shares; a scene only says what is new
NIGHT60 = dict(roof="hole", gloves=1, raw=1)
# sh(("i3a", "rope", A), "twice", "in", "innight", CAM1, ACT1, clock=9.0135, **NIGHT60)
# sh(("i3a", "Her", A), "wornout", "in", "innight", CAM2, ACT2, clock=9.0138, **NIGHT60)
```
In the new template a scene can say `later="next morning"` for a wanted jump in time and `holds=` for what is in the hands; both go into `src/films/<film>/plan.json`. `studio/tools/cuts.py` reads that file and compares every pair of scenes in one place and one moment: position, facing, side of the picture, things in the hands, light, same size and angle again.

## Examples from our films
- Good: `studio/blender/fallup/shots.py:213` to `:215`: three scenes, same rope, same worn gloves, clock runs on from 9.0142 to 9.0148.
- Good: `studio/blender/shadow/shots.py:128` (`mirror`): the night of the beginning again from the other side. Same gate, same poses, new meaning.
- Found and fixed: a kitten that jumped onto the boy's head between two scenes, a run that ended in the wrong place, night crickets in the morning.
- Found and fixed: a helper who let go of a beam between two pictures; three reviews called it a mistake.

## Common mistakes
- A head that turns away and back within half a second at the edge between front, side and back view. The engine now holds a view (`steady_view` in `cinema.py`) and `cuts.py` reports every flip (stage 12).
- An arm that points straight away from the camera: only a scribble is left of it. Use the other hand or turn the person a little.
- Fixing one scene and drawing the film without looking at the next one.
- Rubble that falls in two scenes: it looks like time going back.
- A new person who appears without having been in an earlier picture.
- Mirroring a picture to "fix" a side: text, hair and the bag change sides too.

## Quality checks
```
blender -b --factory-startup -P studio/blender/<film>/film.py -- D:/studio/<film> data          # writes plan.json with first, middle and last state
python -X utf8 studio/tools/cuts.py <film> --probe                                                 # every cut and the scene list as a whole (films made from base/)
python -X utf8 studio/tools/scene_look.py <film>                                                  # light and colour from scene to scene
node studio/tools/inspect.mjs <film> --quick                                                      # all measured checks, only what changed
```
By eye: put the last picture of every scene next to the first of the next one, on one sheet, and read it like a comic.

## Sources
- Walter Murch's Rule of Six: emotion 51, story 23, rhythm 10, eye-trace 7, two-dimensional plane 5, three-dimensional space 4. https://cloud.wikis.utexas.edu/wiki/display/rtf318/Murch%27s+Rule+of+Six (read 2026-12-23)
- `REVIEW_HISTORY.md` and the reviews in `src/films/shadow2/`

## Proven
- Comparing the two pictures at every cut: it found real mistakes in Fell Up and Strength that no program had named.
- Damage stays, helper keeps holding, talkers share a picture: each came from a mistake somebody saw.

## Experimental
- Match cut between two times (`mirror`): judged only on still pictures so far.
