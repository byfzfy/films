"""Anime cel-shading kit for Blender 5.x EEVEE (headless-safe, procedural, no downloaded assets).

Pieces, each reusable on any character mesh (VRM imports included):
- mat_cel(): 2-band (optionally 3-band) cel shader: Diffuse -> Shader to RGB -> constant ramp,
  coloured (never grey) shadow tint, Fresnel rim band, optional emission control.
- face_normals(): the anime "smooth face shadow" trick - copy custom normals from a simple ellipsoid
  proxy with a Data Transfer modifier so nose/eye-socket geometry does not break the face shadow.
- outline(): inverted-hull outline (Solidify, flipped normals, back-face culling), per-object width.
- mat_iris(): procedural anime iris (pupil, radial streaks, gradient, limbal ring, catch-light) with a
  'glow' input for glowing-eye beats.
- LIGHTS: named lighting presets (studio, moon, aura_blue, aura_red, split) used in the lighting tests.
"""
import math

import bpy
from mathutils import Vector


def _nodes(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    return m, nt


def mat_cel(name, lit, shadow, rim=(1, 1, 1), rim_strength=0.35, threshold=0.45, mid=None, emit=0.0, tint=0.85):
    """lit/shadow/rim are linear RGB tuples. mid adds a third band between shadow and lit."""
    m, nt = _nodes(name)
    N, L = nt.nodes, nt.links
    diff = N.new("ShaderNodeBsdfDiffuse")
    s2r = N.new("ShaderNodeShaderToRGB")
    bw = N.new("ShaderNodeRGBToBW")
    ramp = N.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.0, (*shadow, 1)
    e[1].position, e[1].color = threshold, (*lit, 1)
    if mid:
        x = e.new(threshold * 0.55)
        x.color = (*mid, 1)
    # rim band: Fresnel through a hard ramp, only where lit (multiplied by the light mask)
    fres = N.new("ShaderNodeLayerWeight")
    fres.inputs["Blend"].default_value = 0.35
    rr = N.new("ShaderNodeValToRGB")
    rr.color_ramp.interpolation = "CONSTANT"
    rr.color_ramp.elements[0].color = (0, 0, 0, 1)
    rr.color_ramp.elements[1].position = 0.62
    rr.color_ramp.elements[1].color = (1, 1, 1, 1)
    lightmask = N.new("ShaderNodeMath")
    lightmask.operation = "GREATER_THAN"
    lightmask.inputs[1].default_value = threshold * 0.6
    rimamt = N.new("ShaderNodeMath")
    rimamt.operation = "MULTIPLY"
    rimamt2 = N.new("ShaderNodeMath")
    rimamt2.operation = "MULTIPLY"
    rimamt2.inputs[1].default_value = rim_strength
    mix = N.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "ADD"
    mix.inputs["B"].default_value = (*rim, 1)
    em = N.new("ShaderNodeEmission")
    out = N.new("ShaderNodeOutputMaterial")
    L.new(diff.outputs[0], s2r.inputs[0])
    L.new(s2r.outputs[0], bw.inputs[0])
    L.new(bw.outputs[0], ramp.inputs[0])
    L.new(fres.outputs["Facing"], rr.inputs[0])
    L.new(bw.outputs[0], lightmask.inputs[0])
    L.new(rr.outputs[0], rimamt.inputs[0])
    L.new(lightmask.outputs[0], rimamt.inputs[1])
    L.new(rimamt.outputs[0], rimamt2.inputs[0])
    L.new(rimamt2.outputs[0], mix.inputs["Factor"])
    # light-colour tint: the hue of the incoming light (Shader to RGB colour / its max channel)
    # multiplies the ramp, so blue/red/moon keys colour the bands while the band shapes stay hard
    sepc = N.new("ShaderNodeSeparateColor")
    L.new(s2r.outputs[0], sepc.inputs[0])
    mx1 = N.new("ShaderNodeMath"); mx1.operation = "MAXIMUM"
    mx2 = N.new("ShaderNodeMath"); mx2.operation = "MAXIMUM"
    L.new(sepc.outputs[0], mx1.inputs[0]); L.new(sepc.outputs[1], mx1.inputs[1])
    L.new(mx1.outputs[0], mx2.inputs[0]); L.new(sepc.outputs[2], mx2.inputs[1])
    safe = N.new("ShaderNodeMath"); safe.operation = "MAXIMUM"; safe.inputs[1].default_value = 1e-3
    L.new(mx2.outputs[0], safe.inputs[0])
    hue = N.new("ShaderNodeVectorMath"); hue.operation = "DIVIDE"
    L.new(s2r.outputs[0], hue.inputs[0]); L.new(safe.outputs[0], hue.inputs[1])
    tmix = N.new("ShaderNodeMix"); tmix.data_type = "RGBA"; tmix.blend_type = "MULTIPLY"
    tmix.inputs["Factor"].default_value = tint
    L.new(ramp.outputs[0], tmix.inputs["A"]); L.new(hue.outputs[0], tmix.inputs["B"])
    L.new(tmix.outputs["Result"], mix.inputs["A"])
    L.new(mix.outputs["Result"], em.inputs[0])
    em.inputs["Strength"].default_value = 1.0 + emit
    L.new(em.outputs[0], out.inputs["Surface"])
    return m


def outline(obj, width=0.012, color=(0.02, 0.015, 0.03)):
    m = bpy.data.materials.get("AK_Outline") or _outline_mat(color)
    obj.data.materials.append(m)
    mod = obj.modifiers.new("Outline", "SOLIDIFY")
    mod.thickness = -width
    mod.use_flip_normals = True
    mod.offset = 1.0
    mod.use_rim = False
    mod.material_offset = len(obj.data.materials) - 1
    return mod


def _outline_mat(color):
    """Emission hull that is invisible to shadow rays. A closed hull around a head would otherwise
    shadow the whole face (verified bug 2026-12-13: skin stuck in the shadow band)."""
    m, nt = _nodes("AK_Outline")
    N, L = nt.nodes, nt.links
    e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*color, 1)
    lp = N.new("ShaderNodeLightPath")
    tr = N.new("ShaderNodeBsdfTransparent")
    mx = N.new("ShaderNodeMixShader")
    L.new(lp.outputs["Is Shadow Ray"], mx.inputs["Fac"])
    L.new(e.outputs[0], mx.inputs[1])
    L.new(tr.outputs[0], mx.inputs[2])
    o = N.new("ShaderNodeOutputMaterial")
    L.new(mx.outputs[0], o.inputs["Surface"])
    m.use_backface_culling = True
    m.use_backface_culling_shadow = True if hasattr(m, "use_backface_culling_shadow") else False
    if hasattr(m, "use_transparent_shadow"):
        m.use_transparent_shadow = True
    return m


def face_normals(face_obj, center, scale):
    """Transfer smooth ellipsoid normals onto the face (anime face shading)."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, location=center)
    proxy = bpy.context.object
    proxy.name = face_obj.name + "_NormalProxy"
    proxy.scale = scale
    bpy.ops.object.shade_smooth()
    proxy.hide_render = True
    proxy.hide_viewport = True
    mod = face_obj.modifiers.new("FaceNormals", "DATA_TRANSFER")
    mod.object = proxy
    mod.use_loop_data = True
    mod.data_types_loops = {"CUSTOM_NORMAL"}
    mod.loop_mapping = "POLYINTERP_NEAREST"
    # first in the stack so the outline (Solidify) runs on the original geometry
    face_obj.modifiers.move(face_obj.modifiers.find("FaceNormals"), 0)
    return proxy


def mat_iris(name, inner=(0.55, 0.85, 1.0), outer=(0.02, 0.18, 0.75), ring=(0.01, 0.02, 0.08),
             pupil=0.11, iris=0.42, streaks=24, glow=0.0):
    """Eye-ball material. The eye looks down the object's local -Y axis."""
    m, nt = _nodes(name)
    N, L = nt.nodes, nt.links
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    # radial distance from the eye axis (x, z) and angle around it
    r = N.new("ShaderNodeVectorMath")
    r.operation = "LENGTH"
    comb = N.new("ShaderNodeCombineXYZ")
    L.new(sep.outputs["X"], comb.inputs["X"])
    L.new(sep.outputs["Z"], comb.inputs["Y"])
    L.new(comb.outputs[0], r.inputs[0])
    ang = N.new("ShaderNodeMath")
    ang.operation = "ARCTAN2"
    L.new(sep.outputs["Z"], ang.inputs[0])
    L.new(sep.outputs["X"], ang.inputs[1])
    st = N.new("ShaderNodeMath")
    st.operation = "MULTIPLY"
    st.inputs[1].default_value = streaks
    L.new(ang.outputs[0], st.inputs[0])
    sn = N.new("ShaderNodeMath")
    sn.operation = "SINE"
    L.new(st.outputs[0], sn.inputs[0])
    # iris colour gradient: inner (top) to outer, by radius
    ramp = N.new("ShaderNodeValToRGB")
    c = ramp.color_ramp
    c.elements[0].position, c.elements[0].color = 0.0, (0, 0, 0, 1)
    c.elements[1].position, c.elements[1].color = 1.0, (1, 1, 1, 1)
    for pos, col in ((pupil, (0.0, 0.0, 0.0, 1)), (pupil + 0.01, (*inner, 1)), (iris * 0.85, (*outer, 1)),
                     (iris, (*ring, 1)), (iris + 0.01, (0.95, 0.95, 0.97, 1))):
        el = c.elements.new(pos)
        el.color = col
    c.elements[0].color = (0, 0, 0, 1)
    c.elements[-1].color = (0.95, 0.95, 0.97, 1)
    L.new(r.outputs["Value"], ramp.inputs[0])
    # streak modulation inside the iris only
    inside = N.new("ShaderNodeMath")
    inside.operation = "LESS_THAN"
    inside.inputs[1].default_value = iris
    L.new(r.outputs["Value"], inside.inputs[0])
    sm = N.new("ShaderNodeMath")
    sm.operation = "MULTIPLY_ADD"
    sm.inputs[1].default_value = 0.12
    sm.inputs[2].default_value = 0.88
    L.new(sn.outputs[0], sm.inputs[0])
    gate = N.new("ShaderNodeMix")
    gate.data_type = "FLOAT"
    L.new(inside.outputs[0], gate.inputs["Factor"])
    gate.inputs["A"].default_value = 1.0
    L.new(sm.outputs[0], gate.inputs["B"])
    mul = N.new("ShaderNodeMix")
    mul.data_type = "RGBA"
    mul.blend_type = "MULTIPLY"
    mul.inputs["Factor"].default_value = 1.0
    L.new(ramp.outputs[0], mul.inputs["A"])
    L.new(gate.outputs["Result"], mul.inputs["B"])
    # catch-light: small bright dot up-left of the pupil
    off = N.new("ShaderNodeVectorMath")
    off.operation = "DISTANCE"
    L.new(comb.outputs[0], off.inputs[0])
    off.inputs[1].default_value = (-pupil * 1.3, pupil * 1.5, 0)
    hl = N.new("ShaderNodeMath")
    hl.operation = "LESS_THAN"
    hl.inputs[1].default_value = pupil * 0.55
    L.new(off.outputs["Value"], hl.inputs[0])
    add = N.new("ShaderNodeMix")
    add.data_type = "RGBA"
    add.blend_type = "SCREEN"
    add.inputs["B"].default_value = (1, 1, 1, 1)
    L.new(hl.outputs[0], add.inputs["Factor"])
    L.new(mul.outputs["Result"], add.inputs["A"])
    em = N.new("ShaderNodeEmission")
    L.new(add.outputs["Result"], em.inputs["Color"])
    em.inputs["Strength"].default_value = 1.0 + glow
    out = N.new("ShaderNodeOutputMaterial")
    L.new(em.outputs[0], out.inputs["Surface"])
    m["glow_node"] = em.name
    return m


# ---------------------------------------------------------------- lighting presets
def _clear_lights():
    for o in [o for o in bpy.data.objects if o.type == "LIGHT"]:
        bpy.data.objects.remove(o, do_unlink=True)


def _light(kind, name, rot, energy, color, loc=(0, 0, 0), size=1.0, aim=None):
    d = bpy.data.lights.new(name, kind)
    d.energy = energy
    d.color = color
    if kind == "AREA":
        d.size = size
    o = bpy.data.objects.new(name, d)
    o.location = loc
    o.rotation_euler = [math.radians(a) for a in rot]
    if aim is not None:  # point the light's -Z at the target (area/spot lights)
        o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.collection.objects.link(o)
    return o


def light_preset(name, target=Vector((0, 0, 1.6))):
    """Apply a named preset. Characters face -Y; cameras usually sit at -Y."""
    _clear_lights()
    world = bpy.context.scene.world
    bg = world.node_tree.nodes.get("Background") if world and world.use_nodes else None
    if name == "studio":
        _light("SUN", "Key", (55, 0, -25), 3.0, (1.0, 0.97, 0.92))
        _light("SUN", "Fill", (70, 0, 60), 0.6, (0.8, 0.85, 1.0))
        amb = (0.18, 0.18, 0.2)
    elif name == "moon":
        _light("SUN", "Moon", (125, 0, 160), 2.2, (0.62, 0.72, 1.0))  # from above-behind: rim
        _light("SUN", "Sky", (60, 0, -20), 0.35, (0.35, 0.4, 0.7))
        amb = (0.02, 0.025, 0.05)
    elif name == "aura_blue":
        _light("AREA", "AuraKey", (0, 0, 0), 160, (0.35, 0.75, 1.0), loc=target + Vector((0.25, -0.9, -0.7)), size=0.6, aim=target)
        _light("SUN", "Moon", (125, 0, 160), 1.5, (0.6, 0.7, 1.0))
        amb = (0.01, 0.015, 0.04)
    elif name == "aura_red":
        _light("AREA", "AuraKey", (0, 0, 0), 160, (1.0, 0.18, 0.08), loc=target + Vector((-0.25, -0.9, -0.7)), size=0.6, aim=target)
        _light("SUN", "Rim", (120, 0, -150), 1.8, (1.0, 0.35, 0.25))
        amb = (0.03, 0.005, 0.01)
    elif name == "split":
        _light("AREA", "Blue", (0, 0, 0), 180, (0.3, 0.7, 1.0), loc=target + Vector((-1.0, -0.5, 0.1)), size=0.6, aim=target)
        _light("AREA", "Red", (0, 0, 0), 180, (1.0, 0.15, 0.08), loc=target + Vector((1.0, -0.5, 0.1)), size=0.6, aim=target)
        amb = (0.01, 0.01, 0.02)
    else:
        raise ValueError(name)
    if bg:
        bg.inputs["Color"].default_value = (*amb, 1)
    return name


LIGHTS = ("studio", "moon", "aura_blue", "aura_red", "split")
