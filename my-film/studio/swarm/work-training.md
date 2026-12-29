# Work report: training and memory of the local agents (28 December 2026)
What is built, tested and open: AGENT_TRAINING.md. This file is for the lead.

## Files
- New: studio/local/train/{agents.json, first.json, memory.mjs, gate.mjs, read.mjs, tasks.mjs, cycle.mjs, run.mjs, test.mjs}, studio/web/lib/training.mjs, studio/web/app/pages/training.jsx, studio/web/app/css/training.css, studio/web/test/training-look.mjs
- Changed: studio/web/server.mjs (one lazy import, GET and POST `training`, raw route `/api/training-file`), studio/web/app/main.jsx (menu and page), studio/web/app/pages/learn.jsx (a way in for the phone). Originals: D:/studio/web-data/backup-mission2-2026-12-28/training/
- The website restarted itself twice for this (the first time at 18:22). The running video was not stopped by it.

## For the lead: first real run
When no video needs the card: `node --no-warnings studio/local/train/run.mjs next`, or Start on the page AI Training. Look at the first exercises in D:/studio/web-data/agents/runs/<id>.json before you trust the numbers.

## For the lead: changes in agent.mjs and forms (not applied)
All changes were applied to copies and passed `node --check`. They were not run. Do it between two steps of a video.
- `forStep` gives "" until a skill has passed for real, so nothing changes for productions now. It is not in `material` or `F.how`, so saved drafts stay valid, and not in `cards()`, because the strict reader uses that too.
- `remember` never throws. It adds one line to a file.
- Forms with `run()` build their own system text, so they need their own lines.
- Not covered: `look()` in review.mjs (it has no job), and the steps proof and join, which use it.

### studio/local/agent.mjs

1. load the memory (line 4 on 28 December 18:25)
   - old: `` import * as T from "./tools.mjs"; ``
   - new: `` import * as T from "./tools.mjs"; import * as MEM from "./train/memory.mjs"; ``

2. both places, in work() and in make(): the verified skills go into the system text (line 17, 62 on 28 December 18:25, stands 2 times, change both)
   - old: `` cards(job.step) && `WHAT THE STUDIO LEARNED ABOUT THIS STEP\n${cards(job.step)}`].filter(Boolean) ``
   - new: `` cards(job.step) && `WHAT THE STUDIO LEARNED ABOUT THIS STEP\n${cards(job.step)}`, MEM.forStep(job.step, job.film)].filter(Boolean) ``

3. forms with run(): finished, or refused by the check (line 61 on 28 December 18:25)
   - old: `` if (!why) return { answer: r.answer, turns, tokens, loads: 1, ms: Date.now() - t0 }; note( ``
   - new: `` if (!why) { MEM.remember(job.step, { type: "done", film: job.film, step: job.step, rounds: n }); return { answer: r.answer, turns, tokens, loads: 1, ms: Date.now() - t0 }; } MEM.remember(job.step, { type: "refused", film: job.film, step: job.step, text: why }); note( ``

4. forms with a schema: refused (line 73 on 28 December 18:25)
   - old: `` if (why) { /* the same objection again ``
   - new: `` if (why) { MEM.remember(job.step, { type: "refused", film: job.film, step: job.step, text: why, model: r.model }); /* the same objection again ``

5. forms with a schema: finished (line 82 on 28 December 18:25)
   - old: `` function done() { fs.rmSync(dr, { force: true }); ``
   - new: `` function done() { MEM.remember(job.step, { type: "done", film: job.film, step: job.step, rounds: turns }); fs.rmSync(dr, { force: true }); ``

6. work(): finished or given up (line 52 on 28 December 18:25)
   - old: `` if (answer === null) throw new Error("The local model used all its turns and did not finish."); ``
   - new: `` if (answer === null) { MEM.remember(job.step, { type: "failed", film: job.film, step: job.step, text: "used all its turns and did not finish" }); throw new Error("The local model used all its turns and did not finish."); } MEM.remember(job.step, { type: "done", film: job.film, step: job.step, rounds: turns }); ``

### studio/local/forms/film.mjs

1. load the memory (line 2 on 28 December 18:25)
   - old: `` import { crew } from "./who.mjs"; import fs from "node:fs"; import path from "node:path"; import * as ST from "./stick.mjs"; import * as T from "../tools.mjs"; ``
   - new: `` import * as MEM from "../train/memory.mjs"; import { crew } from "./who.mjs"; import fs from "node:fs"; import path from "node:path"; import * as ST from "./stick.mjs"; import * as T from "../tools.mjs"; ``

2. director and animators (line 18 on 28 December 18:25)
   - old: `` Judge yourself strictly.\n${more}` }]; ``
   - new: `` Judge yourself strictly.\n${more}\n${MEM.forStep(job.step, job.film)}` }]; ``

### studio/local/forms/finish.mjs

1. load the memory (line 2 on 28 December 18:25)
   - old: `` import fs from "node:fs"; import { obj, list, s, n, e, cli, pics, img, look } from "./review.mjs"; import { sound as writeSound, library } from "./sound.mjs"; import * as T from "../tools.mjs"; ``
   - new: `` import * as MEM from "../train/memory.mjs"; import fs from "node:fs"; import { obj, list, s, n, e, cli, pics, img, look } from "./review.mjs"; import { sound as writeSound, library } from "./sound.mjs"; import * as T from "../tools.mjs"; ``

2. sound designer (line 18 on 28 December 18:25)
   - old: `` choose by name, length and use, and never claim that something sounds good." } ``
   - new: `` choose by name, length and use, and never claim that something sounds good.\n" + MEM.forStep("sound", job.film) } ``

3. covers (line 34 on 28 December 18:25)
   - old: `` an action about to happen, one open question. No spoiler." } ``
   - new: `` an action about to happen, one open question. No spoiler.\n" + MEM.forStep("pack", job.film) } ``

4. titles (line 44 on 28 December 18:25)
   - old: `` no claim that anybody reviewed or heard the video." } ``
   - new: `` no claim that anybody reviewed or heard the video.\n" + MEM.forStep("pack", job.film) } ``

### studio/local/forms/review.mjs

1. load the memory (line 3 on 28 December 18:25)
   - old: `` import fs from "node:fs"; import path from "node:path"; import * as T from "../tools.mjs"; ``
   - new: `` import * as MEM from "../train/memory.mjs"; import fs from "node:fs"; import path from "node:path"; import * as T from "../tools.mjs"; ``

2. independent reviewer (line 35 on 28 December 18:25)
   - old: `` `${EYE} You now write the review from your own notes.` ``
   - new: `` `${EYE} You now write the review from your own notes.\n${MEM.forStep("critic", job.film)}` ``
