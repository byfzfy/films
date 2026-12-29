---
name: environment-design
description: "Use when designing or building a place in Blender: 3D rooms and streets around drawn people, dark presentation rooms with a light cone, materials, depth, traces of life, science cutaways and force arrows, reusable modules, and keeping a set light enough for the graphics card."
---

# Places

## Purpose
Every place is a real space with a history, and it leaves room for the action.

## When to use
When a story needs a new place, when a background looks flat, or when something must be explained inside the picture (forces, bones, plans).

## Techniques
1. **Three questions first:** what happens here, who lives here, what does the story need to break, hide or reach?
2. **Three depths.** Something near at the edge, the stage (2 to 3 m deep, empty floor for the people), a far layer that is paler.
3. **Floor first.** People stand on it in every scene. Planks, tiles, cobbles with small height and colour differences, dirt at the walls.
4. **Traces of life.** Three things that tell about the person (tied rope, too many gloves, one chair). They also plant what comes later.
5. **Fewer, bigger shapes.** A phone shows four or five shapes. Small things only where the camera goes near.
6. **Materials.** Every big surface gets two values and one edge highlight. Roughness different for wood, metal, cloth. No plain grey.
7. **Dark room with a cone** (to show or explain one thing): about eight objects, one bare lamp inside the picture, a weak soft cone from it (only 40 to 60 of 255 brighter than the wall), a separate pool on the floor, wall edges and one shiny thing visible, two objects cut by the frame edge. A third to a half of the picture nearly black, 1 to 4 % really bright, the face the brightest large area.
8. **Explaining pictures.** Change the thing itself instead of laying a chart over it: see-through body, ground cut like a cake, water as the scale. Cut the arm open, put a big arrow where the force pushes and a small one where it pulls. Arrow length = size of the force. One arrow more per sentence, never all at once.
9. **One main colour per place**, so the viewer knows where they are after a cut.

## How we do it
First look into the room library `studio/blender/rooms/` (finished rooms and a building kit: `planks`, `tiles`, `ground`, `wall`, `window`, `door`, `lamp`, `desklamp`, `shelf`, `bed`, `table`, `chair`, `plant`, `boxes`, materials `wood`, `concrete`, `metal`). 18 places are finished; the list, the rules and a picture sheet are in `studio/blender/rooms/README.md` and `rooms/pictures/rooms.jpg`. Places that explain: `cutaway` (ground cut open under a house, tunnel, moving lift), `deep` (depth marks under water), `graph`, `lab`, `studio`, and `arrow(name, a, b)` that grows with a force.
```python
# world.py of a new film: a finished room with lamps, air, moving door and things in front
from rooms import *
bedroom("room", wallc="#4d4a78", floorc="#6e4636", foreground=True)
# in a scene:  lamps=dict(door=[(.35, 1), (.50, .15), (1.10, 1)])   parts=dict(handle=[(.10, 0), (.40, 1)])
```
- A set is a list of objects in `SETS["name"]`; the engine shows only the set of the scene. `MOVING` holds things that move, `FRONT` things between camera and people, `AIR` beams and veils.
- Fixed things are joined per set (`merge()` in `studio/blender/base/film.py:166`). That is why a scene stays fast.

## Examples from our films
- A house that breaks on command: `studio/blender/fallup/house.py` (`flo(hole)`, `ceiling()`, roof slopes); the hole of one night stays for the rest of the film.
- Cobbled square with arches, windows, ivy and lanterns: `studio/blender/shadow/world.py:14` to `:33`.
- Blue lab with one big arm, tendon and arrows: `studio/blender/strength/shots.py` (`lab2`), film still in work.
- Felt and wood in true 3D: `studio/blender/mommy/sets.py:34` (bedroom) and `:95` (tiny restaurant).

## Common mistakes
- A beautiful set without a free place to stand.
- Posts and lamps exactly where heads will be.
- The same detail everywhere: the eye does not know where to go.
- A new place without one wide picture of it, or a wide picture of a place that is used once.
- Copying a room from another creator. Take the idea of the light, never the room.

## Quality checks
- One still of the empty set from every camera, then the same with people: does the action still stand out?
- `film.py -- <out.json> probe`: camera inside a thing, thing in front of a face.
- `scene_audit.py`: person inside a prop, prop in the air.
- Dark place: `python -X utf8 studio/tools/light_check.py <pictures> --dark` (middle brightness 24 to 42 of 255, 30 to 58 % nearly black, one bright spot).
- Time per picture of the heaviest scene. If it is twice the others, simplify what the camera cannot see.

## Sources
- `research/studio-upgrade/BRIEF.md`, part 5 (dark demonstration rooms, list of places)
- `research/studio-upgrade/creators/ricks-rooms.md`: how one channel builds dark rooms, measured from frames 2026-12-23. The craft only, never its rooms
- Blender manual 5.x, EEVEE limitations and volumes (bundled manual, read 2026-12-23)
- `studio/knowledge/studies/2026-12-23-roommate-tiktok.md`: one colour per place, light with a shape

## Proven
- Damage that stays, real things as the plan of the story (rope, hole, boiler) and joined scenery (from `studio/render/BENCHMARK.md` and the films).

## Experimental
- One place in two lights, floors with clear lines, X-ray and cutaway pictures: seen on one channel.
- Dark presentation room with cone, reflections and arrows: asked for by the director, not used in a finished film yet.

## Added for Normal films (2026-12-23, base-next)
Only for films whose `film.py` is made from `studio/blender/base-next`. Films made from `studio/blender/base` do not have these keys and modules; never change their engine.
- `studio/blender/places2.py`: kitchen, town and school with a second place behind the window, things in front, and life of their own (cat, steam, curtain, pigeons, passers-by).
- Lines of the place in a dark colour of the place instead of black: the people stand out more (seen on our stills, not tested blind).
- By day the lamps are off. A burning street lamp in sunlight turned the tree beside it yellow-green.
