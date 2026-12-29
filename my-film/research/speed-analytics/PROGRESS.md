# Speed and analytics (order of 2026-12-24): where it stands

## Measured before
- Film `everything`, 12:10 to 13:15: 54 of 156 scenes in 65 minutes = 49.8 scenes an hour, 4 agents, busy 100 % of the time. `node` on lib/speed.mjs gives the same numbers again later (`since` = only after a moment).
- One look at test pictures: 70 s in the middle; 25 to 38 s of it before the first picture, because every place and person of the film was built.
- A final picture: over 98 % of the time is the graphics card. Nothing to save there without losing quality.

## Made and tested, in copies
| What | Result | Proof |
|---|---|---|
| Test pictures build only what their scenes need, bodies are worked out once | 1 scene 32.9 s -> 9.1 s, 4 scenes 41 s -> 20.2 s | Same pictures within the normal noise (three styles; 39 scenes in all places) |
| Light left over from the picture before (hero's own glow) | found and repaired: difference 0.9 to 1.3 -> 0.02 to 0.05 | same scene after other scenes |
| 4 places for test pictures instead of 3, small previews take none | 5 at once left 167 MB on the card, 4 are the sensible most | places.py |
| Agents adjust themselves, 3 to 6 | by waiting time, memory and Claude plan | test/early.mjs 24 of 24 |
| Early drawing of finished scenes in final quality | draws, stands still for animators, makes room for the real render, its pictures are used again | early.py; test/early.mjs |
| Speed card on the page Agents, time left from this film's own pace | | |

## Installed on 2026-12-24 at 13:22 (the director allowed it)
- `studio/tools/part_run.py` (faster test pictures) and `studio/blender/stick/engine.py` (light repair). The old files are in D:/studio/backups/speed-2026-12-24.
- Checked live: scenes checkn + ring in 7.6 s, picture differs 0.035 from the tested one, the motion check still works.

## Installed on 2026-12-24 at 13:28 (own package, tested as a set)
- Website: lib early, speed, bench, peek, live, crew, app/live-crew.jsx, css/crew.css, server.mjs (one line). `studio/render/render.py` with early drawing. `studio/blender/peek/ready.json` is on again.
- Before: test/early 24 of 24, crew all good, limit 41 of 41, live page (peek) 56 of 56. Undo: D:/studio/backups/web-speed-2026-12-24-1328 (render.py.was = the old render.py).
- Seen live: the four agents kept working through the restart, the speed card shows real values.
- Seen on the real film at 13:42: 156 of 32,982 final pictures drawn early; a fifth agent joined by itself (test pictures: 0 s waiting in 18 rounds, plan 36 %). The Short auto12242 is being edited by another Claude session of the director since 12:49: leave it alone.
- `web-next/server.mjs` has the same line already; when analytics goes live, copy whole files and compare with the live ones first.
- **14:27 the real brake found and fixed: the movement test.** It looked at every scene of the film although an agent needs only its own 3 to 6. 13:00 to 14:27: 123 tests, median 116 s, 44 cut off at 120 s (b18 needed three tries, 88 minutes; b6 over an hour). Honest number before the fix: 54 scenes an hour until 13:28, 40.5 after it, although more agents worked. So more agents and early drawing alone did NOT make this film faster.
- The new test (`studio/tools/part_run.py`, `few`) looks only at the asked scenes: 88 s became 3 s, 102 s became 15 s. With built-in faults old and new test wrote exactly the same warnings (stick), and the same on a block film. `PART_FULL=1` checks everything. The whole film is still checked when it is joined; that check may now take 10 minutes instead of 2 (it would have failed on the finished long film).
- Undo: D:/studio/backups/quicktest-2026-12-24-1427. Compare again when the scenes are done: C:/Users/gabri/studio-cache/speedtest/{after,newtests}.mjs.
- 14:27 to 14:41, first 14 minutes with the new test: 39 scenes finished; the 59 minutes before: 40. Part of the 39 was already begun, so this is not a clean factor three. Tests since then: 37, median 7 s, 4 cut off (all b12 and b13, from one scene, `leave`). All 156 scenes done; the whole film averaged 55.5 scenes an hour.
- OPEN, only after `everything` is rendered: `foot()` in stick_motion.py calls itself again and again for many movements in a row (6.4 million calls, 44 s for the scene `leave`). Remember the answers per (i, f, t). Changing the file changes the fingerprints, so every stick picture would be drawn again: not while a film is being made.
- The director asked in the website chat (117c64ab) for the running-arms fix in the long film: `stick_body.on(...)` stands at the end of everything/shots.py. Not my change; leave it.
- Looked at test pictures of 23 of the 25 scenes after 449 s: no frozen or empty scene seen. Longest silence of the voice: 16.3 s, from 151.7 s.

## Analytics
- 13:35 data half live (lib studio, figures, audience, sync, sources, daily, produce, server.mjs). Backup with database: D:/studio/backups/web-data-2026-12-24-1335.
- First real update: all 16 groups of Google's reports worked (newest day Dec 21). First real visit to YouTube Studio: 308 numbers in 113 s, totals the same as the pages: 1,422 subscribers, 28,919 views, 138.6 h, 53.4 % stayed, 13,105 unique viewers, 5,422 impressions, 2.3 % click rate.
- Refused on purpose: views in 48 hours, when Studio leaves out the line that says which views are meant. Our own reads stand in.
- 13:41 restart rule repaired: OneDrive only touching files restarted the website and cut a Studio visit. Now only other words in a program count, and a visit is waited for. test/restart.mjs.
- Pages: helper B is still working in web-next/app. Then: install, look at desktop and 375 px, compare once more.
- After the film: line for `make.mjs` `more()` (audience facts for writers): `if (["story", "scenes"].includes(k) && !w.series) { const a = AU.short({ kind: w.kind }); if (a) T_.push(a); }` plus `import * as AU from "./audience.mjs";`.
- 14:18 the pages are live (18 files, backup D:/studio/backups/web-pages-2026-12-24-1418). Looked at live: all 11 tabs at 375 and 1440 px, one video page at 375 px, no broken words, nothing sticks out. Qualified watch hours moved to second place on the phone Home. Subscribers per country say "No data" while YouTube leaves small numbers out (it wrote 0).

## 2026-12-24, 16:38 to 17:00
- **Repair groups ran in a circle (fixed 16:38, `lib/crew.mjs`):** groups were named with 16 letters, the nine-minute film has 20, so four groups shared one name and one file, and one of them restarted without end. Names now go on after z, shared groups are pulled apart at the start, and a group that failed three times is not sent again. Backup `D:/studio/backups/crew-names-2026-12-24-1638`.
- **Wrong download (fixed 16:55, `lib/versions.mjs`):** one record says which file is the current version of a video; player, download, upload, quality page, Live Studio and ChatGPT all use it. New full-quality renders become a new version by themselves (`out/<film>-v<N>-final/`), nothing is written over. Tests: `test/versions-press.mjs` (presses Download in a browser and compares SHA-256). Backups `D:/studio/backups/versions-2026-12-24-*`.
