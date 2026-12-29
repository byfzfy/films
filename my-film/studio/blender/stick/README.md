# Stickman: cinematic 3D stick figures

Real 3D figures (skeleton, one round skin, black ink line) in modelled places with real light. Everything is made from code. Primary reference for the look and the craft: MindFrame Animation (`research/controls-styles/watched/STICKMAN.md`). We learn how it is done and **copy no figure, story, scene or place**.
A project has this style when `src/films/<film>/style.json` says `{"style":"stick"}`.

## A film
```
studio/blender/<film>/film.py    3 lines, copy zzstickdemo/film.py
studio/blender/<film>/shots.py   what happens (copy zzsticktall for lanes and score, zzstickwide for a story without words)
studio/blender/<film>/world.py   only for own places and things
src/films/<film>/                style.json script.json voice.json sound.json render.json Overlay.tsx   (copy zzsticktall)
```
Look at the docstring of `engine.py` first: it lists every field of a scene. Commands:
```
B="blender -b --factory-startup -P studio/blender/<film>/film.py --"
$B <out> data                      timeline + movement audit: fix every MOVE line that is not a fall
$B <out> shots 40 all 6            6 pictures of every scene at 40 %       (or: shots 60 key1,key2 3)
$B <out> 90 150 35 4               pictures 90 to 150, every 4th: a strip. LOOK at strips, a still hides frozen or sliding movement
blender -b --factory-startup -P studio/blender/stick/feet_check.py -- <film>     sliding feet, measured on the drawn skin
python -X utf8 studio/render/render.py <film> draft|preview|production
```
Sound: `mix.py`, check: `qc.py`, both with `D:/studio/venvs/audio/Scripts/python.exe`. One Blender at a time.

## People
23 traits in `stick_cast.py`, each with colour, a mark of its own and **behaviour** (how he stands, wins, loses, how fast he moves). `CAST = dict(D="Discipline", L=dict(trait="Laziness", col="#...", name="Lazy"))`. Pictures: `pictures/characters.jpg`.
- In `act` write `"idle"`, `"win"`, `"fail"`: every trait answers in his own way.
- No faces, on purpose: head, back, shoulders and rhythm act. `eyes={P: [(s, "Q")]}` turns the head to somebody; that is how a figure looks and thinks.
- `FINISH = "toon"` (default) or `"round"` (softly shaded). Same rig.
- Two figures of the same task never move in step: other clip speed (`"pullup@.9"`), other start (`"squat+.4"`: begins .4 s into the clip).
- Two rivals with nearly the same colour cannot be told apart on a phone (Discipline, Focus and SelfControl; Consistency, Persistence and Patience; HardWork, Courage and Confidence). `data` warns: choose another trait or give one `col=`.
- **`You` is the hero and always wears the orange scarf**, in every film and every scene. It is how one knows him again; the lantern belongs to one film only.
- `Shadow` is dark violet with a hood. Never a black figure with a glowing line: that is another channel's figure.

## Movement
`act={P: [(second, movement, x, y, degrees[, seconds to get there]), ...]}`. x to the right, y away from the camera, 0 degrees looks right, -90 to the camera. **The second is when he sets off**, the last number how long he needs: `(1.5, "stand", 2, 0, 0, 1.5)` walks from 1.5 to 3.0 and then stands.
- Longer than .45 m is walked or run by itself; `gait={P: "sneak"}` chooses (walk run sprint sneak trudge march limp heavy). Feet are planted in the world.
- Step time is kept near measured values (walk .46, run .31, sprint .20 s), the length of the step follows the speed. Good speeds: walk 1.0 to 1.8 m/s, run 2.5 to 4.3, sprint 5.8 to 9.
- Clips and poses: `pictures/movements.jpg`. Names in `stick_acts.py` (`CLIPS`, `POSES`).
- **A scene that opens on somebody moving starts before the cut**: `(-.5, "run", ...)`. A key at second 0 begins from a neutral stance and pops.
- Skipping rope: fx `dict(k="skip", who="D", keys=act["D"])` with `rope` (small, even) `ropewild` (far too high) `ropeshow` (lazy, one leg to the front) `ropetired` `ropesave` (slips, no miss) `ropemiss` (one hand lets go; the rope hangs down until his feet leave the ground and only then stays behind above him, the engine does this). The rope passes under the feet at the top of the jump, the landing is on the beat at speed .42 / beat.
- Heavy = long wait, short release. Hits: wind-up .33 s, strike .05 s, hold .2 s (built into punch, kick, uppercut). After a fall let him lie .5 s or more before `getup`.
- `jump`, `fall`, `cling`, `stop`, `slow`, `hit`: see the docstring. `fall` needs `"flail"` as movement and a step over the edge.

- **Last line of every `shots.py`:** `import stick_body; stick_body.on(globals())`. Without it the elbows of a run flip backwards and walking shoulders turn the wrong way. Do not write the name `SHOTS` in it, the part tools refuse that. Repair every `JOINT` line that `data` prints. More in `CONTRACT.md`.

## Things
`hold={"box": [(0, ("D", "both")), (2.0, (1.2, 0, .3), .5, .4)]}`: from second 2.0 it flies .5 s, .4 m high, to that point. Hands: `"L" "R" "both" "back" "head"`, `"bar"` (barbell), `"hangL" "hangR"` (lantern, bucket: hangs straight down). `go={"sled": [(s, x, y, deg), ...]}` moves on the ground. Two of a kind: `lantern2`.
All things: barbell dumbbell box crate sled boulder ball phone book pen cup bag hammer chisel trophy flagpole rope door stone lantern. `lit={"lantern": [(s, 0..3)]}` gives real light.

## Places
bedroom, gym, street, track, mountain, hall, office, pit, `empty` (`pictures/places.jpg`). `stick_places.SPOTS["bedroom"]` knows where bed, desk, door are. Rooms are open to the front (camera at y -3 to -6); walls at y about 2 to 3.
- Moods (`look=`): night late lamp rain storm cold dawn sunset day stage ember (`late` = everything off, only carried lamps give light). Rule from the watched films: **cool dark world, one warm light, and it stands where the goal is.**
- `mountain` climbs to the right (z = about .24 x): camera heights and thrown things there are heights over the ground for things, but **world heights for the camera** of `push`/`travel` (use `track`, or add .24 x).
- `without=("evening",)` takes the evening sun off the mountain (for `look="storm"`), `wind=(-1.5, .15)` blows cloth against somebody who goes to the right.
- Own place: a function with `@place("name")` in `world.py`; see `zzsticktall/world.py`. No floor? `PL.NOFLOOR.add("name")`.

## Lanes
`views=[dict(area=(left, top, right, bottom), act=, cam=, fx=, why...), ...]` with `act={}` and `cam={}` in the scene itself. Every lane is its own small scene with its own camera. The areas need not be equal: stand the people under their score cards (`zzsticktall`: 0, .313, .597, 1) and keep the last one left of 88 %. The lines begin below the score board. When somebody misses or falls, cut to one picture without lines, otherwise arms and rope are cut. A lane costs a whole picture: three lanes = three times the drawing time of a small picture.
Several rivals in one unchanged arrangement hold better than many cuts (`stickman-retention`).

## Camera (cinema.py, every move with a reason)
push pull hold track orbit travel crane whip dollyzoom rack reveal. Standard: side view or three quarters, height of the chest, figure 25 to 45 % of the picture, 10 % at least. Orbit and low angle are ours, they were not found in the reference films: use them when they change what we understand.

## Effects (stick_fx.py)
dust shards star ring sparks arc rain snow embers leaves motes confetti sweat lines halo (soft shine around a lamp in a hand) skip (skipping rope). `rain` has `slant`; no drop is drawn nearer than 2.2 m to the camera. Few and soft. No white pictures.

## Score, labels, counters
`HUD` in shots.py, drawn by `src/stick/StickFilm.tsx`: title names(`up=1.7` lifts the names over a rope) score count timer bar dots out say think. Times in seconds, `("scene", .5)` or a word of the voice.
- **A number may only rise when the point is seen.** `data` checks it. Count with `stick_beats.reps(SHOTS, LENGTH, "D")`: it reads the finished repetitions out of the movement, so number and body cannot disagree.
- `beat(8)`, `bar(2)`, `drop()`, `bestdrop()`: from `beatmap.json` of the song the director uploaded (`music.json`, skill `stickman-music`); without a song a silent grid of 130 beats a minute (it says so). Never make or download music.
- With a song: `GAP, HEAD, TAIL = fit(turn=("s6", "stood"))` moves the pauses so that a spoken word falls on the drop, `turn=("s6", ">")` so that the line ends just before the drop and the drop answers in silence (best); `cut("s3", "But")` = the beat next to a word; `near(t, "bar")`; `tempo("pullup", 2)` = one round in two beats; `impacts(at, end)` = strong bass hits inside a scene; `slow=slowinto(at, bestdrop())`; `LENGTH = ending(t)` = a bar end where the film can loop; `part(t)`, `energy(t)`.
- Tall film with a score board: the board ends at 27 % of the height. Aim the camera above the heads (target about 1.2 m, person 1.7 m tall); `data` reports heads behind the board.
- Text stays out of the lowest 22 % and the right 12 % in tall films (done by the overlay).

## First and last picture
Starts in the middle of what goes wrong, question or score already there. No fade-in, no "seconds earlier", no board at the end, no question at the end. The last picture may lead back into the first.
