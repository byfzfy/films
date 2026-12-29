---
name: professional-film-director
description: "Use when turning a finished script into a shot list or when judging a whole film as its director: what each scene must do, who stands where, which pictures a scene needs, tension and release over the whole film, sides and eye lines, and the order in which to fix things. Camera moves are in cinematic-camera, framing in shot-composition."
---

# Directing

## Purpose
One clear intention per scene, one line of tension over the whole film.

## When to use
Between script and `shots.py`, and again after the first full preview.

## Techniques
**Before any picture, write four things per scene:** the job (what the viewer knows afterwards), the feeling, the one thing to look at, the strongest way to show it.

**Sentence by sentence.** Every spoken sentence gets its own picture, important sentences two or three. Something happens inside each: a hand, a look, a thing that moves.

**Pictures of a talk:** one wide so we know the place, then faces, then the thing they talk about, and one wide when everything has changed. Come back to the same two or three camera places; the viewer learns them.

**Who stands where.** Draw the place from above first. Give everybody a goal on the floor. People move toward what they want and away from what they fear.

**Sides.** A looks right, B looks left, until we see somebody cross. Whoever walks to the right goes on to the right after the cut. Eye lines meet: child up, adult down.

**Tension line.** Give every scene a number from 1 to 10. It may never be flat for four scenes. Before the highest point comes the quietest one.

**Give the best picture to the turn,** not to the opening. The opening gets the clearest picture.

**Hold back.** A wide of the danger only once, at the moment it counts.

**Muted story.** Read only the pictures. If the story is gone, the voice did the work of the pictures.

## How we do it
```python
# shots.py: comment = job and feeling, then the scene. One block per sentence of the script
# job: we learn that the rope moves although it is tied to 600 pounds | feeling: cold | look at: the knot
# sh(("h4", None, A), "slip1", "out", "outnight", CAM, ACT, rope=rp(slip=...), hit=[.55])
```
In the new template every move also carries `why=`, and the free field `idea=` keeps the job of the scene in `plan.json`.
Order of work: floor plan, key poses, stills of all scenes on one sheet, times, camera, light, effects. Do not polish a scene before the whole film can be watched once in rough form (`preview`).

## Examples from our films
- Quiet before the turn: `studio/blender/fallup/shots.py:200` (`boilersdont`): one face, three words, after 20 seconds of falling.
- A clue in passing: `studio/blender/fallup/shots.py:174` to `:177`: gloves at breakfast, "It is June".
- Danger once in full: `studio/blender/shadow/shots.py:90` (`giant`), later only parts of it.
- One lamp explains the solution: `studio/blender/shadow/shots.py:121` to `:126`.

## Common mistakes
- Pictures that repeat the sentence word for word. Show its consequence.
- All scenes with the same size, same angle, same length.
- A person who waits for their line.
- Fixing a scene three times that should be deleted.
- Following the loudest review. Look at the frames first.

## Quality checks
- One sheet with one still per scene, read like a comic, without text.
- `film.py -- <out> data`: list of scenes with length, move and reason.
- The seven story questions (`cinematic-screenwriting`) on the finished preview, not on the script.
- Reviews: always the same question for the whole film (`node studio/tools/review_rounds.mjs <folder> 3 new=<video>`), complaints checked on real pictures.

## Sources
- Murch's Rule of Six (link in `scene-continuity`), AnimSchool lecture notes (link in `cinematic-camera`), both read 2026-12-23
- `CLAUDE.md` section 19: rules of the director for every video

## Proven
- One picture per sentence, next actor already present, danger with one readable cause: each came from a mistake that reviews and frames showed (Shadow v2).

## Experimental
- Tension numbers per scene, three fixed camera places per talk. Not used in a finished film yet.
