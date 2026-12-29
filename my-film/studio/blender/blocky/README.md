# Block worlds (Roblox Style)

Places and things are our own designs, made only from code. The people of new films are the **classic** body: the wide blocky avatar.

## The people (classic body)
- `BODY = "classic"` is the default. `BODY = "toon"` in a film's `shots.py` keeps our older cartoon block people (blockytest, blockywide and blockydrive use it and draw as before).
- Shape and joints come from the Starter Blocky Rig in `D:/studio/assets/starter-rigs/`. **That file stays there.** Its makers forbid sharing it: never copy it into the project, a delivery or an upload. Only its body parts and joints are loaded; its face picture, clothes and scripts are not.
- If the file is missing, `classic.py` builds simple boxes and says so loudly in the output of `data` (`BODY classic ...`) and as `fallback` in `plan.json`. Do not deliver a film made like that.
- Faces are flat drawings by us: 24 feelings and the mouths for speech. They snap, they do not melt. A face can change on a spoken word: `face={"Pip": [(0, "hopeful"), (("p1", "bed", 0), "shocked")]}`. Leave out the third number (how long) unless the face shall fall back afterwards.
- Clothes are painted on the boxes (`wear=`), hair and hats are blocks. Extra words of this body: `pocket`, `overalls`, `suspenders`, and in the look `head`, `boots`, `cheeks`, `emblem`.
- Light: `gold` is the look when a scene names none (outdoors). In rooms use `room_day` or `room_evening` (then build the room with `sun=False`). Every person gets an own key, fill and rim light, 45 degrees beside the camera, so a face never goes dark (`stage.py`). The sky picture is named in `looks.py` (`hdr`) and read from `assets/sky/`; its sun is turned to the sun of the scene.

### What the body does by itself
- **Sit** (`situp`, `sittype`; `sithold` with something in both hands): on the front edge of the seat, both feet on the floor. To sit down in the picture, let the person stand about .46 m in front of the seat first: more than .5 m counts as walking. Turn before sitting, not during the last steps. A child needs a child's seat: `thing("stool", "stool", c, size=.78)`.
- **Hold**: with both hands the thing stands in front of the chest. Things that somebody carries and that are small (half size under .24 m) are drawn **1.4 times larger in every scene, by engine.py**. Nobody else may enlarge them. Own size: `size={"gift": 1.8}`, the same in all scenes.
- **Talk**: the hands of who speaks stay at chest height, the one nearer the camera lower.
- Hands do not go into the head or the chest.

### Poses this body cannot do
| Pose | What happens | Use instead |
|---|---|---|
| armscrossed | the arms are too short and thick; it draws `hips` | hips |
| sithug | the arms hide the face | situp or sithold |
| lie, liesm, liehug | reads as sitting on the floor with the knees up | sit against a wall, or `lie` with `import more` |
| facepalm | the hand ends .30 m early and hides the face | `facepalm` or `facehide` with `import more` |
| upB, flop, sprawl | hands .16 to .26 m short; `upB` is 6 cm in the ground | `armsup`, `flop`, `sprawl` with `import more` |
| reachup | the arm stands beside the head | camera on the other side |

**Small things in one hand** (cup, phone, key): `("Bo", "R")` puts them at the end of the arm, `("Bo", "R", "up")` keeps a cup upright. Raise the arm (`phone`, `point`): beside a hanging arm nobody sees them. **Whole person in a tall picture:** 3.2 m picture height, at 2.8 m the hands are cut.

### Look at it, check it
```
blender -b --factory-startup -P sheets.py -- <out.jpg> characters|expressions|speech|outfits|poses|poses2|poses3|acts|proof [film] [toon|classic]
blender -b --factory-startup -P sheets.py -- <out.json> check [film] [toon|classic]
```
`check` measures the body of the film. Example films: `studio/blender/blockyclassic/` (tall, street, two people) and `blockyclassicw/` (wide, living room, three people, sitting down with a present).

Pictures with the classic body: `pictures/classic_all_tall.jpg`, `classic_all_wide.jpg`, `classic_seats.jpg`, `classic_things.jpg`, `classic_skies.jpg` (first comparison), `classic_skies_chosen.jpg` (best photo beside our sky). With the old body: `all_tall.jpg`, `all_wide.jpg`, `things.jpg`.

## Places for the classic body
`places.py` reads `BODY` from the film's `shots.py`. With `classic` the doors are wider, the seats lower, the cars open. With `toon` everything has its old size (compared by computer on 2026-12-23: all 66 test builds the same). In code: `CV(old, classic)`.

**Seats.** `SEATS["my set"] = [(x, y, degrees), ...]`: stand the person there, z 0, both feet are on the floor.
| Where | Seats | Pose |
|---|---|---|
| kitchen | 0, 1 at the table | sittype |
| bedroom | 0 edge of the bed, 1 desk chair | situp, sittype |
| living | 0, 1 sofa | situp |
| hospital | 0 edge of the bed, 1, 2 waiting chairs | situp |
| classroom | 24 places, only for children (SIZE .78); empty one: `EMPTY["my set"]` | sittype |
| street, school | benches | situp |
| playground | 0, 1 swings, only for children (SIZE .78) | situp |

At a table or desk use `sittype`: the hands of `situp` go into the desk. All seats except the classroom and the swings are for SIZE 1. Smaller person: `chair(g, x, y, a, k=.78)`, `thing("stool", "stool", c, size=.78)`.
Own furniture for SIZE 1: seat .46 m high, table top .68 to .71 m, edge of the table .55 m in front of the person, door 1.75 x 2.45 m.

**Vehicles.** `RIDES[kind] = [(x, y, z), ...]` for `ride=`: car, taxi, police (driver, one behind), boat (two), scooter (pose `scoot`). These z are for SIZE 1; in a car another SIZE needs z = .68 - .46 * SIZE. Bus and truck are closed: nobody can be seen in them.

**Skies and light.**
| Look | Sky (assets/sky) | Why |
|---|---|---|
| gold (first choice outdoors), golden | evening_gold | orange at the horizon, blue above, visible at first sight |
| day | day_blue | clear blue with white clouds |
| morning | morning_soft | pale yellow to blue |
| dusk | dusk_violet | orange to violet |
| room_day, room_evening | none | warm walls, faces clear; first choice for rooms. room_evening: build the room with `sun=False` |
| night, storm, lab, cave, dark | the drawn one | every person has more light of their own, so faces are never dark |

- The four Poly Haven photos were compared on the street and in the playground (`pictures/classic_skies.jpg`). Near the sun they are nearly white, elsewhere grey, so our bright blocks looked like noon. Best photo for day: kloofendal_48d; for dusk: qwantani_dusk_2. Our own four skies are better: `assets/make_sky.py` paints them, with the cloud shapes of kloofendal_48d. New sky: add a line in `KINDS` and run it.
- `golden`, `day` and `indoor_*` have a stronger sun, because the old body needs it. It bleaches bright clothes a little; `gold` and `room_*` much less.
- In gold keep the sun near 3 and nearly white: at 5.6 and orange a yellow shirt turned peach and a pink hoodie red (`pictures/classic_gold_before_after.jpg`).
- Try things out: `placeshow.py -- <folder> kitchen wide pct=25 seat=1 pose=sittype`, `ride=car`, `hdr=<sky>`, `look=<look>`, `body=toon`.

## Use in a film (world.py)
```python
from places import *
classroom("class", left="BROCK", right="YOU"); hallway("hall")
thing("box", "ballotbox"); thing("cab", "taxi")
LOOKS = {k: ALL[k] for k in ("indoor_day", "indoor_evening")}
CAST = {...}
```
Axes: x right, y away from the camera, z up, metres. People act in x -1..1, y -1..1. The camera looks from y < 0.
In `shots.py` hills come from `looks.py` (no Blender needed): `from looks import hills, slope`.

## Places
| Place | Good looks | Parts (0..1) | Lamps | Choices |
|---|---|---|---|---|
| street | morning, day, golden, night | | street1-2 | |
| city | dusk, night, storm | | street1-3 | |
| school | day, morning | | path1 | sign="OAK HILL SCHOOL" |
| playground | golden, day, morning | swing | yard1 | |
| forest | morning, golden; night with night=True | | | night |
| mountain | day, morning, storm | | | |
| island | day, golden | | | |
| castle | dusk, night, day | gate | torch1-2 | |
| arena | night, dusk | | flood1-4, screen | crowd_=1 (how full) |
| classroom | indoor_day, indoor_evening | chair, wipe, gap | ceiling1-4 | left, right, votes, turned, reverse, empty, under, sun |
| hallway | indoor_day, indoor_evening | locker | hall1-5 | |
| bedroom | indoor_evening, indoor_day | | night, ceiling | sun |
| kitchen | indoor_day, indoor_evening | fridge | table, ceiling, fridge | sun |
| living | indoor_evening, indoor_day | | tv, corner, ceiling | sun |
| hospital | indoor_day | | ceiling1-2, monitor, bedlight | sun |
| lab | lab, dark | tank | tank, screens, strip1-2 | c (colour of the glow) |
| underground | cave | | lantern, crystals, crystal2-4, deep | |
| darkroom | dark | | lamp, door, side | c |

- Lamps with the name street, path or yard burn by themselves when the look is dark. All others burn unless the scene dims them: `lamps=dict(night=0)`.
- `sun=False` takes away the light beams from the windows: use it with indoor_evening.
- Crowd (arena, or `crowd(spots)` in any place): a scene says `crowd="idle" | "watch" | "cheer" | "panic"`.
- `wind=2.` in a scene makes trees and flags move more.

### Classroom for the voting story
- `SEATS["class"]`: 24 places (x, y, degrees). `EMPTY["class"]`: the empty one.
- `chair`: 0 at the desk, .5 slid into the aisle, 1 fallen over. ELI is readable under the seat; look from y about -3.
- `wipe`: 0 = 12 to 12 on the board, 1 = no votes. Count up with `wipe=[(0, 1), (3, 0)]`.
- `gap`: 1 = one child in the class photo turns grey and has no face.
- The teacher's table for the ballot box: x -2.35, y 6.2, z .815.
- `reverse=True` builds the wall behind the camera, for shots from the board to the class. It hides by itself while the camera stands outside, so one set serves both sides.

## Things
`thing(name, kind, colour)`: ball, book, ballotbox, ballot, crate, gift, phone, torch, lantern, key, cup, trophy, crystal, umbrella, sign, chair, stool, scooter, boat, car, taxi, police, truck, bus. Front = +x. Cars, crates and furniture: the ballot box, chair, stool, scooter, boat and vehicles stand on z = 0; the others hang on their middle (for the hand).

## Test pictures
```
blender -b --factory-startup -P placeshow.py -- <folder> classroom tall look=indoor_day part=chair:1 cam=.3,-3.2,1.2,.6,1.2,.75,26 nopeople
blender -b --factory-startup -P thingshow.py -- <picture.jpg>
```
One place per run is the safest.

## Good to know
- Ceilings are separate objects: they stop the sun but not the engine's soft light above the camera (`nokey`). The light is found by its size of 3 m; if engine.py changes that size, change `_keylink` too.
- Everything that moves by itself is in `MOVING`, so `merge` leaves it alone.
- A new place: `with Room(name): g = Big(); g.box(size, at, colour, kind); ...; g.make("name")`. Kinds: block, grass, leaf, stone, wood (woody, woodz = other grain), tile, sand, snow, metalb, glass, lampg, water, cloud, chalk, and those of people.py.

## More effects (fxmore.py, 2026-12-23)
A film switches them on with `import fxmore` in its `world.py` (after `from places import *`). `engine.py` and `fx.py` do not know them otherwise, so older films stay as they are. Pictures: `pictures/effects_more.jpg`, example film `studio/blender/zzblockyfx/`.

| `k=` | What it does | Main numbers |
|---|---|---|
| `water` | a real surface: level rises and falls, waves with foam and spray, foam around everybody who stands in it, blue air when the camera goes under | `level=[(second, height)]`, `wave=[dict(t, frm, dir, speed, h, length)]`, `area`, `at` |
| `lava` | the same with a glowing crust | `level` |
| `band` | a rule on the floor: a glowing line that draws itself | `a`, `b`, `t`, `dur`, `w`, `col`, `till` |
| `crack` | the floor splits from a to b, with side cracks and crumbs | `a`, `b`, `t`, `dur`, `w`, `glow` |
| `fire`, `steam`, `dust`, `glow` | rise from a place, or hang on a person and leave a trail | `at` or `on`, `size` |
| `stream` | water or fire from one hand or place to another | `a`, `b`, `of`, `arc` |
| `lightning` | a bolt that lights the scene for .15 s | `t`, `at`, `power` |

`on="Bo"`, `on=("Bo", "head" / "chest" / "L" / "R")` or a thing works for every effect, also the old ones. Heights of `water` and `lava` are world heights: pavement and rooms lie a little above 0, so look at a picture. A fire that shines too much turns pink. People only stand in the water here; for swimming see the next section.

## Swimming, walking crowd, better poses, people made of blocks (more.py, 2026-12-23)
One line in `world.py` after `from places import *` switches it on: `import more` (it brings `fxmore` with it; only for the classic body). `engine.py` sees that line and loads `more_acts.py` also for the timeline and the fingerprint. Films without the line do not change. Pictures: `pictures/more.jpg`; example film with every line: `studio/blender/zzblockymore/`.

```python
import more
from more_house import *          # only for the house
from more_map import *            # only for the map
street("yard"); more.walkers("yard", 12)              # other places: more.walkers("park", 14, [(x0, y0, x1, y1)])
cuthouse("home"); cuthouse("home3", cols=3)           # tall: 2 rooms on a floor, wide: 3
worldmap("map"); worldmap("mapt", split="y", kinds=("snow", "lava"), border="crack")
```
| What | In `shots.py` | Good to know |
|---|---|---|
| swimming | `act=dict(Bo=[(0, "swim", -2.4, 0, 0), (.02, "swim", 2.4, 0, 0, 2.4)])` with `fx=[dict(k="water", level=1.35)]` | poses `swim` (crawl), `swimb` (breaststroke), `tread`, `floatback`, `swept` (carried off). The body follows water and waves by itself; about 1 to 2 m a second looks right |
| a stream | `dict(k="water", level=1.35, flow=(2.2, 0))` | foam and leaves drift with it. Give `swept` keys with about the same speed |
| diving | `deep=dict(Bo=[(0, 0), (1.6, 1.3)])` | metres under the surface; the water must be deeper than that |
| face in the hands | `facepalm`, `facehide` | from the front or half from the side |
| joy, surrender | `armsup` | the arms stand free beside the head |
| on the floor | `flop` (on the belly), `sprawl`, `lie` (on the back) | the feet stay at the key, the body lies 2 m (times SIZE) in front of it (`flop`) or behind it. Turn the person sideways to the camera and look from 1.5 m or higher; change over .5 s |
| walking crowd | `walk="calm"`, `slow`, `hurry`, `panic`, `stop`, `none`, or `[(0, "calm"), (1., "stop")]`; `stare="Bo"` | who stops turns to `stare`. `none` in every flood scene. Lanes need 1.7 m on both sides without cars and lamps. 12 people cost about .05 s for a wide picture at full size (measured once) |
| a person breaks into blocks | `fx=[dict(k="dissolve", who="Bo", t=.5, dur=1.1, mode="fall")]` | `rise` = goes up as dust, `burst` = at once, `back=True` = comes together. The person stands still from `t` on |
| cut-open house | `set="home", z=dict(Pip=3)` | floors at 0, 3 and 6 (attic), rooms 3.4 m deep, x of the rooms -1.6 and 1.6 (three: -3.2, 0, 3.2). Every room has a lamp with its name. Whole house: tall `hold((0, -14, 3.6), (0, 1, 3.75), 37, ...)` |
| map from above | `act={}`, `hold((0, -9, 25), (0, .4, 0), 38, ...)`, `parts=dict(glow=1)` | kinds green desert snow lava candy night; borders river crack wall line |

Weak: under water the clothes get pale; a wave draws a white column of foam under swimmers it lifts; the walkers start at other places in every scene; they are simple (stiff legs, small faces) and belong in the background; nobody climbs the stairs of the house by a pose, use `z` with times.
