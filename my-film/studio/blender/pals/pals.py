"""Renderer of the friend Shorts (vertical).  Shots in shots.py, scenery and cast in world.py, acting in ../motion.py.
  blender -b --factory-startup -P studio/blender/pals/pals.py -- <lunch|note|bday> <out> data                     writes src/films/pals/<film>.json (cuts, lines, sounds) and audits the motion
  blender -b --factory-startup -P studio/blender/pals/pals.py -- <film> <out> <first> <last> [scale%] [step]     renders frames (skips finished ones)"""
import json, math, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..")]
from storykit import *
import storykit, motion
args = sys.argv[sys.argv.index("--") + 1:]; FILM, OUT = args[0], args[1]; DATA = args[2] == "data"; PCT = int(args[4]) if len(args) > 4 else 100; STEP = int(args[5]) if len(args) > 5 else 1
FD = os.path.join(HERE, "../../../src/films/pals"); V = json.load(open(f"{FD}/voice.json")); WHO = {l["id"]: (l["who"], l["emotion"]) for l in json.load(open(f"{FD}/cast.json"))["lines"]}
sc = setup(OUT, 1000, (1080, 1920), "#7fc4ee", pct=PCT, samples=16); WB = sc.world.node_tree.nodes["Background"].inputs[0]; L.add_glare(threshold=.97, size=.5, strength=.25)
from world import *
from shots import FILMS, SFX, poses
poses(); SH = FILMS[FILM]; f = 0; LS = []
for s in SH:
    s["f0"] = f; f += round(s["d"] * 30); s["f1"] = f
    for v, t in s["say"]: q = V[v]; LS.append(dict(id=v, r=WHO[v][0], e=WHO[v][1], say=s["f0"] + round(t * 30), n=math.ceil(q["dur"] * 30), env=motion.smooth_env(q["env"]), words=q["words"], t=q["text"]))
TOTAL = f; ROLE = {"you": {"Y"}, "fake": {"F"}, "real": {"R"}}
def seatz(s, n, nm, k): return max(0, .55 - .5 * k) + .02 if nm.startswith("sit") else 0
def campos(s, f): u = clamp((f - s["f0"]) / max(1, s["f1"] - s["f0"])); return .5 * u + .5 * ss(u)
BK = {}
def baked(s):
    if id(s) not in BK: c0, c1 = s["cam"][0][0], s["cam"][1][0]; BK[id(s)] = motion.bake(s, SH.index(s) + 40, lambda n, f: CAST[n][1], LS, lambda n: ROLE.get(n, set()), lambda f: tuple(mix(p, q, campos(s, f)) for p, q in zip(c0[:2], c1[:2])), [], seatz)
    return BK[id(s)]
if DATA:
    fx = []; bad = []
    for i, t, file, vol in SFX[FILM]: fx.append([SH[i]["f0"] + round(t * 30), file, vol])
    for i, s in enumerate(SH):
        for n, keys in s["act"].items():
            pl = motion.Plan(keys, lambda t, n=n: CAST[n][1], lambda nm, k, n=n: seatz(s, n, nm, k), None)
            for j, t in enumerate(sorted(q[1] for a in (0, 1) for q in pl.steps[a] if q[4])):
                if s["f0"] <= s["f0"] + round(t * 30) < s["f1"]: fx.append([s["f0"] + round(t * 30), "life/step%d.wav" % (j % 4), .16])
        for n, fr in baked(s).items():
            for g in range(1, len(fr)):
                a, b = fr[g - 1], fr[g]; dh = max(math.dist(a["p"]["hands"][q], b["p"]["hands"][q]) for q in (0, 1)); dr = math.dist((a["x"], a["y"], a["z"]), (b["x"], b["y"], b["z"]))
                if dh > .2 or dr > .14: bad.append(f"{i} {n} f{g} hand {dh:.2f} body {dr:.2f} {b['nm']}")
    json.dump(dict(total=TOTAL, shots=[dict(f=s["f0"], d=s["f1"] - s["f0"], label=s["label"], sit=s["sit"]) for s in SH], lines=[dict(id=l["id"], who=l["r"], f=l["say"], n=l["n"], t=l["t"], words=l["words"]) for l in LS], fx=sorted(fx)), open(f"{FD}/{FILM}.json", "w"))
    late = [(l["id"], l["say"] + l["n"]) for l in LS if any(s["f0"] <= l["say"] < s["f1"] < l["say"] + l["n"] + 4 for s in SH)]; print("FILM", FILM, TOTAL, "frames", f"{TOTAL / 30:.1f}s", "cut-off lines:", late); [print(q) for q in bad[:14]]; sys.exit(0)

def merge(name):
    os_ = [o for o in SETS[name] if o.type == "MESH"]; bpy.context.view_layer.update(); mw = {o: o.matrix_world.copy() for o in os_}
    for o in os_: o.parent = None; o.matrix_world = mw[o]
    bpy.context.view_layer.update(); keep = [o for o in SETS[name] if o.type != "MESH"]
    for grp in ([o for o in os_ if o.visible_shadow], [o for o in os_ if not o.visible_shadow]):
        if len(grp) > 1:
            with bpy.context.temp_override(active_object=grp[0], object=grp[0], selected_objects=grp, selected_editable_objects=grp): bpy.ops.object.join()
        keep += grp[:1]
    SETS[name] = keep
USED = {s["set"] for s in SH}
for n in SETS:
    if n in USED: merge(n)
SUN = light("SUN", (-4, -7, 9), 2.6); KEY = light("AREA", (0, -1.5, 4), 100, 3); PT = light("POINT", (0, 0, 0), 0, col="#ffb050"); cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_width = cam.sensor_height = 36; cam.sensor_fit = "VERTICAL"; cam.dof.use_dof = True; cam.dof.aperture_fstop = 1.6
LOOK = dict(cafe=("#a8c8b8", 2.7, "#fff4e0", 90, "#ffffff"), hall=("#b0a8c8", 2.6, "#fff2dc", 100, "#ffffff"), room=("#2a2450", 1.15, "#c4c0ff", 210, "#ffc890"), door=("#2a2450", 1.0, "#b8c0ff", 190, "#ffc890"), club=("#2a1450", 1.1, "#d8b8ff", 170, "#ff8ad0"))
COLL = sc.collection; IN = {}; cur = [None]; TR = Matrix.Translation; I4 = Matrix.Identity(4)
for g in [*SETS.values(), *PROPS.values(), *[r.objs for r, _ in CAST.values()]]:
    for o in g: IN[o] = True
def vis(s):
    if cur[0] is s: return
    cur[0] = s; pr = set()
    if s.get("tray"): pr |= {"tray", "splat"}
    if s.get("sand"): pr |= {"swa", "swb"}
    if s["set"] == "door": pr.add("door")
    for k in ("bag", "note", "cake", "flat", "phone", "rain", "drip", "hats"): pr |= {k} if s.get(k) is not None else set()
    want = set(SETS[s["set"]])
    for n in pr: want.update(PROPS[n])
    for n in s["act"]: want.update(CAST[n][0].objs)
    for o, there in IN.items():
        w = o in want
        if w and not there: COLL.objects.link(o)
        elif there and not w: COLL.objects.unlink(o)
        IN[o] = w; o.hide_render = False
    mul = dict(room=(.8, .74, .95), door=(.78, .76, 1), club=(.86, .7, 1)).get(s["set"], (1, 1, 1)); [r.light(mul) for r, k in CAST.values()]
    w, se, sk, ke, kc = LOOK[s["set"]]; WB.default_value = (*lin(w), 1); SUN.data.energy = se; SUN.data.color = lin(sk); KEY.data.energy = ke; KEY.data.color = lin(kc)
def put(objs, m, locs):
    for o, q in zip(objs, locs): o.matrix_world = m @ TR(q)
def CC(p, g): return Vector((p.x - g.x, p.y - g.y, 0)).normalized()
def BB(P, p, g):
    """faces the camera: -x of the prop looks at the lens"""
    c = CC(p, g); return Matrix.Translation(P) @ Matrix((-c, Vector((0, 0, 1)).cross(-c), Vector((0, 0, 1)))).transposed().to_4x4()
def setframe(f):
    s = next(q for q in reversed(SH) if q["f0"] <= f); vis(s); t = (f - s["f0"]) // 2 * 2 / 30; B = baked(s); RG, RT = {}, {}
    e = campos(s, f); (p0, g0, l0), (p1, g1, l1) = s["cam"]; pos, tg = Vector(p0).lerp(Vector(p1), e), Vector(g0).lerp(Vector(g1), e)
    for n in s["act"]:
        r, k = CAST[n]; q = B[n][(f - s["f0"]) // 2 * 2]; r.extra = dict(hat=n == "you" and s.get("hat"), nose=n in ("you", "real") and s.get("nose")); root = TR((q["x"], q["y"], q["z"])) @ Matrix.Rotation(q["fa"], 4, "Z") @ Matrix.Scale(k, 4); r.set(root, q["p"], f, pos, tg); RG[n], RT[n] = r, root
    bpy.context.view_layer.update(); mid = lambda n: (RG[n].hw[0] + RG[n].hw[1]) / 2
    rz = lambda n: Matrix.Rotation(B[n][f - s["f0"]]["fa"], 4, "Z"); PT.data.energy = 0
    if s.get("tray"):
        d = s["tray"]; n = d["who"]; T0 = d.get("drop"); sl = [(.18, .09, .08), (-.2, .08, .12), (.02, -.08, .07), (.2, -.1, .05)]
        for o in PROPS["splat"]: o.hide_render = True
        if T0 is None:
            m = TR(mid(n) + Vector((0, 0, .03))) @ rz(n)
            if d.get("table") and t > d["table"][0]: e = ss((t - d["table"][0]) / .35); a = m.translation.lerp(Vector((d["table"][1], .2, .82)), e); m = TR(a) @ Matrix.Rotation(B[n][f - s["f0"]]["fa"], 4, "Z")
            TRAY[0].matrix_world = m; put(FOOD, m, sl)
        else:  # flies out of the hands, flips and lands; the food keeps going
            v = t - T0; x0, y0 = RT[n].translation.x + .22, RT[n].translation.y - .36; z = 1.12 + 1.1 * v - 7.5 * v * v; land = .47; e = min(max(v, 0), land)
            TRAY[0].matrix_world = TR((x0 + .15 * e, y0 - .2 * e, max(.05, 1.12 + 1.1 * e - 7.5 * e * e))) @ Matrix.Rotation(-.4 + min(1, e / land) * (PI + .4) + (.12 * math.exp(-(v - land) * 9) * math.sin((v - land) * 30) if v > land else 0), 4, "Y")
            for i, o in enumerate(FOOD): l2 = land + .05 * i; q = min(max(v, 0), l2); b = max(0, v - l2); hop = .16 * abs(math.sin(b * 11)) * math.exp(-b * 6) if i in (0, 2) else 0; o.matrix_world = TR((x0 + (-.75, .75, -.3, .55)[i] * q * 1.25 + (.25 * (1 - math.exp(-b * 3)) if i == 0 else 0), y0 + (-.3, .1, -.6, -.5)[i] * q, max(.09, 1.3 + (2.0, 1.6, 1.9, 2.3)[i] * q - 9 * q * q) + hop)) @ Matrix.Rotation(q * 9 + i, 4, "X")
            on = v > land; g = ss((v - land) / .12)
            for o, (a, b_) in zip(SPL, ((-.1, -.38), (.38, -.2))): o.hide_render = not on; o.matrix_world = TR((x0 + a, y0 + b_, .012)) @ Matrix.Diagonal((1.5 * g + .01, 1.0 * g + .01, 1, 1)); [setattr(c, "hide_render", not on) for c in o.children]
    if s.get("sand"):
        d = s["sand"]; h = RG[d["a"]].hw; sp = t > d["split"]; e = ss((t - d["split"]) / .25); ly = [(0, 0, -.045), (0, 0, 0), (0, 0, .045)]; base = mid(d["a"]) + Vector((0, -.02, .07)); show = t > (d["split"] - .85)
        a = TR(base.lerp(h[0] + Vector((0, -.03, .08)), e) + Vector((.09 * (1 - e), 0, 0))); gv = ss((t - d["give"]) / .3); b = TR((base.lerp(h[1] + Vector((0, -.03, .08)), e) + Vector((-.09 * (1 - e), 0, 0))).lerp(RG[d["to"]].hw[1] + Vector((0, -.03, .09)), gv))
        put(SWA, a, ly); put(SWB, b, ly); [setattr(o, "hide_render", not show) for o in PROPS["swa"] + PROPS["swb"]]
    if s.get("bag"): v = t - s["bag"]; z = max(.8, 1.35 - 5 * max(0, v) ** 2); sq = 1 - .18 * math.exp(-(v - .33) * 12) if v > .33 else 1; m = TR((.52, .95, z)) @ Matrix.Diagonal((1, 1, sq, 1)); BAG[0].matrix_world = m; BAG[1].matrix_world = m @ TR((0, -.2, -.05)); [setattr(o, "hide_render", v < 0) for o in PROPS["bag"]]
    if s.get("note"):
        d = s["note"]; n = d["on"]; bk_ = BB(RG[n].backP + CC(pos, tg) * .36, pos, tg) @ Matrix.Rotation(.06, 4, "X"); m = bk_
        if d.get("slap") is not None and t < d["slap"]:
            src = TR(RG["real"].hw[1]) @ rz("real") if n == "real" else TR(bk_.translation + Vector((-.9, -.7, .35))) @ Matrix.Rotation(-.8, 4, "Z"); m = src.lerp(bk_, clamp(t / d["slap"]) ** 2) if n != "real" else src
        if d.get("peel") is not None and t > d["peel"]: m = bk_.lerp(TR(RG[d["to"]].hw[1] + Vector((0, 0, .06))) @ rz(d["to"]) @ Matrix.Scale(.8, 4), ss((t - d["peel"]) / .25))
        NOTE[0].matrix_world = m; [setattr(o, "matrix_world", m @ TR((-.012, 0, z)) @ Matrix.Rotation(-PI / 2, 4, "Z") @ Matrix.Rotation(PI / 2, 4, "X")) for o, z in zip(NTX, (.06, -.075))]
    if s.get("cake") is not None:
        cx = .5; CAKE[0].matrix_world = TR((cx, .0, .91)); CAKE[1].matrix_world = TR((cx, .0, 1.05)); out = s["cake"] if s["cake"] != 1 else 99
        for i in range(5): a = i * 2 * PI / 5 + .3; q = Vector((cx + .2 * math.cos(a), .2 * math.sin(a), 1.15)); CAKE[2 + i].matrix_world = TR(q); CFL[i].hide_render = t > out + i * .05; CFL[i].matrix_world = TR(q + Vector((0, 0, .1))) @ Matrix.Diagonal((1, 1, 1 + .25 * math.sin(f * .8 + i * 2), 1))
        PT.location = (cx - .1, .1, 1.5); PT.data.energy = 16 * (1 - ss((t - out) / .25)) * (1 + .08 * math.sin(f * .7)); KEY.data.energy = LOOK["room"][3] * (.62 + .38 * (1 - ss((t - out) / .4)))
    if s.get("flat"):
        m = TR((.02, .05, .82)) if s["flat"].get("table") else TR(mid(s["flat"]["who"]) + Vector((0, -.04, .04))); BOX[0].matrix_world = m; put(FLAT, m, [(0, 0, .07), (.02, 0, .12), (.1, -.05, .16)]); FLAT[0].matrix_world = FLAT[0].matrix_world @ Matrix.Rotation(.05, 4, "X"); [setattr(o, "hide_render", s["set"] == "door" and t < s["open"] + .14) for o in PROPS["flat"]]
    if s.get("hats"):
        for o, (x, y, a) in zip(HATS, ((1.35, .15, .2), (-1.35, .15, -.15), (1.05, 1.15, .1), (-1.05, 1.15, -.2))): o.matrix_world = TR((x, y, .55)) @ Matrix.Rotation(a, 4, "Y") @ Matrix.Scale(1.15, 4)
    if False: HATS[4].matrix_world = RG["you"].head.matrix_world @ TR((-.02, .06, .33)) @ Matrix.Rotation(-.18, 4, "X") @ Matrix.Scale(1.2, 4)
    if False: [setattr(o, "matrix_world", RG[n].head.matrix_world @ TR((.345, .0, -.055))) for o, n in zip(NOSE, ("you", "real"))]
    if s.get("phone"): ph = s["phone"] if isinstance(s["phone"], dict) else {}; w_ = ph.get("who", "you"); [setattr(o, "hide_render", t > ph.get("until", 99)) for o in PHN]; m = TR(RG[w_].hw[1] + Vector((0, 0, .1))) @ rz(w_) @ Matrix.Rotation(-.35, 4, "Y"); PHN[0].matrix_world = m; PHN[1].matrix_world = m @ TR((-.02, 0, 0))
    if s["set"] == "door": a = 1.75 * (1 - (1 - clamp((t - s["open"]) / .45)) ** 3); m = TR((.91, 1.42, 1.39)) @ Matrix.Rotation(a * -1 + 0, 4, "Z") @ TR((-.91, 0, 0)); DOOR[0].matrix_world = m; DOOR[1].matrix_world = m @ TR((-.72, -.1, -.1))
    if s.get("rain"):
        for i, o in enumerate(RAIN): r1, r2, r3 = (i * .618) % 1, (i * .381) % 1, (i * .757) % 1; z = 5 * ((r3 - t * (1.5 + .4 * r1)) % 1); between(o, Vector((-1.6 + 3.2 * r1, 2.4 + 2.2 * r2, z)), Vector((-1.63 + 3.2 * r1, 2.4 + 2.2 * r2, z + .3)))
    if s.get("drip"):
        h = RG["real"].headP
        for i, o in enumerate(DRIP): q = (t * 1.3 + i * .1) % 1; o.location = h + Vector((.34 * math.cos(i * 2.1), -.3, .1 - .9 * q * q)); o.scale = (1 - q * .4,) * 3
    if s["set"] == "club": KEY.data.color = lin(["#ff5a9a", "#5ad8ff", "#ffe14a", "#8aff8a"][int(t * 4) % 4])
    hx = s.get("hit"); k = .07 * math.exp(-(t - hx) * 8) if hx is not None and t >= hx else 0; j = Vector((math.sin(f * 2.3), 0, math.sin(f * 2.9 + 1))) * k
    pos += j; tg += j * .6; cam.dof.focus_distance = (tg - pos).length; co.location = pos; co.rotation_mode = "QUATERNION"; co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y"); cam.lens = mix(l0, l1, e) * (1 + .03 * math.exp(-t * 7)); KEY.location = (tg.x - .3, min(tg.y, .5) - 1.7, 3.6)
os.makedirs(OUT, exist_ok=True); sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 96; t0 = time.time(); n = 0
for f in range(int(args[2]), min(int(args[3]), TOTAL), STEP):
    path = f"{OUT}/f_{f:05d}.jpg"
    if os.path.exists(path) and os.path.getsize(path) > 4000: continue
    setframe(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True); n += 1
print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True)
