---
name: blocky-facial-expressions
description: "Use when a block face must show a feeling or speak in a Roblox Style film: the 24 flat drawn faces that snap on a spoken word, where to put the change, eyes and looks, mouth pictures from our own voice, tears and blushing, keeping hands off the face, and how big a face must be on a phone."
---

# Faces of block people

## Purpose
The face is what people stay for. Here it is a flat drawing on the front of the head. It does not melt from one feeling into the next: it snaps, and the snap is the acting.

## When to use
When writing `face` and `eyes`, in every close picture, and when somebody speaks.

## Techniques
1. **24 finished drawings**: neutral happy grin laugh proud smug sad cry worried scared shocked panic angry furious determined disgusted confused bored sleepy asleep embarrassed hopeful relieved evil. Only these names exist.
2. **It changes from one picture to the next, on a word.** The time may be the word itself: `(("p2", "never", 0), "shocked")` means line p2, word "never", no delay. That is better than a second, because it moves along when the voice changes.
3. **Not on the first picture after a cut.** The entry at 0 says which face the scene starts with. The first change comes later, on a word inside the scene, so the viewer sees both faces.
4. **Pick faces that are far apart.** With a hard change a small step (happy to grin) looks like a mistake, a large one (hopeful to shocked) like acting.
5. **One feeling at a time**, usually until the next word that matters. Three faces in one second are noise. Leave the length off: the next entry replaces the face. With a length, `(1.2, "shocked", .8)`, the older entry without a length comes back afterwards. So a small gap before the next entry flashes the old face for a moment.
6. **No entry means the face of the pose.** `celebrate` laughs by itself. Write the face down when it must be another one.
7. **What each drawing has**: wide white eyes only for shocked, scared and panic. Tears run for cry, sweat for scared, panic and embarrassed, red cheeks for embarrassed, a vein for furious. The eyes are always black.
8. **Eyes first, then the head.** `eyes` moves the black ovals a little, in small steps. That is hardly visible from far away; let the head or body turn too.
9. **The mouth follows our voice file.** `VOICE` in `shots.py` says which voice belongs to whom. Eleven mouth pictures switch with the sounds; the feeling stays in the eyes, brows and corners of the mouth. Do not animate the mouth by hand.
10. **Keep hands away from the face.** A hand is nearly as wide as the head (1 unit against 1.2). Gestures stay at chest height. The program lowers the hands of a person who speaks, in the usual talking poses only.
11. **Camera on the side the person faces.** Straight from the side there is almost no face left (`blocky-cinematography`).
12. **Silence.** Hold the face about half a second after the last word.

## How we do it
```python
face=dict(Pip=[(0, "hopeful"), (("p1", "friend", 0), "embarrassed")])   # starts hopeful; snaps on the word "friend" of line p1
eyes=dict(Pip=[(0, "Bo"), (1.15, "camera")])                             # a person, a place (x, y, z) or the camera
VOICE = dict(Pip="pip")                                                  # person: role in script.json
```
```
blender -b --factory-startup -P studio/blender/blocky/sheets.py -- <out.jpg> expressions <film>
blender -b --factory-startup -P studio/blender/blocky/sheets.py -- <out.jpg> speech <film>
```

## Examples from our films
- `studio/blender/blockyclassic/shots.py`, scene `face`: Bo grins, .45 s neutral, .95 s worried, and nothing else in the picture moves. On the stills of 2026-12-23 (`C:/Users/gabri/studio-cache/classic/t1/`) the three faces are clearly different.
- The same film, scene `say`: hopeful, then scared on the word "something", shocked on "bed".
- All 24 faces: `C:/Users/gabri/studio-cache/classic/s_expressions.jpg`; the mouth pictures: `s_speech.jpg` beside it. Close neighbours on the sheet: neutral and happy, sleepy and bored, angry and determined. Do not snap from one to its neighbour.

## Common mistakes
- A name that is not in the list, for example `calm`: no drawing has that name; use `neutral`.
- `shocked` for everything. Keep it for the one real shock of the film.
- Hiding the change in the cut. The viewer sees two different people instead of one who feels something.
- `facepalm`, `wave`, `pointup`, `reachup` or `fistup` while the face matters: the hand stands in front of it or right beside it.
- A wide open mouth of a person who does not speak while somebody else does.
- Text on top of a face. Keep the lower 22 % and the right 12 % free on Shorts, and faces out of them.

## Quality checks
- The picture before and the picture on the word side by side: two clearly different faces, and the word is right.
- Shrink a close picture to 200 pixels: can a stranger name the feeling?
- Three stills per scene: is the face free in all three? `engine.py ... probe` looks for hidden faces too. Since 2026-12-23 it aims at both eyes and the mouth and also notices arms, hands and other people (before, it left out everything that belongs to people). It says nothing when only half of a face is covered, or when the head is bent down or turned away: look at the stills for that.
- Lips: look at pictures of a word with M, B or P. The mouth must be closed there. Whether it feels right with the sound only somebody who hears it can say.

## Sources
- `studio/blender/blocky/classic.py` (`FACES`, `draw_face`, `TALKY`), `studio/blender/blocky/engine.py` (first lines, `calm`, `mouth`)
- Snap on a word: `research/roblox-style/GUIDE-KREELUX.md`. That guide uses ready face pictures of a pack; we draw our own and never use those
- Example: `studio/blender/blockyclassic/shots.py`

## Proven
- Nothing with viewers: no Roblox Style film has been published (2026-12-23).

## Experimental
- All times above are working rules of this studio. That a hard change reads better than a soft one is the guide's opinion and the director's choice, not measured.

## Lessons
`node studio/web/cli.mjs lessons scenes <film>` before the step. New ones with `... learn <category> "<rule>" --evidence "<proof>"`. A lesson without proof stays untested.
