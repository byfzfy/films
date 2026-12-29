# Live page: real workers and hardware numbers (section 27), 28 December 2026

## What changed
- `studio/web/lib/workers.mjs` (new): reads the log of a job and says who works inside a step. Knows the new line (below) and, until it is sent, the old sentences. Also measures dedicated and shared graphics memory with typeperf: in the background, only while somebody looks, at most every 5 s; a number older than 30 s is not shown.
- "The model is being loaded" is shown only while the model server itself says so (the log tells only when loading begins).
- `crew.mjs`: `view().agents` has one row for every worker. The limits still count steps. New fields: `inside` (done, of, loading, card, quality, trouble), `local` (local mode and model), `memory`. `now()` and `saying()` count workers, so Home says "Writing the story with 3 agents" and Create counts them too.
- `swarm.mjs`, `team.jsx`: one card for every worker, "at work" counts only those who work, shared graphics memory.
- `live-crew.jsx`: block "Local AI" (mode, model, parts done, being made, still to come, loading, quality check, last strict review, repair), provider that really works, small closed block "This PC". Asked again every 5 s while a video runs, because nothing is announced inside a step.
- `create.jsx`: asked every 5 s while a video runs. `home.jsx`: not changed, it already asks every 5 s and gets the new sentence. `team.css`: missing space between two panels.
- Test: `studio/web/test/workers.mjs`. Originals: `D:/studio/web-data/backup-mission2-2026-12-28/live/`.

## The line that studio/local should send (NOT sent yet)
One JSON object on one line, through `say(...)`:
```
{"type":"system","subtype":"agents","agents":[{"id":"s3","role":"Animator","task":"Animates scene s3","scene":"s3","since":1798498754605,"state":"working"}],"done":2,"of":6}
```
- It is a full picture of the moment; the last line counts. `state`: working, waiting or done. `since`: Date.now() when THIS worker began, leave it out when unknown. `id` stays the same for one worker. `scene` = key in storyboard.json, or left out. `done` and `of` are whole numbers, or left out.
- Every group ends with `{"type":"system","subtype":"agents","agents":[]}`, also after an error (use finally). Without it the page keeps showing the group until the job ends.
- Once a job has sent one such line, its old sentences no longer change the workers. So convert ALL groups of a job, not only one. The sentences may stay for the history.

Where:
1. `agent.mjs`, `make()`, block `F.pitch`: before `Promise.all(P.angles.map(...))` all writers `{id:"pitch1", role:"Writer 1", task:"Writes an own version", since, state:"working"}`, done 0, of = number of angles. Again when each `talk` ends (that one "done", done + 1). Then the three judges (point 4), then the empty list.
2. `forms/film.mjs`, `plan.run`: inside `tellNow`, one entry for every key in `now` (`role:"Animator"`, `task:"Animates scene <key>"`, `scene:key`). Keep the start time: `now` should be a Map key -> Date.now(). done = `Object.keys(done).length`, of = `X.scenes.length`. Call it also when `now` is empty (today `if (now.size) tellNow()` skips the last one), then the empty list after `together`.
3. `forms/film.mjs`, `scenes.run`: the two `together(..., AGENTS, ...)` (repair, and looking at the pictures): send at the start and end of every scene, role "Animator" or "Scene inspector". Today the page shows ONE agent there, because the sentence "Repairing s1, s2" does not say how many work at once.
4. The jury (built into `agent.mjs` while I worked): BEFORE the judges are asked, one entry for each (`{id:"judge1", role:"Judge 1", task:"Gives points to the versions"}`), again when each one ends, then the empty list. Both places: after the pitches, and the 100 points for the story. Today a sentence comes only when they are finished, so meanwhile the page still shows the three writers (pitches) or one agent (100 points).

## Tested
- `node --no-warnings studio/web/test/workers.mjs`: ALL PASSED (15 checks). `studio/web/test/providers.mjs`: ALL PASSED.
- Real production: a copy of the database and of the log of job 1026 (auto12284, story), read with the installed code at 18:15: Writer 1, 2, 3 working; Home "Writing the story with 3 agents"; Create 3 writers; AI Team 3 cards; limit still 1 step; graphics memory 7.2 GB dedicated, 0.3 GB shared; the view took 91 ms.
- Website restarted by itself after each change and answered 200 each time; job 1026 went on.
- Pictures of the two pages as still HTML with made-up test data, dark, 375 px (Live panel, AI Team) and 1280 px (AI Team): nothing sticks out.

## Not tested
- The signed-in website itself: `/api/crew` and `/api/swarm` answer 401 "sign in" without a login, and I made none. Please look once at Live, Agents and at AI Team.
- The animator group in a real run: no log has that sentence yet, the test uses the wording from film.mjs. The new line: only in the test, nobody sends it yet.
- `test/crew.mjs`: not run, less than 3.5 GB of memory were free (0.7 to 2.7 GB).

## Open
- With the old pitch sentence nobody can see which writer is finished; the page says so.
- Old sentences have no times for single workers; the page says "This step runs for".
- `produce.mjs` line 133 (not my file) passes on only role, doing and since. So the Production page can show the time of the step as the time of a worker, and counts one who waits as working. It should pass on `sinceStep` and `idle` too.
- Training activity is not shown: there is no source for it yet.
- The Provider block still says "The provider never changes by itself". That does not fit the switch "Switch by itself" on AI Team. Not changed, the lead should decide the words.
