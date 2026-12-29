---
name: cinematic-camera
description: "Use for every camera decision in a film: which move (hold, push, pull, track, orbit, crane, reveal, whip, dolly zoom, rack focus, first person, over the shoulder), lens, speed, focus and shake, with the ready functions of studio/blender/cinema.py. For what is in the frame use shot-composition; for cut-to-cut matching use scene-continuity."
---

# Camera

## Purpose
Move the camera only when the move tells something. Everything else stands still.

## When to use
Before writing `cam=` in a `shots.py`, and when a review says "too much zooming", "static" or "hard to follow".

## Techniques
Write the reason first, then pick the move. No reason in one short sentence means `hold`.

| The viewer should feel or learn | Move | Numbers to start from |
|---|---|---|
| read a face, hear an important line, wait for a joke | `hold` | 0 movement, 1.5 to 4 s |
| "now they understand" | `push` | 15 to 25 % closer, 1.2 to 2 s, then rest |
| alone, too late, the bigger truth | `pull` | 30 % or more, slower than a push (2 to 4 s) |
| going somewhere with somebody | `track` | camera 0.2 s behind the person, looks 0.35 m ahead |
| two forces around one point | `orbit` | 25 to 60 degrees; more turns the stomach |
| how high, how big, where we are | `crane` | the look follows 12 % later than the camera |
| something was hidden | `reveal` | 1 to 1.5 m sideways from behind a real object |
| "look there!", jump to another place | `whip` | 0.2 s, one direction, cut in the middle |
| the world tips over | `dollyzoom` | 4.5 m to 2 m, once per film at most |
| attention goes from one thing to another | `rack` | 0.35 s, f/1.2 to 1.8, only when the story moves too |

- **Balance.** At least a quarter of the scenes hold still, and never three pushes in a row. Fell Up pushed in on 64 of 100 scenes and stood still in 3; that is our clearest habit to break.
- **Lens.** 18 to 28 mm: big, near, stretched (threat, scale). 35 to 45 mm: normal. 50 to 85 mm: calm faces with a soft background. Two people in one frame: 50 mm or less. The picture shows `36 / lens x distance` metres from top to bottom.
- **Height.** Eye height is neutral. Low (0.4 to 0.6 m) makes something powerful. High makes somebody small. A tilt of up to 5 degrees is unease, for one scene.
- **Speed.** Every move speeds up and slows down (`ease`). Start it on a word (`t=(.3, .9)`), not on the cut.
- **First person.** Camera at 1.45 m, own hands at the bottom edge, 28 to 32 mm, no roll. Two seconds at most.
- **Over the shoulder.** Camera 0.6 m behind and 0.3 m beside the listener; the shoulder fills a third of one side and stays blurred.
- **Shake.** Only on a hit (`hit=[seconds]`); it fades by itself in about 0.4 s. `hand` up to 0.35 is a breath, not a shake.
- **Depth.** A move reads only when something near and something far slide against each other. Put one thing in front.

## How we do it
New films copy `studio/blender/base/`; a shot without a move from `cinema.py` does not start. `why=` needs at least three words and is stored in `src/films/<film>/plan.json`, so the website can show it later.

```python
# cinema
cam = hold(*see((0, 0), "close", side=15), 45, why="her answer matters, nothing else")
cam = push(*see((0, 0), "medium"), 45, why="he understands who held the rope", by=.22, t=(.25, .8))
cam = pull((0, -3.9, .95), (0, 0, .6), 38, why="she did this alone, every night", by=1.4)
cam = track("Y", why="we run with him toward the door", off=(0, -4, .2), lag=.22, lead=.35)
cam = orbit("Y", why="both of them are trapped in one knot", frm=-20, to=25, r=3.2)
cam = crane((0, -5, 1), (0, 0, 1.2), ((0, -6, 4), (0, 0, 3.4)), 35, why="the house has no roof any more")
cam = reveal((.4, -3, 1.3), (0, 0, 1.2), 40, why="somebody stood there all the time", slide=(-1.2, 0, 0))
cam = whip((0, -4, 1.4), (-1, 0, 1.3), (2, 0, 1.3), 35, why="the noise came from the door", t=.4, dur=.2)
cam = dollyzoom("Y", why="the ground is no longer the ground", d0=4.5, d1=2., lens=60)
cam = rack((0, -3, 1.4), (0, 0, 1.3), 60, why="the danger was behind him", a="Y", b="G", t=.6)
eyes = hold((0, .10, 1.45), (0, 2.5, 1.1), 30, why="we are inside his head now")            # first person
over = hold((.32, -.62, 1.52), (-.1, 1.6, 1.38), 45, why="we stand on the listener's side")  # over the shoulder
```
Older films use bare keys `(progress, position, target, lens, roll)`. With three or more keys, space them evenly in time: each part runs at its own steady speed.

## Examples from our films
- Threat from below: `studio/blender/shadow/shots.py:82` (`clash`): camera at 0.5 m, 32 mm, tilt from +6 to -5 degrees while the giant leans in.
- Scale: `studio/blender/shadow/shots.py:90` (`giant`): starts on running feet, goes back and up until the head no longer fits.
- Last picture: `studio/blender/fallup/shots.py:224` (`her`): 4 m to 12 m back. The rope, the hole and the roof show at once what the story was about.
- Stillness: `studio/blender/fallup/shots.py:199` (`slip2`): the camera waits, so the slipping rope is the only thing that moves.
- Follow an object: `studio/blender/fallup/shots.py:138` (`shoefall`): down with the shoe, because its fall is the measure.

## Common mistakes
- A slow push on every scene "so that something moves". It turns into wallpaper.
- Two moves at once (push, turn and roll) without a hit.
- An arm or weapon pointed straight at the lens: it disappears in flat drawn people. Film it from the side.
- A move that ends exactly on the cut. Let it rest for 0.2 s or cut in the middle of it.
- `reveal` with nothing in front at the start: that is only a slide.

## Quality checks
```
blender -b --factory-startup -P studio/blender/<film>/film.py -- D:/studio/<film> data      # prints move and reason of every scene
blender -b --factory-startup -P studio/blender/<film>/film.py -- D:/studio/<film>/probe.json probe   # camera inside a wall, face hidden
```
```
python -X utf8 studio/tools/cuts.py <film>      # moves without a reason, push after push, nowhere a still camera, jump cuts
```
Then watch the strip of one second around each move (`studio/tools/motion_strip.py`).

## Sources
- AnimSchool, camera lecture notes: every move and every stillness needs a purpose; no lens over 50 mm with two people; focus guides the eye. https://blog.animschool.edu/tag/camera-tips/ (read 2026-12-23)
- Our own camera paths, measured from `src/films/*/camera.json` on 2026-12-23
- `studio/knowledge/studies/2026-12-23-roommate-tiktok.md`: one push per scene, return to the same places (seen in one video, retention unknown)

## Proven
- Even spacing of three or more camera keys (the jump at the middle key was visible).
- Attack filmed from the side instead of toward the lens (Shadow v2, seen in frames).
- The camera code: every line above runs (checked 2026-12-23).

## Experimental
- Holding still for a quarter of the scenes, one push per scene, rack focus for a story turn, dolly zoom. No finished film uses them yet, so no viewer has judged them.
- The opposite also exists: one successful channel never stands still and creeps in by 2 to 5 % a second (`research/studio-upgrade/creators/ricks-rooms.md`). The director wants stillness where it helps; compare both once in a blind test.

## Added for Normal films (2026-12-23, base-next)
Only for films whose `film.py` is made from `studio/blender/base-next`. Films made from `studio/blender/base` do not have these keys and modules; never change their engine.
- `studio/blender/camera2.py`: `over`, `insert`, `follow`, `punch`, `tilt`, `passby`, and `shift` for room in front of somebody who runs. All need a reason, like the moves of `cinema.py`.
- Things in front: check them in tall and wide. Flowers that framed the wide picture covered both heroes in tall while the camera ran past.
