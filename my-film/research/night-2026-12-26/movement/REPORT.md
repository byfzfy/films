# How our stick figures move, against measured people (26 December 2026)

## In short
- **Running was already close to real people. Walking was not.** From the front the elbows stuck out, the shoulders turned three times too far, and the body bobbed at every step.
- **A bad fault turned up on the way:** when somebody walks and then runs at once (no pause), he drops onto his knees for about a third of a second and a foot that stands on the ground slides up to 34 cm in one tick (1/30 s). By calculation two scenes of the film `everything` have it too.
- Both are repaired in one new file, `studio/blender/stick/stick_mocap.py`. **It is off until a film switches it on.** No existing film changes.

Switch it on in a film's `shots.py`, as the last two lines:

    stick_body.on(globals())
    import stick_mocap; stick_mocap.on(globals())

One scene keeps the old walk with `mocap=0`.

## Pictures (looked at, one after the other)
| Picture | What to look at |
|---|---|
| `walk_front.png` | before: elbows out like a chicken, every step a dip. After: arms hang and swing |
| `walk_side.png`, `walk_fast.png` | before: both upper arms stay behind the body, head jumps down. After: one arm before, one behind |
| `walk_into_run.png` | before: he falls on his knees and an arm folds backwards. After: walk, push off, run |
| `walk_stop.png`, `walk_carry.png` | stopping, a view at an angle, and hands that hold something still work |

These are still pictures 3 ticks apart. Nobody has watched it as a moving video yet.

## Walking: people, before, after
Speed 1.35 metres a second (in brackets: 1.67). Degrees unless it says otherwise.

| | People | Before | After | Does the eye see it? |
|---|---|---|---|---|
| Shoulders turn, side to side | 14.6 (upper back, 201 people, 5 km/h) [1] | 50 (50) | **17 (20)** | yes, very much |
| Elbow, range of bending | 15 to 20 [2, patients] | 48 (62) | **18 (22)** | yes, this was the "hands bend all the time" look |
| Upper arm, back to front | 25 to 30 in total [2, patients] | -40 to -6 (never in front) | **-24 to 12** | yes |
| Body up and down | 4.8 cm at 1.6 m/s [3] | 7.9 cm (11.9) | **5.7 (8.1)** | yes |
| Knee bends in one double step | 2 | 3 (3) | **2 (3, the extra one is small)** | a little: the leg twitched |
| Largest change of the knee in one tick | no data | 21 (25) | **12 (13)** | a little |
| Knee while the foot stands | 6 to 28, often 16 [4] | 28 (41) | **33 (37): worse at normal speed** | hardly |
| Knee in the air | 53 to 78 [4] | 64 (63) | 65 (65) | already right |
| Standing foot slides on the drawn skin, 95 of 100 looks are below | 0 | 4.8 mm (6.4) | **1.7 (4.7)** | no |
| Share of the time a foot stands | no data collected | .61 | .59 | no |

## Running, sprinting, landing: measured, nothing changed
The numbers of all running and sprinting tests are exactly the same with the new file on and off.

| | People | Ours | Does the eye see it? |
|---|---|---|---|
| Run, steps a minute (2.5 / 3.5 / 4.5 m/s) | 162 / 171 / 183 [5] | 193 / 193 / 205 (3.0 / 3.6 / 4.5) | no, a little quick suits a cartoon |
| Run, share of the time a foot stands | .35 to .36 at 10 km/h, .32 at 15 [6] | .35 | right |
| Run, body up and down | 7 to 8 cm, while the foot stands [6] | 9 to 10 cm, whole step | no |
| Run, knee folded in the air | 94 / 109 / 119 [5] | 123 at every speed | a slow jog folds a bit much |
| Run, leaning forward | 7, bent runners 14 [7] | 15 | no, it reads as effort |
| Run, shoulders turn | 23 men, 35 women [8] | 23 | right |
| Run, elbow range | 39 (at 16 km/h) [9] | 21 | no, the calm elbow was chosen on purpose |
| Sprint, steps a minute | 274 [10] | 295 | right |
| Sprint, knee folded in the air | 140 [10] | 141 to 142 | right |
| Sprint, thigh lifted (against straight down) | 69 [10] | 82 to 85 | no, a bit heroic |
| Landing: knee at touch / deepest | 21 to 27 / 98 to 102, jumping off a 30 cm box [11] | 26 to 31 / 83 to 98 (jumps of 30 to 80 cm) | right |

How to read this honestly: our "body" is the height of the hips, the studies use the middle of the whole body. Thigh angles in [5] are measured against the pelvis, ours against straight down, so they are not in the table. Our running speeds and theirs are not exactly equal.

## The fault between two ways
When one way on foot ends in the same moment as the next begins, the engine let the last standing foot glide into the standing pose (`Actor.foot` in `stick_motion.py`). All 12 test pairs without a pause broke (walk to walk, walk to run, run to walk, run to run, run to sprint). With the new file the planned place of the foot no longer moves in any of them. The hips may still sink for about 3 ticks at a quick seam (lowest .57 m in the worst pair, .45 before).

Calculated from the shot lists, **not seen** (no drawn version of these scenes was found on the PC):
- `everything`: scenes **pass** (at 1.3, 3.3, 5.2 and 5.35 s) and **again** (at 1.9, 3.3 and 3.8 s), a standing foot moves 19 to 34 cm in a tick, shortly before those times and inside the scene
- `count` in the same film has such a spot as well, and nothing slides there
- `auto12243`: one such spot (scene leap), but it lies before the scene begins, so nobody sees it
- Not checked: `auto12252` and `friend2` (being made, not touched), `friend` (its list cannot be read alone)

**Without the new file:** a pause of 0.1 s between the two ways avoids it (3 of 3 tried).

## What did not work
- First try for the legs: a lower, flat path of the hips. The bob went to 4.5 cm, but he walked as if sitting (standing knee 37). Given up for a middle way, so the bob is still above the human value.
- Landing the foot nearer to the body alone made the standing knee 42 to 63. Given up.
- A person who walks slowly in a straight line still has more knee bend than a real one. Our legs are short for the step.
- Not found: elbow and arm angles of healthy walkers with a source we could read. The arm numbers [2] are the healthy arm of people after a stroke, so they are a hint, not a target.
- The hand still brushes the thigh a little (.102 m at the nearest, before .096; the running check asks for .115). It does not show in the pictures.
- At the quicker walk one single look at a standing foot showed 10.7 mm of sliding (old walk: 6.5 at worst).
- One batch of test pictures ran 149 seconds, longer than the agreed minute, because the video work used the graphics card at the same time. The later ones were cut smaller.
- The joint check that runs with every film looks closely only at runners. The walk was tested with `zzmocap/check.py` instead.

## Questions for the owner
1. Shall new films switch the new walk on by default?
2. Shall the seam repair go into the engine itself, and shall "pass" and "again" be drawn again?
3. A free motion capture library could give us real walks and runs to copy from: **100STYLE**, https://zenodo.org/records/8127870, licence CC BY 4.0 (we must name them), 1.5 GB for the plain movement files (16.2 GB with everything). Nothing was downloaded. Shall we?

## Test it again
From the project folder; all but the last draw nothing and take seconds:

    blender -b --factory-startup -P studio/blender/zzmocap/measure.py -- <out.json> [mocap]
    blender -b --factory-startup -P studio/blender/zzmocap/check.py
    blender -b --factory-startup -P studio/blender/zzmocap/seam.py
    blender -b --factory-startup -P studio/blender/zzmocap/jump.py
    blender -b --factory-startup -P studio/blender/stick/feet_check.py -- zzmocap
    blender -b --factory-startup -P studio/blender/zzmocap/film.py -- <folder> <first> <last> 25 3      (pictures; finished ones are not drawn again)

## Sources
Found partly according to PubMed, partly by web search, on 26 December 2026. Some were read only as a summary (abstract), not in full; number 9 is a number quoted by another study.
1. Huthwelker 2023, https://doi.org/10.1016/j.humov.2022.103054 (7th vertebra of the chest; the pelvis turned 5.2)
2. https://doi.org/10.1371/journal.pone.0315332 (healthy arm after a stroke, .83 and 1.01 m/s)
3. https://doi.org/10.1682/jrrd.2003.10.0150
4. Table 1 in https://pmc.ncbi.nlm.nih.gov/articles/PMC7160724/ (many studies, 1.0 to 1.5 m/s)
5. Fukuchi 2017, 28 runners, https://doi.org/10.7717/peerj.3298 (steps worked out from double steps)
6. https://doi.org/10.3389/fbioe.2025.1526752
7. https://doi.org/10.2519/jospt.2014.5249 (3.4 m/s)
8. https://doi.org/10.1249/MSS.0b013e3182825aca (3.58 m/s, while the foot stands)
9. Quoted in https://doi.org/10.1177/17585732241306369
10. Fastest sprinters at 10.6 m/s, https://doi.org/10.2478/hukin-2021-0008
11. https://doi.org/10.3390/ijerph18073748
