"""Build Ember (hero) and Echo (shadow) as jointed, animated GLBs for Three.js / Remotion.
  blender -b --factory-startup -P build_char.py -- OUTDIR
Faces +X, Z up in Blender (glTF export converts to Y up). Joints are empties; meshes are rigid children, so the GLB needs no skinning
and AnimationMixer drives every joint. Outline = inverted hull (solidify, flipped normals, applied on export).
Clips (30 fps): idle run climb tired jump shock doubt victory loom
"""
import bpy, bmesh, math, sys, os
from mathutils import Matrix

OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "D:/studio/blender/gate"
os.makedirs(OUT, exist_ok=True)
FPS = 30


def mat(name, color, rough=0.6, emit=None, strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = color
    p.inputs["Roughness"].default_value = rough
    m.use_backface_culling = True
    if emit:
        p.inputs["Emission Color"].default_value = emit
        p.inputs["Emission Strength"].default_value = strength
    return m


def link(o, col):
    col.objects.link(o)
    return o


def mesh_obj(name, bm, mats, col):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    for m in mats:
        me.materials.append(m)
    return link(bpy.data.objects.new(name, me), col)


def outline(ob, t, omat):
    ob.data.materials.append(omat)
    md = ob.modifiers.new("Outline", "SOLIDIFY")
    md.thickness = -t
    md.use_flip_normals = True
    md.offset = 1.0
    md.material_offset = len(ob.data.materials) - 1


def capsule(name, r, L, mats, omat, ot, col):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=16, radius1=r, radius2=r, depth=L, matrix=Matrix.Translation((0, 0, -L / 2)))
    bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=r)
    bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=r, matrix=Matrix.Translation((0, 0, -L)))
    ob = mesh_obj(name, bm, mats, col)
    outline(ob, ot, omat)
    return ob


def blob(name, r, scale, mats, omat, ot, col):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=16, radius=r)
    bmesh.ops.transform(bm, matrix=Matrix.Diagonal((*scale, 1)), verts=bm.verts)
    ob = mesh_obj(name, bm, mats, col)
    if omat:
        outline(ob, ot, omat)
    return ob


def box(name, size, mats, col):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((*size, 1)))
    return mesh_obj(name, bm, mats, col)


def empty(name, parent, loc, col):
    e = link(bpy.data.objects.new(name, None), col)
    e.empty_display_size = 0.05
    e.parent = parent
    e.location = loc
    return e


def build(kind):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    col = bpy.context.scene.collection
    S = 1.0 if kind == "ember" else 1.25
    if kind == "ember":
        body = mat("EmberBody", (0.95, 0.60, 0.16, 1), 0.55, (1.0, 0.45, 0.05, 1), 0.10)
        ink = mat("EmberInk", (0.03, 0.02, 0.06, 1), 0.9)
        scarf = mat("Scarf", (0.85, 0.12, 0.10, 1), 0.7, (1.0, 0.1, 0.05, 1), 0.4)
        eye = mat("Eye", (0.02, 0.02, 0.03, 1), 0.3)
    else:
        body = mat("EchoBody", (0.025, 0.02, 0.05, 1), 0.7)
        ink = mat("EchoInk", (0.55, 0.36, 1.0, 1), 0.5, (0.55, 0.36, 1.0, 1), 2.2)
        scarf = None
        eye = mat("EchoEye", (0.9, 0.8, 1.0, 1), 0.3, (0.75, 0.6, 1.0, 1), 12.0)
    J = {}
    root = empty("root", None, (0, 0, 0), col)
    J["root"] = root
    hip = empty("hip", root, (0, 0, 0.95 * S), col)
    J["hip"] = hip
    ot = 0.055 * S
    tor = blob("torso", 0.30 * S, (0.85, 0.8, 1.5), [body], ink, ot, col)
    tor.parent = hip
    tor.location = (0, 0, 0.36 * S)
    chest = empty("chest", hip, (0, 0, 0.62 * S), col)
    J["chest"] = chest
    headj = empty("head", chest, (0.02, 0, 0.12 * S), col)
    J["head"] = headj
    hd = blob("headmesh", 0.50 * S if kind == "ember" else 0.34 * S, (1, 1, 1), [body], ink, ot * 1.2, col)
    hd.parent = headj
    hd.location = (0, 0, 0.42 * S if kind == "ember" else 0.34 * S)
    hr = 0.50 * S if kind == "ember" else 0.34 * S
    hz = hd.location.z
    # face
    if kind == "ember":
        for sy in (-1, 1):
            e = blob("eye", 0.065, (0.5, 1, 1.5), [eye], None, 0, col)
            e.parent = headj
            e.location = (hr * 0.93, 0.17 * sy, hz + 0.04)
            bj = empty("brow" + ("L" if sy < 0 else "R"), headj, (hr * 0.9, 0.17 * sy, hz + 0.19), col)
            J[bj.name] = bj
            b = box("browmesh", (0.04, 0.17, 0.035), [eye], col)
            b.parent = bj
        mj = empty("mouth", headj, (hr * 0.95, 0, hz - 0.15), col)
        J["mouth"] = mj
        mm = box("mouthmesh", (0.03, 0.2, 0.03), [eye], col)
        mm.parent = mj
    else:
        for sy in (-1, 1):
            e = box("slit", (0.03, 0.12, 0.03), [eye], col)
            e.parent = headj
            e.location = (hr * 0.92, 0.1 * sy, hz + 0.02)
            e.rotation_euler = (math.radians(18 * sy), 0, 0)
    # arms and legs
    for side, sy in (("L", -1), ("R", 1)):
        sh = empty("shoulder" + side, chest, (0, 0.36 * S * sy, 0.2 * S), col)
        J["shoulder" + side] = sh
        ua = capsule("uarm" + side, 0.085 * S, 0.40 * S, [body], ink, ot * 0.8, col)
        ua.parent = sh
        el = empty("elbow" + side, sh, (0, 0, -0.40 * S), col)
        J["elbow" + side] = el
        fa = capsule("farm" + side, 0.08 * S, 0.38 * S, [body], ink, ot * 0.8, col)
        fa.parent = el
        hp = empty("hipj" + side, hip, (0, 0.14 * S * sy, 0), col)
        J["hipj" + side] = hp
        th = capsule("thigh" + side, 0.11 * S, 0.48 * S, [body], ink, ot * 0.8, col)
        th.parent = hp
        kn = empty("knee" + side, hp, (0, 0, -0.48 * S), col)
        J["knee" + side] = kn
        sn = capsule("shin" + side, 0.095 * S, 0.46 * S, [body], ink, ot * 0.8, col)
        sn.parent = kn
        ft = blob("foot" + side, 0.1 * S, (1.5, 1.0, 0.7), [body], ink, ot * 0.8, col)
        ft.parent = kn
        ft.location = (0.08 * S, 0, -0.5 * S)
    if kind == "ember":
        lm = mat("Lantern", (1.0, 0.75, 0.3, 1), 0.4, (1.0, 0.62, 0.15, 1), 9.0)
        lantern = empty("lantern", J["elbowR"], (0.0, 0.0, -0.40), col)
        J["lantern"] = lantern
        cord = box("cord", (0.015, 0.015, 0.26), [ink], col)
        cord.parent = lantern
        cord.location = (0.12, 0, -0.1)
        lb = box("lanternbody", (0.17, 0.17, 0.24), [lm], col)
        lb.parent = lantern
        lb.location = (0.12, 0, -0.34)
        cap = box("lanterncap", (0.21, 0.21, 0.05), [ink], col)
        cap.parent = lantern
        cap.location = (0.12, 0, -0.2)
    if scarf:
        sc = blob("scarf", 0.2, (1.0, 1.55, 0.5), [scarf], ink, ot * 0.8, col)
        sc.parent = chest
        sc.location = (0, 0, 0.06)
        for i in range(2):
            tj = empty("tail%d" % i, chest if i == 0 else J["tail0"], (-0.2, 0.0, 0.0) if i == 0 else (-0.3, 0, 0), col)
            J["tail%d" % i] = tj
            t = blob("tailmesh", 0.075, (1.8, 1.1, 0.7), [scarf], ink, ot * 0.6, col)
            t.parent = tj
            t.location = (-0.12, 0, 0)
    return J


def clip(J, name, frames, fn, loop=True):
    """fn(t01, pose) fills pose[joint] = (x,y,z) euler (rad) or ('loc', ...). t01 in 0..1 (loop-safe)."""
    for ob in J.values():
        if ob.animation_data is None:
            ob.animation_data_create()
        ob.animation_data.action = None
        ob.rotation_mode = "XYZ"
    for f in range(frames + 1):
        t = f / frames
        pose = {}
        fn(t, pose)
        for k, ob in J.items():
            v = pose.get(k, (0, 0, 0))
            if k in ("hip", "root") and len(v) == 4:
                ob.location = (v[0], v[1], v[3]) if k == "root" else ob.location
            if k == "hip" and "hipz" in pose:
                ob.location.z = pose["hipz"]
            ob.rotation_euler = v[:3] if len(v) >= 3 else (0, 0, 0)
            ob.keyframe_insert("rotation_euler", frame=f + 1)
            if k == "hip":
                ob.keyframe_insert("location", frame=f + 1)
    for k, ob in J.items():
        ad = ob.animation_data
        if not ad or not ad.action:
            continue
        ad.action.name = f"{name}__{k}"
        tr = ad.nla_tracks.new()
        tr.name = name
        tr.strips.new(name, 1, ad.action)
        ad.action = None


def make_clips(J, kind):
    base = J["hip"].location.z
    S = 1.0 if kind == "ember" else 1.25
    sw = math.sin

    def P(pose, **kw):
        for k, v in kw.items():
            pose[k] = v

    def idle(t, p):
        b = sw(t * 2 * math.pi)
        p["chest"] = (0, 0.03 * b, 0); p["head"] = (0, -0.04 * b, 0.05 * sw(t * 2 * math.pi + 1))
        p["shoulderL"] = (0, -0.1 + 0.04 * b, 0); p["shoulderR"] = (0, -0.1 + 0.04 * b, 0)
        p["elbowL"] = (0, -0.25, 0); p["elbowR"] = (0, -0.25, 0)
        p["hipz"] = base + 0.012 * b
        if kind == "ember":
            p["browL"] = (0.1 * b, 0, 0); p["browR"] = (-0.1 * b, 0, 0)
            p["tail0"] = (0, -0.3 + 0.1 * b, 0); p["tail1"] = (0, -0.2 + 0.15 * sw(t * 2 * math.pi + 1), 0)

    def run(t, p, A=0.95, lean=0.22, kn=1.5, arm=1.0, bobamp=0.07):
        ph = t * 2 * math.pi
        p["hip"] = (0, lean * 0.4, 0); p["chest"] = (0, lean * 0.6, 0.06 * sw(ph)); p["head"] = (0, -lean * 0.5, 0)
        for s, o in (("L", 0), ("R", math.pi)):
            a = sw(ph + o)
            p["hipj" + s] = (0, -(A * a) , 0)
            p["knee" + s] = (0, max(0.15, kn * max(0, sw(ph + o + 1.1)) + 0.2), 0)
            p["shoulder" + s] = (0, A * arm * a * 0.9, 0)
            p["elbow" + s] = (0, -(1.2 + 0.3 * a), 0)
        p["hipz"] = base - 0.05 + bobamp * abs(sw(ph))
        if kind == "ember":
            p["tail0"] = (0, -0.5 - 0.3 * sw(ph * 2), 0); p["tail1"] = (0, -0.4 - 0.4 * sw(ph * 2 + 1), 0)
            p["browL"] = (0.35, 0, 0); p["browR"] = (-0.35, 0, 0)

    def climb(t, p):
        ph = t * 2 * math.pi
        p["hip"] = (0, 0.30, 0); p["chest"] = (0, 0.25, 0); p["head"] = (0, -0.2, 0)
        for s, o in (("L", 0), ("R", math.pi)):
            a = sw(ph + o); up = max(0, sw(ph + o + 0.6))
            p["hipj" + s] = (0, -(0.35 + 1.0 * up), 0)
            p["knee" + s] = (0, 0.3 + 1.5 * up, 0)
            p["shoulder" + s] = (0, 0.6 * a, 0)
            p["elbow" + s] = (0, -1.3, 0)
        p["hipz"] = base - 0.12 + 0.06 * sw(ph * 2)
        if kind == "ember":
            p["tail0"] = (0, -0.4, 0); p["tail1"] = (0, -0.3, 0); p["browL"] = (0.35, 0, 0); p["browR"] = (-0.35, 0, 0)

    def tired(t, p):
        ph = t * 2 * math.pi
        p["hip"] = (0, 0.35, 0); p["chest"] = (0, 0.3, 0); p["head"] = (0, 0.45, 0)
        for s, o in (("L", 0), ("R", math.pi)):
            a = sw(ph + o)
            p["hipj" + s] = (0, -0.5 * a - 0.2, 0); p["knee" + s] = (0, 0.5 + 0.5 * max(0, sw(ph + o + 1)), 0)
            p["shoulder" + s] = (0, 0.15 * a + 0.1, 0); p["elbow" + s] = (0, -0.15, 0)
        p["hipz"] = base - 0.1 + 0.03 * sw(ph * 2)
        if kind == "ember":
            p["browL"] = (-0.5, 0, 0); p["browR"] = (0.5, 0, 0); p["tail0"] = (0, 0.1, 0); p["tail1"] = (0, 0.2, 0)

    def jump(t, p):
        crouch = max(0, 1 - t / 0.25) * (t < 0.25)
        air = max(0, min(1, (t - 0.25) / 0.5))
        land = max(0, (t - 0.75) / 0.25)
        tuck = sw(math.pi * air) if t >= 0.25 and t <= 0.75 else 0
        cr = sw(min(t / 0.25, 1) * math.pi / 2) if t < 0.25 else 0
        p["hip"] = (0, 0.3 * cr + 0.1 * tuck, 0); p["chest"] = (0, 0.2 * cr, 0)
        for s in "LR":
            p["hipj" + s] = (0, -(0.9 * cr + 1.1 * tuck), 0); p["knee" + s] = (0, 1.3 * cr + 1.6 * tuck + 0.6 * (sw(land * math.pi) if land else 0), 0)
            p["shoulder" + s] = (0, -(0.4 * cr) - 2.2 * tuck + 0.0, 0); p["elbow" + s] = (0, -0.4, 0)
        p["hipz"] = base - 0.35 * cr - 0.22 * (sw(land * math.pi) if land else 0)
        if kind == "ember":
            p["tail0"] = (0, -0.9 * tuck, 0); p["tail1"] = (0, -0.9 * tuck, 0)

    def shock(t, p):
        r = sw(min(t * 3, 1) * math.pi / 2); w = 0.04 * sw(t * 40) * (1 - t)
        p["hip"] = (0, -0.25 * r, 0); p["chest"] = (0, -0.3 * r, 0); p["head"] = (0, -0.35 * r + w, w)
        for s in "LR":
            p["shoulder" + s] = (0, -2.2 * r, 0); p["elbow" + s] = (0, -0.5, 0)
            p["hipj" + s] = (0, 0.3 * r, 0); p["knee" + s] = (0, 0.4 * r, 0)
        p["hipz"] = base + 0.04 * r
        if kind == "ember":
            p["browL"] = (-0.45 * r, 0, 0); p["browR"] = (0.45 * r, 0, 0); p["mouth"] = (0, 0, 0)

    def doubt(t, p):
        b = sw(t * 2 * math.pi)
        p["hip"] = (0, 0.18, 0); p["chest"] = (0, 0.22 + 0.02 * b, 0); p["head"] = (0, 0.5, 0.12 * sw(t * 2 * math.pi + 2))
        for s in "LR":
            p["shoulder" + s] = (0, 0.08, 0); p["elbow" + s] = (0, -0.12, 0)
            p["hipj" + s] = (0, -0.05, 0); p["knee" + s] = (0, 0.15, 0)
        p["hipz"] = base - 0.04 + 0.01 * b
        if kind == "ember":
            p["browL"] = (-0.55, 0, 0); p["browR"] = (0.55, 0, 0); p["tail0"] = (0, 0.15, 0); p["tail1"] = (0, 0.25, 0)

    def victory(t, p):
        ph = t * 2 * math.pi; h = abs(sw(ph))
        p["hip"] = (0, -0.05, 0); p["chest"] = (0, -0.12, 0); p["head"] = (0, -0.25, 0)
        for s in "LR":
            p["shoulder" + s] = (0, -(2.9 + 0.1 * sw(ph * 2)), 0); p["elbow" + s] = (0, -0.2, 0)
            p["hipj" + s] = (0, -0.1, 0); p["knee" + s] = (0, 0.3 + 0.4 * (1 - h), 0)
        p["hipz"] = base + 0.16 * h
        if kind == "ember":
            p["browL"] = (0.3, 0, 0); p["browR"] = (-0.3, 0, 0); p["tail0"] = (0, -0.6 * h, 0); p["tail1"] = (0, -0.5 * h, 0)

    def loom(t, p):
        ph = t * 2 * math.pi
        p["hip"] = (0, 0.05 * sw(ph), 0); p["chest"] = (0, 0.1 + 0.05 * sw(ph), 0.1 * sw(ph + 1)); p["head"] = (0, 0.15, 0)
        for s, o in (("L", 0), ("R", 1.3)):
            p["shoulder" + s] = (0, -1.1 - 0.25 * sw(ph + o), 0); p["elbow" + s] = (0, -0.5 - 0.2 * sw(ph + o + 1), 0)
            p["hipj" + s] = (0, 0, 0); p["knee" + s] = (0, 0.05, 0)
        p["hipz"] = base + 0.06 * sw(ph)

    for nm, fr, fn in (("idle", 60, idle), ("run", 16, run), ("climb", 24, climb), ("tired", 48, tired), ("jump", 24, jump),
                       ("shock", 20, shock), ("doubt", 60, doubt), ("victory", 30, victory), ("loom", 60, loom)):
        clip(J, nm, fr, fn)


for kind in ("ember", "echo"):
    J = build(kind)
    make_clips(J, kind)
    fp = os.path.join(OUT, f"{kind}.glb")
    bpy.ops.export_scene.gltf(filepath=fp, export_format="GLB", export_animations=True, export_animation_mode="NLA_TRACKS",
                              export_apply=True, export_yup=True, export_cameras=False, export_lights=False)
    print("EXPORTED", fp, os.path.getsize(fp))
