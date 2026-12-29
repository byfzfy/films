# Studio upgrade: progress (read this first after an interruption)

Brief: `BRIEF.md` (word for word). Website plan: `../website/STUDIOCRAFT_PLAN.md` (parts A to J). Rules that never change: no upload, no publishing, no paid credits, no deleting, nothing invented.

| Part of the brief | Who | State (2026-12-23) |
|---|---|---|
| 5, 6, 8, 9, 12 engine: `studio/blender/cinema.py`, template `studio/blender/base/`, 18 places in `studio/blender/rooms/` (README there) | main | works; blind test of the template 5 to 0 three times, light on a finished film tested too |
| 13 quality control: `studio/tools/cuts.py` (cut to cut, head flips), `light_check.py`, `scene_audit.py` | main | works, every fault proven; the website uses cuts.py for new films |
| 12 measurements: `studio/render/BENCHMARK.md`, last part | main | done |
| 1, 2, 3, 16, 17 creators, niches, Competitors page, reference links | research worker | done, looked at; `test/refs.mjs` 37 of 37; one real look by Claude worked. Source: `studio/knowledge/competitors.json`, notes in `creators/` |
| 14 skills (80), lessons.json (120), Learn pages | knowledge worker | done, looked at |
| 18 matching, numbers, Ideas, My Videos (plan parts B to H, J) | data worker | done, looked at; `test/match.mjs` 41 of 41 |
| 15, 19, 20 Create, Generate, phone app (plan part I) | create worker | done, looked at; `test/make.mjs` good |
| tests of everything, before and after, report | main | next |

Backups before changes: `D:/studio/web-data/backup-before-1718/`, `D:/studio/web-data/backup-skills-2026-12-23/`.
- 2026-12-23 evening: tasks 23, 12, 14 closed. The outlier alert compared public videos with 156 private ones; it now compares public Shorts with public Shorts and long with long (`sync.mjs`). Real middle of 16 public Shorts older than two days: 1,419 views, no outlier now. The texts prompt of the site (`state.mjs`) takes tags and hashtags from the film's `research.json`.
