# Next actions (28 December 2026, 18:10)
The mission in the person's words: studio/swarm/MISSION_2026-12-28.md. Earlier rules still count (CLAUDE.md, no upload, no approval for the person, no private data outside).

## State 2026-12-28 21:10, before the director restarted the PC

- auto12284 (local AI only): scenes, captions, sounds and mix done; step `pack` (title, covers) was running when it was paused. After the restart: start the website if it is not up, then Resume on #/live (check that the page shows Auto12284, not Auto12282).
- FOUND by looking at the finished pictures of s1 (2.4 to 3.1 s): Red's upper body is under the floor. Cause: engine.py tilts lying people along the ground and took the top of the wall beside him for a slope. Changed: `stick/engine.py` (steps above .75 m are no slope), `forms/stick.mjs` resolve (hits the wall from arm's length, thrown back .42 m), `tools/scene_audit.py` ("the head of X is in the ground"). Forms and parts are written again, no form faults.
- PROVEN 21:16: old s1 lowest head -0.68 m and reported; new s1 0.19, s2 0.20, s3 0.53, not reported. (Measured with proof.sh, old version in oldroot.)
- The engine changed, so all scenes are drawn again.
- Later that evening, after the restart: `openOnBlow`, `realHits`, `freeze`, a shake that grows with the camera distance and "nobody stands still" in `forms/stick.mjs`; clearer cover complaint in `forms/finish.mjs`. New measurement: 2 problems left, both in s2. The outdated repair batch was removed (copy: scratchpad bak/batches-correct.json). Vault notes 11 and 12 written.
- The step called "gemini" in inspect is done by the local model here (gemini.json: by "local senses"). Its picture findings for this film were mostly wrong.
- Test `quiet-music-narrator` (tests.json, lib/trial.mjs, test/trial.mjs all good) waits for a calm song. Gabri said "I'll upload one": Create a video > Stickman > My song. When it is there: put {file: song.flac, name, licence, seconds, db: -16} into trial.music.
- Scratch tools and backups: D:/studio/web-data/session-scratch-2026-12-28/.

## Running now
- auto12284, LOCAL AI ONLY. No Claude worker may touch src/films/auto12284 or studio/blender/auto12284. Repairing the programs in studio/local/** is allowed, writing its content is not. Step story = job 1025. All five outside AIs are switched off on the AI Team page (that was the person's wish for this test); switch them on again when auto12284 is ready for approval (studio/swarm/switches-before-local-test.json).
- auto1228 = the Claude-made Short with the same wish, state ready, waits for the person's yes. auto12282 = first local try, paused, evidence.

## Exact next steps
1. Jury: studio/local/forms/jury.mjs (three judges, five questions, shuffled order) is written and was being tried on src/films/auto12284/local/story.pitch.json. The single judge chose pitch 1, where Blue stands behind and in front of the wall; pitch 3 ("He was not laughing. He was holding his breath.") is clearly stronger. If the jury is better, build it into studio/local/agent.mjs in place of the single judge (F.pitch block), let the jury choose again from the same three pitches (remove "best" from story.pitch.json, remove story.draft.json, pause and go on on the website). The choice stays with the local judges, nobody chooses by hand.
2. Watch auto12284 through plan (3 animators at once), scenes, sound, check, preview, up to "ready"; look at the pictures; repair programs, never the film by hand.
3. Development team (Claude subagents, own files each, reports in studio/swarm/work-*.md): live = Live page and hardware numbers (section 27); training = AI Training section, agent memory, skills (20, 22, 23, 28); styles = local forms for Normal and Roblox Style (10).
4. Then: hook stage and 100-point story check before expensive work (17 to 19); hardware benchmarks (3), model benchmarks (8), hearing and seeing (12, 13), failure tests (34), local-only videos of the other styles and a long one, comparison with Opus (33), independent review (35).

## State 18:15
- Three developers (Claude subagents) are at work, see 3 above; they finish with studio/swarm/work-live.md, work-training.md, work-styles.md. Then: put their lines for agent.mjs and film.mjs in by hand.
- New: studio/local/forms/points.mjs = the person's 100-point table with three local judges, built into the story step (F.rate in agent.mjs, at most two improvements, result in src/films/<film>/local/story.points.json). Tested only with fake answers. It counts from the next job on. Open: calibrate with our films whose numbers are known (studio/knowledge/SHORTS_ANALYTICS.json), show the points on the website, same gate for outside AIs, and a look at the first five seconds of the real video (section 17).
- The jury test ran into its time limit once (200 s) because it shares the card with the story writer; repeated with 590 s.

## State 18:14
- The jury is built into agent.mjs (three judges, shuffled order). On the first three pitches it chose number 3 with 15.3 against 13.3 of 50, a small lead, and gave every pitch the same points for "clear". Because the lead had already named a favourite, those pitches were not used again: auto12284 writes three new ones and only its own judges choose. The two earlier local stories are kept in src/films/auto12284/local/story-by-local-ai and story-second.
- The story step was started three times with better programs. Say that in the comparison: the film's content is local only, the programs around it were improved by Claude in between.

## State 18:32
- Live page (work-live.md) and AI Training (work-training.md, AGENT_TRAINING.md) are built and were looked at on the signed-in site. Their lines are in studio/local (who.mjs sends real workers; train/memory.mjs gives verified skills and takes notes of mistakes). They count from the next job on; not yet seen in a real run.
- AI Training: the first lesson waits for the card. No real training was run. Start it only when no video needs the card, read the first exercises before trusting numbers. Missing: comparison with Opus and the ten qualities of section 23.
- Story step of auto12284 (job 1026): small form faults (cover words, leave_done) are now impossible by the form. If 1026 fails for them, press retry: it goes on with the draft.
- Weak places seen in that draft, for the judges to find, not to be repaired by hand: Blue stands on top from the start but is pulled up at the end; "You climb" is said one scene too early.

## State 19:25
- Local forms for Normal and Roblox Style are installed in film.mjs (work-styles.md). Not proven: no real model has filled them, no picture was seen. Missing before a real film: text.mjs must write who and role per line (lips), a Short.tsx for both styles (overlay.mjs knows Stickman only), look at world.py in the engine.
- Stickman checks added after reading the first real plan: lens 0, same place across a cut (chainBad), pull-ups instead of climbing, colours from names, no counter of seconds. The scenes step gets them as faults and the local animators repair them.
- First parallel plan with the real model: six scenes in about 16 minutes with three animators.

## State 19:30
- First local pictures (scenes 1 to 3, first try) were sent to the person: Blue missing, Red hits the air, head cut off. Causes repaired in the programs: wall has "wall side", "wall run", "wall corner"; sceneBad checks people named in the planned picture and hits without a wall. The local animators repair the scenes themselves (job after 1033).
- The hand-made test scene for these places (Claude) is not part of the film.

## State 19:37
- Job 1036: local animators repair scenes 2 and 3 of auto12284, then part b2 = scenes 4 to 6 (Blue on the ground, pull-ups, Blue not in the picture: all found by the checks, the local AI repairs them). Before/after picture of scenes 1 to 3 was sent to the person.
- Camera (stick.mjs): two people above each other are framed from feet to head; people under 16 % of the picture's height are refused. Repairs are saved scene by scene. film.mjs loads the plan through board() so that new spots reach every step.
- The local eyes (scores 0, 4, 10 for similar pictures) are not reliable: measure with programs, look with own eyes, tell the person.
- Next: look at strips in C:/Users/gabri/studio-cache/auto12284/look (newest now-strip-s*.jpg), then join, sound, edit, mix, preview; send the preview video; compare with auto1228; switch the outside AIs on again.

## State 20:20
- New studio/local/forms/stations.mjs: before several animators work, the local AI decides ONCE where everybody starts and ends in every scene (kept in board.json as "stations"). A program refuses: moves up or down the picture does not name, people who touch but stand apart, a climb that is too slow or too fast, somebody who leaves the way in between, falls without a cause. It also works out a timetable for a climb (scratch test climb.mjs: all allowed climbs pass all checks).
- filled() in film.mjs repeats earlier complaints, so the model does not swing between two faults.
- Job 1041 repairs scenes 4 to 6 of auto12284 with it. Scenes 1 to 3 are done.
- Daily production page: waiting agents are shown as waiting. Test produce.mjs now 78 checks. The check of the pause button failed in 2 of 5 runs, 0 of 3 since it waits for the button. Cause seen in run 3: a video at work says "Pausing" until its step has ended.

## Facts to know
- The button "Activate Local AI" exists already (AI Team page, #/team), pressed for real on 28 December at 15:58 and 17:57. The mission text says it does not exist: tell the person where it is.
- The mission speaks of a "supplied transcript" of youtube.com/watch?v=azYE67wWXDs, but no transcript came with it and none is in the project. Only its five principles as the person wrote them are known. Read the public page before claiming more.
- One local agent writes 31 tokens a second, two 38, three 40 together. The model needs about 18 GB of memory and 7.4 GB of the card. Never render, test with pictures or load another model beside it.
- Backups of files changed today: D:/studio/web-data/backup-*-2026-12-28 and the session scratchpad.

## 28 Dec 2026, 22:10
- auto12284: cover step and scene check blocked each other. `forms/finish.mjs` now lets the AI name only moments that exist (it counted seconds of the whole video, not of the scene). `studio/tools/inspect.mjs` waits for a drawing that is alive (before: 3 minutes, then "failed").
- Own calm song: `studio/tools/calm_song.py`, files in `D:/studio/own-music`. "dreamy" is connected to the test `quiet-music-narrator`; it starts with the next Normal or Roblox story made on the website. The director has not heard it yet.
- 22:40: `forms/finish.mjs` settles small cover mistakes itself (same moment twice, words too long, bad names, at most two covers from one scene). `studio/covers/free_place.py` puts the words where nobody stands: they lay on Blue's head before. Tested with the real answers of the local AI and real pictures; the looks at phone size and the title part are not tested yet.

## 2026-12-28, late evening: the pictures of the local AI
- Comparison with the good Stickman films: the local Short was the weakest in colour, background, movement, difference of views and length of a view. The cause was mostly our programs.
- New: `studio/blender/stick/stick_scenery.py` (snow, city, forest, canyon, stones on walls) with own light in `stick_looks.py`; `portrait` and `cuts` in `cinema.py`; `studio/local/forms/director.mjs` (several views in one scene, faces, gaze past the camera, nothing in the way); thinner ink line near the camera; nobody walks through walls; planned cuts are known to `scene_audit.py`.
- New: `studio/tools/film_look.py` measures a whole film. Limits come from good films and held on two more. "longest" is only a hint (one false alarm at a soft cut).
- New: `studio/local/scenes_again.mjs <film>` puts a PAUSED film back to its scenes and saves everything first.
- auto12284 went back to its scenes; the local AI redoes them (job 1071). Story and voice stay. Backup: `D:/studio/web-data/backup-scenes-again/`, `backup-quality-2026-12-28/`.
- Open: put film_look.py into the review step; test copy `zzq` can go when the film is ready; Normal and Roblox forms need the director too.
