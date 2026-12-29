# Your Best Friend Just Cut Your Rope: plan for the animators

29.783 s, 13 bars, 104.77 beats a minute, drop at 16.035 s. 1 tick = 1/30 s. Order and joins: `storyboard.json`. Big moments: `moments.json`. Fields of the places: head of `studio/blender/friend2/world.py`. Nobody has listened to the music; the times come from a program.

**Rules of work**
- Change only your own scenes in `shots.py`. Do not change `world.py`, `film.py`, the shared poses and helpers above `SHOTS`, or anything in `stick/`.
- Need a pose or helper? Add your own with your scene's key in front (`rise_up`), in a place of its own.
- Do not move a cut. First and last picture of a scene must stay as "in" and "out" say.
- The last line of `shots.py` stays the last line.
- After every change: `data friend2`, then `strip friend2 <scene>`, and look at it.

## The people

| | Look | How they move |
|---|---|---|
| **Gold** (hero, "you") | yellow `#ffb71c`, orange scarf `#f0622a`, rope loop round the waist | Everything shows: big eyes, open mouth, legs that search for ground. Fast and nervous until the landing, then small and slow. |
| **Blue** (best friend) | blue `#2f8cf0`, brown belt, brass hook on the LEFT hip, snow on both knees and hands | Few, slow, sure movements. Never hurried, never angry. Mouth a straight line until `lamp`, a small smile from there. |
| **Red** (loud) | red `#e2362e`, dark red cap | Short jerks, one every two beats, mouth wide open. |
| **Purple** (strong) | violet `#8a4be0`, white wrist bands, bigger and wider | One long pull per bar, leans back with the whole weight, mouth almost closed. |

Red and Purple look only at Gold. Blue looks at the rock or into the fog, never at Gold, until `climb`. Nobody ever looks at the shine in the fog or mentions it.

## The places

- **`cliff`** (look `gale`, far pictures `galefar`): edge at height 0, open air at y below 0. From left to right: Blue x -.14, rope over the edge x 0, rock x about 2.3, Red 4.55, Purple 5.62. Cold blue; the only warm thing is the glow in the fog. No ledge is visible here, only its glow.
- **`ledge`** (look `nook`): the ledge is height 0, the edge of the cliff is 5.0 above it. Lamp left of the middle at (-.62, -.34), climbing marks at x -1.15. Warm light from the lamp only, cold above. Seen from the front, the wall is behind; the empty place where Gold hung is right of the middle.

## Camera

- We always stay on the air side of the cliff: Blue left, rock in the middle, Red and Purple right. Never cross to the snow field behind them. `crack` starts behind Purple but stays on this side.
- Heights mean something: from above on Gold while he is helpless, from below on Blue while we do not understand him (`he`), level with both when Blue is on the ledge.
- `open`, `snap` and `hand` are one picture. `OPEN` and `like_open` hold it. Do not change it.
- Still cameras (`hold`) for danger and for quiet. A move only with a reason in `why=`. Shake only with `hit=` at a real blow.
- Faces and hands stay out of the lowest 22 % and the right 12 %.

## What stays the same

- **Gold:** RIGHT hand on the rope, always, with fingers. The left arm is free and reaches up. After the fall the same right hand keeps the cut piece until `climb`. In `lamp`, `hook` and `hand` he has no rope.
- **Blue:** knife in the RIGHT hand until `break`, blade away from people. From `climb` on it is in his belt on the right hip (`belt=1`), both hands are free. Left hand holds the rope above the cut, later the lamp. The hook on his left hip is EMPTY until 0.573 s in `hook`, then the lamp hangs there.
- **Snow** on Blue's knees and hands in every scene, storm in every scene (`SN` / `SNFAR` / `SNSOFT`).
- **Rope strands:** 3 in `open` until 1.145 s, then 2, 1 from `strand`, 0 from the drop in `snap`. They never grow back.
- **Crack:** .05 `open`, .28 to .40 `wide`, .42 `boots`, to .58 `grind`, .60 `knees`, .62 `strand`, to 1.0 `crack`; from there the rock has sunk .045.
- **Gold's height** (`gz` or wrist): -1.97, then -2.07, `wide` -1.95, after the pull -1.47 until he falls.
- **Lamp:** on the ledge with snow on its roof from `land`, less snow after the rock, clean from `lamp` 0.36 s. It never goes out.
- **Red and Purple** let go in `break`, sit down backwards on firm ground and are seen safe in `heads`. Nobody is hurt.

## Hands, arms, legs (the person asked for this)

- Gold hangs from one point: `held("R", w)`, `under(w)` and `rootz` must use the same keys, otherwise the hand leaves the rope.
- Every hand that holds something has an entry in `fingers`. Look at it closely in a large picture.
- An elbow bends one way for the whole scene. A foot that stands does not slide. `hand`: no fist where the hand should be open.

## The three moments that deserve most work

1. **`snap`** (drop, 1.146 s inside): held breath in slow motion, last strand bursts, half a beat of nothing, then he falls. Blue does not flinch.
2. **`rock`** (blow at 0.573 s): the rock comes exactly through the empty place where he hung, with the cut rope still round it. Gold gets smaller at the wall, the lamp burns on.
3. **`climb` to `hand`**: no words needed. Climbing hands and boots must find their marks; lamp wiped, taken, hung on, hand held out.

The silence after the drop (16.15 to 18.33 s) belongs to the sound step (task 73).

## Known weak places, please work on them

- `climb`: only two climbing poses that repeat; the hands do not yet meet the marks exactly and one hand passes behind the head.
- `knees`: Blue's left hand lies on the rope, its fingers are not seen closing round it; the snow on his knees is half hidden behind the edge stone. Choose the start of the camera so both can be seen.
- `hook`: the left hand opens with stretched fingers for a moment at about 0.6 s.
- `up`: Gold's fingers round the rope look like claws when seen from above.
- `crack`: Purple is cut off at the right in the first pictures.
- `cut`: Gold's face says too little; he should understand here.
- `boots`: the loose rope end hangs close to Purple's hip; check that it does not go through him.
