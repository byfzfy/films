# Plan for all animators: Everyone Picked Him Last. Until Today.

60.13 s (21 full bars, so the beat goes on when the video starts again), 1080x1920. Scenes, places and scene starts are fixed (`storyboard.json`, `shots.py`). Nobody changes `world.py`, `film.py`, `at` or a shared pose. New poses get the prefix of your part. What a scene can carry is written at the top of `world.py`.

## People
| | Colour | Wears | Moves |
|---|---|---|---|
| **G** Gold | `#ffb71c`, size .95, thin | nothing in the first scenes; backpack (`hold pack`) from `pack` to `behind`; violet jersey 1 from `final` to `down` | insecure: looks at people before he acts, stops half way, shoulders in. **From `catch` on only at the hoop**, calm, straight |
| **P** Purple | `#7d45d8`, size 1.08, tallest | worn golden band, **LEFT wrist, always**; violet jersey 7 in the final | no movement too many. Head first, then the body |
| **R** Red | `#e2362e`, broad | dark red jersey 9 in the final | big arms, chest out, laughs with the whole body |
| **B** Blue | `#2f8cf0`, thin | dark red jersey 4 in the final | copies Red half a second later; one look back at Gold |
| **g / p** small Gold / small Purple | same colours, size .62 | `p` gets the NEW band in `tie` | `p` stands like Gold today: shoulders in |

Jerseys: `sh()` puts them on in every scene of the place `final` and nowhere else. In `worn` to `knock` nobody wears one, because the last picture must fit picture 0 (the game is over, they play again).
Band: `sh()` sets `band=("P",)` whenever P is there; `newband=dict(p=...)` for the child.

## The court (one for all parts), metres
x to the right, y away from us. **Gate LEFT (back fence, x -6, y 4.2), hoop RIGHT (rim centre 6, 0, 3.05).** Three-point line = circle of 6.0 round the hoop, it crosses y 0 at **x 0**. Gold misses from **x .55 (inside)** and scores from **x -.45 (behind)**. Bench x -3.4, y 3.3. Board PICK 1 x 1.95, y 3.55, z 2.38 (only with `row=1`). Scoreboard x 2.6, y 4.75, z 4.55. Puddles: `PUD` in world.py. The banner CHAMPIONSHIP hangs there from picture 0.

| Place / look | Light | Used |
|---|---|---|
| `court` / `dusk` | blue wet evening, one warm lamp at the gate | 0 to 17.2 s and 55.1 to 60 s |
| `final` / `lights` | same evening, stadium lights, beams, crowd in greys behind the fence | 17.2 to 50.1 s |
| `memory` / `sun` | warm low sun, dry ground, new paint | 50.1 to 55.1 s |

## Camera
- We always stand on the near side (y below the people). Gold's way out is left, the hoop is right. Never cross to the far side.
- Eye height is chest or lower for Gold's hurt and for the drive; at eye height when somebody decides; from below for hoop and net.
- Hold still where a hand or a head is the news (`taps`, `him`, `behind`, `taps2`). Go in only at `shock`, `catch`, `down`. Go with somebody at `gate`, `pass`, `drive`, `walk`. Pull back only at `final`.
- `taps` and `taps2` are mirror pictures, and in both the tap and the turning head are **one shot**.
- The picture is narrow: check that nobody important is cut off at the right edge.

## What stays the same
- Ball: one only (`bball`), radius .125. It is in a hand, on the ground or on a true arc.
- The ball lies on the **LEFT palm**, the **RIGHT fingertips** tap, in all three tap scenes. The tapping hand never covers the face.
- Purple points and wears the band with the LEFT hand. In `drive` he dribbles with the RIGHT.
- Purple has the ball in both hands from `stop` to `again`: no dribble any more, at most two steps.
- `rush`, `cross`: ball in the **LEFT hand, then RIGHT**. The double goes to our left, has **no ball**, Red follows it.
- Red sits on the ground from `plant` until the end of `walk`. Blue stands beside him from `crowd` on.
- The children: small Gold LEFT facing right, small Purple RIGHT facing left (`g_`, `p_`), so the wrist of `team` fits the wrist of `worn`.
- Scoreboard 18-18 until 43.67 s, then 21-18. The clock is counted by world.py from the time in the film: do not touch it.
- Effects: before 26 s only mist, drops, dust. Purple 26 to 34 s: indigo, everything runs **IN** to the band. Gold 34.4 to 42 s: golden, everything goes **OUT**. After 44 s nothing glows but the cloth. Nothing in front of the ball, a hand or a face.
- Lamps of energy (`glow`) stay at 1.2 or lower: above that a person turns white.
- Last picture = picture 0: camera, ball place, size and turn come from `CAM0` and `BALL0` in shots.py. The turn is 0 there. Do not change them in one scene only.
- There is no real distortion of the picture. Pressure is shown with rings, drops and mist that is pushed away.

## Known weak spots, seen in the first pictures
- `open`: Red's hitting hand is hidden behind the ball at first, Blue is only a strip behind Red.
- `tie`: the band lies behind the forearm for a moment before it sits; show Gold's hands really winding it.
- `alone`: small Gold walks in front of the group in nearly the same colours; the band shrinks in the air on its way into the hand.
- `taps2`: the band is on the far wrist, nearly hidden by the ball; the smoke has to lead there. Gold's head comes up only a little.
- `release`: Gold's face is turned away; keep the clock free beside the ball.
- `taps`, `taps2`, `taps3`: the hand lifts only a little off the ball; the two taps must be seen without sound.
- `steal`, `cross`: Red and Gold are partly cut off or cover each other at the start.

## Song (nobody has heard it, it was measured)
beat = .7158 s, bar = 2.863 s, first beat at 0. Muffled until 17.18, build from 25.77, near silence before **34.361 = drop**. Cuts sit on beats already. Big moments: `moments.json`.

## Work most on these
1. `taps2` + `again` + **`catch`**: the same sound, the pass, the drop.
2. **`cross` + `plant`**: two directions must be readable at a glance, one ball, the foot at 38.66 s.
3. **`tie` to `knock`**: the hands with the band, the match cut on it, the loop into picture 0.
