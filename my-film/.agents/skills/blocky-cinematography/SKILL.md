---
name: blocky-cinematography
description: "Use when a film has animation: blocky / Roblox Style and cameras are planned: framing wide block shoulders and small heads tall and wide, standing on the side the person faces, showing scale, filling the floor, staging a rule so it is visible, cuts on spoken words, moves of cinema.py with a reason, focus and shake in the block engine, and checks on real pictures."
---

# Camera for block films

## Purpose
Block people are wide at the shoulders and have a small flat face. Framing that works for drawn people shows too little face, cuts the arms, or makes the world look like a toy.

## When to use
When the shot list gets its camera column and when `cam=` is written. Which move for which feeling, lenses and speeds: `cinematic-camera`. What belongs into a picture: `shot-composition`. Cuts: `scene-continuity`. All three stay valid; here is only what differs.

## Techniques
**1. Stand on the side the person faces.** The face is a flat drawing on the front of the head.

| Angle from straight in front | What you see (test pictures, 2026-12-23) |
|---|---|
| 0 to 30 degrees | whole face, best for talking |
| about 45 | whole face, body has depth: the normal place |
| about 70 | one eye |
| 90, from the side | a sliver of an eye: only when the face does not matter |

When somebody turns or walks away, cut to the new side or let them turn back on the word.

**2. Shoulders decide the size in a tall picture.** The picture shows `36 / lens x distance` metres in height and only 0.56 of that in width. From hand to hand a person measures 4 units, the head 1.2.

For `SIZE` 1, hair not included: height 2.0 m, hand to hand 1.6 m, torso .8 m, head .5 m, eyes at 1.8 m. For others multiply by `SIZE`. Big curls make the head .7 m wide. (Calculated from `U` and `SCALE` in `classic.py`; stills of 2026-12-23 with known picture heights agree.)

| Picture height | Tall 1080x1920 | Wide 1920x1080 |
|---|---|---|
| 1.15 m (`close` in `see()`) | the head with normal hair fits when you aim at 1.75 m (seen); big curls are cut | face with shoulders |
| 1.5 to 2.0 m (`medium` is 1.75) | the real close picture: head and shoulders, arms cut at the sides (seen in the test film at 1.55 m) | 2.0 m: two people side by side on a sofa, heads to laps, arms just inside (seen in `blockyclassicw`, scene `pale`) |
| 2.8 m (`full` is 2.75) | one whole person, but **both hands are cut** (seen); 3.2 m shows the hands too (seen) | one person to the knees with much room, or three people |
| 5 to 6 m | two people and the place, faces small (seen at 5.5 m) | place first, people small |

("Seen" = looked at in a still on 2026-12-23; the rest is calculated. The height rule `36 / lens x distance` is the same in both formats; a wide picture is 1.78 times as wide as high.) `see()` looks at 1.50 m for `close`. That is under the chin of these people and leaves no room over the hair: write position and target yourself, and aim at about 1.75 x `SIZE` for a close picture.

- **Two people side by side need 3.2 m.** In a tall picture put one nearer and overlap the shoulders instead of moving back.
- **Faces are small.** The head is about a quarter of the height of the person. Whenever the feeling matters, go to `medium` or nearer.

**3. No empty floor.** The buttons cover the lowest 22 % of a Short, so nothing important goes there, but it should not look forgotten: a dark thing close to the camera, a shadow, a path that leads to the person, or a nearer, lower camera.

**4. Real scale.** Clean blocks look small. Three ways to make them big: camera below 0.6 m with 22 to 28 mm; something everybody knows next to it (door, boat, bicycle); fog between near and far. One of them is not enough for a giant.

**5. The rule gets the best place.** Before the camera is chosen, say where in the picture the rule is visible (lamp above, water below, colour on the arm). In tall films stack: rule above, face in the middle, hands below it.

**6. Actions.** Lifting, giving and pushing are clear from about 45 degrees too. Use the pure side only for a fall, a race or an outline against the sky. Thick arms hide things: the free side of the held thing looks at the camera.

**7. Cut on a word, and never change on the cut.** Each cut sits on a spoken word. No new pose, face or hand on the first picture of a scene: it starts in a settled state and changes later. The guide's example film has about 43 cuts in 2 minutes; that is its number, not a rule for ours.

**8. Two people of different height.** Tall: the smaller one nearer and lower. Wide: camera at the eyes of the small one, then the big one looms by itself.

**9. Moves.** `hold push pull travel orbit crane reveal track whip dollyzoom rack`, each with `why=`. A quarter of the scenes stand still. Special for blocks:
- `track` also follows a vehicle by its name and a rider in it.
- `orbit` shows that the world is real 3D: once, at the turn, 25 to 40 degrees, and it ends in front of the face.
- `reveal` from behind a wall edge or a locker: straight edges make it very clear.
- `dollyzoom`: straight walls bend visibly. Strong once, cheap twice.

**10. Focus.** `focus="Name"` and `fstop`: 4 to 5.6 with two people, 2.2 to 2.8 for a face. Below 2 the toy look comes back, because small things look blurred like that.

**11. Shake and hit.** `hit=[seconds]` on the picture where it touches; `hitk` makes it weaker or stronger. Never on a calm scene.

**12. First picture.** Whole subject, one place to look, no cut before 1 s, no fade, no white picture.

## How we do it
```python
cam=hold((.50, -2.05, 1.60), (.44, .1, 1.50), 50, why="his smile falls, nothing else moves")
cam=push((2.06, -2.95, 1.12), (2.20, .1, 1.00), 48, why="we come close to the question", by=.14)
cam=track("Bo", why="we walk with him to the present", off=(.55, -5.6, .20), h=1.02, lens=44)
at=("p1", "door", -.1)      # the scene starts .1 s before the word "door" of line p1
```

## Examples from our films
- The first three lines above are the scenes `face`, `say` and `walk` of `studio/blender/blockyclassic/shots.py`, the test film with the classic body.
- Seen on its stills (2026-12-23, `C:/Users/gabri/studio-cache/classic/t1/`): in `face` the head with curls takes about 80 % of the width and the feeling is clear. In `walk` he goes straight across the picture and shows only one eye: walk a little towards the camera instead. In `joy` the lowest quarter is only grass: correct for the buttons, but empty.
- In `say` the sitting person first looks away to the side: one eye. As soon as she turns to the camera the picture works.
- Made up, lamp story: the house goes dark. Low camera at the garden gate, 24 mm, lamp in the upper third, your face lit from it below. When it goes out, the camera does not move.

## Common mistakes
- The camera behind the shoulder of the person who has the feeling.
- Everything at eye height, in the middle, 5 m away. That is how a game looks, not a film.
- A push on every scene.
- Distances copied from a film with the old body (`blockytest`, `blockywide`, `blockydrive`), or from the tall version into the wide one.
- Hair, a hat, a raised arm or a lamp in front of a face.
- A camera inside a wall in small rooms: ceilings and walls are real here.

## Quality checks
1. `node studio/web/cli.mjs data <film>` lists every scene with move and reason. Read only the reasons, one after the other: they tell the story.
2. `python -X utf8 studio/tools/cuts.py <film> --probe`: camera inside something, hidden faces, jump cuts, three same sizes in a row.
3. `plan.json` holds the place of each head (`at`: 0 to 1 from the left and the top). For a Short: not over .88 to the right, not under .78.
4. **Three stills per scene** (first, middle, last), each one looked at and shrunk to 200 pixels: name the subject, see both eyes, say whether the rule is active.

## Sources
- `studio/blender/cinema.py` (first lines, `SIZES`, `AIM` and `why=`), `studio/blender/blocky/engine.py` (first lines), `studio/blender/blocky/classic.py` (sizes)
- Side the person faces, cuts on words, no key on the cut picture, three stills: `research/roblox-style/GUIDE-KREELUX.md`
- Size next to a known thing, new places: `research/roblox-style/COMPETITORS.md`, section 3

## Proven
- **Nothing with viewers: no Roblox Style film has been published** (2026-12-23).
- Seen on our own pictures: which angles show the face (table 1).

## Experimental
- The table of picture heights is calculated. Lens and angle numbers are working rules. The older head measurements of this page belonged to the old body and were removed.

## Lessons learned
None from a film yet. New ones: `node studio/web/cli.mjs learn blocky "<rule>" --evidence "<scene, picture>" --film <film>`.
