# CONTINUITY: every cut of auto12242 (2026-12-24)

Looked at as pairs (last picture > first picture), and the changed scenes as strips. Nobody listened to the song; the sync is measured.

| Cut | Result |
|---|---|
| open > smile | fits: shadow left behind him, he kneels, red light goes on |
| smile > zero | fits: smile stays, he sinks further |
| zero > d1run | fits: the lamp inside the golden piece leads to the hill |
| d1run > d1far | fits: same place, he lies the same way, head right |
| d1far > d20bed | fits: new day, new place |
| d20bed > d20foot | fits: match cut on the new shoe |
| d20foot > d50offer | fits: cold to warm |
| d50offer > d50out | fits: small jump in time, controller now on the table, shoes in the right hand |
| d50out > d80rain | fits: blue door to blue street, shoes now worn |
| d80rain > d80fog | fits: same framing on purpose, the run goes on |
| d80fog > d80wind | fits: same framing on purpose |
| d80wind > d80rest | fits. Repaired in d80rest: his breath was a grey disc, now half as big |
| d80rest > d100 | fits: road to summit |
| d100 > asleep | fits: gold to cold morning |
| asleep > phone0 | fits: next morning, he sits where the bed stands |
| phone0 > cold | repaired in cold: it began in a different, dark red room light. It now begins in the light of the opening (zero) and then turns cold |
| cold > whisper | repaired in whisper: he was folded on the floor and suddenly knelt upright. He now starts folded and lifts his head; the shadow keeps its full smile; its breath is smaller |
| whisper > tobin | fits: small jump in time, he has picked the shoes up |
| tobin > bin | repaired in bin: the shoes jumped from above the bin to behind it. The arm now goes on from where it was |
| bin > piece | acceptable, see below |
| piece > grip | fits: from the hill back to the hand |
| grip > breath | fits: he has turned to us, shoes still in the right hand |
| breath > laces | repaired in laces: the golden room was suddenly blue again. The wall behind him now glows gold, the shadow stays in the dark half |
| laces > drop1 | fits: shoe to shoe |
| drop1 > start | fits: same place, the rings lead to him |
| start > drop | fits: shadow at the same place, foot lands on the drop |
| drop > ground | repaired in ground: same size and angle as before (jump cut). The camera is now closer and more from the side, he fills the picture |
| ground > puddle | fits: closer still, to the shoe |
| puddle > side | fits: close to wide |
| side > orbit | fits: from the side to the front, same size but clearly another angle |
| orbit > shoulder | fits: we end behind him |
| shoulder > climb | fits: hill in sight, then on the hill. Repaired in climb: a grey breath disc floated beside his head, and the sunrise had a hard edge at the left. Both are gone |
| climb > stride | repaired in stride: his fist looked like a second head at his hip. New camera, now shoes and legs only |
| stride > climb2 | fits: close to wide, from behind |
| climb2 > lamp | fits: the lamp comes nearer, then the picture of Day 1 |
| lamp > past | fits: he has run past, so the two change sides; the lamp and his direction keep it clear |
| past > day1 | repaired in day1: the sky jumped from night to pink. It now starts in the same night and the sun comes up during the scene |
| day1 > ridge | fits: gold light goes on; the camera turns to his front |
| ridge > land | fits: same light |
| land > open (the loop) | fits: gold pieces fill the picture, then the golden number breaks |

## Still not perfect
- **bin > piece:** the golden piece would already have to be visible in `bin`. Tried it: it covered his feet and took the eye away from the shoes, so it was taken out again.
- **Light names:** scenes without their own `look` are drawn in the general `night` light, not in `roomdark`, `denwarm`, `roadrain` or `hilldark` as PLAN.md says (the engine picks the standard light before world.py sets its own). All animators worked with those pictures and they fit each other, so it was left. Whoever repairs the engine changes the light of about 18 scenes of this film.
- **cuts measure** still lists jumps in place and light. They are the changes of day and place, the three Day 80 mornings, and running that goes on further along the road.
- **music:** all 39 cuts sit on a beat, the turn is 4 ms from the drop, and nothing is named as beside the beat any more. Moved together with the movement, the camera, the effects and the sounds in sound.json: the fall in `d1run` to beat 11, the blows in `cold` to beats 41, 42 and 43 (three instead of four, the fourth would have been on the cut), the landing in `orbit` to beat 71, the step in `ridge` to beat 91. The cuts around them were measured again and the four scenes looked at as strips: they still fit.
- `compare` stops with "quiet is not defined" (known, tasks 26 and 27). Before and after were compared with the sheets and strips instead.
