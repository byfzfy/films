---
name: stickman-character-design
description: "Use when a film has animation: stick / Stickman and its people are chosen or made: traits with colour, one own mark and a behaviour, proportions measured on the reference, toon or round finish, grey far limbs, names, and how to stay away from the figures of other channels."
---

# Stick figures that are somebody

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again: cinematic 3D stick figures, first reference MindFrame Animation. For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
A figure without a face must be recognised by colour, one mark and the way it moves.

## When to use
When the cast is written and whenever a new trait is needed.

## Techniques
**1. Measures (our rig, taken from measured pictures of the reference).** Height 1.00: head about .21, limb about .10 thick from end to end, trunk a little thicker, ink line .015 to .018. No neck, no fingers, small round hands and feet.

**2. Three signs per person, in this order: behaviour, colour, one mark.** A mark is one thing: headband, tie, glasses, hood, scarf. Two marks only if the second is tiny. Take colour and mark away: if nobody can tell who it is, the behaviour is missing.

**3. Behaviour is a sentence with a verb.** "Pushes with one foot, the phone is always near", not "is lazy". Every trait has an own `idle`, `win`, `fail`, speed and restlessness.

**4. The body has its own colour.** In the reference the bodies are white and the label has the colour. Ours carry it on the body: easier to follow in lanes, and no copy.

**5. Far arm and leg are darker.** That makes crossing legs readable. The engine does it.

**6. No face.** Feeling comes from head, back, shoulders, tempo. A face on some and not on others looks like a mistake.

**7. Keep away from others' figures.** No black body with a glowing coloured line, no white figure with the orange band of the reference, no crown or beard combination of a known channel.

## How we do it
```python
CAST = dict(D="Discipline", L=dict(trait="Laziness", name="Lazy"), Y="You")
FINISH = "toon"      # two flat tones and an ink line; "round" = softly shaded
```
23 traits plus You, Shadow and Crowd: `studio/blender/stick/stick_cast.py`. Pictures: `studio/blender/stick/pictures/characters.jpg`. A new trait is one line there: colour, mark, colour of the mark, stand, win, fail, speed, restlessness, sentence.

## Examples from our films
- `studio/blender/zzsticktall/shots.py`: Discipline blue with band, Motivation yellow and too fast, Talent violet with headphones and showing off.
- `studio/blender/zzstickwide/shots.py`: the easy way is a dark violet hooded figure that leans and yawns. It never touches the hero.
- Both finishes in the same shot: `studio/blender/stick/pictures/finish.jpg`; beside a reference picture: `studio/blender/stick/pictures/finish_reference.jpg` (internal).

## Common mistakes
- Two similar colours side by side (Fear and Ego, Discipline and Focus).
- Yellow figure in front of a lamp, violet figure in front of a night sky.
- Labels that explain what the body should show.

## Quality checks
1. Picture at 200 px height: who is who?
2. The same in grey: still different?
3. No line at elbows and knees, one line around the whole body.

## Sources
- `research/controls-styles/watched/STICKMAN.md` part A1 (measured), `studio/blender/stick/stick_cast.py`

## Proven
- On pictures: figures of 23 traits were drawn and looked at (2026-12-23); bending does not open gaps.
- With viewers: nothing. No film in this style has been published (2026-12-23).

## Experimental
- Which finish viewers like better is open. `toon` is the default because it is nearer to the reference.
