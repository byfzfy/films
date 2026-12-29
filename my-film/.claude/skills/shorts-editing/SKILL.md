---
name: shorts-editing
description: "Use for the craft of cutting any of our videos, Shorts and long ones: where a cut goes, cutting on action, match cuts, sound before picture (J-cut) and after it (L-cut), reaction shots, rhythm, pauses, hit-stops, loops, callbacks, captions and pattern breaks. The Remotion side (components, commands, export) is in remotion-editing."
---

# Cutting

## Purpose
Every cut answers a question the viewer has at that moment, or asks the next one.

## When to use
When the shot list gets its times, after the first preview, and when a review says "slow", "confusing" or "too fast".

## Techniques
**Where to cut**
- On the word that changes the picture, 2 to 4 ticks before it is spoken (`at=("s2", "only", -.08)`).
- On a movement: start it in one picture, finish it in the next. The eye follows the movement and misses the cut.
- On a look: they look, we see what they see.
- Not on a blink, and not in the middle of a held pose without a reason.

**When a cut cannot be perfect:** keep the feeling, then the story, then the rhythm, then where the eye is. Give up exact space first.

**Sound over the cut.** Sound of the next place 0.2 to 0.5 s early (J), or a line that goes on over the listener's face (L). Two people talking without any overlap sound like ping-pong.

**Rhythm.** Short scenes 0.6 to 1.2 s for danger, 2 to 3.5 s for feeling. Never the same length four times in a row. After the loudest moment comes the longest scene. Our middle scene length: Shadow v2 1.5 s, Strength 1.6 s, Fell Up 2.1 s.

**Something new every 1 to 3 seconds:** new picture, new fact, new sound or a silence. Not a zoom.

**Pattern break.** About every 10 s one thing that breaks the pattern: a wide after faces, a diagram, a still after chaos, a sound that stops.

**Reaction shot.** After every big line, 0.5 to 1 s of the other face.

**Pause.** Before a joke 0.2 to 0.4 s, before a truth 0.4 to 0.8 s, nothing under it.

**Match cut.** Same place on the screen, same shape or pose, other time or place.

**Callback.** A picture, thing or sentence from the first ten seconds comes back and means something else.

**Loop (Shorts).** Last picture close to the first one, last sentence runs into the first. No end card, no question, no goodbye.

**Speed change.** Change the times in the act keys, or use a hit-stop. Never stretch finished pictures: smears.

**Transitions.** Hard cut. A whip or a door only when we really go through it. No wipes, no fades in a Short.

## How we do it
```python
# shots.py: a scene starts on a word, a little early; None = start of the line, ">" = its end
A = -.08
# sh(("s2", "only", A), "drop", ...)        cut on the word "only"
# sh(("s9", None, -.40), "nothing", ...)    picture 0.4 s before the voice: we see it first
```
```tsx
// one to three words at a time, the important word yellow, moved away from a face
<Captions lines={film.lines} cuts={CUTS} keys={{ s1: ["ripped"], s13: ["protect"] }} y={(f) => (f > 900 ? 1180 : 1370)} />
```
Captions pop inside 4 ticks, stay out of the lowest 22 % and the right 12 %, and never cover eyes or hands that act.
Cuts can also be changed by hand on the website's timeline (`src/films/<film>/edit.json`); the film itself stays as it was.

## Examples from our films
- Cut on a word: `studio/blender/strength/shots.py` (`drop`): "only one problem" and the car falls.
- Picture before voice: `studio/blender/shadow/shots.py:112` (`nothing`): 0.4 s of an open eye, then "Nothing hits you".
- Voice over the cut: 57 of 100 scenes in Fell Up, 24 of 37 in Shadow v2 (measured from `film.json`).
- Result instead of way: `studio/blender/fallup/shots.py:138`, `:139`: shoe slips, shoe lies on the road.
- Callback: `studio/blender/shadow/shots.py:128` (`mirror`): the first scene again, now we know why.
- Weak: only one sound in Shadow v2 starts before its picture (`caught`), and none in Strength.

## Common mistakes
- Cutting because two seconds are over.
- A zoom or shake on every cut.
- Two scenes in a row with the same size and angle: it jumps.
- Captions and big title together.
- Leaving a scene that already said its thing.

## Quality checks
```
D:/studio/venvs/audio/Scripts/python -I studio/tools/retention.py <film> <video>      # long scenes, still parts, silent holes (an estimate)
D:/studio/venvs/audio/Scripts/python -I studio/editor/qc.py <film> <video>            # frozen and black frames, caption timing and width
```
- Watch once without sound, once with closed eyes.
- Last picture and first picture of every cut side by side (`scene-continuity`).

## Sources
- Walter Murch's Rule of Six, https://cloud.wikis.utexas.edu/wiki/display/rtf318/Murch%27s+Rule+of+Six (read 2026-12-23)
- PremiumBeat, "Cutting on the Blink" (read 2026-12-23)
- Adobe on J and L cuts, https://www.adobe.com/creativecloud/video/discover/j-cut-and-l-cut (search summary 2026-12-23, page not opened; it gives no exact times, 0.2 to 0.5 s is our working value)
- `studio/knowledge/studies/2026-12-23-roommate-tiktok.md`

## Proven
- Cuts on words and comparing both sides of a cut: used and checked in every film since 2026-12-22.
- With viewers: rewind and flash openings did badly (Bridge 34.2 %, Flood 43.0 %).

## Experimental
- J and L cuts on purpose, match cuts, pattern break every ten seconds, loop ending. No comparison with viewers yet.
