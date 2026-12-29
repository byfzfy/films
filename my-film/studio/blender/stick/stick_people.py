"""The stick people: one smooth skinned mesh on a real armature, a round head, small mitts and feet, a thin ink line around everything. Our own design.
  Stick(name, look, seed)    look = "Discipline" or dict(trait="Discipline", col="#8fe3ff", mark="headband", face=False, build=1., head=1.)
The pose is the one of motion.py: hip, lean, side, tw, feet, hands, el, yaw, nod, tilt, toe, fy, and here also curl (rounds the back, + = forward), al (longer arms), roll (whole body turns over).
Same use as the other people of the studio: prep(frames), set(tick, camera, target), .objs, .headP, .hw, .root. x forward, y to their left, z up, metres for size 1."""
import math, random
import bpy, bmesh, numpy as np
from mathutils import Matrix, Quaternion, Vector
from toonrig import clamp, ik, lin, mix, ss
import toon25
from stick_build import TR, RX, RY, RZ, airy, number, shade, shared_rgb, PI
from stick_cast import TRAITS
# ------------------------------------------------------------------ the body at rest: arms straight out, legs straight down
HIPZ, SPINE, NECKUP, HEADR = .90, .50, .275, .205; SHY, SHZ, UA, FA, HIPY, TH, SHN, ANK, SPLAY = .118, .435, .32, .30, .072, .42, .40, .10, .42
def rest():
    J = dict(pelvis=((0, 0, HIPZ), (0, 0, HIPZ + .17)), spine=((0, 0, HIPZ + .17), (0, 0, HIPZ + .33)), chest=((0, 0, HIPZ + .33), (0, 0, HIPZ + SPINE)), neck=((0, 0, HIPZ + SPINE), (0, 0, HIPZ + SPINE + .055)), head=((0, 0, HIPZ + SPINE + .055), (0, 0, HIPZ + SPINE + .055 + 2 * HEADR)))
    for i, sd in enumerate("LR"):
        y = 1 - 2 * i; z = HIPZ + SHZ; J["arm" + sd] = ((0, y * SHY, z), (0, y * (SHY + UA), z)); J["fore" + sd] = ((0, y * (SHY + UA), z), (0, y * (SHY + UA + FA), z)); J["hand" + sd] = ((0, y * (SHY + UA + FA), z), (0, y * (SHY + UA + FA + .10), z))
        H = Vector((0, y * HIPY, HIPZ - .03)); d = Vector((0, y * math.sin(SPLAY), -math.cos(SPLAY))); K_, A = H + d * TH, H + d * (TH + SHN); J["leg" + sd] = (H, K_); J["shin" + sd] = (K_, A); J["foot" + sd] = (A, A + Vector((.13, 0, -.05)))
    return {k: (Vector(a), Vector(b)) for k, (a, b) in J.items()}
PARENT = dict(spine="pelvis", chest="spine", neck="chest", head="neck", **{a + sd: b + (sd if b not in ("chest", "pelvis") else "") for sd in "LR" for a, b in (("arm", "chest"), ("fore", "arm"), ("hand", "fore"), ("leg", "pelvis"), ("shin", "leg"), ("foot", "shin"))})
_BODY = {}
def body(w=1.):
    """the skin: round limbs melted together, then smoothed. -> points, faces, weights {bone: numbers}"""
    if w in _BODY: return _BODY[w]
    J = rest(); bm = bmesh.new()
    def pill(a, b, r0, r1, sy=1.):
        a, b = Vector(a), Vector(b); n = 9; d = (b - a); q = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        for i in range(n): t = i / (n - 1); m = TR(a.lerp(b, t)) @ q @ Matrix.Diagonal((1, sy, 1, 1)); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=mix(r0, r1, t), matrix=m)
        m = TR((a + b) / 2) @ q; bmesh.ops.create_cone(bm, cap_ends=True, segments=28, radius1=r0, radius2=r1, depth=max(d.length, .001), matrix=m)
    L, S = .066 * w, .080 * w; TZ = (-.03, .04, .14, .24, .34, .41, .46); TW = np.array((.104, .114, .106, .106, .122, .124, .100)) * w
    for z in np.linspace(-.03, .46, 26): h = float(np.interp(z, TZ, TW)); bmesh.ops.create_uvsphere(bm, u_segments=36, v_segments=18, radius=S * .98, matrix=TR((0, 0, HIPZ + float(z))) @ Matrix.Diagonal((1, h / (S * .98), 1, 1)))   # the trunk is wider than deep, so from the front it is a body and not a fourth limb
    pill((0, 0, HIPZ + SPINE - .07), (0, 0, HIPZ + SPINE + .12), S * .84, S * .70)
    for i, sd in enumerate("LR"):
        y = 1 - 2 * i; a, b = J["arm" + sd]; pill((0, y * .03, a.z - .012), a, S * .92, L * 1.12); pill(a, b, L * 1.12, L * .98); a, b = J["fore" + sd]; pill(a, b, L * .98, L * .88)
        h = J["hand" + sd][0]; pill(h + Vector((0, -y * .01, 0)), h + Vector((0, y * .062, 0)), L * 1.06, L * 1.10); pill(h + Vector((.018, y * .01, 0)), h + Vector((.072, y * .050, .006)), L * .50, L * .46)
        a, b = J["leg" + sd]; pill((0, y * .035, HIPZ - .02), a, S * .92, L * 1.24); pill(a, b, L * 1.24, L * 1.08); a, b = J["shin" + sd]; pill(a, b, L * 1.08, L * .96); f = J["foot" + sd][0]; z = f.z - ANK; pill((-.012, f.y, z + .062), (.075, f.y, z + .055), .060 * (.6 + .4 * w), .054 * (.6 + .4 * w))
    me = bpy.data.meshes.new("raw"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("raw", me); bpy.context.scene.collection.objects.link(o); q = o.modifiers.new("r", "REMESH"); q.mode = "VOXEL"; q.voxel_size = .0125; q.use_smooth_shade = True; q = o.modifiers.new("s", "SMOOTH"); q.factor = .5; q.iterations = 9
    dg = bpy.context.evaluated_depsgraph_get(); e = o.evaluated_get(dg).to_mesh(); P = np.empty(len(e.vertices) * 3, np.float32); e.vertices.foreach_get("co", P); P = P.reshape(-1, 3).astype(float); F = [tuple(f.vertices) for f in e.polygons]; bpy.data.objects.remove(o)
    z0 = J["footL"][0].z - ANK; P[:, 2] = np.where(P[:, 2] < z0 + .05, np.maximum(P[:, 2], z0 + .006), P[:, 2])   # a flat sole
    s = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)); W = {k: np.zeros(len(P)) for k in J}; x, y, z = P.T; arm = s((np.abs(y) - SHY + .044) / .085) * s((z - HIPZ - SHZ + .125) / .06); down = (np.abs(y) - HIPY) * math.sin(SPLAY) - (z - (HIPZ - .03)) * math.cos(SPLAY); leg = s((down + .005) / .10) * (z < HIPZ + .1); core = 1 - arm - leg
    a, b, c = s((z - HIPZ - .11) / .12), s((z - HIPZ - .27) / .12), s((z - HIPZ - SPINE + .02) / .07); W["pelvis"] = core * (1 - a); W["spine"] = core * a * (1 - b); W["chest"] = core * b * (1 - c); W["neck"] = core * c
    for i, sd in enumerate("LR"):
        me_ = (y > 0) == (i == 0); d = np.abs(y); e1, e2 = s((d - SHY - UA + .055) / .11), s((d - SHY - UA - FA + .030) / .06); A = arm * me_; W["arm" + sd] = A * (1 - e1); W["fore" + sd] = A * e1 * (1 - e2); W["hand" + sd] = A * e1 * e2
        k1, k2 = s((down - TH + .050) / .10), s((down - TH - SHN + .055) / .06); G = leg * me_; W["leg" + sd] = G * (1 - k1); W["shin" + sd] = G * k1 * (1 - k2); W["foot" + sd] = G * k1 * k2
    _BODY[w] = P, F, W; return _BODY[w]

FINISH = ["toon"]
def skin(nm, col, rough=.62, limbs=False):
    """the colour of a body or of something it wears.
    FINISH toon (default): two soft tones and a thin light edge, like ink and paint. The real lamps decide where the darker tone lies, so the figure still sits in its place; colour "tint" and brightness "flat" come from the mood.
    FINISH round: softly shaded by the lamps like everything else.
    limbs: the arm and leg that are farther from the camera go grey. That one trick makes walking and fighting readable"""
    m = bpy.data.materials.new("stk_" + nm); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]; c = n.new("ShaderNodeRGB"); c.name = "col"; c.outputs[0].default_value = (*lin(col), 1); src = c.outputs[0]
    def M(op, a, b_=None, c_=None):
        q = n.new("ShaderNodeMath"); q.operation = op
        for k, v in enumerate((a, b_, c_)):
            if v is not None: l.new(v, q.inputs[k]) if not isinstance(v, (int, float)) else setattr(q.inputs[k], "default_value", v)
        return q.outputs[0]
    def scale(a, f): q = n.new("ShaderNodeVectorMath"); q.operation = "SCALE"; l.new(a, q.inputs[0]); l.new(f, q.inputs["Scale"]) if not isinstance(f, (int, float)) else setattr(q.inputs["Scale"], "default_value", f); return q.outputs[0]
    def vec(op, a, b_): q = n.new("ShaderNodeVectorMath"); q.operation = op; l.new(a, q.inputs[0]); l.new(b_, q.inputs[1]); return q.outputs[0]
    if limbs: a = n.new("ShaderNodeAttribute"); a.attribute_name = "Side"; v = n.new("ShaderNodeValue"); v.name = "far"; src = scale(src, M("SUBTRACT", 1., M("MULTIPLY", M("MINIMUM", M("MAXIMUM", M("MULTIPLY", a.outputs["Fac"], v.outputs[0]), 0.), 1.), .62)))
    t = n.new("ShaderNodeGroup"); t.node_tree = shared_rgb("tint"); e = n.new("ShaderNodeValue"); e.name = "own"; e.outputs[0].default_value = 1.; b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = .12
    if FINISH[0] == "round": l.new(src, b.inputs["Base Color"]); l.new(vec("MULTIPLY", src, t.outputs[0]), b.inputs["Emission Color"]); l.new(M("MULTIPLY", M("MULTIPLY", number(m, "flat", .55), e.outputs[0]), .22), b.inputs["Emission Strength"]); airy(m); return m
    d = n.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = (1, 1, 1, 1); q = n.new("ShaderNodeShaderToRGB"); l.new(d.outputs[0], q.inputs[0]); bw = n.new("ShaderNodeRGBToBW"); l.new(q.outputs[0], bw.inputs[0]); w = M("MULTIPLY", bw.outputs[0], number(m, "lit", 1.)); r = n.new("ShaderNodeMapRange"); r.interpolation_type = "SMOOTHSTEP"; r.inputs[1].default_value = .10; r.inputs[2].default_value = .26; r.inputs[3].default_value = .70; r.inputs[4].default_value = 1.; l.new(w, r.inputs[0])
    fr = n.new("ShaderNodeLayerWeight"); fr.inputs[0].default_value = .5; r2 = n.new("ShaderNodeMapRange"); r2.interpolation_type = "SMOOTHSTEP"; r2.inputs[1].default_value = .72; r2.inputs[2].default_value = .86; l.new(fr.outputs["Facing"], r2.inputs[0]); r3 = n.new("ShaderNodeMapRange"); r3.inputs[1].default_value = .35; r3.inputs[2].default_value = .9; l.new(w, r3.inputs[0]); rim = M("MULTIPLY", M("MULTIPLY", r2.outputs[0], r3.outputs[0]), M("MULTIPLY", number(m, "rim", .5), .6)); rc = n.new("ShaderNodeGroup"); rc.node_tree = shared_rgb("rimc")
    base = scale(vec("MULTIPLY", src, t.outputs[0]), M("MULTIPLY", r.outputs[0], M("MULTIPLY", number(m, "flat", .55), e.outputs[0]))); em = n.new("ShaderNodeEmission"); l.new(vec("ADD", base, scale(rc.outputs[0], rim)), em.inputs[0]); o = n["Material Output"]; l.new(em.outputs[0], o.inputs[0]); n.remove(b); airy(m); return m
def ink(nm, col="#0d0a16"):
    m = bpy.data.materials.new("ink_" + nm); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; o = n["Material Output"]; n.remove(n["Principled BSDF"]); e = n.new("ShaderNodeEmission"); e.name = "E"; e.inputs[0].default_value = (*lin(col), 1); e.inputs[1].default_value = 1; l.new(e.outputs[0], o.inputs[0]); m.use_backface_culling = True; m.use_backface_culling_shadow = True; airy(m); return m
def frame_of(d, q): return d.to_4x4() if False else q

class Stick(toon25.Toon):
    dark = None
    def __init__(s, nm, look, off=0):
        L = dict(trait=look) if isinstance(look, str) else dict(look); T = TRAITS.get(L.get("trait"), {}); K = s.K = {**dict(col="#f2f0ea", mark=(), build=1., head=1., face=False, markc="#e9f8ff"), **T, **L}; s.nm = nm; s.off = off or sum(map(ord, nm)); s.R = random.Random(s.off); s.objs = []; s.hw = [Vector(), Vector()]; s.headP = Vector(); s.hands = [None, None]; s.cc = Vector((0, -1, 0)); s.F = []; s.blink = []; s.HM = [Matrix(), Matrix()]; s.ob = {}; s.state = None
        P, F, W = body(K["build"]); J = rest(); C = bpy.context.scene.collection; s.mat = skin(nm, K["col"], limbs=True); s.headm = skin(nm + "_h", K["col"]); s.ink = ink(nm)
        ad = bpy.data.armatures.new("arm_" + nm); s.arm = bpy.data.objects.new("arm_" + nm, ad); C.objects.link(s.arm); bpy.context.view_layer.objects.active = s.arm; bpy.ops.object.mode_set(mode="EDIT")
        for k, (a, b) in J.items(): e = ad.edit_bones.new(k); e.head, e.tail = a, b; e.roll = 0
        for k, p in PARENT.items(): ad.edit_bones[k].parent = ad.edit_bones[p]; ad.edit_bones[k].use_connect = False
        bpy.ops.object.mode_set(mode="OBJECT"); s.rest = {k: ad.bones[k].matrix_local.copy() for k in J}; s.inv = {k: m.inverted() for k, m in s.rest.items()}
        for b in s.arm.pose.bones: b.rotation_mode = "QUATERNION"
        def mesh(name, P_, F_, mt, shadow):
            me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in P_], [], F_); me.materials.append(mt); me.polygons.foreach_set("use_smooth", [True] * len(F_)); me.update(); o = bpy.data.objects.new(name, me); C.objects.link(o)
            for k, w in W.items():
                g = o.vertex_groups.new(name=k); ix = np.nonzero(w > .004)[0]
                for i in ix: g.add([int(i)], float(w[i]), "REPLACE")
            q = o.modifiers.new("arm", "ARMATURE"); q.object = s.arm; q.use_deform_preserve_volume = True; o.visible_shadow = shadow; s.objs.append(o); return o
        s.body = mesh("st_" + nm, P, F, s.mat, True); N = np.empty(len(P) * 3, np.float32); s.body.data.vertices.foreach_get("normal", N); N = N.reshape(-1, 3); s.line = .027; s.hull = mesh("st_" + nm + "_ink", P + N * s.line, [f[::-1] for f in F], s.ink, False); s.glow = None; s.creases(P, N, W)
        sd = sum(np.clip(W[k + "L"] - W[k + "R"], -1, 1) for k in ("arm", "fore", "hand", "leg", "shin", "foot")); s.body.data.attributes.new("Side", "FLOAT", "POINT").data.foreach_set("value", np.clip(sd * 1.6, -1, 1).astype(np.float32)); s.objs.append(s.arm); s.HR = HEADR * K["head"]; s.bit("head", [("ball", s.HR, (0, 0, 0))], s.headm); s.marks()
    def creases(s, P, N, W):
        """which points of the ink hull lie near a joint: there the line must step back when the joint closes, or it comes out of the fold as black zigzags"""
        J = rest(); s.hp = P; s.hn = N; s.cr = []
        for a, b, r in (("arm", "fore", .13), ("fore", "hand", .08), ("leg", "shin", .14), ("shin", "foot", .11), ("pelvis", "leg", .13)):
            for sd in "LR":
                a_ = a if a == "pelvis" else a + sd; at = np.array(J[b + sd][0]); d = np.array((J[a_][1] - J[a_][0]).normalized()); near = np.exp(-(np.linalg.norm(P - at, axis=1) / r) ** 2 * 1.4) * np.clip(sum(W[k + sd] for k in ("arm", "fore", "hand") if a in ("arm", "fore")) if a in ("arm", "fore") else sum(W[k + sd] for k in ("leg", "shin", "foot")) + (W["pelvis"] if a == "pelvis" else 0), 0, 1); ix = np.nonzero(near > .02)[0]; s.cr.append((a_, b + sd, d, Vector((J[b + sd][1] - J[b + sd][0]).normalized()), ix, near[ix]))
    def thin(s, cam, tgt, lens):
        """the ink line keeps its look when the camera comes near: a drawing has no line five times as thick in a close-up"""
        H = (Vector(cam) - s.headP).length * 36 / max(lens, 1); s.L = clamp(.0118 * H, .007, s.line)
        for q, o in s.ob.items():
            if not q.endswith("_ink"): continue
            m = o.modifiers.get("thin")
            if not m:
                c = np.empty(len(o.data.vertices) * 3, np.float32); n = c.copy(); o.data.vertices.foreach_get("co", c); o.data.vertices.foreach_get("normal", n); c = c.reshape(-1, 3); n = n.reshape(-1, 3); m = o.modifiers.new("thin", "DISPLACE"); m.direction = "NORMAL"; m.mid_level = 0.; o["out"] = 1. if float(((c - c.mean(0)) * n).sum()) > 0 else -1.
            m.strength = -(s.line - s.L) * o["out"]
    def uncrease(s, W):
        k = np.ones(len(s.hp))
        for a, b, d, c, ix, near in s.cr:
            A, B = ((W[q] @ s.inv[q]).to_3x3() for q in (a, b)); v = np.array((A.inverted_safe() @ (B @ c)).normalized()); r0 = d if a[:-1] != "shin" and a != "pelvis" else np.array(c); an = math.acos(max(-1., min(1., float(v @ r0))))
            if an < .5: continue
            u = v - r0 * float(v @ r0); u /= np.linalg.norm(u) + 1e-9; q = np.clip((s.hn[ix] @ u + .15) / .55, 0, 1); k[ix] = np.minimum(k[ix], 1 - 1.5 * min(1., (an - .5) / .6) * near * q)
        s.hull.data.vertices.foreach_set("co", (s.hp + s.hn * (getattr(s, 'L', s.line) * k)[:, None]).astype(np.float32).ravel()); s.hull.data.update()
    def bit(s, key, parts, mt, hull=True, bone="head"):
        """a stiff part that follows a bone: parts = [("ball" | "geo", ...)]"""
        for name, grow, m, sh in ((key, 0, mt, True), (key + "_ink", s.line, s.ink, False)) if hull else ((key, 0, mt, True),):
            bm = bmesh.new()
            for q in parts:
                if q[0] == "ball": bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=q[1] + grow, matrix=TR(q[2]) @ (Matrix.Diagonal((*q[3], 1)) if len(q) > 3 else Matrix()))
                else:
                    P, F = q[1], q[2]; V = [bm.verts.new(p) for p in P]; [bm.faces.new([V[i] for i in f]) for f in F]
            if grow:
                bm.normal_update()
                if parts[0][0] != "ball":
                    for v in bm.verts: v.co += v.normal * grow
                bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
            for f in bm.faces: f.smooth = True
            me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); o = bpy.data.objects.new("st_" + s.nm + "_" + name, me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = sh; o.rotation_mode = "QUATERNION"; s.ob[name] = o; o["bone"] = bone; s.objs.append(o)
    # -------------------------------------------------------------- our small marks per trait
    def marks(s):
        R, K = s.HR, s.K; mk = K["mark"]; mk = (mk,) if isinstance(mk, str) else mk; c = K["markc"]; mm = lambda k, h, r=.6: skin(f"{s.nm}_{k}", h, rough=r)
        def torus(R1, r, z, sx=1., squash=1.4, n=40, k=8): P = [((R1 + r * math.cos(2 * PI * j / k)) * math.cos(2 * PI * i / n) * sx, (R1 + r * math.cos(2 * PI * j / k)) * math.sin(2 * PI * i / n), z + r * squash * math.sin(2 * PI * j / k)) for i in range(n) for j in range(k)]; return P, [(i * k + j, ((i + 1) % n) * k + j, ((i + 1) % n) * k + (j + 1) % k, i * k + (j + 1) % k) for i in range(n) for j in range(k)]
        s.tails = []; s.strip = None
        if "headband" in mk:
            z = R * .34; s.bit("band", [("geo", *torus(math.sqrt(R * R - z * z) * .99, .020, z, squash=1.7))], mm("band", c)); s.bit("knot", [("ball", .034, (-math.sqrt(R * R - z * z) - .014, 0, z), (.8, 1.1, 1.))], s.ob["band"].data.materials[0]); s.tails = [("band", (-math.sqrt(R * R - z * z) - .02, sy * .012, z), .27 + .05 * sy, .030) for sy in (1, -1)]
        if "crown" in mk:
            n = 40; r0, z0 = R * .70, R * .66; P = []
            for i in range(n): a = 2 * PI * i / n; t = abs((i * 5 / n) % 1 * 2 - 1); P += [(r0 * math.cos(a), r0 * math.sin(a), z0), (r0 * 1.14 * math.cos(a), r0 * 1.14 * math.sin(a), z0 + .062 + .092 * t ** 1.3), (r0 * 1.06 * math.cos(a), r0 * 1.06 * math.sin(a), z0 + .062 + .092 * t ** 1.3), (r0 * .92 * math.cos(a), r0 * .92 * math.sin(a), z0)]
            s.bit("crown", [("geo", P, [(i * 4 + j, ((i + 1) % n) * 4 + j, ((i + 1) % n) * 4 + (j + 1) % 4, i * 4 + (j + 1) % 4) for i in range(n) for j in range(4)])], mm("crown", c, .28))
        if "scarf" in mk: s.bit("scarf", [("geo", *torus(.098, .040, HIPZ + SPINE - .015, squash=1.0))], mm("scarf", c, .9), bone="chest"); s.tails += [("scarf", (-.10, .03 * sy, HIPZ + SPINE - .02), .40 + .06 * sy, .055) for sy in (1, -1)]
        if "belt" in mk: s.bit("belt", [("geo", *torus(.116 * K["build"], .017, HIPZ + .085, sx=.72, squash=1.8))], mm("belt", c, .8), bone="pelvis"); s.tails += [("belt", (.080, .02 * sy, HIPZ + .08), .17 + .03 * sy, .030) for sy in (1, -1)]
        if "wrists" in mk: [s.bit("wrist" + sd, [("geo", *[[(p[0], (1 - 2 * i) * (SHY + UA + FA - .055) + p[2], HIPZ + SHZ + p[1]) for p in torus(.054, .014, 0, squash=2.2)[0]], [f[::-1] for f in torus(.054, .014, 0)[1]]])], mm("wrist", c, .9), bone="fore" + sd) for i, sd in enumerate("LR")]
        if "hood" in mk: s.bit("hood", [("ball", R * 1.10, (-R * .12, 0, R * .03), (1., 1.02, 1.04))], mm("hood", c, .95)); s.hoodcut()
        if "cap" in mk: s.bit("cap", [("ball", R * 1.06, (-.004, 0, R * .13), (1, 1, .93)), ("ball", R * .62, (R * .92, 0, R * .34), (1.15, 1.05, .13))], mm("cap", c, .85)); s.cut("cap", lambda v: v.z < R * .30)
        if "glasses" in mk:
            g = []
            for sy in (1, -1): P, F = torus(.056, .010, 0, squash=1.); g.append(("geo", [(R * .955 + .012 + p[2], sy * .075 + p[0], R * .05 + p[1]) for p in P], F))
            s.bit("glasses", g + [("ball", .010, (R * .985, 0, R * .06), (1, 2.4, 1))], mm("glasses", c, .3), hull=False)
        if "headphones" in mk: P, F = torus(R * 1.10, .017, 0, squash=1.); keep = [i for i, p in enumerate(P)]; s.bit("phones", [("geo", [(p[2], p[1], p[0]) for p in P], F), *[("ball", .072, (0, sy * (R + .018), -.01), (1, .52, 1)) for sy in (1, -1)]], mm("phones", c, .4)); s.cut("phones", lambda v: v.z < -.085)
        if "backpack" in mk: s.bit("pack", [("ball", .165, (-.185, 0, HIPZ + .30), (.72, .95, 1.22)), ("ball", .10, (-.275, 0, HIPZ + .22), (.6, 1.1, .8))], mm("pack", c, .9), bone="chest")
        if "tie" in mk: s.bit("tie", [("ball", .024, (.088, 0, HIPZ + SPINE - .055), (.7, 1, .8)), ("ball", .036, (.094, 0, HIPZ + SPINE - .20), (.35, .9, 3.6))], mm("tie", c, .8), bone="chest")
        if "antenna" in mk: s.bit("antenna", [("geo", *[[(p[0] - .02, p[1], R * .9 + p[2] * 3) for p in torus(.016, .012, .03, squash=3.)[0]], torus(.012, .008, 0)[1]]), ("ball", .062, (-.02, 0, R + .135))], mm("antenna", c, .4))
        for i, (k, at, ln, w) in enumerate(s.tails):   # cloth ends that fly: a ribbon of nine pieces on a chain
            me = bpy.data.meshes.new(f"tail{i}"); n = 9; me.from_pydata([(0, 0, 0)] * (n * 2), [], [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(n - 1)]); me.materials.append(s.ob[k].data.materials[0]); me.polygons.foreach_set("use_smooth", [True] * (n - 1)); o = bpy.data.objects.new(f"st_{s.nm}_tail{i}", me); bpy.context.scene.collection.objects.link(o); q = o.modifiers.new("t", "SOLIDIFY"); q.thickness = .014; q.offset = 0; s.ob[f"tail{i}"] = o; s.objs.append(o)
        if K["face"]:   # small and simple: two eyes and two brows, only when a film asks for it
            blk = ink(s.nm + "_face"); blk.use_backface_culling = False
            for i, sy in enumerate((1, -1)): s.bit(f"eye{i}", [("ball", .021, (0, 0, 0), (.5, 1, 1.45))], blk, hull=False); s.bit(f"brow{i}", [("ball", .012, (0, 0, 0), (.7, 4.0, .9))], blk, hull=False)
    def cut(s, k, f):
        for q in (k, k + "_ink"):
            if q in s.ob: me = s.ob[q].data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[v for v in bm.verts if f(v.co)], context="VERTS"); bm.to_mesh(me); bm.free(); me.materials[0].use_backface_culling = q.endswith("_ink")
    def hoodcut(s):
        """open in front: one clean cut by a slanted plane"""
        for q in ("hood", "hood_ink"): me = s.ob[q].data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(s.HR * .30, 0, 0), plane_no=(1, 0, -.28), clear_outer=True); bm.to_mesh(me); bm.free()
        s.ob["hood"].data.materials[0].use_backface_culling = False
    def lights(s, *a, **k): pass
    # -------------------------------------------------------------- one picture
    def face(s, *_): s.v.append(0)   # these people have no face. The checks ask whether something is drawn there: the head always is
    def prep(s, frames, wind=(.1, 0)):
        super().prep(frames, wind); k = max(.05, frames[0][0].to_scale().x); s.TL = []; N = len(frames)
        for i, (key, at, ln, w) in enumerate(s.tails):   # verlet chains, always worked out from the start of the scene
            bone = s.ob[key]["bone"]; n = 9; seg = ln * k / (n - 1); A = []
            for g in range(N): B = s.bones(*frames[g][:2], s.sim[g]); A.append((B[bone] @ s.inv[bone] @ Vector(at)) if bone != "head" else B["HD"] @ Vector(at))
            back = (A[1] - A[0]) if N > 1 else Vector(); r0 = frames[0][0].to_3x3().normalized() @ Vector((-1, 0, 0)); ch = [A[0] + (r0 * .8 + Vector((0, 0, -.6))) * seg * j for j in range(n)]; old = [c - back / 3 for c in ch]; T = []
            for g in [0] * 30 + list(range(N)):
                for sub in range(3):
                    for j in range(1, n): v = (ch[j] - old[j]) * .955; old[j] = ch[j].copy(); w_ = Vector((wind[0], wind[1], 0)) * (2.6 + 1.6 * math.sin(len(T) * .19 + j * .7 + i)) + Vector((0, .8 * math.sin(len(T) * .27 + j * 1.1 + i * 2), .5 * math.sin(len(T) * .33 + j * .9))); ch[j] = ch[j] + v + (Vector((0, 0, -9.8 * .62 * k)) + w_ * k) / 8100
                    ch[0] = A[g].copy()
                    for _ in range(6):
                        for j in range(1, n): d = ch[j] - ch[j - 1]; L_ = d.length or 1e-6; e = d * ((L_ - seg) / L_); ch[j] = ch[j] - e * (1. if j == 1 else .55); j > 1 and ch.__setitem__(j - 1, ch[j - 1] + e * .45)
                T.append([c.copy() for c in ch])
            s.TL.append(T[30:])
    def bones(s, root, p, m):
        """pose -> world matrix of every bone (no Blender state is touched, so any moment can be asked)"""
        sq = m["sq"] * .75; S = root @ Matrix.Diagonal((1 - sq * .5, 1 - sq * .5, 1 + sq, 1)); lean, side = p.get("lean", 0), p.get("side", 0); up = Vector((math.sin(lean), math.sin(side), math.cos(lean))).normalized(); hip = Vector(p["hip"]); tw = p.get("tw", 0); cu = p.get("curl", 0)
        fw = Vector((math.cos(lean), 0, -math.sin(lean))); fw = (fw - up * fw.dot(up)).normalized(); base = Matrix((fw, up.cross(fw), up)).transposed(); H = TR(hip) @ base.to_4x4(); neck = hip + up * SPINE; W, D = {}, {}
        bow = -.050 * cu - .014 * clamp(lean, -1.2, 1.2) * 2; a, b = hip + up * .17 + fw * bow, hip + up * .33 + fw * bow   # the back is a soft curve, never a stick
        q0 = base.to_quaternion(); half = Quaternion().slerp(q0, .75)
        def along(k, A, B, q, twist=0.):   # bone k from A to B: turn q first, then swing the bone exactly onto the line
            ra, rb = s.arm_rest(k); d = q @ (rb - ra).normalized(); t = (B - A).normalized(); r = d.rotation_difference(t) @ q; st = (B - A).length / (rb - ra).length; R_ = (Quaternion(t, twist) @ r if twist else r).to_matrix().to_4x4() @ s.rest[k].to_3x3().to_4x4(); D[k] = r; W[k] = S @ TR(A) @ R_ @ Matrix.Diagonal((1 / math.sqrt(st) if st > 1 else 1, st, 1 / math.sqrt(st) if st > 1 else 1, 1)); return r
        along("pelvis", hip, a, half, -tw * .5); along("spine", a, b, q0); along("chest", b, neck, q0, tw); hq = Quaternion().slerp(q0, mix(.45, 1., ss((abs(lean) - .6) / .6))); hr = (hq.to_matrix().to_4x4() @ RZ(p.get("yaw", 0)) @ RY(p.get("nod", 0)) @ RX(p.get("tilt", 0) * .8)); nk = neck + hr.to_quaternion() @ Vector((.010, 0, .055)); along("neck", neck, nk, q0); HD = S @ TR(nk) @ hr @ TR((.006, 0, s.HR * .90)); W["HD"] = HD; along("head", nk, nk + hr.to_quaternion() @ Vector((0, 0, 1)) * 2 * HEADR, hr.to_quaternion())
        chest = Quaternion(up, tw) @ D["chest"] if tw else D["chest"]; s_legs, s_arms = [], []; AL = p.get("al", (1, 1))
        for i, sd in enumerate("LR"):
            sy = 1 - 2 * i; h = hip + half @ Vector((0, sy * HIPY, -.03)); fy = p.get("fy", (0, 0))[i]; toe = p.get("toe", (0, 0))[i]; f = Vector(p["feet"][i]); f_ = (RZ(fy) @ RY(toe)).to_3x3(); an = f + RZ(fy).to_3x3() @ Vector((.10, 0, .012)) + f_ @ Vector((-.10, 0, ANK - .012)) if toe > 0 else f + f_ @ Vector((0, 0, ANK))   # the heel lifts around the ball of the foot
            kn, e = ik(h, an, TH, SHN, Vector((1, sy * .10, .10))); r = along("leg" + sd, h, kn, half); r = along("shin" + sd, kn, e, r); W["foot" + sd] = S @ TR(e) @ RZ(fy) @ RY(toe) @ s.rest["foot" + sd].to_3x3().to_4x4(); s_legs.append((h, kn, e))
            sh = neck + chest @ Vector((0, sy * SHY, SHZ - SPINE)); t = Vector(p["hands"][i]); eb = p["el"][i] if p.get("el") else (-.7, .7, -.3); el, e = ik(sh, t, UA * AL[i], FA * AL[i], Vector((eb[0], sy * eb[1], eb[2]))); r = along("arm" + sd, sh, el, chest); r = along("fore" + sd, el, e, r); d = (e - el).normalized(); b_ = p.get("wr", (None, None))[i]; along("hand" + sd, e, e + ((d + Vector(b_)).normalized() if b_ else d) * .10, r); s_arms.append((sh, el, e))
        W["J"] = s_legs, s_arms, S, H, neck; return W
    def arm_rest(s, k):
        if not hasattr(s, "_ar"): s._ar = rest()
        return s._ar[k]
    def set(s, i, cam, tgt):
        root, p, m = s.at(i); s.i = i; s.root, s.p, s.m = root, p, m; k = root.to_scale().x; s.k = k; v = Vector(cam) - root.translation; s.cc = Vector((v.x, v.y, 0)).normalized() if abs(v.x) + abs(v.y) > 1e-6 else Vector((0, -1, 0)); s.r = Vector((-s.cc.y, s.cc.x, 0)); s.O = root.translation.copy(); s.v, s.av = [], []; s.headP = s.headP if s.headP.length else root.translation + Vector((0, 0, 1.5 * k)); s.thin(cam, tgt, getattr(s, 'lens', 35.)); W = s.bones(root, p, m); legs, arms, S, H, neck = W["J"]
        for b in s.arm.pose.bones:
            k_ = b.name; w = W[k_]
            if b.parent: pr = b.parent.name; b.matrix_basis = (W[pr] @ s.inv[pr] @ s.rest[k_]).inverted_safe() @ w
            else: b.matrix_basis = s.rest[k_].inverted() @ w
        s.uncrease(W); s.mat.node_tree.nodes["far"].outputs[0].default_value = -clamp((root.to_3x3().normalized() @ Vector((0, 1, 0))).dot(v.normalized()) * 2.6, -1, 1) if v.length else 0
        s.HD = W["HD"]; s.headP = s.HD.translation.copy(); s.neckW = S @ neck; s.CH = W["chest"] @ s.inv["chest"] @ TR((0, 0, HIPZ + .33))
        for o in s.ob.values():
            b = o.get("bone")
            if b: o.matrix_world = s.HD if b == "head" else W[b] @ s.inv[b]
        for j in (0, 1): s.legs_ = None; sd = "LR"[j]; s.hw[j] = S @ (arms[j][2] + (arms[j][2] - arms[j][1]).normalized() * .035); s.HM[j] = TR(s.hw[j]) @ (W["hand" + sd].to_quaternion()).to_matrix().to_4x4() @ Matrix.Scale(k, 4)
        s.legs = [[s.S2(S @ q) for q in L] for L in legs]
        for n, (key, at, ln, w) in enumerate(s.tails):   # the ribbon stands on edge and turns with its own curve
            T = s.TL[n]; a = clamp(i, 0, len(T) - 1); q = int(a); C = [x.lerp(y, a - q) for x, y in zip(T[q], T[min(q + 1, len(T) - 1)])]; side = (S.to_3x3().normalized() @ Vector((0, 0, 1))); V = []
            for j, c in enumerate(C): d = (C[min(j + 1, 8)] - C[max(j - 1, 0)]).normalized(); u = (side - d * side.dot(d)); u = u.normalized() if u.length > .05 else s.r; h = w * k * (.62 + .5 * j / 8) * (1 if j < 8 else .75) / 2 * 1.5; V += [*(c + u * h), *(c - u * h)]
            me = s.ob[f"tail{n}"].data; me.vertices.foreach_set("co", V); me.update()
        if s.K["face"]: s.simple(p)
        s.face(None, None, None, 0, 0, (s.HD.to_3x3() @ Vector((1, 0, 0))).normalized().dot((Vector(cam) - s.headP).normalized()), .30, 0, 0, False)
    def simple(s, p):
        R = s.HR; br, wd = p.get("brow", 0), p.get("wide", 1); bl = s.lid(s.i)
        for i, sy in enumerate((1, -1)):
            y, z = sy * .062 + .016 * p.get("lx", 0), .012 + .014 * p.get("lz", 0); x = math.sqrt(max(0, R * R - y * y - z * z)); s.ob[f"eye{i}"].matrix_world = s.HD @ TR((x, y, z)) @ RZ(math.atan2(y, x)) @ Matrix.Diagonal((1, 1, max(.12, clamp(wd, .3, 1.35) * (1 - .9 * bl)), 1)); z += .062 + .012 * max(0, br); x = math.sqrt(max(0, R * R - y * y - z * z)); s.ob[f"brow{i}"].matrix_world = s.HD @ TR((x, y, z)) @ RZ(math.atan2(y, x)) @ RX(sy * -br * .42)
    def grip(s, i): return s.HM[i]
    def both(s, i): return s.HM[i]
    def tint(s, glow=0., gcol=None, grey=0.):
        """an own glow on the outline (rage, focus) and losing colour (given up)"""
        q = (round(glow, 3), gcol, round(grey, 3))
        if s.state == q: return
        s.state = q; c = lin(s.K["col"]); g = sum(c) / 3 * .6; c = tuple(mix(a, g, grey) for a in c); e = s.ink.node_tree.nodes["E"]; a = lin("#0d0a16"); h = lin(gcol or s.K.get("aura", s.K["col"])); e.inputs[0].default_value = (*(mix(x, y, min(1, glow)) for x, y in zip(a, h)), 1); e.inputs[1].default_value = 1 + 5. * glow
        for m in (s.mat, s.headm): m.node_tree.nodes["col"].outputs[0].default_value = (*c, 1); m.node_tree.nodes["own"].outputs[0].default_value = 1 + .35 * glow
