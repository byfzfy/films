# Review of the preview, 2026-12-26

**Who looked:** an independent reviewer who did not make the film (still pictures only, no sound), then Claude (still pictures only). **Gemini was away: nobody has watched this preview as a moving video. This is not a Gemini review.** The song points come from a listener who heard only that part of the sound; nobody has heard the new mix.
**Score of the reviewer: 7** (before these repairs; no new score exists).

## The five weak places

| Second | Fault | Done |
|---|---|---|
| 256 to 262.5 | His body is half transparent under the hole | **Fixed.** He and the camera stand 0.6 m nearer than the light shaft (`current`, `pull`). Same fault at the start of `columns`, fixed too |
| 294 to 311 | Swimming without words, the distance is never shown | **Fixed.** About 4 s of swimming replaced by two new scenes: `adrift` (Juno near us, he small behind her) and `gap` (both in one picture). `dark` is a short arc, so he no longer changes direction |
| 322 to 323.2 | Hands part at LET GO OF | **Fixed.** Hands stay closed through `letgo` and `cold`, his other arm goes round her |
| 338 to 346 | Juno's arms fold wrongly, the turn is missing, grey breath | **Fixed.** New lying poses, new scene `turn`, no breath in `pushup` (hers) and `again` |
| 246 to 248.7 | The fall is one small wide picture | **Fixed.** New near scene `drops`; `runs` starts in full run |

## Arms and legs
`juno`, `hides`, `ache`, `six`, `pushup`: all five were really wrong and are repaired (what exactly: `critic.json`). Looked at again on the sheet of moving limbs or on strips.

## One thing better: hands that hold things
- Looked at cup (98 to 110 s, 364 to 374 s), notebook (45 to 50 s, 199 to 222 s) and glove (285.8 to 288.2 s). Hands are on the edges, both arms are in the picture, the glove is pulled off with the other hand and stays in it until it is thrown away.
- Not good: in `page1` his fingertips went into the paper. **Fixed**, the hand lies on the page.
- Not perfect: at 286 s the pulling hand sat behind the glove (repaired in round 2, see below). At 204 s the glove covers part of the left page.

## Points about the song
The song and its levels were not touched. Only effects and background in `sound.json` were changed.

| Second | Point | Done and why |
|---|---|---|
| 288 | No sound of dipping and jerking | Real. First dip 6 dB louder, a small dip added when the right hand goes in, the jerk 4 dB louder |
| 292 | The plunge is buried | Real. A dull body hit and a low whoosh under water added, second splash 3 dB louder. Song level left: it is the person's |
| 293 | No water to hear | Real. Underwater bed 5 dB louder, two slow muffled strokes in `columns`, one in `gap` |
| 298 | Nothing for the shaking hand | Real. A low heartbeat starts when the hand begins to shake (`shaking`) |
| 300 | Song too loud and flat | Left. That is the music list, which is not mine to change |
| 306, 311 | Closing slab and pain are buried | Real. A low scraping of rock before the slab closes; the pain hit 3 dB louder, with moving water |
| 314 | The song fades mechanically | Left. Music list |
| 316 | Nearly silent after the grip | Real. Underwater bed 4 dB louder, water moves when he pulls her close |

**Music moment:** the song still starts at `gloveoff` and breaks open at `dive` 1.2 s; `dive` and `grip` start where they did. Between them the lengths changed: `columns`, `shaking` and `dark` are shorter, `adrift` and `gap` are new. The cuts there were not measured against the beat again.

## Other changes
- Sounds of the fall moved from `crack` to `drops`; steps in `runs` set new by eye from the pictures.
- Length of the film and the times of the words are unchanged.

## After this review: Gemini saw a newer preview (evening of 2026-12-26)
The first lines above were true when they were written. Later Gemini did watch a newer preview (`audit/gemini.json`, with the full sound). These of its points were in scenes of this step and are repaired since, looked at on strips only:
- `letgo`, `cold`: his head covered hers. Now the two heads are beside each other, the hands stay closed.
- `current`: the pencil crossed his knee and the glove. Now it comes from below and slides past under the glove.
- `runs`: his foot was too near the hole. His way is 0.45 m nearer to us now. The camera also jerked in the first pictures (own fault of this step) and now goes along evenly.

Seen twice by Gemini and **still open**: `beg`, `pocket`, `fourout`, `rain`, `notwarm`, `feel`. It also gave smaller single remarks (`dive`, `gloveoff`, `weak`, `farlight`, `knock` and others). Noted as a task.

## Repair round 2 (night of 2026-12-26)
**Who looked:** Claude, still pictures and strips of the changed scenes and of the scenes before and after them. Nobody has watched it as a moving video, nobody has listened.

**Cause of both arm faults:** in a pose, `el` = where the elbow points, and y PLUS means outwards for BOTH arms (the rig mirrors it). The first repair had written a minus for the right arm, so the elbow was pulled into the belly.

| Scene | Done |
|---|---|
| `hides`, 86.6 s | `r4_side` and `r4_past`: elbow outside beside the ribs, the hand passes close to the hip, there and back |
| `ache`, 193.2 s | `b13_hold`, `b13_hold1`: elbow behind the back line to the end, less bent forward, the bare hand comes to the glove |
| `pocket`, 194.8 s | Starts with the same pose, no yellow in the cuff. `r2a_EL` had the same wrong sign: his arm now goes behind his back with the elbow outside. This changes the pose for the whole scene |
| `gloveoff`, 285.8 to 288 s (one thing better) | The decision was not kept: the pulling hand lay behind the glove, and the glove then seemed stuck through that forearm. Now the bare fist closes round the tip of the glove, the glove comes off and hangs from that hand until it is thrown away. The times are the same |

Cup (`cup`) and notebook (`porch`, `longer`) looked at again and left: hands are at the edges, both arms are in the picture. Weaker there: in `longer` the glove covers a corner of the page while he turns it.

**Measured again:** quick check and all cuts. No new line for `hides`, `ache`, `pocket`, `gloveoff` or the cuts next to them. The command `compare` refused ("nothing has changed"), because the website had already drawn the new pictures. Before and after were compared with strips and with the pictures of 193 to 196 s instead.

**Points about the song:** the same eight points as in the table above. What effects and background can solve was done in the first round, so `sound.json` was not touched now. More effects on top would fight with the song. 300 s and 314 s are the level and the fade of the song itself: music list, not changed. No scene of the music moment has another length.

**Not touched, because it was not asked in this round:** the check still lists 19 problems, among them `white`, `fourout`, `sandwich`, `beg`, `eggs`, `weak` (seen twice by Gemini) and captions that come about 0.5 s late.

## Repair round 3 (night to 2026-12-27)
**Who looked:** Claude, still pictures 0.1 s apart, the sheet of moving limbs, and strips of `farlight`, `pushup` and `slip`. Nobody has watched it as a moving video, nobody has listened.

**`pushup`, his near elbow, 339.7 s: fixed.** Cause: the pose `b25_yd` had no elbow direction, so the elbow turned from straight down to straight up in one short change. His shoulder did not sink, because he straightened his back at the same time.
- `b25_yd`: elbow low and outwards while he pushes; he stands 0.11 m further forward.
- `b25_yhang`: reached in 0.95 s instead of 0.7 s, so the elbow goes low, level, up over about 0.3 to 0.4 s.
- His height: one even way down from 1.62 s to the end of the scene. It ends at the height where `slip` begins.
- A first try made yellow patches in the frost on his arm (a sudden stop squashes the body, and the skin comes through). The even way down removed them; at 340.0 s one tiny speck at the wrist is left.
- Still there: the check says his elbows "may bend backwards" at the end of `pushup` and in `slip`. That is the raised elbow while he hangs on the edge, the same end pose as before. The reviewer asked for the rise, so it stays.

**Neighbours:** `farlight` and `slip` were not changed. The cut to `slip` fits: same pose, same height. The quick check has no new line for these cuts.

**Before and after:** the command `compare` refused again ("the code has not changed since the newest pictures"). The old and new limb sheets and strips were compared instead.

**One thing better (cup, notebook, glove):** looked at `cup`, `good`, `porch` and `gloveoff` again. Hands are at the edges, both arms are in the picture, the glove comes off by its tip and stays in the other hand until it is dropped. Nothing changed. Weaker: in `good` the cup is behind Juno's arm for a moment while it changes hands.

**Points about the song:** the same eight points as in the first table, nothing new. 288, 292, 293, 298, 306 and 316 s were answered with effects and background in round 1; more on top would fight with the song. 300 s (too loud) and 314 s (the fade) are the song itself, which is the person's. `sound.json` was not touched, and no scene of the music moment has another length.

**Length of the film and times of the words:** unchanged.

## Left, and why
- `turn`: the check says she floats for 0.6 s. Looked at: hands, knees and feet are on the ice.
- `drops`: the check says her foot goes into the ground. That is the fall through the hole.
- `slip`: her lower leg fills the right edge as a green bar, as before. It shows that she lies out of reach.
- `rain`: his head still covers part of hers (task 87). `drying`: the line Tired is missing (task 85). Captions after a pause come up to 0.55 s late (task 86).

## Repair round 3, second pass (2026-12-27, evening)
**Who looked:** Claude read `critic.json` and this ledger only. **No pictures were looked at in this pass:** it was allowed to use file tools only, and making or finding new strips needs a render or a command. Nobody has watched or listened.
- `critic.json`: every entry marked "wrong" already has a "done" (round 3: `pushup`, his near elbow, 339.7 s). No new entry was opened, so nothing in it was changed. No "left" was written, because that needs a look at the pictures.
- No scene, pose, sound or time was changed. Length of the film, times of the words and the music list are unchanged.
- One thing better (cup, notebook, glove): not looked at again in this pass; the last real look is the one in round 3 above.

## Still to do
- Draw the preview again (no render was started in this step), then watch it once as a video and listen to 285 to 327 s.
- Look at strips of `farlight`, `pushup` and `slip` (338 to 343 s) to confirm the round 3 elbow fix, and at `cup`, `good`, `porch` and `gloveoff` for the holding hands.

## Codex follow-up, 27 December 2026
Reviewed the existing production render made after the elbow change. See review-samples/overview.jpg and elbow-grid.jpg. In frames sampled every 0.1 seconds from 339.2 to 340.3, the near elbow remains below the upper arm as the other figure moves onto the ice. No upward flip seen. Also checked four frames each of cup, porch, gloveoff, farlight, pushup, slip and good. The notebook transfer and glove movement read clearly at that scale. The far figures are small. This was a frame review only. No claim of a full playback or listening pass. No scene changes. Caption timing still requires the separate technical check.
