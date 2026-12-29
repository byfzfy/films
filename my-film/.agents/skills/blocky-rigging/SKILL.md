---
name: blocky-rigging
description: "Use when a Roblox Style film needs a person who bends, holds, sits or rides: how the classic blocky body is built, where the rig file lies and why it never leaves that place, what short thick arms and legs can do, sizes, how to check the rig, and which limits to plan around."
---

# Block people: the body and its joints

## Purpose
A block body has few parts, so every wrong joint is visible. This skill keeps elbows, knees, hands and feet right.

## When to use
When a new person is added to `world.py`, when somebody holds, pushes, sits or rides, and when hands or feet look wrong in a still.

## Techniques
1. **The body is the Blocky rig of the Roblox Starter Rigs** (Softy and Paribes). `classic.py` takes the skeleton and seven plain shapes from it and nothing else. Clothes, hair and faces are ours.
2. **The rig file stays outside the project**: `D:/studio/assets/starter-rigs/`. Use in videos is allowed, sharing is prohibited. Never copy it into a film, the project, a backup in OneDrive, a delivery or an upload, and never save a Blender file that contains it there.
3. **If the file is missing**, boxes of our own take its place and every output says FALLBACK BODY. Good enough to work on, not to deliver.
4. **You place hands and feet, never angles.** The program works out elbows and knees. The joints bend softly, like rubber.
5. **A pose is numbers**: `hip`, `lean`, `side`, `tw`, two `hands`, two `feet`, `nod`, `yaw`, `tilt`. Axes of a person: x forward, y to their left, z up. The poses were written for the older thin body and are converted by the program.
6. **Proportions in units**: torso 2 wide, 2 high, 1 deep; each arm and leg 1 x 1 x 2; the head is about 1.2 across. From hand to hand that is 4 units: more than three times the head. One unit is `U` times `SCALE` in `classic.py`.
7. **The arms are short and thick.** From shoulder to the end of the hand less than two units. They cannot cross, cannot meet behind the back and cannot reach the top of the head without covering it. When a target is too far, the shoulder gives way a little and the back leans. Move the person nearer instead.
8. **Hands are blocks.** Names such as `flat`, `grip` or `point` only tilt the end of the arm. Pointing is done with the whole arm, holding is done with two hands on two sides.
9. **Held things are bigger.** Small things that somebody carries in the film are drawn 1.4 times as large in every scene, by the program. Seen on the test film: the present is easy to see between the hands. Another size: `size={"gift": 1.8}` in the scene, the same in all scenes. In one hand a small thing is pushed out to the end of the arm, because the wide hand hid it (seen and repaired on 2026-12-23): a key and a phone read well when the arm is raised (`point`, `phone`). A cup needs the word `"up"`: `hold=dict(cup=[(0, ("Bo", "R", "up"))])` keeps it upright, best with the pose `phone` and the person turned so that the hand comes toward the camera. A phone shows its edge, not its screen: for something on the screen cut to the phone alone.
10. **Legs stand wider and bend less.** A knee bends by at most about 133 degrees. Deep squats sit a bit higher than with the old body.
11. **Seated people have both feet on the floor.** The program sets them on the front edge of the seat for this. Seats of the library are .46 m high for size 1; for a child build the chair or stool for the person: `thing("stool", "stool", size=.78)`. `SEATS` in `studio/blender/blocky/places.py` gives the places to sit, `RIDES` those in vehicles. Seen on the test film: both soles down. The poses `sitr` and `sitlow` hang in the air on the sheet; take them only where the legs may hang. Seen in pictures after the seats were rebuilt: kitchen chair, desk chair, school chair with a child, sofa, both beds, waiting chair, bench, swing, car, boat and scooter (`studio/blender/blocky/pictures/classic_seats.jpg`). People sit on the front edge, so from the side there is empty seat behind them.
12. **Size** comes from `SIZE` in `shots.py`. `build` only knows big, slim and old here (`blocky-character-design`).
13. **Things are held by the engine**, `hold={thing: [(second, (person, "both"))]}`. Never move a held thing by hand numbers.

## How we do it
```python
# world.py: (look, seed for blinking and small movements)
CAST = dict(Bo=(dict(skin="#8a5634", hair="curls", hairc="#241a1c", top="#f0b429", wear=["stripe", "watch"]), 11))
```
```
blender -b --factory-startup -P studio/blender/blocky/sheets.py -- <out.jpg> poses <film>
blender -b --factory-startup -P studio/blender/blocky/sheets.py -- <out.json> check <film>
```
Sheets: poses, poses2, poses3, acts, characters, outfits, expressions, speech. The body is the one of the film, otherwise classic; a further word `toon` or `classic` chooses it.

## Examples from our films
- `studio/blender/blockyclassic/shots.py`, scene `lift`: pickup, heavy, carry with the present in both hands; scene `say`: Pip on the stool. Stills of 2026-12-23: `C:/Users/gabri/studio-cache/classic/t1/`.
- Every pose on this body: `b_poses.jpg`, `a_poses2.jpg` and `b_poses3.jpg` in `C:/Users/gabri/studio-cache/classic/`. The files with a are a little older: nine poses were changed after them (finger, think, push, pushhard, catch, sitr, lift, kneel, armscrossed).

## Common mistakes
- A gesture that was planned for thin arms: hand to the chin, whisper, phone at the ear, arms crossed. The hand is nearly as wide as the head.
- `armscrossed`: these arms cannot cross, so the pose now uses the hands of `hips`.
- A person on a chair with a standing pose. Use `situp`, `sit` or `sittype`.
- Lying poses without a look: on the sheet a hand of `upB` stands lower than the floor plate.
- Too little room. A grown person is about 1.6 m wide from hand to hand. Doors and aisles of the library are now made for that; rooms and things you build yourself must be too.
- New hair, hat or clothing words that nobody built.

## Quality checks
- `node studio/web/cli.mjs data <film>`, then look into `src/films/<film>/plan.json`: `body` is classic and `fallback` is null. The output has a line BODY too, but it can be cut off in long films.
- `check` for the cast of the film. It measures the classic body since 2026-12-23. On three builds and 126 poses it still names `pushhard` (one foot .04 m under the ground), `facepalm` (hand .30 m short of the face) and `sprawl` (hand .16 m short): look at a still before using these.
- Look at every person from the front, the side and three quarters before the first scene is built.
- Seated scene: floor and both soles in one still.
- Look at a strip of pictures of each lifting, sitting and riding scene, not at one still.

## Sources
- `studio/blender/blocky/classic.py` (first lines, `JOINTS`, `PARTS`, `redo`, `body_pose`), `studio/blender/blocky/engine.py` (first lines, `thick`, `around`)
- Licence and makers: `studio/blender/blocky/assets/CREDITS.md`
- Look: `research/roblox-style/GUIDE-KREELUX.md`; decision and state: `research/roblox-style/PROGRESS.md`

## Proven
- Nothing with viewers: no Roblox Style film has been published (2026-12-23).

## Experimental
- The body is new and still being changed. Everything above comes from the code and the first sheets of 2026-12-23.

## Lessons
`node studio/web/cli.mjs lessons scenes <film>` before the step. New ones with `... learn <category> "<rule>" --evidence "<proof>"`. A lesson without proof stays untested.
