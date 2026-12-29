---
name: character-rigging
description: "Use when rigging a character - a Blender armature with leg IK, pole targets and rigid block skinning for blocky 3D characters, or extending the 2D ToonFigure/SkinFigure rig props in Remotion. Covers bone naming, pivots, IK chain setup, foot controls and a rig test before animation."
---

# Character rigging

## Blender armature with leg IK (verified in blender-modeling/smoke_test.py, step armature_ik)
```python
arm = bpy.data.armatures.new("Rig"); rig = bpy.data.objects.new("Rig", arm)
scene.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode="EDIT"); eb = arm.edit_bones
root = eb.new("root"); root.head, root.tail = (0,0,0), (0,0.5,0)
hips = eb.new("hips"); hips.head, hips.tail = (0,0,0.75), (0,0,1.5); hips.parent = root
for s, x in (("L", 0.125), ("R", -0.125)):
    th = eb.new("thigh."+s); th.head, th.tail = (x,0,0.75), (x,-0.02,0.38); th.parent = hips
    sh = eb.new("shin."+s);  sh.head, sh.tail = (x,-0.02,0.38), (x,0,0.0); sh.parent = th; sh.use_connect = True
    ik = eb.new("foot_ik."+s); ik.head, ik.tail = (x,0,0), (x,0.25,0); ik.parent = root
    pole = eb.new("knee_pole."+s); pole.head, pole.tail = (x,-1,0.4), (x,-1,0.6); pole.parent = root
bpy.ops.object.mode_set(mode="POSE")
c = rig.pose.bones["shin.L"].constraints.new("IK")
c.target, c.subtarget = rig, "foot_ik.L"; c.pole_target, c.pole_subtarget = rig, "knee_pole.L"
c.pole_angle = math.radians(-90); c.chain_count = 2
```
- Give the knee a tiny forward bend in rest pose (`-0.02` in y above) or IK cannot decide which way to bend.
- IK controls (`foot_ik.*`, `knee_pole.*`) are parented to `root`, never to the leg chain.
- Naming: `.L` / `.R` suffixes so Blender mirror tools work.

## Rigid block skinning (blocky characters)
Each block part gets one vertex group named after its bone, weight 1.0, plus an Armature modifier:
```python
vg = leg.vertex_groups.new(name="thigh.L"); vg.add([v.index for v in leg.data.vertices], 1.0, "REPLACE")
m = leg.modifiers.new("Armature", "ARMATURE"); m.object = rig
leg.modifiers.move(len(leg.modifiers) - 1, 0)   # armature first, outline solidify after
```
For a two-segment leg with a visible knee, split the leg block in two (thigh/shin) and weight each.

## Bone list for a blocky biped
root, hips (torso), chest, neck, head, upper_arm.L/R, forearm.L/R (optional), thigh.L/R, shin.L/R,
foot_ik.L/R, knee_pole.L/R, hand_ik.L/R (optional arm IK), eye targets (`eye_target`).

## Rig test before animation (all must pass)
- [ ] Move `foot_ik.L` up 0.3: knee bends forward, not backward or sideways.
- [ ] Move `root` 1 unit: whole character follows, feet included.
- [ ] Rotate `head` 30 degrees: only the head block moves, outline follows.
- [ ] Render frames at rest and an extreme pose; check no part detaches (gaps at joints = wrong pivot).
- [ ] `walk_cycle` keys with Cycles modifier play smoothly (see `minecraft-animation`).

## Keyframe access in Blender 5.x (layered actions)
`action.fcurves` is not the way in 5.x. Use:
```python
from bpy_extras import anim_utils
cb = anim_utils.action_get_channelbag_for_slot(rig.animation_data.action, rig.animation_data.action_slot)
for fc in cb.fcurves: fc.modifiers.new("CYCLES")
```
(verified: `walk_fcurves: 6`).

## 2D rig in Remotion
- `src/components/ToonFigure.tsx` is the house rig: extend with new props (e.g. `armL`, `mouth`, `blink`) rather than new components.
- Pivots: every limb is a `<g transform="rotate(a, jointX, jointY)">` around its joint coordinates.
- Drive angles from `useCurrentFrame()` + `interpolate()`/`spring()`; never CSS transitions (Remotion renders frame by frame).
- Unified silhouette for shadow characters (see `character-design`).
