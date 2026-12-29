"""World of "The Rain Is Erasing Your Dad".
Sets: lane (street in depth, home at the end), street (the same street from the side: shop with awning, home door), home (living room with a heater).
New here: rain that stops under the umbrella, an umbrella that always sits in the hands that hold it, and paint that washes off people and things.
Extra keys of a shot:
  um    dict(by="D", h=dict(D=(hand, metres along the stick), Y=...), k=[(second, dx, dy, height, lean x, lean y)])   measured from the person who holds it
  er    {person: dict(arm0, arm1, torso, head, mouth, gap = number or keys, one=1: only one finger is back)}   0 = whole
  pin   {person: {hand: (x, y, z)}} hand held at a point of the own body;  see also dry=(x0, x1, y0, y1) no rain there"""
import sys
from rooms import *
from rooms.kit import *
from rooms.kit import np, bmesh, cinema
from rooms.kit import move as kitmove
from rooms.out import house_, streetlamp
from rooms.looks import LOOKS as ALL
import toon25
from toon25 import Toon
KV = [None]
GHOST = "#d4e6ff"

# ------------------------------------------------------------------ paint that washes off people
def _washable():
    """the people material reads a second attribute Er = (across, down, level, kind): level .5 = colour gone, 1.5 = outline gone too; kind 0 fill, 1 ink, 2 fill that only turns pale"""
    m = toon25.shared("solid"); n, l = m.node_tree.nodes, m.node_tree.links; e = next(q for q in n if q.type == "EMISSION"); out = n["Material Output"]
    a = n.new("ShaderNodeAttribute"); a.attribute_name = "Er"; sp = n.new("ShaderNodeSeparateXYZ"); l.new(a.outputs["Vector"], sp.inputs[0])
    M = lambda op, x, y, cl=False: _math(n, l, op, x, y, cl); cb = n.new("ShaderNodeCombineXYZ"); l.new(M("MULTIPLY", sp.outputs[0], 15.), cb.inputs[0]); l.new(M("MULTIPLY", sp.outputs[1], 2.6), cb.inputs[1])
    t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.; t.inputs["Detail"].default_value = 1.; l.new(cb.outputs[0], t.inputs["Vector"]); nz = M("MULTIPLY", M("SUBTRACT", t.outputs[0], .5), .85); lv = M("ADD", sp.outputs[2], M("MULTIPLY", nz, M("MULTIPLY", M("MAXIMUM", M("MINIMUM", sp.outputs[2], .5), 0.), 2.)))
    gone, gap = M("GREATER_THAN", lv, .5), M("GREATER_THAN", lv, 1.5); ink = M("MULTIPLY", M("GREATER_THAN", a.outputs["Alpha"], .5), M("LESS_THAN", a.outputs["Alpha"], 1.5)); pale = M("GREATER_THAN", a.outputs["Alpha"], 1.5)
    edge = M("MULTIPLY", M("GREATER_THAN", lv, .45), M("SUBTRACT", 1., gone)); src = e.inputs[0].links[0].from_socket; w = n.new("ShaderNodeMix"); w.data_type = "RGBA"; I = [q for q in w.inputs if q.type == "RGBA"]; l.new(src, I[0]); I[1].default_value = (*lin("#fff2dc"), 1); l.new(M("MULTIPLY", edge, .14), w.inputs[0]); l.new([q for q in w.outputs if q.type == "RGBA"][0], e.inputs[0])
    g = n.new("ShaderNodeEmission"); g.inputs[0].default_value = (*lin(GHOST), 1); g.inputs[1].default_value = .95; pe = n.new("ShaderNodeEmission"); pe.inputs[0].default_value = (*lin("#aebcd6"), 1); tr = n.new("ShaderNodeBsdfTransparent")
    def mx(f, x, y): q = n.new("ShaderNodeMixShader"); l.new(f, q.inputs[0]); l.new(x.outputs[0], q.inputs[1]); l.new(y.outputs[0], q.inputs[2]); return q
    hole = mx(ink, mx(pale, tr, pe), mx(gap, g, tr)); l.new(mx(gone, e, hole).outputs[0], out.inputs[0])
def _math(n, l, op, x, y, cl=False):
    q = n.new("ShaderNodeMath"); q.operation = op; q.use_clamp = cl
    for i, v in enumerate((x, y)):
        if isinstance(v, (int, float)): q.inputs[i].default_value = v
        else: l.new(v, q.inputs[i])
    return q.outputs[0]
_washable()
REG = {}; O_ = {k: getattr(Toon, k) for k in ("__init__", "add", "ink", "draw_arm", "draw_torso", "draw_head", "draw_legs", "draw_collar", "face", "build", "tube", "hand")}
def _init(s, nm, look, off=0): O_["__init__"](s, nm, look, off); REG[nm] = s; s.shot = {}; s.part = ""; s.kind = 0; s.tag = []; s.az_ = [0, 0]; s.polys = []; s.own = -1; s.inhand = False; s.nf = 0; s.mc = None
def _add(s, pts, z, cols, faces=None, alpha=None, front=0):
    O_["add"](s, pts, z, cols, faces, alpha, front)
    if alpha is not None: return
    if s.kind == 0 and faces is None and len(pts) > 6 and s.part and s.part[0] in "aht": xs, ys = [q[0] for q in pts], [q[1] for q in pts]; s.polys.append((s.part[:4], pts, min(xs), max(xs), min(ys), max(ys)))
    s.tag += [(s.part, s.kind, s.own if s.kind == 1 else -1)] * len(pts)
def _ink(s, *a, **k):
    old, s.kind = s.kind, 1; s.own = len(s.polys) - 1 if k.get("outer") == .94 else -1
    try: O_["ink"](s, *a, **k)
    finally: s.kind = old
def _tube(s, *a, **k):
    """fingers get their own names (arm1f0 = first finger), so one of them can come back alone"""
    old = s.part
    if s.inhand: s.part = f"{old}f{s.nf}"; s.nf += 1
    elif old == "head" and s.grp is None: s.part = "neck"   # the neck washes off together with the shoulders, never a whole neck over half a body
    try: return O_["tube"](s, *a, **k)
    finally: s.part = old
def _hand(s, i, z):
    s.inhand, s.nf = True, 0
    try: O_["hand"](s, i, z)
    finally: s.inhand = False
def inside(p, x, y):
    r = False; (x0, y0) = p[-1]
    for x1, y1 in p:
        if (y1 > y) != (y0 > y) and x < (x0 - x1) * (y - y1) / (y0 - y1) + x1: r = not r
        x0, y0 = x1, y1
    return r
def _inpart(name, key):
    def f(s, *a):
        old, s.part = s.part, name if name else f"arm{a[0]}"
        try: O_[key](s, *a)
        finally: s.part = old
        if not name: s.az_[a[0]] = s.az
    return f
def _legs(s):
    """shot key under=("D",): the legs of this person stay behind the coat (kneeling), so no cut off trouser top shows in front of it"""
    old, s.part = s.part, "legs"; keep = s.legs
    if s.nm in (s.shot.get("under") or ()): hz = (s.Hp[2] + s.Np[2]) / 2 - .05; s.legs = [(a, (*b[:2], min(b[2], hz)), (*e[:2], min(e[2], hz))) for a, b, e in s.legs]
    try: O_["draw_legs"](s)
    finally: s.part = old; s.legs = keep
def _face(s, *a):
    old, s.part = s.part, "face"; Q, SP, sT = a[1], a[2], a[4]; mx, my, _ = SP(0, -.56, .985); s.mc = Q(mx - sT * .012, my)
    try: O_["face"](s, *a)
    finally: s.part = old
def level(s, n, d=0.):
    v = s.er.get(n, d); return KV[0](v, s.tt) if isinstance(v, list) else v
def side_axis(s):
    """+1 when his right side is on the left of the picture; in a side view the back goes first"""
    q = (s.arms[0][0][0] - s.arms[1][0][0]) + s.fx * .30; return 1 if q >= 0 else -1
def alongarm(s, i, x, y):
    """0 at the finger tips, 1 at the shoulder"""
    a, b, e = s.arms[i]; d = math.atan2(e[1] - b[1], e[0] - b[0]); tip = (e[0] + math.cos(d) * .18, e[1] + math.sin(d) * .18); P = [tip, e, b, a]; best = (9, 0); S0 = 0
    for p, q in zip(P, P[1:]):
        vx, vy = q[0] - p[0], q[1] - p[1]; L_ = math.hypot(vx, vy) or 1e-4; u = clamp(((x - p[0]) * vx + (y - p[1]) * vy) / L_ ** 2); dd = math.hypot(x - p[0] - vx * u, y - p[1] - vy * u)
        if dd < best[0]: best = (dd, S0 + u * L_)
        S0 += L_
    return best[1] / S0
def _build(s, warp=None):
    O_["build"](s, warp); me = s.o.data
    if len(s.tag) != len(s.v): return
    E = []; sg = side_axis(s); lv = {k: level(s, k) for k in ("arm0", "arm1", "torso", "head", "mouth", "gap", "hid")}; one = s.er.get("one"); hx = s.hc[0]; tx = (s.Hp[0] + s.Np[0]) / 2; fl = s.tt * .55; mc = s.mc or (0, -9)
    ax = s.arms[1]; dr = math.atan2(ax[2][1] - ax[1][1], ax[2][0] - ax[1][0])
    for (x, y, z), (part, kind, own) in zip(s.v, s.tag):
        L = 0.
        if part[:3] == "arm" and lv[part[:4]] > 0:
            i = int(part[3]); q = alongarm(s, i, x, y); L = .5 + (lv[part[:4]] - q) * 4.
            if i == 1:
                L = min(L, 1.02) + (lv["gap"] * .75 if L > .5 else 0)
                if one and part == "arm1f0": f = (x - ax[2][0]) * math.cos(dr) + (y - ax[2][1]) * math.sin(dr); L = min(.75 + ((.175 - f) / .11 - level(s, "one") * 1.6) * 3, L)   # the first finger comes back from its tip
            else: L = min(L, 1.02)
        elif part in ("torso", "neck") and lv["torso"] > 0: L = .5 + (lv["torso"] - (.5 + sg * (x - tx) / .44)) * 3.2
        elif part in ("head", "face") and lv["head"] > 0: L = .5 + (lv["head"] - (.5 + sg * (x - hx) / .76)) * 3.6
        if part in ("head", "face") and lv["mouth"] > 0:
            d = math.hypot((x - mc[0]) / .145, (y - mc[1]) / .080); q = .5 + (lv["mouth"] * 1.35 - d) * 1.1   # only the mouth itself, never the nose or the eyes
            if part == "face" and d < 1. and y < mc[1] + .050 and q > L: L = min(q, 1.02); kind = 1 if kind == 1 else 2
        mate = "tors" if part[:4] == "arm1" and lv["torso"] > max(0, .5 + sg * (x - tx) / .44) else "arm1" if part == "torso" and lv["arm1"] > .9 else None   # where washed arm and washed coat overlap they share one outer line
        if kind == 1 and L > .5 and part != "face" and any(j != own and (pp == part[:4] or pp == mate) and x0 < x < x1 and y0 < y < y1 and inside(P, x, y) for j, (pp, P, x0, x1, y0, y1) in enumerate(s.polys)): L = 2.6   # a washed body keeps one clean outer line, not every line inside it
        elif kind == 1 and part in ("torso", "head", "neck"): L = 2.6 if part == "head" and L > .5 and lv["hid"] > .5 else min(L, 1.02)   # hid: somebody's face is in front of the washed part, no line may run across it
        E += [x, y + fl, L, kind]   # not clamped: the level must stay a straight slope across big faces, or holes open in the middle of the skin
    at = me.color_attributes.get("Er") or me.color_attributes.new("Er", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", E); me.update()
def drips(s):
    """drops of his own colours that fall from the washed parts to the ground"""
    J = []; K = s.K
    for i in (0, 1):
        v = level(s, f"arm{i}")
        if v > .05: J += [(i, j, v) for j in range(10 if v > .4 else 3)]
    a1 = level(s, "torso"); J += [(2, j, a1) for j in range(6)] if a1 > .04 else []
    if s.er.get("nodrip"): return
    for i, j, v in J:
        h = (j * .618 + i * .31) % 1; T = .62 + .3 * h; c = (s.tt / T + h * 3.7 + 5) % 1; r = .0085 + .008 * ((j * .37) % 1)
        if i < 2: a, b, e = s.arms[i]; q = clamp(v, 0, 1) * ((j * .43 + .13) % 1); p = lerp3(e, b, q / .5) if q < .5 else lerp3(b, a, (q - .5) / .5); col = K["skin"] if q < .16 else K["top"]; z = s.az_[i] + .02
        else: sg = side_axis(s); p = ((s.Hp[0] + s.Np[0]) / 2 - sg * (.20 - v * .36 * ((j * .43) % 1)), s.Hp[1] + .05 + .3 * ((j * .29) % 1)); col = (K["top"], K["top"], K["trim"])[j % 3]; z = s.tz + .05
        floor = s.er.get("floor", 0.) - s.O.z / s.k; hang = clamp(c / .35); f = max(0, c - .35) / .65; y = p[1] - .03 - .05 * hang - f * f * (p[1] - floor + .1)
        if y < floor + .02: continue
        ln = .035 + .10 * min(f * 2, 1); w = r * (hang if f == 0 else 1); s.part = ""; pts = [(p[0], y + ln), (p[0] - w * .7, y + ln * .35), (p[0] - w, y), (p[0] - w * .6, y - w), (p[0] + w * .6, y - w), (p[0] + w, y), (p[0] + w * .7, y + ln * .35)]
        s.add(pts, z, s.col(col, 1.12))
def lerp3(a, b, t): t = clamp(t); return tuple(mix(x, y, t) for x, y in zip(a, b))
def _set(s, i, cam, tgt):
    fr = sys._getframe(1); KV[0] = fr.f_globals["kv"]; s.shot = sh = fr.f_locals["s"]; s.tt = i / 30; s.er = (sh.get("er") or {}).get(s.nm, {}); s.tag = []; s.polys = []; s.mc = None; s.start(i, cam, tgt); s.p = p = dict(s.p); p["hands"] = [tuple(h) for h in p["hands"]]
    for k, v in ((sh.get("pin") or {}).get(s.nm) or {}).items(): p["hands"][k] = tuple(KV[0](v, s.tt) if isinstance(v, list) else v)
    sw = (sh.get("swing") or {}).get(s.nm)   # the washed arm hangs out to the side and swings a little: (hand, reach to the side, height, how much, how fast)
    if sw: k, y, z, a, w = sw; a = KV[0](a, s.tt) if isinstance(a, list) else a; q = math.sin(s.tt * w); p["hands"][k] = (.10 + a * q, (1 - 2 * k) * (y + .3 * a * q), z + .4 * a * abs(q)); p["el"] = [(-.3, 1., -.2) if j == k else e for j, e in enumerate(p.get("el") or [(-.7, .7, -.3)] * 2)]
    u = sh.get("um")
    if u and s.nm in u["h"]:
        G, M = umbrella(sh, i); k, al = u["h"][s.nm][:2]; w = KV[0](u["h"][s.nm][2], s.tt) if len(u["h"][s.nm]) > 2 else 1; q = s.root.inverted() @ (M @ Vector((0, 0, al))); p["hands"][k] = tuple(mix(a, b, w) for a, b in zip(p["hands"][k], q))
        p["el"] = [(-.30, .12, -1.) if j == k else e for j, e in enumerate(p.get("el") or [(-.7, .7, -.3)] * 2)]   # the elbow hangs down, so the sleeve does not cover the face beside it
        if w > .5: p["hp"] = tuple("fist" if j == k else h for j, h in enumerate(p.get("hp") or ("relax", "relax")))
    s.joints(); s.draw(); s.er and drips(s); s.contact(); s.build()
for k_, f_ in dict(__init__=_init, add=_add, ink=_ink, tube=_tube, hand=_hand, draw_arm=_inpart(None, "draw_arm"), draw_torso=_inpart("torso", "draw_torso"), draw_collar=_inpart("torso", "draw_collar"), draw_head=_inpart("head", "draw_head"), draw_legs=_legs, face=_face, build=_build, set=_set).items(): setattr(Toon, k_, f_)

# ------------------------------------------------------------------ the umbrella
UR, UD, UH = .95, .34, 1.20   # radius, depth of the dome, height of its edge ring above the hand is UH - UD
def dome(r): return UH - UD * (1 - math.cos(clamp(r / UR, 0, 1.1) * 1.2)) / (1 - math.cos(1.2))
def umbrella(sh, i):
    """grip point and matrix (origin = the holding hand, z = along the stick)"""
    u = sh["um"]; t = i / 30; dx, dy, h, tx, ty = KV[0](u["k"], t) if isinstance(u["k"], list) else u["k"]; root = REG[u["by"]].at(i)[0].translation if u["by"] else Vector(); run = (sh.get("run") or {}).get(u["by"]); bob = .022 * math.sin(t * 15) if run else .007 * math.sin(t * 2.6); sw = .025 * math.sin(t * 2.1 + 1) + (.03 * math.sin(t * 7.5) if run else 0)
    G = root + Vector((dx, dy, h + bob)); d = Vector((math.sin(tx + sw), math.sin(ty + sw * .4), math.cos(tx) * math.cos(ty))).normalized(); return G, TR(G) @ Vector((0, 0, 1)).rotation_difference(d).to_matrix().to_4x4() @ Matrix.Rotation(PI * u.get("flip", 0), 4, "Z")   # flip 1: the crook points the other way, .5: away from the camera
def _dome(k, z0, mat, hull, scal=.045):
    bm = bmesh.new(); N, R_ = 64, 9; V = [[bm.verts.new((0, 0, dome(0) + z0))]]
    for j in range(1, R_ + 1):
        ring = []
        for i in range(N): a = 2 * PI * i / N; r = UR * k * j / R_; w = abs(math.sin(4 * a)) * (j / R_) ** 3; r2 = r * (1 - .05 * w); ring.append(bm.verts.new((r2 * math.cos(a), r2 * math.sin(a), dome(r) + z0 + scal * w)))
        V.append(ring)
    [bm.faces.new((V[0][0], V[1][i], V[1][(i + 1) % N])) for i in range(N)]; [bm.faces.new((V[j][i], V[j + 1][i], V[j + 1][(i + 1) % N], V[j][(i + 1) % N])) for j in range(1, R_) for i in range(N)]; return obj("dome", bm, mat, hull)
def make_umbrella():
    o = [_dome(1., 0, tn("#e2352f", .62), .016), _dome(.985, -.022, tn("#a81f2c", .72), 0)]
    for i in range(8):
        a = 2 * PI * i / 8; P_ = [Vector((math.cos(a) * r, math.sin(a) * r, dome(r) - .034)) for r in np.linspace(.03, UR * .97, 6)]; o += [rod(p, q, .0065, "#4a1420", 0) for p, q in zip(P_, P_[1:])]; o.append(rod(Vector((0, 0, UH - .42)), P_[3], .0055, "#5a6078", 0)); o.append(at(ball("tip", .018, tn("#f4e6c4"), .006, sub=2), *(P_[-1] * 1.02)))
    o += [rod((0, 0, -.16), (0, 0, UH), .0135, "#c9cfdc", .007), rod((0, 0, UH - .02), (0, 0, UH + .12), .014, "#f4e6c4", .007)]; hk = [Vector((.055 - .055 * math.cos(a), 0, -.20 - .055 * math.sin(a))) for a in np.linspace(0, PI, 7)]; o += [rod(p, q, .021, "#8a5230", .008) for p, q in zip([Vector((0, 0, -.10))] + hk, hk)]
    bpy.context.view_layer.update(); return [(q, q.matrix_world.copy()) for q in o]
UMB = make_umbrella()

# ------------------------------------------------------------------ rain
NR, NS, NB = 1250, 190, 46; RG = np.random.default_rng(5); X0, Y0, Z0, B0, W0 = RG.random((5, NR)); SX, SY, SP = RG.random((3, NS)); BA, BP = RG.random((2, NB)); NQ = NR + 2 * NS + NB
def _rainmesh():
    me = bpy.data.meshes.new("rain"); me.from_pydata([(0, 0, 0)] * (4 * NQ), [], [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(NQ)]); me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); me.materials.append(toon25.shared("alpha")); o = bpy.data.objects.new("rain", me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; return o
RAIN = _rainmesh(); SL = np.array([-.10, .02, 0.])
def under(P, M):
    if M is None: return np.zeros(len(P), bool)
    Mi = np.array(M.inverted()); Q = P @ Mi[:3, :3].T + Mi[:3, 3]; r = np.hypot(Q[:, 0], Q[:, 1]); top = UH - UD * (1 - np.cos(np.clip(r / UR, 0, 1) * 1.2)) / (1 - math.cos(1.2)); return (r < UR * .99) & (Q[:, 2] < top)
def rainstep(s, tr, pos, tg, M):
    f = np.array([tg.x - pos.x, tg.y - pos.y]); f /= max(np.hypot(*f), 1e-6); c = np.array([pos.x, pos.y]) + f * 4.4; W = 4.7; t = tr + s["ph"] * .37 + 20; v = 8.6 * (.9 + .25 * W0); H = 6.4; r = np.array([-f[1], f[0], 0.]) * -1; P = np.zeros((NQ, 4, 3)); A = np.zeros((NQ, 4))
    z = (Z0 * H - v * t) % H; x = c[0] + ((X0 * 2 * W - c[0]) % (2 * W)) - W; y = c[1] + ((Y0 * 2 * W - c[1]) % (2 * W)) - W; h = np.stack([x, y, z], 1); h[:, :2] += SL[:2] * z[:, None]; L_ = (.26 + .22 * B0)[:, None]; tl = h + np.array([SL[0], SL[1], 1.]) * L_; cp = np.array(pos); d = np.linalg.norm(h - cp, axis=1); w = (.0022 + .00115 * np.clip(d, 0, 9))[:, None] * r; P[:NR] = np.stack([h - w, h + w, tl + w * .3, tl - w * .3], 1)
    a = .50 * np.clip((d - .75) / .9, 0, 1) * (.55 + .45 * B0) * np.clip((11 - d) / 5, .25, 1); a[under(h, M) | under(tl, M)] = 0
    for bx in ([s["dry"]] if s.get("dry") else []): a[(h[:, 0] > bx[0]) & (h[:, 0] < bx[1]) & (h[:, 1] > bx[2]) & (h[:, 1] < bx[3])] *= (1 - KV[0](bx[4], tr)) if len(bx) > 4 else 0
    A[:NR] = np.stack([a, a, a * .1, a * .1], 1)
    q = t / .34 + SP; n = np.floor(q); u = q - n; hx, hy = (SX + n * .618) % 1, (SY + n * .4142) % 1; g = np.stack([c[0] - 3.2 + 6.4 * hx, c[1] - 3.6 + 6.0 * hy, np.full(NS, s.get("gz", .012))], 1); ok = ~under(g + np.array([0, 0, .02]), M); e = .02 + .065 * u; dn = np.linalg.norm(g - cp, axis=1)
    for j, sg in enumerate((-1, 1)): k = NR + j * NS; b = g + r * (sg * .012); tp = g + r * (sg * e * .62)[:, None] + np.stack([0 * u, 0 * u, e * np.sin(PI * np.clip(u * 1.1, 0, 1)) * .95], 1); w = (.003 + .0013 * dn)[:, None] * r; P[k:k + NS] = np.stack([b - w, b + w, tp + w * .4, tp - w * .4], 1); aa = .55 * (1 - u) * ok * np.clip((dn - .8) / .8, 0, 1); A[k:k + NS] = np.stack([aa * .4, aa * .4, aa, aa], 1)
    if M is not None:
        R_ = np.array(M.to_3x3()); T_ = np.array(M.translation); u = (t * (.75 + .3 * BP) + BP * 7) % 1; an = 2 * PI * (np.floor(BA * 8) / 8) + (BA * 8 % 1 - .5) * .5 * (1 - np.clip(u / .55, 0, 1)); rr = UR * np.clip(u / .55, .12, 1.02); zz = UH - UD * (1 - np.cos(rr / UR * 1.2)) / (1 - math.cos(1.2)) + .02; b = np.stack([rr * np.cos(an), rr * np.sin(an), zz], 1) @ R_.T + T_; fl = np.clip(u - .55, 0, 1) * 1.1; b[:, 2] -= 4.9 * fl * fl * 1.9; ln = (.012 + .10 * np.clip(fl * 3, 0, 1))[:, None] * np.array([0, 0, 1.]); w = .0085 * r; k = NR + 2 * NS; P[k:] = np.stack([b - w, b + w, b + w * .3 + ln, b - w * .3 + ln], 1); aa = .85 * (b[:, 2] > .02) * np.clip((np.linalg.norm(b - cp, axis=1) - 1.9) / .7, 0, 1) * (0 if s.get("nobead") else 1); A[k:] = np.stack([aa, aa, aa * .5, aa * .5], 1)
    me = RAIN.data; me.vertices.foreach_set("co", P.ravel()); C = np.empty((NQ * 4, 4)); C[:, :3] = np.array(lin("#cfe0ff")); C[:, 3] = A.ravel(); me.color_attributes["Col"].data.foreach_set("color", C.ravel()); me.update()

# ------------------------------------------------------------------ colour on the wet ground
NP = 30; PN = 14
def _pool():
    F = []; [F.extend([(b, b + 1 + j, b + 1 + (j + 1) % PN) for j in range(PN)] + [(b + 1 + j, b + 1 + PN + j, b + 1 + PN + (j + 1) % PN, b + 1 + (j + 1) % PN) for j in range(PN)]) for b in (q * (1 + 2 * PN) for q in range(NP))]; me = bpy.data.meshes.new("pool"); me.from_pydata([(0, 0, -5)] * (NP * (1 + 2 * PN)), [], F); me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); me.materials.append(toon25.shared("alpha")); o = bpy.data.objects.new("pool", me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; return o
POOL = _pool()
def poolstep(s, tr):
    V, C = [], []; D = REG.get("D"); er = (s.get("er") or {}).get("D", {}); on = "D" in s["act"] and er and not er.get("nodrip")
    for j in range(NP):
        t0 = (j - 12) * .16; age = tr - t0; ok = on and age > 0; r = 0; c = (0, 0, -5); col = lin("#ffffff")
        if ok:
            root = D.at(max(t0, 0) * 30)[0]; q = root @ Vector((.05 + .14 * math.sin(j * 2.4), -.30 + .10 * math.cos(j * 1.7), 0)); sp = (D.at(len(D.F) - 1)[0].translation - D.at(0)[0].translation) / max(len(D.F) / 30, .1)
            if t0 < 0: q = q + sp * t0
            c = (q.x, q.y, s.get("gz", .012) + .004 + j * .0004); r = (.07 + .07 * ((j * .37) % 1)) * ss(age / .5) * (1 + min(age, 2) * .35); col = lin((D.K["top"], D.K["top"], D.K["skin"], D.K["trim"])[j % 4])
        V.append(c); C.append((*col, .62)); [(V.append((c[0] + r * w * 1.25 * math.cos(2 * PI * i / PN), c[1] + r * w * .8 * math.sin(2 * PI * i / PN), c[2])), C.append((*col, al))) for w, al in ((.62, .55), (1, 0)) for i in range(PN)]
    me = POOL.data; me.vertices.foreach_set("co", [q for v in V for q in v]); me.color_attributes["Col"].data.foreach_set("color", [q for v in C for q in v]); me.update()

# ------------------------------------------------------------------ things that wash away: colour first, the outline a little later
WASH = {}
def washed(name, h, o, d, k=.55, line=False, base=None):
    """material that disappears where dot(position - o, d) < value; line=True: ink that turns pale instead and goes last"""
    key = (name, h, line)
    if key in WASH.setdefault("_m", {}): return WASH["_m"][key]
    m, n, l = L._mat("ws" + name + h + str(line)); out = n["Material Output"]; M = lambda op, x, y: _math(n, l, op, x, y); g = n.new("ShaderNodeNewGeometry"); v = [n.new("ShaderNodeValue") for _ in "ab"]; WASH.setdefault(name, []).append([q.outputs[0] for q in v]); su = n.new("ShaderNodeVectorMath"); su.operation = "SUBTRACT"; su.inputs[1].default_value = o; l.new(g.outputs["Position"], su.inputs[0]); dt = n.new("ShaderNodeVectorMath"); dt.operation = "DOT_PRODUCT"; dt.inputs[1].default_value = d; l.new(su.outputs[0], dt.inputs[0])
    mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (7, 7, .9); l.new(g.outputs["Position"], mp.inputs[0]); t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.; t.inputs["Detail"].default_value = 2; l.new(mp.outputs[0], t.inputs["Vector"]); F = M("ADD", dt.outputs["Value"], M("MULTIPLY", M("SUBTRACT", t.outputs[0], .5), k)); a, b = [M("LESS_THAN", F, q.outputs[0]) for q in v]; tr = n.new("ShaderNodeBsdfTransparent")
    def mx(f, x, y): q = n.new("ShaderNodeMixShader"); l.new(f, q.inputs[0]); l.new(x.outputs[0], q.inputs[1]); l.new(y.outputs[0], q.inputs[2]); return q
    B = n["Principled BSDF"]
    if line: n.remove(B); e0, e1 = [n.new("ShaderNodeEmission") for _ in "ab"]; e0.inputs[0].default_value = (*lin("#120d1c"), 1); e1.inputs[0].default_value = (*lin(GHOST), 1); l.new(mx(b, mx(a, e0, e1), tr).outputs[0], out.inputs[0])
    else: B.inputs["Base Color"].default_value = (*lin(h), 1); B.inputs["Roughness"].default_value = .30 if base is None else base; l.new(mx(a, B, tr).outputs[0], out.inputs[0])
    WASH["_m"][key] = m; return m
def washpart(name):
    def f(v):
        for a, b in WASH.get(name, []): a.default_value = -9 if v <= 0 else mix(-.25, 1.5, clamp(v)); b.default_value = -9 if v <= 1 else mix(-.25, 1.5, clamp(v - 1))
    return f
def washcar(x, y, name="car", c="#3f8f9a"):
    """parked car, nose toward the camera. Part 0..1: the colour goes, 1..2: the outline goes"""
    o, d = (x, y - 1.0, 1.35), (0, .16, -.62); BD, GL, TY, LN = washed(name, c, o, d, base=.22), washed(name, "#1c2a44", o, d, base=.08), washed(name, "#17151e", o, d, base=.7), washed(name, "l", o, d, line=True); RM = washed(name, "#b8bccc", o, d)
    P_ = [(-1.9, .34), (-1.92, .70), (-1.35, .84), (-.80, 1.34), (.62, 1.36), (1.15, .92), (1.88, .80), (1.9, .34)]; W_ = lambda q, p: Vector((x + q, y + p[0], p[1])); bm = bmesh.new(); A = [[bm.verts.new(W_(q * (.62 if 1 < p[1] else .74), p)) for p in P_] for q in (-1, 1)]; n = len(P_); bm.faces.new(A[0]); bm.faces.new(A[1]); [bm.faces.new((A[0][i], A[0][(i + 1) % n], A[1][(i + 1) % n], A[1][i])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); obj("carb", bm, BD, 0, False)
    E = lambda q, p: W_(q * (.62 if 1 < p[1] else .74), p); [rod(E(q, P_[i]), E(q, P_[(i + 1) % n]), .018, LN, 0) for q in (-1, 1) for i in range(n)]; [rod(E(-1, p), E(1, p), .018, LN, 0) for p in P_]
    def pane(C, m=GL):
        bm = bmesh.new(); bm.faces.new([bm.verts.new(q) for q in C]); obj("pane", bm, m, 0, False); [rod(a, b, .012, LN, 0) for a, b in zip(C, C[1:] + C[:1])]
    pane([Vector((x - .60, y - 1.27, .93)), Vector((x + .60, y - 1.27, .93)), Vector((x + .50, y - .88, 1.28)), Vector((x - .50, y - .88, 1.28))])
    for q in (-1, 1): pane([Vector((x + q * .735, y - 1.0, .92)), Vector((x + q * .735, y + .9, .94)), Vector((x + q * .64, y + .5, 1.27)), Vector((x + q * .64, y - .72, 1.26))]); [(rot(at(cyl(.33, .2, TY, 0), x + q * .70, y + g * 1.18, .33), 0, PI / 2), rot(at(cyl(.18, .22, RM, 0), x + q * .70, y + g * 1.18, .33), 0, PI / 2)) for g in (-1, 1)]
    [[rod(Vector((x + q * .81, y + g * 1.18 + .33 * math.cos(a), .33 + .33 * math.sin(a))), Vector((x + q * .81, y + g * 1.18 + .33 * math.cos(a + .45), .33 + .33 * math.sin(a + .45))), .016, LN, 0) for a in np.arange(0, 6.2, .45)] for q in (-1, 1) for g in (-1, 1)]
    HL = washed(name, "#fff0c0", o, d); [rot(at(cyl(.12, .06, HL, 0), x + q * .50, y - 1.93, .60), PI / 2) for q in (-1, 1)]; [[rod(Vector((x + q * .5 + .125 * math.cos(a), y - 1.965, .60 + .125 * math.sin(a))), Vector((x + q * .5 + .125 * math.cos(a + .6), y - 1.965, .60 + .125 * math.sin(a + .6))), .012, LN, 0) for a in np.arange(0, 6.2, .6)] for q in (-1, 1)]; S((.70, .04, .12), (x, y - 1.92, .52), TY, hull=0); part(name, [], washpart(name))
def ribbon(name, P, w, cols, z=.006):
    """colour that runs along a path into the drain. Part 0..1: it comes, 1..2: it has run away"""
    obs = []
    for i, c in enumerate(cols):
        off = (i - (len(cols) - 1) / 2) * w; bm = bmesh.new(); Q = toon25.spline([(a, b) for a, b in P], False, 8); N = toon25.normals(Q, False); row = [[bm.verts.new((a + nx * (off + g * w * .52 * (1 + .35 * math.sin(k * .8 + i))) * (1 - .55 * k / len(Q)), b + ny * (off + g * w * .52 * (1 + .35 * math.sin(k * .8 + i))) * (1 - .55 * k / len(Q)), z + i * .001)) for g in (-1, 1)] for k, ((a, b), (nx, ny)) in enumerate(zip(Q, N))]; [bm.faces.new((p[0], p[1], q[1], q[0])) for p, q in zip(row, row[1:])]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = obj("rib", bm, shiny(c, .12, .05, spec=.8), 0, False); o["n"] = len(o.data.polygons); obs.append((o, [tuple(v.co) for v in o.data.vertices]))
    def f(v):
        for o, V in obs: n = len(V) // 2; a, b = clamp(v) * (n - 1), clamp(v - 1) * (n - 1); K_ = [min(max(k // 2, b), a) for k in range(len(V))]; at_ = lambda k, q: [V[2 * int(q) + k % 2][m] * (1 - q % 1) + V[min(2 * int(q) + 2 + k % 2, len(V) - 2 + k % 2)][m] * (q % 1) for m in range(3)]; o.data.vertices.foreach_set("co", [c for k, q in enumerate(K_) for c in at_(k, q)]); o.data.update(); o.hide_render = v <= 0 or v >= 2
    part(name, [o for o, _ in obs], f)

# ------------------------------------------------------------------ the street in depth
HC = ["#7a5a6a", "#a87858", "#5a6a80", "#9a5a4a", "#6a7a68", "#84608a", "#5a7880"]
def sidehouse(sd, y, w, h, c, i):
    X = sd * 3.3; S((.7, w - .04, h), (X + sd * .35, y, h / 2), c, hull=.016); S((1.0, w + .06, .16), (X + sd * .25, y, h + .06), "#4a3048", hull=.016); S((.9, w + .06, .10), (X + sd * .60, y, h + .42), ("#4a3048", "#3a3450", "#5a3440")[i % 3], hull=.014, rot=(0, -sd * .75, 0))
    dy = y - w * .28; S((.08, .80, 1.95), (X - sd * .02, dy, .98), wood(("#a84838", "#3a6a7a", "#5a7a4a")[i % 3]), hull=.014); S((.05, .62, .26), (X - sd * .05, dy, 1.72), G("#ffd898", 1.25), hull=0); S((.34, 1.05, .12), (X - sd * .18, dy, .10), "#8a8490", hull=.012); q = at(ball("dl", .075, G("#ffd890", 1.6), .008, sub=2), X - sd * .16, dy, 2.22); q.visible_shadow = False; air(cinema.disc((X - sd * .20, dy - .1, 2.22), .42, "#ffc878", .42))
    for z in (1.42, 2.86):
        for yy in ((y + w * .20,) if z < 2 else (y - w * .22, y + w * .22)): S((.07, .82, .98), (X - sd * .02, yy, z), "#e8dcc8", hull=.012); S((.04, .70, .86), (X - sd * .06, yy, z), G("#ffcf80", .9) if rnd.random() < .5 else shiny("#26304e", .1, .02, spec=1.), hull=0); S((.03, .04, .86), (X - sd * .085, yy, z), "#e8dcc8", hull=0); S((.03, .7, .04), (X - sd * .085, yy, z), "#e8dcc8", hull=0)
def puddle(x, y, a, b): return poly([(x + a * math.cos(t) * (1 + .16 * math.sin(3 * t + x)), y + b * math.sin(t) * (1 + .16 * math.cos(2 * t + y))) for t in np.linspace(0, 2 * PI, 26)[:-1]], "#2a3050", -.004, .004, shiny("#27304e", .035, .05, spec=1.))
def lane(name="lane"):
    with Room(name):
        S((3.9, 44, .1), (0, 14, -.05), shiny("#2e3142", .17, .18, scale=1.1, spec=.75), hull=0); [S((.10, 1.1, .004), (.0, y, .003), "#a8a490", hull=0) for y in np.arange(-6, 30, 2.6)]
        for sd in (-1, 1):
            S((1.4, 44, .16), (sd * 2.62, 14, .02), concrete("#666480", .42), hull=.012); S((.14, 44, .20), (sd * 1.95, 14, .02), "#8a8698", hull=.010); [S((1.38, .02, .006), (sd * 2.62, y, .102), "#4a4658", hull=0) for y in np.arange(-6, 30, 1.2)]
            for i in range(10): sidehouse(sd, -5.2 + i * 3.7, 3.7, (3.7, 4.1, 3.9)[(i + (sd > 0)) % 3], HC[(i * 2 + (sd > 0)) % 7], i + (sd > 0))
        [puddle(*p) for p in ((-.7, .4, .55, .24), (.9, 2.6, .6, .3), (-.5, 5.2, .7, .3), (.7, 8.2, .6, .3), (-.9, 11.5, .7, .35), (1.0, -1.2, .5, .22))]
        streetlamp(-2.15, 4.6, "lamp", h=3.5, e=700); streetlamp(2.15, .9, "lamp2", h=3.5, e=700, side=-1); streetlamp(2.15, 10.6, "lamp3", h=3.5, e=600, side=-1); streetlamp(-2.15, 16.5, "lamp4", h=3.5, e=500)
        streetlamp(2.15, 21.5, "lamp5", h=3.5, e=500, side=-1); washcar(-1.05, 11.6); ribbon("flow", [(-.80, 9.75), (-.66, 9.25), (-.46, 8.75), (-.26, 8.22)], .11, ("#3f8f9a", "#66b4b8", "#2f6f80")); x, y = -.20, 8.12; S((.56, .40, .02), (x, y, .004), "#14131c", hull=.012); [S((.035, .36, .03), (x - .22 + .088 * i, y, .012), metal("#5a6078", .4), hull=.004) for i in range(6)]
        y = 31.; gw = S((1.34, .05, 1.34), (-.62, y - .09, 1.72), G("#ff9a3c", 1.7), hull=0); hm = [S((8, .7, 5.2), (0, y + .35, 2.6), "#6a4a4a", hull=.016), S((8.4, 1.1, .2), (0, y + .2, 5.2), "#4a3048", hull=.016), S((1.5, .08, 1.5), (-.62, y - .04, 1.72), "#f0e0c8", hull=.02), S((.05, .06, 1.34), (-.62, y - .13, 1.72), "#f0e0c8", hull=0), S((1.34, .06, .05), (-.62, y - .13, 1.72), "#f0e0c8", hull=0), S((1.0, .08, 2.2), (.95, y - .04, 1.1), wood("#c8503a"), hull=.016), S((1.3, .6, .14), (.95, y - .3, .07), "#8a8490", hull=.012)]
        hl = lamp("home", "SPOT", (-.62, y - .3, 1.9), 1500, "#ff9440", [gw], size=.8, spot=120, blend_=.9, tgt=(-.4, y - 9, .0), on="#ff9a3c", k=1.7, off="#241c34"); hl.data.specular_factor = .04; dg = cinema.disc((-.62, y - .4, 1.75), 3.2, "#ff9440", .8); part("noglow", [dg], lambda v: hide(dg, v > .5)); air(*[cinema.haze(q, "#6a74bc", a, (-6, 6), (0, 6)) for q, a in ((7.5, .10), (13.7, .07), (16.5, .10), (19, .10), (22, .12), (25, .12), (28, .12))])
# ------------------------------------------------------------------ the same street from the side: a shop with an awning on the left, home on the right
AX = -7.6; HX = 9.6
def street2(name="street"):
    with Room(name):
        S((34, 4.6, .1), (1, -2.0, -.10), shiny("#2e3142", .16, .18, scale=1.1, spec=.75), hull=0); S((34, 2.5, .16), (1, 1.5, -.08), concrete("#666480", .38), hull=.012); [S((.02, 2.46, .006), (x, 1.5, .002), "#4a4658", hull=0) for x in np.arange(-15, 17, 1.1)]; S((34, .16, .20), (1, .22, -.08), "#8a8698", hull=.010)
        for i, (x, w) in enumerate(((-11.4, 3.7), (-3.7, 3.7), (0.1, 3.7), (3.9, 3.7), (13.6, 3.7))): house_(x, 2.75, w, (3.4, 3.8, 3.6)[i % 3], HC[i], ("#4a3048", "#3a3450", "#5a3440")[i % 3], on=.7)
        house_(AX, 2.75, 3.7, 3.9, "#7a5a6a", "#3a3450", floors=2, door_=False, on=.5); S((3.0, .14, 2.05), (AX, 2.70, 1.06), wood("#3a4a5a"), hull=.016); S((1.75, .06, 1.35), (AX - .42, 2.62, 1.22), G("#ffd08a", .85), hull=.012); [S((.035, .05, 1.35), (AX - .42 + g * .44, 2.58, 1.22), "#3a4a5a", hull=0) for g in (-1, 0, 1)]; S((.80, .06, 1.85), (AX + .98, 2.61, .96), wood("#a84838"), hull=.012); [at(ball("cake", .12, tn(c), .010, scale=(1, .7, .8)), AX - 1.1 + i * .32, 2.52, .68) for i, c in enumerate(("#e0a050", "#c86a4a", "#f0d090", "#d08a50", "#e8b870"))]
        o, d = (AX, 2.66, 2.9), (0, -.42, -.30); ln = washed("awn", "l", o, d, line=True); A0, B0_ = (2.66, 3.35), (.98, 2.96); xs = np.linspace(AX - 1.7, AX + 1.7, 9)
        for i in range(8):
            m = washed("awn", ("#f4ead8", "#3f9a86")[i % 2], o, d, base=.6); bm = bmesh.new(); V = [bm.verts.new(p) for p in ((xs[i], *A0), (xs[i + 1], *A0), (xs[i + 1], *B0_), (xs[i], *B0_), (xs[i + 1], B0_[0], 2.76), ((xs[i] + xs[i + 1]) / 2, B0_[0], 2.70), (xs[i], B0_[0], 2.76))]; bm.faces.new((V[0], V[1], V[2], V[3])); bm.faces.new((V[3], V[2], V[4], V[5], V[6])); obj("awn", bm, m, 0, False)
        [rod((x, *A0), (x, *B0_), .012, ln, 0) for x in (xs[0], xs[-1], xs[4])]; rod((xs[0], *A0), (xs[-1], *A0), .014, ln, 0); rod((xs[0], *B0_), (xs[-1], *B0_), .016, ln, 0); [(rod((a, B0_[0], 2.76), ((a + b) / 2, B0_[0], 2.70), .010, ln, 0), rod(((a + b) / 2, B0_[0], 2.70), (b, B0_[0], 2.76), .010, ln, 0)) for a, b in zip(xs, xs[1:])]; part("awn", [], washpart("awn"))
        cols = ("#3f9a86", "#f4ead8"); dr_ = [S((.028, .028, 1.), (AX - 1.6 + i * .142, 1.33, 0), tn(cols[int((i * .142 + .1) // .425 + 1) % 2]), hull=0) for i in range(23)]
        def run_(v):
            for i, q in enumerate(dr_): h = (i * .618) % 1; u = clamp((v - .10 - h * .35) / .55); z1 = 2.74 - 2.74 * ss((u - .20) / .8) ** 1.5; z0 = 2.74 - 2.74 * ss(u / .85) ** 1.5; q.hide_render = u <= 0 or u >= 1; q.matrix_world = Matrix.LocRotScale(Vector((AX - 1.6 + i * .142, .97, (z0 + z1) / 2)), None, (1, 1, max(z1 - z0, .01)))
        part("adrip", dr_, run_)
        streetlamp(-1.75, 2.1, "lamp", h=3.5, e=760); streetlamp(-10.0, 2.1, "lamp3", h=3.5, e=600); streetlamp(4.9, 2.1, "lamp2", h=3.5, e=700); tree(-4.9, 2.15, 3.2, .12, leaf="#2f5a58"); at(cyl(.12, .5, "#c8403a", .012), 2.4, 2.35, .25); at(ball("hy", .13, tn("#c8403a"), .012), 2.4, 2.35, .52)
        S((3.9, .6, 4.6), (HX, 3.05, 2.3), "#8a5a4e", hull=.016); S((4.2, .9, .18), (HX, 2.95, 4.62), "#4a3048", hull=.016); S((1.02, .08, 2.25), (HX - .55, 2.72, 1.12), wood("#c8503a"), hull=.016); S((1.4, .5, .12), (HX - .55, 2.45, .06), "#8a8490", hull=.012); S((1.36, .08, 1.36), (HX + 1.0, 2.71, 1.55), "#f0e0c8", hull=.016); S((1.22, .05, 1.22), (HX + 1.0, 2.66, 1.55), G("#ff9a3c", 1.55), hull=0); S((.05, .06, 1.22), (HX + 1.0, 2.62, 1.55), "#f0e0c8", hull=0); S((1.22, .06, .05), (HX + 1.0, 2.62, 1.55), "#f0e0c8", hull=0); q = at(ball("dl", .09, G("#ffb060", 1.7), .008), HX - .55, 2.55, 2.50); q.visible_shadow = False
        lamp("home", "SPOT", (HX + .4, 2.4, 2.3), 900, "#ff9440", size=.6, spot=130, blend_=.9, tgt=(HX - .8, -.6, .2)); air(cinema.disc((HX + 1.0, 2.5, 1.6), 1.9, "#ff9440", .65), cinema.disc((HX - .55, 2.45, 2.5), .7, "#ffb060", .5), cinema.haze(2.45, "#6a74b8", .12, (-16, 18), (0, 3.4)))
        [puddle(*p) for p in ((-4.0, .85, .7, .22), (.6, .8, .8, .24), (6.2, .85, .7, .22))]
# ------------------------------------------------------------------ inside
def heater(x, y):
    S((.92, .22, .56), (x, y, .40), metal("#7a4a42", .4), hull=.016); S((.82, .03, .44), (x, y - .115, .40), "#2a1418", hull=0); b = [rot(at(cyl(.022, .76, G("#ff8a30", 1.9), 0), x, y - .14, .26 + i * .14), 0, PI / 2) for i in range(3)]; [S((.012, .02, .46), (x - .38 + i * .076, y - .175, .40), metal("#d8c0a8", .3), hull=0) for i in range(11)]; [S((.06, .30, .12), (x + g * .38, y, .06), "#3a2428", hull=.010) for g in (-1, 1)]
    lamp("heat", "AREA", (x, y - 1.05, .62), 26, "#ff8a3c", b, size=1.1, tgt=(x, y + 1, .9), on="#ff8a30", k=1.9, off="#3a1c18", flick=.05); lamp("heat2", "POINT", (x, y - .32, .42), 46, "#ff8a3c", size=.25, flick=.05); air(cinema.disc((x, y - .2, .42), 1.15, "#ff8436", .55))
lane(); street2(); living("home")
def _addto(n, fn):
    b = set(bpy.data.objects); NOW[0] = n; fn(); NOW[0] = None; new = [o for o in bpy.data.objects if o not in b and o not in AIR[n]]; SETS[n] += new
_addto("home", lambda: heater(.08, .98))
for n_ in ("lane", "street"): MOVING[n_] += [RAIN, POOL] + [o for o, _ in UMB]; SETS[n_] = [o for o in SETS[n_] if o not in (RAIN, POOL)]
MOVING["home"] += [o for o, _ in UMB]

# ------------------------------------------------------------------ people
L_ = toon25.LOOKS
DHAIR = dict(line=[(0, .80), (.5, .70), (.9, .34), (1.2, -.02), (1.45, -.34), (1.75, -.05), (2.3, -.52), (3.15, -.72)], locks=[
    (-.55, 1.02, -.34, -.30, .078, .08), (-.10, 1.10, -.44, -.26, .088, .12), (.35, 1.10, .20, -.28, .088, .12), (.75, .98, .22, -.42, .074, .08), (1.12, .60, .08, -.62, .056, .05), (-1.12, .60, -.08, -.62, .056, .05), (.0, 1.32, .8, -.10, .090, .32, .10, 1.2), (2.2, .1, .1, -.60, .078, .12), (-2.2, .1, -.1, -.60, .078, .12), (2.75, .0, .1, -.70, .080, .14), (-2.75, .0, -.1, -.70, .080, .14), (3.1, .8, 0, -.5, .08, .18)])
CAST = dict(Y=(dict(L_["hero"], top="#3f8fd0", trim="#fff0d8", pants="#4a4568", cuff="#6a6490", shoe="#fff0dc", sole="#e2483c", scarf=None, bag=0, head=1.20, eye=1.06), 34),
            D=(dict(L_["town1"], top="#e09a2e", trim="#fbeccb", pants="#3f5468", cuff="#56708a", skin="#eeb98e", hair="#3a2420", hairhi="#7a5240", shoe="#5a3a2c", sole="#2a1a1a", iris="#6a4426", hairdef=DHAIR, flare=.17, fw=1.22, sh=.245, w1=.235, w2=.195, wm=.185, arm=.068, leg=.096, head=1.0, hy=1.05, jaw=1.06, eye=.92, brow=.027, nose=1.30, neck=1.2), 50))
LOOKS = dict(
    rain=dict(low="#5a5c9c", high="#22285e", sky=1.0, sun=2.2, suncol="#a8b8ff", dir=(.55, .35, -.76), key=70, keycol="#b4b8f0", tint=(.98, .96, 1.03), ground="#141428", rim="#c4d2ff", rimk=.8, night=0, lit=(.72, .82, .56)),
    warm=dict(low="#3a3f7a", high="#1c2150", sky=.8, sun=1.2, suncol="#a8b8ff", dir=(1, .10, -.35), key=26, keycol="#ffc49a", tint=(1.03, .97, .92), ground="#1c1020", rim="#ffb070", rimk=1., night=0, lit=(.70, .80, .55)))
GRADE = ("#6a78c8", "#fff0dc", 1.0, 1.08); DUST = dict(rain="#8a90c0", warm="#c8a890"); WIND = dict(lane=(.3, 0), street=(-.3, 0), home=(0, 0))
def move(s, tr, T, ni, CAST_, kv):
    KV[0] = kv; f = sys._getframe(1).f_locals; pos, tg = f["pos"], f["tg"]; kitmove(s, tr, T, ni, CAST_, kv); M = None; u = s.get("um")
    if u:
        G_, M = umbrella(s, tr * 30); h = u["by"] if u["by"] in u["h"] else next(iter(u["h"]), None)
        if h and h in s["act"]: r = REG[h]; e = r.arms[u["h"][h][0]][2]; z = r.az_[u["h"][h][0]] - .024; M = TR(r.O + (r.r * e[0] + Vector((0, 0, e[1])) + r.cc * z) * r.k - M.to_3x3() @ Vector((0, 0, u["h"][h][1]))) @ M.to_3x3().to_4x4()
    for o, m in UMB: hide(o, not u); u and setattr(o, "matrix_world", M @ m)
    if s["set"] != "home": rainstep(s, tr, pos, tg, M); poolstep(s, tr)
