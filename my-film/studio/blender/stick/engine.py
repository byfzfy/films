"""Film engine of the Stickman style: cinematic 3D stick figures (real skeleton, ink line) in modelled places, drawn with Blender. Sisters: base/film.py (Normal), blocky/engine.py (Roblox Style). Same files, same commands, same camera (cinema.py), so rendering, editing, checks and Live Studio work the same way.
A film is a folder studio/blender/<film>/ with film.py (3 lines, copy stickdemo/film.py), shots.py (what happens) and world.py (people and places).   blender -b --factory-startup -P studio/blender/<film>/film.py -- ...
  <out> data                          timeline, camera track, plan.json, positions for the labels, and a movement audit
  <out> shots [scale%] [keys|all] [n] n stills per scene        <out> <first> <last> [scale%] [step]   single pictures
  <out.json> probe | <out.json> manifest | <job.json> work      used by the checks and by studio/render/render.py
Time is counted in ticks of 1/30 s and may be fractional. Every picture depends only on its own scene and time.
A scene (dict): at, key, set, cam, why it is there, act={person: [(second he sets off, movement, x, y, degrees[, seconds to get there]), ...]}  (movements: stick_acts.py)  and if needed
  look="night"          mood of the place (default: the place's own first mood)      fstop, focus, blur=1 (motion blur), hand
  gait={P: "sneak"}     walk run sprint sneak trudge march limp heavy                 z={P: [(s, height)]}   scale={P: 1.1}
  jump={P: [(second, how long, how high)]}     hit=[s], hitk=1    the camera takes a blow      stop=[(s, .08)]  everybody freezes for a moment     slow=[(from, to, .3)]  slow motion
  eyes={P: [(s, "Q" | "camera" | (x, y, z))]}  whom the head turns to          cling={P: [(s0, s1, "L" | "R" | "both", (x, y, z) | "thing")]}  hands stay on a point of the world
  fall={P: [(second, height where it ends)]}   gravity takes over (give the pose "flail")      rope=[(P, "thing", colour)]  a rope from the waist to a thing
  lit={"lantern": [(s, 0..3)]}   the thing gives light (hold it with "hangL" / "hangR": it hangs straight down)
  hold={thing: [(s, (P, "L" | "R" | "both" | "back" | "head")), (s, (x, y, z), how long, arc height, spins), ...]}      go={thing: [(s, x, y, degrees), ...]}      size={thing: 1.2}
  aura={P: [(s, 0..1)]}  the outline glows     grey={P: [(s, 0..1)]}  colour leaves the body      fx=[dict(k="dust", t=, at=(x, y, z)), ...]  (stick_fx.py)
  views=[dict(area=(left, top, right, bottom) in 0..1, act=, cam=, set=, ...), ...]     split screen: lanes. Every lane is its own small scene with the same clock
shots.HUD (titles, labels, scores, day counters, bars, dots, OUT marks) is drawn by Remotion, see README.md. shots.VOICE = {person: role in script.json}. shots.LENGTH = seconds when nobody speaks."""
import hashlib, importlib, importlib.util, json, math, os, sys, time, zlib
HERE = os.environ["STICK_FILM"]; LIB = os.path.abspath(os.path.join(HERE, "../stick")); sys.path[:0] = [HERE, LIB, os.path.join(LIB, "..")]; FILM = os.path.basename(HERE)
from storykit import *
import storykit, motion, cinema, stick_acts, stick_motion, stick_cast
args = sys.argv[sys.argv.index("--") + 1:]; OUT, MODE = args[0], args[1]; DATA = MODE == "data"; MAN = MODE == "manifest"; WORK = MODE == "work"; PROBE = MODE == "probe"; JOB = json.load(open(OUT)) if WORK else {}; STILL = MODE == "shots"; PCT = 25 if PROBE else int(args[2]) if STILL and len(args) > 2 else int(args[3]) if len(args) > 3 else JOB.get("scale", 100); STEP = int(args[4]) if not STILL and len(args) > 4 else 1
FD = os.path.join(HERE, "../../../src/films", FILM); J_ = lambda p, d: json.load(open(f"{FD}/{p}", encoding="utf8")) if os.path.exists(f"{FD}/{p}") else d
SCR = J_("script.json", {}).get("segments", []); V = J_("voice.json", None)
if V is None:  # estimate until the voice exists
    V = {}
    for g in SCR:
        W_ = " ".join(g["lines"]).split(); t = 0; w = []
        for q in W_: w.append([q, round(t, 2)]); t += .16 + .035 * len(q) + (.35 if q[-1] in ".!?" else 0)
        V[g["id"]] = dict(dur=t, words=w, env=[.5] * int(t * 30 + 1), text=" ".join(W_))
WIDE = bool(os.environ.get("SH_WIDE") or J_("render.json", {}).get("wide")); FRAME = (1920, 1080) if WIDE else (1080, 1920); sc = setup("C:/Users/gabri/studio-cache" if WORK or MAN or PROBE else OUT, 1000, FRAME, "#101522", pct=PCT, samples=20); L.add_glare(threshold=1.05, size=.55, strength=.32)
import shots as SM
[hasattr(SM, k) or setattr(SM, k, v) for k, v in dict(HP={}, TEAR=set(), GAP={}, HEAD=.2, TAIL=.3, EVENTS=[], VOICE={}, GROUND={}, SIZE={}, HUD=[], CAST={}, FINISH="toon", poses=lambda: None, seat=lambda *a: 0).items()]
PO.clear(); PO.update(stick_acts.POSES); storykit.live = lambda nm, t: stick_acts.pose(nm, t); motion.AIR = set(stick_acts.AIRY | stick_acts.FREE); motion.BUSY = set(stick_motion.BUSY); motion.FAST = set(stick_acts.FAST)
SM.poses(); stick_acts.POSES.update(PO); SHOTS, GAP, HEAD, TAIL = SM.SHOTS, SM.GAP, SM.HEAD, SM.TAIL
LS = []; t = HEAD
for g in SCR:
    v = V[g["id"]]; t += GAP.get(g["id"], .25) if LS else 0; LS.append(dict(id=g["id"], r=g.get("who") or g.get("role", "narrator"), e=g.get("mood", "calm"), say=round(t * 30), n=math.ceil(v["dur"] * 30), env=motion.smooth_env(v["env"]), words=v["words"], t=v["text"], mouth=v.get("mouth") or [])); t += v["dur"]
TOTAL = round(SM.LENGTH * 30) if getattr(SM, "LENGTH", None) else round((t + TAIL) * 30); LI = {l["id"]: l for l in LS}; assert not LS or TOTAL >= LS[-1]["say"] + LS[-1]["n"], "shots.LENGTH cuts the last line"
def when(a):
    """a moment: a second (3.2), a second inside a scene ("key", .5), or a word (line, word, offset); word ">" is the end of the line, None its start"""
    if isinstance(a, (int, float)): return round(a * 30)
    if len(a) == 2: return next(s["f0"] for s in SHOTS if s["key"] == a[0]) + round(a[1] * 30)
    i, w, o = a; l = LI[i]; f = l["say"]
    if w == ">": f += l["n"]
    elif w: C_ = [(q.strip(".,!?'\""), s) for q, s in l["words"]]; f += round((next((s for q, s in C_ if q == w), None) or next(s for q, s in C_ if q.startswith(w))) * 30)
    return f + round(o * 30)
SH = SHOTS; assert len({s["key"] for s in SH}) == len(SH), "two scenes have the same key"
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
def secs(s, a): return a if isinstance(a, (int, float)) else (when(a) - s["f0"]) / 30
VIEWS = {}   # scene key -> its lanes, each a complete little scene
for s in SH:
    if s.get("views"):
        V_ = []
        for j, v in enumerate(s["views"]):
            q = {k: w for k, w in s.items() if k not in ("views", "act", "cam", "fx", "hold", "go", "jump", "hit", "stop", "cling", "eyes", "fall", "rope", "z")}; q.update(v); q.update(key=f"{s['key']}#{j}", parent=s["key"], f0=s["f0"], f1=s["f1"], ph=s["ph"] + j * 3.7); q["shake"] = s.get("hit", ()); V_.append(q)
        VIEWS[s["key"]] = V_
        for k in ("act", "cam", "set", "look", "fx", "hold", "go", "jump", "hit", "stop", "cling", "eyes", "z", "scale", "gait"):   # the checks look at the first lane
            if not s.get(k) and k in V_[0]: s[k] = V_[0][k]
ALL = SH + [v for q in VIEWS.values() for v in q]; BYK = {s["key"]: s for s in ALL}
for s in ALL:
    assert isinstance(s["cam"], dict), f"shot {s['key']}: cam must be a move from cinema.py with why="
    [s.setdefault(k, {}) for k in ("jump", "go", "hold", "cling", "act")]; s.setdefault("hand", s["cam"].get("hand", 0)); "focus" in s["cam"] and s.setdefault("focus", s["cam"]["focus"]); s.setdefault("look", None); s.setdefault("slide", "measured here")
    for n, K in s["act"].items():
        for k in K: assert stick_acts.exists(k[1]), f"shot {s['key']}: no movement called {k[1]!r} (see stick_acts.py)"
def looktable(): return importlib.import_module("stick_looks")
for s in ALL:
    if s["look"] is None: s["look"] = looktable().DEFAULT.get(s["set"], "night")
def whois(n):
    """trait and changes of a person: shots.CAST = {name: "Discipline" | dict(trait=, ...)}"""
    c = SM.CAST.get(n, n); return dict(trait=c) if isinstance(c, str) else dict(c)
TR_ = {n: stick_cast.TRAITS.get(whois(n).get("trait"), stick_cast.TRAITS["You"]) for s in ALL for n in s["act"]}
def scl(s, n, f): return SM.SIZE.get(n, whois(n).get("size", 1.)) * kv((s.get("scale") or {}).get(n), (f - s["f0"]) / 30, 1)
def warp(s, g):
    """freezes and slow motion: tick of the picture -> tick of the movement"""
    t = g / 30; o = t
    for a, d in s.get("stop", ()): o -= clamp(t - a, 0, d) * .96
    for a, b, k in s.get("slow", ()): o -= clamp(t - a, 0, b - a) * (1 - k)
    return o * 30
CTX = {}
def path(s, k, t):
    K = s["go"][k]; x, y, a = K[0][1], K[0][2], math.radians(K[0][3]); d = 0.
    for p, q in zip(K, K[1:]):
        if t <= p[0]: break
        e = clamp((t - p[0]) / (q[0] - p[0])); e = cinema.glide(e, *(q[4] if len(q) > 4 else (.35, .35))); D = math.dist(p[1:3], q[1:3]); d += D * e; x, y = mix(p[1], q[1], e), mix(p[2], q[2], e); a0, a1 = math.radians(p[3]), math.radians(q[3]); a = a0 + motion.norm(a1 - a0) * ss(e)
    return x, y, a, d
BK = {}
def baked(s):
    if s["key"] not in BK: BK[s["key"]] = stick_motion.bake(dict(s, f1=s["f1"] + 2), lambda n, f: scl(s, n, f), TR_, LS, lambda n: SM.VOICE.get(n, n))
    return BK[s["key"]][0]
GROUNDS = dict(SM.GROUND)   # height of the ground per place; filled when the places are built
def follow(s, n):
    G = GROUNDS.get(s["set"]) or (lambda x, y: 0.)   # on a slope the camera goes up with the person
    if n in s["go"]: return lambda t: (lambda q: (*q, G(*q), 1.))(path(s, n, t)[:2])
    A_ = lambda: BK[s["key"]][1][n]; baked(s)
    def f(t): w = warp(s, t * 30) / 30; x, y, _ = A_().root(w); return x, y, zat(s, n, w) + hop(s, n, w) + G(x, y), scl(s, n, s["f0"] + t * 30)
    return f
def hop(s, n, t):
    """the camera only takes half of a jump, so one sees that it is a jump"""
    return sum(2 * h * u * (1 - u) for a, d, h in s["jump"].get(n, ()) for u in [(t - a) / d] if 0 < u < 1)
def ground_at(s, x, y):
    """for studio/tools/scene_audit.py: height of the ground, and None where people may go below it (a pit)"""
    return None if s["set"] in PL.NOFLOOR else (GROUNDS.get(s["set"]) or (lambda x, y: 0.))(x, y)
def headat(s, n, t):
    """middle of the head at second t, before eyes and ground are worked out: for cameras that stay with a face"""
    B = baked(s)[n]; q = B[int(clamp(round(warp(s, t * 30)), 0, len(B) - 1))]; G = GROUNDS.get(s["set"]); z = zat(s, n, t) + hop(s, n, t) + (G(q["x"], q["y"]) if G else 0); m = Matrix.Translation((q["x"], q["y"], z)) @ Matrix.Rotation(q["fa"], 4, "Z") @ Matrix.Scale(scl(s, n, s["f0"] + t * 30), 4); return headp(m, q["p"]) + Vector((0, 0, .06))
def campose(s, f):
    """camera (position, target, lens, roll) at frame f"""
    if s["key"] not in CTX: W = {n: follow(s, n) for n in (*s["go"], *s["act"])}; CTX[s["key"]] = dict(dur=max(1, s["f1"] - s["f0"] - .5) / 30, where=lambda n, t: W[n](t), head=lambda n, t: headat(s, n, t), memo={})
    tr = (f - s["f0"]) / 30; pos, tg, ln, ro = s["cam"]["fn"](CTX[s["key"]], tr); w = cinema.handheld(tr + s["ph"], s["hand"]) if s["hand"] else Vector(); H = [(h, s.get("hitk", 1)) for h in s.get("hit", ())] + [(h, .5) for h in s.get("shake", ())]; b = sum(.075 * k * math.exp(-(tr - h) * 9) for h, k in H if tr >= h); j = Vector((math.sin(tr * 71), 0, math.sin(tr * 87 + 1))) * b
    return pos + w + j, tg + w * .4 + j * .4, ln, ro + b * .25 * math.sin(tr * 63)
def zat(s, n, t):
    """height over the ground: z= keys, and a fall that only gravity makes"""
    z = kv((s.get("z") or {}).get(n), t)
    for a, to in (s.get("fall") or {}).get(n, ()): z = max(to, z - 4.9 * max(0., t - a) ** 2) if t > a else z
    return z
FL = {}
def fingerprint(s):
    """everything that can change the pictures of this shot, and nothing else. Labels and scores are drawn later, so they cost no render"""
    if s["key"] in VIEWS: return hashlib.sha1(json.dumps([[v.get("area"), fingerprint(v)] for v in VIEWS[s["key"]]] + [FRAME, H_("engine.py")]).encode()).hexdigest()[:12]
    pth = [[round(x, 4) for x in (*p, *t, l, r)] for p, t, l, r in (campose(s, s["f0"] + g) for g in range(0, s["f1"] - s["f0"], 3))]; names = {k[1] for q in s["act"].values() for k in q}
    d = dict(shot={k: v for k, v in s.items() if k not in ("at", "f0", "f1", "cam", "later", "why", "label")}, path=pth, style="stick", finish=SM.FINISH, frame=FRAME, speech=[(l["say"] - s["f0"], l["env"]) for l in LS if l["r"] in {SM.VOICE.get(n, n) for n in s["act"]} and l["say"] < s["f1"] and l["say"] + l["n"] > s["f0"]], n=s["f1"] - s["f0"], who={n: (whois(n), SM.SIZE.get(n)) for n in s["act"]}, own={n: PO.get(stick_acts.base(n)) for n in sorted(names)}, code=[hashlib.sha1(open(f"{HERE}/world.py", "rb").read()).hexdigest() if os.path.exists(f"{HERE}/world.py") else ""] + [H_(p) for p in ("engine.py", "stick_people.py", "stick_cast.py", "stick_acts.py", "stick_motion.py", "stick_build.py", "stick_places.py", "stick_looks.py", "stick_fx.py", "../cinema.py", "../storykit.py", "../toonrig.py", "../lib.py")], blender=bpy.app.version_string)
    return hashlib.sha1(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:12]
def H_(p, memo={}): memo[p] = memo.get(p) or (hashlib.sha1(open(f"{LIB}/{p}", "rb").read()).hexdigest() if os.path.exists(f"{LIB}/{p}") else "-"); return memo[p]
def headp(m, p):
    le = p.get("lean", 0); up = Vector((math.sin(le), math.sin(p.get("side", 0)), math.cos(le))).normalized(); return m @ (Vector(p["hip"]) + up * .74)
if MAN: json.dump(dict(total=TOTAL, shots=[dict(k=s["key"], f=s["f0"], d=s["f1"] - s["f0"], fp=fingerprint(s), blur=s.get("blur", 0), people=sum(len(v["act"]) for v in VIEWS.get(s["key"], [s]))) for s in SH]), open(OUT, "w"), indent=1); print("MANIFEST", TOTAL, len(SH)); sys.exit(0)
FACELESS = True   # scene_audit.py: these people have no faces on purpose
def leaping(m, p, t, dur, h):
    """crouch before, stretch in the air, give way after"""
    if t < -.24 or t > dur + .42: return
    c = ss((t + .24) / .15) * (1 - ss((t + .06) / .08)); l = 0 if t < dur else ss((t - dur) / .06) * (1 - ss((t - dur - .09) / .30)); b = max(c, l * min(1., .5 + h * .6)); hx, hy, hz = p["hip"]; p["hip"] = (hx - .09 * b, hy, hz - .27 * b); p["lean"] += .36 * b; p["nod"] -= .22 * b
    S = lambda i, x, y, z, w: tuple(mix(a, q, w) for a, q in zip(p["hands"][i], (x, (1 - 2 * i) * y, z)))
    if b > 0: p["hands"] = [S(i, -.30, .22, .92, .8 * c) if c > l else S(i, .24, .34, .88, .45 * l) for i in (0, 1)]
    if 0 < t < dur:
        u = t / dur; k = math.sin(PI * u); m.translation.z += 4 * h * u * (1 - u); up = ss(u / .22) * (1 - ss((u - .62) / .38)); p["hands"] = [S(i, .18, .34, 1.70, .7 * up) for i in (0, 1)]; tk = min(.32, .15 + h * .18) * k; p["feet"] = [(q[0] - (.08 + .10 * i) * k, q[1], q[2] + tk * (1 if i else .6)) for i, q in enumerate(p["feet"])]; p["toe"] = tuple(a + .7 * k * (1 - .8 * u) for a in p["toe"])
THINGAT = [None]
def frames(s, n):
    """root matrix and pose of an actor on every frame of the shot"""
    if (s["key"], n) not in FL:
        o = []; G = GROUNDS.get(s["set"]); B = baked(s)[n]
        for g, q in enumerate(B):
            k = scl(s, n, s["f0"] + g); z = zat(s, n, g / 30); m = Matrix.Translation((q["x"], q["y"], z)) @ Matrix.Rotation(q["fa"], 4, "Z") @ Matrix.Scale(k, 4); p = dict(q["p"]); p["nm"] = q["nm"]
            if G and z > -.5: z0 = G(q["x"], q["y"]); w_ = ss((.58 - p["hip"][2]) / .26); c_, n_ = math.cos(q["fa"]), math.sin(q["fa"]); ST_ = lambda x, y: (lambda v: z0 if abs(v - z0) > .75 else v)(G(x, y)); FT_ = lambda x, y: (lambda v: z0 if v - z0 > .75 else v)(G(x, y)); d_ = lambda a, b: (ST_(q["x"] + a * .5, q["y"] + b * .5) - ST_(q["x"] - a * .5, q["y"] - b * .5))   # the top of a wall beside him is no slope
            if G and z > -.5: m = Matrix.Translation((q["x"], q["y"], z + z0)) @ Matrix.Rotation(q["fa"], 4, "Z") @ Matrix.Rotation(-math.atan(d_(c_, n_)) * w_, 4, "Y") @ Matrix.Rotation(math.atan(d_(-n_, c_)) * w_, 4, "X") @ Matrix.Scale(k, 4); p["feet"] = [(a[0], a[1], a[2] + clamp((FT_(*(m @ Vector((a[0], a[1], 0))).xy) - (m @ Vector((a[0], a[1], 0))).z + z) / k, -.40, .40)) for a in p["feet"]];   # who lies or kneels lies along the slope
            if G and z > -.5: z > .05 or p.update(hip=(*p["hip"][:2], min(p["hip"][2], stick_motion.legs_reach(p["hip"], p["lean"], [(a[0], a[1], 0.) for a in p["feet"]], p["toe"]) + min(0, min(a[2] for a in p["feet"])))) if stick_acts.base(q["nm"]) not in stick_acts.LOW | stick_acts.AIRY | stick_acts.FREE else p["hip"])
            for j in s["jump"].get(n, ()): leaping(m, p, g / 30 - j[0], j[1], j[2] * k)
            o.append((m, p))
        ey = [(e if isinstance(e, tuple) else (0, e)) for e in ((s.get("eyes") or {}).get(n) or ())] if not isinstance((s.get("eyes") or {}).get(n), str) else [(0, s["eyes"][n])]
        if ey:   # the head turns to somebody, softly, never farther than a neck can
            y0 = [0., 0.]; O = []
            for g, (m, p) in enumerate(o):
                e = [q for q in ey if q[0] <= g / 30]; tgt = e[-1][1] if e else None; w = (0., 0.)
                if tgt is not None: P_ = Vector(tgt) if not isinstance(tgt, str) else Vector(campose(s, s["f0"] + g)[0]) if tgt == "camera" else Vector((lambda q: (q["x"], q["y"], 1.6))(baked(s)[tgt][min(g, len(baked(s)[tgt]) - 1)])) if tgt in s["act"] else Vector((*path(s, tgt, g / 30)[:2], 1.)); d = m.inverted() @ P_ - Vector(p["hip"]) - Vector((0, 0, .72)); w = (clamp(math.atan2(d.y, d.x), -1.25, 1.25), clamp(-math.atan2(d.z, math.hypot(d.x, d.y)), -.6, .6))
                y0 = [mix(y0[i], w[i], .20) for i in (0, 1)] if g else list(w); O.append((m, dict(p, yaw=p["yaw"] * .3 + y0[0], nod=p["nod"] * .5 + y0[1])))
            o = O
        for t0, t1, hand, at in s["cling"].get(n, ()):   # hands stay on one point of the world
            for g, (m, p) in enumerate(o):
                e = ss((g / 30 - t0 + .10) / .14) * (1 - ss((g / 30 - t1) / .14))
                if e <= 0: continue
                if isinstance(at, str): x, y, a, _ = path(s, at, g / 30); off = SM.GRIPS[at]; Q_ = [Vector((x, y, 0)) + Matrix.Rotation(a, 3, "Z") @ Vector(q) for q in (off if isinstance(off[0], (tuple, list)) else (off, off))]
                else: Q_ = [Vector(q) for q in (at if isinstance(at[0], (tuple, list)) else (at, at))]
                H = list(p["hands"])
                for i in (0, 1):
                    if hand in ("both", "LR"[i]): q = m.inverted() @ Q_[i]; H[i] = tuple(mix(a, b, e) for a, b in zip(H[i], q))
                p["hands"] = H
        FL[(s["key"], n)] = [warped(o, warp(s, g)) for g in range(len(o))] if s.get("stop") or s.get("slow") else o
    return FL[(s["key"], n)]
def warped(o, g):
    g = clamp(g, 0, len(o) - 1); a = int(g); b = min(a + 1, len(o) - 1); t = g - a; (r0, p0), (r1, p1) = o[a], o[b]; return (r0.lerp(r1, t), {**stick_acts.mixp({**stick_acts.BASE, **p0}, {**stick_acts.BASE, **p1}, t), "nm": p0["nm"]}) if t > 1e-3 else o[a]
def onscreen(P, c, area=None):
    """world point -> x 0..1 from the left, y 0..1 from the top, distance; area: the lane it lies in"""
    q = (c[1] - c[0]).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), c[3]); v = q.inverted() @ (P - c[0]); d = -v.z
    if d < .05: return None
    a = area or (0, 0, 1, 1); asp = (a[2] - a[0]) * FRAME[0] / ((a[3] - a[1]) * FRAME[1]); k = c[2] / 36 / d; return round(a[0] + (a[2] - a[0]) * (.5 + v.x * k / asp), 4), round(a[1] + (a[3] - a[1]) * (.5 - v.y * k), 4), round(d, 3)
if DATA:
    bad = []; C = []; steps = []; PLAN = []; TAGS = []; slides = []
    for h in range(TOTAL * 2): f = h / 2; s = next(q for q in reversed(SH) if q["f0"] <= f); p, tg, ln, ro = campose(s, f); q = (tg - p).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), ro); r = Quaternion((1, 0, 0), -PI / 2) @ q; C.append([round(x, 4) for x in (p.x, p.z, -p.y, r.x, r.y, r.z, r.w, 2 * math.degrees(math.atan(18 / ln)))])
    for i, s in enumerate(SH):
        N = s["f1"] - s["f0"]; VS = VIEWS.get(s["key"], [s]); P_ = dict(k=s["key"], f=s["f0"], d=N, set=s["set"], look=s["look"], later=s.get("later"), style="stick", finish=SM.FINISH, move=s["cam"]["move"], why=s["cam"]["why"], holds=s.get("holds"), idea=s.get("idea"), cam=[], people={n: [] for v in VS for n in v["act"]}, views={n: [] for v in VS for n in v["act"]}, face=[], eyes=sorted(s.get("eyes") or {}), subject=s.get("focus") if isinstance(s.get("focus"), str) else None, lanes=[list(v["area"]) for v in VS] if len(VS) > 1 else None); PLAN.append(P_)
        for g in (0, N // 2, N - 1):
            c = campose(s, s["f0"] + g); P_["cam"].append([[round(x, 3) for x in c[0]], [round(x, 3) for x in c[1]], round(c[2], 2)])
            for v in VS:
                c = campose(v, v["f0"] + g); ar = v.get("area")
                for n in v["act"]: m, p = frames(v, n)[g]; q = onscreen(headp(m, p), c, ar); fw = m.to_3x3() @ Vector((1, 0, 0)); P_["people"][n].append(dict(x=round(m.translation.x, 3), y=round(m.translation.y, 3), z=round(m.translation.z, 3), face=round(math.degrees(math.atan2(fw.y, fw.x))), at=q, r=round(.226 * m.to_scale().x * c[2] / 36 / q[2] * ((ar[3] - ar[1]) if ar else 1), 4) if q else None, pose=p["nm"], hip=round(p["hip"][2], 2)))
        for v in VS:   # where every head is on the picture: Remotion hangs the names there
            for n in v["act"]:
                T_ = []
                for g in range(0, N + 1): m, p = frames(v, n)[min(g, N - 1)]; c = campose(v, v["f0"] + g); q = onscreen(headp(m, p) + Vector((0, 0, .30 * m.to_scale().x)), c, v.get("area")); T_.append([q[0], q[1], round(.226 * m.to_scale().x * c[2] / 36 / q[2] * ((v["area"][3] - v["area"][1]) if v.get("area") else 1), 4)] if q else None)
                TAGS.append(dict(k=s["key"], f=s["f0"], n=n, p=T_, **(dict(area=list(v["area"])) if v.get("area") else {})))
        for v in VS:
            for n in v["act"]:
                B = baked(v)[n]; A_ = BK[v["key"]][1][n]; steps += [v["f0"] + round(q[1] * 30) for w in A_.W.values() for f in (0, 1) for q in (w.get(("c", f)) or [])[1:] if 0 <= q[1] and v["f0"] + q[1] * 30 < v["f1"]]; F = frames(v, n)
                for g in range(1, N):
                    a, b = F[g - 1], F[g]; dh = max(math.dist(a[1]["hands"][q], b[1]["hands"][q]) for q in (0, 1)); dr = (a[0].translation - b[0].translation).length; nm = stick_acts.base(b[1]["nm"])
                    if dh > (.62 if nm in stick_acts.FAST or B[g]["on"] > .3 else .40): bad.append(f"{v['key']} {n} f{g} hand jumps {dh:.2f} {nm}")
                    if dr > .42: bad.append(f"{v['key']} {n} f{g} body jumps {dr:.2f} {nm}")
                    if nm in stick_acts.AIRY | stick_acts.FREE or any(j[0] - .05 < g / 30 < j[0] + j[1] + .05 for j in v["jump"].get(n, ())): continue
                    for q in (0, 1):   # a foot that is down at both moments must be at the same place
                        U, Z = (h[0] @ Vector(h[1]["feet"][q]) for h in (a, b)); G = GROUNDS.get(v["set"]); lo = [w.z - (G(w.x, w.y) if G else 0) for w in (U, Z)]
                        if max(lo) < .001 and nm not in stick_acts.LOW: slides.append((math.dist(U.xy, Z.xy), f"{v['key']} {n} f{g} {nm}"))
    worst = sorted(slides, reverse=True)[:4]; bad += [f"{w} foot slides {d:.3f}" for d, w in worst if d > .02]
    import re; bad = [re.sub(r"^(\S+?)#(\d+)", lambda m: f"{m[1]} lane {int(m[2]) + 1}", b) for b in bad]
    # ---- HUD: every time becomes a tick, and a score may only change while its person is on the picture
    HUD = []; NM = {n: whois(n).get("name") or whois(n).get("trait", n) for s in ALL for n in s["act"]}
    for h in SM.HUD:
        q = {k: v for k, v in h.items() if k not in ("keys", "t0", "t1", "at")}; q["f0"] = when(h["t0"]) if "t0" in h else 0; q["f1"] = when(h["t1"]) if "t1" in h else TOTAL
        if "at" in h: q["f"] = when(h["at"])
        if "keys" in h: q["keys"] = [[when(a), b] for a, b in h["keys"]]
        if h.get("who"):
            w = whois(h["who"]); q["name"] = h.get("name") or w.get("name") or w.get("trait", h["who"]); q["col"] = h.get("col") or w.get("col") or stick_cast.TRAITS.get(w.get("trait"), stick_cast.TRAITS["You"])["col"]; q["col"] = "#b79bff" if q["col"] == "#4b3f86" else q["col"]
            for f, val in (q.get("keys") or [])[1:] if h["k"] in ("score", "dots") and not h.get("free") else ():
                hit = [T for T in TAGS if T["n"] == h["who"] and T["f"] <= f < T["f"] + len(T["p"])]; P2 = [T["p"][f - T["f"]] for T in hit]; ok = any(p and 0 < p[0] < 1 and -.05 < p[1] < 1.05 for p in P2); ok or bad.append(f"HUD {q['name']} {val} at {f / 30:.2f}s: the point is not seen happening (free=1 if that is meant)")
        HUD.append(q)
    if not WIDE and any(h["k"] == "score" for h in HUD):   # the score board of a tall film ends at 26.5 % of the height
        for T in TAGS:
            c = [q for q in T["p"] if q and 0 < q[0] < .9 and -.03 < q[1] < .262]; len(c) > .25 * len(T["p"]) and bad.append(f"{T['k']} {T['n']}: the head is behind the score board in {len(c)} of {len(T['p'])} ticks (look higher over the heads: raise the target of the camera)")
    os.makedirs(FD, exist_ok=True); json.dump(dict(total=TOTAL, style="stick", wide=WIDE, shots=[dict(k=s["key"], f=s["f0"], d=s["f1"] - s["f0"], set=s["set"], look=s["look"] if isinstance(s["look"], str) else s["look"][1], hit=[s["f0"] + round(h * 30) for h in s.get("hit", ())], **({"slow": [[round(s["f0"] + a * 30, 1), round(s["f0"] + b * 30, 1), k] for a, b, k in s["slow"]]} if s.get("slow") else {}), lanes=[dict(area=list(v["area"]), who=list(v["act"]), label=v.get("label")) for v in VIEWS[s["key"]]] if s["key"] in VIEWS else None) for s in SH], lines=[dict(id=l["id"], f=l["say"], n=l["n"], t=l["t"], words=l["words"]) for l in LS], steps=sorted(set(steps)), fx=[dict(e, f=next(s["f0"] for s in SH if s["key"] == e["s"]) + round(e["t"] * 30)) for e in SM.EVENTS], hud=HUD, tags=[dict(t, name=NM[t["n"]], col=whois(t["n"]).get("col") or TR_[t["n"]]["col"]) for t in TAGS if any(h["k"] == "names" or h.get("who") == t["n"] for h in SM.HUD)]), open(f"{FD}/film.json", "w")); json.dump(C, open(f"{FD}/camera.json", "w")); json.dump(dict(wide=WIDE, style="stick", finish=SM.FINISH, shots=PLAN), open(f"{FD}/plan.json", "w"), indent=1)
    def lab(h): r, g, b = lin(h); L_ = [(x * r + y * g + z * b) ** (1 / 3) for x, y, z in ((.4122, .5363, .0515), (.2119, .6807, .1074), (.0883, .2817, .6300))]; return tuple(sum(c * v for c, v in zip(q, L_)) for q in ((.2105, .7936, -.0041), (1.978, -2.4286, .4506), (.0259, .7828, -.8087)))
    from stick_cast import TRAITS; twins = set()
    for s in SH:   # rivals have to be told apart by colour on a phone
        w = sorted({n for v in VIEWS.get(s["key"], [s]) for n in v["act"]})
        for i, a in enumerate(w):
            for b in w[i + 1:]:
                ca, cb = (q.get("col") or TRAITS.get(q.get("trait"), {}).get("col") for q in (whois(a), whois(b)))
                if ca and cb and (a, b) not in twins and math.dist(lab(ca), lab(cb)) < .092: twins.add((a, b)); bad.append(f"{s['key']} {a} and {b} have nearly the same colour ({ca}, {cb}): choose another trait or give one of them col=")
    print("STYLE stick", SM.FINISH); print("FILM", TOTAL, f"{TOTAL / 30:.1f}s", len(SH), "shots"); [print(i, s["key"], s["f0"], f"{(s['f1'] - s['f0']) / 30:.2f}s", f"{s['cam']['move']}: {s['cam']['why']}") for i, s in enumerate(SH)]; print(f"FEET {len(slides)} looks at a standing foot, largest slip {1000 * (worst[0][0] if worst else 0):.1f} mm in 1/30 s ({worst[0][1] if worst else '-'})"); print(len(bad), "motion warnings"); [print("MOVE", q) for q in bad[:25]]; sys.exit(0)

import stick_people; stick_people.FINISH[0] = SM.FINISH
import numpy as np
import stick_places as PL, stick_fx, stick_looks
from stick_people import Stick
from stick_build import setnum, setrgb, fog
if os.path.exists(f"{HERE}/world.py"): import world as WD
else: WD = type(sys)("world")
NEED = {s["set"] for s in ALL}; [PL.build(n) for n in sorted(NEED) if n not in PL.SETS]
SETS = PL.SETS; LOOKS = {**stick_looks.LOOKS, **getattr(WD, "LOOKS", {})}
USED = {n for q in ALL for n in q["act"]}; CAST = {n: Stick(n, whois(n)) for n in sorted(USED)}
for k in sorted({k for s in ALL for k in (*s["go"], *s["hold"])}): k in PL.THINGS or PL.thing(k, k.rstrip("0123456789"))
LIT, GLOW = {}, {}
for k in sorted({k for s in ALL for k in (s.get("lit") or {})}):
    o = light("POINT", (0, 0, 0), 0, .12); o.data.shadow_soft_size = .34; o.data.color = (1., .58, .22); LIT[k] = o
bpy.context.view_layer.update(); [GROUNDS.setdefault(k, v) for k, v in PL.GROUND.items()]; FL.clear(); CTX.clear()
SUN = light("SUN", (-4, -7, 9), 2.6); KEY = light("AREA", (0, -1.5, 4), 100, 5); RIM = light("AREA", (0, 3, 4), 0, 2.2); SUN.data.angle = .02; RIM.data.use_shadow = False; ACT = bpy.data.collections.new("actors"); [ACT.objects.link(o) for r in CAST.values() for o in r.objs]
for o, q in ((SUN, .5), (KEY, .3), (RIM, .3)): o.rotation_mode = "QUATERNION"; o.data.specular_factor = q
RIM.light_linking.receiver_collection = ACT
E_ = sc.eevee; E_.shadow_pool_size = "1024"; E_.use_raytracing = True; E_.shadow_ray_count = int(os.environ.get("STICK_RAYS", 4)); E_.use_fast_gi = True; E_.fast_gi_method = "GLOBAL_ILLUMINATION"; E_.fast_gi_distance = 2.5
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_width = cam.sensor_height = 36; cam.sensor_fit = "VERTICAL"; cam.dof.use_dof = True; cam.clip_end = 600; cam.clip_start = .05; co.rotation_mode = "QUATERNION"; sc.view_settings.view_transform = "Khronos PBR Neutral"; sc.view_settings.look = "None"; GR = cinema.grade(*getattr(WD, "GRADE", ("#8c93c0", "#fff2e0", 1.0, .86)))
# ---- sky: gradient by direction, stars, a moon or sun disc
wt = sc.world.node_tree; WN = wt.nodes; wl = wt.links; bg = WN["Background"]; tc = WN.new("ShaderNodeTexCoord"); sx = WN.new("ShaderNodeSeparateXYZ"); mr = WN.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -.02; mr.inputs[2].default_value = .55; mc = WN.new("ShaderNodeMix"); mc.data_type = "RGBA"; CI = [q for q in mc.inputs if q.type == "RGBA"]; vo = WN.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 60; lt = WN.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = .045; st = WN.new("ShaderNodeMath"); st.operation = "MULTIPLY"; ad = WN.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; AI = [q for q in ad.inputs if q.type == "RGBA"]; AI[1].default_value = (.9, .92, 1, 1); wl.new(tc.outputs["Generated"], sx.inputs[0]); wl.new(sx.outputs[2], mr.inputs[0]); wl.new(mr.outputs[0], mc.inputs[0]); wl.new(tc.outputs["Generated"], vo.inputs["Vector"]); wl.new(vo.outputs["Distance"], lt.inputs[0]); wl.new(lt.outputs[0], st.inputs[0]); wl.new(st.outputs[0], ad.inputs[0]); wl.new([q for q in mc.outputs if q.type == "RGBA"][0], AI[0]); wl.new([q for q in ad.outputs if q.type == "RGBA"][0], bg.inputs[0])
def look_at(s, tr):
    G = lambda k: stick_looks.numbers(LOOKS[k])
    if isinstance(s["look"], str): return G(s["look"])
    a, b, t0, t1 = s["look"]; e = ss((tr - t0) / (t1 - t0)); A, B = G(a), G(b); return {k: mix(A[k], B[k], e) if isinstance(A[k], (int, float)) else tuple(mix(p, q, e) for p, q in zip(A[k], B[k])) for k in A}
kids = lambda L_: [q for o in L_ for q in (o, *o.children_recursive)]   # a thing with its ink line
COLL = sc.collection; IN = {}; cur = [None]; FX = stick_fx.Fx(); THINGS = PL.THINGS; TK = {n: kids([o]) for n, o in THINGS.items()}; BLOB = stick_fx.blobs(8)
for g in (*SETS.values(), FX.objs, BLOB, *TK.values(), *[r.objs for r in CAST.values()]):
    for o in g: IN[o] = True
bpy.context.view_layer.update()
def vis(s):
    if cur[0] is s: return
    cur[0] = s; want = set(SETS[s["set"]]) - {o for o in SETS[s["set"]] if o.get("name") in set(s.get("without", ()))}; want.update(FX.objs if s.get("fx") or s.get("rope") else ()); want.update(BLOB); [want.update(TK[k]) for k in {*s["go"], *s["hold"]}]
    for n in s["act"]: want.update(CAST[n].objs); CAST[n].prep(frames(s, n), s.get("wind") or PL.WIND.get(s["set"], (.1, 0)))
    for o, there in IN.items():
        w = o in want
        if w and not there: COLL.objects.link(o)
        elif there and not w: [c.objects.unlink(o) for c in list(o.users_collection) if c is not ACT]
        IN[o] = w; o.hide_render = False
def place(s, w):
    """where a held thing is: (person, "L" | "R" | "both" | "back" | "head"[, Matrix]) or a fixed point (x, y, z[, degrees])"""
    if isinstance(w[0], str):
        if w[0] in THINGS and w[0] not in CAST: return THINGS[w[0]].matrix_world @ (w[1] if len(w) > 1 else Matrix())
        c = CAST[w[0]]; k = w[1]; M = w[2] if len(w) > 2 else Matrix(); q = c.root.to_quaternion()
        if k in "LR": return c.HM["LR".index(k)] @ M
        if k in ("hangL", "hangR"): return Matrix.LocRotScale(c.hw["LR".index(k[-1])], q @ Quaternion((0, 1, 0), .16 * math.sin(s["now"] * 5.1)), Vector((c.k,) * 3)) @ M   # lantern, bucket, bag: hangs straight down and swings a little
        if k == "both": a, b = c.hw; return Matrix.LocRotScale((a + b) / 2, q, Vector((c.k,) * 3)) @ M
        if k == "bar": a, b = c.hw; y = (a - b); y = y.normalized() if y.length > .02 else q @ Vector((0, 1, 0)); x = (q @ Vector((1, 0, 0))); x = (x - y * x.dot(y)).normalized(); return Matrix.Translation((a + b) / 2) @ Matrix((x, y, x.cross(y))).transposed().to_4x4() @ Matrix.Scale(c.k, 4) @ M   # a bar lies in both hands and turns with them
        return (c.HD if k == "head" else c.CH) @ M
    G = GROUNDS.get(s["set"]); return Matrix.Translation((w[0], w[1], w[2] + (G(w[0], w[1]) if G else 0))) @ Matrix.Rotation(math.radians(w[3] if len(w) > 3 else 0), 4, "Z")
def carry(s, tr):
    for k, K in s["hold"].items():
        i = max((j for j, q in enumerate(K) if q[0] <= tr), default=0); q = K[i]; m = place(s, q[1]); d = q[2] if len(q) > 2 else 0
        if i and d and tr < q[0] + d: u = (tr - q[0]) / d; a = place(s, K[i - 1][1]); h = q[3] if len(q) > 3 else 0; e = u if h else ss(u); p = a.translation.lerp(m.translation, e) + Vector((0, 0, 4 * h * u * (1 - u))); m = Matrix.LocRotScale(p, a.to_quaternion().slerp(m.to_quaternion(), e) @ Quaternion((0, 1, 0), (q[4] if len(q) > 4 else 0) * 2 * PI * u), Vector((1, 1, 1)))
        z = kv(s.get("size", {}).get(k), tr, 1.); THINGS[k].matrix_world = Matrix.LocRotScale(m.translation, m.to_quaternion(), Vector((z,) * 3))
def setframe(f, s=None):
    """f may be fractional; s: one lane of a split screen"""
    s = s or next(q for q in reversed(SH) if q["f0"] <= f + 1e-6); vis(s); g = f - s["f0"]; tr = g / 30; T = tr + s["ph"]; A = look_at(s, tr); pos, tg, ln, ro = campose(s, f); s["now"] = tr; co.location = pos
    CI[0].default_value = (*A["low"], 1); CI[1].default_value = (*A["high"], 1); bg.inputs[1].default_value = A["sky"]; st.inputs[1].default_value = A["stars"]; SUN.data.energy = A["sun"]; SUN.data.color = A["suncol"]; SUN.rotation_quaternion = Vector(A["dir"]).to_track_quat("-Z", "Y"); KEY.data.energy = A["key"] * s.get("soft", 1); KEY.data.color = A["keycol"]; fog(A["fog"], A["fogat"], A["foglen"], A["fogk"], A["mist"]); setnum("lamps", A["lamps"]); setnum("time", T); setnum("flat", A["flat"]); setnum("lit", A["lit"]); setnum("rim", A["rim"]); setrgb("tint", A["tint"]); setrgb("rimc", A["rimc"]); sc.view_settings.exposure = A["exp"]; PL.lamps(s["set"], A["lamps"], T)
    for j, n in enumerate(s["act"]): c = CAST[n]; c.lens = ln; c.headP = headat(s, n, tr); c.set(g, pos, tg); c.tint(kv((s.get("aura") or {}).get(n), tr, 0.), None, kv((s.get("grey") or {}).get(n), tr))
    for k in s["go"]: x, y, a, d = path(s, k, tr); G = GROUNDS.get(s["set"]); THINGS[k].matrix_world = Matrix.Translation((x, y, G(x, y) if G else 0)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Scale(kv(s.get("size", {}).get(k), tr, 1.), 4); PL.wheels(k, d)
    carry(s, tr); (s.get("fx") or s.get("rope")) and FX.draw(s.get("fx") or (), tr, pos, tg, CAST, s.get("rope") or (), THINGS); PL.live(s, tr, T, kv); hasattr(WD, "move") and WD.move(s, tr, T, CAST, kv); G = GROUNDS.get(s["set"])
    for k in LIT:   # things that give light
        q = (s.get("lit") or {}).get(k); LIT[k].hide_render = q is None or THINGS[k].hide_render
        if q is not None: e = kv(q, tr, 1.) * (1 + .07 * math.sin(T * 11) + .05 * math.sin(T * 27.3)); LIT[k].data.energy = 95 * e; LIT[k].location = THINGS[k].matrix_world @ Vector((0, 0, -.20)) + (pos - THINGS[k].matrix_world.translation).normalized() * .16; b_ = GLOW.get(k); b_ and setattr(b_, "default_value", 1.2 + 9 * e)
    for j, o in enumerate(BLOB):   # a small soft shadow under every body: it says where the floor is, in any light
        n = list(s["act"])[j] if j < len(s["act"]) else None; ok = n is not None and not s.get("noblob") and s["set"] not in PL.NOFLOOR
        if ok: c = CAST[n]; q = c.root @ Vector(c.p["hip"]); z = G(q.x, q.y) if G else 0.; h = max(0, min((c.root @ Vector(a)).z for a in c.p["feet"]) - z); hipz = q.z - z; sz = c.k * (.42 + .30 * ss((.75 - hipz) / .5)) * (1 - .4 * clamp(h / 1.2)); fw = c.root.to_3x3() @ Vector((1, 0, 0)); o.matrix_world = Matrix.LocRotScale(Vector((q.x, q.y, z + .006 + .001 * j)), Quaternion((0, 0, 1), math.atan2(fw.y, fw.x)), Vector((sz * (1.15 + .8 * ss((.6 - hipz) / .4)), sz * .72, 1))); stick_fx.fade(o, clamp(1 - h / 1.4) * .62)
        o.hide_render = not ok
    fo = s.get("focus"); D_ = lambda n: (CAST[n].headP - pos).length if isinstance(n, str) else (Vector(n) - pos).length if isinstance(n, tuple) else n; fo = kv([(a, D_(n)) for a, n in fo], tr) if isinstance(fo, list) else D_(fo) if fo else None
    cam.dof.focus_distance = fo or (tg - pos).length; cam.dof.aperture_fstop = s.get("fstop", 2.8); co.location = pos; co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), ro); cam.lens = ln
    KP = Vector((tg.x - .8, tg.y - 2.4, tg.z + 2.6)); KEY.location = KP; KEY.rotation_quaternion = (tg - KP).to_track_quat("-Z", "Y"); vd = (tg - pos).normalized(); sd = -1 if A["dir"][0] > 0 else 1; RP = tg + Vector((vd.x, vd.y, 0)).normalized() * 2.6 + Vector((vd.y, -vd.x, 0)).normalized() * sd * -1.9 + Vector((0, 0, 1.9)); RIM.location = RP; RIM.rotation_quaternion = (tg - RP).to_track_quat("-Z", "Y"); RIM.data.color = A["rimc"]; RIM.data.energy = A["rimk"] * max(.3, min(6, (tg - pos).length / 3)); return s
if PROBE:
    X = []; own = {o.name for r in CAST.values() for o in r.objs} | {o.name for o in (*FX.objs, *BLOB)}
    for s in SH:
        N = s["f1"] - s["f0"]; T_ = sorted({0, N // 4, N // 2, 3 * N // 4, N - 1}); near = []; hid = {}
        for v in VIEWS.get(s["key"], [s]):
            for g in T_:
                setframe(v["f0"] + g, v); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); p = co.location.copy()
                for a in range(26):  # is a wall right at the lens?
                    z = 1 - 2 * (a + .5) / 26; r = math.sqrt(1 - z * z); hit, loc, _n, _i, ob, _m = sc.ray_cast(dg, p, Vector((r * math.cos(a * 2.4), r * math.sin(a * 2.4), z)), distance=.12)
                    if hit and ob.name not in own: near.append((g, ob.name)); break
                for n in v["act"]:
                    h = CAST[n].headP; q = onscreen(h, campose(v, v["f0"] + g))
                    if not q or not (0 < q[0] < 1 and 0 < q[1] < 1): continue
                    hit, loc, _n, _i, ob, _m = sc.ray_cast(dg, p + (h - p).normalized() * .06, (h - p).normalized(), distance=(h - p).length - .4)
                    if hit and ob.name not in own and not ob.get("front"): hid.setdefault(n, []).append((g, ob.name))
        X.append(dict(k=s["key"], inside=near, hidden=hid, looks=len(T_)))
    json.dump(X, open(OUT, "w")); print("PROBE", len(X), "shots,", sum(bool(x["inside"]) for x in X), "with the camera in something,", sum(any(len(v) > 2 for v in x["hidden"].values()) for x in X), "with a hidden head"); sys.exit(0)
import OpenImageIO as oiio
WORK or os.makedirs(OUT, exist_ok=True); q0 = sc.render.image_settings; q0.file_format = "JPEG"; q0.quality = 96; t0 = time.time(); n = 0; me = os.getpid(); RX_, RY_ = sc.render.resolution_x, sc.render.resolution_y
def save(rgb, path): o = oiio.ImageOutput.create("x.jpg"); h, w = rgb.shape[:2]; sp = oiio.ImageSpec(w, h, 3, "uint8"); sp.attribute("CompressionQuality", JOB.get("quality", 96)); sp.attribute("jpeg:subsampling", "4:2:0"); o.open(path, sp); o.write_image(np.ascontiguousarray(rgb)); o.close()
def raw(path): b = f"{path[:-4]}.{me}.bmp"; q0.file_format = "BMP"; sc.render.filepath = b; bpy.ops.render.render(write_still=True); q0.file_format = "JPEG"; a = oiio.ImageBuf(b).get_pixels(oiio.UINT8)[..., :3]; os.remove(b); return a
BOARD = not WIDE and any(h["k"] == "score" for h in SM.HUD)
def picture(s, f, path):
    """one moment as numbers; a split screen draws every lane at its own size and puts them side by side"""
    if s["key"] not in VIEWS: setframe(f); return raw(path)
    W_, H = round(RX_ * PCT / 100), round(RY_ * PCT / 100); out = np.zeros((H, W_, 3), np.uint8); pc = sc.render.resolution_percentage; sc.render.resolution_percentage = 100; line = max(2, round(.0042 * min(W_, H)))
    for v in VIEWS[s["key"]]:
        x0, y0, x1, y1 = (round(q * w) for q, w in zip(v["area"], (W_, H, W_, H))); sc.render.resolution_x, sc.render.resolution_y = x1 - x0, y1 - y0; setframe(f, v); a = raw(path); out[y0:y1, x0:x1] = a[:y1 - y0, :x1 - x0]
        if x0 > 2: out[max(y0, round(.285 * H)) if BOARD else y0:y1, x0 - line:x0 + line] = (244, 240, 230)   # never through the title and the score cards
        if y0 > 2: out[y0 - line:y0 + line, x0:x1] = (244, 240, 230)
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = RX_, RY_, pc; return out
def one(s, tick, path, k=1, sub_spp=None, W2=0.):
    tmp = f"{path[:-4]}.{me}.part.jpg"
    if k == 1 and s["key"] not in VIEWS: setframe(s["f0"] + tick); sc.render.filepath = tmp; bpy.ops.render.render(write_still=True)
    elif k == 1: save(picture(s, s["f0"] + tick, path), tmp)
    else:
        spp = E_.taa_render_samples; E_.taa_render_samples = sub_spp or spp; acc = None
        for j in range(k): t = min(max(s["f0"] + tick + W2 * ((j + .5) / k - .5), s["f0"]), s["f1"] - .01); a = picture(s, t, path); acc = a.astype(np.uint16) if acc is None else acc + a
        E_.taa_render_samples = spp; save(((acc + k // 2) // k).astype(np.uint8), tmp)
    os.replace(tmp, path)
if WORK:
    BYKEY = {s["key"]: s for s in SH}; E_.shadow_pool_size = str(JOB.get("pool", 1024)); sc.render.compositor_device = "GPU" if JOB.get("gpu_glare", 0) else "CPU"; E_.taa_render_samples = JOB["spp"]; q0.quality = JOB.get("quality", 96); print("ready", f"{time.time() - t0:.1f}s", flush=True)
    for c in JOB["chunks"]:
        try: os.close(os.open(f"{JOB['run']}/{c['id']}.claim", os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        s = BYKEY[c["key"]]
        for i in c["pictures"]:
            p = f"{c['dir']}/{i:05d}.jpg"
            if not os.path.exists(p): one(s, i * c["step"], p, JOB["sub"] if s.get("blur") else 1, JOB["sub_spp"], JOB["shutter"] * float(s.get("blur") or 0)); n += 1
    print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True); sys.exit(0)
if STILL:
    ids = [i for i, s in enumerate(SH) if len(args) < 4 or args[3] == "all" or s["key"] in args[3].split(",")]; m = int(args[4]) if len(args) > 4 else 2; FR = [SH[i]["f0"] + round((SH[i]["f1"] - SH[i]["f0"] - 1) * (.5 if m == 1 else .04 + .92 * j / (m - 1))) for i in ids for j in range(m)]
else: FR = range(int(args[1]), min(int(args[2]), TOTAL), STEP)
print("ready", f"{time.time() - t0:.1f}s", flush=True)
for f in FR:
    pic = f"{OUT}/f_{f:05d}.jpg"
    if os.path.exists(pic) and os.path.getsize(pic) > 4000: continue
    s = next(q for q in reversed(SH) if q["f0"] <= f); one(s, f - s["f0"], pic, 5 if s.get("blur") and PCT >= 60 else 1, None, .5 * float(s.get("blur") or 0)); n += 1
print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True)
