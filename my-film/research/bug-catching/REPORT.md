# Faults of arms and legs: found before a video is finished

2026-12-24. **State at 18:25: steps 1, 2, 3, 6 and the website restart are done** (backup `C:/Users/gabri/studio-cache/backup-limbs-2026-12-24` and `backup-versions-2026-12-24-1823`). **Open:** the measuring programs `scene_audit.py` and `part_run.py`: run `bash C:/Users/gabri/studio-cache/buglab/step2.sh` when the film `everything` has left its corrections (the script refuses before that), then `node studio/web/cli.mjs check everything --quick`. Until then nothing is measured and the final video of new films waits. Files: `C:/Users/gabri/studio-cache/buglab/ready/`

## What was wrong
In the 100-Day Streak video the forearms bent front and back during the run. The engine moves both hands around a fixed point in front of the hips. When the body leans forward, the shoulders leave that point behind and the elbows are pushed the wrong way.
- Stickman was cured today by another session (`stick_body.py`).
- **The same formula is still in the run of Normal (`base-next/film.py`) and Roblox (`blocky/engine.py`).** `run_arms.py` cures it there without changing the engines: one line at the end of `shots.py`.
- Pictures in this folder: 1 and 2 Stickman before and now; 3 Normal and 4 Roblox (engine above, cure below); 5 a sheet as the reviewer gets it; 6 a person who runs by keys, before and after (hardly any difference to see, nothing broken; that part of the cure is proven by measuring, not by eye).

## The two nets
| | Measured | Seen |
|---|---|---|
| Who | `studio/tools/joint_rules.py` | the independent reviewer, a repairer, every animator |
| When | in `part check` of an animator, and in the check of all scenes (changed scenes only) | after the preview, and again after repairs |
| What | every tick (1/30 s) of every person | moving pictures 1/10 s apart, cut out close, where somebody runs, walks or uses the hands |
| Proof | scene, second, person, side, number | an answer per row: second, elbows, hands, legs, right / wrong / cannot tell, and a code that stands only in the picture |

**Measured:** elbow or knee backwards, a joint that turns over in one picture, an arm that jumps, a flapping forearm, arms that swing with the legs, statues. Stickman also: forearm through the body, sliding feet. Sliding feet and hands on things in Normal and Roblox: the check that was there before.

**What blocks the final video:**
- a measured movement fault, also after the last round of corrections (it gets two more rounds than other faults);
- "wrong" from the reviewer, or a sheet without answers;
- for new films (rules 5, not Mommy Shorts): a scene that was never measured in its newest version, or whose measurement broke off.

**Ways out:** repair it; explain it by its name with the second that was looked at (`notafault`, counts only for that version of the scene); or the director approves the scene on the website.

## Results
### Good scenes
| | Scenes | Blocked |
|---|---|---|
| 11 films the limits were set on | 188 | 4 |
| `everything`, not used for setting limits | 156 | 3 |

The first line flatters the check, because the limits were chosen on those films. The second line is the honest one: **3 false alarms in 156 scenes (2 %)**.
- `everything`: `backs` and `view` (a knee nobody can see), `w97` (a fast grab for the pillow, looks right). Looked at in draft pictures, 10 per second.
- The four others: auto12232 `dry` and `awning` are real faults (the child's arm jumps in one picture). shadow2 `sent` is a false alarm for the eye (arm hidden in a dark figure). auto12232 `awningoff` is unclear.
- Films that were finished: auto12242 (Stickman), strength and shadow2 (Normal). There is no finished Roblox film; the Roblox scenes are from test films.
- fallup could not be measured. The live check stops there too (`RING is not defined`).

### The director's fault, planted
| | Scenes | Blocked | Rest | With the cure |
|---|---|---|---|---|
| Stickman, old arms, auto12242 | 20 with a run | 15 | not looked at one by one | 0 |
| Normal, engine run, strength and shadow2 | 43 | 24 | 3 remarks (`grab`, `loop`, `under`: the hand holds something), 1 missed (`jack`), 1 wrong for one tick, 14 without a wrong elbow | 1 (`home`) |
| Roblox, engine run, two test films | 9 | 3 | 6 without a wrong elbow | 0 |

"Without a wrong elbow" is what the program itself measured. In most of these the planted runner does not move forward, so the arms stand still.

### Other planted faults
Blocked + only a remark / scenes with the fault:
| Fault | Stickman | Normal | Roblox |
|---|---|---|---|
| Statue | 41 + 9 / 56 | 75 / 86 | 29 + 4 / 33 |
| Elbow backwards in a walk or run | 24 + 3 / 28 | 8 + 14 / 24 | 0 / 2 |
| Forearms flap | 26 / 28 | 11 + 9 / 24 | 0 / 2 |
| Arms with the legs | 25 / 28 | 6 + 8 / 24 | 1 / 2 |
| Elbow turned over in one picture | 38 + 3 / 56 | 62 + 18 / 86 | 16 + 6 / 33 |
| Sliding foot | 49 / 56 | 5 / 6 (old check) | 2 / 3 (old check) |

Three auto12232 scenes were blocked without a planted fault too, so Normal looks a little better than it is. Two Roblox scenes say nothing.
**In short: strong for Stickman, medium for Normal, hardly proven for walking and running in Roblox.**

### Time
Per scene on average: Stickman 0.01 to 0.05 s, Roblox 0.1 to 0.3 s, Normal 0.3 to 0.9 s, longest 1.5 s. Sheets for 26 moving people: about 3 s. New moving pictures for one scene of an animator: 23 s on the busy PC. How much longer the review takes was not measured.

### Tests
In a copy of the project: `test/limbs.mjs` 47 checks and the existing `test/critic.mjs`, all good. The text changes were made and taken back on copies of the live files, without a difference left.
**Not run:** the crew test (it starts several Blenders at once), a whole production, and a real Claude reviewer with the new checklist.

## What is not caught
- Only seen, in all styles: fingers and hand shapes, drawing order, crossed limbs.
- **Stickman:** hands on things are only seen.
- **Normal:** elbows are not judged in the quick check of an animator, only in the check of all scenes.
- **Roblox:** a thick arm through the chest is only seen.
- Only a remark, never blocks: a backwards elbow while standing or while holding something, one wrong picture in a fast jump.
- Scenes under 0.8 s are not judged for statues.
- The reviewer sees about one second per person and scene, not the whole scene. The code proves the sheet was opened, not that it was judged well.

## Install
Compare first (start of the sha256 of the live files): checks b35abbe4, critic 1eb0c3f8, crewsay 2f1bca9c, make 18805fcd, live bfc9117d, cli a01772d0, scene_audit 8a041b4c, part_run bd4588ae. Skills: visual 46f3d943, stickman ebf8260b, blocky 1b4884c9, independent f404cd68, animation 99824cb0. Keep a copy of each.
1. New files, harmless alone: `studio/blender/run_arms.py`, `studio/tools/joint_rules.py`, `studio/tools/joint_faults.py`, `studio/web/lib/limbs.mjs`, `studio/web/test/limbs.mjs`.
2. When **no round of corrections is open**: `checks.mjs`, `critic.mjs`, `crewsay.mjs`, `cli.mjs`.
3. `python -X utf8 make_edits.py <file>` for `studio/web/lib/make.mjs` (3 changes, not `deliver`), `studio/web/lib/live.mjs` (2, **the coordinator is working in this file**; without them the website button for the final video does not ask) and `studio/web/test/crew.mjs` (1).
4. Restart the website when that is safe. Only then `scene_audit.py` and `part_run.py` (also `studio/tools/next/part_run.py`, the same file today): the old website does not know the new names of the faults. In between, the final video of a new film waits; nothing wrong gets through.
5. **Every new film in production:** `node studio/web/cli.mjs check <film> --quick`. Otherwise its final video waits with "not measured".
6. The five skill files (`ready/skills/` to `.claude/skills/`): today's text plus a short part at the end.

Films without the cure line: `node studio/web/cli.mjs arms <film>`. Scenes where somebody runs **or changes place fast** are then drawn again: 12 of 37 in shadow2, 8 of 25 in auto12232, none in blockyclassic. Do not do this to finished films without need.

**Undo:** put the copies back, `make_edits.py <file> --undo`, restart the website. Leave `run_arms.py` in place as soon as one film uses it.

## Risks
- The daily film can now stop before the final render and wait for a person. In a film of 150 scenes expect about 3 false alarms that must be explained or approved.
- With corrections open during the install, the number of faults jumps and the program may take repairs back.
- A later change in `run_arms.py` draws all scenes again that use it.
- It moves both arms of a runner. Things in the hand need `grab`, `hold` or `pin`.


## Switched on, 2026-12-24 about 18:30
- The arm and leg measuring is now part of every scene check, for all agents and for the "Check every scene" step.
- First whole check of the nine-minute film `everything` with it (`node studio/web/cli.mjs check everything --quick`, 4 min 43 s): **no arm or leg fault in its 156 scenes**, and none of the false alarms I had expected (backs, `view`, `w97`).
- Still open there: `herface` (R stands 0.532 m from where the scene before left them, limit 0.45) and notes about three equal moves or sizes in a row. These are notes for the repair step, not arm faults.
- This is a measurement by a program. The moving preview still has to be looked at.
