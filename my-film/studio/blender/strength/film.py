"""Renderer of "What If You Had Superhuman Strength but Your Bones Stayed Normal?".  Shots in shots.py, sets and props in world.py, people in ../toon25.py, acting in ../motion.py.
  blender -b --factory-startup -P studio/blender/strength/film.py -- <out> data                               timeline, camera track and events for Remotion, motion audit
  ... -- <out> <first> <last> [scale%] [step]      frames (skips finished ones)
  ... -- <out> shots [scale%] [keys|all] [n]       n stills per shot
  ... -- <out.json> manifest                       every shot with its fingerprint, for the render cache (studio/render/render.py)
  ... -- <job.json> work                           render worker: takes chunks of frames until none are left
Time is counted in ticks of 1/30 s, whatever the frame rate: at 60 fps the pictures at tick 10 and 10.5 are both really drawn. All movement inside a shot depends only on the shot itself, so a shot can be cached.
Everything moves on every frame; shots with blur are rendered six times inside the shutter and averaged (blur=1 full shutter, .45 keeps faces readable)."""
import hashlib, importlib.util, json, math, os, sys, time, zlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..")]
from storykit import *
import storykit, motion
args = sys.argv[sys.argv.index("--") + 1:]; OUT, MODE = args[0], args[1]; DATA = MODE == "data"; MAN = MODE == "manifest"; WORK = MODE == "work"; JOB = json.load(open(OUT)) if WORK else {}; STILL = MODE == "shots"; PCT = int(args[2]) if STILL and len(args) > 2 else int(args[3]) if len(args) > 3 else JOB.get("scale", 100); STEP = int(args[4]) if not STILL and len(args) > 4 else 1
FD = os.path.join(HERE, "../../../src/films/strength"); SCR = json.load(open(f"{FD}/script.json", encoding="utf8"))["segments"]
if os.path.exists(f"{FD}/voice.json"): V = json.load(open(f"{FD}/voice.json"))
else:  # estimate until the voice exists
    V = {}
    for g in SCR:
        W_ = " ".join(g["lines"]).split(); t = 0; w = []
        for q in W_: w.append([q, round(t, 2)]); t += .16 + .035 * len(q) + (.35 if q[-1] in ".!?" else 0)
        V[g["id"]] = dict(dur=t, words=w, env=[.5] * int(t * 30 + 1), text=" ".join(W_))
WIDE = os.environ.get("SH_WIDE"); sc = setup("C:/Users/gabri/studio-cache" if WORK or MAN else OUT, 1000, (1920, 1080) if WIDE else (1080, 1920), "#8fc8f0", pct=PCT, samples=20); L.add_glare(threshold=.96, size=.6, strength=.42)
try: sc.eevee.shadow_pool_size = "1024"
except Exception as e: print("shadow pool", e)
import shots as SM
SM.poses(); SHOTS, GAP, HEAD, TAIL = SM.SHOTS, SM.GAP, SM.HEAD, SM.TAIL
LS = []; t = HEAD
for g in SCR:
    v = V[g["id"]]; t += GAP.get(g["id"], .25) if LS else 0; LS.append(dict(id=g["id"], r="narrator", e="calm", say=round(t * 30), n=math.ceil(v["dur"] * 30), env=motion.smooth_env(v["env"]), words=v["words"], t=v["text"])); t += v["dur"]
TOTAL = round((t + TAIL) * 30); LI = {l["id"]: l for l in LS}
def when(a):
    if a == 0: return 0
    i, w, o = a; l = LI[i]; f = l["say"]
    if w == ">": f += l["n"]
    elif w: C_ = [(q.strip(".,!?'\""), s) for q, s in l["words"]]; f += round((next((s for q, s in C_ if q == w), None) or next(s for q, s in C_ if q.startswith(w))) * 30)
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
LIVING = ()
SIZE = dict(Y=.95, G=.62)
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
    j = Vector((math.sin(tr * 71), 0, math.sin(tr * 87 + 1))) * b; return pos + w + j, tg + w * .4 + j * .5, ln, ro
PX = 2.35   # where the back wheel stands; the front bumper is then at x = 0
def carm(s, tr):
    """where the car is: car = dict(a=lift angle keys, x=shift keys, sh=trembling, r=when it stops)"""
    c = s.get("car") or {}; a = kv(c.get("a", 0.), tr); q = kv(c.get("sh", 0.), tr) if c.get("sh") else 0; a += q * (math.sin(tr * 41) + .6 * math.sin(tr * 67 + 1)); sq = kv(c.get("sq"), tr); a = max(0, a); gx, gz = -2.12, .27; b = a
    for _ in range(4): b -= (.30 - gx * math.sin(b) + (gz - .30) * math.cos(b) + gx * math.sin(a) - gz * math.cos(a)) / (-gx * math.cos(b) - (gz - .30) * math.sin(b))   # the nose is as high as the angle says, wherever the axle is
    dx = gx * math.cos(a) + gz * math.sin(a) - gx * math.cos(b) - (gz - .30) * math.sin(b)
    return Matrix.Translation((PX + kv(c.get("x"), tr) + dx, c.get("y", 0), .30)) @ Matrix.Rotation(b, 4, "Y") @ Matrix.Translation((0, 0, -.30)) @ Matrix.Diagonal((1, 1, 1 - sq, 1))   # turns around the back axle, so the tyre stays on the road
# where hands hold the car: flat on the grille between the lights, fingers under the lip of the bumper, under the floor, and one hand on the side we see
GR = dict(under=(-2.12, .26, .27), hood=(-2.38, .17, .82), bump=(-2.44, .27, .37), show=(-2.14, -.30, .25))
def jackm(s, tr):
    """the jack: pad height follows the car; the handle turns around the back of the trolley"""
    j = s["jack"]; x = kv(j.get("x", .28), tr); y = j.get("y", -.30); pad = max(.17, (carm(s, tr) @ Vector((x + .28 - PX, y, .235))).z) if j.get("on", 1) else kv(j.get("pad", .17), tr); h = kv(j.get("h", .6), tr); b = Vector((x - .24, y, .15)); d = Vector((-math.cos(h), 0, math.sin(h))); return x, y, pad, b, b + d * j.get("len", 1.05)
def grip_at(s, n, i, tr):
    """the world point this hand must hold now, or None"""
    w, kind = s["grab"][n][:2]
    if kind == "handle": e = jackm(s, tr)[4]; b = jackm(s, tr)[3]; return e.lerp(b, .05 + .13 * i)
    B = baked(s)[n]; fa = B[clamp(round(tr * 30), 0, len(B) - 1)]["fa"]; sd = 1 if math.cos(fa) >= 0 else -1   # hand 0 is the left hand: facing left it holds the -y side
    a, b, u = (*kind[:2], ss(clamp((tr - kind[2]) / (kind[3] - kind[2])))) if isinstance(kind, tuple) else (kind, kind, 0)   # ("bump", "under", .4, .8): the hands move from one to the other
    x, y, z = (mix(p, q, u) for p, q in zip(GR[a], GR[b])); return carm(s, tr) @ Vector((x, y * sd if i == 0 else -y * sd, z))
BK = {}
def baked(s):
    if s["key"] not in BK: BK[s["key"]] = motion.bake(dict(s, f1=s["f1"] + 1), zlib.crc32(s["key"].encode()) % 1000, lambda n, f: scl(s, n, f), LS, lambda n: {n}, lambda f: tuple(campose(s, f)[0])[:2], [], lambda *a: 0)
    return BK[s["key"]]
FL = {}
def fingerprint(s):
    """everything that can change the pictures of this shot, and nothing else: a word or a shot elsewhere must not cost a render"""
    H = lambda p: hashlib.sha1(open(os.path.join(HERE, p), "rb").read()).hexdigest(); names = {k[1] for q in s["act"].values() for k in q}; dark = set(LIVING) & set(s["act"]) or s.get("cast") or s.get("tieb") or s.get("tiew")
    d = dict(shot={k: v for k, v in s.items() if k not in ("at", "f0", "f1")}, n=s["f1"] - s["f0"], poses={n: (PO.get(n), SM.HP.get(n), n in SM.TEAR, n in motion.BUSY, n in motion.FAST) for n in sorted(names)}, code=[H(p) for p in ("film.py", "world.py", "../motion.py", "../storykit.py", "../toon25.py")] + ([H("../shadow25.py")] if dark else []), blender=bpy.app.version_string)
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
def frames(s, n):
    """root matrix and pose of an actor on every frame of the shot"""
    if (s["key"], n) not in FL:
        o = []; rn = (s.get("run") or {}).get(n); far = 0; last = None
        for g, q in enumerate(baked(s)[n]):
            tr = g / 30; z = kv((s.get("z") or {}).get(n), tr); k = scl(s, n, s["f0"] + g); p = q["p"]; far += math.dist(last, (q["x"], q["y"])) if last else 0; last = (q["x"], q["y"]); p = runcycle(p, rn, tr, far / k) if rn else p; p["hp"] = SM.HP.get(q["nm"]) or ("relax", "relax"); p["tear"] = q["nm"] in SM.TEAR; p["tilt"] = p.get("tilt", 0) + .5 * p.get("side", 0); o.append((Matrix.Translation((q["x"], q["y"], q["z"] + z + .022)) @ Matrix.Rotation(q["fa"], 4, "Z") @ Matrix.Scale(k, 4), p))
        if not rn and n not in s.get("stiff", ()): o = follow_through(o, .85)
        if n in s.get("grab", {}):  # these hands really hold something: they are moved onto it on every frame
            for g, (m, p) in enumerate(o):
                w = kv(s["grab"][n][0], g / 30, 1.); inv = m.inverted(); only = s["grab"][n][2] if len(s["grab"][n]) > 2 else (0, 1); H = list(p["hands"])
                for i in only: q = inv @ grip_at(s, n, i, g / 30); H[i] = tuple(mix(a, b, w) for a, b in zip(H[i], q))
                o[g] = (m, dict(p, hands=H))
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
    print("FILM", TOTAL, f"{TOTAL / 30:.1f}s", len(SH), "shots"); [print(i, s["key"], s["f0"], f"{(s['f1'] - s['f0']) / 30:.2f}s") for i, s in enumerate(SH)]; print(len(bad), "motion warnings"); [print("MOVE", q) for q in bad[:25]]; sys.exit(0)

from world import *
import numpy as np
from toon25 import Toon, LOOKS, LONG, spline, lerp2
LOOKS["you"] = dict(LOOKS["hero"], top="#3f8fd0", trim="#fff0d8", pants="#4a4568", cuff="#6a6490", shoe="#fff0dc", sole="#e2483c", scarf=None, bag=0)
LOOKS["girl"] = dict(LOOKS["sister"], top="#f2b52e", trim="#fff2d8", pants="#6a4a8a", shoe="#d9483a")
class Loaded(Toon):
    """a person who can be pressed together: press = how much shorter the back is now, marks = [(where, brightness 0..1, flare 0..1)] small lights on the body"""
    press, marks = 0, ()
    def joints(s):
        super().joints(); q = s.press
        if not q: return
        d = (s.neckW - s.root @ Vector(s.p["hip"])) * q; dx, dy = d.dot(s.r) / s.k, d.z / s.k; s.neckW = s.neckW - d; s.headP = s.headP - d; s.Np = (s.Np[0] - dx, s.Np[1] - dy, s.Np[2])
        s.arms = [[(a[0] - dx, a[1] - dy, a[2]), (b[0] - dx * .5, b[1] - dy * .5, b[2]), e] for a, b, e in s.arms]   # the shoulders sink, the hands stay on the metal
    def draw_torso(s):
        K = s.K; s.K = dict(K, **{k: K.get(k, v) * (1 + .75 * s.press) for k, v in dict(w1=.205, w2=.185, wm=.172).items()}) if s.press else K; super().draw_torso(); s.K = K   # shorter means thicker
    def build(s, warp=None):
        for wh, on, fl in s.marks:
            if on <= 0: continue
            g = 1 + .45 * fl; hot = lerp2(lin("#ff4a2e"), lin("#ffb03a"), .25 + .75 * fl)
            if wh[0] == "spine":   # one small bone of the back; they move closer together when the back is pressed
                x, y = s.B(s.ln * mix(.86, .06, wh[1]), s.wm * .42 * (-1 if s.fx < 0 else 1)); z = s.tz + .10; a = s.ax; w, h = .050 * g, .021 * g; P = lambda k: spline([(x + (-a.y * u * w + a.x * v * h) * k * on, y + (a.x * u * w + a.y * v * h) * k * on) for u, v in ((-1, 0), (-.8, .9), (0, .75), (.8, .9), (1, 0), (.8, -.9), (0, -.75), (-.8, -.9))], True, 3)
                s.add(P(1.30), z, s.col("!#3a0f1c")); s.add(P(1), z + .002, tuple(c * 1.15 for c in hot)); s.add(P(.5), z + .004, s.col("!#fff0b8", 1.1)); s.soft(x, y, z + .006, .13 * g, .085 * g, hot, (.25 + .45 * fl) * on)
            else:
                b = s.legs[wh[1]][1 if wh[0] == "knee" else 2]; x, y, z = (b[0] + .02 * s.fx, b[1], b[2] + .16) if wh[0] == "knee" else (b[0] + .05 * s.fx, b[1] + .055, b[2] + .10); q = .030 * g * on
                s.disc(x, y, z, q * 1.35, q * 1.35, "!#3a0f1c"); s.disc(x, y, z + .002, q, q, tuple(c * 1.15 for c in hot)); s.disc(x, y, z + .004, q * .5, q * .5, "!#fff0b8"); s.soft(x, y, z + .006, .12 * g, .12 * g, hot, (.28 + .5 * fl) * on)
        super().build(warp)
CAST = dict(Y=Loaded("Y", LOOKS["you"], 34),G=Toon("G", LOOKS["girl"], 61))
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
for n in ("street", "lab", "car"): SETS[n] = fuse(SETS[n])
KIT = {k: fuse(kids(v)) for k, v in KIT.items()}; KITO = [o for v in KIT.values() for o in v]
JK["base"] = fuse(kids(JK["base"]))
bpy.context.view_layer.update(); REST = {o: o.matrix_world.copy() for o in SETS["car"] + KITO + JK["base"]}
JKO = JK["base"] + kids(JK["arm"] + JK["pad"] + JK["bar"] + JK["grip"])
SUN = light("SUN", (-4, -7, 9), 2.6); KEY = light("AREA", (0, -1.5, 4), 100, 3); PT = light("POINT", (0, 0, 0), 0, col="#ffb050"); SUN.data.angle = .012; PT.data.shadow_soft_size = .08
for o in (SUN, KEY, PT): o.rotation_mode = "QUATERNION"
try:
    sc.eevee.use_raytracing = True; sc.eevee.use_fast_gi = True; sc.eevee.fast_gi_method = "AMBIENT_OCCLUSION_ONLY"; sc.eevee.fast_gi_distance = 1.4
except Exception as e: print("ao:", e)
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_width = cam.sensor_height = 36; cam.sensor_fit = "VERTICAL"; cam.dof.use_dof = True; cam.clip_end = 200; co.rotation_mode = "QUATERNION"
# ---- sky: gradient by direction, stars at night
wt = sc.world.node_tree; WN = wt.nodes; bg = WN["Background"]; tc = WN.new("ShaderNodeTexCoord"); sx = WN.new("ShaderNodeSeparateXYZ"); mr = WN.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -.02; mr.inputs[2].default_value = .55; mc = WN.new("ShaderNodeMix"); mc.data_type = "RGBA"; CI = [q for q in mc.inputs if q.type == "RGBA"]; vo = WN.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 46; lt = WN.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = .055; st = WN.new("ShaderNodeMath"); st.operation = "MULTIPLY"; ad = WN.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; AI = [q for q in ad.inputs if q.type == "RGBA"]; AI[1].default_value = (.9, .92, 1, 1); wl = wt.links
wl.new(tc.outputs["Generated"], sx.inputs[0]); wl.new(sx.outputs[2], mr.inputs[0]); wl.new(mr.outputs[0], mc.inputs[0]); wl.new(tc.outputs["Generated"], vo.inputs["Vector"]); wl.new(vo.outputs["Distance"], lt.inputs[0]); wl.new(lt.outputs[0], st.inputs[0]); wl.new(st.outputs[0], ad.inputs[0]); wl.new([q for q in mc.outputs if q.type == "RGBA"][0], AI[0]); wl.new([q for q in ad.outputs if q.type == "RGBA"][0], bg.inputs[0])
# look: sky low, sky high, sky strength, sun energy, colour, direction, key energy, colour, tint of people, ground shadow colour, rim colour, rim amount, night 0..1
LK = dict(
 gold=("#ffd08a", "#7a8fd0", .60, 3.3, "#ffd392", (.60, .52, -.62), 46, "#fff2e0", (1, .97, .93), "#4a3660", "#ffe6a8", .85, .25), dusk=("#ffa868", "#5a4a9a", .55, 2.6, "#ffb070", (.72, .42, -.50), 44, "#ffd8b8", (1, .92, .90), "#3c2a58", "#ffd090", 1.0, .75),
 lab=("#1c2f66", "#16264f", .5, 2.0, "#ffffff", (.35, .60, -.75), 60, "#dfe8ff", (1, 1, 1), "#101c40", "#9fd0ff", .8, 0))
def looks(k): a = LK[k]; return [lin(a[0]), lin(a[1]), a[2], a[3], lin(a[4]), a[5], a[6], lin(a[7]), a[8], lin(a[9]), lin(a[10]), a[11], a[12]]
def look_at(s, tr):
    if isinstance(s["look"], str): return looks(s["look"])
    a, b, t0, t1 = s["look"]; e = ss((tr - t0) / (t1 - t0)); return [mix(x, y, e) if isinstance(x, (int, float)) else tuple(mix(p, q, e) for p, q in zip(x, y)) for x, y in zip(looks(a), looks(b))]
def mcol(m, c, k): e = next(n for n in m.node_tree.nodes if n.type == "EMISSION"); e.inputs[0].default_value = (*c, 1); e.inputs[1].default_value = k
GSM = glow("groundsh", "#000000", 1); COLL = sc.collection; IN = {}; cur = [None]; TW = {}
for n, r in CAST.items():
    o = bpy.data.objects.new("tw_" + n, r.o.data); COLL.objects.link(o); o.visible_shadow = False; TW[n] = o
    for sl in o.material_slots: sl.link = "OBJECT"; sl.material = GSM
for o in ARRO + SWT: o.visible_shadow = False
PUFM = glow("puff", "#e8d3a4", 1); PUFF = []
for i in range(27):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=10, radius=1); o = bpy.context.object; o.data.materials.append(PUFM); o.visible_shadow = False
    for c in list(o.users_collection): c.objects.unlink(o)
    COLL.objects.link(o); PUFF.append(o)
SWO = kids(SWT); HOLD = bpy.data.objects.new("hold", None); COLL.objects.link(HOLD)
for g in (SETS["street"], SETS["lab"], SETS["car"], KITO, JKO, LABO, ARRO, SWO, PUFF, list(TW.values()), *[r.objs for r in CAST.values()]):
    for o in g: IN[o] = True
def vis(s):
    if cur[0] is s: return
    cur[0] = s; want = set(SETS[s["set"]])
    if s["set"] == "lab": want.update(LABO); want.update(SETS["car"])
    elif s.get("car", 1) is not None: want.update(SETS["car"])
    if s.get("kit"): want.update(KITO)
    if s.get("jack"): want.update(JKO)
    for a in s.get("arrows", ()): want.update(kids(ARR[a[0]]))
    if s.get("sweat"): want.update(SWO)
    if s.get("puff"): want.update(PUFF)
    for n in s["act"]: want.update(CAST[n].objs); CAST[n].prep(frames(s, n), (.35, 0)); want.add(TW[n]); CAST[n].hands = [None, None]
    for o, there in IN.items():
        w = o in want
        if w and not there: COLL.objects.link(o)
        elif there and not w: COLL.objects.unlink(o)
        IN[o] = w; o.hide_render = False
def foot(s, n, g): F = frames(s, n); a = min(int(g), len(F) - 1); b = min(a + 1, len(F) - 1); return F[a][0].translation.lerp(F[b][0].translation, g - int(g))
def put(o, m):
    if o.parent is not HOLD: o.parent = HOLD
    o.matrix_basis = Matrix.Identity(4); o.matrix_parent_inverse = m
def lay(F, c, d, u=1, eps=.03, k=.03):
    a = u * PI / 2; h = Vector((d[0] * math.sin(a), d[1] * math.sin(a), math.cos(a))); k = k * u; m = Matrix(((1, 0, h.x, 0), (0, 1, h.y, 0), (c.x * k, c.y * k, h.z, eps * u), (0, 0, 0, 1))); return TR(F) @ m @ TR(-F)
def kitten(s, tr, T):
    """kit = dict(p=position keys, a=facing keys (0 = looks at the camera, 1.57 = walks right), walk=1, k=size, look=head turn, mood)"""
    K = s["kit"]; p = Vector(kv(K["p"], tr) if isinstance(K["p"], list) else K["p"]); a = kv(K.get("a", 0.), tr); k = K.get("k", 1.25); w = kv(K.get("walk", 0.), tr); ph = T * 15
    if K.get("on"): r = CAST[K["on"]]; p = r.headP + Vector((0, -.08, .50 * r.k))  # sits on top of the head, a little in front so the drawn hair does not hide it
    if K.get("in"): r = CAST[K["in"]]; p = (r.hw[0] + r.hw[1]) / 2 + r.cc * .10 + Vector((0, 0, -.10 * k))
    M = TR(p + Vector((0, 0, .012 * w * abs(math.sin(ph))))) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Scale(k, 4); br = 1 + .02 * math.sin(T * 3.1); hd = TR((0, 0, .006 * math.sin(T * 3.1) + .008 * w * math.sin(ph * 2))) @ TR((0, 0, .26)) @ Matrix.Rotation(kv(K.get("look", 0.), tr) + .10 * math.sin(T * 1.3), 4, "Z") @ Matrix.Rotation(.10 * math.sin(T * .9 + 1) + kv(K.get("tilt", 0.), tr), 4, "Y") @ TR((0, 0, -.26)); bl = 1 if (T * .9) % 2.3 > .13 else .12
    sit = 1 - w
    for o in KIT["body"]: o.matrix_world = M @ Matrix.Rotation(-.10 * sit, 4, "X") @ Matrix.Diagonal((br, 1, br, 1)) @ REST[o]
    for o in KIT["head"]: o.matrix_world = M @ hd @ REST[o]
    for o in KIT["eyes"]: m = REST[o].copy(); c = m.translation.copy(); o.matrix_world = M @ hd @ TR(c) @ Matrix.Diagonal((1, 1, bl if not K.get("shut") else .12, 1)) @ TR(-c) @ m
    for i in range(4): q = math.sin(ph + (0 if i in (0, 3) else PI)); [setattr(o, "matrix_world", M @ TR((0, .05 * w * q, .035 * w * max(0, math.cos(ph + (0 if i in (0, 3) else PI))))) @ REST[o]) for o in KIT[f"leg{i}"]]
    for i in range(6): u = (i + 1) / 6; sw = .10 * math.sin(T * 3.4 - i * .5) * u; [setattr(o, "matrix_world", M @ TR((sw + .05 * u * (1 - w), .11 + .10 * math.sin(u * 1.6), .10 + .24 * u ** 1.4))) for o in KIT[f"tail{i}"]]
def lab(s, tr, T):
    """one big arm that holds the car. lab = dict(a=forearm angle keys, pull=muscle 0..1 keys, hot=how much the elbow glows)"""
    Q = s["lab"]; a = kv(Q.get("a", 0.), tr) + .012 * math.sin(T * 13) * kv(Q.get("sh", 1.), tr); pu = kv(Q.get("pull", .5), tr); fd, nn, H = pose_arm(a, pu)
    LABA["joint"][0].matrix_world = TR(EL + Vector((0, -.05, 0))) @ Matrix.Scale(1 + .10 * kv(Q.get("hot", 0.), tr) * math.sin(T * 11), 4)
    k = .44; sw = .05 * math.sin(T * 2.6); E = H + Vector((.36 * math.sin(sw), .05, -.38)); hy = nn * .225; between(LABA["bar"][0], H - hy, H + hy); between(LABA["rope"][0], H - hy, E)
    for o in SETS["car"]: o.matrix_world = TR(E) @ Matrix.Rotation(sw, 4, "Y") @ Matrix.Scale(k, 4) @ TR((.86, 0, -1.56)) @ REST[o]
def setframe(f):
    """f may be fractional"""
    s = next(q for q in reversed(SH) if q["f0"] <= f + 1e-6); vis(s); g = f - s["f0"]; tr = g / 30; T = tr + s["ph"]; A = look_at(s, tr); pos, tg, ln, ro = campose(s, f); ln *= float(os.environ.get("SH_LENS", 1)); tg = tg + Vector((float(os.environ.get("SH_X", 0)), 0, float(os.environ.get("SH_Z", 0)))); RT = {}; ni = A[12]
    CI[0].default_value = (*A[0], 1); CI[1].default_value = (*A[1], 1); bg.inputs[1].default_value = A[2]; st.inputs[1].default_value = clamp(ni * 2 - 1); SUN.data.energy = A[3]; SUN.data.color = A[4]; SUN.data.use_shadow = True; SUN.rotation_quaternion = Vector(A[5]).to_track_quat("-Z", "Y"); KEY.data.energy = A[6]; KEY.data.color = A[7]; PT.data.energy = 0; mcol(GSM, A[9], 1); mcol(WIN, tuple(mix(a, b, ni) for a, b in zip(lin("#33406e"), lin("#ffb850"))), 1); mcol(LGLASS, tuple(mix(a, b, ni) for a, b in zip(lin("#8a7a88"), lin("#ffe090"))), mix(1, 1.4, ni))
    d0 = A[5]; sl = kv(s.get("sl", 1), tr); d = (d0[0] / -d0[2] * sl, d0[1] / -d0[2] * sl); CM = carm(s, tr)
    for n in s["act"]:
        r = CAST[n]
        r.light(tuple(a * b for a, b in zip(A[8], s.get("tint", (1, 1, 1)))), 1 if s.get("sun", d0[0]) > 0 else -1); r.rim = A[10]; r.rimk = A[11]
        if n == "Y":  # load = dict(press=how much the back is squeezed, spine/knee/foot=when the weight arrives there)
            Q = s.get("load") or {}; r.press = kv(Q.get("press"), tr); r.marks = [(w, ss((tr - t) / .12), math.exp(-max(0, tr - t) * 3.2) + .22 * (.5 + .5 * math.sin((tr - t) * 9))) for w, t in ([(("spine", i / 4), Q["spine"] + i * .07) for i in range(5)] + [((k, i), Q[k]) for k in ("knee", "foot") for i in (0, 1)] if Q else ()) if tr > t]
        r.set(g, pos, tg); RT[n] = r.root; F = r.root.translation.copy(); F.z = 0
        if n in TW and n not in s.get("nogs", ()): put(TW[n], TR((0, 0, .004)) @ lay(F, r.cc, (lambda q: kv(q, tr) if isinstance(q, list) else q)((s.get("ldir") or {}).get(n, d))))
    if s["set"] == "lab": lab(s, tr, T)
    else:
        for o in SETS["car"]: o.matrix_world = CM @ REST[o]
    if s.get("kit"): kitten(s, tr, T)
    if s.get("jack"):
        x, y, pad, b, e = jackm(s, tr)
        for o in JK["base"]: o.matrix_world = TR((x, y, 0)) @ REST[o]
        t = Vector((x + .28, y, pad - .03)); between(JK["arm"][0], Vector((x - .16, y, .13)), t); JK["pad"][0].matrix_world = TR(t); between(JK["bar"][0], b, e); between(JK["grip"][0], b.lerp(e, .80), e)
    for a in s.get("arrows", ()):  # (name, times ((t, length), ...), start point or keys, direction (x, z), thickness)
        nm, L_, P_, D_, w = a; ln_ = kv(L_, tr); p0 = Vector(kv(P_, tr) if isinstance(P_, list) else P_); dv = Vector((D_[0], 0, D_[1])).normalized(); ln_ *= 1 + .045 * math.sin(T * 9); hl = min(.26 * w, ln_ * .6); sh, hd = ARR[nm]; q = Vector((0, 0, 1)).rotation_difference(dv); hide(sh, ln_ < .04); hide(hd, ln_ < .04)
        sh.matrix_world = Matrix.LocRotScale(p0 + dv * (ln_ - hl) / 2, q, (w, w, max(ln_ - hl, .01))); hd.matrix_world = Matrix.LocRotScale(p0 + dv * (ln_ - hl), q, (w, w, hl / .22))
    if s.get("sweat"):  # drops that fly off the head
        n, t0, t1 = s["sweat"]; h = CAST[n].headP; k = CAST[n].k
        for i, o in enumerate(SWT): v = ((tr - t0) * 1.5 + i * .37) % 1; on = t0 <= tr <= t1 and tr - t0 > i * .07; hide(o, not on); a = (.35 + .30 * (i % 4)) * (1 if i % 2 else -1); d_ = (.40 + .42 * v) * k; o.matrix_world = Matrix.LocRotScale(h + Vector((math.sin(a) * d_, -.12, math.cos(a) * d_ - .55 * v * v * k)), Quaternion((0, 1, 0), a), Vector((1, 1, 1)) * (.35 + .9 * math.sin(PI * v)))
    if s.get("puff"):  # drawn dust: round clouds that shoot out, slow down and shrink away
        mcol(PUFM, lin("#d8c6b4"), 1); Q_ = s["puff"]; m_ = 27 // len(Q_)
        for i, o in enumerate(PUFF):
            j = i // m_; ok = j < len(Q_); T0, x, y, z0, k = Q_[min(j, len(Q_) - 1)]; q = i % m_; v = (tr - T0) / (.42 + .20 * ((q * .37) % 1)); ok = ok and 0 <= v < 1; hide(o, not ok)
            if ok: a = q * 2.4 + j; e = 1 - (1 - v) ** 3; d = k * (.25 + .75 * ((q * .61) % 1)) * e; r = k * (.13 + .10 * ((q * .43) % 1)) * min(1, v * 9) * (1 - v) ** .7; o.matrix_world = TR((x + math.cos(a) * d, y + math.sin(a) * d * .45, max(r * .6, z0 + k * .32 * e * ((q * .29) % 1)))) @ Matrix.Diagonal((r, r, r * .86, 1))
    fo = s.get("focus")
    if isinstance(fo, list): fo = kv([(a, (CAST[n].headP - pos).length if isinstance(n, str) else n) for a, n in fo], tr)
    elif isinstance(fo, str): fo = (CAST[fo].headP - pos).length
    cam.dof.focus_distance = fo or (tg - pos).length; cam.dof.aperture_fstop = s.get("fstop", 1.6); co.location = pos; co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), ro); cam.lens = ln
    KP = Vector((tg.x - .4, tg.y - 2.6, tg.z + 2.4)); KEY.location = KP; KEY.rotation_quaternion = (tg - KP).to_track_quat("-Z", "Y"); return s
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
        setframe(s["f0"] + tick); P_ = [o for n in s["act"] for o in CAST[n].objs] + list(TW.values()); was = [o.hide_render for o in P_]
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
