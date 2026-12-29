"""Renderer of the Mommy Shorts: real 3D cartoon characters who talk.  An episode is a folder studio/blender/<film>/ with film.py (three lines) and shots.py (what everybody does).
Modes are those of studio/render/render.py: <out> data | <out.json> manifest | <job.json> work | <out> shots [scale%] [keys|all] [n].
Time: ticks of 1/30 s, may be fractional. Everything is a pure function of the time, so shots can be drawn in any order and cached.
shots.py gives: SHOTS (list), GAP (line -> silence before it), HEAD, TAIL.  One shot:
  key, at=(line, word | ">" | "", seconds) or 0, light="day|night|hall...", cam=[(u, pos, target, lens[, roll]), ...], act={name: dict(at=(x, y, z, turn) | keys, k=[(t, pose name(s) or dict, seconds)], eye=[(t, target)], up=1 upside down)}
  bed=(x, y, height, radius) blanket over a body; pull; door; socks; lift; lamps={name: energy keys}; prop=[(name, who, hand, t0, t1)]; fork=..., blur, fstop, focus, warm (light under the bed)."""
import hashlib, importlib, json, math, os, sys, time, zlib
import bpy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
from cast import *
import cast, sets
def ss(x): x = clamp(x); return x * x * (3 - 2 * x)
def kv(K, t, d=0.):
    if K is None: return d
    if isinstance(K, (int, float)): return K
    v = K[0][1]
    for (a, x, *_), (b, y, *_) in zip(K, K[1:]):
        if t >= b: v = y
        elif t > a: e = ss((t - a) / (b - a)); return mix(x, y, e) if isinstance(x, (int, float)) else tuple(mix(p, q, e) for p, q in zip(x, y))
    return v
# ------------------------------------------------------------------ poses
def full(kind, *D):
    """a whole pose from pieces; hands that are not named hang down"""
    p = dict(NEUTRAL); Q = SPEC[kind]; w = Q["arm"][2]; k = Q["hr"] / .22; p["hL"], p["hR"] = (w[0] - .10 * k, w[1] - .02 * k, w[2] - .02 * k), (-w[0] + .10 * k, w[1] - .02 * k, w[2] - .02 * k); p["eL"], p["eR"] = (.9, .55, -.45), (-.9, .55, -.45); p["earL"], p["earR"] = Q.get("ears", ((0, .1, .1), (0, .1, .1)))
    for d in D: p.update(d)
    p["m"] = dict(p["m"]) or dict(rest=1); return p
def blend(a, b, u):
    o = {}; v = clamp(u)
    for k in b:
        x, y = a[k], b[k]
        if k == "m": o[k] = {q: mix(x.get(q, 0), y.get(q, 0), v) for q in {*x, *y}}
        elif k in ("pL", "pR"):  # hand directions: held until halfway when only one of them is given
            o[k] = tuple(tuple(mix(i, j, v) for i, j in zip(p, q)) for p, q in zip(x, y)) if x and y else (y if v > .5 else x)
        elif k == "look": o[k] = y
        elif k == "lid": o[k] = tuple(mix(i, j, v) for i, j in zip(x, y))
        elif isinstance(y, tuple): o[k] = tuple(mix(i, j, u) for i, j in zip(x, y)) if len(x) == len(y) else y
        elif isinstance(y, (int, float)): o[k] = mix(x, y, u if k in ("sq",) else v)
        else: o[k] = y
    return o
def ease(t, d):
    """goes a little the other way first, arrives, swings over and settles"""
    if t <= 0: return 0.
    u = t / d
    if u < 1: a = .05 if d < .5 else .025; return ss(u) * (1 + a) - a * math.sin(PI * min(1, u * 2.2)) * (u < .4545)
    return 1 + (.05 if d < .5 else .025) * math.exp(-(t - d) * 7) * math.cos((t - d) * 13)
class Film:
    def __init__(F, film, fdir):
        F.film, F.fdir = film, fdir; F.a = a = sys.argv[sys.argv.index("--") + 1:]; F.out, F.mode = a[0], a[1]; F.fd = os.path.join(HERE, "../../../src/films", film); sys.path.insert(0, fdir); import shots as SM; F.SM = SM; F.seg = json.load(open(f"{F.fd}/script.json", encoding="utf8"))["segments"]; f = f"{F.fd}/voice.json"; F.V = json.load(open(f, encoding="utf8")) if os.path.exists(f) else {}
        for g in F.seg:  # a guess until the voice is there
            if g["id"] not in F.V:
                W, t = [], 0.
                for w in " ".join(g["lines"]).split(): W.append([w, round(t, 2)]); t += .17 + .04 * len(w) + (.35 if w[-1] in ".!?" else 0)
                F.V[g["id"]] = dict(dur=t, words=W, env=[.5] * int(t * 30 + 1), mouth=[], text=" ".join(g["lines"]), guess=True)
        F.L = {}; t = SM.HEAD
        for i, g in enumerate(F.seg): v = F.V[g["id"]]; t += SM.GAP.get(g["id"], .3) if i else 0; F.L[g["id"]] = dict(id=g["id"], who=g["who"], f=round(t * 30), n=math.ceil(v["dur"] * 30), **{k: v[k] for k in ("words", "env", "mouth", "text")}); t += v["dur"]
        F.total = round((t + SM.TAIL) * 30); S = F.S = SM.SHOTS
        for s in S: s["f0"] = F.when(s["at"])
        for i, s in enumerate(S): s["f1"] = S[i + 1]["f0"] if i + 1 < len(S) else F.total; s["ph"] = zlib.crc32(s["key"].encode()) % 997 / 10; assert s["f1"] - s["f0"] > 6, (s["key"], s["f0"], s["f1"])
        F.pose = {}; F.lag = {}
        for s in S:
            for n, A in s["act"].items(): K = []; [K.append((k[0], full(n, *(SM.P[q] if isinstance(q, str) else q for q in (k[1] if isinstance(k[1], (list, tuple)) else (k[1],)))), k[2] if len(k) > 2 else .35)) for k in A["k"]]; F.pose[s["key"], n] = K
    def when(F, a):
        if a == 0: return 0
        i, w, o = a; l = F.L[i]; f = l["f"]
        if w == ">": f += l["n"]
        elif w: f += round(next(x[1] for x in l["words"] if x[0].strip(".,!?'\"").lower().startswith(w.lower())) * 30)
        return f + round(o * 30)
    # -------------------------------------------------------------- what everybody does at a time
    def base(F, s, n, t):
        K = F.pose[s["key"], n]; p = K[0][1]
        for t0, q, d in K[1:]:
            if t > t0: p = blend(p, q, ease(t - t0, d))
        return p
    def talk(F, n, f):
        """(how much this person is speaking, mouth weights, loudness)"""
        for l in F.L.values():
            if l["who"] != n: continue
            t = (f - l["f"]) / 30 + .035
            if -.08 < t < l["n"] / 30 + .12:
                E = l["env"]; e = E[max(0, min(len(E) - 1, int(t * 30)))]; M = l["mouth"]
                if not M: return min(1, e * 2), dict(AI=.5 + .5 * math.sin(t * 22)), e
                i = max((j for j, m in enumerate(M) if m[0] <= t), default=-1); a = M[i] if i >= 0 else [t - .1, "rest", 0]; b = M[i + 1] if i + 1 < len(M) else [l["n"] / 30 + .1, "rest", 0]; g = b[0] - a[0]; c = min(.075, g * .6); u = ss((t - (b[0] - c)) / c) if c > 0 else 1; o = {}
                for q, w in ((a, 1 - u), (b, u)): o[q[1]] = o.get(q[1], 0) + w * q[2]; o["rest"] = o.get("rest", 0) + w * (1 - q[2])
                return ss(min((t + .08) / .1, (l["n"] / 30 + .12 - t) / .14)), o, e
        return 0., {}, 0.
    def person(F, s, n, f):
        t = (f - s["f0"]) / 30; T = t + s["ph"] + zlib.crc32(n.encode()) % 31; A = s["act"][n]; p = dict(F.base(s, n, t)); g = A.get("gain", 1.) * (.9 if A.get("up") else 2.0); add = lambda k, *v: p.__setitem__(k, tuple(x + y for x, y in zip(p[k], v)))
        sp, m, e = F.talk(n, f); br = math.sin(T * 2.1); add("sp", -.012 * br * g, .012 * math.sin(T * .7) * g, .02 * math.sin(T * .53 + 1) * g); add("hd", .010 * math.sin(T * 1.1 + 2) + sp * (.07 * e - .03) * g, .02 * math.sin(T * .83) * g + sp * .03 * math.sin(T * 3.1), .02 * math.sin(T * .61 + 4) * g); p["sq"] += .006 * br * g; add("br", sp * .16 * e, sp * .16 * e, 0); p["nose"] += max(0, math.sin(T * 1.7)) ** 12 * math.sin(T * 40) * .8
        for sd in "LR": p["h" + sd] = tuple(x + .006 * min(g, 1.7) * math.sin(T * 1.3 + i * 2 + (sd == "L")) for i, x in enumerate(p["h" + sd]))
        # who talks moves: the chest and the free hands go with the loudness, a small nod on every stressed word
        if sp and not A.get("up"):
            e2 = sum(F.talk(n, f - q)[2] for q in (0, 1.5, 3)) / 3; add("sp", .09 * e2 * sp, .06 * math.sin(T * 2.3) * sp, .08 * math.sin(T * 1.7) * sp); add("hd", .09 * e2 * sp - .035, .06 * math.sin(T * 2.9) * sp, .04 * math.sin(T * 2.1) * sp)
            for sd in "LR":
                h = p["h" + sd]
                if h[1] < -.15: p["h" + sd] = (h[0] * (1 + .16 * e2 * sp), h[1] - .035 * e2 * sp, h[2] + .075 * e2 * sp)
        if A.get("shout"): m = {("scream" if k in ("AI", "E") else k): v for k, v in m.items()}
        if sp:
            em = p["m"]; o = {k: v * (1 - sp) for k, v in em.items()}; ex = {k: v * .22 for k, v in em.items() if k in ("smile", "grin", "sad", "wobble")}; r = 1 - sum(ex.values()); lo = A.get("loud", 1.)
            for k, v in m.items(): o[k] = o.get(k, 0) + sp * v * r * (lo if k in ("AI", "O", "E") else 1)
            for k, v in ex.items(): o[k] = o.get(k, 0) + sp * v * (.4 if k == "grin" else 1)
            p["m"] = o; p["jaw"] = max(p["jaw"] * (1 - sp), sp * sum(m.get(k, 0) * v for k, v in dict(AI=.75, O=.5, E=.3, L=.35, scream=1.15, U=.2).items()))
        # ears and other loose parts follow late: a spring that is pulled by the head
        H = lambda q: (q["sp"][0] + q["hd"][0] - q["hip"][0] * -1, q["sp"][1] + q["hd"][1], q["sp"][2] + q["hd"][2], q["off"][2] * 4 + q["sq"] * 3); h0 = H(F.base(s, n, t)); acc = [0.] * 4; tot = 0
        for i in range(14): d_ = i * .04 + .02; w = math.exp(-d_ * 6) * math.sin(d_ * 15) if d_ < .5 else 0; h = H(F.base(s, n, max(0, t - d_))); tot += w; acc = [a + w * x for a, x in zip(acc, h)]
        lg = [x - a / tot for x, a in zip(h0, acc)]; k = A.get("ear", 1.) * .9; lift = lg[3]
        for sd, sg in (("L", 1), ("R", -1)): b, o_, fo = p["ear" + sd]; tw = max(0, math.sin(T * .9 + sg * 2)) ** 24 * .22; p["ear" + sd] = (b + k * lg[0] + lift * .5 + .02 * math.sin(T * 1.9 + sg), o_ - sg * k * lg[1] + .02 * math.sin(T * 1.4) + tw, fo + sg * k * (lg[1] * .6 + lg[2] * .3) + abs(lift) * .3)
        # blinking: two or three times in five seconds, never in the first moment of a shot
        if t > .35 and not A.get("noblink"):
            c = int(T / 1.9); x = T - (c + .25 + .5 * (math.sin(c * 78.2 + 1) * .5 + .5)) * 1.9
            for q in [x] + [t - b for b in A.get("blink", ())]:
                if 0 <= q < .22: v = 1 - ss(q / .07) if q < .07 else 0 if q < .10 else ss((q - .10) / .12); p["lid"] = (p["lid"][0] * v, mix(.15, p["lid"][1], v))
        # eyes jump quickly and arrive before the head does
        K = A.get("eye") or [(0, "cam")]; a = F.spot(s, K[0][1], f, n)
        for t0, w in ((q[0], q[1]) for q in K[1:]):
            if t > t0: a = a.lerp(F.spot(s, w, f, n), ss((t - t0) / .09))
        p["look"] = tuple(a + Vector((.010 * math.sin(int(T * 1.6) * 5.1), 0, .008 * math.sin(int(T * 1.6) * 3.7))) * A.get("dart", 1.) * (.16 if n in SMALL else 1)); return p
    def spot(F, s, w, f, me):
        if w == "cam": return F.cam(s, f)[0]
        if isinstance(w, str) and w.startswith("cam"): p = F.cam(s, f)[0]; return p + Vector(dict(camL=(-.8, 0, 0), camR=(.8, 0, 0), camD=(0, 0, -.7), camU=(0, 0, .7))[w])
        if isinstance(w, str): r = F.root(s, w, f); return r @ Vector((0, -.1, SPEC[w]["head"] + s["act"][w].get("sit", 0)))
        return Vector(w)
    def root(F, s, n, f):
        A = s["act"][n]; a = A["at"]; a = kv(a, (f - s["f0"]) / 30) if isinstance(a, list) else a; M = TR(a[:3]) @ RZ(a[3]); M = M @ RX(PI) if A.get("up") else M; return M @ Matrix.Scale(A.get("size", SMALL.get(n, 1)), 4)
    def cam(F, s, f):
        K = s["cam"]; u = clamp((f - s["f0"]) / max(1, s["f1"] - s["f0"] - .5)); K = [k if len(k) > 4 else (*k, 0) for k in K]; p = K[0][1:]
        for a, b in zip(K, K[1:]):
            if u >= a[0]: v = clamp((u - a[0]) / max(1e-6, b[0] - a[0])); v = mix(v, ss(v), s.get("soft", .6)); p = tuple(tuple(mix(i, j, v) for i, j in zip(x, y)) if isinstance(x, tuple) else mix(x, y, v) for x, y in zip(a[1:], b[1:]))
        t = (f - s["f0"]) / 30 + s["ph"]; h = s.get("hand", 1) * .004; b = 0; tr = (f - s["f0"]) / 30
        for x in s.get("hit", ()): b += .03 * math.exp(-(tr - x) * 9) if tr >= x else 0
        w = Vector((math.sin(t * 1.3) + .5 * math.sin(t * 2.9 + 1), 0, math.sin(t * 1.7 + 2))) * h + Vector((math.sin(tr * 70), 0, math.sin(tr * 83 + 1))) * b * s.get("shake", 1); q = Vector(p[1]) + (Vector(p[0]) - Vector(p[1])) * s.get("back", 1); return q + w, Vector(p[1]) + w * .4, p[2], p[3]
    # -------------------------------------------------------------- the stage
    def build(F):
        bpy.ops.wm.read_factory_settings(use_empty=True); sc = F.sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; F.bg = w.node_tree.nodes["Background"]; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.use_motion_blur = False; sc.render.use_persistent_data = True; J = F.job = json.load(open(F.out)) if F.mode == "work" else {}
        sc.eevee.taa_render_samples = J.get("spp", 24); sc.eevee.use_shadows = True; sc.render.resolution_percentage = J.get("scale", int(F.a[2]) if len(F.a) > 2 else 50); sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = J.get("quality", 96)
        try: sc.eevee.shadow_pool_size = str(J.get("pool", 1024))
        except Exception as e: print("shadow pool", e)
        sc.eevee.use_raytracing = True; F.R = sets.bedroom(); F.C = sets.socks(); F.B = sets.bistro(); F.pr = sets.props(); F.lit = {k: l.data.energy for k, l in F.R.L.items()}; F.doorhome = TR((-1.60, 1.90, 0)); need = {n for s in F.S for n in s["act"]} if F.mode != "work" else {n for c in J["chunks"] for s in F.S if s["key"] == c["key"] for n in s["act"]}; F.P = {n: build(n) for n in need}; c = bpy.data.cameras.new("c"); F.co = bpy.data.objects.new("c", c); sc.collection.objects.link(F.co); sc.camera = F.co; c.clip_start = .01; c.dof.use_dof = True; F.co.rotation_mode = "QUATERNION"; F.fl = F.R.bed; F.now = None
    def stage(F, s):
        """everything that stays the same during a shot"""
        if F.now == s["key"]: return
        F.now = s["key"]; R, B = F.R, F.B; vis = lambda L, on: [setattr(o, "hide_render", not on) for o in L]
        for n, c in F.P.items(): vis([o for o in c.objs if o is not c.arm], n in s["act"])
        vis(B.obs, s.get("bistro", 0)); vis([l for l, _ in B.lights], s.get("bistro", 0)); vis(R.front, s.get("front", 0)); lf = s.get("lift", 0.)
        for o, m in R.bed: o.matrix_world = TR((0, 0, lf)) @ m
        [setattr(o, "hide_render", bool(s.get("nobedside") and o.name.startswith("side"))) for o, _ in R.bed]; [vis([o, *o.children], not s.get("nosocks")) for o, _ in F.C]
    def set(F, f):
        s = next(q for q in reversed(F.S) if q["f0"] <= f + 1e-6); F.stage(s); t = (f - s["f0"]) / 30; R, B, sc = F.R, F.B, F.sc; T = t + s["ph"]; Lk = LIGHT[s["light"]] if not isinstance(s["light"], list) else None
        if Lk is None: L_ = s["light"]; a, b, t0 = L_; u = clamp((t - t0) / .07); Lk = {k: mix(LIGHT[a].get(k, 0), LIGHT[b].get(k, 0), u) for k in {*LIGHT[a], *LIGHT[b]}}
        for k, l in R.L.items(): l.data.energy = F.lit[k] * Lk.get(k, 0) if k not in ("moon", "under") else Lk.get(k, 0)
        fl = .86 + .10 * math.sin(T * 9.1) + .07 * math.sin(T * 14.7 + 1) + .05 * math.sin(T * 23.1); R.L["under"].data.energy = kv(s.get("warm"), t) * fl; R.L["lamp"].data.energy *= .97 + .03 * math.sin(T * 5)
        for k, v in (s.get("lamps") or {}).items(): R.L[k].data.energy = kv(v, t)
        w = Lk.get("air", .02); F.bg.inputs[0].default_value = (w * .7, w * .8, w * 1.25, 1); R.cap.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = Lk.get("cap", 1.2)
        R.door.matrix_world = F.doorhome @ RZ(kv(s.get("door"), t, 0.) * 1.75); sets.hang(F.C, T * 30, kv(s.get("socks"), t), kv(s.get("sway"), t), s.get("lift", 0.)); b = s.get("bed"); sets.quilt_(R, kv(b, t) if isinstance(b, list) else b, s.get("pull", 1.), s.get("feet", 0.), math.sin(T * 2.1))
        for n in s["act"]:
            if n in F.P: F.P[n].pose(F.person(s, n, f), F.root(s, n, f))
        if s.get("bistro"):
            for i, (o, p) in enumerate(B.flames): q = 1 + .18 * math.sin(T * 17 + i * 2) + .1 * math.sin(T * 29 + i); o.matrix_world = TR(p) @ Matrix.Diagonal((1, 1, q, 1)) @ RY(.12 * math.sin(T * 11 + i))
            for l, e in B.lights: l.data.energy = e * (.93 + .07 * math.sin(T * 8 + e * 9)) * s.get("glow", 1)
        for n, (e, L_) in F.pr.items():
            if e is None: continue
            on = [q for q in s.get("prop", ()) if q[0] == n and (len(q) < 5 or q[3] <= t < q[4])]; [setattr(o, "hide_render", not on or (o.name.startswith("paw") and isinstance(on[0][1], str)) or bool(s.get("pawonly") and not o.name.startswith("paw"))) for o in L_]
            if on:
                q = on[0]
                if isinstance(q[1], str): c = F.P[q[1]]; H = c.arm.matrix_world @ c.D["hand" + q[2]]; H0 = c.H["hand" + q[2]]; sg = 1 if q[2] == "L" else -1; fd = (Vector(c.J["hand" + q[2]][1]) - H0).normalized(); m = q[5] if len(q) > 5 else Matrix(); e.matrix_world = TR((H @ TR(H0 + fd * SPEC[q[1]]["hand"] * .9)).translation) @ m if len(q) > 6 else H @ TR(H0 + fd * SPEC[q[1]]["hand"] * 1.25) @ m
                else: p = kv(q[1], t); e.matrix_world = TR(p[:3]) @ RZ(p[3]) @ RX(p[4]) @ RY(p[5]) @ (q[5] if len(q) > 5 else Matrix())
        pos, tg, ln, ro = F.cam(s, f); F.co.location = pos; F.co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y") @ Matrix.Rotation(ro, 3, "Z").to_quaternion(); F.co.data.lens = ln; fo = s.get("focus"); fo = kv(fo, t) if isinstance(fo, list) and not isinstance(fo[0][1], str) else F.focus(s, fo, f, pos, tg); F.co.data.dof.focus_distance = fo; F.co.data.dof.aperture_fstop = s.get("fstop", 2.8); return s
    def focus(F, s, fo, f, pos, tg):
        if fo is None: return (tg - pos).length
        if isinstance(fo, str): return (F.spot(s, fo, f, "") - pos).length
        t = (f - s["f0"]) / 30; return kv([(a, (F.spot(s, w, f, "") - pos).length) for a, w in fo], t)
    # -------------------------------------------------------------- modes
    def fp(F, s):
        L = [(l["id"], l["f"] - s["f0"], F.V[l["id"]]) for l in F.L.values() if l["f"] < s["f1"] + 6 and l["f"] + l["n"] > s["f0"] - 6]; h = hashlib.sha1("".join(open(os.path.join(HERE, x), encoding="utf8").read() for x in ("engine.py", "cast.py", "sets.py")).encode()); h.update(repr(sorted((k, repr(v)) for k, v in s.items() if k not in ("f0", "f1", "at"))).encode()); h.update(json.dumps([s["f1"] - s["f0"], L]).encode()); h.update(repr([F.pose[s["key"], n] for n in s["act"]]).encode()); return h.hexdigest()[:16]
    def data(F):
        C = []; ev = [dict(s=s["key"], t=q, k=k, f=s["f0"] + round(q * 30)) for s in F.S for k, q in s.get("ev", ())]
        for f in range(F.total):
            s = next(q for q in reversed(F.S) if q["f0"] <= f); p, g, ln, ro = F.cam(s, f); q = (g - p).to_track_quat("-Z", "Y") @ Matrix.Rotation(ro, 3, "Z").to_quaternion(); q = Matrix.Rotation(-PI / 2, 3, "X").to_quaternion() @ q; C.append([round(x, 4) for x in (p.x, p.z, -p.y, q.x, q.y, q.z, q.w, math.degrees(2 * math.atan(18 / ln)))])
        json.dump(dict(total=F.total, shots=[dict(k=s["key"], f=s["f0"], d=s["f1"] - s["f0"], set="bed", look=str(s["light"]), hit=[], who=list(s["act"])) for s in F.S], lines=[dict(id=l["id"], who=l["who"], f=l["f"], n=l["n"], t=l["text"], words=l["words"]) for l in F.L.values()], steps=[], fx=ev), open(f"{F.fd}/film.json", "w"), indent=1); json.dump(C, open(f"{F.fd}/camera.json", "w")); print("FILM", F.total, f"{F.total / 30:.1f}s", len(F.S), "shots", "(voice guessed)" if any(v.get("guess") for v in F.V.values()) else ""); [print(s["key"], s["f0"], f"{(s['f1'] - s['f0']) / 30:.2f}s") for s in F.S]
        for s in F.S:  # hands that jump, and people who stand still like a photo
            for n in s["act"]:
                X = [F.person(s, n, f) for f in range(s["f0"], s["f1"])]; v = max((math.dist(a["h" + d], b["h" + d]) for a, b in zip(X, X[1:]) for d in "LR"), default=0); v > .16 and print("MOVE", s["key"], n, f"a hand moves {v:.2f} m in one tick")
    def run(F):
        if F.mode == "data": os.makedirs(F.out, exist_ok=True); F.data(); return
        if F.mode == "manifest": json.dump(dict(total=F.total, shots=[dict(k=s["key"], f=s["f0"], d=s["f1"] - s["f0"], fp=F.fp(s), blur=s.get("blur", 0), people=len(s["act"])) for s in F.S]), open(F.out, "w"), indent=1); print("MANIFEST", F.total, len(F.S)); return
        t0 = time.time(); F.build(); sc = F.sc; print("ready", f"{time.time() - t0:.1f}s", flush=True); n = 0
        def shot(path): sc.render.filepath = path; bpy.ops.render.render(write_still=True)
        if F.mode == "shots":
            os.makedirs(F.out, exist_ok=True); ks = F.a[3] if len(F.a) > 3 else "all"; m = int(F.a[4]) if len(F.a) > 4 else 2
            for i, s in enumerate(F.S):
                if ks != "all" and s["key"] not in ks.split(","): continue
                for j in range(m): F.set(s["f0"] + (s["f1"] - s["f0"] - 1) * (.5 if m == 1 else .04 + .92 * j / (m - 1))); shot(f"{F.out}/{i:02d}_{s['key']}_{j}.jpg"); n += 1
        else:
            import numpy as np, OpenImageIO as oiio
            J = F.job; me = os.getpid(); BY = {s["key"]: s for s in F.S}; clay = plain("clay", "#a4a8b8", .8)
            for c in J["chunks"]:
                try: os.close(os.open(f"{J['run']}/{c['id']}.claim", os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
                s = BY[c["key"]]
                for i in c["pictures"]:
                    p = f"{c['dir']}/{i:05d}.jpg"
                    if os.path.exists(p): continue
                    tmp = f"{p[:-4]}.{me}.part.jpg"; f = s["f0"] + i * c["step"]; k = J["sub"] if s.get("blur") else 1; n += 1
                    if c.get("layer"):
                        F.set(f); P_ = [o for q in s["act"] for o in F.P[q].objs]; was = [o.hide_render for o in P_]
                        if c["layer"] == "set": [setattr(o, "hide_render", True) for o in P_]
                        else: bpy.context.view_layer.material_override = clay
                        shot(tmp); bpy.context.view_layer.material_override = None; [setattr(o, "hide_render", w) for o, w in zip(P_, was)]
                    elif k == 1: F.set(f); shot(tmp)
                    else:
                        sc.eevee.taa_render_samples = J["sub_spp"]; sc.render.image_settings.file_format = "BMP"; acc = None
                        for j in range(k): F.set(min(max(f + J["shutter"] * float(s["blur"]) * ((j + .5) / k - .5), s["f0"]), s["f1"] - .01)); b = f"{p[:-4]}.{me}.bmp"; shot(b); a = oiio.ImageBuf(b).get_pixels(oiio.UINT8)[..., :3].astype(np.uint16); acc = a if acc is None else acc + a; os.remove(b)
                        sc.render.image_settings.file_format = "JPEG"; sc.eevee.taa_render_samples = J["spp"]; o = oiio.ImageOutput.create("x.jpg"); h, w = acc.shape[:2]; sp = oiio.ImageSpec(w, h, 3, "uint8"); sp.attribute("CompressionQuality", J.get("quality", 96)); sp.attribute("jpeg:subsampling", "4:4:4"); o.open(tmp, sp); o.write_image(((acc + k // 2) // k).astype(np.uint8)); o.close()
                    os.replace(tmp, p)
        print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True)
SMALL = dict(crumb=.165, mouse=.142, mole=.150)
LIGHT = dict(day=dict(ceil=1, key=1, lamp=1, fill=1, rim=1, hall=0, air=.05, cap=1.4), night=dict(ceil=0, key=0, lamp=2.6, fill=3.0, rim=.9, moon=130, air=.055, cap=3.4), hall=dict(ceil=0, key=0, lamp=2.4, fill=2.4, rim=.7, moon=90, hall=1.5, air=.050, cap=3.0), under=dict(ceil=.0, key=0, lamp=.6, fill=.25, rim=.1, moon=18, air=.018, cap=2))
