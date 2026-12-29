---
name: cinematic-camera
description: "Use when choosing or animating a specific camera for a shot - focal length, height, angle, depth of field f-stop, camera moves (push, pull, pan, dolly, crane, handheld shake) and their easing - in Blender or as a virtual camera in Remotion. For which shots a scene needs (coverage, 180-degree rule) use professional-film-director."
---

# Cinematic camera

## Lens choice (full-frame equivalent; Blender `cam.data.lens`)
| lens | use | feel |
|---|---|---|
| 18-24 mm | establishing wides, interiors, action close to the lens | space, energy, distortion near edges |
| 35 mm | walk-and-talk, medium wides | natural, documentary |
| 50 mm | mediums, two-shots | neutral, human eye |
| 85 mm | close-ups, emotional singles | flattering, compressed background |
| 135 mm+ | spying, isolation, compressed chase | voyeur, flat |
Never put a face close to a 24 mm lens unless you want comic distortion.

## Depth of field (verified: smoke_test.py step camera_dof)
```python
cd = bpy.data.cameras.new("Cam"); cd.lens = 85
cd.dof.use_dof = True; cd.dof.focus_object = head_obj; cd.dof.aperture_fstop = 2.8
```
f/1.4-2 = dreamy, background mush (CU only); f/2.8-4 = cinematic separation; f/8+ = everything sharp (wides).
Focus on the **eyes** (use an empty at eye level as `focus_object`). Rack focus: animate `dof.focus_distance` over 12-20 frames with ease in/out.

## Height and angle
- Eye level = neutral. Low angle (camera at waist, tilt up) = power/threat. High angle = weakness/isolation.
- Dutch tilt 10-20 degrees = unease; use for one beat, not a scene.
- Blocky characters: chest-height camera (1.0-1.2 units) for mediums keeps both face and gesture.

## Moves and what they mean
| move | meaning | speed guide at 30 fps |
|---|---|---|
| slow push in | growing realisation / tension | 5-10% frame size change over 3-6 s |
| pull out | reveal, isolation, ending | 3-8 s |
| pan | follow / reveal across | never faster than 1 frame width per 2 s for a wide (strobing) |
| dolly / truck | travel with character | match character speed |
| crane up | ending, scale reveal | 4-8 s |
| handheld shake | panic, impact | 1-4 px noise, 6-10 Hz; impact shake decays in 6-10 frames |
Every move has ease-in and ease-out (Bezier keys in Blender; `Easing.inOut(Easing.cubic)` in Remotion).
Start the move a few frames after the cut, or cut on the move - never start and stop in the same shot without purpose.

## Blender camera aim
```python
cam = bpy.data.objects.new("Cam", cd); scene.collection.objects.link(cam)
t = cam.constraints.new("TRACK_TO"); t.target = target_empty
t.track_axis, t.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"; scene.camera = cam
```
Animate the target empty for pans and the camera location for dollies. Multiple cameras + markers
(`scene.timeline_markers.new("3B", frame=1950).camera = cam_b`) give cuts inside one render.

## Remotion virtual camera
Wrap the whole scene in a `<div style={{transform: `translate(${-x}px, ${-y}px) scale(${zoom})`, transformOrigin: "center"}}>`.
Drive x/y/zoom with `interpolate(frame, [a, b], [from, to], {easing: Easing.inOut(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp"})`.
Parallax layers move by depth factor (`environment-design`).

## Composition checks per frame
- Headroom: eyes on the top third line; do not cut at joints (neck, knees, wrists).
- Lead room: more space in front of the face than behind.
- 60 px letterbox bars hide the top/bottom: keep eyes and text inside the inner safe area.

## Review
Gemini scored camera 2/10 on AGAIN (static, no motivation). Before re-review, list per shot: lens,
move, motivation. Check sequential frames for jitter (`video_report.py` spike seconds).

## Added for Normal films (2026-12-23, base-next)
Only for films whose `film.py` is made from `studio/blender/base-next`. Films made from `studio/blender/base` do not have these keys and modules; never change their engine.
- `studio/blender/camera2.py`: `over`, `insert`, `follow`, `punch`, `tilt`, `passby`, and `shift` for room in front of somebody who runs. All need a reason, like the moves of `cinema.py`.
- Things in front: check them in tall and wide. Flowers that framed the wide picture covered both heroes in tall while the camera ran past.
