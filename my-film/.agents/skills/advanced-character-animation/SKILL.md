---
name: advanced-character-animation
description: "Use when animating character body performance - key poses, timing and spacing, the 12 principles applied with concrete frame counts at 30 fps, walk/run cycles with foot-lock, weight shifts, acting beats and holds - for the Remotion ToonFigure rig or Blender rigs. Faces and mouths are in facial-animation and lip-sync."
---

# Advanced character animation (30 fps)

Gemini scored animation 2/10 on AGAIN (floaty, constant motion, sliding). The fixes are below; measure them.

## Workflow: pose to pose
1. **Story poses** (key): the 2-4 poses that tell the beat in silhouette.
2. **Extremes**: furthest points of each action. 3. **Breakdowns**: the in-between that defines the arc.
4. **Timing pass**: set frame numbers, play at full speed. 5. **Spacing/polish**: easing, overlap, holds.
Never start with straight-ahead interpolation of one start and one end key.

## The 12 principles with numbers
| principle | concrete rule |
|---|---|
| Squash & stretch | max 20% (scale 0.8-1.2), preserve volume (x*y*z ~ 1); blocky rigid characters: squash the whole body only on landings/impacts |
| Anticipation | 4-8 frames before normal actions, 8-15 for big ones (jump, throw), 2-3 for quick |
| Staging | one action at a time readable in silhouette; others hold still |
| Straight ahead vs pose to pose | pose to pose for acting; straight ahead for fire, hair, cloth, particles |
| Follow-through & overlap | hair, hood, coat tails, ears settle 2-6 frames after the body stops; head lags body turns by 2-3 frames |
| Slow in / slow out | ease every key; linear only for mechanical motion and constant-speed cycles' root |
| Arcs | hands, head and feet travel on arcs; check with a dotted trail of positions per frame |
| Secondary action | breathing (chest scale 1-2% over 60-90 frames), fidgets, blinks - support, never compete |
| Timing | fast = light/energetic, slow = heavy/tired; contact-to-contact 12 frames walk, 8 run |
| Exaggeration | push key poses 20-30% beyond realistic for cartoon; not the in-betweens |
| Solid drawing / posing | weight on one leg, hips and shoulders tilted opposite (contrapposto); avoid twins (mirror-symmetric limbs) |
| Appeal | clear silhouettes, varied shapes, readable faces at thumbnail size |

## Spacing chart
For an ease-out over 8 frames, distances between frames shrink: 30%, 22%, 16%, 12%, 9%, 6%, 4%, 1%.
In Remotion: `interpolate(f, [a, b], [0, 1], {easing: Easing.out(Easing.cubic)})`. Use `spring({frame, fps, config: {damping: 12-20}})` for overshoot-and-settle.

## Holds
- Hold a key pose **6-12 frames** so the audience reads it; up to 24+ for dramatic beats.
- A **moving hold**: keep 1-3% drift (breath, slight lean) so the character never freezes dead.
  `video_report.py` flags fully static seconds; dead holds on AGAIN at 16.8-18.7 s were defects.

## Walk / run with foot-lock
- Walk: 12-frame cycle (contact 1, down 2-3, passing 4, up 5-6, contact 7 ...). Run: 8 frames with two flight frames.
- **Foot-lock**: while a foot is in contact, its world position must not change. Root speed = stride / half-cycle.
  Stride 0.5 units, 6 frames per step -> root moves 0.0833 units/frame. In 2D, foot x = constant during contact frames.
- Check: overlay frames 1-6 of a foot; the contact foot pixels must overlap (sliding > 2 px = defect).

## Acting beats
- Think -> decide -> act: eyes move first, then head (2-3 f), then body (5-6 f).
- Weight shift before stepping: hips move over the standing foot 4-6 frames before the other foot lifts.
- Contrast: stillness before a big action makes it read bigger.
- Dialogue body acting: 1 main gesture per sentence, on the stressed word, gesture starts 3-5 frames before the word.

## Review procedure
1. Render the shot at 720p. 2. Extract 12 sequential frames as one 4x3 strip from the action start (verified on out/again.mp4):
   `ffmpeg -y -ss 16.5 -i out/shot.mp4 -vf "scale=480:-1,tile=4x3" -frames:v 1 D:/studio/tmp/strip_16.5.png`
   3. Check arcs, foot-lock, holds on the strip. 4. Gemini video review with brief. Need `animation` and `body_language` >= 8.

## Added for Normal films (2026-12-23, base-next)
Only for films whose `film.py` is made from `studio/blender/base-next`. Films made from `studio/blender/base` do not have these keys and modules; never change their engine.
- Contact is worked out last, after all springs (`touch`, `ride`, `props` in `studio/blender/acting2.py` and `studio/blender/props2.py`). Before that, hands drifted off what they held.
- Climbing on a back in beats: hands first, knees, hop, the carrier sinks and gets up late, a hitch. The carried one follows every bounce a little later.
- Two people reach for each other: set the feet first. Adult on one knee and a child: about 1 m between them. With 1.4 m the child tipped over, with 0.6 m the hands lay in the face (seen on our pictures).
