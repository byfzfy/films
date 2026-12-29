---
name: normal-cinematic-animation
description: "Use when scenes of a Normal film (drawn people in a 3D place) are animated: weight, breath, listening, hands that really hold, handing over, carrying somebody, reactions on words, and the camera for them. The rules hold for every engine; the keys touch, ride, props, gone and still exist only in films made from studio/blender/base-next. Not for Stickman or Roblox Style."
---

# Movement, touch and camera in Normal films

> **First look at the engine.** Look at which engine this film's `film.py` is made from (the first lines of the file say it). The keys `touch`, `ride`, `props`, `gone` and `still`, `acting2.py`, `turntable.py` and the base-next examples exist only in `studio/blender/base-next`; `people2.py`, `props2.py`, `places2.py` and `camera2.py` belong to it too. A film made from `studio/blender/base` (or older) does not have them: never use these keys there and never change its engine; use the rules of this skill with the means of base/ (`studio/blender/cinema.py`, `studio/blender/motion.py`, `studio/blender/rooms/`).

## Purpose
People have weight, touch each other for real and listen. The camera shows the one thing that matters.

## When to use
While writing `act=` and `cam=` of a scene. Single moves of a body: `advanced-character-animation`. Faces: `facial-animation`. Which camera move for which feeling: `cinematic-camera`.

## Techniques
- **Poses far apart.** Before and after must be different as black shapes: back, knees and hands change, not only an arm.
- **Beats, not one jump.** Climb on a back: hands on the shoulders, knees bend, hop, the carrier sinks, he gets up with effort, a small hitch. Hand over: offer, both hold, let go.
- **The thing is in a fist.** Nothing hangs in the air. A stick passes beside heads, never through them.
- **The listener stays still.** Only breath, a blink, then one reaction on the word that hurts. The speaker moves.
- **Eyes, head, chest, feet**, in this order, 2 to 4 ticks apart.
- **Hold the face back.** A calm face while something impossible happens to the body is stronger than sweat and tears. Change it once, then it counts.
- **Sizes.** Next to a very near picture a very wide one. Three medium pictures in a row are a mistake.
- **A reason for every move** and something in front that does not cover a face.

## How we do it
- **Film made from base/ (or older):** the same rules with poses and roots. Write the beats as separate keys in `act=`, looks with `eyes=`, changes of the face with `face=`, moves from `studio/blender/cinema.py`. Put hands where the thing is and check it on a strip.
- **Film made from base-next:** all extra keys with examples are in `studio/blender/base-next/README.md`. `touch`, `ride` and `props` are worked out last, after all springs, so a hand cannot slide off again.

## Examples from our films
- Bad: `studio/blender/auto12232/shots.py` (`climb`): on the back in one beat, nobody holds the umbrella.
- Better: `studio/blender/zznormaltwo/shots.py` (`climb`), (`heater`), (`give`): the same words with hands, weight and a real hand-over.

## Common mistakes
- Two people too near to touch: hands end up in the face. Too far: the body tips over. Move the feet, not the arm.
- The important thing in the far hand. Who looks left has the left hand near the camera.
- Flowers or a post in front that cover both people in tall, although wide looked fine.
- Everybody nods all the time. That is noise, not acting.

## Quality checks
- Strips 3 to 7 ticks apart of every scene. Look at hands, sticks, elbows, feet, the carried head.
- `python -X utf8 studio/tools/cuts.py <film> --probe`, then the tall and the wide picture.

## Sources
- `research/controls-styles/MIKO.md`, `research/controls-styles/REFERENCES-WATCHED.md`: what was seen, with film and time (2026-12-23)
- `research/controls-styles/watched/NORMAL-MORE.md`: Niko and Ricks Clips (2026-12-23)

## Proven
- Only base-next: contact worked out last: in the strips of the test film no hand leaves its target (seen 2026-12-23, six scenes). An umbrella goes into the hand on the far side of the body: then fist and stick pass behind the heads. In the near hand it can still cross a face, so look at the strip.
- Strips found the covered heroes and the body that tipped over; single stills did not.

## Experimental
- Faster cutting does not explain success: strong and ordinary films of two watched creators cut about equally fast. How many cuts are best for us is open.
