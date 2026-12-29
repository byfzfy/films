# Plan: Everyone Left Him Behind... Except His Rival. (36.0 s, tall, 31 scenes)

Shared and finished: `world.py`, the helpers, poses and people at the top of `shots.py`, all times (`at`). Animators change only their own scenes and add own poses with an own prefix. Read the head of `world.py` first: it lists all fields.

## People (same colours in every scene, small eyes and brows, no mouth)
- **Gold (G)**: warm yellow, red scarf. Open shoulders, uses his whole body, looks people in the eyes. Fear: brows up (`brow` 1.3), eyes wide.
- **Blue (B)**: blue, dark cap, light and narrow. Fast small movements, always looks over his shoulder. Never cruel: he looks away before he lets go.
- **Red (R)**: red, broad, dark belt. Heavy steps, elbows wide. Looks at nobody, only once at Purple (scene `pass`).
- **Purple (P)**: solid violet body, tall, white headband. Still head, even steps, nothing extra. Brows low, never angry. Violet light only in the eyes and as a thin trail, from `turn` to `fall`; after the catch he is an ordinary person again.

## Places and light
- `canyon`: evening sun from the left and a little from the camera. Gold light only at the gate (right). Plate A, gap, plate B (edge x 0), swaying bridge, plate C, line x 28.6. The strut (left of the edge, lower) is seen from the first picture on.
- `track`: the memory. Pale dust, no text, no effect at the cut.

## Camera
- Finish = right, always. Blue and Red run right. Only Purple runs left, and only after the drop (14.40).
- The camera stays on the side y < 0. At the edge it stands over the gap (left) and looks to the right: Gold's face, the plate and the gate are then in one picture.
- Heights: at Gold's eyes while he hangs; close to the ground for speed; at eye height for the talk.
- It moves for a reason only: back in `open`, down in `drop`, round in `turn`, up in `pull`. It stands still in `over`, `stop`, `slip`, `both`, `looks`.
- `track()` with fast runners: `lag` .05 to .10. Under .05 the shared tool flies away, with the default the runner leaves the picture.
- `fall` ends and `reach` starts with the same gap between the hands. They touch only in `catch`: until then `fingers` carry `free=1`.
- First and last picture use the same numbers (`NEAR`), counted from Gold's wrist.

## What stays the same
- Gold is held by his **right** wrist, by Blue's **left** hand, later by Purple's **left** hand. On the strut he hangs by his **left** hand.
- He hangs turned to -160 degrees (`GA`). Every grip is one point: `under(w)`, `grip()`, `rootz()`, `LOCK()`. Never move one body without the other.
- Strut: whole until 7.2, bent 4 degrees, 6 at 13.05, torn (15) at 18.90, gone from 20.00. Later scenes carry `strutgone=-9`.
- Purple hooks his **left** foot behind the low bar (x .70).
- Hand of the memory (`mem2`: right hand, stretched up) = hand of `offer` (right hand).
- `lock` ends with exactly the framing of the first picture.

## Seconds that carry the song
(New song, 160 beats a minute. score.json lets it begin 9 bars later inside the chosen part, so that its strongest drop is the turn. `FIT` in shots.py lays every scene on the beats; all older seconds in this plan are the ones of the song before.)
7.13 catch on the strut, 10.50 to 15.00 the quiet part of the song (memory, stop at the line, decision), 13.50 the hand slips, 13.88 to 15.00 held breath in slow motion, **15.00 drop: Purple turns round**, 15.38 push-off, 19.13 strut tears, 20.25 he lands at the edge, then slow until the reach, 21.00 hand closed, 21.38 weight, 22.88 / 23.25 / 23.63 pulls, 24.38 Purple falls back, Gold is up, 27.45 and 30.75 the two answers, 33.38 the hand is taken, 36.00 end.

## Three moments that deserve the most work
1. `open`: fear in the face, fingers that slip, then the height.
2. `turn` + `launch`: eyes light up, one push, dust.
3. `reach` + `catch` + `slide`: a hand apart, closed, then the weight. Tug, rest, harder tug, hold.

## Known limits (say it, do not hide it)
- `voice.json` has one narrator for all lines. Gold's and Purple's lines need own voices (open task).
- Hands are round mitts; real fingers appear where a scene has `fingers=`.
- Gold's height in `reach` is helped a little: in true gravity he would already be deeper.
