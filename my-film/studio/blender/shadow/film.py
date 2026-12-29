"""Renderer of "What If Shadows Could Fight?" version 2.  Shots in shots.py, sets in world.py, people in ../toon25.py, living shadows in ../shadow25.py, acting in ../motion.py.
  blender -b --factory-startup -P studio/blender/shadow/film.py -- <out> data                               timeline, camera track and events for Remotion, motion audit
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
FD = os.path.join(HERE, "../../../src/films/shadow2"); SCR = json.load(open(f"{FD}/script.json", encoding="utf8"))["segments"]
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
LIVING = ("B", "W", "E")  # living shadows
SIZE = dict(E=.98, Y=.95, M=1.12, G=.85, Yk=.66, Gk=.50, K1=.92, K2=.96, B=1.5, W=.62)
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
        if n in s.get("shiver", {}): a = s["shiver"][n]; o = [(m, dict(p, hands=[tuple(c + a * math.sin(g * 2.1 + i * 1.7 + j * 2.3) for j, c in enumerate(h)) for i, h in enumerate(p["hands"])], lean=p.get("lean", 0) + a * .8 * math.sin(g * 1.7))) for g, (m, p) in enumerate(o)]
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
                if (dh > .34 or dr > .26) and n not in LIVING: bad.append(f"{s['key']} {n} f{g} hand {dh:.2f} body {dr:.2f} {b['nm']}")
                if n not in LIVING and not s.get("raw"):  # planted feet must not slide
                    for q in (0, 1):
                        A, Z = [frames(s, n)[h][0] @ Vector(frames(s, n)[h][1]["feet"][q]) for h in (g - 1, g)]
                        if A.z < .012 and Z.z < .012 and (A - Z).length > .022: bad.append(f"{s['key']} {n} f{g} foot slides {(A - Z).length:.3f}")
    json.dump(dict(total=TOTAL, shots=[dict(k=s["key"], f=s["f0"], d=s["f1"] - s["f0"], set=s["set"], look=s["look"] if isinstance(s["look"], str) else s["look"][1], hit=[s["f0"] + round(h * 30) for h in s.get("hit", ())]) for s in SH], lines=[dict(id=l["id"], f=l["say"], n=l["n"], t=l["t"], words=l["words"]) for l in LS], steps=sorted(set(steps)), fx=[dict(e, f=next(s["f0"] for s in SH if s["key"] == e["s"]) + round(e["t"] * 30)) for e in SM.EVENTS]), open(f"{FD}/film.json", "w")); json.dump(C, open(f"{FD}/camera.json", "w"))
    print("FILM", TOTAL, f"{TOTAL / 30:.1f}s", len(SH), "shots"); [print(i, s["key"], s["f0"], f"{(s['f1'] - s['f0']) / 30:.2f}s") for i, s in enumerate(SH)]; print(len(bad), "motion warnings"); [print("MOVE", q) for q in bad[:25]]; sys.exit(0)

from world import *
import numpy as np
from toon25 import Toon, LOOKS, LONG
from shadow25 import Beast, Wisp, Cast, Tether, Strands, WISP
# the night of the fire is years ago: same faces, same hair ties, other clothes
LOOKS["herokid"] = dict(LOOKS["hero"], top="#5fa0b4", trim="#d8ecf0", pants="#7a5a44", cuff="#94705a", shoe="#4a3a5a", scarf=None, bag=0)
LOOKS["sisterup"] = dict(LOOKS["sister"], hairdef=LONG, head=1.10, sh=.190, neck=1.15)
LOOKS["sisterkid"] = dict(LOOKS["sister"], top="#f0b43c", trim="#fff2d8", pants="#6a4a7a", shoe="#7a4a3a")
FOE = dict(WISP, dark=dict(body="#05180f", rim="#54e08a", eye="#eafff0", halo="#35c878", rk=1.5, ek=2.2), mat="wraithg")
CAST = dict(Y=Toon("Y", LOOKS["hero"], 34), M=Toon("M", LOOKS["magnus"], 50), G=Toon("G", LOOKS["sisterup"], 61), Yk=Toon("Yk", LOOKS["herokid"], 12), Gk=Toon("Gk", LOOKS["sisterkid"], 22), E=Wisp("E", FOE, off=31), K1=Toon("K1", LOOKS["town1"], 5), K2=Toon("K2", LOOKS["town2"], 17), B=Beast("B", off=9), W=Wisp("W", off=77))
WALLW = Wisp("WW", off=77); THROW, TIEB, TIEW, THR = Cast("throw", "wraithb"), Tether("tieb"), Tether("tiew", "#7cc4ff", "#0b1030"), Strands("thr"); FXO = [THROW.o, TIEB.o, TIEW.o, THR.o]
DYN = [o for o, *_ in BUNT] + [o for o, *_ in WASH]; DY = set(kids(DYN)); SETS["plaza2"] = [o for o in SETS["plaza2"] if o not in DY]
def merge(name):
    os_ = [o for o in SETS[name] if o.type == "MESH"]; bpy.context.view_layer.update(); mw = {o: o.matrix_world.copy() for o in os_}
    for o in os_: o.parent = None; o.matrix_world = mw[o]
    bpy.context.view_layer.update(); keep = [o for o in SETS[name] if o.type != "MESH"]
    for grp in ([o for o in os_ if o.visible_shadow], [o for o in os_ if not o.visible_shadow]):
        if len(grp) > 1:
            with bpy.context.temp_override(active_object=grp[0], object=grp[0], selected_objects=grp, selected_editable_objects=grp): bpy.ops.object.join()
        keep += grp[:1]
    SETS[name] = keep
for n in ("plaza", "plaza2", "gate", "strings"): merge(n)
SETS["plaza"] += SETS["plaza2"] + SETS["strings"] + kids(DYN)
SUN = light("SUN", (-4, -7, 9), 2.6); KEY = light("AREA", (0, -1.5, 4), 100, 3); PT = light("POINT", (0, 0, 0), 0, col="#ffb050"); SUN.data.angle = .012; PT.data.shadow_soft_size = .08; LN = [light("POINT", (x - (.25 if x > 0 else -.25), y, z), 0, col="#ffb050") for x, y, z in LPOS]; GLOWL = light("POINT", (-3, 2.6, 2.2), 0, col="#ff7a30"); GLOWL.data.shadow_soft_size = .6
for o in LN: o.data.shadow_soft_size = .1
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
 day=("#ffd9a0", "#6aa8dc", .62, 3.5, "#ffe2a8", (.62, .5, -.72), 45, "#ffffff", (1, .98, .95), "#5a4470", "#fff0c0", .7, 0), noon=("#ffeec0", "#5fb0ea", .72, 4.0, "#fff4d0", (.02, .10, -1), 90, "#ffffff", (1, 1, 1), "#5a4470", "#ffffff", .6, 0), dusk=("#ff9a5a", "#5a3a86", .5, 1.9, "#ff8a4a", (.8, .3, -.4), 40, "#ffb080", (.95, .82, .84), "#3c2450", "#ffb070", .9, .5),
 night=("#2c2c6a", "#0c0f34", .75, .75, "#8a9aff", (.5, .6, -.8), 8, "#8fa0ff", (.62, .62, .92), "#0c0a24", "#9fb4ff", .8, 1), lamp=("#2c2c6a", "#0c0f34", .75, .6, "#8a9aff", (.5, .6, -.8), 34, "#ffb868", (.94, .82, .82), "#0c0a24", "#ffc070", 1.0, 1), fire=("#c8482c", "#4a1c3a", .5, 2.2, "#ff9a4a", (.8, .3, -.5), 70, "#ff9a5a", (1, .84, .76), "#241028", "#ffb060", 1.0, 0), road=("#5a3a5a", "#1c2050", .6, 1.4, "#a8b4ff", (-.4, .6, -.7), 34, "#c8ccff", (.80, .78, 1), "#10102c", "#ffb070", .7, 0))
def looks(k): a = LK[k]; return [lin(a[0]), lin(a[1]), a[2], a[3], lin(a[4]), a[5], a[6], lin(a[7]), a[8], lin(a[9]), lin(a[10]), a[11], a[12]]
def look_at(s, tr):
    if isinstance(s["look"], str): return looks(s["look"])
    a, b, t0, t1 = s["look"]; e = ss((tr - t0) / (t1 - t0)); return [mix(x, y, e) if isinstance(x, (int, float)) else tuple(mix(p, q, e) for p, q in zip(x, y)) for x, y in zip(looks(a), looks(b))]
def mcol(m, c, k): e = next(n for n in m.node_tree.nodes if n.type == "EMISSION"); e.inputs[0].default_value = (*c, 1); e.inputs[1].default_value = k
GSM = glow("groundsh", "#000000", 1); LOFF = glow("lampoff", "#4a4468", 1); LON = LAMP[1].data.materials[0]; LAMP[1].material_slots[0].link = "OBJECT"; LAMP[1].material_slots[0].material = LON; COLL = sc.collection; IN = {}; cur = [None]
TW = {}
for n, r in CAST.items():
    if n in (*LIVING, "Y", "Yk"): continue  # you have no shadow, that is the story
    o = bpy.data.objects.new("tw_" + n, r.o.data); COLL.objects.link(o); o.visible_shadow = False; TW[n] = o
    for sl in o.material_slots: sl.link = "OBJECT"; sl.material = GSM
LAMPS = kids(LAMP) + kids(HOOP); BAR_ = kids(BARS); FIR = [o for p in FIRE + BFIRE for o in p]; BEAM_ = kids(BEAM); FCO = []; FMATS = {o.data.materials[0] for o in FIR}
for o in FIR: a = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", a); FCO.append(a.reshape(-1, 3))
BRD = [o for b in BIRDS for o in kids(b)]; SHR = kids(SHARD)
for o in LAMPS + BRD: o.visible_shadow = False
PUFM = glow("puff", "#e8d3a4", 1); PUFF = []
for i in range(27):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=10, radius=1); o = bpy.context.object; o.data.materials.append(PUFM); o.visible_shadow = False
    for c in list(o.users_collection): c.objects.unlink(o)
    COLL.objects.link(o); PUFF.append(o)
HOLD = bpy.data.objects.new("hold", None); COLL.objects.link(HOLD)
for o in WALLW.objs: COLL.objects.unlink(o)
for g in (SETS["plaza"], SETS["gate"], HANDS, LAMPS, BAR_, BEAM_, FIR, BRD, SHR, PUFF, CRACK, FXO, list(TW.values()), *[r.objs for r in CAST.values()]):
    for o in g: IN[o] = True
bpy.context.view_layer.update(); BZ = {o: (o.location.copy(), o.matrix_world.copy()) for o in BARS}; HP0 = {o: o.matrix_world.copy() for o in HOOP}; BB0 = {o: o.matrix_world.copy() for o in BEAM}
for o in HOOP: o.parent = None
for o in SETS["strings"]: o["z0"] = o.location.z
def vis(s):
    if cur[0] is s: return
    cur[0] = s; want = set(SETS[s["set"]])
    if s.get("cast") or s.get("nowash"): want -= set(kids([o for o, *_ in WASH]))
    if s["set"] == "plaza": want.update(HANDS); want.update(BRD if s.get("birds") else [])
    else: want.update(BAR_ + (FIR + BEAM_ if "beam" in s else FIR[:2 * len(FIRE)]))
    if s.get("lamp"): want.update(LAMPS)
    if s.get("shard"): want.update(SHR)
    if s.get("crack"): want.update(CRACK)
    if s.get("puff"): want.update(PUFF)
    if s.get("cast"): want.add(THROW.o)
    if s.get("tieb"): want.add(TIEB.o)
    if s.get("tiew"): want.add(TIEW.o)
    if (s.get("wisp") or {}).get("thr"): want.add(THR.o)
    for n in s["act"]:
        want.update(CAST[n].objs); CAST[n].prep(frames(s, n), (.35 if s["set"] == "plaza" else .8, 0))
        if n in TW and n not in s.get("nogs", ()): want.add(TW[n])
        CAST[n].hands = [None, None]
    if s.get("cast"): R180 = Matrix.Rotation(PI, 4, "Z"); WALLW.prep([(m @ R180 if s["cast"] == "face" else m, p) for m, p in frames(s, "W")], (.35, 0)); WALLW.flick = .7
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
def setframe(f):
    """f may be fractional"""
    s = next(q for q in reversed(SH) if q["f0"] <= f + 1e-6); vis(s); g = f - s["f0"]; tr = g / 30; T = tr + s["ph"]; A = look_at(s, tr); pos, tg, ln, ro = campose(s, f); ln *= float(os.environ.get("SH_LENS", 1)); tg = tg + Vector((float(os.environ.get("SH_X", 0)), 0, float(os.environ.get("SH_Z", 0)))); RT = {}; ni = A[12]
    CI[0].default_value = (*A[0], 1); CI[1].default_value = (*A[1], 1); bg.inputs[1].default_value = A[2]; st.inputs[1].default_value = clamp(ni * 2 - 1); SUN.data.energy = A[3]; SUN.data.color = A[4]; SUN.data.use_shadow = s["look"] != "noon"; SUN.rotation_quaternion = Vector(A[5]).to_track_quat("-Z", "Y"); KEY.data.energy = A[6]; KEY.data.color = A[7]; PT.data.energy = 0; mcol(GSM, A[9], 1); mcol(WIN, tuple(mix(a, b, ni) for a, b in zip(lin("#2c2352"), lin("#ffb040"))), mix(1, 1.05, ni)); mcol(LGLASS, tuple(mix(a, b, ni) for a, b in zip(lin("#5a4a58"), lin("#ffd070"))), mix(1, 1.5, ni)); GLOWL.data.energy = 0
    for i, o in enumerate(LN): o.data.energy = 46 * ni * (1 + .05 * math.sin(T * 17 + i * 2)) if s["set"] == "plaza" else 0
    d0 = A[5]; sl = kv(s.get("sl", 1), tr); d = (d0[0] / -d0[2] * sl, d0[1] / -d0[2] * sl); lamp = None
    if s.get("lamp"):
        D = s["lamp"]; P0 = Vector(kv(D["pos"], tr) if isinstance(D["pos"], list) else D["pos"]) if "pos" in D else None; lamp = (D, P0)
    for n in s["act"]:
        r = CAST[n]
        if n == "B": q = s.get("beast") or {}; r.rage = kv(q.get("rage"), tr); r.puddle = kv(q.get("puddle"), tr); tl = q.get("tail"); r.tail = Vector(tl) if tl else (foot(s, "M", g) if "M" in s["act"] else None)
        elif n in ("W", "E"): q = s.get("wisp" if n == "W" else "wispe") or {}; r.puddle = kv(q.get("puddle"), tr); r.pull = kv(q.get("pull"), tr, (0, 0)) if q.get("pull") else (0, 0); r.flick = q.get("flick", 1)
        else: r.light(tuple(a * b for a, b in zip(A[8], s.get("tint", (1, 1, 1)))), 1 if s.get("sun", d0[0]) > 0 else -1); r.rim = A[10]; r.rimk = A[11]
        r.set(g, pos, tg); RT[n] = r.root; F = r.root.translation.copy(); F.z = 0
        fl = (s.get("flat") or {}).get(n)  # a living shadow that lies on the ground, drawn whole
        if n in LIVING and (fl or r.objs[0].parent is HOLD):
            for o in r.objs: put(o, TR((0, 0, .010)) @ lay(F, r.cc, kv(fl, tr) if isinstance(fl, list) else fl, k=.10) if fl else Matrix.Identity(4))
        if n in TW and n not in s.get("nogs", ()): put(TW[n], TR((0, 0, .004)) @ lay(F, r.cc, (lambda q: kv(q, tr) if isinstance(q, list) else q)((s.get("ldir") or {}).get(n, d))))
    for k, o in (("tieb", TIEB), ("tiew", TIEW)):
        if s.get(k):
            a, b, w0, w1 = s[k][:4]; pa = RT[a].translation if isinstance(a, str) else Vector(a); pb = RT[b].translation if isinstance(b, str) else Vector(b); u = kv(s[k][4], tr) if len(s[k]) > 4 else 1; o.lay(pa, pa.lerp(pb, u), w0, w1, T, s.get("bow", .14))
    if (s.get("wisp") or {}).get("thr"): q = s["wisp"]["thr"]; y = CAST[q["of"]]; A_ = [y.root @ Vector(y.p["feet"][i]) for i in (0, 1)]; w = CAST["W"]; F0 = w.root.translation; b = Vector((F0.x, F0.y, 0)) + w.r * w.pull[0] * w.k * .55 + Vector((0, 0, .30)); THR.pull(A_, b, kv(q["k"], tr), T, pos, w=.085)
    if s["set"] == "plaza":
        q = kv(s.get("clock", 1260 if s["look"] in ("night", "lamp") or "night" in s["look"] else 180), tr); p = Vector((0, CY - .115, CZ))
        for o, a, l in ((HANDS[0], -.01 - .0005 * q if q < 1000 else -1.963, .44), (HANDS[1], -q * PI / (1800 if q < 1000 else 360), .72)): v = Vector((math.sin(a), 0, math.cos(a))); o.matrix_world = TR(p + v * l * .46) @ Matrix.Rotation(a, 4, "Y")
        for o in SETS["strings"]: o.location.z = o.get("z0", 0) + s.get("bz", 0)
        low_ = abs(d[0]) + abs(d[1]) < .35
        for o, (x, y, z), i in BUNT: o.visible_shadow = not low_; o.matrix_world = TR((x, y, z + s.get("bz", 0))) @ Matrix.Rotation(PI + .22 * math.sin(T * 2.4 + i * .7), 4, "X") @ Matrix.Rotation(.12 * math.sin(T * 1.9 + i), 4, "Y")
        for o, (x, y, z), h, i in WASH: o.matrix_world = TR((x, y, z)) @ Matrix.Rotation(.13 * math.sin(T * 1.7 + i * 1.3), 4, "X") @ TR((0, 0, -h / 2 - .02))
        if s.get("birds"):
            t0, X, Y = s["birds"]
            for i, (b, h, w0, w1, k) in enumerate(BIRDS):
                v = tr - t0 - i * .06; a = -.6 + i * .5; x, y, z = X + (i % 3 - 1) * .42 + .1 * math.sin(i * 4), Y + (i // 3) * .38, .10; fl = v > 0; pk = 0 if fl else max(0, math.sin(T * 5 + i * 2)) ** 3 * .05
                if fl: x += math.cos(a) * 1.5 * v * (1 if i % 2 else -1); y += .8 * v; z += 2.6 * v + .7 * v * v
                M = TR((x, y, z)) @ Matrix.Rotation(PI if i % 2 == 0 else 0, 4, "Z"); fw = 1.0 * math.sin(T * 42 + i) if fl else 0; b.matrix_world = M @ Matrix.Rotation(-.5 if fl else -.1, 4, "Y"); h.matrix_world = M @ TR((.12, 0, .09 - pk)); k.matrix_world = M @ TR((.165, 0, .085 - pk)) @ Matrix.Rotation(PI / 2, 4, "Y")
                for g_, w in ((1, w0), (-1, w1)): w.matrix_world = M @ TR((-.02, g_ * (.05 if not fl else .07), .04)) @ Matrix.Rotation(g_ * (fw if fl else -1.25), 4, "X") @ TR((0, g_ * .09, 0))
    else:
        z = kv(s.get("bars", 3.0), tr)
        for o in BARS: m = BZ[o][1].copy(); m.translation.x += .1; m.translation.z += z; o.matrix_world = m
        for i, o in enumerate(FIR):  # tongues of fire: a wave climbs through every flame and the tip whips
            c = FCO[i]; q = np.clip((c[:, 2] + .36) / 1.2, 0, 1); a = c.copy(); a[:, 0] = c[:, 0] * (1 + .16 * np.sin(q * 7 - T * 11 + i * 1.7) * q) + q * q * (.16 * np.sin(q * 5.5 - T * 9 + i * 2.1) + .07 * np.sin(q * 11 - T * 17 + i)); a[:, 2] = c[:, 2] * (1 + .10 * np.sin(T * 13 + i * 2.7)); o.data.vertices.foreach_set("co", a.ravel()); o.data.update()
        for m_ in FMATS: m_.node_tree.nodes["ft"].inputs["Location"].default_value = (0, 0, -T * 1.9)
        for i, ((o, o2), (x, y, z0, k)) in enumerate(zip(FIRE, FPOS)):
            w = 1 + .22 * math.sin(T * 16 + i * 2.3) + .1 * math.sin(T * 27 + i); m = TR((x + .05 * math.sin(T * 9 + i), y, z0 + .3 * w * k)) @ Matrix.Diagonal((k * (1.2 + .1 * math.sin(T * 12 + i)), 1, w * 1.35 * k, 1)); o.matrix_world = m; o2.matrix_world = m @ TR((0, -.18, -.10)) @ Matrix.Diagonal((.55, 1, .6, 1))
        if "beam" in s:  # falls, bounces once, stays and burns
            v = tr - s["beam"] + .26; u = clamp(v / .26); b = .10 * abs(math.sin(clamp((v - .26) / .22) * PI)) if v > .26 else 0; zb = mix(3.6, .15, u * u) + b; tl = mix(.75, .10, u * u) - b * .8; m = TR((.42, .85, zb)) @ Matrix.Rotation(-.95, 4, "Z") @ Matrix.Rotation(tl, 4, "Y")
            for o in BEAM: o.matrix_world = m @ BB0[o]
            for i, (o, o2) in enumerate(BFIRE): k = (.75, 1.05, .7)[i]; w = 1 + .22 * math.sin(T * 16 + i * 2.3) + .1 * math.sin(T * 27 + i); q = m @ Vector(((-.75, .05, .8)[i], -.05, .08)); M_ = TR((q.x, q.y, q.z + .3 * w * k)) @ Matrix.Diagonal((k * 1.2, 1, w * 1.35 * k, 1)); o.matrix_world = M_; o2.matrix_world = M_ @ TR((0, -.18, -.10)) @ Matrix.Diagonal((.55, 1, .6, 1))
        GLOWL.data.energy = 330 * (1 + .12 * math.sin(T * 21) + .08 * math.sin(T * 51)); KEY.data.energy = A[6] * (1 + .10 * math.sin(T * 21))
    Lp = None
    if lamp:
        D, P = lamp
        if "who" in D:
            r = CAST[D["who"]]; h = r.hw[D.get("hand", 1)] + r.cc * .12 + Vector((0, 0, -.27)); P = h if P is None else h.lerp(P, ss((tr - D["put"]) / .3))
        sw = .07 * math.sin(T * 3.9) * (1 if "who" in D and ("put" not in D or tr < D["put"]) else 0); m = TR(P) @ Matrix.Rotation(sw, 4, "Y") @ Matrix.Scale(D.get("k", 1), 4)
        for o, z in zip(LAMP, (-.13, 0, .13, .15)): o.matrix_world = m @ TR((0, 0, z))
        for o in HOOP: o.matrix_world = m @ TR((0, 0, .24)) @ HP0[o]
        on = kv(D.get("on", 1), tr); LAMP[1].material_slots[0].material = LON if on > .3 else LOFF; Lp = P.copy(); PT.location = P + Vector((0, -.12, .1)); PT.data.energy = 95 * on * (1 + .05 * math.sin(T * 24) + .03 * math.sin(T * 41)) * D.get("e", 1)
    if s.get("cast"): WALLW.set(g, pos, tg); THROW.throw(WALLW, Vector((Lp.x, Lp.y, .14)), WALLY, .42)  # in front of shutters and flower boxes, or they poke through its face
    if s.get("shard"):
        for i, o in enumerate(SHARD):
            T0, x, y, pw = s["shard"][i % len(s["shard"])]; v = tr - T0; a = i * 2.4; sp = (1.2 + (i * .37) % 1.6) * pw; hide(o, v < 0); vz = (2.6 + (i * .61) % 2.4) * pw; land = vz / 4.9; w = min(max(v, 0), land); o.matrix_world = TR((x + math.cos(a) * sp * w, y + math.sin(a) * sp * w * .7 - .1, max(.04, vz * w - 4.9 * w * w))) @ Matrix.Rotation(w * (5 + i % 5), 4, "X") @ Matrix.Rotation(i + w * 4, 4, "Z")
    if s.get("puff"):  # drawn dust: round clouds that shoot out, slow down and shrink away
        mcol(PUFM, lin({"fire": "#9c5238", "night": "#54507c", "lamp": "#8a6a6c"}.get(s["look"] if isinstance(s["look"], str) else s["look"][1], "#ecd9ae")), 1); Q_ = s["puff"]; m_ = 27 // len(Q_)
        for i, o in enumerate(PUFF):
            j = i // m_; ok = j < len(Q_); T0, x, y, z0, k = Q_[min(j, len(Q_) - 1)]; q = i % m_; v = (tr - T0) / (.42 + .20 * ((q * .37) % 1)); ok = ok and 0 <= v < 1; hide(o, not ok)
            if ok: a = q * 2.4 + j; e = 1 - (1 - v) ** 3; d = k * (.25 + .75 * ((q * .61) % 1)) * e; r = k * (.13 + .10 * ((q * .43) % 1)) * min(1, v * 9) * (1 - v) ** .7; o.matrix_world = TR((x + math.cos(a) * d, y + math.sin(a) * d * .45, max(r * .6, z0 + k * .32 * e * ((q * .29) % 1)))) @ Matrix.Diagonal((r, r, r * .86, 1))
    if s.get("crack"):
        t0, x, y, k = s["crack"]
        for i, o in enumerate(CRACK): a = i * 2 * PI / 9 + .3 * math.sin(i * 5); u = ss((tr - t0) / .12) * k * (.7 + .5 * ((i * .37) % 1)); o.hide_render = tr < t0; o.matrix_world = TR((x + math.cos(a) * .45 * u, y + math.sin(a) * .45 * u, .028)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Diagonal((max(u, .01), 1 + (i % 3) * .6, 1, 1))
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
