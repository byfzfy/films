"""Renderer of "What If You Had No Shadow?" (vertical, 2D people in a painted 3D city).  Shots in shots.py, sets and cast in world.py, acting in ../motion.py, drawing in ../flat2d.py.
  blender -b --factory-startup -P studio/blender/blank/blank.py -- <out> data                             writes src/films/blank/film.json and audits the motion
  blender -b --factory-startup -P studio/blender/blank/blank.py -- <out> <first> <last> [scale%] [step]   renders frames (skips finished ones)
  blender -b --factory-startup -P studio/blender/blank/blank.py -- <out> shots [scale%] [ids] [n]         n stills per shot"""
import json, math, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..")]
from storykit import *
import storykit, motion
args = sys.argv[sys.argv.index("--") + 1:]; OUT, MODE = args[0], args[1]; DATA = MODE == "data"; STILL = MODE == "shots"; PCT = int(args[2]) if STILL and len(args) > 2 else int(args[3]) if len(args) > 3 else 100; STEP = int(args[4]) if not STILL and len(args) > 4 else 1
FILM = os.environ.get("BLANK", "blank"); FD = os.path.join(HERE, "../../../src/films", FILM); V = json.load(open(f"{FD}/voice.json")); CASTL = json.load(open(f"{FD}/cast.json", encoding="utf8"))["lines"]
sc = setup(OUT, 1000, (1080, 1920), "#8fc8f0", pct=PCT, samples=16); WB = sc.world.node_tree.nodes["Background"].inputs[0]; L.add_glare(threshold=.98, size=.55, strength=.35)
from world import *
import importlib  # BLANK=blank60 picks the one-minute film
SM_ = importlib.import_module("shots" + FILM[5:]); SHOTS, GAP, HEAD, TAIL, SFX, poses = SM_.SHOTS, SM_.GAP, SM_.HEAD, SM_.TAIL, SM_.SFX, SM_.poses
poses(); ROLE = {"narrator": "N", "you": "Y", "coach": "M", "maya": "G", "kid": "Yk"}
# ---- timeline: lines one after the other with a gap before each, shots start on words
LS = []; t = HEAD
for l in CASTL:
    v = V[l["id"]]; t += GAP.get(l["id"], .22) if LS else 0; LS.append(dict(id=l["id"], r=ROLE[l["role"]], e=l["emotion"], say=round(t * 30), n=math.ceil(v["dur"] * 30), env=motion.smooth_env(v["env"]), words=v["words"], t=v["text"])); t += v["dur"]
TOTAL = round((t + TAIL) * 30); LI = {l["id"]: l for l in LS}
def when(a):
    """(line, word or None or ">", offset s) -> frame"""
    if a == 0: return 0
    i, w, o = (*a, None, 0)[:3] if len(a) < 3 else a; l = LI[i]; f = l["say"]
    if w == ">": f += l["n"]
    elif w: f += round(next(s for q, s in l["words"] if q.lower().strip(".,!?'\"").startswith(w.lower())) * 30)
    return f + round(o * 30)
SH = SHOTS
for i, s in enumerate(SH): s["f0"] = when(s["at"])
for i, s in enumerate(SH): s["f1"] = SH[i + 1]["f0"] if i + 1 < len(SH) else TOTAL; assert s["f1"] > s["f0"], (i, s["at"])
def kv(keys, t, d=0.):
    """value of [(time, value), ...] at t, eased; numbers pass through"""
    if keys is None: return d
    if isinstance(keys, (int, float)): return keys
    v = keys[0][1]
    for (a, x), (b, y) in zip(keys, keys[1:]):
        if t >= b: v = y
        elif t > a: return mix(x, y, ss((t - a) / (b - a)))
    return v
def kf_(s, n, f): return SIZE[n] * kv((s.get("scale") or {}).get(n), (f - s["f0"]) / 30, 1)
def seatz(s, n, nm, k): return 0
def campos(s, f): u = clamp((f - s["f0"]) / max(1, s["f1"] - s["f0"])); return .5 * u + .5 * ss(u)
BK = {}
def baked(s):
    if id(s) not in BK: c0, c1 = s["cam"][0][0], s["cam"][1][0]; BK[id(s)] = motion.bake(s, SH.index(s) + 7, lambda n, f: kf_(s, n, f), LS, lambda n: {n}, lambda f: tuple(mix(p, q, campos(s, f)) for p, q in zip(c0[:2], c1[:2])), [], seatz)
    return BK[id(s)]
if DATA:
    KF = {s["key"]: s["f0"] for s in SH}; fx = [[KF[k] + round(o * 30), file, vol] for k, o, file, vol in SFX]; bad = []
    for i, s in enumerate(SH):
        for n, keys in s["act"].items():
            if n in ("SM", "SY") or s.get("raw") or s.get("quiet"): continue
            pl = motion.Plan(keys, lambda t, n=n: kf_(s, n, s["f0"]), lambda nm, k: 0, None)
            for j, q in enumerate(sorted(q[1] for a in (0, 1) for q in pl.steps[a] if q[4])):
                if s["f0"] + round(q * 30) < s["f1"]: fx.append([s["f0"] + round(q * 30), "life/step%d.wav" % (j % 4), .14])
        for n, fr in baked(s).items():
            for g in range(1, len(fr)):
                a, b = fr[g - 1], fr[g]; dh = max(math.dist(a["p"]["hands"][q], b["p"]["hands"][q]) for q in (0, 1)); dr = math.dist((a["x"], a["y"]), (b["x"], b["y"]))
                if dh > .24 or dr > .2: bad.append(f"{i} {n} f{g} hand {dh:.2f} body {dr:.2f} {b['nm']}")
    json.dump(dict(total=TOTAL, shots=[dict(k=s.get("key", ""), clock=s.get("clock"), f=s["f0"], d=s["f1"] - s["f0"], at=str(s["at"])) for s in SH], lines=[dict(id=l["id"], who=l["r"], f=l["say"], n=l["n"], t=l["t"], words=l["words"]) for l in LS], fx=sorted(fx)), open(f"{FD}/film.json", "w"))
    print("FILM", TOTAL, f"{TOTAL / 30:.1f}s", len(SH), "shots"); [print(i, s.get("key", ""), s["at"], f"{(s['f1'] - s['f0']) / 30:.2f}s") for i, s in enumerate(SH)]; [print("MOVE", q) for q in bad[:20]]; sys.exit(0)

def merge(name):
    os_ = [o for o in SETS[name] if o.type == "MESH"]; bpy.context.view_layer.update(); mw = {o: o.matrix_world.copy() for o in os_}
    for o in os_: o.parent = None; o.matrix_world = mw[o]
    bpy.context.view_layer.update(); keep = [o for o in SETS[name] if o.type != "MESH"]
    for grp in ([o for o in os_ if o.visible_shadow], [o for o in os_ if not o.visible_shadow]):
        if len(grp) > 1:
            with bpy.context.temp_override(active_object=grp[0], object=grp[0], selected_objects=grp, selected_editable_objects=grp): bpy.ops.object.join()
        keep += grp[:1]
    SETS[name] = keep
for n in {s["set"] for s in SH}: merge(n)
SUN = light("SUN", (-4, -7, 9), 2.6); KEY = light("AREA", (0, -1.5, 4), 100, 3); PT = light("POINT", (0, 0, 0), 0, col="#ffb050"); SUN.data.angle = .01; PT.data.shadow_soft_size = .08
for o in (SUN, KEY, PT): o.rotation_mode = "QUATERNION"
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_width = cam.sensor_height = 36; cam.sensor_fit = "VERTICAL"; cam.dof.use_dof = True; cam.dof.aperture_fstop = 1.4; cam.clip_end = 200
# look: world colour, sun energy, colour and direction it travels, key energy and colour, tint of the people, colour of the ground shadows
LOOK = dict(day=("#8a86c8", 3.6, "#ffe9b4", (.62, .5, -.72), 40, "#ffffff", (1, 1, 1), "#5a4470"), noon=("#a8a0c8", 4.2, "#fff4d0", (0, .06, -1), 90, "#ffffff", (1, 1, 1), "#5a4470"), dusk=("#6a4a8a", 2.6, "#ff9a5a", (.8, .3, -.45), 60, "#ffb080", (1, .88, .86), "#3c2450"),
 night=("#161a48", .55, "#8a9aff", (.5, .6, -.8), 0, "#ffffff", (.72, .7, .98), "#0c0a24"), lamp=("#1a1c4c", .5, "#8a9aff", (.5, .6, -.8), 26, "#ffb868", (.96, .86, .88), "#0c0a24"), fire=("#7a4468", 2.6, "#ff9a4a", (.8, .3, -.55), 70, "#ff9a5a", (1, .86, .8), "#2c1430"), road=("#3a4484", 1.5, "#a8b4ff", (-.4, .6, -.7), 30, "#c8ccff", (.84, .82, 1), "#10102c"), sea=("#9ad4ff", 4.0, "#fff4d0", (.2, .1, -1), 0, "#ffffff", (1, 1, 1), "#8a6a8a"))
LON = LAMP[1].data.materials[0]; LAMP[1].material_slots[0].link = "OBJECT"; LOFF = glow("lampoff", "#4a4468", 1); LAMP[1].material_slots[0].material = LON; COLL = sc.collection; IN = {}; cur = [None]; TR = Matrix.Translation; GSM = {k: glow("gs" + k, v[7], 1) for k, v in LOOK.items()}
# ---- shadow twins: the same drawing in one dark colour, laid on the ground
TW = {}
for n, r in CAST.items():
    r.o.visible_shadow = False
    if n in ("SM", "SY"): continue
    o = bpy.data.objects.new("tw_" + n, r.o.data); COLL.objects.link(o); o.visible_shadow = False; TW[n] = o
    for sl in o.material_slots: sl.link = "OBJECT"
LINKS = [sheet("lk%d" % i, BODY) for i in range(2)]; [setattr(o, "rotation_mode", "QUATERNION") for o in LINKS]
for q in ("lamp", "apple"): 
    for o in PROPS[q]: o.visible_shadow = q == "apple"
for g in [*SETS.values(), *PROPS.values(), LINKS, list(TW.values()), *[r.objs for r in CAST.values()]]:
    for o in g: IN[o] = True
def vis(s):
    if cur[0] is s: return
    cur[0] = s; want = set(SETS[s["set"]])
    if s["set"] == "plaza": want.update(HANDS)
    if s["set"] == "gate": want.update(PROPS["bars"] + FIRE)
    if s["set"] == "beach": want.update(PROPS["flag"] + POLESH)
    for k in ("lamp", "apple", "shard"): want.update(PROPS[k] if s.get(k) is not None else [])
    for n in s["act"]:
        want.update(CAST[n].objs)
        if n in TW and n not in ("Y",) and n not in s.get("nogs", ()): want.add(TW[n])
    if s.get("link"): want.update(LINKS[:len(s["link"])])
    for o, there in IN.items():
        w = o in want
        if w and not there: COLL.objects.link(o)
        elif there and not w: COLL.objects.unlink(o)
        IN[o] = w; o.hide_render = False
    k = s["look"]; w, se, sk, sd, ke, kc, mul, gc = LOOK[k]; WB.default_value = (*lin(w), 1); SUN.data.energy = se; SUN.data.color = lin(sk); SUN.rotation_quaternion = Vector(sd).to_track_quat("-Z", "Y"); KEY.data.energy = ke; KEY.data.color = lin(kc); PT.data.energy = 0
    for n, r in CAST.items():
        if n not in ("SM", "SY"): r.light(mul)
        r.sun = 1 if sd[0] > 0 else -1
    for o in TW.values():
        for sl in o.material_slots: sl.material = GSM[k]
HOLD = bpy.data.objects.new("hold", None); COLL.objects.link(HOLD)
def put(o, m):
    """full 4x4 with shear: an object's own matrix loses shear, its parent inverse keeps it"""
    if o.parent is not HOLD: o.parent = HOLD
    o.matrix_basis = Matrix.Identity(4); o.matrix_parent_inverse = m
def CC(p, g): return Vector((p.x - g.x, p.y - g.y, 0)).normalized()
def lay(F, c, d, u, eps=.085):
    """matrix that tips a standing drawing over onto the ground; u = 0 upright, 1 flat; d = (x, y) length of the shadow per metre of height"""
    a = u * PI / 2; h = Vector((d[0] * math.sin(a), d[1] * math.sin(a), math.cos(a))); k = .12 * u; m = Matrix(((1, 0, h.x, 0), (0, 1, h.y, 0), (c.x * k, c.y * k, h.z, eps * u), (0, 0, 0, 1))); return TR(F) @ m @ TR(-F)
def setframe(f):
    s = next(q for q in reversed(SH) if q["f0"] <= f); vis(s); tr = (f - s["f0"]) / 30; g = (f - s["f0"]) // 2 * 2; t = g / 30; B = baked(s); RT = {}; LK = LOOK[s["look"]]
    e = campos(s, f); (p0, g0, l0), (p1, g1, l1) = s["cam"]; pos, tg = Vector(p0).lerp(Vector(p1), e), Vector(g0).lerp(Vector(g1), e); c = CC(pos, tg)
    for n in s["act"]:
        r = CAST[n]; q = B[n][min(g, len(B[n]) - 1)]; k = kf_(s, n, f if n in ("SM", "SY") else s["f0"] + g); z = kv((s.get("z") or {}).get(n), t); root = TR((q["x"], q["y"], q["z"] + z)) @ Matrix.Rotation(q["fa"], 4, "Z") @ Matrix.Scale(k, 4); r.set(root, q["p"], f, pos, tg); RT[n] = root; F = Vector((q["x"], q["y"], z)); d = kv_dir(s, t)
        if n in ("SM", "SY"): u = kv((s.get("lay") or {}).get(n), tr); put(r.o, lay(F, c, (s.get("ldir") or {}).get(n, d), u, s.get("eps", .1)))
        elif n in TW:
            w = (s.get("wall") or {}).get(n)
            if w: a = kv(w[0], tr); put(TW[n], Matrix(((a, 0, 0, F.x * (1 - a) + w[1]), (0, .05, 0, w[2] - .05 * F.y), (0, 0, a, F.z * (1 - a)), (0, 0, 0, 1))))
            else: put(TW[n], TR((0, 0, .012)) @ lay(F, c, d, 1))
    for o, (a, b, w) in zip(LINKS, s.get("link") or ()):
        A, Z = RT[a].translation.copy(), RT[b].translation.copy(); A.z = Z.z = .09; v = Z - A; ln = max(v.length, .01); o.matrix_world = Matrix.LocRotScale((A + Z) / 2, Vector((1, 0, 0)).rotation_difference(v.normalized()) if v.length > .01 else Quaternion(), (ln + w * .6, w, 1))
    H = lambda n, i: CAST[n].hw[i]
    if s["set"] == "plaza":
        q = kv(s.get("clock", 60), tr); p = Vector((.45, 6.34, 5.95))
        for o, a, l in ((HANDS[0], -.02 - .1 * min(1, q / 60), .3), (HANDS[1], -q * PI / 30, .46)): d = Vector((math.sin(a), 0, math.cos(a))); o.matrix_world = TR(p + d * l * .5) @ Matrix.Rotation(a, 4, "Y") @ Matrix.Diagonal((1, 1, 1.25, 1))
    if s["set"] == "gate":
        z = kv(s.get("bars", 0), tr)
        for o in BARS: o.location.z = o_z[o] + z
        for i, o in enumerate(FIRE): x, y, z0 = [(-2.6, 4.3, .3), (-2.0, 4.3, .5), (-1.4, 4.4, .3), (-3.6, 3.4, .4), (-4.3, 3.4, .5), (-2.1, 5.2, 4.0), (-1.7, 5.2, 3.9), (-3.9, 4.2, 5.4), (-1.0, 6.3, 5.2), (-.8, 6.3, 5.0)][i]; w = 1 + .22 * math.sin(f * .55 + i * 2.3); o.matrix_world = TR((x + .05 * math.sin(f * .3 + i), y, z0 + .3 * w)) @ Matrix.Diagonal((1.2 + .1 * math.sin(f * .4 + i), 1, w * 1.3, 1))
        KEY.data.energy = LK[4] * (1 + .12 * math.sin(f * .7) + .08 * math.sin(f * 1.7))
    if s["set"] == "beach":
        for i, o in enumerate(FLAG[:6]): o.matrix_world = TR((.13 + i * .165, 1 + .05 * math.sin(f * .28 - i * .9) * (i + 1) * .5, 4.15 + .03 * math.sin(f * .28 - i * .9 + 1) * i)) @ Matrix.Rotation(.3 * math.cos(f * .28 - i * .9), 4, "Z")
        # the real sun follows the drawn shadow, so at noon nothing is thrown sideways; the flag itself would leave a thin line
        SUN.rotation_quaternion = Vector((kv(s["pole"], tr) / 4.6, -.22 * kv(s["pole"], tr) / 4.6, -1)).to_track_quat("-Z", "Y")
        for o in PROPS["flag"]: o.visible_shadow = False
        ln = kv(s["pole"], tr); POLESH[0].matrix_world = TR((ln * .5, 1 - ln * .11, .035)) @ Matrix.Rotation(-.22, 4, "Z") @ Matrix.Diagonal((max(ln, .001) * 1.02, .11, 1, 1)); POLESH[1].matrix_world = TR((ln * .87, 1 - ln * .19 - .03, .034)) @ Matrix.Rotation(-.22, 4, "Z") @ Matrix.Diagonal((max(ln, .001) * .16, .75 * min(1, ln), 1, 1))
    if s.get("lamp") is not None:
        d = s["lamp"]; P = Vector(d["pos"]) if "pos" in d else None
        if "who" in d: h = H(d["who"], d.get("hand", 1)) + c * .16 + Vector((0, 0, -.2)); P = h if P is None else h.lerp(P, ss((tr - d["put"]) / .35))
        k = d.get("k", 1); m = TR(P) @ Matrix.Rotation(.08 * math.sin(f * .13), 4, "Y") @ Matrix.Scale(k, 4)
        for o, z in zip(LAMP, (-.13, 0, .13, .15)): o.matrix_world = m @ TR((0, 0, z))
        on = kv(d.get("on", 1), tr); LAMP[1].material_slots[0].material = LON if on > .3 else LOFF; PT.location = P + c * .12 + Vector((0, 0, .12)); PT.data.energy = 85 * on * (1 + .06 * math.sin(f * .8)) * d.get("e", 1)
    if s.get("apple") is not None:
        d = s["apple"]; P = None
        if "who" in d: P = H(d["who"], d.get("hand", 1)) + c * .1 + Vector((0, 0, .1))
        if "drop" in d and tr > d["drop"]:
            v = tr - d["drop"]; A = Vector(d["from"]) if "from" in d else P; Z = Vector(d["to"]); u = clamp(v / .9); fl = math.sqrt(2 * A.z / 9.8); z = A.z - 4.9 * v * v if v < fl else .1 + .28 * abs(math.sin((v - fl) * 9)) * math.exp(-(v - fl) * 5); P = Vector((mix(A.x, Z.x, 1 - (1 - u) ** 2), mix(A.y, Z.y, 1 - (1 - u) ** 2), max(z, .1)))
        elif "pos" in d: P = Vector(d["pos"])
        for o in APPLE: 
            if not o.parent: o.matrix_world = TR(P) @ Matrix.Rotation(P.x * 8 if "drop" in d else .15, 4, "Y") @ TR(AO[o])
    if s.get("shard") is not None:
        for i, o in enumerate(q for q in SHARD if not q.parent):
            T0, x, y, pw = s["shard"][i % len(s["shard"])]; v = tr - T0; a = i * 2.4; sp = (1.2 + (i * .37) % 1.6) * pw; o.hide_render = v < 0; [setattr(ch, "hide_render", v < 0) for ch in o.children]; vz = (2.6 + (i * .61) % 2.4) * pw; land = vz / 4.9; w = min(max(v, 0), land); o.matrix_world = TR((x + math.cos(a) * sp * w, y + math.sin(a) * sp * w * .7 - .1, max(.04, vz * w - 4.9 * w * w))) @ Matrix.Rotation(w * (5 + i % 5), 4, "X") @ Matrix.Rotation(i + w * 4, 4, "Z")
    bump = 0
    for hx in s.get("hit", ()): bump += (.09 * math.exp(-(tr - hx) * 7) if tr >= hx else 0) * s.get("hitk", 1)
    j = Vector((math.sin(f * 2.3), 0, math.sin(f * 2.9 + 1))) * bump; pos += j; tg += j * .5
    cam.dof.focus_distance = s.get("focus") or (tg - pos).length; cam.dof.aperture_fstop = s.get("fstop", 1.4); co.location = pos; co.rotation_mode = "QUATERNION"; co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), kv(s.get("roll", 0), tr)); cam.lens = mix(l0, l1, e) * (1 + .035 * math.exp(-tr * 7))
    KP = Vector((tg.x - .4, tg.y - 2.6, tg.z + 2.4)); KEY.location = KP; KEY.rotation_quaternion = (tg - KP).to_track_quat("-Z", "Y")
def kv_dir(s, t):
    """direction and length of the shadows on the ground for this shot; "sl" stretches or shrinks them over time"""
    d = LOOK[s["look"]][3]; k = kv(s.get("sl", 1), t); return (d[0] / -d[2] * k, d[1] / -d[2] * k)
o_z = {o: 0 for o in BARS}; AO = {o: o.location.copy() for o in APPLE}
bpy.context.view_layer.update(); o_z = {o: (0 if o.parent else o.matrix_world.translation.z) for o in BARS}
for o in BARS:
    if o.parent: o_z[o] = None
BARS[:] = [o for o in BARS if not o.parent]
os.makedirs(OUT, exist_ok=True); sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 96; t0 = time.time(); n = 0
if STILL:
    ids = [int(q) for q in args[3].split(",")] if len(args) > 3 and args[3] != "all" else range(len(SH)); m = int(args[4]) if len(args) > 4 else 2; FR = [SH[i]["f0"] + round((SH[i]["f1"] - SH[i]["f0"] - 1) * (.5 if m == 1 else .06 + .9 * j / (m - 1))) for i in ids for j in range(m)]
else: FR = range(int(args[1]), min(int(args[2]), TOTAL), STEP)
for f in FR:
    path = f"{OUT}/f_{f:05d}.jpg"
    if os.path.exists(path) and os.path.getsize(path) > 4000: continue
    setframe(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True); n += 1
print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True)
