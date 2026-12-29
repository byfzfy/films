---
name: blocky-environments
description: "Use when choosing or building a place for a Roblox Style film: the 18 finished block places, their moving parts and lamps, the 24 things, warm sky pictures, room for wide block bodies, how to frame them tall and wide, and what may never be copied from a game."
---

# Block places and things

## Purpose
A place says in one look where we are, gives people something to do, and can be used again in the next film.

## When to use
Before `world.py` is written, and when a scene feels empty or like a stage with a photo behind it.

## Techniques
1. **Take a finished place first**: street city school playground forest mountain island castle arena classroom hallway bedroom kitchen living hospital lab underground darkroom. Look at `studio/blender/blocky/pictures/all_tall.jpg` and `all_wide.jpg`.
2. **Use its moving parts.** A chair that falls, a locker, a fridge door, a gate, votes that change on the board. They are numbers from 0 to 1 in `parts`.
3. **Three depths**: something near and dark at the edge, the people, something far and pale. Tall pictures need height (door, tree, shelf), wide pictures need sides.
4. **Two or three places for a Short**, four to six for a long video. A place that comes back lets viewers see what changed.
5. **The floor carries the action.** People act in x -1 to 1 and y -1 to 1. Keep things that hide feet out of this space.
6. **One colour family for each place**, and the hero wears a colour that is missing in it.
7. **Small signs of life**: `wind`, `crowd="watch"`, a lamp, a swing. One or two, not all.
8. **Sky.** Outside the look `gold` brings our own evening sky (`evening_gold`, painted by `studio/blender/blocky/assets/make_sky.py`; only the cloud shapes come from a free Poly Haven picture, CC0) behind the blocks. The files are in `studio/blender/blocky/assets/sky/`; the licence stands in `CREDITS.md` beside them. New pictures from others only with the director's yes, and written into that file.
9. **Room for wide people.** A person of size 1 is 2.05 m high and 1.6 m wide with the arms. Doors, seats, tables, aisles and vehicles have an own size for the classic body (since 2026-12-23, 17:31). The classroom and the swings are made for children of `SIZE` .78. Seats are .46 m high for size 1; `thing("chair", "chair", size=.78)` makes one for a child. Pictures with the classic body: `pictures/classic_all_tall.jpg`, `classic_all_wide.jpg`, `classic_seats.jpg`, `classic_things.jpg`. The older `all_tall.jpg` and `all_wide.jpg` show the old body and the old sizes.
10. **A new place** is a function next to the others, made of the same parts (`Mesh.box` with rounded edges). Then it belongs to the library, not to one film.

## How we do it
```python
from places import *
classroom("class", left="BROCK", right="YOU"); hallway("hall"); thing("box", "ballotbox")
LOOKS = {k: ALL[k] for k in ("gold", "indoor_day", "indoor_evening")}
```
`SEATS["class"]` holds the seats of a place (x, y, degrees), `RIDES["taxi"]` those of a vehicle: use them with `situp` and `ride`. In a scene: `set="class", look="indoor_day", parts=dict(chair=[(0, 0), (.6, 1)]), lamps=dict(ceiling1=0)`. All names: `studio/blender/blocky/README.md`.

## Examples from our films
- `studio/blender/blockyclassic/world.py`: the street in `gold` with a present and a stool. On its stills (2026-12-23) houses, fence and trees fit the classic body.
- The classroom has 24 seats, an empty chair with ELI under it, votes on the board, a photo in which one child turns grey, and a ballot box: made for the classroom voting story.

## Common mistakes
- The Roblox logo, maps, buildings, signs or items of a real game or of another creator. Never, also not "nearly the same". The world should feel like Roblox through its blocks, colours and people, not through a copied place.
- A side view nobody tested: some places were only built to be seen from the front.
- The forest in many scenes: it is the heaviest place (2.9 million triangles).
- Big plain floors. Add tiles, a rug, a path or a shadow.

## Quality checks
- One still per place in the format of the film before any acting is written.
- `engine.py ... probe`: is the camera inside a wall, is a face hidden?
- Turn the picture grey: the people must still stand out from the wall behind them.

## A rule or a danger as a thing in the place
Seen in the strongest films of Sorry About The Ending and SensBlox (`research/controls-styles/watched/ROBLOX.md`): the rule is something one can see in the set, not only a sentence. Our engine can do it with `import fxmore` in `world.py`:
- a glowing line or a crack on the floor (`band`, `crack`), water that rises or a wave (`water`), `lava`, fire, steam or dust that follows a person (`on="Bo"`), a stream between two people, lightning. Table: `studio/blender/blocky/README.md`, "More effects".
- One of them per scene, and it moves with the story: the level of the water is the clock. Look at a strip of pictures: a still does not show whether it moves well.
- With `import fxmore` people only stand in the water. With `import more` they swim, dive, float and are carried off, and the water can flow (`flow=(2.2, 0)`): skill `blocky-animation`.

## A house without its front wall, a street with walkers, a map (`import more`)
```python
import more
from more_house import *
from more_map import *
cuthouse("home"); cuthouse("home3", cols=3, rooms=(("living", "hall", "kitchen"), ("bedroom", "study", "kids")))
street("yard"); more.walkers("yard", 12); worldmap("map", kinds=("green", "desert"), border="river")
```
- **House:** two rooms on a floor for tall, three for wide. Rooms: living kitchen hall bedroom kids bath study empty. Upstairs is `z=dict(Pip=3)`, the attic 6. A lamp for every room (`lamps=dict(kitchen=0)`): light in one room only shows where the story is. A person fills half a room, so one or two people in each.
- **Walkers:** 8 to 20, behind the action, on a lane without cars and lamps. `walk="none"` when the street is flooded or must be empty.
- **Map:** for a rule that divides a world. The border can start to shine (`parts=dict(glow=[(0, 0), (1, 1)])`). The people of the film would be giants on it: use it without them.
- Pictures: `studio/blender/blocky/pictures/more.jpg`.

## Sources
- Places, things and their names: `studio/blender/blocky/README.md`, `places.py`; looks: `looks.py`; skies: `stage.py`; licences: `studio/blender/blocky/assets/CREDITS.md`; example with the classic body: `studio/blender/blockyclassic/`
- The look the director wants: `research/roblox-style/GUIDE-KREELUX.md`; decision and state: `research/roblox-style/PROGRESS.md`; brief: `research/roblox-style/BRIEF.md`

## Proven
- Nothing with viewers: no Roblox Style film has been published (2026-12-23). What the test films showed is written in `research/roblox-style/PROGRESS.md`.

## Experimental
- All times and numbers above are working rules of this studio, taken from our normal films and the test films. They are not measured on viewers yet.

## Lessons
`node studio/web/cli.mjs lessons scenes <film>` before the step. New ones with `... learn <category> "<rule>" --evidence "<proof>"`. A lesson without proof stays untested.
