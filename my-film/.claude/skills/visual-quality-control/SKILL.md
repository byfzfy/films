---
name: visual-quality-control
description: "Use after every preview and before every delivery: which faults to look for (hands, feet, faces, sides, flicker, frozen pictures, captions, sound, continuity, story), which program finds which fault, how to look at pictures and playback, how to use Gemini as a second reviewer, scoring with qc_gate.py, and what may honestly be claimed."
---

# Quality control

## Purpose
Find faults before viewers do, and never say more than was really looked at.

## When to use
After each changed scene, after the whole preview, and on the final file.

## Techniques
**Three rounds, always in this order**
1. **Programs** find what can be measured.
2. **Eyes** on pictures at full size and on strips of pictures 3 apart. A still cannot show movement.
3. **Playback** of the whole film: once normal, once without sound, once only listening.

| Fault | How it is found |
|---|---|
| foot slides, floats, person inside a thing, jump, frozen | `scene_audit.py` |
| camera inside a wall, face hidden, cut out of the frame | `scene_audit.py`, `film.py ... probe` |
| arms or legs flicker in front of and behind the body | `flip_audit.py`, then look at the pictures |
| too dark, person does not stand out, jumps in light | `scene_look.py` |
| place, side, hands, light do not match across a cut | `cuts.py` (new films), both pictures side by side |
| hit without sound, late sound, holes, words covered | `sound_look.py` |
| words different from the script, captions too wide or too short | `qc.py` |
| frozen or black pictures, wrong size, wrong speed | `qc.py` |
| grip in the air, wrong eye direction, weak face, odd arm | only eyes: full-size crops of hands and faces |
| boring part, confusing sentence, weak ending | only people (Gemini as a helper, viewers in the end) |

**A changed scene:** check it, the scene before and the scene after.
**Every fault gets a line:** `film, second, what is wrong, how bad, what to do`. Blocker (breaks the story or looks broken), major, small.
**Fix the cause, not the report.** After a fix the same check runs again on the new pictures.

## How we do it
```
node studio/tools/inspect.mjs <film> --quick                                               # all measured checks, only changed scenes
D:/studio/venvs/audio/Scripts/python -I studio/editor/qc.py <film> <video>                 # the finished file
python studio/tools/motion_strip.py strip.png "<folder>/f_%05d.jpg" 8 240 0:48:3           # movement as one picture
python -X utf8 -I scripts/hook-check.py <video>                                            # the first seconds
node studio/tools/review_rounds.mjs D:/studio/<film>/reviews 3 new=<video>                 # Gemini watches the whole video three times
```
**Gemini as a reviewer:** give full-size pictures and ask one exact question; the whole film gets always the same question; compare two versions blind with swapped order. Complaints are hints: check each one on the pictures. A total score moves by one point on its own.

**Scores** (only for big reviews): 20 categories, 1 to 10, anchors in `reference.md`, every score with a file as proof. `D:/studio/venvs/audio/Scripts/python -I .claude/skills/visual-quality-control/qc_gate.py <scorecard.json>` stops everything below 8 or without proof. A still stretch of more than a second caps movement at 5.

## Examples from our films
- Shadow v2: all stills were fine, but the strip showed 1.8 s of a standing opening. New: tug, rest, tug.
- Fell Up: `flip_audit.py` found arms that jumped in front of and behind the body; turning people by 3 to 6 degrees fixed it (`studio/blender/fallup/shots.py`).
- Strength: comparing both sides of each cut found a kitten that changed its place.
- No Shadow: the captions were fine in every still and still covered the title in motion.

## Common mistakes
- "It runs" or "all checks passed" as a claim that it looks good.
- Small pictures for hands and faces.
- Believing the loudest sentence of a review, or none of them.
- Fixing five things and looking once.
- Writing "reviewed" when nobody saw the video. Write "none".

## Quality checks
Before delivery every line needs yes and a name: whole film watched; watched without sound; sound heard (by whom?); all scenes checked by programs; every changed scene and its neighbours looked at; captions spelled right; first and last picture looked at; the file itself, not the preview.

## Sources
- `research/studio-upgrade/BRIEF.md`, part 13 (list of faults)
- First lines of every program in `studio/tools/` (they say what is measured and where the limits are)
- `REVIEW_HISTORY.md`

## Proven
- Strips instead of stills, crops instead of small pictures, blind pairs instead of total scores: each one found or disproved something real.
- Programs with planted faults: `scene_audit.py --fault`, `cuts.py --fault`, `scene_look.py --test` show that they can find them.

## Experimental
- Whether a clean check means more views: no data.

## Arms and legs (2026-12-24)
The director had to point out that a runner's forearms bent front and back the whole time. Every single picture had looked right. So arms and legs are judged in MOVEMENT, by a program and by eyes.
- **Program:** `studio/tools/joint_rules.py` measures elbows, knees, arms against legs, feet and statues on every tick. It runs inside `part <film> <part> check` and in the check of all scenes. Its findings have long names like `10-back-Y-L`.
- **Eyes:** `node studio/web/cli.mjs limbs <film> 1` makes sheets of moving pictures, a tenth of a second apart, close on the body, one row per person and scene. Open every sheet with Read. For each row say what elbows, hands and legs do, with the second. Copy the three letters from the picture.
- "Looks fine" is not an answer. "Cannot tell" is, when a limb is hidden.
- Never write that a movement was watched when only single pictures were opened.
- A movement fault holds the final video back until it is repaired, or explained with `notafault <film> <scene> <name> "at 1.2 s ..."`. An explanation counts only for the movement that was looked at: a changed scene is judged again.
- **Not measured, only seen:** fingers and hand shapes, a limb drawn in front of instead of behind the body, arms that the film moves in its own code while pictures are made, hands on things in Stickman.
