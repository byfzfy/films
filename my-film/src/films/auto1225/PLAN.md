# PLAN: The Water Climbs When You Climb (auto1225)

Short, 1080x1920, about 45 s, 31 scenes, one place. Read this, then the head of `studio/blender/auto1225/shots.py`. Do not change `world.py`, `film.py`, the keys, the order or the `at` of scenes. No scene uses a value of another scene.

## The rule (never break it)
The water stands two steps under your feet. You go up one step: it jumps up. You go down one step: it falls.
You on step 1 = his waist, 2 = chest, 3 = shoulders (never higher), 0 = knees, -1 = feet, -2 and -3 = under the ledge.
In code: `W(UP(n, t))`, `W(DOWN(n, t))`, `W(sea(n))`. The water moves in the moment the foot lands.

## People
- **You** (about 14): teal jacket over cream, brown swept hair, dark navy trousers (the script says sand; the wall is sand, so the legs would vanish). Stubborn and quick: big steps, stops suddenly, looks back over the shoulder. No mouth movement, the narrator speaks.
- **Bro** (about 7, a head smaller): red vest over white sleeves, black messy hair. Small quick movements, holds the bars. His **left arm (right in the picture)** is the one that acts: raised to you = it looks like "help"; level to the side = he points at the wet line. Never in front of his face. The other hand stays on the bar.

## Place and light
One tower in a wide sea, gate on the left, steps up to the right, bell on the terrace. Warm evening sun from the front left (`gold`). `late` (lower, redder) only from `steptwo` to `know`; from `choose` on gold again: the light comes back with the decision. No lamps.

## Camera
- On the open side, in front of the wall. From the front right for him (no bar over his face), 0 to 33 degrees. From the front left only in `goal`, `turnaway`, `hang`, `down`, `water`: there the way and the water are the subject.
- His eyes: height about 1.2. Yours: top of your step + 1.45.
- Steps up: pushes and pulls, quick. Still pictures at `drop`, `steptwo`, `point`, `choose`, `open`: there something in the picture speaks. Only one orbit: `know`.
- `end` goes back to the place of `start`, so the loop closes.
- `track` and `see` do not know the stairs. Use `frm()` and fixed points.

## What stays the same
- You always walk on `YY`, uphill = to the right. `YY` is as close to the wall as the arms allow.
- The gate swings over the ledge. Until it is fully open nobody stands left of x .88 in front of it: you wait on the lowest step and come down to the ledge only in `out`.
- **Wet wall** (`wet=`): from `slip` to `chest` up to `sea(2)`; from `last` to the end up to `sea(3)`. On the way down also `lines=` for every height where the water stood. The dark stone is the clue: keep it visible and do not cover it.
- Gate shut until `open` (only `trap` and `shut` move it a hand's width); in `out` and `end` it stays wide open.
- The bell never rings. No boat is ever seen.
- No music (story rule): voice, water, stone, wind. No titles in the picture.

## Still rough (seen in the pictures)
- `point`, `notreach`: his pointing arm dips into the water and reads weakly. Raise it a little, clearly to the right, toward the wet line.
- The face `panic` looks almost like a grin when it stands long: only on the shouted words, otherwise `scared` or `shocked`.
- `last`: he is small behind the gate and your hand on the way to the rope is not clear yet.
- `think`: your right arm is cut off at the edge. `water`: your head is cut off (the feet are the subject).
- `know`: small bits of your sleeve show through the jacket. Try another arm position.
- Foam ring: loose white cubes. Fine for one hit, not again and again.
- Not looked at yet: `jump`, `trap`, `two`, `drop`, `hear`, `climb`, `chest`, `notreach`, `hang`.

## The three moments that deserve most work
1. **`start`**: foot lands, water jumps, shocked look back. Understood without sound.
2. **`notreach`, `point`, `line`, `know`**: the same arm gets a new meaning, then the wet line, then your face.
3. **`hang`, `down`, `water`, `drain`, `open`**: the silence before the first step, the water gives way, the gate opens by itself.
