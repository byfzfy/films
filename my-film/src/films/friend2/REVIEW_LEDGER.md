# Review of the preview, 2026-12-26

**Who looked:** an independent reviewer who did not make the film (pictures only), then Claude (pictures only). **Gemini was away. Nobody has watched the film as a moving video, and nobody has heard the sound.** This is not a Gemini review.
**Score of the reviewer: 6.5** (before these repairs; no new score exists).

## What the review said and what was done

| Second | Fault | Done |
|---|---|---|
| 18.9 to 20.6 | The rock falls past at the edge of the picture, the proof is weak | **Fixed.** Camera nearly from the front, rock comes down beside the lamp, over the place where he hung. Rope on it twice as thick, cut end whips towards us |
| 16.0 to 16.6 | Gold hardly falls | **Fixed.** Camera stays with Blue. Gold shrinks to about half his size and reaches the light |
| 27.5 to 29.8 | Hands never meet, the knife draws the eye | **Fixed.** Hands close at 29.0 s and hold. Knife is in the belt |
| 15.0 to 16.0 | Blue seems to look at Gold, caption stays too long | **Fixed.** Head turns from the fog to the rock. Caption ends with the cut |
| 2.3 to 4.6 | Wide picture stands still, crack too small | **Fixed.** Push to the crack, Red and Purple, about 1.6 times as large |
| 23.0 to 24.6 | Climb: no stones under the hands, knife in the hand | **Fixed.** Knife in the belt, a stone for every hold |

## Found by looking ourselves
- `boots` (4.6 s) showed no damage: the crack at the side of the rock is now in the picture and grows. Fixed.
- `rise` (6.9 s): bigger stones fall past Gold while he begins to hope. Fixed.
- The six views of the edge: first picture (a strand bursts), wide (crack), boots (crack, stones), Blue's knees (crumbled rope, his look to the rock) and from below (one strand left) show the edge and its damage. Beside Gold in the air (`rise`) the edge itself is **not** seen, only what falls from it. His body goes from fear to hope to disbelief. Only the snap repeats the first picture.
- Small sound added where the hands close; the mix was made again (measured -14.9 LUFS, peak -1.6 dB).

## Left, and why
- No words from 3.2 to 13.9 s and from 15.1 to 23.0 s: few words and silence were asked for.
- `he > snap` is reported as a jump cut. One is seen from below, the other from above.
- `climb > lamp`: they stand, then sit. A wanted small jump in time.
- `heads`: heads high up and much empty wall for 1.1 s. A breath after the blow.
- Camera of the last picture: kept for the loop, so Gold's face is hidden and a dark wall stands at the right.

## Different from the person's text
- "with the knife turned away": the knife is in the belt, blade down and back. It can be seen in the climb; in the last picture Blue's body hides it.

## Checked
- `data`: 0 movement warnings, 0 joint problems. `check --quick`: 0 problems, 18 smaller remarks.
- `music`: 19 of 19 cuts on a beat, the turn 2 ms from the drop. The song jumps where the video starts again.
- Before and after were compared for six scenes; strips of the changed scenes and of land, lamp, hook and heads were looked at.

## Still to do
- Draw the preview again. `world.py` was changed, so **all** scenes are drawn new.
- Then look at the captions on the new pictures, above all HOLD ON! at 2.7 s, and listen once to the whole film.
