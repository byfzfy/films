# Parallel production: progress (resume here)
Brief: `BRIEF.md` (word for word). Built in `studio/web-next/` (a copy of the website, same project root), tested on its own data and port, then copied over `studio/web/` in one go. Backup of the state before: `D:/studio/backups/parallel-2026-12-23/`. **Films with `rules: 3` or less stay on the old one-after-another way; only new films (`rules: 4`) use the new way.** `auto12232` is never touched.

## Before (measured 2026-12-23, `make_log` and `studio/tools/worklog.py`)
auto12232, a Short of 58 s with 24 scenes, one step after another:
| Step | Minutes | What it was |
|---|---|---|
| research, idea, story | 0 + 1.7 + 2.6 | Claude |
| voice | 14.5 | our voice model: 5.4 for three takes, 4.4 for a fourth (only three fit on the card at once), then cutting and 2.3 listening by Gemini. **Nothing else ran beside it** |
| scenes, first 11.8 min | 11.8 | 10.1 Claude writing (80,115 tokens, one Claude for all 24 scenes), 1.7 programs. Graphics card 12 % busy |
Strength (Short of 51 s): scenes 20.9, sound 6.6, captions 8.5, preview 2.9 to 4.0, final render 12.0, inspect 0.6 to 15.2, correct 14.2 to 21.3 for one round.
**Bottleneck: one single Claude writes everything in a row, and independent work waits for it. Not the rendering.** Second: test pictures (about a minute each while other Blender work runs).
Weekly Claude use at 17:12: 18 %. Extra usage is off, so the plan is a hard limit.

## Design
- Work units with real dependencies (`lib/crew.mjs`) instead of one list. Every agent is its own headless Claude with its own log.
- During the voice: a planning agent writes the shared plan, places, people and a first simple version of all scenes.
- After it: scenes in small batches in one queue; 2 to 4 scene agents take the next batch when they are free (that is the rebalancing). Each batch has its own file in `studio/blender/<film>/parts/`.
- **Only a program writes `shots.py`** (`studio/tools/parts.py`): it joins the batches, proves that the film runs, then replaces the file. So a broken batch never breaks the film.
- One joining agent checks every cut. Sound, captions, titles and covers run beside it.
- Corrections use the same batches.
- One place at the graphics card for heavy work, two for test pictures.

## Built on 2026-12-23, 17:30 to 18:15
- `lib/crew.mjs` (who may start when, batches, retry, stall, plan limit), `lib/bench.mjs` (test bench per agent, picture slots, safe joining), `lib/crewsay.mjs` (what every agent is told), PX/WAY in `make.mjs`, `cli part|cuts`, GET `crew`. All in `studio/web-next/`, not live yet.
- Films get `rules: 4`. Setting `crew` = 0 switches new films back to the old way. Older films never change.
- Test with stand-in agents: `test/crew.mjs`, 17 of 17 good (crash, silent agent, broken file, plan limit, Stop, restart of the website).
- Measured in the umbrella video at 39.5 min of animation: Claude writes 14.9 min, waits 24.1 min for programs, almost all test pictures (55 calls). Reason: the processor was at 96 % (three live draft workers next to the test pictures, plus my own Roblox work), graphics card 12 %.
- Changes for that: drafts use one worker while scenes are animated; one call can show up to four scenes (one start of Blender, about 10 s each, saved).
- Voice: three takes first, a fourth only when the best sounds human to less than 8 of 10 (saves about 4 min when it is not needed; a fourth round was 261 s).
- 18:05: second real cause found in the umbrella video: at minute 30 its agent asked for 8 picture sets in one go. All waited, then all began together: 347 to 434 s each. `see.mjs` now uses the same places as the scene agents (at most 3 at once). My own helpers and tests also loaded the PC at that time (processor 100 %), so the 48 minutes are NOT a clean "before" number.
- `CONTRACT.md` (web-next) describes the parallel system. Next: read the review of the code, picture bench on zzblocky/zznormal (my own test films, remove afterwards), real comparison with `test/ab.mjs auto12232 <name>`, deploy web-next.

## 18:30, the finished "before" of the umbrella video (auto12232, 25 scenes, job 124)
| Animation step | Minutes |
|---|---|
| Whole step | 70.4 |
| Claude writing (159,264 output tokens) | 16.5 |
| Waiting for programs | 52.9 |
| Not assigned | 1.0 |
- 128 calls drew test pictures. Added up they took 246.6 min, because many ran at the same time and slowed each other down. Longest single one: 501 s. Alone, one picture needs 1.3 to 2.5 s and one start of Blender about 10 s.
- **Answer to part 7: the bottleneck was the test pictures (about three quarters of the step), started by one single Claude that did all scenes in a row. Not the writing and not the final render.**
- **Not a clean number:** my own tests and helpers loaded the PC during part of it. A fair comparison needs the old and the new way on a quiet PC.
- Tests of web-next after the review repairs: crew all good (2.22 agents together on average), make, mastery 26, improve 50, run 82, match 41, refs 36, research 41, remote 51: no failure. Edit: 42 good and 0 failed when my time limit cut it; running again to its end, then live.

## 18:45, installed on the live website, agents still switched OFF
- All tests of web-next passed: edit 50 of 50, live 29 of 29, plus the ones above. Copied over `studio/web` while auto12232 was in its scene check; the check went on. Backup of website and database: `D:/studio/backups/predeploy-2026-12-23/`.
- Setting `crew` = 0 in the live database: new videos are still made one step after another until real agents have proved the new way. **Switch on: set `crew` to 1.**
- With real Blender on a calmer PC: `part check` 3 s, `part strip` two scenes 23 s (the same call ran out after 280 s while the PC was overloaded), `cuts` 13 s, joining 1.8 to 2.6 s, both films still run afterwards. Sheets looked at.
- Next: `zztiny` (15 s, Roblox Style, my own throwaway story): the changed `narrate.py`, then `test/ab.mjs zztiny zztinyrun` with real agents. Then `crew` = 1. Then the timed comparison: the old side must use the OLD code (backup), and both logs are searched for reads of the finished auto12232 scenes.

## 19:10, first run with real agents: good. Agents are ON (`crew` = 1)
`zztinyrun`, Roblox Style, 14 s, 9 scenes, while auto12232 was being corrected beside it:
| Agent | Scenes | Began at min | Took min | Writing / programs | Tokens |
|---|---|---|---|---|---|
| Animation director (plan, room, people, simple first version) | all | 0 | 9.7 | 4.1 / 5.5 | 37,257 |
| Scene animator 1 | hook, again, ask | 9.7 | 3.8 | 2.1 / 1.6 | 16,651 |
| Scene animator 2 | yes, caught, almost, flicker | 9.7 | 5.7 | 3.4 / 2.2 | 25,555 |
| Scene animator 3 | truth, bright | 9.8 | 4.1 | 1.5 / 2.5 | 13,190 |
| Continuity (8 cuts, 5 repaired) | all | 15.5 | 3.0 | 0.7 / 2.2 | 8,411 |
- 13.6 minutes of scene work were done in 5.8. No second try. One faulty part was refused by the check and repaired by its agent.
- 36 pictures looked at by the main session: same clothes, room and light over all three agents, the story can be followed.
- In a full production the plan is written while the voice is recorded, so its 9.7 minutes do not come on top. That is the design; not yet measured in a full video.
- `narrate.py` tested: best of three takes 7.7 of 10 (Gemini), so a fourth was recorded, 9 of 10, it won. 7.2 min for 14 s of speech with four takes.
- Waiting: `studio/web/test/ab-quiet.sh auto12232` (new way, then old way, only while no video is being made). Results: `ab-abnew.json`, `ab-abold.json`.
- 19:12, my mistake: `.agents/skills/{autonomous-film-production,resource-management}/SKILL.md` (ChatGPT's adapted copies) were overwritten with the current Claude versions without looking first. No exact backup exists; the copies of 14:26 in `D:/studio/backups/skills-2026-12-23/` are the Claude versions from before. The old ones pointed to `.Codex/skills/...`, a folder that does not exist; the new ones use working paths and name AGENTS.md. The other files in `.agents/skills` were not touched.

## 2026-12-23, 21:00: limit of three rounds of corrections (asked for by the director)
- Why: the umbrella video was corrected five times (18:40 to 20:52), because Gemini finds other faults each time it looks. Each fault had two tries, the rounds had no end.
- Now: `ROUNDS = 3` in `studio/web/lib/checks.mjs`, counted from finished rounds in `make_log`, for the old and the new way. After that every open fault becomes "left" and the production goes on.
- The approval page lists every fault that is left, with its scene, and also Gemini's smaller remarks (they were hidden before).
- Tested: make.mjs and crew.mjs all good on the copy, page looked at in phone size. Backup: `D:/studio/backups/fixlimit-2026-12-23/`.
- The umbrella's check after round 5 found no fault that is still open (14 smaller remarks of Gemini are listed). It went on by itself seconds before the limit was installed.
- Strength (paused at `correct`) already has 7 rounds: when resumed it goes straight on.
