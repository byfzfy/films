# Editing and animation techniques that worked in tests
| Technique | Where | Evidence |
|---|---|---|
| Cut on the word that changes the picture, with a few frames head start | all 2026-12-22 films, `film.py` | checked on frames |
| Match cut: same place, same pose, other time (hero step -> small shadow) | Shadow v2, `mirror` -> `sent` | stills only |
| A tug, a rest, a harder tug, then the snap: gives weight to one action | Shadow v2 opening | first version was a held pose for 1.8 s and looked frozen in the frame strip |
| Two hits inside the first second | Shadow v2 | tested in frames, not with viewers yet |
| Arm pointing at the lens disappears in flat drawn characters: attack from the side | Shadow v2 beast | seen in stills |
| Motion blur from 6 samples; 3 samples showed ghost copies | `film.py` | seen in the frame strip |
| Dark characters: bright outline only on the outer edge | `toon25.py` | seen in stills |
| Drawn figures need the shadow exactly under the drawn sole, and the sole on top of the stones (+2.2 cm) | `toon25.py` contact(), `film.py` frames() | seen in crops: before, feet hovered in every daylight shot |
| A second outline behind a limb must slide along the camera ray, or it turns into loose wires from a high camera | `toon25.py` tube() | seen in crops |
| Look at full-size crops of feet, hands and faces, not only at strips: strips hid all of the faults above | Shadow v2 | first full render passed 14 of 14 programs and still had 7 faults |
| Two heads that will touch: start them apart, close the eyes before contact | Shadow v2 `home` | seen in stills |
| Whoever acts in the next shot stands in this one already | Shadow v2 `grow` -> `flees` | seen in stills |
| Hug on the ground: one kneels, the other runs in, the first rocks back, both breathe. No lift | Shadow v2 `home`, poses `kneeA/B/C`, `runA/B/C` | blind A/B, old against new: 4 to 0; "floats in mid-air" seen 4 of 4 times before, 0 of 4 after |
| A punch in three shots: wind-up (0.3 s), fist on the face held 4 frames (0.3 s), wide with the loser flying through EMPTY space (1.1 s) | Shadow v2 `flees` -> `punch` -> `flung` | seen in frames; A/B in `D:/studio/sh2/p8/pair/result.json` |
| Freeze (hit-stop) only after the arm has arrived: start the swing about 0.15 s before the cut. A freeze in mid-swing shows crossed arms | Shadow v2 `punch` | seen in frames |
| Dodges: turn the body toward where it goes, stay low, one foot planted (slide, dive). Never a jump facing the camera with spread arms | Shadow v2 `left`, `right`, `clock`, poses `slidel`, `diver`, `slider` | three reviews named the old star jump |
| Springs on hands, hips and head give overshoot and settle; switch them off (`stiff`) when a pose must hold | `film.py` follow_through() | seen in frames |
| A helper that is holding something never lets go between cuts: keep it in frame or at the edge, still straining | Shadow v2 `follow`, `two`, `setlamp` | three reviews named the "teleport" |
| One big readable cause (a burning beam) instead of a puff of dust | Shadow v2 `gatefalls` | two reviews could not tell why the sister ran |
| Record the emotional last line on its own, soft, then test it in context at equal loudness | Shadow v2 `s13` | blind listening, 6 rounds in 2 tests: tenderness 8.5 against 3.3, first place both times |

## From the long video "fell up" (2026-12-23)
- What the voice says must be seen: "hand over hand", "fingers are opening", "on her back", "brushing your teeth" were all said before they were really drawn. Read the script next to big stills before the full render.
- A person who lands or sits inside a prop hides it, and it looks as if the prop vanished. Check where the posts stand.
- Rubble falls once. Two shots that both throw rubble look like a jump back in time.
- **Before a reveal, never show the empty place.** Frame the picture before it so tightly that the spot is outside.
- When somebody is spoken to, keep them in the picture or leave their place out of it. An empty floor looks like a mistake.
- A run must end where the next shot starts. Compare the last and first picture of every cut.
- The opening check wants movement above 0.003 in the first half second. Starting inside a jerk (0.0168) beats a slow drift.
- Outside video reviews look at about one picture a second. Check every complaint on real frames: here 4 were real, 4 of the loudest were wrong.

## Lessons from "Superhuman Strength" version 2 and "Fell Up" version 6 (2026-12-23)
- **A limb can flicker in calm scenes.** The drawn people swap an arm or leg in front of or behind the body at one exact depth; breathing alone can push it back and forth. Before the full render run the flip check (example: `studio/blender/fallup/flip_audit.py`) and turn the person 3 to 6 degrees in `shots.py` until it is quiet. Never change `toon25.py` for it.
- **Give every moving prop its own lane.** The car jack rolled along the boy's lane and ended in his shoes and in the kitten. Put a rolling thing nearer to the camera than the people and look from a little higher, then the depth is easy to read.
- **Nothing may appear on somebody.** The kitten jumped onto his head between two shots. If a thing changes place, show the way or let the next picture be the plain result (walks to him, then lies in his arms).
- **Damage stays.** A torn glove, a dirty face or a lost shoe must stay in every later scene.
- **People who talk to each other share at least one picture** of the talk.

## Lessons (newest first)
- 2026-12-23: In the strength engine, pose changes with transition <= .26 s get an automatic anticipation pose that extrapolates backwards and pushes hands and knees under the road; set noant=1 on shots that start on the ground, and get up via a squat (feet pulled in, hands on knees) instead of a kneel. Falls read better as knees -> hands -> belly than one flat dive.
- 2026-12-23: In shots.py a hand grab only snaps the hands; when its weight drops, the hands fall back to the pose's own hands. Release a grip only after the body is already in its next pose, or the hands sweep through the face.
