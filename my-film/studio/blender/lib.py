"""Studio Blender toolkit (Blender 5.x, headless-safe). Shared by the 3D style prototypes.

Import from a scene script run with:
  blender -b --factory-startup -P studio/blender/<scene>.py -- <args>
Everything is procedural and original: block terrain, pixel-noise materials, block / rounded
characters with pivot rigs (shoulder, hip, neck) and animatable faces, campfire, sparks, cameras.
"""
import math
import random
import wave

import bmesh
import bpy
import numpy as np
from mathutils import Vector

FPS = 30


# ---------------------------------------------------------------- scene
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def setup_render(out_dir, frames, res=(1280, 720), samples=24, fps=FPS):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.fps = fps
    sc.frame_start, sc.frame_end = 1, frames
    sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = out_dir.rstrip("/") + "/f_"
    sc.render.use_overwrite = False  # crash recovery: rerun skips finished frames
    sc.render.use_placeholder = True
    try:
        sc.eevee.taa_render_samples = samples
        sc.eevee.use_shadows = True
        sc.eevee.volumetric_tile_size = "8"
        sc.eevee.use_volumetric_shadows = True
    except Exception:
        pass
    vs = sc.view_settings
    try:
        vs.view_transform = "AgX"
        vs.look = "AgX - Medium High Contrast"
    except Exception:
        pass
    return sc


def add_glare(threshold=0.8, size=0.6, strength=0.6):
    """Bloom via the Blender 5 compositor (node-group compositor; Glare options are input sockets).
    On any failure the compositor is removed again, so a broken tree can never output a black frame."""
    sc = bpy.context.scene
    tree = None
    try:
        tree = bpy.data.node_groups.new("Comp", "CompositorNodeTree")
        tree.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = tree.nodes.new("CompositorNodeRLayers")
        gl = tree.nodes.new("CompositorNodeGlare")
        out = tree.nodes.new("NodeGroupOutput")
        gl.inputs["Type"].default_value = "Bloom"
        gl.inputs["Threshold"].default_value = threshold
        gl.inputs["Size"].default_value = size
        gl.inputs["Strength"].default_value = strength
        tree.links.new(rl.outputs["Image"], gl.inputs["Image"])
        tree.links.new(gl.outputs["Image"], out.inputs[0])
        sc.compositing_node_group = tree
        return True
    except Exception as e:  # pragma: no cover
        print("glare skipped:", e)
        if tree:
            bpy.data.node_groups.remove(tree)
        try:
            sc.compositing_node_group = None
        except Exception:
            pass
        return False


# ---------------------------------------------------------------- materials
def _mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links


def mat_flat(name, color, rough=0.6, emit=None, strength=0.0, sss=0.0):
    m, n, l = _mat(name)
    b = n["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    if sss and "Subsurface Weight" in b.inputs:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.3, 0.12, 0.08)
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = strength
    return m


def mat_pixel(name, c1, c2, texels=16, scale=1.0, rough=0.85, emit=None, strength=0.0, space="Object"):
    """Original pixel-art look: 3D noise sampled on a snapped texel grid -> two-colour ramp."""
    m, n, l = _mat(name)
    b = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord")
    mul = n.new("ShaderNodeVectorMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = (texels * scale,) * 3
    snap = n.new("ShaderNodeVectorMath")
    snap.operation = "FLOOR"
    noise = n.new("ShaderNodeTexWhiteNoise")
    noise.noise_dimensions = "3D"
    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].color = (*c1, 1)
    ramp.color_ramp.elements[1].position = 0.55
    ramp.color_ramp.elements[1].color = (*c2, 1)
    l.new(tc.outputs[space], mul.inputs[0])
    l.new(mul.outputs[0], snap.inputs[0])
    l.new(snap.outputs[0], noise.inputs["Vector"])
    l.new(noise.outputs["Value"], ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    if emit:
        l.new(ramp.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = strength
    return m


def mat_toon(name, color, shade=0.45, rim=None, steps=(0.5,)):
    """Cel shading for EEVEE: Diffuse -> Shader to RGB -> constant ramp (light / shadow bands)."""
    m, n, l = _mat(name)
    out = n["Material Output"]
    n.remove(n["Principled BSDF"])
    d = n.new("ShaderNodeBsdfDiffuse")
    d.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = n.new("ShaderNodeShaderToRGB")
    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    dark = tuple(c * shade for c in color)
    ramp.color_ramp.elements[0].color = (*dark, 1)
    ramp.color_ramp.elements[1].position = steps[0]
    ramp.color_ramp.elements[1].color = (*color, 1)
    mixc = n.new("ShaderNodeMix")
    mixc.data_type = "RGBA"
    emis = n.new("ShaderNodeEmission")
    l.new(d.outputs[0], s2r.inputs[0])
    l.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    if rim:
        # fresnel rim light band
        fr = n.new("ShaderNodeLayerWeight")
        fr.inputs["Blend"].default_value = 0.35
        rr = n.new("ShaderNodeValToRGB")
        rr.color_ramp.interpolation = "CONSTANT"
        rr.color_ramp.elements[1].position = 0.62
        mixc.inputs["Factor"].default_value = 1.0
        l.new(fr.outputs["Facing"], rr.inputs["Fac"])
        l.new(rr.outputs["Color"], mixc.inputs["Factor"])
        l.new(ramp.outputs["Color"], mixc.inputs["A"])
        mixc.inputs["B"].default_value = (*rim, 1)
        l.new(mixc.outputs["Result"], emis.inputs["Color"])
    else:
        l.new(ramp.outputs["Color"], emis.inputs["Color"])
    l.new(emis.outputs[0], out.inputs["Surface"])
    return m


def mat_outline(color=(0.02, 0.015, 0.03)):
    m, n, l = _mat("Outline")
    out = n["Material Output"]
    n.remove(n["Principled BSDF"])
    e = n.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*color, 1)
    l.new(e.outputs[0], out.inputs["Surface"])
    m.use_backface_culling = True
    return m


def add_outline(obj, mat, thick=0.025):
    """Inverted-hull outline: solidify with flipped normals + back-face-culled ink material."""
    if obj.type != "MESH":
        return
    obj.data.materials.append(mat)
    sol = obj.modifiers.new("outline", "SOLIDIFY")
    sol.thickness = thick
    sol.use_flip_normals = True
    sol.material_offset = len(obj.data.materials) - 1
    sol.offset = 1


# ---------------------------------------------------------------- objects
def box(name, size, loc=(0, 0, 0), mat=None, parent=None, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL")
        bv.width = bevel
        bv.segments = 2
    if mat:
        o.data.materials.append(mat)
    if parent:
        o.parent = parent
    return o


def blob(name, radius, loc=(0, 0, 0), scale=(1, 1, 1), mat=None, parent=None, subdiv=2):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=loc, segments=32, ring_count=16)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.shade_smooth()
    if mat:
        o.data.materials.append(mat)
    if parent:
        o.parent = parent
    return o


def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(o)
    o.location = loc
    if parent:
        o.parent = parent
    return o


def key(o, path, frame, value, index=-1):
    setattr(o, path, value) if not isinstance(value, (int, float)) or index < 0 else None
    if index >= 0:
        getattr(o, path)[index] = value
    o.keyframe_insert(path, frame=frame, index=index)


# ---------------------------------------------------------------- terrain
def _h(x, y, seed):
    r = random.Random(seed)
    ph = [r.random() * 6.28 for _ in range(6)]
    v = (math.sin(x * 0.21 + ph[0]) + math.sin(y * 0.17 + ph[1])) * 1.4
    v += (math.sin((x + y) * 0.37 + ph[2]) + math.sin((x - y) * 0.29 + ph[3])) * 0.8
    v += math.sin(x * 0.9 + ph[4]) * math.sin(y * 0.8 + ph[5]) * 0.5
    return v


def voxel_terrain(mats, n=56, seed=3, flat_r=5.0, base=-4, rise=0.14, cell=1.0):
    """Heightfield of 1 m blocks as ONE mesh (fast). mats: dict grass/dirt/stone. Camp clearing at origin."""
    me = bpy.data.meshes.new("terrain")
    bm = bmesh.new()
    H = {}
    half = n // 2
    for i in range(-half, half):
        for j in range(-half, half):
            d = math.hypot(i, j)
            h = _h(i, j, seed) + max(0, d - flat_r) * rise * (1 + 0.5 * math.sin(i * 0.3))
            h = 0 if d < flat_r else round(max(0, h))
            if j > 6:  # background rises into hills
                h += int((j - 6) * 0.45)
            H[(i, j)] = int(h)
    def quad(vs, mi):
        f = bm.faces.new([bm.verts.new(v) for v in vs])
        f.material_index = mi
    for (i, j), h in H.items():
        x0, x1, y0, y1 = i * cell, (i + 1) * cell, j * cell, (j + 1) * cell
        z = h * cell
        quad([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], 0)
        for (di, dj, edge) in ((1, 0, "e"), (-1, 0, "w"), (0, 1, "n"), (0, -1, "s")):
            nh = H.get((i + di, j + dj), base)
            for k in range(nh, h):
                za, zb = k * cell, (k + 1) * cell
                mi = 1 if k >= h - 3 else 2
                if edge == "e":
                    quad([(x1, y0, za), (x1, y1, za), (x1, y1, zb), (x1, y0, zb)], mi)
                elif edge == "w":
                    quad([(x0, y1, za), (x0, y0, za), (x0, y0, zb), (x0, y1, zb)], mi)
                elif edge == "n":
                    quad([(x1, y1, za), (x0, y1, za), (x0, y1, zb), (x1, y1, zb)], mi)
                else:
                    quad([(x0, y0, za), (x1, y0, za), (x1, y0, zb), (x0, y0, zb)], mi)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new("Terrain", me)
    bpy.context.collection.objects.link(o)
    for k in ("grass", "dirt", "stone"):
        o.data.materials.append(mats[k])
    return o, H


def block_tree(x, y, z, mats, h=5, seed=0):
    r = random.Random(seed)
    me = bpy.data.meshes.new("tree")
    bm = bmesh.new()

    def cube(cx, cy, cz, mi):
        g = bmesh.ops.create_cube(bm, size=1.0)
        for v in g["verts"]:
            v.co += Vector((cx + 0.5, cy + 0.5, cz + 0.5))
        for f in {f for v in g["verts"] for f in v.link_faces}:
            f.material_index = mi
    for k in range(h):
        cube(0, 0, k, 0)
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            for dz in range(h - 2, h + 2):
                if abs(dx) + abs(dy) + max(0, dz - h) * 2 <= 3 and r.random() > 0.12 and not (dx == 0 and dy == 0 and dz < h):
                    cube(dx, dy, dz, 1)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new("Tree", me)
    bpy.context.collection.objects.link(o)
    o.location = (x, y, z)
    o.data.materials.append(mats["log"])
    o.data.materials.append(mats["leaves"])
    return o


# ---------------------------------------------------------------- world + lights
def night_world(top=(0.004, 0.006, 0.02), horizon=(0.03, 0.03, 0.08), stars=True, fog=0.012, fog_color=(0.35, 0.4, 0.6)):
    w = bpy.data.worlds.new("Night")
    bpy.context.scene.world = w
    w.use_nodes = True
    n, l = w.node_tree.nodes, w.node_tree.links
    bg = n["Background"]
    tc = n.new("ShaderNodeTexCoord")
    sep = n.new("ShaderNodeSeparateXYZ")
    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*horizon, 1)
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[1].color = (*top, 1)
    ramp.color_ramp.elements[1].position = 0.5
    l.new(tc.outputs["Generated"], sep.inputs[0])
    l.new(sep.outputs["Z"], ramp.inputs["Fac"])
    col = ramp.outputs["Color"]
    if stars:
        vor = n.new("ShaderNodeTexVoronoi")
        vor.inputs["Scale"].default_value = 260
        st = n.new("ShaderNodeMath")
        st.operation = "LESS_THAN"
        st.inputs[1].default_value = 0.035
        add = n.new("ShaderNodeMix")
        add.data_type = "RGBA"
        add.blend_type = "ADD"
        add.inputs["B"].default_value = (2.5, 2.5, 3.0, 1)
        l.new(tc.outputs["Generated"], vor.inputs["Vector"])
        l.new(vor.outputs["Distance"], st.inputs[0])
        l.new(st.outputs[0], add.inputs["Factor"])
        l.new(col, add.inputs["A"])
        col = add.outputs["Result"]
    l.new(col, bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 1.0
    if fog:
        vol = n.new("ShaderNodeVolumePrincipled")
        vol.inputs["Density"].default_value = fog
        vol.inputs["Color"].default_value = (*fog_color, 1)
        l.new(vol.outputs[0], n["World Output"].inputs["Volume"])
    return w


def sun(name, rot, energy, color, angle=0.02, shadow=True):
    d = bpy.data.lights.new(name, "SUN")
    d.energy = energy
    d.color = color
    d.angle = angle
    d.use_shadow = shadow
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.rotation_euler = [math.radians(a) for a in rot]
    return o


def point(name, loc, energy, color, radius=0.1):
    d = bpy.data.lights.new(name, "POINT")
    d.energy = energy
    d.color = color
    d.shadow_soft_size = radius
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    return o


def area(name, loc, rot, energy, color, size=2.0):
    d = bpy.data.lights.new(name, "AREA")
    d.energy = energy
    d.color = color
    d.size = size
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = [math.radians(a) for a in rot]
    return o


# ---------------------------------------------------------------- campfire
def campfire(loc, frames, style="block", mats=None, seed=1, energy=220):
    """Logs + flame + flickering warm light + rising sparks (keyframed, deterministic)."""
    r = random.Random(seed)
    root = empty("Campfire", loc)
    logm = mats["log"]
    for a in (0, 90, 45, 135):
        lg = box("log", (0.9, 0.18, 0.18), (0, 0, 0.09), logm, root, bevel=0.0 if style == "block" else 0.04)
        lg.rotation_euler[2] = math.radians(a)
    flames = []
    fm = mats["flame"]
    specs = [(0, 0, 0.35, 0.34), (0.08, 0.05, 0.62, 0.22), (-0.06, -0.04, 0.82, 0.14)] if style == "block" else [(0, 0, 0.35, 0.3), (0.05, 0.03, 0.58, 0.2), (-0.04, -0.02, 0.78, 0.12)]
    for (x, y, z, s) in specs:
        f = box("flame", (s, s, s * 1.4), (x, y, z), fm, root) if style == "block" else blob("flame", s * 0.6, (x, y, z), (1, 1, 1.7), fm, root)
        flames.append(f)
    li = point("FireLight", (loc[0], loc[1], loc[2] + 0.7), energy, (1.0, 0.55, 0.2), radius=0.25)
    for fr in range(1, frames + 1, 2):
        k = 1 + 0.07 * math.sin(fr * 0.9) + 0.05 * math.sin(fr * 2.3 + 1) + 0.03 * (r.random() - 0.5)  # r2: +-15% max (Gemini: exposure spikes)
        li.data.energy = energy * k
        li.data.keyframe_insert("energy", frame=fr)
        for idx, f in enumerate(flames):
            s = 1 + 0.15 * math.sin(fr * (1.1 + idx * 0.4) + idx) + 0.06 * (r.random() - 0.5)
            f.scale = (s, s, s * (1.05 + 0.1 * math.sin(fr * 0.7 + idx)))
            f.keyframe_insert("scale", frame=fr)
    # sparks
    sm = mats["spark"]
    for i in range(22):
        sp = box("spark", (0.035, 0.035, 0.035), (0, 0, 0.6), sm, root) if style == "block" else blob("spark", 0.02, (0, 0, 0.6), (1, 1, 1), sm, root)
        start = r.randint(1, max(2, frames - 40))
        life = r.randint(30, 60)
        dx, dy = r.uniform(-0.5, 0.5), r.uniform(0.0, 0.6)  # r2: drift away from camera, never across faces
        for t in range(0, life + 1, 5):
            u = t / life
            sp.location = (dx * u + 0.08 * math.sin(t * 0.3 + i), dy * u, 0.6 + u * 2.6)
            s = max(0.001, 1 - u)
            sp.scale = (s, s, s)
            sp.keyframe_insert("location", frame=start + t)
            sp.keyframe_insert("scale", frame=start + t)
        sp.scale = (0.001,) * 3
        sp.keyframe_insert("scale", frame=start - 1)
        sp.keyframe_insert("scale", frame=start + life + 1)
    return root, li


# ---------------------------------------------------------------- characters
class Rig:
    """Pivot rig: root > hips > torso > neck > head(face parts); shoulders > arms; hips > legs.
    Pose values in degrees. Face: brows, eyes (pupils, lids), mouth (open, smile)."""

    def __init__(self, name):
        self.name = name
        self.p = {}
        self.face = {}

    def pose(self, f, **kw):
        m = {
            "armL": ("shL", 0), "armR": ("shR", 0), "armLz": ("shL", 1), "armRz": ("shR", 1),
            "legL": ("hipL", 0), "legR": ("hipR", 0), "head": ("neck", 0), "headTurn": ("neck", 2), "headTilt": ("neck", 1),
            "lean": ("torso", 0), "turn": ("root", 2),
        }
        for k, v in kw.items():
            if k in m:
                obj, axis = m[k]
                o = self.p[obj]
                o.rotation_euler[axis] = math.radians(v)
                o.keyframe_insert("rotation_euler", frame=f, index=axis)
            elif k == "x":
                self.p["root"].location[0] = v
                self.p["root"].keyframe_insert("location", frame=f, index=0)
            elif k == "y":
                self.p["root"].location[1] = v
                self.p["root"].keyframe_insert("location", frame=f, index=1)
            elif k == "z":
                self.p["hips"].location[2] = v
                self.p["hips"].keyframe_insert("location", frame=f, index=2)
            elif k in ("brow", "smile", "look", "lookY", "blink", "mouth"):
                self.expr(f, **{k: v})

    def expr(self, f, brow=None, smile=None, look=None, lookY=None, blink=None, mouth=None):
        F = self.face
        if brow is not None:  # +1 worried (inner up), -1 angry (inner down)
            for side, o in (("L", F["browL"]), ("R", F["browR"])):
                sgn = -1 if side == "L" else 1
                o.rotation_euler[1] = math.radians(sgn * 18 * brow)
                o.location[2] = F["browZ"] + 0.012 * abs(brow)
                o.keyframe_insert("rotation_euler", frame=f, index=1)
                o.keyframe_insert("location", frame=f, index=2)
        if smile is not None:
            for side, o in (("L", F["cornerL"]), ("R", F["cornerR"])):
                o.location[2] = F["mouthZ"] + 0.03 * smile
                o.keyframe_insert("location", frame=f, index=2)
        if look is not None or lookY is not None:
            for o, base in ((F["pupilL"], F["pupilLx"]), (F["pupilR"], F["pupilRx"])):
                if look is not None:
                    o.location[0] = base + F["lookAmp"] * look
                    o.keyframe_insert("location", frame=f, index=0)
                if lookY is not None:
                    o.location[2] = F["pupilZ"] + F["lookAmp"] * 0.8 * lookY
                    o.keyframe_insert("location", frame=f, index=2)
        if blink is not None:
            for o in (F["lidL"], F["lidR"]):
                o.scale[2] = max(0.001, blink)
                o.keyframe_insert("scale", frame=f, index=2)
        if mouth is not None:
            o = F["mouth"]
            o.scale[2] = max(0.15, mouth)
            o.keyframe_insert("scale", frame=f, index=2)

    def blinks(self, frames, every=(70, 140), seed=0):
        r = random.Random(seed)
        f = r.randint(20, 60)
        while f < frames - 8:
            self.expr(f - 1, blink=0.001)
            self.expr(f + 1, blink=1.0)
            self.expr(f + 3, blink=1.0)
            self.expr(f + 5, blink=0.001)
            f += r.randint(*every)

    def breathe(self, frames, amp=0.012, period=96, phase=0.0):
        t = self.p["torso"]
        for f in range(1, frames + 1, period // 4):
            s = 1 + amp * math.sin((f / period) * 6.283 + phase)
            t.scale = (1, 1, s)
            t.keyframe_insert("scale", frame=f)

    def lipsync(self, wav_path, start_frame, gain=2.2, rest=0.15, lead=1):
        """Mouth open from the real dialogue audio (RMS per frame), leading the sound by `lead` frames."""
        with wave.open(wav_path) as w:
            sr, n, ch, sw = w.getframerate(), w.getnframes(), w.getnchannels(), w.getsampwidth()
            raw = w.readframes(n)
        dt = {2: np.int16, 4: np.int32}.get(sw, np.int16)
        y = np.frombuffer(raw, dtype=dt).astype(np.float32)
        if ch > 1:
            y = y.reshape(-1, ch).mean(axis=1)
        y /= np.abs(y).max() + 1e-9
        hop = sr // FPS
        rms = np.array([np.sqrt(np.mean(y[i:i + hop] ** 2)) for i in range(0, len(y) - hop, hop)])
        rms = rms / (rms.max() + 1e-9)
        sm = np.convolve(rms, [0.25, 0.5, 0.25], mode="same")
        prev = None
        for i, v in enumerate(sm):
            val = rest + gain * float(v) if v > 0.08 else rest
            val = min(val, 1.6)
            if prev is None or abs(val - prev) > 0.05:
                self.expr(start_frame + i - lead, mouth=val)
                prev = val
        self.expr(start_frame + len(sm) - lead + 2, mouth=rest)
        return len(sm)


def block_character(name, loc, colors, mats_fn, proportions="classic", outline=None, scarf=None, top_eye=False, eye_scale=1.0, hair=None):
    """Blocky character (original). proportions 'classic' (2 blocks tall) or 'anime' (slim, bigger head, big eyes)."""
    R = Rig(name)
    A = proportions == "anime"
    hw = 0.56 if A else 0.5  # head width
    hh = 0.6 if A else 0.5
    bw, bd, bh = (0.4, 0.22, 0.62) if A else (0.5, 0.26, 0.72)
    lw, lh = (0.18, 0.78) if A else (0.25, 0.72)
    aw, ah = (0.16, 0.68) if A else (0.24, 0.7)
    skin, top, pants, shoe = mats_fn("skin"), mats_fn("top"), mats_fn("pants"), mats_fn("shoe")
    root = empty(name, loc)
    hips = empty(name + "_hips", (0, 0, lh), root)
    torso = empty(name + "_torso", (0, 0, 0), hips)
    body = box(name + "_body", (bw, bd, bh), (0, 0, bh / 2), top, torso)
    neck = empty(name + "_neck", (0, 0, bh), torso)
    head = box(name + "_head", (hw, hw, hh), (0, 0, hh / 2), skin, neck)
    parts = [body, head]
    if hair:
        hm = mats_fn(hair)
        parts.append(box(name + "_hairTop", (hw + 0.03, hw + 0.03, 0.12), (0, 0.0, hh + 0.03), hm, neck))
        parts.append(box(name + "_hairBack", (hw + 0.03, 0.08, hh * 0.7), (0, hw / 2 + 0.01, hh * 0.62), hm, neck))
        parts.append(box(name + "_fringe", (hw * 0.62, 0.06, 0.1), (-hw * 0.12, -hw / 2 - 0.01, hh - 0.03), hm, neck))
        parts.append(box(name + "_spike", (0.12, 0.12, 0.12), (hw * 0.18, -0.05, hh + 0.12), hm, neck))
    shL = empty(name + "_shL", (-(bw / 2 + aw / 2), 0, bh - 0.06), torso)
    shR = empty(name + "_shR", ((bw / 2 + aw / 2), 0, bh - 0.06), torso)
    armL = box(name + "_armL", (aw, aw, ah), (0, 0, -ah / 2 + 0.06), top, shL)
    armR = box(name + "_armR", (aw, aw, ah), (0, 0, -ah / 2 + 0.06), top, shR)
    handL = box(name + "_handL", (aw * 0.98, aw * 0.98, aw * 0.7), (0, 0, -ah + 0.1), skin, shL)
    handR = box(name + "_handR", (aw * 0.98, aw * 0.98, aw * 0.7), (0, 0, -ah + 0.1), skin, shR)
    hipL = empty(name + "_hipL", (-lw / 2 - 0.005, 0, 0), hips)
    hipR = empty(name + "_hipR", (lw / 2 + 0.005, 0, 0), hips)
    legL = box(name + "_legL", (lw, lw, lh), (0, 0, -lh / 2), pants, hipL)
    legR = box(name + "_legR", (lw, lw, lh), (0, 0, -lh / 2), pants, hipR)
    footL = box(name + "_footL", (lw * 1.02, lw * 1.25, lh * 0.18), (0, -lw * 0.12, -lh + lh * 0.09), shoe, hipL)
    footR = box(name + "_footR", (lw * 1.02, lw * 1.25, lh * 0.18), (0, -lw * 0.12, -lh + lh * 0.09), shoe, hipR)
    parts += [armL, armR, handL, handR, legL, legR, footL, footR]
    # face on the -Y side of the head
    fy = -hw / 2 - 0.004
    ink, white = mats_fn("ink"), mats_fn("white")
    es = (0.13 if A else 0.1) * eye_scale
    ez = hh * (0.48 if A else 0.5)
    ex = hw * 0.22
    F = R.face
    if top_eye:
        # one big eye on top of the head (original Eggchan design)
        # sits on the top-front edge, tilted toward the viewer so it reads in front shots
        eyeRoot = empty(name + "_eyeRoot", (0, -hw * 0.22, hh), head)
        eyeRoot.rotation_euler[0] = math.radians(38)  # +X tilt faces the eye toward -Y (camera side)
        eye = box(name + "_eye", (0.3, 0.24, 0.06), (0, 0, 0.03), white, eyeRoot)
        pup = box(name + "_pupil", (0.12, 0.12, 0.03), (0, -0.01, 0.065), ink, eyeRoot)
        if A:
            box(name + "_shine", (0.035, 0.035, 0.02), (0.03, -0.03, 0.085), white, pup)
        lid = box(name + "_lid", (0.31, 0.25, 0.05), (0, 0, 0.08), skin, eyeRoot)
        F.update(pupilL=pup, pupilR=pup, pupilLx=0, pupilRx=0, pupilZ=0.065, lookAmp=0.07, lidL=lid, lidR=lid)
        parts += [eye, pup, lid]
        lid.scale[2] = 0.001
        # front eyes as small dots too, so the face reads from the front
    else:
        F.update(lookAmp=es * 0.22)
    for side, sx in (("L", -ex), ("R", ex)):
        if not top_eye:
            w = box(f"{name}_eye{side}", (es, 0.012, es * (1.15 if A else 1.0)), (sx, fy, ez), white, head)
            pu = box(f"{name}_pupil{side}", (es * (0.62 if A else 0.5), 0.012, es * (0.85 if A else 0.55)), (sx, fy - 0.006, ez - es * 0.05), ink, head)
            if A:
                box(f"{name}_shine{side}", (es * 0.18, 0.012, es * 0.2), (sx + es * 0.12, fy - 0.01, ez + es * 0.18), white, head).parent = pu
            lid = box(f"{name}_lid{side}", (es * 1.08, 0.016, es * 1.2), (sx, fy - 0.009, ez + es * 0.1), skin, head)
            lid.scale[2] = 0.001
            F.update(**{f"pupil{side}": pu, f"pupil{side}x": sx, "pupilZ": ez - es * 0.05, f"lid{side}": lid})
        br = box(f"{name}_brow{side}", (es * 1.1, 0.014, 0.022), (sx, fy - 0.006, ez + es * 0.95), ink, head)
        F[f"brow{side}"] = br
    F["browZ"] = ez + es * 0.95
    mz = hh * 0.2
    F["mouth"] = box(name + "_mouth", (hw * 0.22, 0.012, 0.03), (0, fy - 0.006, mz), mats_fn("mouth"), head)
    F["cornerL"] = box(name + "_cornerL", (0.035, 0.012, 0.022), (-hw * 0.14, fy - 0.007, mz), ink, head)
    F["cornerR"] = box(name + "_cornerR", (0.035, 0.012, 0.022), (hw * 0.14, fy - 0.007, mz), ink, head)
    F["mouthZ"] = mz
    if scarf:
        sm = mats_fn("scarf")
        sc = box(name + "_scarf", (bw + 0.06, bd + 0.08, 0.1), (0, 0, bh - 0.04), sm, torso)
        tail = empty(name + "_scarfTail", (bw * 0.3, bd / 2 + 0.03, bh - 0.06), torso)
        t1 = box(name + "_scarfT1", (0.12, 0.05, 0.3), (0, 0.02, -0.15), sm, tail)
        R.p["scarfTail"] = tail
        parts += [sc, t1]
    R.p.update(root=root, hips=hips, torso=torso, neck=neck, head=head, shL=shL, shR=shR, hipL=hipL, hipR=hipR, handR=handR, handL=handL)
    R.parts = parts
    if outline:
        for o in parts:
            add_outline(o, outline, 0.018 if A else 0.012)
    return R


# ---------------------------------------------------------------- camera
def camera(name, loc, target, lens=50, fstop=2.8, focus=None):
    c = bpy.data.cameras.new(name)
    c.lens = lens
    c.sensor_width = 36
    o = bpy.data.objects.new(name, c)
    bpy.context.collection.objects.link(o)
    o.location = loc
    tgt = empty(name + "_tgt", target)
    con = o.constraints.new("TRACK_TO")
    con.target = tgt
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"
    c.dof.use_dof = fstop is not None
    if fstop:
        c.dof.aperture_fstop = fstop
        c.dof.focus_object = focus or tgt
    return o, tgt


def cut(frame, cam):
    sc = bpy.context.scene
    m = sc.timeline_markers.new(cam.name + str(frame), frame=frame)
    m.camera = cam
    if frame <= 1:
        sc.camera = cam


def move(o, f0, f1, a, b):
    o.location = a
    o.keyframe_insert("location", frame=f0)
    o.location = b
    o.keyframe_insert("location", frame=f1)
