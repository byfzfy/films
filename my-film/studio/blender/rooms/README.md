# Room library

Finished places for films made from `studio/blender/base/`. Everything is built in code, by us; nothing is copied from another channel. Pictures: `pictures/rooms.jpg` (all rooms, one person, the same camera).

```python
# studio/blender/<film>/world.py
from rooms import *
from rooms.looks import LOOKS as ALL
studio("stage"); bedroom("room", blinds=True)          # only what the film needs
LOOKS = {k: ALL[k] for k in ("dark", "night")}
# studio/blender/<film>/shots.py, in a scene
lamps=dict(lamp=[(0, 1), (.8, 1), (.85, 0)])   # a light goes out on a word
parts=dict(door=[(0, 0), (.6, 1)])             # a door opens
```

| Room | Looks that were tried | Lamps | Moving parts |
|---|---|---|---|
| `studio` dark presentation stage: bricks, hanging lamp, round floor of rays, chalk board | dark | lamp, board, wall | |
| `lab` old laboratory: bottles, long bench, round machine | dark | lamp, back, machine | machine (turns) |
| `graph` black space with a shining grid: the idea becomes the place | dark | top | bar0, bar1 ..., line |
| `cutaway` ground cut open like a cake, house on top, tunnel below | evening | tunnel | lift |
| `deep` water column with a depth scale (nobody stands: write `nogs=("Y",)` in the scene, no shadow on the ground) | xray | surface | |
| `underground` mine tunnel with rails | under | lantern, mid, far, crystals, fill | |
| `bedroom` | night, day | desk, door | handle, door |
| `living` | evening, night | lamp, tv | |
| `kitchen` | night, day | lamp, fridge | fridge (opens, lights the room) |
| `classroom` | day, evening | ceiling, board | |
| `hallway` school corridor | clean, night | near, mid, far, end | |
| `hospital` | clean, night | ceiling, monitor, bed | |
| `office` above the city | night, evening | screens, ceiling | |
| `warehouse` | dark, night | a, b, c, door | shutter |
| `street` | night, evening | lamp, lamp2 | |
| `city` roof above the skyline | night | sign, bulbs | |
| `forest` | night, evening | fire | |
| `arena` contest hall with lanes | dark | left, right, crowd | score0, score1 ... |

Arrows for forces: `arrow("push", (x, y, z), (x, y, z))` inside a room, then `parts=dict(push=[(0, 0), (.4, 1)])`.

## Rules that came out of the tests
- **Dark is not black.** Target for a dark room, measured on a channel that does it well: middle brightness 24 to 42 of 255, 30 to 58 % nearly black, up to 4 % really bright. Check: `python -X utf8 studio/tools/light_check.py <pictures> --dark`.
- **The reason for the light is in the picture**, and bulbs must not throw a shadow (`Lamp` does that): before this was fixed no hanging lamp reached the floor.
- One pattern on the floor with clear lines, two things cut by the edge of the picture in front (`front(...)`), one or two veils of air behind.
- Keep x -1 to 1 and y -1 to 1 free for the people.
- Look at a room again with your own camera. The library picture shows one camera only.

New picture of every room: `ROOMS=studio blender -b --factory-startup -P studio/blender/roomshow/film.py -- <folder> shots 45 all 1`.
