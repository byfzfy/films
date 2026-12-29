# base-next: the engine for new Normal films (for animators)
Not installed yet. `studio/blender/base/` is what running films use. Made 2026-12-23. Look: simple round heads, clean thick lines, full places, light that fits the situation. Nothing here changes an old film.

## Start a film
Copy `film.py`, `shots.py`, `world.py` to `studio/blender/<film>/`. Leave `film.py` alone. `shots.py` holds one example scene per place, each one shows a tool.
```
blender -b --factory-startup -P studio/blender/<film>/film.py -- <out> data             times and motion warnings
... -- <out> shots 40 all 3        3 stills per scene          ... -- <out> shots 22 climb 14    a strip: this shows what stills hide
... -- <out.json> probe            camera in a wall, hidden face        SH_WIDE=1 before it = 1920x1080
blender -b --factory-startup -P studio/blender/base-next/turntable.py -- <out> people | faces mia       everybody, every feeling, every angle
```
Always check tall and wide: a pot that stands nicely in front in wide covers both heroes in tall.

## What is new
| File | What it gives |
|---|---|
| `studio/blender/people2.py` | `PEOPLE`: mia, leo, dad, mum, gran, teacher, baker, kim, max. Own person: `dict(PEOPLE["leo"], wear="hoodie", top="#3f8fd0")`. `wear` = hoodie, jacket, rain, shirt, cardigan, tee, dress, apron; `pat` = stripes, checks, dots, knit |
| `studio/blender/acting2.py` | poses `n_...`, weight and breath by themselves, and the keys below |
| `studio/blender/props2.py` | things in hands |
| `studio/blender/places2.py` | `kitchen()`, `town()`, `school()`, their light (`LOOKS2`), rain, people walking by |
| `studio/blender/camera2.py` | over, insert, follow, punch, tilt, passby, turned, shift (all need a reason, like `cinema.py`) |

## New keys of a scene
```python
# part of a scene in shots.py
extra = dict(
    still=("D",),                                              # D listens: only breath and blinks
    touch=dict(Y={0: [(0, ("D", "shoulder1")), (2., None)]}),  # left hand of Y lies on his shoulder for 2 s
    ride=dict(Y=dict(on="D", t=.52, hop=.46)),                 # Y hops on his back at .52 s, D sinks and gets up
    gone=dict(D=dict(arm1=[(0, 0), (2, 1)])),                  # his right arm washes away from the finger tips
    props=dict(um=dict(kind="umbrella", by="D", hand=0, over=("D", "Y"))),   # hand on the far side: fist and stick stay behind the bodies
    crowd=4.,                                                  # people in the street 4 s later; None = nobody
    life=1.)                                                   # 0 .. 1.5 how much a body moves by itself
```
Hand 0 is left, 1 is right. Who looks to the right of the picture has the right hand near the camera; who looks to the left has the left hand near. Put the important thing in the near hand. An umbrella belongs in the FAR hand: then fist, arm and stick pass behind the heads. In the near hand the program only looks for the best gap.
`n_offer` stretches out hand 1: give the thing `hand=1`. A thing keeps the size of whoever holds it first; `size=` changes it.
`gone` up to .16: the hand is still there and water drops run from it. Above that the arm gets shorter.
Faces: `smirk cock blush pain oo sweat teeth` besides the old keys. Place them on a word with `face=`. `breath=1` with `oo=1` blows soft, see-through air (`puff=` of the old engine is dust: hard round clouds).
Switch something off for one film: `USE = dict(elbows=0)` in `shots.py` (face, acting, contact, elbows).

## Light: choose it for the situation
kitchen: `morning evening2 night2` / town: `sunny golden rain2 dusk` / school: `afternoon grey`. By day the lamps are off; `lamps=dict(lamp=1)` turns one on. Rain needs `town("town", wet=True)` and `put_rain("town")`.
Town: walk on y 1.0 to 1.4. Free pictures at x -5.7 (bakery), -1.7 (books), 1.2 (stairs up the hill), 4.1 (flowers).

## Learned while building it (seen on our own pictures)
- Two people hold or blow on something: the hands need 45 to 60 cm between the chests. Too far and the body tips over, too near and the hands lie in the face. For a man on one knee and a child: `x` 1.0 m apart.
- Give a hand-over three beats: offer, both hold, let go. The thing changes its owner while both hands are on it.
- A carried person sits higher and further back than one thinks, otherwise the head disappears behind the head of the carrier.
- In a running scene leave the near side of the street free (`pots=()`): flowers covered both heroes for 4 pictures.
- Two people who look at each other: name both in `eyes`. The old engine stops with an error there, this one does not.

- Heater scene: the small electric heater in the kitchen glows in `evening2` and `night2` (`lamps=dict(heat2=0)` turns it off).
- An adult hugs a child on one knee (`n_kneel2` and `n_hug`, 0.5 m apart, the child .25 m nearer to the camera, `touch` on shoulder and back). Standing, the child's arm goes up past his face. One of the two faces is always hidden: put the person whose face counts nearer to the camera.
- Two heads that overlap in the picture need at least .25 m between them in depth (`y`). Closer, the hair and brow of one cut through the face of the other.
- Fingers close round a thing by themselves; at a hand-over the next hand closes a quarter of a second earlier.

- Bunting and flower boxes keep the rain street cheerful. For a threatening story choose another place (taste, said by the reviewer).

## What the audit cannot see
`studio/tools/scene_audit.py` knows `ride`: a carried person does not count as floating. It does not see a thing in front of a face, a hem that jumps or a thing that changes its size: only a strip shows that.

## Weak points, honestly
- Compared by our own eyes (`research/controls-styles/normal_before_after.jpg`) and by a second helper who looked at the clips of the first version and found 12 faults. All 12 were worked on. The blind comparison with Gemini gave no answer (its quota was empty on 2026-12-23). Face, place, light and movement changed together, so nobody can say which part does how much.
- Never run through a whole film: no captions, no sound, no 60 fps film. Tested were six scenes at preview size, two scenes of an earlier version in full quality with motion blur through the worker mode of `render.py`, and a few stills of every light.
- A thing in a hand that goes to the face (`n_think`, `n_facepalm`) covers the face. Put it into the other hand.
- Heads are still flat drawings. A head turns well up to the side; from behind only the hair is drawn, good for a shoulder in front, not for a long shot.
- A hand holds a stick or lies on something. Fingers close as one shape, not one by one, and never round an arm.
- Only an umbrella plans its way round heads. A mug or a paper can still cross a face: look at the strip.
- `gone` shows a short sleeve with a round end, not the white outline of auto12232. If the outline is the idea of the film, it has to be built for that film.
- Three places. `rooms/` still works next to them, with black lines instead of coloured ones.
- The hop onto a back works from behind. From the front or the side it is not built.
- In a blink the half-closed eye of a child can still look cross for two or three pictures (seen by the reviewer in the final code).
- Later: more places, more things that avoid heads, the white outline of a vanished part, fingers one by one.
- No viewer has seen any of this yet.

## Seen in the first full run (2026-12-24)
- Tall and running side by side: the one in front goes under the YouTube buttons (right 12 %). Stand the camera further back or let them run closer together, and look at the strip.
- `blur=` makes four layers of every picture: about 3.9 s instead of .8 s. Use it for the short fast moment, not for a whole running scene of a long video.
