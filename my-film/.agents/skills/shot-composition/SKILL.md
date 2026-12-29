---
name: shot-composition
description: "Use when deciding what is in a frame and where: size of the person, thirds, empty space, depth layers, silhouettes, leading lines, foreground frames and safe zones for tall (9:16) and wide (16:9) video, so the action reads on a phone in half a second."
---

# Composition

## Purpose
The viewer sees the important thing first, on a small screen, without sound.

## When to use
When framing a shot, choosing a cover picture, or when a review says "crowded", "I did not see it" or "empty".

## Techniques
1. **One subject per picture.** Say it in one word ("hands", "rope"). Everything else is smaller, darker, softer or gone.
2. **Size decides feeling.** Use fixed sizes so films match: eyes 0.42 m, face 0.80, close 1.15, medium 1.75, full 2.75, wide 4.6, far 8.5 (metres from top to bottom of the picture).
3. **Tall video (1080x1920).** Eyes between 30 and 42 % from the top. Nothing important in the lowest 22 % or the right 12 %: buttons sit there. Stack things above each other (threat above, person below) instead of side by side. Two faces: one near and low, one far and high.
4. **Wide video (1920x1080).** Eyes on the upper third line, face on a left or right third, more room on the side they look at. Use the free third for what they see.
5. **Depth in three layers.** Near (blurred, dark, at the edge), action, far (paler). Two layers look like cardboard.
6. **Silhouette test.** Fill the person with black. Can you still tell what they do? Hands away from the body, face in profile or three quarters.
7. **Light against dark.** Face lighter than what is behind it, or a bright edge around it. The brightest spot of the picture is the subject.
8. **Lines** (rope, road, beam, look of another person) point at the subject.
9. **Empty space** is a statement: space above for danger, space behind for "somebody could come".
10. **Colour.** One warm thing in a cold picture wins, whatever its size.
11. **Middle or third?** Middle for symmetry, shock and the first two seconds of a Short. Thirds for talk.

## How we do it
`see()` in `studio/blender/cinema.py` turns a wanted size into a camera, for any lens:
```python
# cinema
pos, at = see((0, 0), "medium", side=20, low=-.25, lens=45)              # three quarters, slightly from below
pos, at = see((0, 0), "face", side=-15, lens=70)                         # calm face, soft background
pos, at = see((0, 0), "medium", side=10, lens=40, room=.45, wide=True)   # wide video, room on the right
cam = hold(pos, at, 40, why="we wait for the answer with her")
```
`onscreen()` in `studio/blender/base/film.py` gives the place of every head in the picture (0 to 1). It is saved per scene in `plan.json`.

## Examples from our films
- Near and far: `studio/blender/shadow/shots.py:122` (`wick`): the lamp flame close to the lens, the small shadow behind it. The cause is in front, the effect behind.
- From above, to count: `studio/blender/shadow/shots.py:119` (`two`): 3.5 m up, because "she has two" can only be read from the floor.
- One word, one picture: `studio/blender/fallup/shots.py:211` (`twice`): only the rope around the waist, no face.
- Weak: the opening of Trap showed small falling figures; it held 44.5 % (Studio, 2026-12-22). The cause is our reading.

## Common mistakes
- Two events in one picture at the same time. Give each its own second or its own scene.
- Heads cut at the neck, hands cut at the wrist, a post that grows out of a head.
- An empty place next to somebody who is talked to: it looks like a missing person.
- A frame that shows the empty spot where something will soon appear.
- Dark person on dark ground without a bright edge.

## Quality checks
```
blender -b --factory-startup -P studio/tools/scene_audit.py -- <film>      # off the frame, face hidden, blurred
python -X utf8 studio/tools/scene_look.py <film>                            # too dark, subject does not stand out
```
Phone test: shrink one still per scene to 200 pixels high and name the subject in half a second.

## Sources
- `research/studio-upgrade/BRIEF.md`, part 9 (list of techniques the director asked for)
- Safe zones and sizes: `AGENTS.md` section 14, `studio/blender/cinema.py:39`
- Hits opened by us, 2026-12-22 (`viral-story-formula`): one centred subject, no title on screen (seen, not measured)

## Proven
- One big subject in the opening: supported by two weak openings of ours (Trap, No Shadow). A pattern, not proof.
- Tight framing before a reveal: checked on frames in Fell Up.

## Experimental
- Eyes at 30 to 42 % from the top, a fixed set of sizes, foreground objects in most scenes. Good practice elsewhere, not compared by us.
