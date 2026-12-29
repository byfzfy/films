---
name: facial-animation
description: "Use when animating faces - blinks, eye darts, brow and eyelid emotion, head tilts and expression changes - for ToonFigure eye whites/brows in Remotion or Blender shape keys on blocky heads. Mouth shapes for dialogue are in lip-sync."
---

# Facial animation

## Blinks (the cheapest life signal)
- Every **2-6 s**, randomised (deterministic `random("blink-"+i)` in Remotion), never periodic.
- Duration **4-6 frames**: open -> half (1 f) -> closed (1-2 f) -> half (1 f) -> open. Closing faster than opening.
- Blink on head turns and before a new thought (natural cut points), double blink for surprise/confusion.
- Ease: lids drop fast, rise slower.

## Eyes
- **Eye darts**: 1-2 frame jumps (saccades) between targets, no in-betweens; 2-3 small darts while thinking.
- Eyes lead: eyes move first, head follows 2-3 frames later, body 5-6.
- Keep pupils converged on the target (both eyes aim at the same point); wall-eyes break appeal.
- Catchlight stays fixed relative to the light, not the pupil.
- Listening character: eyes on the speaker, blink at the end of the speaker's phrases.

## Expressions (brows + lids + mouth corners)
| emotion | brows | upper lids | mouth corners | head |
|---|---|---|---|---|
| happy | up, relaxed | relaxed, lower lid up | up | slight tilt |
| sad | inner ends up | half closed | down | down |
| angry | inner ends down, together | narrowed | tight / down | forward |
| afraid | up and together | wide open | stretched sideways | back |
| surprised | high | wide | open O | back |
| sly | one up | half closed | one side up | tilted |
Change expressions over **4-8 frames** with a 1-2 frame anticipation in the opposite direction
(brows dip before shooting up). Hold the new expression >= 12 frames.

## Remotion ToonFigure
`src/components/ToonFigure.tsx` has eye whites, open mouth and grin. Drive lids/brows with props
computed from the frame; keep expression state in a per-shot keyframe array, e.g.
`[{f: 0, emo: "neutral"}, {f: 42, emo: "afraid"}]`, interpolated with `interpolate()` on each control.

## Blender shape keys (verified: smoke_test.py step shape_keys)
```python
head.shape_key_add(name="Basis")
sk = head.shape_key_add(name="Blink_L", from_mix=False)
for v in sk.data: ...                      # move lid vertices
sk.value = 0.0; sk.keyframe_insert("value", frame=10)
sk.value = 1.0; sk.keyframe_insert("value", frame=12)
```
Standard set: Blink_L, Blink_R, BrowUp_L/R, BrowAngry, BrowSad, Smile, Frown, plus the lip-sync
visemes (`lip-sync`). Blocky heads with no mesh detail: build eyes/brows/mouth as separate thin
blocks parented to the head and animate their scale/location instead of shape keys.

## Checklist per dialogue shot
- [ ] At least one blink per 6 s on screen, none mid-word of an emotional line.
- [ ] Eye darts during thinking pauses.
- [ ] Expression change lands 2-4 frames before the line that motivates it.
- [ ] Listener reacts (blink, brow) - frozen listeners are a defect.
Score `faces` in `visual-quality-control` with a sequential-frame strip as evidence.

## Added for Normal films (2026-12-23, base-next)
Only for films whose `film.py` is made from `studio/blender/base-next`. Films made from `studio/blender/base` do not have these keys and modules; never change their engine.
- New people have simpler faces (`studio/blender/people2.py`). Twelve feelings were told apart on the turntable at every angle; brows and eye shape do most of it.
- Small mouth and face keys `smirk cock blush pain oo sweat teeth` fade in over a few pictures by themselves; set them on a word.
- The listener gets `still=`. A calm face first makes the one change count.
