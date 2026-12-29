"""Renderer of the long video "What If You Fell Up One Second Longer Every Day?" (1920x1080).  Shots in shots.py, the house in house.py, people in ../toon25.py, acting in ../motion.py, falling up and the rope in body.py.
  blender -b --factory-startup -P studio/blender/fallup/film.py -- <out> data | manifest | work | <out> shots [scale%] [keys|all] [n]     (same contract as ../strength/film.py, see studio/render/render.py)
Time is counted in ticks of 1/30 s. All movement inside a shot depends only on the shot itself, so a shot can be cached and drawn in any order.
A shot: act = who is there (acted on z = 0), fly = where the whole person really is (height, turn), rope = where the rope runs, clock, cam, look, plus small props."""
import hashlib, importlib.util, json, math, os, sys, time, zlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..")]
from storykit import *
import storykit, motion
from body import *
args = sys.argv[sys.argv.index("--") + 1:]; OUT, MODE = args[0], args[1]; DATA = MODE == "data"; MAN = MODE == "manifest"; WORK = MODE == "work"; JOB = json.load(open(OUT)) if WORK else {}; STILL = MODE == "shots"; PCT = int(args[2]) if STILL and len(args) > 2 else 100; STEP = 1
FD = os.path.join(HERE, "../../../src/films/fallup"); SCR = json.load(open(f"{FD}/script.json", encoding="utf8"))["segments"]
if os.path.exists(f"{FD}/voice.json"): V = json.load(open(f"{FD}/voice.json"))
else:  # estimate until the voice exists
    V = {}
    for g in SCR:
        W_ = " ".join(g["lines"]).split(); t = 0; w = []
        for q in W_: w.append([q, round(t, 2)]); t += .16 + .035 * len(q) + (.35 if q[-1] in ".!?" else 0)
        V[g["id"]] = dict(dur=t, words=w, env=[.5] * int(t * 30 + 1), text=" ".join(W_))
WHO = dict(narrator="narrator", mara="M", you="Y"); sc = setup("C:/Users/gabri/studio-cache" if WORK or MAN else OUT, 1000, (1920, 1080), "#0f1636", pct=PCT, samples=20)
if not (DATA or MAN): L.add_glare(threshold=.96, size=.6, strength=.42)
import shots as SM
SM.poses(); SHOTS, GAP, HEAD, TAIL = SM.SHOTS, SM.GAP, SM.HEAD, SM.TAIL
LS = []; t = HEAD
for g in SCR:
    v = V[g["id"]]; t += GAP.get(g["id"], .25) if LS else 0; LS.append(dict(id=g["id"], r=WHO[g["who"]], e="calm", say=round(t * 30), n=math.ceil(v["dur"] * 30), env=motion.smooth_env(v["env"]), words=v["words"], t=v["text"])); t += v["dur"]
TOTAL = round((t + TAIL) * 30); LI = {l["id"]: l for l in LS}
def when(a):
    if a == 0: return 0
    i, w, o = a; l = LI[i]; f = l["say"]
    if w == ">": f += l["n"]
    elif w: w, k_ = (w.split("#") + ["1"])[:2]; C_ = [(q.strip(".,!?'\""), s) for q, s in l["words"]]; H_ = [s for q, s in C_ if q == w] or [s for q, s in C_ if q.startswith(w)]; assert len(H_) >= int(k_), (a, "this word is not in the line"); f += round(H_[int(k_) - 1] * 30)
    return f + round(o * 30)
SH = SHOTS
for s in SH: s["f0"] = when(s["at"])
for s in SH: s["ph"] = zlib.crc32(s["key"].encode()) % 997 / 10
for i, s in enumerate(SH): s["f1"] = SH[i + 1]["f0"] if i + 1 < len(SH) else TOTAL; assert s["f1"] - s["f0"] > 8, (i, s["key"], s["f0"], s["f1"])
def kv(keys, t, d=0.):
    if keys is None: return d
    if isinstance(keys, (int, float)): return keys
    v = keys[0][1]
    for k0, k1 in zip(keys, keys[1:]):
        a, x, b, y = k0[0], k0[1], k1[0], k1[1]
        if t >= b: v = y
        elif t > a: e = ss((t - a) / (b - a)); return mix(x, y, e) if isinstance(x, (int, float)) else tuple(mix(p, q, e) for p, q in zip(x, y))
    return v
LIVING = (); SIZE = dict(Y=.80, M=.95)
def scl(s, n, f): return SIZE[n] * kv((s.get("scale") or {}).get(n), (f - s["f0"]) / 30, 1)
def anticipate(keys):
    """classical anticipation: before a fast change the body first goes a little the other way"""
    o = [keys[0]]
    for a, b in zip(keys, keys[1:]):
        tr = b[5] if len(b) > 5 else .3
        if tr <= .26 and b[1] != a[1] and math.hypot(b[2] - a[2], b[3] - a[3]) < .8 and a[1] in PO and b[1] in PO and b[0] - a[0] > .22 and b[1] not in motion.AIR:
            n = f"~{a[1]}>{b[1]}"; PO.setdefault(n, blend(PO[a[1]], PO[b[1]], -.24)); PO[n].update({k: PO[a[1]].get(k, 0) for k in ("open", "smile")}); SM.HP.setdefault(n, SM.HP.get(a[1])); [q.add(n) for q in (motion.BUSY, motion.FAST) if b[1] in q]; o.append((b[0] - .13, n, a[2], a[3], a[4], .13))
        o.append(b)
    return o
for s in SH: s["act"] = {n: (k if n in ("W", "E") or s.get("noant") else anticipate(k)) for n, k in s["act"].items()}
def ez(keys, t):
    """keys (t, value(s) ..., ease): how a flying person moves. ease: s = smooth, a = gets faster (falling), o = slows down, l = even"""
    v = keys[0][1:4]
    for a, b in zip(keys, keys[1:]):
        if t >= b[0]: v = b[1:4]
        elif t > a[0]: u = (t - a[0]) / (b[0] - a[0]); k = b[4] if len(b) > 4 else "s"; e = u * u if k == "a" else 1 - (1 - u) ** 2 if k == "o" else u if k == "l" else ss(u); return tuple(mix(p, q, e) for p, q in zip(a[1:4], b[1:4]))
    return v
def flym(s, n, tr):
    """where this person really is: fly = {name: [(t, sideways, height, turn in degrees, ease)]}; height 0 = the ground floor. Without fly: standing where it was acted, on floor s["on"]"""
    K = (s.get("fly") or {}).get(n)
    if not K: return Matrix.Translation((0, 0, (s.get("on") or {}).get(n, 0) if isinstance(s.get("on"), dict) else s.get("on", 0)))
    x, z, a = ez(K, tr); w = (s.get("sway") or {}).get(n, 0); T = tr + s["ph"]; return body(x + w * .05 * math.sin(T * 1.7), z + w * .05 * math.sin(T * 2.3 + 1), math.radians(a) + w * .07 * math.sin(T * 1.3 + 2), .86 * SIZE[n])
def follow(s, tr):
    """the camera goes with a flying person: track = (name, how much, how late)"""
    k = s.get("track")
    if not k: return Vector()
    n, a, d = k; q = [ez(s["fly"][n], max(0, tr - d * j / 6)) for j in range(7)]; z0 = s["fly"][n][0][2]; return Vector((sum(e[0] for e in q) / 7 * a * .5, 0, z0 + (sum(e[1] for e in q) / 7 - z0) * a))
def campose(s, f):
    """camera (pos, target, lens, roll) at frame f: a smooth path through all keys, no jump at the cut"""
    K = s["cam"]; u = clamp((f - s["f0"]) / max(1, s["f1"] - s["f0"] - .5)); K = [k if len(k) > 4 else (*k, 0) for k in K]
    if len(K) == 1: p = K[0][1:]
    else:
        i = max([j for j in range(len(K) - 1) if K[j][0] <= u] or [0]); k0, k1 = K[i], K[i + 1]; e = clamp((u - k0[0]) / (k1[0] - k0[0])); e = (.45 * e + .55 * ss(e)) if len(K) == 2 else e; a, d = K[max(i - 1, 0)], K[min(i + 2, len(K) - 1)]
        def cr(x0, x1, x2, x3): return .5 * (2 * x1 + (x2 - x0) * e + (2 * x0 - 5 * x1 + 4 * x2 - x3) * e * e + (3 * x1 - x0 - 3 * x2 + x3) * e ** 3) if len(K) > 2 else mix(x1, x2, e)
        F = lambda j: (tuple(cr(*q) for q in zip(a[j], k0[j], k1[j], d[j])) if isinstance(k0[j], tuple) else cr(a[j], k0[j], k1[j], d[j])); p = tuple(F(j) for j in (1, 2, 3, 4))
    pos, tg, ln, ro = Vector(p[0]), Vector(p[1]), p[2], p[3]; h = s.get("hand", 1); t = (f - s["f0"]) / 30 + s["ph"]; w = Vector((math.sin(t * 1.9) + .5 * math.sin(t * 3.7 + 1), 0, math.sin(t * 2.3 + 2) + .5 * math.sin(t * 4.1))) * .009 * h; tr = (f - s["f0"]) / 30; b = 0
    for hx in s.get("hit", ()): b += (.085 * math.exp(-(tr - hx) * 8) if tr >= hx else 0) * s.get("hitk", 1)
    j = Vector((math.sin(tr * 71), 0, math.sin(tr * 87 + 1))) * b; v = follow(s, tr); return pos + w + j + v, tg + w * .4 + j * .5 + v, ln, ro
def grip_at(s, n, i, tr):
    """the world point this hand holds: ("rope", height of the upper hand, distance between the hands[, how far the rope runs through]) - the rope hangs at RX; ("at", (x, y, z), (x, y, z))"""
    k = s["grab"][n][1]
    if k[0] == "rope": T = tr + s["ph"]; h = kv(k[1], tr); return Vector((SM.RX, -.05 + .01 * math.sin(T * 9), h - i * k[2]))
    q = kv(k[1 + i], tr) if isinstance(k[1 + i], list) else k[1 + i]; return Vector(q)
BK = {}
def baked(s):
    if s["key"] not in BK: BK[s["key"]] = motion.bake(dict(s, f1=s["f1"] + 1), zlib.crc32(s["key"].encode()) % 1000, lambda n, f: scl(s, n, f), LS, lambda n: {n}, lambda f: tuple(campose(s, f)[0])[:2], [], lambda *a: 0)
    return BK[s["key"]]
FL = {}
def fingerprint(s):
    """everything that can change the pictures of this shot, and nothing else: a word or a shot elsewhere must not cost a render"""
    H = lambda p: hashlib.sha1(open(os.path.join(HERE, p), "rb").read()).hexdigest(); names = {k[1] for q in s["act"].values() for k in q}
    d = dict(shot={k: v for k, v in s.items() if k not in ("at", "f0", "f1")}, n=s["f1"] - s["f0"], poses={n: (PO.get(n), SM.HP.get(n), n in SM.TEAR, n in motion.BUSY, n in motion.FAST) for n in sorted(names)}, code=[H(p) for p in ("film.py", "body.py", "house.py", "../motion.py", "../storykit.py", "../toon25.py")],
             talk=[(l["r"], l["say"] - s["f0"], l["words"], [round(e, 2) for e in l["env"]]) for l in LS if l["r"] in s["act"] and l["say"] < s["f1"] + 4 and l["say"] + l["n"] > s["f0"] - 14])
    return hashlib.sha1(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:12]
if MAN: json.dump(dict(total=TOTAL, shots=[dict(k=s["key"], f=s["f0"], d=s["f1"] - s["f0"], fp=fingerprint(s), blur=s.get("blur", 0), people=len(s["act"])) for s in SH]), open(OUT, "w"), indent=1); print("MANIFEST", TOTAL, len(SH)); sys.exit(0)
def runcycle(p, rn, tr, far):
    """a real run on top of any pose: the phase follows the distance, so the foot on the ground stays where it is"""
    e = ss((tr - rn[0] + .06) / .12) * ss((rn[1] + .10 - tr) / .12)
    if e <= 0: return p
    a = 2 * PI * far / 1.9 + .6; q = dict(p); F_, H_ = [], []; m = lambda u, v: tuple(mix(x, y, e) for x, y in zip(u, v))
    for i, sd in enumerate((1, -1)): w = a + PI * i; F_.append(m(p["feet"][i], (.48 * math.cos(w) - .04, .10 * sd, .36 * max(0, -math.sin(w))))); H_.append(m(p["hands"][i], (.12 - .44 * math.cos(w), .30 * sd, .94 - .13 * math.cos(w))))
    q.update(feet=F_, hands=H_, hip=m(p["hip"], (.03, 0, .80 + .09 * abs(math.sin(a)))), lean=mix(p.get("lean", 0), .38 + .05 * math.sin(2 * a), e)); return q
def follow_through(o, amp, w=24., z=.50):
    """nothing alive stops dead: hands, head, spine and hips follow their pose on soft springs, so every move overshoots a little and settles"""
    get = lambda p: [c for h in p["hands"] for c in h] + [*p["hip"], p.get("lean", 0), p.get("nod", 0), p.get("tilt", 0)]; W = [w * .92] * 6 + [w * 1.1] * 3 + [w * 1.05, w * .80, w * .75]; X = get(o[0][1]); V = [0.] * len(X); out = []
    for g, (m, p) in enumerate(o):
        G = get(p); G0 = get(o[max(g - 1, 0)][1])
        for j in range(8):
            u = (j + 1) / 8
            for i in range(len(X)): V[i] += (W[i] ** 2 * (mix(G0[i], G[i], u) - X[i]) - 2 * z * W[i] * V[i]) / 240; X[i] += V[i] / 240
        Y = [mix(a, b, amp) for a, b in zip(G, X)]; out.append((m, dict(p, hands=[tuple(Y[0:3]), tuple(Y[3:6])], hip=tuple(Y[6:9]), lean=Y[9], nod=Y[10], tilt=Y[11])))
    return out
def frames(s, n):
    """root matrix and pose of an actor on every frame of the shot"""
    if (s["key"], n) not in FL:
        o = []; rn = (s.get("run") or {}).get(n); far = 0; last = None
        for g, q in enumerate(baked(s)[n]):
            tr = g / 30; z = kv((s.get("z") or {}).get(n), tr); k = scl(s, n, s["f0"] + g); p = q["p"]; far += math.dist(last, (q["x"], q["y"])) if last else 0; last = (q["x"], q["y"]); p = runcycle(p, rn, tr, far / k) if rn else p; p["hp"] = SM.HP.get(q["nm"]) or ("relax", "relax"); p["tear"] = q["nm"] in SM.TEAR; p["tilt"] = p.get("tilt", 0) + .5 * p.get("side", 0); o.append((Matrix.Translation((q["x"], q["y"], q["z"] + z + .022)) @ Matrix.Rotation(q["fa"], 4, "Z") @ Matrix.Scale(k, 4), p))
        if not rn and n not in s.get("stiff", ()): o = follow_through(o, .85)
        if n in s.get("grab", {}):  # these hands really hold something: they are moved onto it on every frame
            for g, (m, p) in enumerate(o):
                w = kv(s["grab"][n][0], g / 30, 1.); X_ = Matrix.Translation((m.translation.x, 0, 0)); inv = (X_ @ flym(s, n, g / 30) @ X_.inverted() @ m).inverted(); only = s["grab"][n][2] if len(s["grab"][n]) > 2 else (0, 1); H = list(p["hands"])
                for i in only: q = inv @ grip_at(s, n, i, g / 30); H[i] = tuple(mix(a, b, w) for a, b in zip(H[i], q))
                o[g] = (m, dict(p, hands=H))
        c = (s.get("climb") or {}).get(n)
        if c:  # hand over hand: a hand that holds stays on the same spot of the rope while the body passes it
            for g, (m, p) in enumerate(o):
                t_ = g / 30; far = abs(ez(s["fly"][n], t_)[1] - ez(s["fly"][n], 0)[1]) / SIZE[n]; H = []; on = kv(c.get("on", 1.), t_); L_ = c.get("reach", .62); tp = c.get("top", 1.80)
                for i in (0, 1): q = (far / L_ + .5 * i) % 1; hz = tp - L_ * .72 * (q / .72) if q < .72 else tp - L_ * .72 * (1 - ss((q - .72) / .28)); H.append((c.get("x", .16) + (.10 * math.sin(PI * (q - .72) / .28) if q > .72 else 0), .05 - .10 * i, hz))
                k_ = math.sin(2 * PI * far / L_); F_ = [(-.10 + .16 * k_, .11, .16 + .10 * k_), (.06 - .16 * k_, -.11, .16 - .10 * k_)]; o[g] = (m, dict(p, lean=.12, hands=[tuple(mix(a, b, on) for a, b in zip(u, v)) for u, v in zip(p["hands"], H)], feet=[tuple(mix(a, b, on) for a, b in zip(u, v)) for u, v in zip(p["feet"], F_)], hp=("grip", "grip") if on > .5 else p["hp"]))
        if n in s.get("shiver", {}): a = s["shiver"][n]; o = [(m, dict(p, hands=[tuple(c + a * math.sin(g * 2.1 + i * 1.7 + j * 2.3) for j, c in enumerate(h)) for i, h in enumerate(p["hands"])] if n not in s.get("grab", {}) else p["hands"], lean=p.get("lean", 0) + a * .8 * math.sin(g * 1.7))) for g, (m, p) in enumerate(o)]
        # hit-stop: on a big blow everybody holds still for a moment, then the action goes on from there
        st = lambda g: g - sum(clamp(g - t0 * 30, 0, d) for t0, d in s.get("stop", ())); FL[(s["key"], n)] = [o[clamp(round(st(g)), 0, len(o) - 1)] for g in range(len(o))]
    return FL[(s["key"], n)]
if DATA:
    bad = []; C = []; steps = []
    for h in range(TOTAL * 2): f = h / 2; s = next(q for q in reversed(SH) if q["f0"] <= f); p, tg, ln, ro = campose(s, f); q = (tg - p).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), ro); r = Quaternion((1, 0, 0), -PI / 2) @ q; C.append([round(x, 4) for x in (p.x, p.z, -p.y, r.x, r.y, r.z, r.w, 2 * math.degrees(math.atan(18 / ln)))])
    for i, s in enumerate(SH):
        B = baked(s)
        for n, keys in s["act"].items():
            if n not in LIVING and not s.get("raw"):
                pl = motion.Plan(keys, lambda t, n=n: scl(s, n, s["f0"]), lambda nm, k: 0, None); steps += [s["f0"] + round(q[1] * 30) for a in (0, 1) for q in pl.steps[a] if q[4] and s["f0"] + q[1] * 30 < s["f1"]]
            fr = B[n]
            for g in range(1, len(fr)):
                a, b = fr[g - 1], fr[g]; dh = max(math.dist(a["p"]["hands"][q], b["p"]["hands"][q]) for q in (0, 1)); dr = math.dist((a["x"], a["y"]), (b["x"], b["y"]))
                if (dh > .34 or dr > .26) and n not in LIVING and n not in s.get("grab", {}): bad.append(f"{s['key']} {n} f{g} hand {dh:.2f} body {dr:.2f} {b['nm']}")
                if n in s.get("grab", {}):  # a hand that should hold must be able to reach
                    m, p = frames(s, n)[g]; w = kv(s["grab"][n][0], g / 30, 1.); up = Vector((math.sin(p.get("lean", 0)), 0, math.cos(p.get("lean", 0)))); nk = Vector(p["hip"]) + up * .5
                    for q in s["grab"][n][2] if len(s["grab"][n]) > 2 else (0, 1):
                        d_ = (Vector(p["hands"][q]) - nk - Vector((0, .215 * (1 - 2 * q), -.06))).length
                        if w > .9 and d_ > .625 and g % 6 == 0: bad.append(f"{s['key']} {n} f{g} hand {q} is {d_ - .61:.2f} short")
                if n not in LIVING and not s.get("raw") and not s.get("slide"):  # planted feet must not slide
                    for q in (0, 1):
                        A, Z = [frames(s, n)[h][0] @ Vector(frames(s, n)[h][1]["feet"][q]) for h in (g - 1, g)]
                        if A.z < .012 and Z.z < .012 and (A - Z).length > .022: bad.append(f"{s['key']} {n} f{g} foot slides {(A - Z).length:.3f}")
    json.dump(dict(total=TOTAL, shots=[dict(k=s["key"], f=s["f0"], d=s["f1"] - s["f0"], set=s["set"], look=s["look"] if isinstance(s["look"], str) else s["look"][1], hit=[s["f0"] + round(h * 30) for h in s.get("hit", ())]) for s in SH], lines=[dict(id=l["id"], f=l["say"], n=l["n"], t=l["t"], words=l["words"]) for l in LS], steps=sorted(set(steps)), fx=[dict(e, f=next(s["f0"] for s in SH if s["key"] == e["s"]) + round(e["t"] * 30)) for e in SM.EVENTS]), open(f"{FD}/film.json", "w")); json.dump(C, open(f"{FD}/camera.json", "w"))
    print("FILM", TOTAL, f"{TOTAL / 30:.1f}s", len(SH), "shots"); [print(i, s["key"], s["f0"], f"{(s['f1'] - s['f0']) / 30:.2f}s") for i, s in enumerate(SH)]; print(len(bad), "motion warnings"); [print("MOVE", q) for q in bad]; sys.exit(0)

from house import *
from body import *   # again: the borrowed sets use some of the same short names
import numpy as np
from toon25 import Toon, LOOKS, LONG
LOOKS["you"] = dict(LOOKS["hero"], top="#3f8fd0", trim="#fff0d8", pants="#4a4568", cuff="#6a6490", shoe="#e2483c", sole="#fff0dc", scarf=None, bag=0)
MHAIR = dict(LONG, locks=[q for q in LONG["locks"] if q[0] != .30] + [(.30, 1.08, -.62, -.30, .080, .09, .05)])
LOOKS["mara"] = dict(LOOKS["sister"], top="#5b4a94", trim="#cfc4ee", pants="#33405e", shoe="#e8e0d0", hair="#5a2f22", hairhi="#a05a3c", hairdef=MHAIR, head=1.10, eye=1.0)
LOOKS["marag"] = dict(LOOKS["mara"], glove="#e8b23a")
LOOKS["yous"] = dict(LOOKS["you"], sock=0); shoe_ = Toon.shoe
def shoe(s, i, z):
    """on the night of the street lamp one shoe is gone: that foot is drawn as a sock"""
    K = s.K
    if K.get("sock") == i: s.K = dict(K, shoe="#f6efe0", sole="#e6d8c0")
    shoe_(s, i, z); s.K = K
Toon.shoe = shoe
CAST = dict(Ys=Toon("Ys", LOOKS["yous"], 34), Y=Toon("Y", LOOKS["you"], 34), M=Toon("M", LOOKS["mara"], 61), Mg=Toon("Mg", LOOKS["marag"], 61))
def who(s, n): return CAST["Mg"] if n == "M" and s.get("gloves") else CAST["Ys"] if n == "Y" and s.get("sock") else CAST[n]
def fuse(os_):
    """many small pieces become one mesh with shadow and one without"""
    os_ = [o for o in os_ if o.type == "MESH"]; bpy.context.view_layer.update(); mw = {o: o.matrix_world.copy() for o in os_}; keep = []
    for o in os_: o.parent = None; o.matrix_world = mw[o]
    bpy.context.view_layer.update()
    for grp in ([o for o in os_ if o.visible_shadow], [o for o in os_ if not o.visible_shadow]):
        if len(grp) > 1:
            with bpy.context.temp_override(active_object=grp[0], object=grp[0], selected_objects=grp, selected_editable_objects=grp): bpy.ops.object.join()
        keep += grp[:1]
    return keep
HANDS = {o for _, _, h in CLOCKS for o in h}; SETS["in"] = [o for o in SETS["in"] if o not in HANDS]; HANDS = kids(list(HANDS))
for n in ("in", "fl0", "fl1", "top", "ok", "crack", "hole", "front", "yard", "sky", "door"): SETS[n] = fuse(SETS[n])
KIT = {k: fuse(kids(v)) for k, v in KIT.items()}; KITO = [o for v in KIT.values() for o in v]; PROP = {k: (fuse(v) if k not in ("bits", "leaves") else v) for k, v in PROP.items()}; PROPO = [o for v in PROP.values() for o in v]
bpy.context.view_layer.update(); REST = {o: o.matrix_world.copy() for o in KITO + PROPO}
ROPEM = tn("#d8433a"); ROPE = Rope("rope", ROPEM); KNOT = Rope("knot", ROPEM, .030); LOOP = Rope("loop", ROPEM, .034); HAIRL = Rope("tail", ROPEM)
SUN = light("SUN", (-4, -7, 9), 2.6); KEY = light("AREA", (0, -1.5, 4), 100, 3); SUN.data.angle = .012
ROOM = [light("POINT", p, 0, col=c) for p, c in (((1.9, -.35, 2.25), "#ffc987"), ((-1.8, -.35, 2.25), "#ffcf8a"), ((1.3, -.4, 4.75), "#ffc987"), ((-2.3, -.4, 4.75), "#eaf6ff"))]; STREETL = light("POINT", (LX - .62, LY - 1.1, 3.25), 0, col="#ffd890")
for q in ROOM: q.data.shadow_soft_size = .25
for q in (SUN, KEY): q.rotation_mode = "QUATERNION"
try:
    sc.eevee.use_raytracing = True; sc.eevee.use_fast_gi = True; sc.eevee.fast_gi_method = "AMBIENT_OCCLUSION_ONLY"; sc.eevee.fast_gi_distance = 1.4
except Exception as e: print("ao:", e)
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_width = cam.sensor_height = 36; cam.sensor_fit = "VERTICAL"; cam.dof.use_dof = True; cam.clip_end = 200; co.rotation_mode = "QUATERNION"
# ---- sky: gradient by direction, stars at night
wt = sc.world.node_tree; WN = wt.nodes; bg = WN["Background"]; tc = WN.new("ShaderNodeTexCoord"); sx = WN.new("ShaderNodeSeparateXYZ"); mr = WN.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -.02; mr.inputs[2].default_value = .55; mc = WN.new("ShaderNodeMix"); mc.data_type = "RGBA"; CI = [q for q in mc.inputs if q.type == "RGBA"]; vo = WN.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 46; lt = WN.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = .055; st = WN.new("ShaderNodeMath"); st.operation = "MULTIPLY"; ad = WN.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; AI = [q for q in ad.inputs if q.type == "RGBA"]; AI[1].default_value = (.9, .92, 1, 1); wl = wt.links
wl.new(tc.outputs["Generated"], sx.inputs[0]); wl.new(sx.outputs[2], mr.inputs[0]); wl.new(mr.outputs[0], mc.inputs[0]); wl.new(tc.outputs["Generated"], vo.inputs["Vector"]); wl.new(vo.outputs["Distance"], lt.inputs[0]); wl.new(lt.outputs[0], st.inputs[0]); wl.new(st.outputs[0], ad.inputs[0]); wl.new([q for q in mc.outputs if q.type == "RGBA"][0], AI[0]); wl.new([q for q in ad.outputs if q.type == "RGBA"][0], bg.inputs[0])
# look: sky low, sky high, sky strength, sun energy, colour, direction, key energy, colour, tint of people, ground shadow colour, rim colour, rim amount, stars and lit windows 0..1, room lamps, colour of the panes inside, street lamp
LK = dict(
 innight=("#1c2656", "#090d26", .50, .7, "#a8b8ff", (.45, .60, -.66), 46, "#ffdcb4", (1, .95, .90), "#33232a", "#ffd9a0", .75, 1, 34, "#26305e", 0),
 indim=("#1c2656", "#090d26", .50, 1.1, "#9db0ff", (.45, .60, -.66), 48, "#c8ccff", (.92, .92, 1.0), "#241d33", "#a8c0ff", .9, 1, 20, "#2c3a74", 0),
 inday=("#bfe0ff", "#7db4ee", .80, 1.6, "#ffe6bc", (.45, .60, -.66), 95, "#fff6e6", (1, 1, .98), "#6a5144", "#fff2d0", .6, 0, 9, "#bfe6ff", 0),
 outnight=("#2b3a7c", "#070b24", .60, 1.5, "#aebcff", (.55, .52, -.65), 60, "#c4ccff", (.88, .90, 1.02), "#0d0a20", "#b8ccff", 1.0, 1, 26, "#ffc65c", 160),
 dusk=("#f08a5c", "#33306e", .62, 2.0, "#ffb88a", (.70, .46, -.45), 60, "#ffd6c0", (1, .93, .92), "#4a3344", "#ffc79a", 1.0, .72, 22, "#ffc65c", 150),
 sky=("#31418a", "#080c28", .70, 1.5, "#b4c2ff", (.55, .52, -.65), 60, "#ccd4ff", (.92, .94, 1.04), "#0d0a20", "#c0d2ff", 1.1, 1, 26, "#ffc65c", 160))
def looks(k): a = LK[k]; return [lin(a[0]), lin(a[1]), a[2], a[3], lin(a[4]), a[5], a[6], lin(a[7]), a[8], lin(a[9]), lin(a[10]), a[11], a[12], a[13], lin(a[14]), a[15]]
def look_at(s, tr):
    if isinstance(s["look"], str): return looks(s["look"])
    a, b, t0, t1 = s["look"]; e = ss((tr - t0) / (t1 - t0)); return [mix(x, y, e) if isinstance(x, (int, float)) else tuple(mix(p, q, e) for p, q in zip(x, y)) for x, y in zip(looks(a), looks(b))]
def mcol(m, c, k): e = next(n for n in m.node_tree.nodes if n.type == "EMISSION"); e.inputs[0].default_value = (*c, 1); e.inputs[1].default_value = k
GSM = glow("groundsh", "#000000", 1); COLL = sc.collection; IN = {}; cur = [None]; TW = {}
for n, r in CAST.items():
    q = bpy.data.objects.new("tw_" + n, r.o.data); COLL.objects.link(q); q.visible_shadow = False; TW[n] = q
    for sl in q.material_slots: sl.link = "OBJECT"; sl.material = GSM
PUFM = glow("puff", "#e8d3a4", 1); PUFF = []
for i in range(27):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=10, radius=1); o = bpy.context.object; o.data.materials.append(PUFM); o.visible_shadow = False
    for c in list(o.users_collection): c.objects.unlink(o)
    COLL.objects.link(o); PUFF.append(o)
SWO = kids(SWT); HOLD = bpy.data.objects.new("hold", None); COLL.objects.link(HOLD); ROPES = [ROPE.o, KNOT.o, LOOP.o, HAIRL.o]
for q in ROPES: q.visible_shadow = False
for g in (*[SETS[n] for n in ("in", "fl0", "fl1", "top", "ok", "crack", "hole", "front", "yard", "sky", "door", "street", "lab", "car") if n in SETS], HANDS, KITO, PROPO, PUFF, ROPES, SWO, ARRO, RING, LABO, kids(JK["base"] + JK["arm"] + JK["pad"] + JK["bar"] + JK["grip"]), list(TW.values()), *[r.objs for r in CAST.values()]):
    for q in g: IN[q] = True
for q in list(bpy.data.objects):  # leftovers of the borrowed sets never show
    if q.type in ("MESH", "FONT", "CURVE") and q not in IN: IN[q] = True
def vis(s):
    if cur[0] is s: return
    cur[0] = s; st = s["set"]; P_ = {"in": ("in", "top", "sky"), "cut": ("in", "top", "sky", "yard"), "out": ("in", "top", "sky", "yard", "front"), "sky": ("sky",)}[st] + (() if st == "sky" else (s.get("floor", "fl1"),) + (("ok", "crack") if s.get("roof", "ok") == "crack" else (s.get("roof", "ok"),))) + tuple(s.get("add", ()))
    want = {o for n in P_ for o in SETS[n]}
    if st in ("in", "cut"): want.update(HANDS)
    if s.get("kit"): want.update(KITO)
    for q in s.get("props", ()): want.update(PROP[q[0]])
    if s.get("rope"): want.update(ROPES)
    if s.get("sweat"): want.update(SWO)
    if s.get("puff"): want.update(PUFF)
    if s.get("bits"): want.update(PROP[s["bits"][0]])
    for n in s["act"]: r = who(s, n); want.update(r.objs); r.prep(frames(s, n), (.35 if st in ("out", "sky") else .06, 0)); want.add(TW[r.nm]); r.hands = [None, None]
    for o, there in IN.items():
        w = o in want
        if w and not there: COLL.objects.link(o)
        elif there and not w: COLL.objects.unlink(o)
        IN[o] = w; o.hide_render = False
def put(o, m):
    if o.parent is not HOLD: o.parent = HOLD
    o.matrix_basis = Matrix.Identity(4); o.matrix_parent_inverse = m
def lay(F, c, d, u=1, eps=.03, k=.03):
    a = u * PI / 2; h = Vector((d[0] * math.sin(a), d[1] * math.sin(a), math.cos(a))); k = k * u; m = Matrix(((1, 0, h.x, 0), (0, 1, h.y, 0), (c.x * k, c.y * k, h.z, eps * u), (0, 0, 0, 1))); return TR(F) @ m @ TR(-F)
def kitten(s, tr, T):
    """kit = dict(p=position keys, a=facing keys (0 = looks at the camera, 1.57 = walks right), walk=1, k=size, look=head turn, mood)"""
    K = s["kit"]; p = Vector(kv(K["p"], tr) if isinstance(K["p"], list) else K["p"]); a = kv(K.get("a", 0.), tr); k = K.get("k", 1.25); w = kv(K.get("walk", 0.), tr); ph = T * 15
    if K.get("on"): r = CAST[K["on"]]; p = r.headP + Vector((0, -.08, .50 * r.k))  # sits on top of the head, a little in front so the drawn hair does not hide it
    if K.get("in"): r = CAST[K["in"]]; p = (r.hands_w[0] + r.hands_w[1]) / 2 + r.cc * .10 + Vector((0, 0, -.10 * k))
    M = TR(p + Vector((0, 0, .012 * w * abs(math.sin(ph))))) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Scale(k, 4); br = 1 + .02 * math.sin(T * 3.1); hd = TR((0, 0, .006 * math.sin(T * 3.1) + .008 * w * math.sin(ph * 2))) @ TR((0, 0, .26)) @ Matrix.Rotation(-kv(K.get("up", 0.), tr), 4, "X") @ Matrix.Rotation(kv(K.get("look", 0.), tr) + .10 * math.sin(T * 1.3), 4, "Z") @ Matrix.Rotation(.10 * math.sin(T * .9 + 1) + kv(K.get("tilt", 0.), tr), 4, "Y") @ TR((0, 0, -.26)); bl = 1 if (T * .9) % 2.3 > .13 else .12
    sit = 1 - w
    for o in KIT["body"]: o.matrix_world = M @ Matrix.Rotation(-.10 * sit, 4, "X") @ Matrix.Diagonal((br, 1, br, 1)) @ REST[o]
    for o in KIT["head"]: o.matrix_world = M @ hd @ REST[o]
    for o in KIT["eyes"]: m = REST[o].copy(); c = m.translation.copy(); o.matrix_world = M @ hd @ TR(c) @ Matrix.Diagonal((1, 1, bl if not K.get("shut") else .12, 1)) @ TR(-c) @ m
    for i in range(4): q = math.sin(ph + (0 if i in (0, 3) else PI)); [setattr(o, "matrix_world", M @ TR((0, .05 * w * q, .035 * w * max(0, math.cos(ph + (0 if i in (0, 3) else PI))))) @ REST[o]) for o in KIT[f"leg{i}"]]
    for i in range(6): u = (i + 1) / 6; sw = .10 * math.sin(T * 3.4 - i * .5) * u; [setattr(o, "matrix_world", M @ TR((sw + .05 * u * (1 - w), .11 + .10 * math.sin(u * 1.6), .10 + .24 * u ** 1.4))) for o in KIT[f"tail{i}"]]
def ring_(r, k, lift, tight=1.):
    """a loop of rope around the waist, square to the spine"""
    p = r.p; ln_ = p.get("lean", 0); up = Vector((math.sin(ln_), 0, math.cos(ln_))); c = Vector(p["hip"]) + up * (.13 + lift); a = Vector((math.cos(ln_), 0, -math.sin(ln_))); q = r.M @ r.root; X_ = [q @ (c + a * (.178 * tight * math.cos(t)) + Vector((0, .20 * math.sin(t), 0))) for t in [2 * PI * j / 26 for j in range(27)]]; return X_
def onfloor(P, z=None):
    z = F2 + .036 if z is None else z; return [Vector((p.x, p.y, max(p.z, z))) if abs(p.x - RX) > .20 else p for p in P]
def rope(s, tr, T):
    """rope = dict(spare = how much loose rope lies on the bedroom floor, end = "down" (goes on out of sight) | "mara" (her hands and twice around her waist) | "boiler" (only seen going that way), hands = the kid holds it too, slip = how far it has run)"""
    Q = s["rope"]; sp = kv(Q.get("spare", 0.), tr); sl = kv(Q.get("slip", 0.), tr); y = -.05; W_ = []; tight = kv(Q.get("tight", 0.), tr); sh_ = .012 * tight * math.sin(T * 47)
    hole = Vector((RX + sh_, y, F2 - .02)); end = Q.get("end", "down")
    if "Y" in s["act"] and Q.get("by", "Y") == "Y":
        r = who(s, "Y"); K_ = ring_(r, SIZE["Y"], 0); KNOT.lay(K_); w = r.waist_w + Vector((Q.get("side", 0), (.20 if Q.get("back") else -.17) * SIZE["Y"], 0)); W_ = [w]; y = .06 if Q.get("back") else y; hole.y = y
        if Q.get("hands"): H = sorted(r.hands_w, key=lambda q: -q.z); W_ = [w, w.lerp(H[0], .5) + Vector((.10, -.05, -.06))] + [h + Vector((0, -.05, 0)) for h in H]
    else: KNOT.lay([(0, 60, 0), (0, 60, .1)]); W_ = [Vector(Q["by"])] if not isinstance(Q.get("by"), str) else []
    a = W_[-1]; tail = [(0, 60, 0), (0, 60, .1)]
    if a.z > F2 + .10:  # above the bedroom floor: through the hole
        P = W_[:-1] + (onfloor(hang(a, hole, (hole - a).length + sp, 30)) if a.z < C2 + .3 else hang(a, hole, (hole - a).length + sp * .3, 30))
    else: P = W_[:]
    if Q.get("lie"):  # by day: loose on the floor in a soft curve, then over the edge of the hole
        L = [Vector((q[0], q[1], F2 + .036)) for q in Q["lie"]]; L = [L[0] * 2 - L[1]] + L + [L[-1] * 2 - L[-2]]; P = []
        for p0, p1, p2, p3 in zip(L, L[1:], L[2:], L[3:]): P += [.5 * (2 * p1 + (p2 - p0) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * u ** 3) for u in [j / 8 for j in range(8)]]
        e = L[-2]; P += [e, e + Vector((.05, 0, -.01)), e + Vector((.085, 0, -.06)), e + Vector((.10, .01, -.16)), e + Vector((.11, .02, -.5)), e + Vector((.12, .03, -1.2))]
    if end == "tie":  # afterwards: the same rope, now loose on the floor between the two of them
        m = who(s, "M"); R0, R1 = ring_(m, SIZE["M"], -.03), ring_(m, SIZE["M"], .05); LOOP.lay(R1 + R0); g0, g1 = Vector((a.x + .16, -.42, .036)), Vector((R1[19].x - .10, -.46, .036)); mid_ = [g0.lerp(g1, j / 16) + Vector((0, .07 * math.sin(j / 16 * PI * 3) - .06, 0)) for j in range(17)]; P = [a, a.lerp(g0, .6) + Vector((.02, -.05, -.06))] + mid_ + [g1.lerp(R1[19], .5) + Vector((0, -.05, -.03)), R1[19]]
    elif end == "mara":
        m = who(s, "M"); H = sorted(m.hands_w, key=lambda q: -q.z); g_ = Vector((0, -.05, 0)); P += [H[0] + g_, H[1] + g_]; R0, R1 = ring_(m, SIZE["M"], -.03), ring_(m, SIZE["M"], .05); P += [H[1].lerp(R1[20], .5) + g_, R1[20]]; LOOP.lay(R1 + R0); tail = hang(R0[8], Vector((R0[8].x + .75, -.25, .04)), 1.3, 14); tail = [Vector((p.x, p.y, max(p.z, .04))) for p in tail]
    else:
        LOOP.lay([(0, 60, 0), (0, 60, .1)])
        if end == "boiler": P += hang(P[-1], Vector((2.72, .55, .42)), (Vector((2.72, .55, .42)) - P[-1]).length + .35, 20)[1:]
        elif end == "cut": P += [Vector((a.x + .05 + .02 * math.sin(T), y, .6))]
        elif end != "none": P += [Vector((RX + sh_, y, -1.2))]
    ROPE.lay(P, slide=sl); HAIRL.lay(tail)
def bits(s, tr):
    """pieces that break off fly out and fall the normal way, down: (name, time, x, z, how hard, floor)"""
    nm, t0, x, z, k, fl = s["bits"]; R_ = random.Random(5); u = tr - t0
    for o in PROP[nm]:
        a, v, w, d = R_.uniform(-1, 1), R_.uniform(.2, 1), R_.uniform(-9, 9), R_.uniform(0, .12); q = u - d; hide(o, q < 0)
        if q < 0: continue
        vx, vz = a * k * 1.5, (v * 1.6 - .6) * k; zz = z + vz * q - 4.9 * q * q; tf = (vz + math.sqrt(max(0, vz * vz + 19.6 * (z - fl)))) / 9.8; q2 = min(q, tf); hide(o, q > tf + 1.6); o.matrix_world = Matrix.Translation((x + a * .5 + vx * q2, -.35 - .7 * v + .9 * (1 - v) * q2, max(fl + .03, zz))) @ Matrix.Rotation(w * q2, 4, "Y") @ Matrix.Rotation(w * .6 * q2, 4, "X") @ Matrix.Scale(.6 + v * .8, 4)
def props(s, tr, T):
    """(name, keys (t, x, y, z, turn y in degrees, size[, turn z])) or (name, "hand", person, which hand, (dx, dy, dz), turn[, size])"""
    for q in s.get("props", ()):
        nm = q[0]
        if q[1] == "hand": r = who(s, q[2]); m = Matrix.Translation(r.hands_w[q[3]] + Vector(q[4])) @ Matrix.Rotation(math.radians(kv(q[5], tr) + 6 * math.sin(T * 2.1)), 4, "Y") @ Matrix.Scale(q[6] if len(q) > 6 else 1, 4)
        elif q[1] == "waist": m = Matrix.Translation(who(s, q[2]).waist_w + Vector((0, -.17 * SIZE[q[2]], 0)))
        else:
            x, y, z, a, k = kv([(e[0], tuple(e[1:6])) for e in q[1]], tr); rest = a
            if len(q) > 2 and q[2] == "fall": t0, z0, z1, x, y, sp = q[3]; u = max(0, tr - t0); tf = math.sqrt(2 * (z0 - z1) / 9.8); b = u - tf; z = max(z1, z0 - 4.9 * u * u) if b < 0 else z1 + abs(math.sin(min(b * 9, PI))) * .16 * (b < .35); a = sp * min(u, tf); a = a if b < 0 else rest; [hide(o, u <= 0 or b > .02) for o in PROP[nm] if nm == "soup"]
            m = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(a), 4, "Y") @ Matrix.Scale(k, 4)
        if q[1] == "hand" and len(q) > 7: [hide(o, tr > q[7]) for o in PROP[nm]]   # only until then
        if len(q) > 2 and q[2] == "from": [hide(o, tr < q[3]) for o in PROP[nm]]   # only from then on
        for o in PROP[nm]: o.matrix_world = m @ REST[o]
def setframe(f):
    """f may be fractional"""
    s = next(q for q in reversed(SH) if q["f0"] <= f + 1e-6); vis(s); g = f - s["f0"]; tr = g / 30; T = tr + s["ph"]; A = look_at(s, tr); pos, tg, ln, ro = campose(s, f); ln *= float(os.environ.get("SH_LENS", 1)); ni = A[12]; out = s["set"] in ("out", "sky")
    CI[0].default_value = (*A[0], 1); CI[1].default_value = (*A[1], 1); bg.inputs[1].default_value = A[2]; st.inputs[1].default_value = clamp(ni * 2 - 1); SUN.data.energy = A[3]; SUN.data.color = A[4]; SUN.rotation_quaternion = Vector(A[5]).to_track_quat("-Z", "Y"); KEY.data.energy = A[6] * s.get("key_", 1); KEY.data.color = A[7]; mcol(GSM, A[9], 1); mcol(NIGHT, A[14], 1); mcol(WINL, tuple(mix(a, b, ni) for a, b in zip(lin("#5a6c9e"), lin("#ffbf55"))), mix(1, 1.05, ni)); mcol(WIN, tuple(mix(a, b, ni) for a, b in zip(lin("#33406e"), lin("#ffb850"))), 1); mcol(LGLASS, lin("#ffe6a0"), 1.5 if A[15] else .8); fl = 1 + .03 * math.sin(T * 7.3) + .02 * math.sin(T * 17)
    for q, on in zip(ROOM, s.get("lamps", (1, 1, 1, 1))): q.data.energy = A[13] * on * fl
    STREETL.data.energy = A[15] * (1 if s["set"] in ("out", "cut") else 0)
    if s["set"] in ("in", "cut"): set_clocks(kv(s.get("clock", 9.0), tr))
    d0 = A[5]; d = (d0[0] / -d0[2], d0[1] / -d0[2])
    for n in s["act"]:
        r = who(s, n); M_ = flym(s, n, tr); tn_ = s.get("tint", (1, 1, 1)); r.light(tuple(a * b for a, b in zip(A[8], tn_)), 1 if s.get("sun", d0[0]) > 0 else -1); r.rim = A[10]; r.rimk = A[11]; stand(r, g, pos, tg, M_)
        flat = abs(M_[0][0] - 1) < 1e-4; tw = TW[r.nm]; hide(tw, not flat or (s.get("fly") or {}).get(n) is not None and s.get("nogs", 1))
        if flat: F = r.root.translation.copy(); F.z = 0; put(tw, Matrix.Translation((0, 0, M_[2][3] + .004)) @ lay(F, r.cc, d, .9))
    if s.get("kit"): kitten(s, tr, T)
    if s.get("rope"): rope(s, tr, T)
    if s.get("bits"): bits(s, tr)
    if s.get("roof") == "crack": [hide(o, tr < s["hit"][0]) for o in SETS["crack"]]
    if s.get("props"): props(s, tr, T)
    if s.get("sweat"):  # drops that fly off the head, the way this person falls
        n, t0, t1 = s["sweat"]; r = who(s, n); h = r.head_w; k = SIZE[n]; sg = 1 if r.M[2][2] > 0 else -1
        for i, o in enumerate(SWT): v = ((tr - t0) * 1.5 + i * .37) % 1; on = t0 <= tr <= t1 and tr - t0 > i * .07; hide(o, not on); a = (.35 + .30 * (i % 4)) * (1 if i % 2 else -1); d_ = (.40 + .42 * v) * k; o.matrix_world = Matrix.LocRotScale(h + Vector((math.sin(a) * d_, -.12, sg * (math.cos(a) * d_ - .55 * v * v * k))), Quaternion((0, 1, 0), a if sg > 0 else PI - a), Vector((1, 1, 1)) * (.35 + .9 * math.sin(PI * v)))
    if s.get("puff"):  # drawn dust: round clouds that shoot out, slow down and shrink away; puffd = -1 hangs under a ceiling
        mcol(PUFM, lin(s.get("puffc", "#e6d8c4")), .9); Q_ = s["puff"]; m_ = 27 // len(Q_)
        for i, o in enumerate(PUFF):
            j = i // m_; ok = j < len(Q_); T0, x, y, z0, k = Q_[min(j, len(Q_) - 1)]; q = i % m_; v = (tr - T0) / (.42 + .20 * ((q * .37) % 1)); ok = ok and 0 <= v < 1; hide(o, not ok)
            if ok: a = q * 2.4 + j; e = 1 - (1 - v) ** 3; d = k * (.25 + .75 * ((q * .61) % 1)) * e; r = k * (.13 + .10 * ((q * .43) % 1)) * min(1, v * 9) * (1 - v) ** .7; o.matrix_world = TR((x + math.cos(a) * d, y + math.sin(a) * d * .45, z0 + s.get("puffd", 1) * (r * .5 + k * .32 * e * ((q * .29) % 1)))) @ Matrix.Diagonal((r, r, r * .86, 1))
    fo = s.get("focus")
    if isinstance(fo, str): fo = (who(s, fo).head_w - pos).length
    cam.dof.focus_distance = fo or (tg - pos).length; cam.dof.aperture_fstop = s.get("fstop", 3.2); co.location = pos; co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), ro); cam.lens = ln; cam.clip_end = 400
    KP = Vector((tg.x - 1.0, max(tg.y - 5.2, pos.y + .4), tg.z + 1.6)); KEY.location = KP; KEY.rotation_quaternion = (tg - KP).to_track_quat("-Z", "Y"); return s
def foot(s, n, g): F = frames(s, n); a = min(int(g), len(F) - 1); b = min(a + 1, len(F) - 1); return F[a][0].translation.lerp(F[b][0].translation, g - int(g))
WORK or os.makedirs(OUT, exist_ok=True); sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 96; t0 = time.time(); n = 0
import numpy as np
def shoot(f, path):
    s = next(q for q in reversed(SH) if q["f0"] <= f)
    if not s.get("blur") or (STILL and PCT < 60):
        setframe(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True); return
    acc = None; B = [max(s["f0"], min(s["f1"] - 1, f + o * float(s["blur"]))) for o in (-.23, -.14, -.05, .05, .14, .23)]
    for j, q in enumerate(B): setframe(q); tmp = path[:-4] + f"_s{j}.jpg"; sc.render.filepath = tmp; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(tmp); im.colorspace_settings.name = "Non-Color"; a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); acc = a if acc is None else acc + a; w, h = im.size; bpy.data.images.remove(im); os.remove(tmp)
    im = bpy.data.images.new("avg", w, h); im.colorspace_settings.name = "Non-Color"; im.pixels.foreach_set(acc / len(B)); im.filepath_raw = path; im.file_format = "JPEG"; im.save(quality=96); bpy.data.images.remove(im)
if WORK:
    """job: chunks [{id, key, dir, ticks per picture, pictures}], spp, sub (sharp pictures averaged for motion blur), sub_spp, shutter (ticks), run dir for the claims"""
    import OpenImageIO as oiio
    BYKEY = {s["key"]: s for s in SH}; sc.eevee.shadow_pool_size = str(JOB.get("pool", 1024)); sc.render.compositor_device = "GPU" if JOB.get("gpu_glare", 0) else "CPU"; sc.eevee.taa_render_samples = JOB["spp"]; sc.render.image_settings.quality = JOB.get("quality", 96); q0 = sc.render.image_settings; me = os.getpid(); n = 0; print("ready", f"{time.time() - t0:.1f}s", flush=True)
    def save(rgb, path): o = oiio.ImageOutput.create("x.jpg"); h, w = rgb.shape[:2]; sp = oiio.ImageSpec(w, h, 3, "uint8"); sp.attribute("CompressionQuality", JOB.get("quality", 96)); sp.attribute("jpeg:subsampling", "4:4:4"); o.open(path, sp); o.write_image(rgb); o.close()
    CLAY = bpy.data.materials.new("clay"); CLAY.diffuse_color = (.55, .56, .62, 1); CLAY.use_nodes = True; next(n for n in CLAY.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (.42, .44, .52, 1)
    def layer(s, tick, path, what):
        """pictures of the way there for the website: "set" = the place without people, "clay" = everybody in place without colour"""
        setframe(s["f0"] + tick); P_ = [o for n in s["act"] for o in who(s, n).objs] + list(TW.values()); was = [o.hide_render for o in P_]
        if what == "set": [setattr(o, "hide_render", True) for o in P_]
        else: bpy.context.view_layer.material_override = CLAY
        tmp = f"{path[:-4]}.{me}.part.jpg"; sc.render.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, path); bpy.context.view_layer.material_override = None; [setattr(o, "hide_render", w) for o, w in zip(P_, was)]
    def one(s, tick, path):
        tmp = f"{path[:-4]}.{me}.part.jpg"; k = JOB["sub"] if s.get("blur") else 1
        if k == 1: setframe(s["f0"] + tick); sc.render.filepath = tmp; bpy.ops.render.render(write_still=True)
        else:
            sc.eevee.taa_render_samples = JOB["sub_spp"]; q0.file_format = "BMP"; acc = None; W2 = JOB["shutter"] * float(s["blur"])
            for j in range(k):
                t = min(max(s["f0"] + tick + W2 * ((j + .5) / k - .5), s["f0"]), s["f1"] - .01); setframe(t); b = f"{path[:-4]}.{me}.bmp"; sc.render.filepath = b; bpy.ops.render.render(write_still=True); a = oiio.ImageBuf(b).get_pixels(oiio.UINT8); acc = a.astype(np.uint16) if acc is None else acc + a; os.remove(b)
            q0.file_format = "JPEG"; sc.eevee.taa_render_samples = JOB["spp"]; save(((acc + k // 2) // k).astype(np.uint8)[..., :3], tmp)
        os.replace(tmp, path)
    for c in JOB["chunks"]:
        try: os.close(os.open(f"{JOB['run']}/{c['id']}.claim", os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        s = BYKEY[c["key"]]
        for i in c["pictures"]:
            p = f"{c['dir']}/{i:05d}.jpg"
            if not os.path.exists(p): layer(s, i * c["step"], p, c["layer"]) if c.get("layer") else one(s, i * c["step"], p); n += 1
    print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True); sys.exit(0)
if STILL:
    ids = [i for i, s in enumerate(SH) if len(args) < 4 or args[3] == "all" or s["key"] in args[3].split(",")]; m = int(args[4]) if len(args) > 4 else 2; FR = [SH[i]["f0"] + round((SH[i]["f1"] - SH[i]["f0"] - 1) * (.5 if m == 1 else .04 + .92 * j / (m - 1))) for i in ids for j in range(m)]
else: FR = range(int(args[1]), min(int(args[2]), TOTAL), STEP)
print("ready", f"{time.time() - t0:.1f}s", flush=True)
for f in FR:
    path = f"{OUT}/f_{f:05d}.jpg"
    if os.path.exists(path) and os.path.getsize(path) > 4000: continue
    shoot(f, path); n += 1
print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True)
