"""Film engine of the Roblox Style: real 3D block people in block worlds, drawn with Blender.  Its sister for our normal style is base/film.py; both use the same acting (motion.py), the same camera (cinema.py) and the same files, so rendering, editing, checks and Live Studio work the same way.
A film is a folder studio/blender/<film>/ with film.py (3 lines, copy blockytest/film.py), shots.py (what happens) and world.py (people and places).   blender -b --factory-startup -P studio/blender/<film>/film.py -- ...
  <out> data                         timeline, camera track, plan.json and a motion audit
  <out> shots [scale%] [keys|all] [n]    n stills per scene        <out> <first> <last> [scale%] [step]   single pictures
  <out.json> probe                   is the camera inside something, is a face hidden
  <out.json> manifest | <job.json> work      used by studio/render/render.py
Time is counted in ticks of 1/30 s, may be fractional: at 60 pictures a second tick 10 and tick 10.5 are both really drawn. Every picture depends only on its own scene and time, so there are no keys that could drift over a cut and scenes can be drawn in any order.
A scene (dict) has what base/ has (at, key, set, look, cam, act, eyes, face, focus, fstop, blur, hit, lamps, parts, puff, run, shiver, stop) and also
  jump={person: [(second, how long, how high)]}      crouch, flight and landing are added by themselves
  gest={person: [(second, "nod" | "shake" | "shrug" | "wave" | "clap")]}
  go={thing: [(second, x, y, degrees[, (ease in, ease out)]), ...]}   a car or a boat drives; its wheels turn as far as it goes; track("cab", ...) follows it
  ride={person: (thing, (x, y, z), degrees)}          sits in it, moved by the same numbers
  hold={thing: [(second, (person, "L" | "R" | "both" | "back" | "head")), (second, (x, y, z), how long, arc height, spins), ...]}
  fx=[dict(k="debris" | "sparks" | "confetti" | "magic" | "rain" | "snow" | "leaves" | "embers" | "smoke" | "ring", t=.., at=(..), ...)]   crowd="idle" | "cheer" | "panic" | "watch"
  BODY = "classic" (default: the blocky avatar of classic.py) or "toon" (people.py) in shots.py. Classic: look "gold" unless a shot names one; a face time may be a word: face={person: [(0, "neutral"), (("p2", "never", 0), "shocked")]}
  face={person: "scared" or [(second, "shocked", how long)]}   feelings by name, see people.FEEL
The height of the floor (pavement, rug, path) is measured by itself; shots.GROUND = {set: function(x, y) -> height} is only for hills. Heights in z= and hold= count from the floor. shots.VOICE = {person: role in script.json} moves the mouth of who speaks."""
import hashlib, importlib, importlib.util, json, math, os, re, sys, time, zlib
HERE = os.environ["BLOCKY_FILM"]; LIB = os.path.abspath(os.path.join(HERE, "../blocky")); sys.path[:0] = [HERE, LIB, os.path.join(LIB, "..")]; FILM = os.path.basename(HERE)
from storykit import *
import storykit, motion, cinema, acts, people
from people import FEEL, VIS
args = sys.argv[sys.argv.index("--") + 1:]; OUT, MODE = args[0], args[1]; DATA = MODE == "data"; MAN = MODE == "manifest"; WORK = MODE == "work"; PROBE = MODE == "probe"; JOB = json.load(open(OUT)) if WORK else {}; STILL = MODE == "shots"; PCT = 25 if PROBE else int(args[2]) if STILL and len(args) > 2 else int(args[3]) if len(args) > 3 else JOB.get("scale", 100); STEP = int(args[4]) if not STILL and len(args) > 4 else 1
FD = os.path.join(HERE, "../../../src/films", FILM); J_ = lambda p, d: json.load(open(f"{FD}/{p}", encoding="utf8")) if os.path.exists(f"{FD}/{p}") else d
SCR = J_("script.json", {}).get("segments", []); V = J_("voice.json", None)
if V is None:  # estimate until the voice exists
    V = {}
    for g in SCR:
        W_ = " ".join(g["lines"]).split(); t = 0; w = []
        for q in W_: w.append([q, round(t, 2)]); t += .16 + .035 * len(q) + (.35 if q[-1] in ".!?" else 0)
        V[g["id"]] = dict(dur=t, words=w, env=[.5] * int(t * 30 + 1), text=" ".join(W_))
WIDE = os.environ.get("SH_WIDE") or J_("render.json", {}).get("wide"); FRAME = (1920, 1080) if WIDE else (1080, 1920); sc = setup("C:/Users/gabri/studio-cache" if WORK or MAN or PROBE else OUT, 1000, FRAME, "#8fc8f0", pct=PCT, samples=20); L.add_glare(threshold=1.1, size=.62, strength=.30); sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
import shots as SM
BODY = getattr(SM, "BODY", "classic"); assert BODY in ("classic", "toon"), BODY; CL = None   # shots.BODY = "toon" keeps the older people of people.py. One film has one kind of people
if BODY == "classic": import classic as CL; import stage
acts.add(PO); CL and CL.redo(PO); hasattr(SM, "poses") or setattr(SM, "poses", lambda: None); [hasattr(SM, k) or setattr(SM, k, v) for k, v in dict(HP={}, TEAR=set(), GAP={}, HEAD=.2, TAIL=.3, EVENTS=[], VOICE={}, GROUND={}, seat=lambda *a: 0).items()]
[SM.HP.setdefault(k, v) for k, v in acts.HANDS.items()]
MORE = os.path.exists(f"{HERE}/world.py") and re.search(r"^(?:.*;)?[ \t]*(?:import|from)[ \t]+(?:[\w \t,]*,[ \t]*)?more\b", open(f"{HERE}/world.py", encoding="utf8").read(), re.M)   # the film says "import more" (more.py): the movements must be known before the world is built
if MORE: import more_acts; more_acts.add(PO)
SM.poses(); CL and CL.seats(PO); SHOTS, GAP, HEAD, TAIL = SM.SHOTS, SM.GAP, SM.HEAD, SM.TAIL
LS = []; t = HEAD
for g in SCR:
    v = V[g["id"]]; t += GAP.get(g["id"], .25) if LS else 0; LS.append(dict(id=g["id"], r=g.get("who") or g.get("role", "narrator"), e=g.get("mood", "calm"), say=round(t * 30), n=math.ceil(v["dur"] * 30), env=motion.smooth_env(v["env"]), words=v["words"], t=v["text"], mouth=v.get("mouth") or [])); t += v["dur"]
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
def scl(s, n, f): return SIZE[n] * (CL.SCALE if CL else 1.) * kv((s.get("scale") or {}).get(n), (f - s["f0"]) / 30, 1)
def anticipate(keys):
    """classical anticipation: before a fast change the body first goes a little the other way"""
    o = [keys[0]]
    for a, b in zip(keys, keys[1:]):
        tr = b[5] if len(b) > 5 else .3
        if tr <= .26 and b[1] != a[1] and math.hypot(b[2] - a[2], b[3] - a[3]) < .8 and a[1] in PO and b[1] in PO and b[0] - a[0] > .22 and b[1] not in motion.AIR:
            n = f"~{a[1]}>{b[1]}"; PO.setdefault(n, blend(PO[a[1]], PO[b[1]], -.24)); PO[n].update({k: PO[a[1]].get(k, 0) for k in ("open", "smile")}); SM.HP.setdefault(n, SM.HP.get(a[1])); [q.add(n) for q in (motion.BUSY, motion.FAST) if b[1] in q]; o.append((b[0] - .13, n, a[2], a[3], a[4], .13))
        o.append(b)
    return o
for s in SH: s["act"] = {n: (k if s.get("noant") else anticipate(k)) for n, k in s["act"].items()}
FACES = {}   # classic: which drawing is on a face from when to when. It changes at once, on the word
def secs(s, a): return a if isinstance(a, (int, float)) else (when(a) - s["f0"]) / 30   # a time inside a shot may also be a word: (line, word, offset)
for s in SH if CL else ():
    s.setdefault("look", "gold")
    for n, v in (s.get("face") or {}).items(): FACES[s["key"], n] = [(secs(s, q[0]) if secs(s, q[0]) > .02 else -1, q[1] if isinstance(q[1], str) else CL.nearest(q[1]), secs(s, q[0]) + (q[2] if len(q) > 2 else 99)) for q in ([(0, v)] if isinstance(v, str) else v)]
HELD = {k for s in SH for k, K in (s.get("hold") or {}).items() if any(isinstance(q[1][0], str) and q[1][0] in s["act"] for q in K)}   # what people carry
for s in SH:
    s["face"] = {n: v if isinstance(v, str) else [(secs(s, q[0]), *q[1:]) for q in v] for n, v in (s.get("face") or {}).items()}
    assert isinstance(s["cam"], dict), f"shot {s['key']}: cam must be a move from cinema.py with why="
    s.setdefault("nocheat", not s.get("cheat", True)); [s.setdefault(k, {}) for k in ("jump", "ride", "go", "hold", "gest")]; s["face"] = {n: [(q[0] if q[0] > .02 else -1, FEEL[q[1]] if isinstance(q[1], str) else q[1], (q[2] if len(q) > 2 else 99) + (q[0] <= .02)) for q in ([(0, v)] if isinstance(v, str) else v)] for n, v in (s.get("face") or {}).items()}
    s.setdefault("hand", s["cam"].get("hand", 0)); "focus" in s["cam"] and s.setdefault("focus", s["cam"]["focus"])
CTX = {}
def path(s, k, t):
    """a vehicle at second t: x, y, facing (radians), distance driven. Riders use exactly the same numbers, so nobody slides off"""
    K = s["go"][k]; x, y, a = K[0][1], K[0][2], math.radians(K[0][3]); d = 0.
    for p, q in zip(K, K[1:]):
        if t <= p[0]: break
        e = clamp((t - p[0]) / (q[0] - p[0])); e = cinema.glide(e, *(q[4] if len(q) > 4 else (.35, .35))); D = math.dist(p[1:3], q[1:3]); d += D * e; x, y = mix(p[1], q[1], e), mix(p[2], q[2], e); a0, a1 = math.radians(p[3]), math.radians(q[3]); a = a0 + motion.norm(a1 - a0) * ss(e)
    return x, y, a, d
def follow(s, n):
    """where the camera finds a person or a vehicle: track("cab", ...) follows the car, and a rider is followed by the numbers of the vehicle"""
    v, off = s["ride"][n][:2] if n in s["ride"] else (n, (0, 0, 0))
    if v not in s["go"]: return cinema.where_from(s["act"][n], lambda t: scl(s, n, s["f0"] + t * 30))
    def f(t): x, y, a, _ = path(s, v, t); return x + off[0] * math.cos(a) - off[1] * math.sin(a), y + off[0] * math.sin(a) + off[1] * math.cos(a), off[2], scl(s, n, s["f0"] + t * 30) if n in s["act"] else 1.
    return f
def campose(s, f):
    """camera (position, target, lens, roll) at frame f"""
    if s["key"] not in CTX: W = {n: follow(s, n) for n in (*s["go"], *s["act"])}; CTX[s["key"]] = dict(dur=max(1, s["f1"] - s["f0"] - .5) / 30, where=lambda n, t: W[n](t), memo={})
    tr = (f - s["f0"]) / 30; pos, tg, ln, ro = s["cam"]["fn"](CTX[s["key"]], tr); w = cinema.handheld(tr + s["ph"], s["hand"]) if s["hand"] else Vector(); b = sum(.085 * math.exp(-(tr - h) * 8) for h in s.get("hit", ()) if tr >= h) * s.get("hitk", 1); j = Vector((math.sin(tr * 71), 0, math.sin(tr * 87 + 1))) * b
    return pos + w + j, tg + w * .4 + j * .5, ln, ro
BK = {}
def baked(s):
    if s["key"] not in BK: BK[s["key"]] = motion.bake(dict(s, f1=s["f1"] + 1), zlib.crc32(s["key"].encode()) % 1000, lambda n, f: scl(s, n, f), LS, lambda n: {SM.VOICE.get(n, n)}, lambda f: tuple(campose(s, f)[0])[:2], [], SM.seat)
    return BK[s["key"]]
FL = {}
def LOOKS_(): return importlib.import_module("looks").LOOKS
def fingerprint(s):
    """everything that can change the pictures of this shot, and nothing else: a word or a shot elsewhere must not cost a render"""
    H = lambda p: hashlib.sha1(open(p, "rb").read()).hexdigest() if os.path.exists(p) else ""; names = {k[1] for q in s["act"].values() for k in q}; path = [[round(x, 4) for x in (*p, *t, l, r)] for p, t, l, r in (campose(s, s["f0"] + g) for g in range(0, s["f1"] - s["f0"], 3))]
    d = dict(shot={k: v for k, v in s.items() if k not in ("at", "f0", "f1", "cam", "later")}, path=path, style="blocky", speech=[(l["say"] - s["f0"], l["words"], l["env"], l["mouth"]) for l in LS if l["r"] in {SM.VOICE.get(n, n) for n in s["act"]} and l["say"] < s["f1"] and l["say"] + l["n"] > s["f0"]], n=s["f1"] - s["f0"], poses={n: (PO.get(n), SM.HP.get(n), n in SM.TEAR, n in motion.BUSY, n in motion.FAST) for n in sorted(names)}, code=[H(f"{HERE}/world.py")] + [H(f"{LIB}/{p}") for p in ("engine.py", "people.py", "places.py", "places_out.py", "places_in.py", "looks.py", "acts.py", "fx.py", "../cinema.py", "../motion.py", "../storykit.py", "../rooms/kit.py", "../toonrig.py", "../toon25.py")] + ([H(f"{LIB}/fxmore.py")] if "import fxmore" in open(f"{HERE}/world.py", encoding="utf8").read() else []) + ([H(f"{LIB}/{p}") for p in ("fxmore.py", "more.py", "more_acts.py", "more_house.py", "more_map.py")] if MORE else []), blender=bpy.app.version_string)
    if CL: lk = LOOKS_(); d.update(body=[BODY, CL.stamp(), H(f"{LIB}/classic.py"), H(f"{LIB}/stage.py")], faces={n: FACES.get((s["key"], n)) for n in s["act"]}, sky=[stage.stamp(lk[k].get("hdr")) for k in ((s["look"],) if isinstance(s["look"], str) else s["look"][:2]) if k in lk], held=sorted(HELD & {*s["hold"]}), who=[(l["say"] - s["f0"], l["n"], l["r"]) for l in LS if l["say"] < s["f1"] and l["say"] + l["n"] > s["f0"]])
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
def headp(m, p): return m @ (Vector(p["hip"]) + Vector((math.sin(p.get("lean", 0)), math.sin(p.get("side", 0)), math.cos(p.get("lean", 0)))).normalized() * (CL.HEADC if CL else .86))
def mouth(s, n, g):
    """classic: the name of the mouth picture at this moment, or None. It changes with the sounds, without a slide in between"""
    f = s["f0"] + g; me = SM.VOICE.get(n, n)
    for l in LS:
        if l["r"] != me or not l["say"] - 1 <= f <= l["say"] + l["n"] + 2: continue
        t = (f - l["say"]) / 30 + .03
        if l["mouth"]: q = [m for m in l["mouth"] if m[0] <= t]; q = q[-1] if q else None; return None if not q or q[1] == "rest" or (len(q) > 2 and q[2] < .12) else q[1]
        e = l["env"]; v = e[clamp(int(f - l["say"]), 0, len(e) - 1)] if len(e) else 0; return "AI" if v > .55 else "E" if v > .22 else None
def calm(s, n):
    """classic: while somebody talks, their hands stay at the height of the chest, the one nearer to the camera lower, so that no arm hides the face. -> weight and near hand for every tick"""
    me = SM.VOICE.get(n, n); B = baked(s)[n]; w = [float(any(l["r"] == me and l["say"] - 8 <= s["f0"] + g <= l["say"] + l["n"] + 6 for l in LS) and q["nm"].split(">")[0].strip("~") in CL.TALKY) for g, q in enumerate(B)]; q = B[len(B) // 2]; c = campose(s, s["f0"] + len(B) // 2)[0]; a = motion.norm(math.atan2(c.y - q["y"], c.x - q["x"]) - q["fa"])
    return [sum(w[max(0, g - 4):g + 5]) / len(w[max(0, g - 4):g + 5]) for g in range(len(w))], 0 if a > 0 else 1
def speech(s, n, g):
    """mouth of a person who speaks, from the sounds of the voice file (or from its loudness when it has none)"""
    f = s["f0"] + g; me = SM.VOICE.get(n, n)
    for l in LS:
        if l["r"] != me or not l["mouth"]: continue
        t = (f - l["say"]) / 30 + .03
        if -.06 < t < l["n"] / 30 + .1:
            M = l["mouth"]; i = max((j for j, m in enumerate(M) if m[0] <= t), default=-1); a = M[i] if i >= 0 else [t - .1, "rest", 0]; b = M[i + 1] if i + 1 < len(M) else [l["n"] / 30 + .1, "rest", 0]; c = min(.075, (b[0] - a[0]) * .6); u = ss((t - (b[0] - c)) / c) if c > 0 else 1; A, B_ = (tuple(q * (m[2] if j == 0 else 1) for j, q in enumerate(VIS.get(m[1], VIS["etc"]))) for m in (a, b)); return tuple(mix(x, y, u) for x, y in zip(A, B_))
def holds(s, n, t):
    """does this person carry something with both hands at second t?"""
    for K in s["hold"].values():
        q = [q for q in K if q[0] <= t]; q = q[-1] if q else K[0]
        if q[1][0] == n and q[1][1] == "both": return True
    return False
GROUNDS = dict(SM.GROUND)   # the measured floors are added as soon as the places are built
PRE = {}
def frames(s, n):
    """root matrix and pose of an actor on every frame of the shot"""
    if (s["key"], n) not in FL:
        o = []; rn = (s.get("run") or {}).get(n); far = 0; last = None
        for g, q in enumerate(baked(s)[n]):
            tr = g / 30; z = kv((s.get("z") or {}).get(n), tr); k = scl(s, n, s["f0"] + g); p = q["p"]; far += math.dist(last, (q["x"], q["y"])) if last else 0; last = (q["x"], q["y"]); p = runcycle(p, rn, tr, far / k) if rn else p; p["hp"] = SM.HP.get(q["nm"]) or ("relax", "relax"); p["tear"] = float(q["nm"] in SM.TEAR); p.update(mw=1., teeth=1., round=0., lid=0., blush=0., sweat=0., one=0.); p["tilt"] = p.get("tilt", 0) + .5 * p.get("side", 0); CL and (CL.feet_wide(p), p.update(nm=q["nm"], **({"slide": .06} if n in s["ride"] else {}))); o.append((Matrix.Translation((q["x"], q["y"], q["z"] + z + (0 if CL else .022))) @ Matrix.Rotation(q["fa"], 4, "Z") @ Matrix.Scale(k, 4), p))
        G = GROUNDS.get(s["set"])
        for g, (m, p) in enumerate(o):   # hills: the body stands on the ground under it, every foot on the ground under that foot
            if G: z0 = G(m.translation.x, m.translation.y); m.translation.z += z0; p["feet"] = [(q[0], q[1], q[2] + clamp((G(*(m @ Vector(q)).xy) - z0) / k, -.35, .35)) for q in p["feet"]]
            for j in s["jump"].get(n, ()): acts.jump(m, p, g / 30 - j[0], j[1], j[2] * k, not holds(s, n, g / 30))
            for j in s["gest"].get(n, ()): acts.gesture(p, g / 30 - j[0], j[1])
        if CL:
            C_, nr = calm(s, n)
            for g, (m, p) in enumerate(o): p["calm"] = (C_[g], nr); CL.body_pose(p)
        if not rn and n not in s.get("stiff", ()): o = follow_through(o, .85)
        if n in s["ride"]:   # the seat of a vehicle carries the whole body
            v, off, *deg = s["ride"][n]
            for g, (m, p) in enumerate(o): x, y, a, _ = path(s, v, g / 30); k = scl(s, n, s["f0"] + g); m.identity(); m @= Matrix.Translation((x, y, (G(x, y) if G else 0))) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Translation(off) @ Matrix.Rotation(math.radians(deg[0] if deg else 0), 4, "Z") @ Matrix.Scale(k, 4)
        if n in s.get("shiver", {}): a = s["shiver"][n]; o = [(m, dict(p, hands=[tuple(c + a * math.sin(g * 2.1 + i * 1.7 + j * 2.3) for j, c in enumerate(h)) for i, h in enumerate(p["hands"])], lean=p.get("lean", 0) + a * .8 * math.sin(g * 1.7))) for g, (m, p) in enumerate(o)]
        fc, ey = (s.get("face") or {}).get(n, ()), (s.get("eyes") or {}).get(n, ())
        if fc or ey:
            PRE[(s["key"], n)] = o   # two people who look at each other: the second one sees where the first one stands, before their head turns
            def there(q): return PRE[(s["key"], q)] if (s["key"], q) in PRE and (s["key"], q) not in FL else frames(s, q)
            def target(q, g): return Vector(q) if not isinstance(q, str) else headp(*there(q)[min(g, len(there(q)) - 1)]) if q in s["act"] else Vector(campose(s, s["f0"] + g)[0])   # "camera" = straight at the viewer
            if CL: fc = (); tg_ = target; target = lambda q, g: tg_(q, g) - Vector((0, 0, (CL.HEADC - .86) * o[min(g, len(o) - 1)][0].to_scale().z))   # act_face looks from the height of the older head
            o = cinema.act_face(o, fc, ey, target, None if s.get("nocheat") else lambda g: campose(s, s["f0"] + g)[0])
        if n not in s.get("stiff", ()) and not CL: ph = sum(map(ord, n)); o = [(m, dict(p, brow=p.get("brow", 0) + .05 * math.sin(g * .061 + ph) + .03 * math.sin(g * .137 + ph * 2), smile=p.get("smile", 0) + .035 * math.sin(g * .083 + ph * 3))) for g, (m, p) in enumerate(o)]   # a face that rests is never frozen
        me = SM.VOICE.get(n, n)   # the words win over the mouth of the feeling; what the feeling does to eyes, brows and corners of the mouth stays
        for g, (m, p) in enumerate(o):
            if CL: q = [k for k in FACES.get((s["key"], n), ()) if k[0] <= g / 30 < k[2]]; p["face"] = q[-1][1] if q else CL.of_pose(p["nm"], PO); p["vis"] = mouth(s, n, g); q = FEEL.get(p["face"], {}); p.update({k: q.get(k, 1. if k == "wide" else 0.) for k in ("brow", "wide", "smile", "open")}); p["open"] = VIS[p["vis"]][0] if p["vis"] in VIS else p["open"]; continue   # the picture on the face in numbers: wide eyes do not blink, and the checks can read it
            v = speech(s, n, g); f_ = s["f0"] + g
            if v: p["open"], p["round"], p["mw"], p["teeth"] = v; p["smile"] = p.get("smile", 0) * .55
            elif any(l["r"] == me and not l["mouth"] and l["say"] <= f_ <= l["say"] + l["n"] for l in LS): p["open"] = baked(s)[n][g]["p"]["open"]
        if MORE: o = more_acts.post(s, n, o, globals())
        # hit-stop: on a big blow everybody holds still for a moment, then the action goes on from there
        st = lambda g: g - sum(clamp(g - t0 * 30, 0, d) for t0, d in s.get("stop", ())); FL[(s["key"], n)] = [o[clamp(round(st(g)), 0, len(o) - 1)] for g in range(len(o))]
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
        B = baked(s); N = s["f1"] - s["f0"]; P_ = dict(k=s["key"], f=s["f0"], d=N, set=s["set"], look=s["look"], later=s.get("later"), style="blocky", move=s["cam"]["move"], why=s["cam"]["why"], holds=s.get("holds"), idea=s.get("idea"), cam=[], people={n: [] for n in s["act"]}, views={n: [] for n in s["act"]}, face=sorted(s.get("face") or {}), eyes=sorted(s.get("eyes") or {}), subject=s.get("focus") if isinstance(s.get("focus"), str) else None); PLAN.append(P_)
        for g in (0, N // 2, N - 1):
            c = campose(s, s["f0"] + g); P_["cam"].append([[round(x, 3) for x in c[0]], [round(x, 3) for x in c[1]], round(c[2], 2)])
            for n in s["act"]: m, p = frames(s, n)[g]; h_ = headp(m, p); v = onscreen(h_, c); fw = m.to_3x3() @ Vector((1, 0, 0)); P_["people"][n].append(dict(x=round(m.translation.x, 3), y=round(m.translation.y, 3), z=round(m.translation.z, 3), face=round(math.degrees(math.atan2(fw.y, fw.x))), at=v, r=round(.32 * m.to_scale().x * c[2] / 36 / v[2], 4) if v else None, pose=B[n][g]["nm"], hip=round(p["hip"][2], 2)))
        for n, keys in s["act"].items():
            if not s.get("raw") and n not in s["ride"]:
                pl = motion.Plan(keys, lambda t, n=n: scl(s, n, s["f0"]), lambda nm, k: 0, None); steps += [s["f0"] + round(q[1] * 30) for a in (0, 1) for q in pl.steps[a] if q[4] and s["f0"] + q[1] * 30 < s["f1"]]
            fr = B[n]
            for g in range(1, len(fr)):
                a, b = fr[g - 1], fr[g]; dh = max(math.dist(a["p"]["hands"][q], b["p"]["hands"][q]) for q in (0, 1)); dr = math.dist((a["x"], a["y"]), (b["x"], b["y"]))
                if (dh > .34 or dr > .26) and n not in s["ride"]: bad.append(f"{s['key']} {n} f{g} hand {dh:.2f} body {dr:.2f} {b['nm']}")
                if not s.get("raw") and n not in s["ride"] and not s["jump"].get(n):  # planted feet must not slide
                    for q in (0, 1):
                        A, Z = [frames(s, n)[h][0] @ Vector(frames(s, n)[h][1]["feet"][q]) for h in (g - 1, g)]
                        if max(A.z, Z.z) < (.012 if CL else .034) and (A - Z).length > .022: bad.append(f"{s['key']} {n} f{g} foot slides {(A - Z).length:.3f}")
    os.makedirs(FD, exist_ok=True); json.dump(dict(total=TOTAL, shots=[dict(k=s["key"], f=s["f0"], d=s["f1"] - s["f0"], set=s["set"], look=s["look"] if isinstance(s["look"], str) else s["look"][1], hit=[s["f0"] + round(h * 30) for h in s.get("hit", ())]) for s in SH], lines=[dict(id=l["id"], f=l["say"], n=l["n"], t=l["t"], words=l["words"]) for l in LS], steps=sorted(set(steps)), fx=[dict(e, f=next(s["f0"] for s in SH if s["key"] == e["s"]) + round(e["t"] * 30)) for e in SM.EVENTS]), open(f"{FD}/film.json", "w")); json.dump(C, open(f"{FD}/camera.json", "w")); json.dump(dict(wide=bool(WIDE), shots=PLAN, **(dict(body=BODY, fallback=CL.FALLBACK) if CL else {})), open(f"{FD}/plan.json", "w"), indent=1)
    CL and print("BODY", BODY, CL.FALLBACK or "Starter Rig"); print("FILM", TOTAL, f"{TOTAL / 30:.1f}s", len(SH), "shots"); [print(i, s["key"], s["f0"], f"{(s['f1'] - s['f0']) / 30:.2f}s", f"{s['cam']['move']}: {s['cam']['why']}") for i, s in enumerate(SH)]; print(len(bad), "motion warnings"); [print("MOVE", q) for q in bad[:25]]; sys.exit(0)

import world as WD
from world import *
import numpy as np
import places, fx
from people import Block
class Person(CL.ClassicBlock if CL else Block):
    def prep(s, frames, wind=(.25, 0)): super().prep(frames, wind); s.blink = cinema.blinks(frames, s.off + len(frames))
USED = {n for q in SH for n in q["act"]}; CAST = {n: Person(n, *(v if isinstance(v, tuple) else (v,))) for n, v in WD.CAST.items() if n in USED or not hasattr(SM, "SHOTS")}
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
def floors(name, X=11.03, Y=7.01, st=.173):
    """how high the floor is under every spot (a pavement, a rug, a path): measured from above on the finished place, only flat ground below 20 cm; blades of grass and chair legs are smoothed away"""
    L = [o for o in SETS[name] if o.type == "MESH" and o.visible_shadow]; nx, ny = round(2 * X / st) + 1, round(2 * Y / st) + 1; H = np.zeros((nx, ny)); IN = [o.matrix_world.inverted() for o in L]
    for i in range(nx):
        for j in range(ny):
            for o, m in zip(L, IN):
                v = m.to_3x3() @ Vector((0, 0, -1)); hit, loc, nr, _ = o.ray_cast(m @ Vector((i * st - X, j * st - Y, .20)), v.normalized(), distance=v.length * .2)
                if hit and (o.matrix_world.to_3x3() @ nr).normalized().z > .95: H[i, j] = max(H[i, j], (o.matrix_world @ loc).z)
    q = np.pad(H, 1, "edge"); H = np.percentile(np.stack([q[a:a + nx, b:b + ny] for a in range(3) for b in range(3)]), 65, axis=0, method="nearest"); H[H < .008] = 0
    return (lambda x, y: float(H[min(max(round((x + X) / st), 0), nx - 1), min(max(round((y + Y) / st), 0), ny - 1)])) if H.max() > 0 else None
bpy.context.view_layer.update(); GROUNDS.update({n: floors(n) for n in SETS if n not in SM.GROUND}); FL.clear()
for n in SETS: SETS[n] += kids(WD.MOVING.get(n, []))
SUN = light("SUN", (-4, -7, 9), 2.6); KEY = light("AREA", (0, -1.5, 4), 100, 3); RIM = light("AREA", (0, 3, 4), 0, 2.2); SUN.data.angle = .03; RIM.data.use_shadow = False; ACT = bpy.data.collections.new("actors"); [ACT.objects.link(o) for r in CAST.values() for o in r.objs]
for o, q in ((SUN, .5), (KEY, .3), (RIM, .12)): o.rotation_mode = "QUATERNION"; o.data.specular_factor = q   # light from behind must not turn a flat face grey
try: RIM.light_linking.receiver_collection = ACT   # the edge light touches only the people, never the walls
except AttributeError: print("no light linking")
E_ = sc.eevee; E_.shadow_pool_size = "1024"; E_.use_raytracing = True; E_.use_fast_gi = True; E_.fast_gi_method = "GLOBAL_ILLUMINATION"; E_.fast_gi_distance = 3.
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_width = cam.sensor_height = 36; cam.sensor_fit = "VERTICAL"; cam.dof.use_dof = True; cam.clip_end = 400; cam.clip_start = .05; co.rotation_mode = "QUATERNION"; GR = cinema.grade(*getattr(WD, "GRADE", ("#8a90c8", "#fff0dc", 1.05, 1.12)))
# ---- sky: gradient by direction, stars at night
wt = sc.world.node_tree; WN = wt.nodes; bg = WN["Background"]; tc = WN.new("ShaderNodeTexCoord"); sx = WN.new("ShaderNodeSeparateXYZ"); mr = WN.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -.02; mr.inputs[2].default_value = .55; mc = WN.new("ShaderNodeMix"); mc.data_type = "RGBA"; CI = [q for q in mc.inputs if q.type == "RGBA"]; vo = WN.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 46; lt = WN.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = .055; st = WN.new("ShaderNodeMath"); st.operation = "MULTIPLY"; ad = WN.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; AI = [q for q in ad.inputs if q.type == "RGBA"]; AI[1].default_value = (.9, .92, 1, 1); wl = wt.links
wl.new(tc.outputs["Generated"], sx.inputs[0]); wl.new(sx.outputs[2], mr.inputs[0]); wl.new(mr.outputs[0], mc.inputs[0]); wl.new(tc.outputs["Generated"], vo.inputs["Vector"]); wl.new(vo.outputs["Distance"], lt.inputs[0]); wl.new(lt.outputs[0], st.inputs[0]); wl.new(st.outputs[0], ad.inputs[0]); wl.new([q for q in mc.outputs if q.type == "RGBA"][0], AI[0]); wl.new([q for q in ad.outputs if q.type == "RGBA"][0], bg.inputs[0])
def looks(k): a = WD.LOOKS.get(k) or LOOKS_()[k]; return [lin(a["low"]), lin(a["high"]), a["sky"], a["sun"], lin(a["suncol"]), a["dir"], a["key"], lin(a["keycol"]), lin(a["rim"]), a["rimk"], a["night"], lin(a["fog"][0]), *a["fog"][1:], *(stage.spec(a) if CL else ())]
def look_at(s, tr):
    if isinstance(s["look"], str): return looks(s["look"])
    a, b, t0, t1 = s["look"]; e = ss((tr - t0) / (t1 - t0)); return [mix(x, y, e) if isinstance(x, (int, float)) else tuple(mix(p, q, e) for p, q in zip(x, y)) for x, y in zip(looks(a), looks(b))]
def mcol(m, c, k): e = next(n for n in m.node_tree.nodes if n.type == "EMISSION"); e.inputs[0].default_value = (*c, 1); e.inputs[1].default_value = k
COLL = sc.collection; IN = {}; cur = [None]
if CL:   # every person has own lights; the shared key and rim light only the place
    SKY = stage.Sky(sc.world, bg); STARS = stage.Stars(CAST); NOP = bpy.data.collections.new("no_people"); [NOP.objects.link(o) for r in CAST.values() for o in r.objs]; KEY.light_linking.receiver_collection = NOP; GLARE = next((q for q in sc.compositing_node_group.nodes if q.type == "GLARE"), None) if getattr(sc, "compositing_node_group", None) else None
    for q in NOP.collection_objects: q.light_linking.link_state = "EXCLUDE"
    for n, c in CAST.items(): c.objs += list(STARS.L[n].values())
PUFM = glow("puff", "#e8d3a4", 1); PUFF = []
for i in range(27):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=10, radius=1); o = bpy.context.object; o.data.materials.append(PUFM); o.visible_shadow = False
    for c in list(o.users_collection): c.objects.unlink(o)
    COLL.objects.link(o); PUFF.append(o)
AIR = getattr(WD, "AIR", {}); FX = fx.Fx(); THINGS = places.THINGS; TK = {n: kids([o]) for n, o in THINGS.items()}
for g in (*SETS.values(), PUFF, FX.objs, *TK.values(), *AIR.values(), *[r.objs for r in CAST.values()]):
    for o in g: IN[o] = True
bpy.context.view_layer.update()
def half(k):
    """half depth and half width of a thing"""
    P = [o.matrix_basis @ Vector(c) if o is not THINGS[k] else Vector(c) for o in TK[k] if o.type == "MESH" for c in o.bound_box]; return max(abs(q.x) for q in P), max(abs(q.y) for q in P)
def small(k):
    """a small thing that somebody carries in the film, in the hand of a classic person"""
    return CL and k in HELD and max(half(k)) < .24
def beyond(s, k):
    """how far a small thing is pushed out of the big hand, along the arm: only its edge stays in the hand, so one sees what it is"""
    if not small(k): return 0
    z = max((o.matrix_basis @ Vector(c) if o is not THINGS[k] else Vector(c)).z for o in TK[k] if o.type == "MESH" for c in o.bound_box); return max(0, z * thick(s, k) - .02)
def thick(s, k):
    """size of a thing. The classic people have big hands: small things that somebody carries in the film are drawn larger, in every shot, so they never change size over a cut"""
    if k in s.get("size", {}): return s["size"][k]
    return 1.4 if small(k) else 1.
def around(s, n):
    """hands that carry a thing lie on its two sides, whatever its size: never inside it, never beside it in the air"""
    o = frames(s, n)
    for k, K in s["hold"].items():
        hx, hy = (q * thick(s, k) for q in half(k))
        for i, q in enumerate(K):
            if q[1][0] != n or q[1][1] != "both": continue
            t0, t1 = q[0] if i else -9, K[i + 1][0] if i + 1 < len(K) else 1e9; N = []
            for g, (m, p) in enumerate(o):
                t = g / 30; e = ss((t - t0 + .20) / .20) * (1 - ss((t - t1) / .18)); z = m.to_scale().x; f = p["hip"][0] + math.sin(p.get("lean", 0)) * .30 + .165 + hx / z; gap = .046
                if CL: f = p["hip"][0] + math.sin(p.get("lean", 0)) * .55 + .5 * CL.U + .02 + (hx * (1 - CL.FRONT)) / z - .06; gap = .5 * CL.U
                N.append((m, dict(p, hands=[(mix(h[0], max(h[0], f), e), mix(h[1], sy * (hy / z + gap), e), h[2]) for sy, h in zip((1, -1), p["hands"])]) if e > 0 else p))
            o = N
    return o
def vis(s):
    if cur[0] is s: return
    cur[0] = s; want = set(SETS[s["set"]]) - set(s.get("without", ()))
    want.update(AIR.get(s["set"], ()))
    if s.get("puff"): want.update(PUFF)
    want.update(FX.objs if s.get("fx") else ()); [want.update(TK[k]) for k in {*s["go"], *s["hold"]}]
    for n in s["act"]:
        want.update(CAST[n].objs); CAST[n].prep(around(s, n), WD.WIND.get(s["set"], (.1, 0)))
        CAST[n].hands = [None, None]
    for o, there in IN.items():
        w = o in want
        if w and not there: COLL.objects.link(o)
        elif there and not w: COLL.objects.unlink(o)
        IN[o] = w; o.hide_render = False
def place(s, w, kn=None):
    """where a held thing is: (person, "L" | "R" | "both" | "back" | "head"[, Matrix, or "up" for a cup in one hand]) or a fixed point (x, y, z[, degrees])"""
    if isinstance(w[0], str):
        if w[0] in THINGS and w[0] not in CAST: return THINGS[w[0]].matrix_world @ (w[1] if len(w) > 1 else Matrix())   # on another thing (a box on a cart): (thing, Matrix)
        c = CAST[w[0]]; k = w[1]
        if k in "LR" and len(w) > 2 and isinstance(w[2], str):   # (person, "R", "up"): a cup stands upright at the end of the arm, however the arm is held
            m = c.grip("LR".index(k)); z = [(o.matrix_basis @ Vector(q) if o is not THINGS[kn] else Vector(q)).z for o in TK[kn] if o.type == "MESH" for q in o.bound_box]; t = thick(s, kn); ax = -(m.to_quaternion() @ Vector((0, 0, 1))); flat = 1 - abs(ax.z)
            return Matrix.LocRotScale(m.translation + ax * (half(kn)[0] * t * flat + max(z) * t * (1 - flat) * (ax.z < 0)) - Vector((0, 0, (max(z) + min(z)) / 2 * t * flat)), c.root.to_quaternion(), Vector((c.k,) * 3))
        if k in "LR": return c.grip("LR".index(k)) @ Matrix.Translation((0, 0, -beyond(s, kn) / c.k if kn else 0)) @ (w[2] if len(w) > 2 else Matrix())
        if k == "both": a, b = (c.both(0), c.both(1)) if CL else (c.grip(0), c.grip(1)); m = c.root.to_quaternion().slerp(c.ob["chest"].matrix_world.to_quaternion(), .3).to_matrix().to_4x4() @ Matrix.Scale(c.k, 4); m.translation = (a.translation + b.translation) / 2; fw = c.root.to_quaternion() @ Vector((1, 0, 0)); m.translation += fw * half(kn)[0] * thick(s, kn) * CL.FRONT if CL and kn else Vector(); return m @ (w[2] if len(w) > 2 else Matrix())
        return c.ob[dict(back="chest", head="head", chest="chest")[k]].matrix_world @ (w[2] if len(w) > 2 else Matrix())
    G = GROUNDS.get(s["set"]); return Matrix.Translation((w[0], w[1], w[2] + (G(w[0], w[1]) if G else 0))) @ Matrix.Rotation(math.radians(w[3] if len(w) > 3 else 0), 4, "Z")
def carry(s, tr):
    for k, K in s["hold"].items():
        i = max((j for j, q in enumerate(K) if q[0] <= tr), default=0); q = K[i]; m = place(s, q[1], k); d = q[2] if len(q) > 2 else 0
        if i and d and tr < q[0] + d:   # flies or moves from the last place to the new one
            u = (tr - q[0]) / d; a = place(s, K[i - 1][1], k); h = q[3] if len(q) > 3 else 0; e = u if h else ss(u); p = a.translation.lerp(m.translation, e) + Vector((0, 0, 4 * h * u * (1 - u))); r_ = a.to_quaternion().slerp(m.to_quaternion(), e); sp = (q[4] if len(q) > 4 else 0) * 2 * PI * u; m = Matrix.LocRotScale(p, r_ @ Quaternion((1, 0, 0), sp), Vector((mix(a.to_scale().x, m.to_scale().x, e),) * 3))
        THINGS[k].matrix_world = Matrix.LocRotScale(m.translation, m.to_quaternion(), Vector((thick(s, k),) * 3))   # a thing keeps its own size, whoever holds it
def setframe(f):
    """f may be fractional"""
    s = next(q for q in reversed(SH) if q["f0"] <= f + 1e-6); vis(s); g = f - s["f0"]; tr = g / 30; T = tr + s["ph"]; A = look_at(s, tr); pos, tg, ln, ro = campose(s, f); ni = A[10]
    CI[0].default_value = (*A[0], 1); CI[1].default_value = (*A[1], 1); bg.inputs[1].default_value = A[2]; st.inputs[1].default_value = clamp(ni * 2 - 1); SUN.data.energy = A[3]; SUN.data.color = A[4]; SUN.rotation_quaternion = Vector(A[5]).to_track_quat("-Z", "Y"); KEY.data.energy = A[6] * s.get("soft", 1); KEY.data.color = A[7]; places.fog(*A[11:15])
    for n in s["act"]: CAST[n].set(g, pos, tg)
    if CL:
        X = A[15:]; sc.view_settings.exposure = X[0]; nm = s["look"] if isinstance(s["look"], str) else s["look"][int(tr > sum(s["look"][2:4]) / 2)]; SKY.use((WD.LOOKS.get(nm) or LOOKS_()[nm]).get("hdr"), A[5]); N2 = (s["f1"] - s["f0"]) // 2
        if GLARE: GLARE.inputs["Strength"].default_value = X[1]
        for n in s["act"]: q = frames(s, n)[N2]; fw = q[0].to_3x3() @ Vector((1, 0, 0)); STARS.aim(n, CAST[n], s["key"], campose(s, s["f0"] + N2)[0], math.atan2(fw.y, fw.x) + q[1].get("yaw", 0), X, A[5], headp(*q))
    for k in s["go"]:
        x, y, a, d = path(s, k, tr); G = GROUNDS.get(s["set"]); THINGS[k].matrix_world = Matrix.Translation((x, y, G(x, y) if G else 0)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Rotation(.006 * math.sin(T * 21) * bool(d) + 0, 4, "X"); places.wheels(k, d)
    carry(s, tr); s.get("fx") and FX.draw(s["fx"], tr); places.live(s, tr, T, kv, clamp(ni))
    WD.move(s, tr, T, ni, CAST, kv)
    if s.get("puff"):  # drawn dust: round clouds that shoot out, slow down and shrink away
        mcol(PUFM, lin(getattr(WD, "DUST", {}).get(s["look"] if isinstance(s["look"], str) else s["look"][1], "#ecd9ae")), 1); Q_ = s["puff"]; m_ = 27 // len(Q_)
        for i, o in enumerate(PUFF):
            j = i // m_; ok = j < len(Q_); T0, x, y, z0, k = Q_[min(j, len(Q_) - 1)]; q = i % m_; v = (tr - T0) / (.42 + .20 * ((q * .37) % 1)); ok = ok and 0 <= v < 1; hide(o, not ok)
            if ok: a = q * 2.4 + j; e = 1 - (1 - v) ** 3; dd = k * (.25 + .75 * ((q * .61) % 1)) * e; r = k * (.13 + .10 * ((q * .43) % 1)) * min(1, v * 9) * (1 - v) ** .7; o.matrix_world = TR((x + math.cos(a) * dd, y + math.sin(a) * dd * .45, max(r * .6, z0 + k * .32 * e * ((q * .29) % 1)))) @ Matrix.Diagonal((r, r, r * .86, 1))
    fo = s.get("focus"); D_ = lambda n: (CAST[n].headP - pos).length if isinstance(n, str) else (Vector(n) - pos).length if isinstance(n, tuple) else n
    if isinstance(fo, list): fo = kv([(a, D_(n)) for a, n in fo], tr)
    elif fo: fo = D_(fo)
    cam.dof.focus_distance = fo or (tg - pos).length; cam.dof.aperture_fstop = s.get("fstop", 1.6); co.location = pos; co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), ro); cam.lens = ln
    KP = Vector((tg.x - .4, tg.y - 2.6, tg.z + 2.4)); KEY.location = KP; KEY.rotation_quaternion = (tg - KP).to_track_quat("-Z", "Y"); vd = (tg - pos).normalized(); D0 = Vector(A[5]); sd = -1 if D0.x > 0 else 1; RP = tg + Vector((vd.x, vd.y, 0)).normalized() * 2.6 + Vector((vd.y, -vd.x, 0)).normalized() * sd * -1.9 + Vector((0, 0, 1.9)); RIM.location = RP; RIM.rotation_quaternion = (tg - RP).to_track_quat("-Z", "Y"); RIM.data.color = A[8]; RIM.data.energy = 0 if CL else A[9] * max(.3, min(6, (tg - pos).length / 3)); return s
if PROBE:
    X = []; own = {o.name for r in CAST.values() for o in r.objs} | {o.name for o in (*PUFF, *FX.objs)} | {o.name for v in AIR.values() for o in v}; FG = {o.name for o in getattr(WD, "FRONT", ())}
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
                elif CL and (who := CL.covered(CAST[n], p, lambda o, d, l: sc.ray_cast(dg, o, d, distance=l))) and who not in FG: hid.setdefault(n, []).append((g, who))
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
    if not JOB["chunks"]:   # opened by tools/scene_audit.py: it knows from the name of a pose that somebody is in the air, so the jumps get such a name (only here, after the fingerprints and the movement are fixed)
        seen = {s["key"]: fingerprint(s) for s in SH}; fingerprint = lambda s: seen[s["key"]]
        for s in SH:
            for n, J in s["jump"].items():
                frames(s, n); K = list(s["act"][n]); nm = lambda t: next((q for q in reversed(K) if q[0] <= t), K[0])
                for j in J: a = nm(j[0]); b = nm(j[0] + j[1]); K = sorted([q for q in K if not j[0] - .1 <= q[0] <= j[0] + j[1] + .05] + [(j[0] - .1, "leap", *a[2:]), (j[0] + j[1] + .05, *b[1:])], key=lambda q: q[0])
                s["act"][n] = K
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
    pic = f"{OUT}/f_{f:05d}.jpg"
    if os.path.exists(pic) and os.path.getsize(pic) > 4000: continue
    shoot(f, pic); n += 1
print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True)
