"""Film engine for NEW Normal films (improved copy of base/).  Copy film.py, shots.py and world.py to studio/blender/<film>/ and change only shots.py and world.py; the film's texts live in src/films/<film>/.
  blender -b --factory-startup -P studio/blender/<film>/film.py -- <out> data            timeline, camera track, plan.json (for studio/tools/cuts.py) and a motion audit
  ... -- <out> shots [scale%] [keys|all] [n]        n stills per shot
  ... -- <out> <first> <last> [scale%] [step]       frames
  ... -- <out.json> probe                           is the camera inside something, does something hide a face
  ... -- <out.json> manifest | <job.json> work      used by studio/render/render.py
Time is counted in ticks of 1/30 s; at 60 fps tick 10 and 10.5 are both really drawn. A shot depends only on itself, so it can be cached.
New against base/film.py: people2.py (simple clean faces, clothes), acting2.py (weight, listening, contact, riding, arms that wash away cleanly), props2.py (things in hands, umbrella that finds its own place), camera2.py, places2.py.
Every improvement can be switched off in shots.py:  USE = dict(face=1, acting=1, contact=1, elbows=1)"""
import hashlib, importlib.util, json, math, os, sys, time, zlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..")]; FILM = os.path.basename(HERE); PLAIN = os.environ.get("PLAIN")
from storykit import *
import storykit, motion, cinema, acting2, props2
args = sys.argv[sys.argv.index("--") + 1:]; OUT, MODE = args[0], args[1]; DATA = MODE == "data"; MAN = MODE == "manifest"; WORK = MODE == "work"; PROBE = MODE == "probe"; JOB = json.load(open(OUT)) if WORK else {}; STILL = MODE == "shots"; PCT = 25 if PROBE else int(args[2]) if STILL and len(args) > 2 else int(args[3]) if len(args) > 3 else JOB.get("scale", 100); STEP = int(args[4]) if not STILL and len(args) > 4 else 1
FD = os.path.join(HERE, "../../../src/films", FILM); J_ = lambda p, d: json.load(open(f"{FD}/{p}", encoding="utf8")) if os.path.exists(f"{FD}/{p}") else d
SCR = J_("script.json", {}).get("segments", []); V = J_("voice.json", None)
if V is None:  # estimate until the voice exists
    V = {}
    for g in SCR:
        W_ = " ".join(g["lines"]).split(); t = 0; w = []
        for q in W_: w.append([q, round(t, 2)]); t += .16 + .035 * len(q) + (.35 if q[-1] in ".!?" else 0)
        V[g["id"]] = dict(dur=t, words=w, env=[.5] * int(t * 30 + 1), text=" ".join(W_))
WIDE = os.environ.get("SH_WIDE") or J_("render.json", {}).get("wide"); FRAME = (1920, 1080) if WIDE else (1080, 1920); sc = setup("C:/Users/gabri/studio-cache" if WORK or MAN or PROBE else OUT, 1000, FRAME, "#8fc8f0", pct=PCT, samples=20); L.add_glare(threshold=.96, size=.6, strength=.42)
import shots as SM
SM.poses(); SHOTS, GAP, HEAD, TAIL = SM.SHOTS, SM.GAP, SM.HEAD, SM.TAIL
LS = []; t = HEAD
for g in SCR:
    v = V[g["id"]]; t += GAP.get(g["id"], .25) if LS else 0; LS.append(dict(id=g["id"], r=g.get("role", "narrator"), e=g.get("mood", "calm"), say=round(t * 30), n=math.ceil(v["dur"] * 30), env=motion.smooth_env(v["env"]), words=v["words"], t=v["text"])); t += v["dur"]
TOTAL = round((t + TAIL) * 30) if SCR else round(SM.LENGTH * 30); LI = {l["id"]: l for l in LS}
def when(a):
    """a shot starts at a second (3.2) or on a word: (line, word, offset); word ">" is the end of the line, None its start"""
    if isinstance(a, (int, float)): return round(a * 30)
    i, w, o = a; l = LI[i]; f = l["say"]
    if w == ">": f += l["n"]
    elif w: C_ = [(q.strip(".,!?'\""), s) for q, s in l["words"]]; f += round((next((s for q, s in C_ if q == w), None) or next(s for q, s in C_ if q.startswith(w))) * 30)
    return f + round(o * 30)
SH = SHOTS
for s in SH: s["f0"] = when(s["at"]); s["ph"] = zlib.crc32(s["key"].encode()) % 997 / 10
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
LIVING = ()
SIZE = SM.SIZE   # how tall every person is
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
def oldcam(s, f):
    """camera (pos, target, lens, roll) at frame f: a smooth path through all keys, no jump at the cut"""
    K = s["cam"]; u = clamp((f - s["f0"]) / max(1, s["f1"] - s["f0"] - .5)); K = [k if len(k) > 4 else (*k, 0) for k in K]
    if len(K) == 1: p = K[0][1:]
    else:
        i = max([j for j in range(len(K) - 1) if K[j][0] <= u] or [0]); k0, k1 = K[i], K[i + 1]; e = clamp((u - k0[0]) / (k1[0] - k0[0])); e = (.45 * e + .55 * ss(e)) if len(K) == 2 else e; a, d = K[max(i - 1, 0)], K[min(i + 2, len(K) - 1)]
        def cr(x0, x1, x2, x3): return .5 * (2 * x1 + (x2 - x0) * e + (2 * x0 - 5 * x1 + 4 * x2 - x3) * e * e + (3 * x1 - x0 - 3 * x2 + x3) * e ** 3) if len(K) > 2 else mix(x1, x2, e)
        F = lambda j: (tuple(cr(*q) for q in zip(a[j], k0[j], k1[j], d[j])) if isinstance(k0[j], tuple) else cr(a[j], k0[j], k1[j], d[j])); p = tuple(F(j) for j in (1, 2, 3, 4))
    pos, tg, ln, ro = Vector(p[0]), Vector(p[1]), p[2], p[3]; h = s.get("hand", 1); t = (f - s["f0"]) / 30 + s["ph"]; w = Vector((math.sin(t * 1.9) + .5 * math.sin(t * 3.7 + 1), 0, math.sin(t * 2.3 + 2) + .5 * math.sin(t * 4.1))) * .009 * h; tr = (f - s["f0"]) / 30; b = 0
    for hx in s.get("hit", ()): b += (.085 * math.exp(-(tr - hx) * 8) if tr >= hx else 0) * s.get("hitk", 1)
    j = Vector((math.sin(tr * 71), 0, math.sin(tr * 87 + 1))) * b; return pos + w + j, tg + w * .4 + j * .5, ln, ro
for s in SH: s["act"] = {n: (k if s.get("noant") else anticipate(k)) for n, k in s["act"].items()}
for s in SH:
    if PLAIN: s["cam"] = s.pop("old"); continue
    assert isinstance(s["cam"], dict), f"shot {s['key']}: cam must be a move from cinema.py with why="
    s["old"] = None; s.setdefault("hand", s["cam"].get("hand", 0)); s.setdefault("still", ()); "focus" in s["cam"] and s.setdefault("focus", s["cam"]["focus"])
CTX = {}
def campose(s, f):
    """camera (position, target, lens, roll) at frame f"""
    if PLAIN: return oldcam(s, f)
    if s["key"] not in CTX: W = {n: cinema.where_from(k, lambda t, n=n: scl(s, n, s["f0"] + t * 30)) for n, k in s["act"].items()}; CTX[s["key"]] = dict(dur=max(1, s["f1"] - s["f0"] - .5) / 30, where=lambda n, t: W[n](t), memo={})
    tr = (f - s["f0"]) / 30; pos, tg, ln, ro = s["cam"]["fn"](CTX[s["key"]], tr); w = cinema.handheld(tr + s["ph"], s["hand"]) if s["hand"] else Vector(); b = sum(.085 * math.exp(-(tr - h) * 8) for h in s.get("hit", ()) if tr >= h) * s.get("hitk", 1); j = Vector((math.sin(tr * 71), 0, math.sin(tr * 87 + 1))) * b
    return pos + w + j, tg + w * .4 + j * .5, ln, ro
BK = {}
def baked(s):
    if s["key"] not in BK: BK[s["key"]] = motion.bake(dict(s, f1=s["f1"] + 1), zlib.crc32(s["key"].encode()) % 1000, lambda n, f: scl(s, n, f), LS, lambda n: {n}, lambda f: tuple(campose(s, f)[0])[:2], [], SM.seat)
    return BK[s["key"]]
FL = {}
def fingerprint(s):
    """everything that can change the pictures of this shot, and nothing else: a word or a shot elsewhere must not cost a render"""
    H = lambda p: hashlib.sha1(open(os.path.join(HERE, p), "rb").read()).hexdigest(); names = {k[1] for q in s["act"].values() for k in q}; path = [[round(x, 4) for x in (*p, *t, l, r)] for p, t, l, r in (campose(s, s["f0"] + g) for g in range(0, s["f1"] - s["f0"], 3))]
    d = dict(shot={k: v for k, v in s.items() if k not in ("at", "f0", "f1", "cam", "old", "later")}, path=path, plain=PLAIN, n=s["f1"] - s["f0"], poses={n: (PO.get(n), SM.HP.get(n), n in SM.TEAR, n in motion.BUSY, n in motion.FAST) for n in sorted(names)}, code=[H(p) for p in ("film.py", "world.py", *(f"../{q}.py" for q in ("lib", "cinema", "motion", "storykit", "toon25", "toonrig", "paint", "people2", "acting2", "props2", "camera2", "places2")), *sorted(f"../rooms/{q}" for q in os.listdir(os.path.join(HERE, "../rooms")) if q.endswith(".py")))], blender=bpy.app.version_string)
    return hashlib.sha1(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:12]
if MAN: json.dump(dict(total=TOTAL, shots=[dict(k=s["key"], f=s["f0"], d=s["f1"] - s["f0"], fp=fingerprint(s), blur=s.get("blur", 0), people=len(s["act"])) for s in SH]), open(OUT, "w"), indent=1); print("MANIFEST", TOTAL, len(SH)); sys.exit(0)
def runcycle(p, rn, tr, far):
    """a real run on top of any pose: the phase follows the distance, so the foot on the ground stays where it is"""
    e = ss((tr - rn[0] + .06) / .12) * ss((rn[1] + .10 - tr) / .12)
    if e <= 0: return p
    a = 2 * PI * far / 1.9 + .6; q = dict(p); F_, H_ = [], []; m = lambda u, v: tuple(mix(x, y, e) for x, y in zip(u, v))
    for i, sd in enumerate((1, -1)): w = a + PI * i; F_.append(m(p["feet"][i], (.48 * math.cos(w) - .04, .10 * sd, .36 * max(0, -math.sin(w))))); H_.append(m(p["hands"][i], (.12 - .44 * math.cos(w), .30 * sd, 1.14 - .22 * math.cos(w))))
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
def headp(m, p): return m @ (Vector(p["hip"]) + Vector((math.sin(p.get("lean", 0)), math.sin(p.get("side", 0)), math.cos(p.get("lean", 0)))).normalized() * .86)
USE = dict(dict(face=1, acting=1, contact=1, elbows=1), **getattr(SM, "USE", {}))
def solo(s, n):
    """one person alone: walk, pose, life in the body"""
    o = []; rn = (s.get("run") or {}).get(n); far = 0; last = None
    for g, q in enumerate(baked(s)[n]):
        tr = g / 30; z = kv((s.get("z") or {}).get(n), tr); k = scl(s, n, s["f0"] + g); p = q["p"]; far += math.dist(last, (q["x"], q["y"])) if last else 0; last = (q["x"], q["y"]); p = runcycle(p, rn, tr, far / k) if rn else p; p["hp"] = SM.HP.get(q["nm"]) or ("relax", "relax"); p["tear"] = q["nm"] in SM.TEAR; p["tilt"] = p.get("tilt", 0) + .5 * p.get("side", 0); o.append((Matrix.Translation((q["x"], q["y"], q["z"] + z + .022)) @ Matrix.Rotation(q["fa"], 4, "Z") @ Matrix.Scale(k, 4), dict({k_: v for k_, v in PO[q["nm"]].items() if k_ in acting2.MOUTH} if q["nm"] in PO else {}, **p)))
    if USE["acting"] and not PLAIN and n not in s.get("stiff", ()): o = acting2.enliven(o, zlib.crc32((s["key"] + n).encode()) % 9973, still=n in s["still"], amount=s.get("life", 1.))
    if not rn and n not in s.get("stiff", ()): o = follow_through(o, .85)
    if n in s.get("shiver", {}): a = s["shiver"][n]; o = [(m, dict(p, hands=[tuple(c + a * math.sin(g * 2.1 + i * 1.7 + j * 2.3) for j, c in enumerate(h)) for i, h in enumerate(p["hands"])], lean=p.get("lean", 0) + a * .8 * math.sin(g * 1.7))) for g, (m, p) in enumerate(o)]
    return acting2.soft(o)
def frames(s, n):
    """root matrix and pose of an actor on every frame of the shot. Order: every body alone -> hands on things and people -> eyes (they look at the finished heads) -> hit-stop"""
    if (s["key"], n) not in FL:
        A = {q: solo(s, q) for q in s["act"]}
        if USE["contact"] and not PLAIN: A = acting2.rides(A, s); A = props2.plan(A, s, kv, lambda g: campose(s, s["f0"] + g)); A = props2.close(acting2.contact(A, s, kv), s)
        for q in A:
            o = A[q]; fc, ey = (s.get("face") or {}).get(q, ()), (s.get("eyes") or {}).get(q, ())
            if (fc or ey) and not PLAIN:
                def target(w, g): return Vector(w) if not isinstance(w, str) else headp(*A[w][min(g, len(A[w]) - 1)]) if w in A else Vector(campose(s, s["f0"] + g)[0])   # "camera" = straight at the viewer
                o = cinema.act_face(o, fc, ey, target, None if s.get("nocheat") else lambda g: campose(s, s["f0"] + g)[0])
            if not PLAIN: o = cinema.steady_view(o, lambda g: campose(s, s["f0"] + g)[:2])
            st = lambda g: g - sum(clamp(g - t0 * 30, 0, d) for t0, d in s.get("stop", ())); FL[(s["key"], q)] = [o[clamp(round(st(g)), 0, len(o) - 1)] for g in range(len(o))]   # hit-stop: on a big blow everybody holds still for a moment
    return FL[(s["key"], n)]
def onscreen(P, c):
    """world point -> x 0..1 from the left, y 0..1 from the top, distance"""
    q = (c[1] - c[0]).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), c[3]); v = q.inverted() @ (P - c[0]); d = -v.z
    if d < .05: return None
    k = c[2] / 36 / d; return round(.5 + v.x * k * FRAME[1] / FRAME[0], 3), round(.5 - v.y * k, 3), round(d, 3)
if DATA:
    bad = []; C = []; steps = []; PLAN = []
    for h in range(TOTAL * 2): f = h / 2; s = next(q for q in reversed(SH) if q["f0"] <= f); p, tg, ln, ro = campose(s, f); q = (tg - p).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), ro); r = Quaternion((1, 0, 0), -PI / 2) @ q; C.append([round(x, 4) for x in (p.x, p.z, -p.y, r.x, r.y, r.z, r.w, 2 * math.degrees(math.atan(18 / ln)))])
    for i, s in enumerate(SH):
        B = baked(s); N = s["f1"] - s["f0"]; P_ = dict(k=s["key"], f=s["f0"], d=N, set=s["set"], look=s["look"], later=s.get("later"), move=s["cam"]["move"] if not PLAIN else None, why=s["cam"]["why"] if not PLAIN else None, holds=s.get("holds"), idea=s.get("idea"), cam=[], people={n: [] for n in s["act"]}, views={n: cinema.view_changes(frames(s, n), lambda g: campose(s, s["f0"] + g)[:2]) for n in s["act"]}, face=sorted(s.get("face") or {}), eyes=sorted(s.get("eyes") or {}), subject=s.get("focus") if isinstance(s.get("focus"), str) else None); PLAN.append(P_)
        for g in (0, N // 2, N - 1):
            c = campose(s, s["f0"] + g); P_["cam"].append([[round(x, 3) for x in c[0]], [round(x, 3) for x in c[1]], round(c[2], 2)])
            for n in s["act"]: m, p = frames(s, n)[g]; h_ = headp(m, p); v = onscreen(h_, c); fw = m.to_3x3() @ Vector((1, 0, 0)); P_["people"][n].append(dict(x=round(m.translation.x, 3), y=round(m.translation.y, 3), z=round(m.translation.z, 3), face=round(math.degrees(math.atan2(fw.y, fw.x))), at=v, r=round(.32 * m.to_scale().x * c[2] / 36 / v[2], 4) if v else None, pose=B[n][g]["nm"], hip=round(p["hip"][2], 2)))
        for n, keys in s["act"].items():
            if not s.get("raw"):
                pl = motion.Plan(keys, lambda t, n=n: scl(s, n, s["f0"]), lambda nm, k: 0, None); steps += [s["f0"] + round(q[1] * 30) for a in (0, 1) for q in pl.steps[a] if q[4] and s["f0"] + q[1] * 30 < s["f1"]]
            fr = B[n]
            for g in range(1, len(fr)):
                a, b = fr[g - 1], fr[g]; dh = max(math.dist(a["p"]["hands"][q], b["p"]["hands"][q]) for q in (0, 1)); dr = math.dist((a["x"], a["y"]), (b["x"], b["y"]))
                if dh > .34 or dr > .26: bad.append(f"{s['key']} {n} f{g} hand {dh:.2f} body {dr:.2f} {b['nm']}")
                if not s.get("raw"):  # planted feet must not slide
                    for q in (0, 1):
                        A, Z = [frames(s, n)[h][0] @ Vector(frames(s, n)[h][1]["feet"][q]) for h in (g - 1, g)]
                        if A.z < .012 and Z.z < .012 and (A - Z).length > .022: bad.append(f"{s['key']} {n} f{g} foot slides {(A - Z).length:.3f}")
    os.makedirs(FD, exist_ok=True); json.dump(dict(total=TOTAL, shots=[dict(k=s["key"], f=s["f0"], d=s["f1"] - s["f0"], set=s["set"], look=s["look"] if isinstance(s["look"], str) else s["look"][1], hit=[s["f0"] + round(h * 30) for h in s.get("hit", ())]) for s in SH], lines=[dict(id=l["id"], f=l["say"], n=l["n"], t=l["t"], words=l["words"]) for l in LS], steps=sorted(set(steps)), fx=[dict(e, f=next(s["f0"] for s in SH if s["key"] == e["s"]) + round(e["t"] * 30)) for e in SM.EVENTS]), open(f"{FD}/film.json", "w")); json.dump(C, open(f"{FD}/camera.json", "w")); json.dump(dict(wide=bool(WIDE), shots=PLAN), open(f"{FD}/plan.json", "w"), indent=1)
    print("FILM", TOTAL, f"{TOTAL / 30:.1f}s", len(SH), "shots"); [print(i, s["key"], s["f0"], f"{(s['f1'] - s['f0']) / 30:.2f}s", "" if PLAIN else f"{s['cam']['move']}: {s['cam']['why']}") for i, s in enumerate(SH)]; print(len(bad), "motion warnings"); [print("MOVE", q) for q in bad[:25]]; sys.exit(0)

import world as WD
from world import *
import numpy as np
import toon25
from toon25 import Toon
from people2 import Simple
class Alive:
    def prep(s, frames, wind=(.25, 0)):
        super().prep(frames, wind)
        if not PLAIN: s.blink = cinema.blinks(frames, s.off + len(frames))
class Old(Alive, Toon): pass
class New(Alive, Simple): pass
def Person(n, look, off): return (New if USE["face"] and (look.get("wear") or look.get("skull") == "round") else Old)(n, look, off)   # a look without wear= is drawn exactly as before
CAST = {n: Person(n, k, o) for n, (k, o) in WD.CAST.items()}
def merge(name):
    fix = set(kids(WD.MOVING.get(name, []))) | set(getattr(WD, 'FRONT', ())); front = [o for o in SETS[name] if o in set(getattr(WD, 'FRONT', ()))]; SETS[name] = [o for o in SETS[name] if o not in fix]; os_ = [o for o in SETS[name] if o.type == "MESH"]; bpy.context.view_layer.update(); mw = {o: o.matrix_world.copy() for o in os_}
    for o in os_: o.parent = None; o.matrix_world = mw[o]
    bpy.context.view_layer.update(); keep = [o for o in SETS[name] if o.type != "MESH"]
    for grp in ([o for o in os_ if o.visible_shadow], [o for o in os_ if not o.visible_shadow]):
        if len(grp) > 1:
            with bpy.context.temp_override(active_object=grp[0], object=grp[0], selected_objects=grp, selected_editable_objects=grp): bpy.ops.object.join()
        keep += grp[:1]
    SETS[name] = keep + front
for n in list(SETS): merge(n)
for n in SETS: SETS[n] += kids(WD.MOVING.get(n, []))
PROPS = props2.build(SH, WD)   # {name: objects} of all things that people hold in this film
SUN = light("SUN", (-4, -7, 9), 2.6); KEY = light("AREA", (0, -1.5, 4), 100, 3); SUN.data.angle = .012
for o in (SUN, KEY): o.rotation_mode = "QUATERNION"
E_ = sc.eevee; E_.shadow_pool_size = "1024"; E_.use_raytracing = True; E_.use_fast_gi = True; E_.fast_gi_method = "AMBIENT_OCCLUSION_ONLY"; E_.fast_gi_distance = 1.4
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_width = cam.sensor_height = 36; cam.sensor_fit = "VERTICAL"; cam.dof.use_dof = True; cam.clip_end = 200; cam.clip_start = .05; co.rotation_mode = "QUATERNION"
LIT = [] if PLAIN else cinema.lit_people([toon25.shared("solid")]); GR = None if PLAIN else cinema.grade(*WD.GRADE)
# ---- sky: gradient by direction, stars at night
wt = sc.world.node_tree; WN = wt.nodes; bg = WN["Background"]; tc = WN.new("ShaderNodeTexCoord"); sx = WN.new("ShaderNodeSeparateXYZ"); mr = WN.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -.02; mr.inputs[2].default_value = .55; mc = WN.new("ShaderNodeMix"); mc.data_type = "RGBA"; CI = [q for q in mc.inputs if q.type == "RGBA"]; vo = WN.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 46; lt = WN.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = .055; st = WN.new("ShaderNodeMath"); st.operation = "MULTIPLY"; ad = WN.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; AI = [q for q in ad.inputs if q.type == "RGBA"]; AI[1].default_value = (.9, .92, 1, 1); wl = wt.links
wl.new(tc.outputs["Generated"], sx.inputs[0]); wl.new(sx.outputs[2], mr.inputs[0]); wl.new(mr.outputs[0], mc.inputs[0]); wl.new(tc.outputs["Generated"], vo.inputs["Vector"]); wl.new(vo.outputs["Distance"], lt.inputs[0]); wl.new(lt.outputs[0], st.inputs[0]); wl.new(st.outputs[0], ad.inputs[0]); wl.new([q for q in mc.outputs if q.type == "RGBA"][0], AI[0]); wl.new([q for q in ad.outputs if q.type == "RGBA"][0], bg.inputs[0])
def looks(k): a = WD.LOOKS[k]; return [lin(a["low"]), lin(a["high"]), a["sky"], a["sun"], lin(a["suncol"]), a["dir"], a["key"], lin(a["keycol"]), a["tint"], lin(a["ground"]), lin(a["rim"]), a["rimk"], a["night"], *a.get("lit", (.85, 1., .3))]
def look_at(s, tr):
    if isinstance(s["look"], str): return looks(s["look"])
    a, b, t0, t1 = s["look"]; e = ss((tr - t0) / (t1 - t0)); return [mix(x, y, e) if isinstance(x, (int, float)) else tuple(mix(p, q, e) for p, q in zip(x, y)) for x, y in zip(looks(a), looks(b))]
def mcol(m, c, k): e = next(n for n in m.node_tree.nodes if n.type == "EMISSION"); e.inputs[0].default_value = (*c, 1); e.inputs[1].default_value = k
GSM = glow("groundsh", "#000000", 1); COLL = sc.collection; IN = {}; cur = [None]; TW = {}
for n, r in CAST.items():   # the shadow on the ground: the same drawing, laid flat away from the light
    o = bpy.data.objects.new("tw_" + n, r.o.data); COLL.objects.link(o); o.visible_shadow = False; TW[n] = o
    for sl in o.material_slots: sl.link = "OBJECT"; sl.material = GSM
PUFM = glow("puff", "#e8d3a4", 1); PUFF = []
for i in range(27):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=10, radius=1); o = bpy.context.object; o.data.materials.append(PUFM); o.visible_shadow = False
    for c in list(o.users_collection): c.objects.unlink(o)
    COLL.objects.link(o); PUFF.append(o)
HOLD = bpy.data.objects.new("hold", None); COLL.objects.link(HOLD); AIR = [] if PLAIN else getattr(WD, "AIR", [])
if PLAIN: [bpy.data.objects.remove(o) for v in getattr(WD, "AIR", {}).values() for o in v]
for g in (*SETS.values(), *PROPS.values(), PUFF, list(TW.values()), *(AIR.values() if AIR else ()), *[r.objs for r in CAST.values()]):
    for o in g: IN[o] = True
bpy.context.view_layer.update()
def vis(s):
    if cur[0] is s: return
    cur[0] = s; want = set(SETS[s["set"]]) - set(s.get("without", ()))
    if AIR: want.update(AIR.get(s["set"], ()))
    if s.get("puff"): want.update(PUFF)
    for q in props2.used(s): want.update(PROPS[q])
    for n in s["act"]:
        want.update(CAST[n].objs); CAST[n].prep(frames(s, n), WD.WIND.get(s["set"], (.1, 0)))
        if n not in s.get("nogs", ()): want.add(TW[n])
        CAST[n].hands = [None, None]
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
def OTHERS(s, n, g):
    """heads of the others: elbows stay out of their hair"""
    o = []; i = min(int(g), s["f1"] - s["f0"] - 1)
    for q in s["act"]:
        if q != n: F = frames(s, q); a, b = headp(*F[i]), headp(*F[min(i + 1, len(F) - 1)]); o.append((a.lerp(b, g - int(g)), .33 * CAST[q].K.get("head", 1.) * F[i][0].to_scale().x))
    return o
def setframe(f):
    """f may be fractional"""
    s = next(q for q in reversed(SH) if q["f0"] <= f + 1e-6); vis(s); g = f - s["f0"]; tr = g / 30; T = tr + s["ph"]; A = look_at(s, tr); pos, tg, ln, ro = campose(s, f); ni = A[12]
    CI[0].default_value = (*A[0], 1); CI[1].default_value = (*A[1], 1); bg.inputs[1].default_value = A[2]; st.inputs[1].default_value = clamp(ni * 2 - 1); SUN.data.energy = A[3]; SUN.data.color = A[4]; SUN.rotation_quaternion = Vector(A[5]).to_track_quat("-Z", "Y"); KEY.data.energy = A[6]; KEY.data.color = A[7]; mcol(GSM, A[9], 1)
    for v in LIT:
        for q, x in zip(v, A[13:16]): q.default_value = x
        v[3].default_value = Vector(A[5]).normalized() * -.9 + Vector((0, 0, .25))
    d0 = A[5]; sl = kv(s.get("sl", 1), tr); d = (d0[0] / -d0[2] * sl, d0[1] / -d0[2] * sl)
    for n in s["act"]:
        r = CAST[n]; r.light(tuple(a * b for a, b in zip(A[8], s.get("tint", (1, 1, 1)))), 1 if s.get("sun", d0[0]) > 0 else -1); r.rim = A[10]; r.rimk = A[11]; r.others = OTHERS(s, n, g) if USE["elbows"] else []; r.set(g, pos, tg); F = r.root.translation.copy(); F.z = 0
        if n not in s.get("nogs", ()): put(TW[n], TR((0, 0, .004)) @ lay(F, r.cc, (lambda q: kv(q, tr) if isinstance(q, list) else q)((s.get("ldir") or {}).get(n, d))))
    WD.move(s, tr, T, ni, CAST, kv); props2.show(s, g, CAST, frames, kv, headp, pos, tg); hasattr(WD, "late") and WD.late(s, tr, pos, tg)
    if s.get("puff"):  # drawn dust: round clouds that shoot out, slow down and shrink away
        mcol(PUFM, lin(WD.DUST.get(s["look"] if isinstance(s["look"], str) else s["look"][1], "#ecd9ae")), 1); Q_ = s["puff"]; m_ = 27 // len(Q_)
        for i, o in enumerate(PUFF):
            j = i // m_; ok = j < len(Q_); T0, x, y, z0, k = Q_[min(j, len(Q_) - 1)]; q = i % m_; v = (tr - T0) / (.42 + .20 * ((q * .37) % 1)); ok = ok and 0 <= v < 1; hide(o, not ok)
            if ok: a = q * 2.4 + j; e = 1 - (1 - v) ** 3; dd = k * (.25 + .75 * ((q * .61) % 1)) * e; r = k * (.13 + .10 * ((q * .43) % 1)) * min(1, v * 9) * (1 - v) ** .7; o.matrix_world = TR((x + math.cos(a) * dd, y + math.sin(a) * dd * .45, max(r * .6, z0 + k * .32 * e * ((q * .29) % 1)))) @ Matrix.Diagonal((r, r, r * .86, 1))
    fo = s.get("focus"); D_ = lambda n: (CAST[n].headP - pos).length if isinstance(n, str) else (Vector(n) - pos).length if isinstance(n, tuple) else n
    if isinstance(fo, list): fo = kv([(a, D_(n)) for a, n in fo], tr)
    elif fo: fo = D_(fo)
    cam.dof.focus_distance = fo or (tg - pos).length; cam.dof.aperture_fstop = s.get("fstop", 1.6); co.location = pos; co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), ro); cam.lens = ln
    KP = Vector((tg.x - .4, tg.y - 2.6, tg.z + 2.4)); KEY.location = KP; KEY.rotation_quaternion = (tg - KP).to_track_quat("-Z", "Y"); return s
if PROBE:
    X = []; own = {o.name for r in CAST.values() for o in r.objs} | {o.name for v in PROPS.values() for o in v} | {o.name for o in (*TW.values(), *PUFF)} | {o.name for v in (AIR.values() if AIR else ()) for o in v}; FG = {o.name for o in getattr(WD, "FRONT", ())}
    for s in SH:
        N = s["f1"] - s["f0"]; T_ = sorted({0, N // 4, N // 2, 3 * N // 4, N - 1}); near = []; hid = {}
        for g in T_:
            setframe(s["f0"] + g); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); p = co.location.copy()
            for a in range(26):  # is a wall right at the lens?
                z = 1 - 2 * (a + .5) / 26; r = math.sqrt(1 - z * z); hit, loc, _n, _i, ob, _m = sc.ray_cast(dg, p, Vector((r * math.cos(a * 2.4), r * math.sin(a * 2.4), z)), distance=.12)
                if hit and ob.name not in own: near.append((g, ob.name)); break
            for n in s["act"]:
                h = CAST[n].headP; v = onscreen(h, campose(s, s["f0"] + g))
                if not v or not (0 < v[0] < 1 and 0 < v[1] < 1): continue
                hit, loc, _n, _i, ob, _m = sc.ray_cast(dg, p + (h - p).normalized() * .06, (h - p).normalized(), distance=(h - p).length - .4)
                if hit and ob.name not in own and ob.name not in FG: hid.setdefault(n, []).append((g, ob.name))
        X.append(dict(k=s["key"], inside=near, hidden=hid, looks=len(T_)))
    json.dump(X, open(OUT, "w")); print("PROBE", len(X), "shots,", sum(bool(x["inside"]) for x in X), "with the camera in something,", sum(any(len(v) > 2 for v in x["hidden"].values()) for x in X), "with a hidden face"); sys.exit(0)
WORK or os.makedirs(OUT, exist_ok=True); sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 96; t0 = time.time(); n = 0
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
    BYKEY = {s["key"]: s for s in SH}; E_.shadow_pool_size = str(JOB.get("pool", 1024)); sc.render.compositor_device = "GPU" if JOB.get("gpu_glare", 0) else "CPU"; sc.eevee.taa_render_samples = JOB["spp"]; sc.render.image_settings.quality = JOB.get("quality", 96); q0 = sc.render.image_settings; me = os.getpid(); n = 0; print("ready", f"{time.time() - t0:.1f}s", flush=True)
    def save(rgb, path): o = oiio.ImageOutput.create("x.jpg"); h, w = rgb.shape[:2]; sp = oiio.ImageSpec(w, h, 3, "uint8"); sp.attribute("CompressionQuality", JOB.get("quality", 96)); sp.attribute("jpeg:subsampling", "4:4:4"); o.open(path, sp); o.write_image(rgb); o.close()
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
            if not os.path.exists(p): one(s, i * c["step"], p); n += 1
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
