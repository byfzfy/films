---
name: blocky-animation
description: "Use when block people move in a Roblox Style film: walking, running, jumping, lifting, throwing, reacting; which poses work with short thick arms, gestures at chest height, sitting with the feet on the floor, timing, no change on the cut picture, two people acting together, and how to find frozen or sliding movement."
---

# Movement of block people

## Purpose
The classic body has short thick arms, block hands and a small face. Weight, rhythm and clear big gestures make it alive; small finger work does not exist.

## When to use
When writing `act`, `jump`, `gest`, `hold`, `go` and `ride` in `shots.py`, and when a movement looks like a puppet.

## Techniques
1. **One clear action per scene**, and it starts in the first half second.
2. **Before, during, after.** A fast change first goes a little the other way. The engine adds this by itself for changes of .26 s or shorter. A jump gets its crouch and landing by itself.
3. **Weight.** Heavy things take steps: `pickup` (.40 s), `heavy` (.36 s), `carry` (.24 s). Going straight from standing to carrying makes a box look empty.
4. **Steps come from distance.** A key more than half a metre away makes steps with planted feet. Fast enough becomes a run. Never slide a standing person.
5. **Nothing stops dead.** Hands, head and spine arrive late and settle. This is built in, so give every pose at least .5 s to be read.
6. **Gestures stay at chest height.** A hand is nearly as wide as the head, so no hand beside or in front of the face while the face matters. The program lowers the hands of a person who speaks in the usual talking poses. A clear outline (arms away from the body) beats many small moves.
7. **People react to each other.** Whoever does not act still looks at the one who does, about .2 to .4 s later.
8. **Listening is acting**: a nod, a look away, a step back. Never leave a person in `idle` for more than two seconds without a gesture or a look.
9. **Speed says feeling.** The same walk in 1.0 s is eager, in 2.4 s it is sad.
10. **Nothing changes on the cut picture.** A scene begins in a settled pose (the entry at 0). The first change comes at .10 s or later, best on a word.
11. **Sitting:** both soles on the floor, hands in the lap or on the knees. Use `situp`, `sit`, `sitsad` or `sittype` with a real seat under the person.
12. **Things in the hands**: two hands, in front of the chest. The program draws small held things larger and puts the hands on their sides.

| Pose group (seen on the sheets of 2026-12-23) | Use |
|---|---|
| talk finger think shrug arms side carryd give clap hips proud | talking and reacting: the face stays free |
| carry carrylow heavy pickup push pushhard pull opendoor kneel crouchx squat | work: clear and heavy |
| celebrate cheer lift | both arms up, the face stays free between them |
| wave pointup reachup fistup | the hand stands beside the head: from the other side or when the face does not matter |
| cower sithug | the face is covered: only when that is the point |
| facepalm facehide armsup | need `import more` in `world.py`: hand on the face, face in both hands, both arms straight up |
| flop sprawl lie | need `import more`: flat on the floor, 2 m beside the feet. Person sideways to the camera, camera at 1.5 m or higher |
| swim swimb tread floatback swept | need `import more` and water: see below |
| armscrossed | these arms cannot cross; it looks like `hips` |
| phone typing2 | the same block hands without a thing in them say nothing: give a thing to hold |

## How we do it
```python
act=dict(Bo=[(0, "idle", -1.7, .1, -30), (.10, "idle", .36, .1, -30, 1.55)])   # second, pose, x, y, direction, how long the change takes
jump=dict(Pip=[(.50, .52, .55)])      # second, how long, how high
gest=dict(Bo=[(.4, "nod")])           # nod shake shrug wave clap laugh tremble bow
hold=dict(gift=[(0, FLOOR), (.62, ("Bo", "both"), .16)])
```
All poses: `studio/blender/blocky/acts.py` and the normal kit `studio/blender/storykit.py`. Pictures on this body: `b_poses.jpg`, `a_poses2.jpg` and `b_poses3.jpg` in `C:/Users/gabri/studio-cache/classic/`.

### Water, crowd, falling apart (`import more`)
```python
act=dict(Bo=[(0, "swim", -2.4, 0, 0), (.02, "swim", 2.4, 0, 0, 2.4)]), fx=[dict(k="water", level=1.35)], walk="none"
act=dict(Bo=[(0, "swept", -2.8, .3, -40), (.02, "swept", 2.6, .1, -40, 2.4)]), fx=[dict(k="water", level=1.35, flow=(2.2, 0))]
walk=[(0, "calm"), (1., "stop")], stare="Bo"          # the street stops and looks: needs more.walkers(...) in world.py
fx=[dict(k="dissolve", who="Bo", t=.5, dur=1.1, mode="fall")]     # rise, burst, back=True
```
- The body lies on the water and rides on its waves by itself. A swimmer needs the camera 1.5 m or more above the water, otherwise only the head is seen.
- The crowd is background: one change of its mood in a scene is enough, and it must have a reason in the story.
- Breaking into blocks is for a broken rule. The person stands still from that moment on, so the last pose before it must be the right one.
- All numbers: `studio/blender/blocky/README.md`, picture `studio/blender/blocky/pictures/more.jpg`.

## Examples from our films
- `studio/blender/zzblockymore/shots.py` (test film, 2026-12-23): one scene for each of these movements. Looked at on strips of pictures 3 to 5 apart: swim, swimb, swept, floatback, facepalm, facehide, armsup, flop, the start of sprawl, dissolve fall and the crowd from calm to panic. Only on pictures about 10 apart: tread, diving, dissolve rise, burst and back.
- `studio/blender/blockyclassic/shots.py`, scene `joy`: the camera stands still, so the jump is the only thing that moves. Pip leaves the ground at .50 s, Bo laughs at .60 s with the face and at .95 s with the body.
- Scene `lift` there: `pickup`, `heavy`, `carry`. On the stills of 2026-12-23 the present looks heavy and stays between the hands.
- Scene `walk` there: the arms swing against the legs. Seen on frames of the finished video of `blockyclassic` (2026-12-23); on a single still in the middle of a step the near arm can hang straight down, so judge a walk on a strip.
- `studio/blender/blockyclassicw/shots.py`, scene `sofa`: sitting down in the picture. Bo walks to a point .46 m in front of the seat, turns there, and only then takes the pose `sithold`. Walking straight onto the seat, or turning during the last steps, made the feet slide (`data` reported up to .40 m).

## Common mistakes
- Everybody moves at the same moment.
- A new pose or face on the first pictures after a cut: it looks like a jump cut.
- A gesture made for fingers: counting, a thumb up, a ring, a key turned in a lock. Show the thing itself close, or let the whole arm act.
- A long talk with the arms down.
- Copying dances or emotes of a game. Use our own `dance1` and `dance2`.

## Quality checks
- `node studio/web/cli.mjs data <film>` prints the movement check. Repair every warning that is not a planned fall.
- `node studio/web/cli.mjs strip <film> <scene>`: look at pictures 3 to 7 apart. Hands on the thing, feet on the ground, no two people inside each other. Thick arms need more room: two people side by side stand about 1.6 m apart (calculated).
- `python -X utf8 studio/tools/cuts.py <film> --probe`: the head may not flip over a cut.

## Sources
- Our engine: `studio/blender/blocky/` (`engine.py` first lines, `classic.py`, `acts.py`, `fx.py`); example with the classic body: `studio/blender/blockyclassic/`
- The look the director wants: `research/roblox-style/GUIDE-KREELUX.md`; decision and state: `research/roblox-style/PROGRESS.md`; brief: `research/roblox-style/BRIEF.md`

## Proven
- Nothing with viewers: no Roblox Style film has been published (2026-12-23). What the test films showed is written in `research/roblox-style/PROGRESS.md`.

## Experimental
- All times and numbers above are working rules of this studio, taken from our normal films and the test films. They are not measured on viewers yet.

## Lessons
`node studio/web/cli.mjs lessons scenes <film>` before the step. New ones with `... learn <category> "<rule>" --evidence "<proof>"`. A lesson without proof stays untested.
