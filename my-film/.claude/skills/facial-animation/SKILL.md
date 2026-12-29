---
name: facial-animation
description: "Use when a face acts: feelings, small flashes of feeling, eye direction, eye darts, blinks, listening, breathing and thinking before speaking, for our drawn people (studio/blender/toon25.py with cinema.act_face and cinema.blinks) and for Mommy Shorts characters. Mouth shapes for speech are in lip-sync, the body is in advanced-character-animation."
---

# Faces and character acting

## Purpose
The face shows the thought before the word says it.

## When to use
For every scene with a face bigger than a quarter of the picture height, and for everybody who listens.

## Techniques
**Order of a thought:** eyes, then brows, then head (0.1 s later), then body, then the word. A face that changes on the word is late.

**Feelings from five parts** (values of a pose: `brow` -1.4 angry to 1.4 worried, `wide` 0.45 narrow to 1.32 fully open; above 1.18 the eyes stop blinking, `smile` -1 to 1, `open` mouth 0 to 1, `nod` and `tilt` for the head)

| Feeling | brow | wide | smile | open | Head |
|---|---|---|---|---|---|
| fear | 1.2 | 1.3 | -0.3 | 0.4 | back, `nod=-.1` |
| shock | 1.35 | 1.35 | 0 | 1 | still |
| anger | -1.3 | 0.6 | -0.4 | 0.3 | forward, `nod=.15` |
| effort | -1.3 to 1.2 | 0.6 to 1.25 | 0 | 0.6 | shaking a little |
| sadness | 1.1 | 0.75 | -0.6 | 0 | down, `tilt=.1` |
| relief | 1.0 | 1.1 | 1 | 0.2 | falls 0.1 back |
| proud | -0.5 | 0.75 | 1 | 0 | up, `lean=-.06` |

**Flash of feeling.** 0.15 to 0.3 s of the true feeling before the face the person wants to show. In fast (0.1 s), out slower (0.25 s). Once per scene at most.

**Eyes.** They jump in one picture; no slow sliding (that looks tired). They land on something real in the story. While thinking: two or three small jumps to the side or down.

**Blinks.** At the end of a thought, on a fast turn of the head, before an answer. Every 2 to 5 s when calm, more when nervous, none while staring in fear. Lids fall faster than they rise. Do not cut right on a blink.

**Listening.** Eyes on the speaker, reaction 0.2 s after the word that hurts, then a blink. The listener's face is often the better picture.

**Pose is part of the face.** Shoulders up and chin down: scared. Weight back: doubt. Test with the face covered.

## How we do it
```python
# in a scene of a new film (template base/): small acting on top of the poses
face = dict(M=[(.20, dict(brow=1.3, wide=1.3, smile=-.4), .18)])              # her fear, 0.18 s, before she smiles
eyes = dict(Y=[(.0, "M"), (.9, (1.05, .4, .35)), (1.5, None)], M=[(0, "camera")])   # looks at her, then at the rope, then back
```
- `cinema.act_face()` mixes the flash in and lets eyes lead and head follow. Targets: a person's name, a point, `"camera"` or `None`.
- `cinema.blinks()` puts blinks on turns, not on stares. The template uses it for everybody.
- Older films: random blinks every 1.6 to 4.4 s and random eye darts (`studio/blender/toon25.py:182`), faces only from poses (`studio/blender/strength/shots.py`, function `poses`).
- Mommy Shorts have real face shapes: `studio/blender/mommy/cast.py:163` and the skill `mommy-shorts`.

## Examples from our films
- Eyes closed before the blow: `studio/blender/shadow/shots.py:110` (`eyes`): wince, harder wince, half open again.
- Smile that arrives late: `studio/blender/fallup/shots.py:156` (`notscared`): 0.8 s of nothing, then half a second into the smile.
- A lie seen on the face: `studio/blender/fallup/shots.py:180` (`looksgloves`): she looks at her gloves before she answers "I have laundry".
- Deadpan: `studio/blender/strength/shots.py` (`elbowlook`): pokes the elbow, then looks at us.

## Common mistakes
- Smiling mouth with angry brows by accident: check the two together.
- Everybody looks at the camera.
- Listener frozen while the other one speaks.
- The same open mouth for fear, joy and effort.
- A fast change on every word: the face twitches. One change per thought.

## Quality checks
- Cover the mouth: is the feeling still clear? Cover the eyes: is it still clear?
- `scene_audit.py` names scenes without a visible face and eyes that look past the target.
- Strip of the face, every 2nd picture, one second around each change.
- Blind pair test for an important face: `node studio/tools/pair_review.mjs out.json 4 "face|Which face shows fear before the smile?|old.mp4|new.mp4"`.

## Sources
- Animation Apprentice, eye darts: snap, no in-between, one soft frame. https://www.animationapprentice.org/blog/how-to-animate-eye-darts.html (read 2026-12-23)
- PremiumBeat, "Cutting on the Blink" about Walter Murch: concentrated people do not blink, agitated people blink fast (read 2026-12-23)
- `studio/knowledge/studies/2026-12-23-roommate-tiktok.md`: the person behind reacts first

## Proven
- Eyes close before two heads touch (Shadow v2, seen in frames).
- The code above works in the template (built 2026-12-23).

## Experimental
- Flashes of feeling, blinks on thoughts and looks with a target: new on 2026-12-23. No film and no viewer has shown yet that they help.

## Added for Normal films (2026-12-23, base-next)
Only for films whose `film.py` is made from `studio/blender/base-next`. Films made from `studio/blender/base` do not have these keys and modules; never change their engine.
- New people have simpler faces (`studio/blender/people2.py`). Twelve feelings were told apart on the turntable at every angle; brows and eye shape do most of it.
- Small mouth and face keys `smirk cock blush pain oo sweat teeth` fade in over a few pictures by themselves; set them on a word.
- The listener gets `still=`. A calm face first makes the one change count.
