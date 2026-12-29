---
name: normal-character-design
description: "Use when people are chosen or made for a Normal film (drawn people in a 3D place): simple round heads, clean thick outlines, brows and eyes that read on a phone, detailed clothes, silhouettes that differ, and how to check them on a turntable before any scene. Not for Stickman or Roblox Style."
---

# People of Normal films

> **First look at the engine.** Look at which engine this film's `film.py` is made from (the first lines of the file say it). The keys `touch`, `ride`, `props`, `gone` and `still`, `acting2.py`, `turntable.py` and the base-next examples exist only in `studio/blender/base-next`; `people2.py`, `props2.py`, `places2.py` and `camera2.py` belong to it too. A film made from `studio/blender/base` (or older) does not have them: never use these keys there and never change its engine; use the rules of this skill with the means of base/ (`studio/blender/cinema.py`, `studio/blender/motion.py`, `studio/blender/rooms/`).

## Purpose
Simple head, rich clothes, rich place. The viewer finds the hero at once and reads the feeling on a phone.

## When to use
Before the first scene of a Normal film, and when a review says "same face", "doll eyes" or "who is that". Shape language in general: `character-design`. Acting of the face: `facial-animation`.

## Techniques
- **Head:** round, two dark oval eyes, two strong brows, one small mouth line. No big shiny eyes, no lashes on everybody, no second line under the eye.
- **Tell people apart by the outline:** fill two people black. If you cannot name them, change hair, width, height or coat, not the eye colour.
- **Clothes carry the detail:** collar, pockets, cord, seam, one pattern. One strong colour per person that the place does not have.
- **The hero is the simplest one.** Side people may have beard, glasses, wrinkles, never the other way round.
- **A real difference in age:** a child is about two thirds of the adult, with a larger head for its body.
- **The far eye** stays inside the head line and goes away in the side view.
- Never a white ball with one curl or a bald white head: that belongs to others.

## How we do it
- **Film made from base/ (or older):** keep the people of that film and its kit (`studio/blender/toon25.py`). Use the rules above for colour, outline, size and clothes. Check them on stills from the front and the side.
- **Film made from base-next:** `studio/blender/people2.py` has nine people. Take one and change clothes and colours:
```python
# part of a world.py
from_leo = dict(wear="hoodie", top="#3f8fd0", trim="#2f73ad", pants="#5a4a78")   # CAST = dict(Y=(dict(PEOPLE["leo"], **from_leo), 34))
```
Only there: look at all angles and feelings first with `studio/blender/base-next/turntable.py`. In every film: give the hero one thing that stays for the whole film.

## Examples from our films
- Before: father and child of `studio/blender/auto12232/world.py` have the same face, eyes and hair.
- After: the same two in the test film, next to each other in `research/controls-styles/normal_before_after.jpg`.

## Common mistakes
- A beard or a fringe that covers the mouth or the brows: then half of the acting is gone.
- Three people in yellow in front of a yellow shop.
- Detail in the face "to make it better". It gets stiffer.

## Quality checks
- Turntable (base-next) or stills from front, half and side (base/) of every person: each feeling is clear at 160 px height, no eye leaves the head.
- Black silhouettes side by side: everybody can be named.

## Sources
- `research/controls-styles/MIKO.md`, `research/controls-styles/REFERENCES-WATCHED.md`: what was seen, with film and time (2026-12-23)
- `research/controls-styles/watched/NORMAL-MORE.md`: Niko and Ricks Clips (2026-12-23)

## Proven
- The turntable found a covered mouth, cat-ear hair and a missing eye before any scene was made (2026-12-23).

## Experimental
- That these faces keep viewers longer than the old ones. No film with them has been published.
