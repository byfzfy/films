# Project controls and three animation styles: progress
- Request: `BRIEF.md`. Rules for helpers: `RULES.md`. Backup of the website before: `D:/studio/backups/controls-2026-12-23/`.
- Work copy: `studio/web-next`. Order: A project controls first, then B styles. Install both parts separately.
- The speed test old way / new way was stopped for this work (21:20). Start it again when the PC is quiet: `bash studio/web/test/ab-quiet.sh auto12232 zznormal,zzblocky,zztiny,zztinyrun`.
- Style keys everywhere: `normal`, `stick`, `blocky`. Stickman stays closed until `studio/blender/stick/ready.json` says ok.
- **21:35 New master document** `MASTER.md` (word for word). Playwright in `D:/studio/tools/playwright/watch.mjs` (invisible Chrome, no sign-in). Watch notes: `watched/`. Helpers: Stickman engine, Normal (Miko), website styles + Create + 12 daily ideas, watcher MindFrame, watcher Day One/Varkyn/Becker, watcher Niko/Ricks/SensBlox/SATE. Main session: project controls.
- Controls: `studio/web-next/lib/shelf.mjs` (decisions, guards), `lib/projects.mjs` (cancel, Trash, ...), `app/manage.jsx`.

## 2026-12-23 22:05 Project controls: built and tested, not yet on the live website
- Backend `lib/shelf.mjs`, `lib/projects.mjs`, routes in `server.mjs`; interface `app/manage.jsx` + `manage.css`, used in Home, the queue, Live, My Videos (Projects, Archive, Trash).
- `test/projects.mjs` 59 of 59 (throwaway projects, website restarted 4 times, all other projects compared before and after). `test/projects.mjs . render` 22 of 22: a real Blender render stopped in 2.5 s, no program left.
- Buttons pressed in a real page: phone 375 (25 checks, the swipe was a simulated touch in a browser, no real finger) and PC 1440 (21 checks), all good. 320 px looked at. Not tested on a real iPhone.
- Tests run on a still copy (`bash studio/web-next/test/frozen.sh p1` -> `studio/web-t-p1`), because the website restarts when its code changes.
- `test/projects-look.mjs 4888` = a website with throwaway projects in every state.
## Gemini has no credits left (seen 21:18)
- auto12233 stopped at the voice because of it. `studio/voice/narrate.py` now goes on with the take that measures best and writes `voice_choice.json` ("nobody listened"). Tested on a copy: works. Against 4 older films where Gemini did listen, the measured choice agrees only loosely.
- `studio/tools/review_rounds.mjs` writes `NOT_WATCHED.md` instead of stopping; `make.mjs` (web-next) tells Claude that nobody watched. Backups: `D:/studio/backups/gemini-away-2026-12-23/`.
- The person can press Try again on auto12233. Not pressed by me.
## 22:20 More proof for Cancel, and Gemini away finished
- `test/crew.mjs . cancel`: three agents at once stopped in 3.4 s, stay stopped after a restart, Continue works. `test/projects.mjs . render`: the same render starts again after Cancel. `... render voice`: a real voice recording cancelled twice (28 of 28).
- Live website: `make.mjs` + `create.jsx` say "Nobody listened / Gemini did not watch" on the approval page and to Claude. Backup `D:/studio/backups/gemini-away-2026-12-23/web/`.
- `test/frozen.sh` must copy every root file (improve.mjs was missing: the improve test failed only because of that; now 50 of 50).
- After the styles helper is done: `frozen.sh final`, run every suite on that one copy, install that copy.
## MindFrame study finished
- `watched/STICKMAN.md`: all 26 Shorts (a picture every 0.5 s, 20 bursts from 17 Shorts). Main session read parts 1 to 7 and looked at 4 of the frames; not every number was checked again. Skills written: stickman-storytelling, stickman-retention, stickman-competitor-research.
- The watch tool that hides YouTube's page text now lives at `D:/studio/tools/playwright/watch-clean.mjs` (the skill points there, the copy in studio-cache may go at cleanup; the new path was not run yet).
- Old suites on the mixed copy: remote, match, research, refs, mastery, crew passed. live 28 of 29 (graphics memory not free after a render, helpers were probably using the card). edit ran out of time. Rerun BOTH on the final frozen copy with nothing else running.
- To do at the end: `stickman-rivalry-shorts` still says stick figures are not used any more; lessons have no category for a style; Alan Becker still open in STICKMAN-2.md.
- Still running: stick engine, Normal style, website styles, two watchers.
## Day One, Varkyn, Alan Becker finished
- `watched/STICKMAN-2.md` + `watched/timing.json` (112 counted values, 14 guesses, marked one by one). Main session checked that the file loads and read the notes; the counts themselves were not repeated.
- Not seen: middle of the eight long Day One films, endings of four of them; no sound heard. `B1J6Ou4q8vE` is the film Animation vs. Math, not a lesson; real lessons used: 2y6aVz0Acx0, jggdbxTJPG4.
- Engine builder (a7853ba676dfac885) was sent the timings.
- Cleanup later: C:/Users/gabri/studio-cache/watch/{dayone,varkyn,becker,tool-s2}, show.py, sheet.py, the lists.
## Niko, Ricks Clips, SensBlox, Sorry About The Ending finished; block effects built
- `watched/NORMAL-MORE.md`, `watched/ROBLOX.md` (part H = packages). Skills blocky-storytelling, -competitor-research, -audience-retention have short additions. Undo copies: C:/Users/gabri/studio-cache/watch/_skills-before-roblox-watch.
- Built by the main session: `studio/blender/blocky/fxmore.py` (water, wave, under water, lava, band, crack, fire, steam, dust, glow, stream, lightning, on= person). Test film `zzblockyfx`, pictures looked at as stills and as strips (wave, crack, trail). engine.py got one line (the finger print of a film that imports fxmore), backup D:/studio/backups/blocky-fxmore-2026-12-23.
- Not built from the list: map view with two sides and flight, pairs of sets, dissolving person, cut-open house, walking crowd, swimming.
## Website: ready to install, waiting for two suites (~23:10)
- LIVE fix: `generate` in studio/web/server.mjs lost `animation` (backup D:/studio/backups/generate-style-2026-12-23). auto12232 and auto12233 were both started with Generate for me BEFORE the fix, both are Normal: nobody can say whether another style was picked. Told/tell the user.
- Install candidate: `studio/web-t-final2` = web-next. On it: projects 59/59, presses PC 21 and phone 25 good. On web-t-final (same but projects.mjs copy fix): run 82, match 41, research 42, refs 36, mastery 26, improve 50. OPEN: edit + live (task on web-t-final), remote (needs more than 114 s).
- Decision: install the website now with Stickman still closed ("Not ready yet"), so the controls and the twelve ideas at 4:00 are there; Stickman opens later with ready.json. After the website copy the three files of research/controls-styles/tools/ to studio/tools/.
- Later: new picture style-stick.jpg, knowledge/index.json entries for new skills, CHATGPT_INTEGRATION.md `animation`, keep zzstickdemo (example in the registry).
## Website INSTALLED 22:46 (from studio/web-t-final3, equal to web-next and live)
- All suites on the frozen version good: run 82, projects 59, crew, styles 237 (sandbox), research 42, refs 36, improve 50; on the freeze before (only engineBad line differs): edit 50, live 29, remote 51, match 41, mastery 26, presses PC 21 / phone 25.
- engineBad now uses the style saved with the film; every real film passes the engine check.
- Backup: C:/Users/gabri/studio-cache/backup-web-2026-12-23 (web, tools, studio.db, makes.json). Back: copy web/. over studio/web/ and tools/ over studio/tools/.
- Real projects unchanged (makes rows compared). normal-* skills say that the base-next keys exist only in base-next films.
- NOT proven: a real Claude turn with the new prompts; first real run of twelve ideas is 4:00 on 2026-12-24. No full video in any style through the new version. No real iPhone.
- zz* test films of the helpers are visible in Home/Live: do not press; clean up at the end (keep zzstickdemo).
- Next: Stickman helper + Normal helper reports -> look at real clips, six combinations, ready.json, new style-stick.jpg, decide base-next.
- 22:55 Home cards always said Normal (queue() sent no style): fixed live and in web-next, with a test in styles.mjs.
## 23:10 eight helpers at once (director: "Use a lot of user agents to speed it up"), notify the phone when everything is done
- Running: stick builder a7853ba676dfac885, normal builder a85a8540ab9a75f7d, stick reviewer a39919d635648a778, normal reviewer ae13e20abc9fbcd62, website leftovers aa6ada46baa5654f5 (only one that edits web-next; also base-next switch with ready.json, card picture), ideas test a376e69bf4ab89839, four combinations + base-next run a08063de81bcdaaaa, reports a1f5fefa0e814ab1b.
- Main session saw both stick previews: wide strong; tall has 4 points (cut off rivals, thin torso, same jumping, rope), sent to the builder. No faces = on purpose (reference).
- auto12232, auto12233 and strength have film.py AND shots.py from base: they keep base.
- 23:20 CastFilm.tsx: captions of WIDE films are inside the picture now (stills: wide seen, tall byte-identical). Backup D:/studio/backups/castfilm-2026-12-23.
## 23:35
- LIVE fix 23:24: step "watch" never counted as finished for Shorts with rules 3+ (it would have repeated for ever). One line in lib/make.mjs, proved old false/false/false, new false/false/true; run 82/82 (one unrelated check failed once under load, good when run alone), crew good, improve 50. Backup D:/studio/backups/generate-style-2026-12-23/make-before-watch.mjs.
- Reports written (a1f5...): research/{studio-upgrade,roblox-style,parallel,controls-styles}/REPORT.md; fill "TO FILL IN" at the end.
- Normal review: base-next better in 12 of 14 points, not yet the default: (1) breath/drops/lid/leaves (builder), (2) scene_audit knows `ride`, parts.py allows people2 acting2 props2 camera2 places2 (DONE by main, planted fault still found; backup D:/studio/backups/base-next-tools-2026-12-23), (3) website switch by ready.json (website helper), (4) a small full run tall and wide (combination helper).
- Two more helpers: a523565dc52473e83 Roblox abilities (more.py), ac7c06d264e4d0169 small gaps (qc captions, MindFrame profile, press test, notes).
- 4:00: PC never sleeps on mains; the task does not wake a sleeping or switched-off PC.
- 23:40 Known weakness, left on purpose: base/film.py does not notice changes in rooms/{home,kit,__init__}.py, toonrig.py, lib.py, paint.py (old pictures would be used again). Those files are frozen; adding them would make auto12232, auto12233 and strength draw everything again. RULE: never edit them while a base film is half drawn. base-next (+lib.py) and blocky (+kit, toonrig, toon25) are being fixed by their helpers.
- Four combinations (Normal and Roblox, tall and wide) reached a finished preview and one second at full size with 60 fps (report follows).
- 23:50 Twelve ideas PROVED with the real Claude on a private data copy (10 min, 12 ideas, four per style, no errors; YouTube search was a stand-in with saved videos, Studio was left out on purpose). Three fixes from it are LIVE and in web-next (lib/daily.mjs 46, 65, 87: reason of a failed style, watched notes reach Claude, no ideas without a voice). First run by the clock itself: 4:00. Cleanup: C:/Users/gabri/studio-cache/dailytest + the listed ro*.mjs, hash.sh, before/after*.txt.
- 23:50 Small gaps closed (ac7c...): qc.py + tools/caption_check.py find captions outside the picture (active for live productions; hidden or cut on the timeline = only a hint), MindFrame profile in competitors.json, web-next/test/press.mjs (phone 42, PC 38 good, pause and archive for several), sky sentences and notes corrected. Backup D:/studio/backups/gaps-2026-12-23. Website still has to show the hints (sent to aa6a...).
- At the end: correct controls-styles/REPORT.md lines 18 and 33, fill the four TO FILL IN, cleanup: Temp/studio-press.
- Still running: stick builder, stick reviewer, normal builder, website leftovers, combinations (+ base-next run), Roblox abilities.
## 2026-12-24 00:15
- Website leftovers finished (aa6a...): stick films without a voice, lessons per style, test films hidden (Settings), base-next switch by ready.json, caption hints, Stickman card. Frozen as studio/web-t-final4, all suites running. The "history" check of run.mjs failed only beside crew.mjs (it looked at the newest 60 events; crew makes 73): test corrected in web-next and final4, no fault in the website.
- base-next FINAL and frozen (hashes C:/Users/gabri/studio-cache/zznormaltwo/FINAL_HASHES.txt). Main looked at overview sheets of final-tall.mp4 and final-wide.mp4: good. Waiting for the full small run by a08063de81bcdaaaa, then decide studio/blender/base-next/ready.json.
- LEFT: results of the suites -> install final4 (backup first, live lib/make.mjs and lib/daily.mjs are already equal) ; stick final clips + review -> studio/blender/stick/ready.json ; Roblox abilities ; REPORT.md files ; cleanup ; push notification.
- 00:25 Roblox abilities finished (a523...): blocky/more*.py (swimming, crowd, poses, person of blocks, cut-open house, map), test film zzblockymore (KEEP: named in README and skill). Fault found with it and fixed for ALL block films (stage.py aim mid=, engine.py, more.py): the side of the light depended on the first drawn picture (walk scene 22 degrees -> 0, proof scratchpad/lightproof.py). Backup D:/studio/backups/blocky-light-2026-12-24. Existing block test films draw again once.
- Four combinations + base-next tall and wide finished with captions, sound, 60 fps second (a080...). Speed: a blurred scene costs four layers on both engines (3.9 s a picture), calm scenes are being compared.
- 00:25 LIVE: final4 installed 00:21 (backup C:/Users/gabri/studio-cache/backup-web-2026-12-24, 19 project rows unchanged, all 12 suites passed on it), base-next switched ON for NEW Normal films (ready.json; auto12232, auto12233, strength stay on base).
- 00:40 Stick: both full-size clips exist (zzsticktall-production.mp4 1080x1920 60 fps 25.8 s, zzstickwide-production.mp4 1920x1080 60 fps 38 s). Reviewer: wide YES, tall "not yet, but close" (rope flips before the feet leave the pillar at 14.9 s; Talent cut off at 19.2 s). Main looked at overview sheets and agrees. Last fix round with the builder a7853ba676dfac885. Then: look at strips of 14.5-15.5 s and 19-20 s, write studio/blender/stick/ready.json, test engineFor/looks, fill controls-styles/REPORT.md (4 TO FILL IN), cleanup, advisor, final answer + push notification.
- Reports filled for Normal, Roblox, combinations, twelve ideas.

- 02:20 Stick builder finished (a7853...). Tall clip looked at again (falls picture by picture): good. Counter fault fixed in stick_beats.reps (Talent 52). REPORT.md filled. Next: music for Stickman, research/stick-music/.
