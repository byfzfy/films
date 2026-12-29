"""3D story "What If Every Lie Made You One Year Older?"  Shots are data; every frame is a pure function of its number.
  blender -b --factory-startup -P studio/blender/lies/story.py -- <out> <first> <last> [scale%]     render a range (resumes)
  blender -b --factory-startup -P studio/blender/lies/story.py -- <out> shots [scale%] [ids]         one still from every shot
Timing: src/films/lies/timeline.json (scripts/film-timeline.py lies).  Ages: src/films/lies/ages.json (shared with the on-screen counter)."""
import json, math, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..")]
from storykit import *
import storykit
args = sys.argv[sys.argv.index("--") + 1:]; OUT = args[0]; FD = os.path.join(HERE, "../../../src/films/lies")
T = json.load(open(f"{FD}/timeline.json")); LN = {x["id"]: x for x in T["lines"]}; STILLS = args[1] == "shots"; PCT = int(args[2] if STILLS and len(args) > 2 else args[3] if len(args) > 3 else 100)
sc = setup(OUT, T["total"], (1920, 1080), "#7fc4ee", pct=PCT, samples=16); WB = sc.world.node_tree.nodes["Background"].inputs[0]; L.add_glare(threshold=.97, size=.5, strength=.28)
from sets import *
def merge(name):
    """one mesh for all fixed scenery of a set (outlines apart, they cast no shadow): far fewer objects to rebuild every frame"""
    os_ = [o for o in SETS[name] if o.type == "MESH"]; bpy.context.view_layer.update(); mw = {o: o.matrix_world.copy() for o in os_}
    for o in os_: o.parent = None; o.matrix_world = mw[o]
    bpy.context.view_layer.update(); keep = [o for o in SETS[name] if o.type != "MESH"]
    for grp in ([o for o in os_ if o.visible_shadow], [o for o in os_ if not o.visible_shadow]):
        if not grp: continue
        if len(grp) > 1:
            for o in grp:
                if o.data.users > 1: o.data = o.data.copy()
            with bpy.context.temp_override(active_object=grp[0], object=grp[0], selected_objects=grp, selected_editable_objects=grp): bpy.ops.object.join()
        keep.append(grp[0])
    SETS[name] = keep
for n_ in SETS:
    if n_ != "mirror": merge(n_)
PARTY = next(o for o in SETS["ph_party"] if o.type == "FONT" and o.data.body.startswith("BEST"))
AGES = []
for l, a, b, x, y in json.load(open(f"{FD}/ages.json")): q = LN[l]; AGES.append((q["from"] + q["dur"] * a, q["from"] + q["dur"] * b, x, y))
def age(f):
    r = 83
    for a, b, x, y in AGES:
        if f >= a: r = y if f >= b or b <= a else x + (y - x) * (f - a) / (b - a)
    return int(round(r))
_l = storykit.live
def live2(nm, t):
    if nm == "writex": p = dict(PO["write"]); w = t * 13; p["hands"] = [(.62, .16, .9), (.66 + .03 * math.sin(w), -.12 + .05 * math.cos(w * .7), .92)]; return p
    return _l(nm, t)
storykit.live = live2
SEAT = ("sit", "typing", "write")
ROLE = {"you": {"you", "scout", "gramps"}, "mom": {"mom"}, "mia": {"maya"}, "dex": {"twin"}}

# ---- shots live in shots.py, acting in ../motion.py
import motion, re
from shots import SH, poses
poses()
def anchor(l, a):
    """fraction of the line, "+8" = frames after the voice starts, "@word2-3" = second time "word" is spoken, 3 frames early"""
    ln = LN[l]
    if not isinstance(a, str): return ln["from"] + int(ln["dur"] * a)
    if a[0] == "+": return ln["say"] + int(a[1:])
    w, n, off = re.fullmatch(r"@([A-Za-z']+)(\d?)([+-]\d+)?", a).groups(); ws = [re.sub(r"[^A-Za-z']", "", q) for q in ln["t"].split()]; hit = [q for q, x in enumerate(ws) if x == w][int(n or 1) - 1]
    k = min(len(ln["words"]) - 1, round(hit / len(ws) * len(ln["words"]))); return ln["say"] + int(ln["words"][k][1] * 30) + int(off or 0)
for s in SH: ln = LN[s["l"]]; s["f0"] = anchor(s["l"], s["a"])
SH.sort(key=lambda s: s["f0"])
for i, s in enumerate(SH): s["f1"] = SH[i + 1]["f0"] if i + 1 < len(SH) else T["total"]
missing = [x["id"] for x in T["lines"] if not any(s["l"] == x["id"] for s in SH)]; assert not missing, missing

# ---- lights, camera, visibility
SUN = light("SUN", (-4, -7, 9), 2.6); KEY = light("AREA", (0, 0, 4), 0, 3); cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.clip_end = 300; cam.sensor_width = 36
LOOK = {"kitchen": ("#7a4a40", 2.5, "#ffe6c4", (0, -.8, 3.6), 110, "#ffdca8"), "bed": ("#28486a", 2.0, "#e8f0ff", (2.6, .2, 2.4), 150, "#ffd08a"), "gym": ("#5a6aa8", 2.7, "#fff6e4", (0, -1, 5), 160, "#ffffff"), "class": ("#a89068", 2.6, "#fff6e0", (0, -1, 4), 120, "#ffffff"), "split": ("#3a3050", 1.7, "#ffeedd", (2.6, -.6, 3.4), 170, "#ffd08a"), "void": ("#120c2a", 2.1, "#e0d4ff", (0, -4, 5), 200, "#ffc890"), "phone": ("#1a1438", 1.5, "#ffffff", (0, -4, 3), 60, "#ffffff"), "street": ("#18204e", .85, "#93a8ff", (0, 0, 2.6), 170, "#ffd49a")}
cur = [None]
COLL = sc.collection; IN = {}; TINT = {}
def stage(s, on, pr):
    """only the objects this shot can show stay in the scene"""
    want = set()
    for n in on: want.update(SETS[n])
    for n in pr: want.update(PROPS[n])
    want.update(FL + [HALO] + SMK + CFL + POOF + [FLIGHT] + list(CLK.values()))
    for n in s["act"]:
        if n != "you": want.update(CAST[n][0].objs)
    if "you" in s["act"]:
        for nm in ({"blue"} if s.get("blue") else {form(s.get("as_") or age(f))[0] for f in range(s["f0"], s["f1"] + 1)}): want.update(B[nm].objs)
    if not IN:
        for g in [*SETS.values(), *PROPS.values(), *[r.objs for r, _ in CAST.values()], *[r.objs for r in B.values()]]:
            for o in g: IN[o] = True
    for o, there in IN.items():
        w = o in want
        if w and not there: COLL.objects.link(o)
        elif there and not w: COLL.objects.unlink(o)
        IN[o] = w
def vis(s):
    if cur[0] is s: return
    cur[0] = s; st = s["set"]; night = st == "street" and not s.get("day"); on = {st} | ({"party"} if s.get("party") else set()) | ({"mirror"} if s.get("mirror") else set()) | ({"shelter"} if night else set()) | ({s["scr"]} if s.get("scr") else set())
    for n, os_ in SETS.items():
        for o in os_: o.hide_render = n not in on
    pr = {k for k in ("candle", "cake", "gift", "sweater", "phone", "glove", "cane", "bowl", "plates", "hair", "ball", "blocks", "seen") if s.get(k) is not None} | ({"snow"} if night else set()) | ({"dust"} if st in ("kitchen", "bed", "split") else set())
    stage(s, on, pr)
    for n, os_ in PROPS.items():
        for o in os_: o.hide_render = n not in pr
    for o in FL + [HALO] + SMK + CFL + POOF: o.hide_render = True
    now = s.get("clock") or ("4:59" if s["f0"] < LN["n144"]["from"] else "5:01")
    for k, o in CLK.items(): o.hide_render = st != "bed" or now != k or s["f0"] < LN["n143"]["from"]
    for n, (r, k) in CAST.items(): r.show(n in s["act"])
    w, se, sk, kl, ke, kc = LOOK[st]
    if s.get("dim"): w, se, sk, ke, kc = "#1a1c40", .7, "#92a4ff", 230, "#ffb868"
    if s.get("day"): w, se, sk, ke, kc = "#9fd4f8", 2.9, "#fff0d0", 0, "#ffffff"
    if night: x = s["cam"][1][1][0]; kl = (x - .4, -1.7, 3.1) if not (-3.4 < x < 2.6) else (x - .2, -.9, 2.55)
    WB.default_value = (*lin(w), 1); SUN.data.energy = se; SUN.data.color = lin(sk); KEY.location = kl; KEY.data.energy = ke; KEY.data.color = lin(kc)
    KWIN.node_tree.nodes["Emission"].inputs[0].default_value = (*lin("#1c2a66" if s.get("dim") else "#bfe4ff"), 1); BWIN.node_tree.nodes["Emission"].inputs[0].default_value = (*lin("#22306e" if s.get("dim") else "#a8dcff"), 1)
def flame(c, k, f):
    """k 0..1 size of the flame at the wick position c"""
    on = k > .02
    for o in FL + [HALO]: o.hide_render = not on
    if on:
        w = 1 + .12 * math.sin(f * .9) + .08 * math.sin(f * 2.1); M = Matrix.Translation(c) @ Matrix.Rotation(.08 * math.sin(f * .31), 4, "Y") @ Matrix.Diagonal((k, k, k * w, 1))
        FL[0].matrix_world = M @ Matrix.Translation((0, 0, .085)); FL[1].matrix_world = M @ Matrix.Translation((0, -.02, .06)); HALO.matrix_world = Matrix.Translation(c + Vector((0, 0, .09))) @ Matrix.Diagonal((k * (1 + .06 * w), k, k, 1))
    FLIGHT.location = c + Vector((0, -.15, .2)); FLIGHT.data.energy = 14 * k if on else 0
I4 = Matrix.Identity(4); TR = Matrix.Translation
def poseat(s, n, t): return max((q for q in s["act"][n] if q[0] <= t), key=lambda q: q[0])[1]
def campos(s, f):
    u = clamp((f - s["f0"]) / max(1, s["f1"] - s["f0"])); e = .45 * u + .55 * ss(u)
    if s.get("snap") is not None: t = (f - s["f0"]) / 30; e = .1 * u + .9 * ss((t - s["snap"]) / .2)
    return e
def seatz(s, n, nm, k): return max(0, .55 - .5 * k) + .02 if nm.startswith(SEAT) else s.get("dz", {}).get(n, 0)
def scale_of(s, n, f): return CAST[n][1] if n != "you" else .8 if s.get("blue") else form(s.get("as_") or age(f))[1]
LS = [dict(q, env=motion.smooth_env(q["env"])) for q in T["lines"]]; BK = {}
def baked(s):
    if id(s) not in BK:
        if len(BK) > 3: BK.clear()
        si = SH.index(s); c0, c1 = s["cam"][0][0], s["cam"][1][0]; ag = [] if s.get("as_") else [(a, max(a, b)) for a, b, x, y in AGES if x != y]
        BK[id(s)] = motion.bake(s, si, lambda n, f: scale_of(s, n, f), LS if not s.get("nogest") else LS, lambda n: ROLE.get(n, set()), lambda f: tuple(mix(p, q, campos(s, f)) for p, q in zip(c0[:2], c1[:2])), ag, seatz)
    return BK[id(s)]
def zkey(zk, t):
    if t <= zk[0][0]: return zk[0][1]
    for (a, x), (b, y) in zip(zk, zk[1:]):
        if t < b: u = (t - a) / (b - a); return mix(x, y, 1 - (1 - u) ** 2 if y > x else u * u)
    return zk[-1][1]
def setframe(f):
    s = next(q for q in reversed(SH) if q["f0"] <= f); vis(s); t = (f - s["f0"]) / 30; dur = (s["f1"] - s["f0"]) / 30; u = clamp(t / max(dur, .01)); ln = LN[s["l"]]; st = s["set"]; nm, ks = form(s.get("as_") or age(f))
    if s.get("blue"): nm, ks = "blue", .8
    since, grow = 999, 0
    for a, b, x, y in AGES:
        if x == y or f < a: continue
        since = min(since, f - max(a, b) if f >= b else 999); grow = max(grow, .5 if b > a and f <= b else math.exp(-(f - max(a, b)) / 5))
    if s.get("as_"): since, grow = 999, 0
    for r in B.values(): r.show(False)
    H, RT, RG, FA = {}, {}, {}, {}
    for n, keys in s["act"].items():
        rig, k = (B[nm], ks) if n == "you" else CAST[n]; q = baked(s)[n][f - s["f0"]]; p, x, y, z = dict(q["p"]), q["x"], q["y"], q["z"]; F0 = Matrix.Rotation(q["fa"], 4, "Z"); FA[n] = q["fa"]
        if n == "you":
            rig.show(True)
            if nm in ("old", "eld") and not q["seated"]: p["lean"] = p["lean"] + (.14 if nm == "eld" else .07)
            if s.get("zk"): z += zkey(s["zk"], t)
            if s.get("ball") == "dribble": dr = abs(math.cos(t * 10.5)); p["hands"] = [p["hands"][0], (.46, -.24, .8 + .3 * dr)] if t < .7 else [(.4, .12, 1.0), (.4, -.12, 1.0)] if t < .9 else p["hands"]
            k *= 1 + .07 * grow * math.sin(f * 1.7)
            if s.get("liebed"): root = TR((x - .55, y, .9)) @ Matrix.Rotation(-1.35, 4, "Y") @ TR((0, 0, -.9 * k)) @ Matrix.Scale(k, 4); p["yaw"] = -1.0 + .3 * p["yaw"]
            else: root = TR((x, y, z)) @ F0 @ Matrix.Scale(k, 4)
            tk = round(.35 * math.exp(-since / 4), 3) if since < 20 else 0; TINT.get(nm, 0) != tk and rig.tint((1, .85, .3), tk); TINT[nm] = tk; FT = [root @ Vector(v) for v in p["feet"]]
        else: root = TR((x, y, z)) @ F0 @ Matrix.Scale(k, 4)
        rig.set(root, p, f); H[n] = (rig.hw[0] + rig.hw[1]) / 2; RT[n] = root; RG[n] = rig
    bpy.context.view_layer.update()
    # little gold stars pop out whenever the age changes
    pf = "you" in s["act"] and since < 22 and since < f - s["f0"] + 2 and s["l"] not in ("n101", "n105")
    if pf: c = RG["you"].chest.matrix_world.translation.copy()
    for i, o in enumerate(POOF):
        o.hide_render = not pf
        if pf: a = i * PI / 6 + .2; r = .25 + .85 * (1 - math.exp(-since / 6)); o.matrix_world = TR(c + Vector((r * math.cos(a), -.35, r * math.sin(a) + .1))) @ Matrix.Rotation(-PI / 2, 4, "Z") @ Matrix.Rotation(since * .15 + i, 4, "X") @ Matrix.Scale(max(.01, 1 - since / 22), 4)
    # the blue candle
    cs = s.get("candle")
    if cs:
        if cs == "cake": base = Vector((.0, -.1, 1.14))
        elif cs == "desk": base = Vector((2.68, 1.35, 1.05))
        elif cs == "snow": base = Vector((-11.1, -2.0, .02))
        else: base = RG["you"].hw[1 if cs == "hand" else 0] + Vector((0, 0, .02))
        M = TR(base) @ (Matrix.Rotation(.12, 4, "Y") if cs == "snow" else I4); q = .72 if cs == "cake" else .8 if cs in ("hand", "hand2") else 1; CAN[0].matrix_world = M @ TR((0, 0, .17 * q)) @ Matrix.Scale(q, 4); CAN[1].matrix_world = M @ TR((0, 0, .34 * q)) @ Matrix.Diagonal((1, 1, .06, 1)); w = M @ Vector((0, 0, .34 * q + .03)); lt = s.get("lit"); late = since if since < f - s["f0"] else 99
        if cs == "cake" and lt is None: k = 1 if t < s["cake"] else 0
        elif not lt: k = 0
        elif lt == 1: k = (.6 + 1.0 * math.exp(-late / 7)) if late < 60 else 0
        elif lt == -1: k = .8
        elif lt == -2: k = .55 + .9 * max(0, math.sin(t * 7)) ** 6
        elif lt == -3: k = .32 + .08 * math.sin(t * 9)
        else: k = max(0, bk((t - lt) / .3, 2.5)) * (1 + .6 * math.exp(-max(0, t - lt) * 5)) if t > lt else 0
        flame(w, k, f)
    elif s.get("fire"): flame(Vector((2.68, 1.35, 1.42)), 1.5 + .5 * math.sin(f * .7), f); FLIGHT.location = (.5, -2.0, 1.6); FLIGHT.data.energy = 60 + 30 * math.sin(f * .8)
    else: FLIGHT.data.energy = 0
    if s.get("cake") is not None:
        ck = s["cake"]; CAKE[0].matrix_world = TR((0, -.1, .94)); CAKE[1].matrix_world = TR((0, -.1, 1.1))
        for i in range(11): a = i * 2 * PI / 11; p_ = Vector((.38 * math.cos(a), -.1 + .38 * math.sin(a), 1.22)); CAKE[2 + i].matrix_world = TR(p_); CFL[i].hide_render = t - ck - i * .02 > 0; CFL[i].matrix_world = TR(p_ + Vector((0, 0, .12))) @ Matrix.Diagonal((1, 1, 1 + .2 * math.sin(f * .8 + i), 1))
        v = t - ck
        for i, o in enumerate(SMK): o.hide_render = not (0 < v < 1.6 and ck > 0); o.matrix_world = TR((.3 * math.cos(i * 1.3), -.1 + .3 * math.sin(i * 1.3), 1.35 + clamp(v, 0, 2) * .5 + i * .03)) @ Matrix.Scale(clamp(1 + v - v * v * .8, .05, 2), 4)
    if s.get("gift") is not None: g = bk((t - s["gift"]) / .35) if t > s["gift"] else 0; m = TR((.45, -.15, .98)); GIFT[0].matrix_world = m; GIFT[1].matrix_world = m; GIFT[2].matrix_world = m @ TR((.45 * g, 0, .22 + .35 * g)) @ Matrix.Rotation(.9 * g, 4, "Y")
    if s.get("sweater"):
        m = TR(H["mom"] + Vector((0, 0, -.22 + .015 * math.sin(f * .2)))) @ RT["mom"].to_quaternion().to_matrix().to_4x4() @ TR((.06, 0, 0))
        for o, q in zip(SWT, (I4, TR((0, .5, .12)) @ Matrix.Rotation(.5, 4, "X"), TR((0, -.5, .12)) @ Matrix.Rotation(-.5, 4, "X"), TR((0, 0, .32)), TR((0, 0, -.3)), TR((.075, 0, .02)))): o.matrix_world = m @ q
    if s.get("phone"):
        fa = FA["you"]; m = TR(RG["you"].hw[1] + Vector((0, 0, .1))) @ Matrix.Rotation(fa, 4, "Z") @ (Matrix.Rotation(PI / 2, 4, "Z") if poseat(s, "you", t) in ("ear", "sitear", "sitcall") else Matrix.Rotation(-.3, 4, "Y")); PHN[0].matrix_world = m; PHN[1].matrix_world = m @ TR((-.02, 0, 0))
    if s.get("glove"): m = TR(RG["mia"].hw[1].lerp(RG["you"].hw[0], ss((t - 1.12) / .3)) + Vector((0, -.05, .05))) @ Matrix.Scale(1.15, 4); GLV[0].matrix_world = m; GLV[1].matrix_world = m @ TR((-.08, 0, 0)); GLV[2].matrix_world = m @ TR((0, 0, -.12))
    if s.get("cane"): h = RG["you"].hw[1]; fa = FA["you"]; dr = Vector((math.cos(fa), math.sin(fa), 0)); tip = FT[0] + dr * .2; tip += (h - tip).dot(Vector((-dr.y, dr.x, 0))) * Vector((-dr.y, dr.x, 0)); between(CANE[0], Vector((tip.x, tip.y, .02 + .6 * max(0, FT[0].z))), h + Vector((0, 0, .06)))
    if s.get("bowl"): BOWL[0].matrix_world = TR(RG["you"].hw[0] + Vector((0, 0, .1)))
    if s.get("plates"): [setattr(o, "matrix_world", TR((x, .05, .81))) for o, x in zip(PLT, (-.8, 0, .8))]
    if s.get("ball"):
        if s["ball"] == "you": BB.matrix_world = TR(RG["you"].hw[0] + Vector((0, -.05, .22)))
        else:
            v = t - s.get("slam", 0); rx = RT["you"].translation.x
            if s["ball"] == "dribble": BB.matrix_world = TR((rx + .5, -.26, .2 + .62 * abs(math.cos(t * 10.5)))) if t < .7 else TR(H["you"] + Vector((.06, 0, .02))) if t < .9 else TR(RG["you"].hw[1] + Vector((.05, 0, .15)))
            elif s["ball"] == "slam": BB.matrix_world = TR(RG["you"].hw[1] + Vector((.05, 0, .15))) if v < 0 else TR((4.1, 0, max(.2, 2.86 - 1.2 * v - 4.9 * v * v)))
            else: q = t + .1; BB.matrix_world = TR((4.1 + .35 * q, -.3 * q, .2 + abs(math.cos(q * 6.5)) * .9 * math.exp(-q * 1.7)))
    if s.get("blocks"):
        n_ = 1 + 8 * clamp(u * 1.15); le = .05 * math.sin(f * .13) * n_ / 9
        for i, (o, tx) in enumerate(zip(BLK, BLT)):
            on = i < n_; hide(o, not on); tx.hide_render = not on
            if on: d = clamp((n_ - i) / .5) if i else 1; m = TR((le * i * (i + 2) * .35 + (.05 if i % 2 else -.05), RG["you"].head.matrix_world.translation.y, RG["you"].head.matrix_world.translation.z + .36 * ks + .26 + i * .485 + 1.6 * (1 - ss(d)))) @ Matrix.Rotation(le * i * .5, 4, "Y"); o.matrix_world = m; tx.matrix_world = m @ TR((0, -.42, 0)) @ Matrix.Rotation(PI / 2, 4, "X")
    if s.get("scr") == "ph_party":  # the post is typed live, then sent
        full = "BEST NIGHT EVER!"; n_ = int(clamp((t - .35) / (dur * .72)) * len(full)) if s.get("typed") else len(full); PARTY.data.body = full[:n_] + ("|" if s.get("typed") and int(t * 4) % 2 == 0 else "")
    if s.get("seen") is not None:
        a, b = s["seen"]; a, b = (a, b) if b > 1.0 else (a * dur, b * dur); v = int(21 * clamp((t - a) / (b - a))); SEEN[1].data.body = str(v); SEEN[2].data.body = s.get("word", "BELIEVE IT"); pk = 1 + .12 * (v % 2) * (0 < v < 21); SEEN[0].matrix_world = TR((-.45, -.2, -1.0)) @ Matrix.Diagonal((pk, .4, pk, 1)); SEEN[1].scale = (pk, pk, pk)
    if s.get("hair") is not None:
        c = RG["you"].head.matrix_world.translation + Vector((0, -.1, -.25)); v = t - s["hair"]
        for i, o in enumerate(HAIR): q = v - i * .03; hide(o, not 0 < q < 1.8); o.matrix_world = TR(c + Vector((-.2 - q * (1.3 + .5 * (i % 3)), -.1 - .2 * (i % 4) * q, .1 * math.sin(i * 2) + .5 * q * math.sin(i) + .12 * math.sin(q * 6 + i)))) @ Matrix.Diagonal((1.8, .7, .7, 1))
    e = campos(s, f); (p0, g0, l0), (p1, g1, l1) = s["cam"]; U = Vector((0, 0, s.get("up", 0))); pos, tg = Vector(p0).lerp(Vector(p1), e) + U, Vector(g0).lerp(Vector(g1), e) + U; fw = (tg - pos).normalized()
    if s.get("mirror"):
        for o, d in zip(MF, ((0, .82, .33), (0, .82, -.33), (-.585, .82, 0), (.585, .82, 0))): o.matrix_world = TR(pos + Vector(d))
    if st == "street" and not s.get("day"):
        hv = 2.4 if s.get("storm") else 1; mid = pos + fw * min(5, (tg - pos).length)
        for i, o in enumerate(SNOW): r1, r2, r3 = (i * .618) % 1, (i * .381) % 1, (i * .757) % 1; tt = f / 30; o.location = (mid.x - 5.5 + (r1 * 11 - tt * (.25 + .4 * r3) * hv * 1.6 + 2200) % 11, mid.y - 2.2 + r2 * 6, .02 + (4.6 * r3 - tt * (.7 + .6 * r1) * (1.5 if hv > 1 else 1) + 4600) % 4.6); o.hide_render = (o.location - pos).length < 1.7
    for i, o in enumerate(DUST): r1, r2, r3 = (i * .618) % 1, (i * .381) % 1, (i * .757) % 1; o.location = (tg.x - 3 + r1 * 6 + .2 * math.sin(f * .011 + i), tg.y + .3 + r2 * 1.8, .3 + (r3 * 2.6 + f * .0016 * (1 + r1)) % 2.6); o.scale = (.6, .6, .6)
    hx = s.get("hit"); k = (.1 * math.exp(-(t - hx) * 7) if hx is not None and t >= hx else 0) + (.012 if s.get("fire") else 0); j = Vector((math.sin(f * 2.3), math.cos(f * 1.9), math.sin(f * 2.9 + 1))) * k; br = Vector((math.sin(f * .031), 0, math.cos(f * .024))) * (0 if s.get("mirror") else .012)
    pos = pos + j + br; tg = tg + j * .6; co.location = pos; q = (tg - pos).to_track_quat("-Z", "Y"); co.rotation_mode = "QUATERNION"; co.rotation_quaternion = q @ Quaternion((0, 0, 1), s.get("dutch", 0)); cam.lens = mix(l0, l1, e) * .62 * (1 + .03 * math.exp(-t * 7) * (0 if s.get("mirror") else 1))
    cam.dof.use_dof = bool(s.get("dof")); cam.dof.focus_distance = (tg - pos).length; cam.dof.aperture_fstop = s.get("dof", 2) * 1.5
os.makedirs(OUT, exist_ok=True); t0 = time.time(); n = 0
if args[1] != "thumb": sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 96
if args[1] == "thumb":  # 1280x720 with a clear background: the same boy at 12 and at 83, one candle between them
    for os_ in list(SETS.values()) + list(PROPS.values()): [setattr(o, "hide_render", True) for o in os_]
    for o in FL + [HALO] + SMK + CFL + POOF + list(CLK.values()): o.hide_render = True
    for r, _ in CAST.values(): r.show(False)
    for r in B.values(): r.show(False)
    sc.render.film_transparent = True; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1280, 720, 100; sc.render.image_settings.color_mode = "RGBA"; sc.eevee.taa_render_samples = 64
    SUN.data.energy = 2.9; SUN.data.color = lin("#fff0dc"); KEY.location = (0, -3, 3); KEY.data.energy = 120; WB.default_value = (*lin("#8a8ab0"), 1)
    PO["tk"] = P(hands=[(.1, .4, .95), (.66, -.3, 1.3)], brow=1.2, wide=1.3, open=.9, yaw=.1); PO["to"] = P(hands=[(.42, .34, 1.52), (.42, -.42, 1.5)], brow=1.3, wide=1.3, open=1.1, yaw=-.1, lean=.08)
    for n_, r_, x, y, fa, k in (("tk", B["kid"], -.98, 0, -72, .98), ("to", B["eld"], .98, 0, -102, 1.08)): r_.show(True); r_.set(TR((x, y, 0)) @ Matrix.Rotation(math.radians(fa), 4, "Z") @ Matrix.Scale(k, 4), PO[n_], 20)
    base = B["kid"].hw[1]; [hide(o, False) for o in CAN]; CAN[0].matrix_world = TR(base + Vector((0, 0, .2))) @ Matrix.Scale(1.25, 4); CAN[1].matrix_world = TR(base + Vector((0, 0, .41))) @ Matrix.Diagonal((1, 1, .06, 1)); flame(base + Vector((0, 0, .45)), 1.7, 20); HALO.hide_render = True
    co.rotation_mode = "QUATERNION"; pos, tg = Vector((0, -5.2, 1.5)), Vector((0, 0, 1.3)); co.location = pos; co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y"); cam.lens = 52; cam.dof.use_dof = False; sc.render.filepath = OUT + "/thumb.png"; bpy.ops.render.render(write_still=True); print("DONE thumb"); sys.exit(0)
from shots import SFX
def export_cuts():
    """cuts, whip pans and sound effects for the Remotion edit; footsteps are placed on the frame each foot lands"""
    cuts, fx = [], []
    for i, s in enumerate(SH):
        cuts.append(dict(f=s["f0"], w=int(bool(s.get("whip"))), d=int(bool(s.get("day"))), l=s["l"]))
        if s.get("whip"): fx.append([s["f0"] - 4, "fx/move%d.wav" % (i % 4), .13])
        for n, keys in s["act"].items():
            if s.get("raw") or n in ("k1", "k3"): continue
            pl = motion.Plan(keys, lambda t, n=n: scale_of(s, n, s["f0"] + int(t * 30)), lambda nm, k, n=n: seatz(s, n, nm, k), None); near = 1 if n == "you" or len(s["act"]) == 1 else .55; kind = "fx/snow%d.wav" if s["set"] == "street" else "life/step%d.wav"
            hits = [q[1] for f in (0, 1) for q in pl.steps[f] if q[4]]
            for w in pl.walks.values():
                if w["run"]: d_ = 0; hits += [t / 30 for t in range(int(w["T"][0] * 30), int(w["T"][-1] * 30)) if int(sum(1 for a in [0]) and (t / 30 - w["T"][0]) / (w["T"][-1] - w["T"][0]) * w["D"] / w["d"]) != int((t / 30 + 1 / 30 - w["T"][0]) / (w["T"][-1] - w["T"][0]) * w["D"] / w["d"])]
            for j, t in enumerate(sorted(hits)):
                f = s["f0"] + round(t * 30)
                if s["f0"] <= f < s["f1"]: fx.append([f, kind % (j % 4), round((.06 if s["l"] in ("n173", "b170") else .085 if s["set"] == "street" else .15) * near, 3)])
    at = lambda l, a: next(s["f0"] for s in SH if s["l"] == l and s["a"] == a)
    for l, a, t, file, vol in SFX: fx.append([at(l, a) + round(t * 30), file, vol])
    json.dump(dict(cuts=cuts, fx=sorted(fx)), open(f"{FD}/cuts.json", "w"))
if args[1] == "audit":  # look at the motion of every shot as numbers, without rendering
    export_cuts(); bad = []; dead = []
    for si, s in enumerate(SH):
        for n, fr in baked(s).items():
            hd = [q["p"]["hands"] for q in fr]; mv = 0; tag = f"{si:3d} {s['l']} {n}"
            for g in range(1, len(fr)):
                a, b = fr[g - 1], fr[g]; dh = max(math.dist(hd[g][i], hd[g - 1][i]) for i in (0, 1)); dy = abs(b["p"]["yaw"] - a["p"]["yaw"]); dr = math.dist((a["x"], a["y"], a["z"]), (b["x"], b["y"], b["z"])); df = max(math.dist(b["p"]["feet"][i], a["p"]["feet"][i]) for i in (0, 1)); mv += dh + dy + dr
                if dh > .17: bad.append(f"{tag} f{g} hand jump {dh:.2f} {b['nm']}")
                if dy > .2: bad.append(f"{tag} f{g} head jump {dy:.2f}")
                if dr > .16: bad.append(f"{tag} f{g} body jump {dr:.2f}")
                if df > .3: bad.append(f"{tag} f{g} foot jump {df:.2f} {b['nm']}")
                if g % 4 == 0:
                    p = b["p"]; h = p["hip"]; up = (math.sin(p["lean"]), math.sin(p["side"]), math.cos(p["lean"])); L_ = math.sqrt(sum(v * v for v in up)); hc = [h[i] + up[i] / L_ * .86 for i in range(3)]
                    if min(math.dist(hc, q) for q in p["hands"]) < .36 and b["nm"] not in ("face", "ear", "sitcall", "gasp", "cough", "tower"): bad.append(f"{tag} f{g} hand in head {b['nm']}")
                    if not s.get("raw"):
                        for i in (0, 1):
                            q = p["feet"][i]; d = math.dist((h[0], h[1] + (.11 if i == 0 else -.11), h[2] - .03), (q[0], q[1], q[2] + .1))
                            if d > .86 and b["nm"] not in motion.AIR: bad.append(f"{tag} f{g} leg too long {d:.2f} {b['nm']}")
            if mv / max(1, len(fr)) < .006: dead.append(tag)
    seen_ = {}
    for q in bad: k = q[:14] + " ".join(q.split()[4:6]); seen_.setdefault(k, []).append(q)
    print("SHOTS", len(SH), "FRAMES", T["total"], "shortest", min((s["f1"] - s["f0"], s["l"], s["a"]) for s in SH)); [print(v[0], "x%d" % len(v)) for v in seen_.values()]; print("DEAD", dead); sys.exit(0)
ONLY = set(int(x) for x in args[3].split(",")) if STILLS and len(args) > 3 else None
if STILLS: todo = [(i, s["f0"] + int((s["f1"] - s["f0"]) * .62)) for i, s in enumerate(SH) if not ONLY or i in ONLY]; print("SHOTS", len(SH), "frames", T["total"], flush=True)
else: todo = [(None, f) for f in range(int(args[1]), min(int(args[2]), T["total"]))]
for i, f in todo:
    path = f"{OUT}/s_{i:03d}.jpg" if STILLS else f"{OUT}/f_{f:05d}.jpg"
    if not STILLS and os.path.exists(path) and os.path.getsize(path) > 5000: continue
    try: setframe(f)
    except Exception:
        import traceback; print("FAIL shot", i, f, next(q for q in reversed(SH) if q["f0"] <= f)["l"]); traceback.print_exc()
        if STILLS: continue
        raise
    sc.render.filepath = path; bpy.ops.render.render(write_still=True); n += 1
print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True)
