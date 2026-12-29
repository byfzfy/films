# StudioCraft redesign: who does what, and what the parts promise each other (2026-12-23)
Project root: `C:/Users/gabri/OneDrive/Escritorio/films/my-film`. Backup of everything before: `D:/studio/web-data/backup-redesign/web`.

## Owners (nobody edits another owner's file; need a change there? write it in your report, or do without)
| Agent | Files |
|---|---|
| A engine | `server.mjs`, `cli.mjs`, `mcp.mjs`, existing `lib/*`, new `lib/stages.mjs`, tests in `test/` |
| B studio | `app/live*.jsx`, `app/chat.jsx`, new `app/studio/*`, `app/studio.css`, `app/chat.css` |
| C timeline | new `app/timeline/*`, `app/timeline.css`, new `lib/edit.mjs`, new `src/studio/Edit*.tsx`, `studio/render/render.py`, `studio/editor/mix.py` (only what edit.json needs) |
| D pages | `app/main.jsx`, `home create video numbers youtube studio help .jsx`, new `app/pages/*`, `app/pages.css`, `app/app.css` (delete old rules only when nobody uses them) |
| main session | `app/ui.css`, `app/ui.jsx`, `app/kit.jsx` (all frozen), Mommy Shorts files |

## Design system
Tokens and `u-` classes in `app/ui.css`, parts in `app/ui.jsx` (Btn, Tip, Menu, Select, Tabs, Seg, Dialog, Switch, Slider, Bar, Status, Section, Field, SearchBox, Empty, Icon, useSmall, useMedia). Icons: `lucide-react`. Own class names start with your prefix: `st-` (B), `ch-` (B chat), `tl-` (C), `pg-` (D). 14 px text on the computer, one yellow main button per view, no boxes inside boxes, no pill badges, no text that repeats. Simple words: the director is not technical. Contrast of text at least 4.5.
Evaluated and not used: Tailwind and shadcn/ui (own tokens + Radix give the same with no second build step). TypeScript is allowed for new files (`.tsx`, esbuild builds it).
react-resizable-panels is 4.28: `Group, Panel, Separator, useDefaultLayout` (not PanelGroup/PanelResizeHandle).

## API
**Say something to Claude** `POST talk {text, files?:[path], at?:{film, scene, t, look?, from?, to?}}`: `t` in ticks (1/30 s), captured when Send is pressed; the server adds the picture and scene facts itself. `POST talkstop {}`, `POST talkagain {}` (new answer to the last message; an edit is put back first), `POST talkundo {id}` / `talkredo {id}`.
**The conversation** `GET talk` -> as now, plus on messages `ctx` `{film, scene, n, t, picture}` and `change` (the running answer has `current.change`):
`{id, film, scenes:[k], state:"working"|"drawing"|"ready"|"undone"|"failed"|"nothing", summary, files:[plain words], before:{k:clipUrl|stillUrl}, after:{...}, canUndo, canRedo}`. Live steps keep coming as `run` messages (blocks of kind text/tool/note; tool blocks have `plain`: words for people).
"Change it" and the Claude panel both make the same change records in the same table.
**Production list** `GET stages?film=` -> `{film, overall:{percent,label}, now:{task, percent, left, scene}, departments:[{id, name, state, stages:[{n, name, scope:"film"|"set"|"scene", state:"waiting"|"working"|"made"|"passed"|"problem"|"na", by, percent, elapsed, left, note, preview, can:[...]}]}]}`; with `&scene=k` the same for one scene. `POST stage {film, n, scene?, do:"again"|"na"|"ask", text?}`. "made" is shown as "Made, not checked".
**Edit layer** (C, `lib/edit.mjs`; A adds two lines to server.mjs: `GET edit`, `POST edit`) -> functions `view(film)` and `act(film, body)`.
`src/films/<film>/edit.json`, missing file = no edits: `{v:1, clips:[{id, k, from, to}], captions:{lineId:{text?,off?,shift?}}, tracks:{voice|sound|music|caption|effect|video:{mute?,hide?,lock?,gain?}}, cuts:{clipId:{kind:"dissolve"|"dip",d}}, keys:{clipId:{zoom|x|y|opacity:[{t,v,ease}]}}}`. from/to in ticks of that scene. Picture, voice, sounds, captions and effects of a clip move together. Preview and final export both read it. History (undo/redo) in the database, table `edits`.
**Autopilot** `GET autopilot`; `POST autopilot {do}`: `set` (rules; `mode` private|auto needs `confirm:"autopilot:<mode>"`), `research`, `today`, `make {kind,n}|{id}`, `drop|again {film}`, `send {film, how:"private"|"schedule", confirm:"<how>:<film>", sure}`. Engine `lib/autopilot.mjs`: off and "ask me first" at the start, New York time, held back without a passed check of this very file, without a licence on record or when it is already on the channel. Only the signed-in browser can change the mode: no tool for Claude or ChatGPT.
**News** `GET news`, `POST newsread`; engine `lib/news.mjs`. **New website versions**: the page carries its version (`data-v`) and loads itself again when nothing is being written, played or chosen.
**Mommy films**: `film.py` of an episode is `import look; look.run("<film>", HERE)` (`studio/blender/mommy/look.py`), otherwise `look`, `strip` and `compare` find no pictures.
**ChatGPT and other AIs** `lib/direct.mjs` = the tools that make and change videos, `lib/facts.mjs` = the tools that read numbers; both serve `mcp.mjs` (this PC) and `lib/remote.mjs` (own port 4861, off by default, OAuth with PKCE, scopes read/make, no upload or delete tool). A new tool: add it in `direct.mjs`, then `node studio/web/test/remote.mjs` and write it into `openapi.json` and `CHATGPT_INTEGRATION.md`.
**Playhead** B owns the module `app/studio/play.js`: `{t, playing, rate, set(t), play(), pause(), on(fn)}`; t in ticks of the edited video; `sel` = selected scene/clip, `pick(...)`. C imports it; until it exists C uses the one in `live.jsx`.
**Timeline component**: `app/timeline/index.jsx` exports `Timeline({film, state, small})`; B puts it in the bottom panel.

## Working rules
- No git. Delete nothing you did not make. Never print `key.txt`. Never open visible windows (`windowsHide`, `CREATE_NO_WINDOW`). Never upload, publish, approve scenes or press Finish. Delivered films stay untouched. The Blender window that is open belongs to the director: leave it alone, use background Blender only.
- Saving `server.mjs` or `lib/*` restarts the site for everybody: write complete files, few times. A page error stops the build for everybody: check with the shot tool (it says so) and repair at once.
- Screens: `node studio/web/test/shot.mjs <your letter> D:/studio/web-data/shots/<letter> <pages> <sizes>` (1920x1080,1366x768,2560x1440,phone,phone-wide). Runs at the same time need different names (a1, a2). Look at the pictures yourself with Read. Do not use the director's browser pane.
- The graphics card belongs to one job at a time: `studio/tools/models.py` `gpu("name")`. B, C, D start no Blender or voice job.
- Test on a copy of a film when a test changes files (`src/films/strength` is a real production). Report what was tested, what was not, and what is missing. Never call something done that is not.

## Improve Idea (lib/improve.mjs, improve.mjs = its own hidden program, tables improve_runs, idea_versions, idea_now)

`k` = the idea: `day:<YYYY-MM-DD>:<id>` or the id in studio/knowledge/ideas.json. The live message is `improve` (use `useData(..., ["improve", "again"])`).

GET `improve` (no k): `{ runs: [Run] }` = running, failed, stopped, and finished ones whose result was not opened yet. For Home and Ideas.
GET `improve?k=`: `{ k, title, run: Run|null (the newest), versions: [Version, newest first], now: versionId, limit: 8000 }`
GET `improveversion?id=`: `{ ...Version, idea: Idea, pack: Pack|null }` (Pack = the same thing the Research component shows)
GET `improvecompare?a=&b=`: Compare (a = older, b = newer)
POST `improve`: `{do:"start", k, note}` -> Run. `{do:"retry", id: runId}`, `{do:"stop", id: runId}`, `{do:"seen", id: runId}`, `{do:"keep", id: versionId}`, `{do:"restore", id: versionId}`. Text over 8,000 characters is refused, never cut.

Run: `{ id, k, title, note, state: "running"|"failed"|"stopped"|"done", started, ended, time, done, of: 12, now (what is happening this second, one sentence), error, tries, usual (seconds the last finished runs took, null when there is none), from: versionId, version: versionId|null, seen, stages: [{ k, name, state: "done"|"on"|"wait"|"failed"|"left", say, took }] }`. `left` = looked at and left as it was on purpose; it counts as done. The bar is done / of and nothing else.
Version: `{ id, k, n (1, 2, 3), at, by: "Morning research"|"Idea list"|"Improvement"|"Correction", title, format: "short"|"long", animation: "normal"|"blocky", seconds, total, note, cut (true = an old error of the website cut this text off), run, now: bool, proposal: bool (finished, not kept yet) }`
Idea: `{ title, story, sections: [{ from, to, name, text }], first_frame, first_line, conflict, twist, ending, cover, seconds, format, animation, style (look and movement, prose), scores, total, why, risk, titles, hashtags, tags }`
Compare: `{ a: Version, b: Version, meaningful: bool, verdict (one sentence, also when nothing really changed), fields: [{ k, name, state: "same"|"changed"|"added"|"removed", parts: [Part] , sections?: [{ name, state, parts: [Part] }] }], scores: { together: bool, note, rows: [{ k, name, a, b, d, why }], total: { a, b, d } } | null, changes: [{ part, what, why }], checks: [{ ask, quote, state: "done"|"part"|"open", say, proof }], research: { a: at|null, b: at|null } }`
Part: `{ s: "="|"+"|"-"|"~", t, was?, o? }` ("~" = changed: `was` became `t`; `o` = the old writing of the same words, when a capital or a full stop is different). `time` and `took` are milliseconds, `usual` is seconds.
Field keys in this order: format, title, first_line, first_frame, story, conflict, twist, ending, cover, style, hashtags, tags.

## Animation type (Normal or Roblox Style)

GET `looks`: `{ blocky: bool }` = can Roblox Style make a whole video yet (studio/blender/blocky/ready.json, written when a real test film went through every step).
POST `create` and `generate` take `animation: "normal"|"blocky"`. It is saved in src/films/<film>/want.json and never changes. When it is "blocky" and not ready, the answer is an error (409) and nothing starts. It is never made in the normal style instead.
A Short may have up to 180 seconds everywhere (lib/limits.mjs). Whether a video is a Short is decided by its format (upright), never by a length of 60 seconds.

`look: "normal"|"blocky"` stands in `library` (each video), `live`, `numbers` (`looks` = our own figures per animation type, never mixed), `rivals` (`style`) and `refs` (`style`, changed with `{do:"style"}`). A film has it in src/films/<film>/style.json; missing = Normal. `lib/make.mjs` stops the step "scenes" when film.py does not run the engine of the chosen type.

## YouTube Shorts Mastery (lib/mastery.mjs, studio/knowledge/shorts-mastery.json, skill shorts-retention-strategy)
GET `mastery`: `{ ready, teacher, videos, lessons (with result = our own Shorts that used it), conflicts, not_covered, review: { before, after }, fresh }`. POST `mastery {id, status: "in use"|"planned"|"not used"}`.
Only lessons "in use" are given to the steps (`forStep(step, {style})`: idea, story, scenes, sound, edit, check, daily, improve, rivals).
A Short (films with `rules: 3` in want.json) cannot pass "story" without the eight answers in src/films/<film>/shorts_review.json `before`, nor "fix" without `after` plus an answer for every weak place that `retention.py --json` found in the finished preview (step "watch"). The places are estimates of a program, never viewer numbers.
The morning research has the step `teacher`: free look at his upload list, reads at most one new video a day in the person's Chrome. New lessons start as "planned" and are not used until a person says so on the page.

## Improve Idea, clock
`time` and `spent` count working time only. A pause, a crash or a restart is not counted. A step that was running when the program ended is `stopped`, only a real error is `failed`.
`node --no-warnings test/improve.mjs`, then `test/serve.mjs` (launch.json "studiocraft-test", port 4866) shows the rare pages with test data.

## Parallel production (lib/crew.mjs, lib/bench.mjs, lib/crewsay.mjs; studio/tools/parts.py, part_run.py)
- New films have `rules: 4` in their `want.json`: several agents work at the same time. Films with a series (Mommy Shorts) and older films keep the serial way. The setting `crew` = 0 gives new films the serial way too. `crewmax` = the most agents at once (4).
- `NEEDS` in crew.mjs is the only place that says what must be finished before a step may begin. `HEAVY` steps need the graphics card alone, `SOLO` steps never run beside a step that writes the same files.
- **Who writes what.** The animation director writes `world.py`, the frame of `shots.py` and `plan.json`. A scene agent writes only `studio/blender/<film>/parts/<batch>.py`. Only the program (`bench.weld`) writes finished scenes into `shots.py`: it joins, runs the whole film in Blender, and replaces the file in one step; the copy from before is in `parts/was/`.
- A batch is finished when its file is allowed (`parts.py check`), the film runs with it, and every scene was looked at after its last change (`looked.json`).
- Table `crew`: one row for each try of each piece of work (role, scenes, start, end, state, note). The Agents page (GET `crew?film=`) shows only this table, the jobs and the machine. Nothing on it is estimated except `left`, which says so.
- An agent that writes nothing and runs nothing for 9 minutes is stopped and its batch starts again (at most three tries, finished work stays). Claude's limit pauses the film until the time Claude gives; it is not a failed try.
- Test pictures: at most three sets at once on the whole PC, and only with more than 1.3 GB of free graphics memory (`D:/studio/slots`). `cli part <film> <batch> strip a,b,c` draws up to four scenes with one start of Blender.
- Tests: `test/crew.mjs` (stand-in agents, real Blender proof), `test/ab.mjs` (a real comparison with real Claude; costs plan usage, started by hand).

## Daily ideas, references, earn page
- GET `daily?day=YYYY-MM-DD`, POST `daily {do: start|save|make|reject|back}` (lib/daily.mjs). It never starts a video by itself, only when a person presses Make this.
- GET `refs`, `ref?id=` (lib/refs.mjs, videos to learn from). GET `earn`: reads Studio's Earn page through the person's own Chrome, read only.
