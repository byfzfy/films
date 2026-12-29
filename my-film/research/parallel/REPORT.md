# Report: several Claude helpers at the same time

Checked against the files on 2026-12-23, last look at 23:16. Measured results only.

**In one line:** the helpers really work at the same time and the system is on, but **the speed comparison old against new is NOT finished**. Nobody can say yet how much time it saves.

## Asked, state, proof

| Nr | Asked | State | Proof, and what is missing |
|---|---|---|---|
| 1 | Special helpers with one director | Partly | Real run: one animation director, three scene animators, one continuity helper. Some roles from your list are joined in one helper |
| 2 | Scenes shared out | Done and tested | 9 scenes over 3 helpers, each with its own file. Only in a 14 second test |
| 3 | Other work beside it | Partly | In auto12233 titles, plan and voice started together at 21:12. Scenes beside sound and covers were not seen in a real video |
| 4 | Use the PC well | Done and tested | One heavy drawing job at a time, few test pictures at once |
| 5 | Live view of the helpers | Partly | Built from real records. Not on a real iPhone, not in a full video |
| 6 | Retry, resume, no double work | Done and tested | Tested with stand-in helpers: crash, silent helper, broken file, plan limit, restart |
| 7 | Why auto12232 was slow | Done and tested | Answer below. The video is paused at the edit |
| 8 | Before and after numbers | Partly | **Not finished.** "Before" was not clean. The two comparison runs do not exist |
| 9 | Keep the quality | Partly | The cuts are checked by a helper. The quality of old and new way was not compared |

## Why the umbrella video was slow

Animation step of auto12232, 25 scenes:

| Part | Minutes |
|---|---|
| Whole step | 70.4 |
| Claude writing | 16.5 |
| Waiting for programs | 52.9 |
| Not assigned | 1.0 |

- The reason was the test pictures, not the writing and not the final drawing. One Claude did all scenes in a row.
- 128 picture calls took 246.6 minutes added together, because many ran at once and slowed each other down.
- **This is not a clean number.** Our own tests were loading the PC at that time.
- The video also went through five rounds of corrections. Now there are three at most.

## The one real run of the new way

Test `zztinyrun`: 14 seconds, 9 scenes, Roblox Style. File: `research/parallel/ab-zztinyrun.json`.

| Helper | Minutes |
|---|---|
| Animation director: plan, room, people, first version | 9.7 |
| Scene animators 1, 2 and 3 | 3.8, 5.7 and 4.1 |
| Continuity: 8 cuts checked, 5 repaired | 3.0 |
| Whole run | 18.6 |

- 13.6 minutes of scene work were done in 5.8 minutes. **That shows the helpers overlap. It does not show a gain against the old way**, because the old way never made this film.
- Middle use of the PC: processor 62 %, graphics card 14 %, memory 17.1 GB, graphics memory 1 GB.
- Do not compare this with the umbrella video. It is another film, another length and another load.

## What is still slow

- The plan at the start (9.7 minutes in the test, 22.4 minutes in auto12233).
- Test pictures: they need the processor more than the graphics card.
- The voice: 14.5 minutes in auto12232.

## Not finished

- **Actual time saved: no data.** The comparison was stopped at 21:20.
- To start it when the PC is quiet: `bash studio/web/test/ab-quiet.sh auto12232 zznormal,zzblocky,zztiny,zztinyrun`
- Scenes shared out in a full video: not seen yet. auto12233 stopped at the voice before that step.

## Limits

- No full video has been made through the new version yet.
- No test on a real iPhone.
- Nobody heard any sound. It was only measured by software.
- Gemini has no credits.
- The Roblox terms pages could not be read. The rules for monetised videos are unconfirmed.
- The middle of some long reference films was not seen.
