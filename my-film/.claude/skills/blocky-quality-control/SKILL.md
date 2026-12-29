---
name: blocky-quality-control
description: "Use when a film has animation: blocky / Roblox Style and stills, a preview or the finished video are checked: does it look like Roblox, faults that only block films have, which program finds which, three stills per scene, repair at the cause, what must never be in a film or delivery, order of checks, and what may honestly be said."
---

# Checking a block film

## Purpose
Find the faults of this style early and repair their cause, not the picture.

## When to use
After `shots.py` (numbers), after the stills, after the preview, before delivery. The general check with Gemini and scoring is `visual-quality-control`; do it too. For Shorts also the review in `shorts-retention-strategy`.

## Techniques
**Order: cheap first.** Numbers, then stills, then strips, then the preview, then the whole video. The commands stand in "How we do it".

**Does it look like Roblox?** (decision of the director, 2026-12-23) On the first still:
- box torso, thick box arms, small round head, no neck; the face a flat drawing
- painted clothes with folds and seams, chunky block hair
- warm golden light, a bright edge on every person, no dark face
- a stranger says "Roblox" without being asked. If somebody says "some 3D cartoon", stop and look for the cause.

**Faults of block films**

| Look for | Usual cause | Repair |
|---|---|---|
| Big head, nose, ears, fingers | the old body: `BODY = "toon"` in `shots.py`, or the Three.js engine | delete the line; use Blender |
| FALLBACK BODY in the output | the rig file is missing on this PC | bring it back to its place, draw again |
| A hand covers the face or stands beside it | gesture above chest height | pose from the first group in `blocky-animation`, or camera from the other side |
| Only one eye or no face | camera beside or behind the person | camera on the side the person faces, 0 to 45 degrees |
| Face changes with the cut | first entry of `face` differs from the end of the scene before | same face over the cut, change on a word |
| Feet of a seated person hang in the air, or the body sinks into the seat | seat made for another size, or pose `sitr` or `sitlow` | `situp` or `sit`; chair or stool with `size` of this person |
| An old face flashes for a moment | an entry in `face` has a length and ends before the next begins | leave the length off |
| Held thing looks tiny | it is small and the hands are big | `size` in the scene, the same in all scenes |
| Hand beside or inside the thing | `hold` starts before the hand is there | start `hold` when the pose arrives |
| Arm bent like rubber, hand far from its target | the pose was made for long thin arms | milder pose, person nearer; body faults into `blocky-rigging` |
| Arms of two people inside each other | they stand as close as the old narrow people | about 1.6 m between grown people side by side |
| Backpack, cape or long hair in a chair or wall | clothes were never seen seated | other seat, other clothes |
| Person floats or stands in the floor | hill without `GROUND`, thing under the feet | check the floor function, `z` counts from the floor |
| Rider slides on a car | place given by hand | `ride` together with `go` |
| Head cut at the sides | camera too near for a tall picture | further away (`blocky-cinematography`) |
| Same face for a whole scene | one word in `face` | a change on the word that causes it |
| Mouth moves for the wrong person | `VOICE` missing or wrong | fix the name in `shots.py` |
| Dead crowd or everybody in step | `crowd` missing, same start times | choose a crowd mood, shift reactions by .2 to .4 s |
| Dark face although it is day | own light of the person is missing or the look is old | look `gold`, or `people` in the mood (`blocky-lighting`) |
| Lamp off but the room stays bright | lamp has another name in this place | names in `README.md` of the engine |
| Flicker on edges or far blocks | two faces in the same place, too thin parts | move one of them by a centimetre, make it thicker |
| Something jumps at a cut | two scenes of one moment disagree, or a change sits on the cut picture | same place, pose, thing, light on both sides; first change .10 s later |

**Repair at the cause.** Write fault, cause, change. Same fault in three scenes: the cause is in the library or the rule, not in the scenes. Library files are shared: a change there needs a new look at every film that uses them.

**What must never be there.** For every scene, the cover and the delivery folder:
- no Roblox logo; no clothes, hair, faces or items of its catalogue; none of the HD faces of the rig pack; no menu, sound or map of the game;
- the rig file (`Starter_Blocky_Rig.blend`) in no film folder, project folder, delivery or upload. The figure in the finished video is allowed, the file may not be shared;
- no hero, outfit, place, title phrase or scene of a creator in `competitors.json`;
- every sound and every sky picture with its licence; no music in a story.
One find stops the delivery.

**Story check on the pictures.** Lay the middle pictures of all scenes next to each other without text. Somebody who does not know the script tells the story. Then ask: in which pictures is the rule visible?

**Words for the report.** *Measured* (program and number), *seen* (who looked, which pictures), *heard* (who), *estimate*. A passed check means the known faults are missing, not that the film is good.

## How we do it
1. `node studio/web/cli.mjs data <film>`: which body (then `body` and `fallback` in `plan.json`), feet, hands, jumps in the movement. No drawing needed.
2. `python -X utf8 studio/tools/cuts.py <film> --probe`: cuts, camera in walls, hidden faces.
3. `blender -b --factory-startup -P studio/tools/scene_audit.py -- <film>`: contact, floating, off the frame, blur. It fits the classic body since 2026-12-23 (before, it reported every painted face as missing). In `blockyclassicw` it found two real faults, both while somebody sat down: a leg that stretched by 49 % and feet that slid. "hardly moves" for a listener is a remark, not a fault.
   - **Captions:** `qc.py` compares their times only. In `blockyclassicw` it said "ok" while all captions sat below the picture, because `src/films/mommy/CastFilm.tsx` was made for tall films only. Since 2026-12-23 it also places captions in wide films (low, in the middle). Still look at a talking frame of the finished video, tall and wide.
4. **Three stills per scene**: first, middle, last picture. Look at every single one.
5. Strips with pictures 3 to 7 apart for each fast action: `node studio/web/cli.mjs strip <film> <scene>`.
6. `python -X utf8 studio/tools/scene_look.py <film>` on the preview: too dark, subject lost.
7. Whole video at normal speed, once without sound, once with somebody who hears it.
8. `D:/studio/venvs/audio/Scripts/python -I studio/editor/qc.py <film> <video>`.

## Examples from our films
- Three stills of each scene of the test film `blockyclassic` (2026-12-23, `C:/Users/gabri/studio-cache/classic/t1/`). Found on them: in `walk` only one eye in the middle still; in `say` the first still looks away; feet, present and faces are right.
- A checked fault with its cause: "scene `lift`, 0.6 s: hand 4 cm beside the present. Cause: `hold` starts at .30 while the body still bends down. Change: `hold` at .62." (Made up; the test films do it right with .62.)
- All stills on one sheet: `python -X utf8 studio/tools/sheet.py <out.jpg> 6 260 <folder>`. This showed on 2026-12-23 that the lowest part of the tall test pictures is only ground.

## Common mistakes
- Looking at one good still per scene.
- Judging movement from stills, or sound from a loudness number.
- Repairing the rendered picture or hiding a fault under a caption or a flash.
- Rendering everything again after one change. Only changed scenes are drawn.
- Ticking a program's list and never watching the film.
- Calling a Gemini answer proof. Its times can be 1 to 2.5 s off.

## Quality checks
Ready to deliver when all are true:
- [ ] `style.json` says blocky, `plan.json` says `body` classic and `fallback` null, every scene comes from Blender
- [ ] it looks like Roblox at first sight, and clothes, hair, faces and story are ours
- [ ] no open movement, cut or contact finding without a written reason
- [ ] three stills of each scene looked at, by name; the face is free in all where it matters
- [ ] opening: 0.0, 0.5, 1.0, 2.0 s clear without sound
- [ ] 60 pictures a second, right size, no black, frozen or white picture
- [ ] voice clear, somebody listened, `"music": null`
- [ ] nothing from the list "must never be there", rig file in no folder of the delivery
- [ ] captions cover no face; nothing important in the lowest 22 % or right 12 % of a Short

## Sources
- Look: `research/roblox-style/GUIDE-KREELUX.md`, decision at the top of `research/roblox-style/PROGRESS.md`; licences: `studio/blender/blocky/assets/CREDITS.md`
- Programs: `studio/tools/` (`cuts.py`, `scene_audit.py`, `scene_look.py`, `light_check.py`, `sheet.py`), `studio/editor/qc.py`
- List of checks in the package Kreelux (`research/roblox-style/packages/`), rewritten for our engine
- `visual-quality-control`, `independent-quality-review`

## Proven
- **Nothing with viewers: no Roblox Style film has been published**, so nobody knows which faults viewers mind (2026-12-23).
- `cuts.py` and `scene_audit.py` ran on the test film `blockytest` (old body) and wrote their findings. That does not prove that they find every fault.

## Experimental
- The table of faults comes from the code, the pose sheets and the stills of one short test film.

## Lessons learned
None from a full film yet. New ones: `node studio/web/cli.mjs learn blocky "<rule>" --evidence "<scene, picture, program>" --film <film>`.

## Arms and legs in a run (2026-12-24)
- The run of the engine (`runcycle`) moves the hands around a fixed point in front of the hips. When the body leans forward the elbows bend backwards. shots.py therefore ends with `import run_arms; run_arms.on(globals())` (`node studio/web/cli.mjs arms <film>` puts it there). Only scenes where somebody runs or changes place fast are drawn again.
- Block arms are short and thick: a wrong elbow looks like a broken shoulder. Look at the shoulder seam in `limbs`, picture by picture.
- Measured here: elbows, knees, arms against legs, statues; sliding feet by the check of the scene. Only seen: a block arm that goes through the chest, the hand on a thing.
