# PLAN: You Lost Your 100-Day Streak. Now What?

48.06 s, 40 scenes, tall, song CRUSH TEKK at 119.8 beats a minute. Scenes: `storyboard.json`. Code: `studio/blender/auto12242/shots.py`. Places, things, effects and the extra fields of a scene are explained at the top of `world.py` (finished, do not change it).

## Characters
- **Y, he.** Gold `#ffc23a`, soft shine, orange scarf, small eyes, no mouth. Before the decision: head low, small steps, hands hanging. After it: quiet, tall, long even steps. Never screams, never shakes a fist. Eyes are lit (`eyelight`) from `breath` on, and stay lit.
- **S, his doubt.** Nearly black violet, hood, slit eyes that glow, a violet light behind it, 1.35 times his size. Moves little and late. Offers, bends down, whispers. Never touches him. Smiles from `smile` to the middle of `laces`, never again after that. Last seen in `drop`, left behind.
- **P, his past self.** The same figure, pale and see-through, new shoes. Only in `lamp` and `past`. Only the head and one hand move.
- **F1, F2, F3, friends.** Blue with cap, red with headband, green with headphones. Friendly, not villains.

## Places and light
- **room:** `roomdark` with the red 0 (opening), `roomrain` (Day 20), `roommorn` (missed morning), `roomcold` (empty, grey), `roomgold` (decision).
- **den:** warm orange, blue television, cold blue door.
- **road:** wet, warm lamps, rain. Only Day 80 changes the weather. Never put the camera below y -9: houses stand there.
- **hill:** dark blue before sunrise. The first sun comes in `day1`, full gold from `ridge` on.
- **summit:** sunrise, only on Day 100.

## Camera
- He always runs to the **right**. In the room the bin is left, the bed is right, the shadow stands left behind him.
- Defeat: high or still, confined (`cold`, `bin`). Discipline: calm and level. Comeback: low, close, wide lens, moving with him.
- Eye heights: rug 1.1 m, comeback .2 to .6 m, the shadow is always seen from below.
- `bin` is the only long still picture: leave it still. `drop` is the only blow at full strength.
- `lamp` uses the camera `LAMPCAM`, exactly the first picture of `d1far`. Never change one of them alone.
- `puddle` repeats the picture of `d20foot`. The three Day 80 mornings share one framing.

## What always stays the same
- Shoes: **new** on Days 1, 20 and 50 (and on P). **Worn**, with silver tape on the left toe, from Day 80 to the end. Barefoot in the room until `laces`.
- Shoes are carried in the **right** hand. The phone is in the left hand, in both hands in `phone0`.
- He kneels on the rug at (0, 0), turned -55 degrees; the number hangs at `NUM`; the shoes lie at `SHOES`.
- On Day 1 he falls at `FALL`. His past self lies at the same point.
- Every fall, landing and hit stays on its beat (changed 2026-12-24, before that some sat on bass hits between the beats): fall in `d1run` beat 11 (5.51 s), `cold` beats 41, 42, 43 (20.53, 21.03, 21.53), the drop 30.04, `orbit` beat 71 (35.54), `ridge` beat 91 (45.56). `run(T, X)` keeps running feet on the beat.
- On `hill` a camera in front of him (x + 2.5) stands 0.9 m higher up the slope: keep `off` z at +.15 or more, below that it is inside the hill and the picture is empty. Look at a picture after every camera change.
- Slow motion only in `start`, `puddle`, `orbit`, `past` and `land`.
- Water splashes (`spray`) and the golden pieces at the end (`chunks`) are in `ownfx.py`. A change there alone does not draw a scene again: also change a field in the effect line of that scene in `shots.py` (for example `v=`).
- No text besides DAY numbers and the counter. Captions come later: keep the lowest fifth and the right edge free of faces.

## The three moments that deserve the most work
1. **`drop`** (30.04): foot, water, gold and wave on one picture. He must stay readable inside it.
2. **`lamp` and `past`** (40.05): both of him in one picture; the past self lifts its head slowly, in disbelief.
3. **`breath` to `start`** (26.03 to 30.04): nothing loud. Head, shoulders, fingers and eyes do everything.
