# Review ledger: The Water Climbs When You Climb (auto1225), round 1

**Scores (before the fixes):** Gemini 5 of 10, independent reviewer 6.5 of 10. The fixed film has not been scored again.
I looked at pictures of every place named here. I did not hear the sound. The new pictures are draft quality; the preview video is still the old one, and no render was started.

## What the reviews said and what was done

| Second | Said | Done |
|---|---|---|
| 27.0-29.4 | Pointing without a target; the water falls under still feet (big) | Fixed. Shoe down and water down in one picture (28.5-29.3). Pale line on the wet edge, arm flat beside the head. The early step at 25.6 s is gone. |
| 18.3-19.1 | Foot hangs in the air on "faster" (big) | Fixed. The foot lands at about 18.3 s and the water jumps at once. |
| 25.7-28.2 | The gap in the gate is as wide as his body (big) | Fixed in all scenes: four bars, evenly spaced. |
| 2.9-7.2 | Two alike front views, cross face (small) | Fixed. Frightened face, gate swings, second picture low over the water from the other side with a wave. |
| 43.4-44.5 | The end shows a wall, brothers small and cut (small) | Fixed. Both stay large, dry stairs beside them. |
| 4, 6, 11, 20, 35 | Wrong faces pop up (Gemini) | Changed: frightened faces, a round shocked mouth, no blinking while frightened. The smug look at 29.8 s is gone. Faces still change from one picture to the next, that is the style. |
| about 31 | Almost a still picture | Fixed: slow push, he turns his head, the brother waves. |

## Left, and why

- **"One step left", then "two steps away" (Gemini):** it is right, he has gone down one step in between. That step can now be seen.
- **"Come down!" in the narrator's voice, without lips moving:** the film has one storyteller. Another voice would change the times of the words.
- **No hug:** their hands meet. Short, thick arms go through the bodies in a hug.
- **No words at 33.1-35.1 and 36.7-40.3 s:** on purpose, the picture tells it.
- **No music:** rule of the channel.
- **Captions jump to the top at 11 and 30.6 s:** otherwise they cover the feet and the water.

## The promise: the pointing arm never melts into the head

Kept in part. White sleeve, red hoodie, dark hair, dark wall between arm and head, one clean outline from about 27.6 to 28.4 s (about 0.8 s).
**Not kept:** the camera stands almost in front of him, not 40 degrees beside him. I tried it from the side twice; the arm became a stump or his chest came through the gate.

## Still not good

- The pointing is readable, but a block arm without a finger stays a bit like a wave of the arm.
- One bar passes in front of his eye at about 4.4 s. His hand touches the left edge at about 43 s.
- Many scenes use the same move, a slow push (47 percent, the limit is 45).

## Checks after the last change

- Scene code: 44.6 s, 31 scenes, 0 movement warnings. Length and word times are unchanged.
- Quick check: 4 problems. Leg length in `line` (46 %), `water` (33 %) and `drain` (46 %), foot sliding in `out` (0.03, limit 0.022). Looked at in pictures, not visible as a fault, left.
- Sound mixed again after the step sounds were moved: -14.6 LUFS, peak -1.6 dB. Measured only.
- The `compare` tool refused ("nothing to compare"), so I compared the old preview sheets with the new scene pictures by eye.
- Because the gate changed, all scenes have to be drawn again.

# Round 2

**Said:** `climb`, about 17.95 to 18.15 s: the standing shoe rises off its step while the other foot is in the air. He stands on nothing.
**Cause:** the climbing poses had the standing shoe at x -0.08, the pose before at -0.04. With his turn this became a shift of just over 5 cm, and from 5 cm on the engine makes an extra step out of it.
**Done:** two own poses (`v2_drive`, `v2_stamp`) and `v1_press` now keep the shoe at -0.04. Nothing else in the scene changed: same times, arms, camera, water. `steptwo` begins with `v1_press`, so it changed by the same few centimetres.
**Seen:** shoe flat on the stone at 17.87, 17.97, 18.03 and 18.13 s; twelve pictures each of `climb` and `steptwo`; `think` is unchanged. The arms move as before.
**Measured:** 44.6 s, 31 scenes, 0 movement warnings, no fault at a cut.

**The promise about the pointing arm:** looked at again in twelve pictures of `point`. The arm does not melt into the head, dark wall stands between them, and the outline is clean for well over half a second. Two parts are not as planned: the camera stands almost in front of him, not 40 degrees beside him (tried twice in round 1, it looked worse), and one bar stands in front of his sleeve. Left, because the reviewer accepted this scene.

**Still open, not touched in this round (only `climb` was to be changed):** the quick check still lists 12 problems in other scenes, among them leg length in `line`, `water` and `drain`, sliding feet in `out`, and Gemini remarks about bars at the hands in `chest` and an arm in the jacket in `out`.

**Mistake of this round:** I started a preview drawing of `climb` and `steptwo` with `redraw` although no render was wanted, and stopped it after about 12 seconds. The preview video is still the one from before this fix. `compare` refused again ("nothing to compare"), so before and after were compared by eye.
