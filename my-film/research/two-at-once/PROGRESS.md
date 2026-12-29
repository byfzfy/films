# Two videos at the same time: progress

Order from the director: BRIEF.md (2026-12-24, about 18:30).

## Done
- 18:58 installed live, backup `C:/Users/gabri/studio-cache/backup-versions-2026-12-24-1858`. The long film `everything` went on drawing (job 338), the Short `auto12243` began by itself at 18:59.
- `studio/web/lib/share.mjs`: how many videos (setting `films:max`, 2), fair places for agents, queue for the graphics card, short jobs first, a long drawing makes room (setting `share:yield`), less work when the PC is short, closed files.
- Changed: `crew.mjs`, `make.mjs`, `bench.mjs`, pages Agents and Create.
- Bug found by the test and repaired: a drawing that was asked to make room could look like "stopped by the person", because an old copy of its row was read.
- Tests: `node --no-warnings studio/web/test/two.mjs <folder> seats|card` (stand-in agents and drawing), all good. `test/crew.mjs` all good. `test/make.mjs` has the same two old failures as before.
- Arm measuring switched on 18:29, `everything` checked: no arm or leg faults in 156 scenes.

- 19:02 The website answered in 3 to 6 seconds while the long film was drawn (old fault: it asked the disk for each of 16,491 pictures several times a second). Now 0.14 to 0.53 seconds.
- 19:05 / 19:07 The website and the helper programs share one count of the missing pictures, and a number that belongs to older files is never used.
- 19:11 A video that waits says what it waits for ("Waits for the graphics card, then: recording the voice").
- 19:13 Preview of the long film finished: 549.7 s, 16,491 pictures, 30 a second, no black or frozen part found, no silence over 4 s, -14.8 LUFS, peak -2.6. Copies for the director in `out/everything-watch/`.
- 19:16 Fault seen in the real run and repaired: the Short's voice (2 min) had waited since 19:07, but the check of the long film (15 min) got the card first, because a request was forgotten after 5 s. A request now keeps its place 45 s, and a voice may run next to the check of all scenes when 5.5 GB on the card and 8 GB of memory are free. The voice began by 19:17, right after the install. Test: `node --no-warnings studio/web/test/line.mjs studio/web` (6 s; the version before fails 3 of its checks).
- Real agents of the Short (jobs 340 and 341): the files of `everything`, the stick engine, the base engine and the render programs were closed to them (read in their start files).
- Tests on the final code: two.mjs card and seats (19:13), crew, match (41 of 41), projects (61) good. These use stand-in agents and a stand-in drawing: they prove the order of work, not speed. limbs.mjs was NOT run again: it only runs in a full copy of the project with all files of auto12242, and its code did not change.

## Measured
- Preview of the long film alone: 7.09 pictures a second (18:36), 6.97 (18:55).

- Recording since 19:03 in `measure.jsonl`, with picture counts since 19:09.

## Running in the background (assistant's session)
- `speedtest/watch-preview.mjs`: says when the preview of the long film is ready. Then: technical checks, small copy to the director, phone message.
- `speedlab/try4.py 3:opengl 3:vulkan 3:opengl 4:vulkan`: starts by itself after the Short's voice, holds the graphics card about 10 minutes. Vulkan is NOT switched on without the director's yes, and then only for Stickman or this film.
- `speedtest/record2.mjs`: measures until 25 minutes after the Short is ready.

## Open
- Speed of the long film while the Short animates; work of the Short done during that time.
- First real "makes room" during the final drawing.
- Faster drawing (Vulkan), only when Blender is quiet.
- REPORT.md

## Back to the old way
Set `films:max` to 1, or copy the backup back.

## 2026-12-24, 20:40: the long film stopped, cause found and repaired
- `done()` in `lib/make.mjs` asked only `skip()` for steps that can be left out. `critic` and `proof` said "not left out", so they never counted as finished: the reviewer of `everything` ran again and again from 19:21 (first good report) to 20:37, and `fix` never began. At 20:37 it was out of tries over four repeated sentences in the report. Repaired, lasting test in `test/line.mjs`.
- `lib/limbs.mjs` now names all incomplete answers at once, not one for every try.
- Continued at 20:40 with "retry": step `fix` runs, nothing was drawn again, nothing lost.
- My own drawing test (try4.py) held the card 19:32 to 19:46 while the preview waited. Partial numbers, not controlled: opengl 163 pictures in 154 s, vulkan the first 163 in 207 s. Vulkan stays off.
- Music: `sound.json` "music" is a list of two moments (mix.py knows lists since today, old films bit for bit the same). Cue maker and measuring scripts: `C:/Users/gabri/studio-cache/musiclab/` (cues.py, lab.py, hear.py, guard.py).
- For the speed report: these waits (75 min reviewer loop, 13 min my test) are not the speed of the new parallel work; say them separately.

## 2026-12-24 20:55: the first comment (asked by the director, not part of this request)
- Why it was missing: the site only had a "copy" button, no step ever posted the comment.
- Now: `lib/firstcomment.mjs`. The upload window shows the exact words with a tick; they are posted once when the video is public (looked at every 2.5 minutes). Test: `test/firstcomment.mjs`.
- Pinning: no pin function found in YouTube's API documents, so the site gives a button that opens the comment. The comment of 8-EwIr0J2YE was posted by the API and pinned in the director's Chrome at 20:50.
- Not tested with a real upload yet. Autopilot (off) posts no comments. Undo: backup-versions-2026-12-24-2053.
- 21:xx, the director said yes to automatic pinning after every upload: `sources.mjs pinComment` + `firstcomment.mjs pinNext`. Same Chrome tools as the transcript reader, nothing new allowed. Pinned only counts when the reloaded page shows it. Three tries, then the person is asked. Chrome closed or Claude limit costs no try. Tried on a practice page (3 right presses, 79 s) and read only on 8-EwIr0J2YE (0 presses, 191 s). Real pinning on YouTube by the site itself: first at the next upload. Autopilot (off) now posts and pins too.

## 2026-12-24 22:28 to 22:40: the long film stopped before full quality
- Reason: the independent reviewer still saw the phone hand go into the face (scene passlamp). The stop was right.
- Repaired: phone hand follows the chest (`_one_arm`, freearm number 2); shadow stops before the window light (zero); the hand picks the phone up from the face (checkn, pose fx_feel). Backup: `C:/Users/gabri/studio-cache/handfix/backup/`.
- The first comparison is kept as `src/films/everything/critic_proof_1.json`; a fresh reviewer compares again.
- New for every film: faults left after the comparison go back to repair by themselves, three rounds at most (`critic.mjs` again, `make.mjs` settledStep, test `test/again.mjs`, 13 checks good). Installed 22:36, backup `backup-versions-2026-12-24-2236`.

## 2026-12-24 23:58
- REPORT.md written. Short auto12243 is ready for the director to look at (preview, version after the repairs). Long film: second comparison good (all 5 moments better, all 7 movements right), final drawing since 22:52.
