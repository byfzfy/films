"""Sheets of the block people and a check of the rig.
  blender -b --factory-startup -P studio/blender/blocky/sheets.py -- <out.jpg> characters|expressions|outfits|poses|poses2|poses3|acts|fx [film]
  blender -b --factory-startup -P studio/blender/blocky/sheets.py -- <out.json> check [film]
A third word toon or classic picks the body (without it: the one of the film, else classic): ... -- <out.jpg> poses "" toon      classic also has the sheet speech.
With a film name the people come from CAST in studio/blender/<film>/world.py, otherwise six examples are drawn."""
import sys, os, math, json, ast, re, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..")]
import bpy; from mathutils import Matrix, Vector
from toonrig import *; import people as B, storykit, motion, acts; PI = math.pi
out, mode, film, body = (sys.argv[sys.argv.index("--") + 1:] + ["", "", ""])[:4]; mode = mode or "characters"
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.30, .36, .50, 1); sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.eevee.taa_render_samples = 16
if not body: q_ = os.path.join(H, "..", film, "shots.py"); m_ = re.search(r'^BODY\s*=\s*"(\w+)"', open(q_, encoding="utf8").read(), re.M) if film and os.path.exists(q_) else None; body = m_.group(1) if m_ else "classic"
if body == "classic" or mode == "proof": import classic as CL
A = dict(Sam=dict(), Bo=dict(skin="#8a5634", hair="curls", hairc="#241a1c", top="#f0b429", trim="#e2483c", wear=["stripe", "backpack"], eyes="#7a4a24"), Mia=dict(skin="#f3cba6", hair="ponytail", hairc="#c4602c", top="#e76f8a", pants="#5d4a8a", wear=["hoodie"], eyes="#3f9a5c"), Rex=dict(skin="#d99a6c", hair="spikes", hairc="#20222e", top="#2f7f6d", wear=["jacket"], jacket="#8a3a30", eyes="#5a3a22", build="teen"), Ivy=dict(skin="#efc09a", hair="long", hairc="#e6bc62", top="#8f7be0", wear=["skirt", "short sleeves"], skirt="#4a3f8c", eyes="#3b7dd8"), Gus=dict(skin="#b9754a", hair="grey", hairc="#cfd2d8", top="#5a6472", wear=["suit", "glasses", "beard"], build="old", eyes="#4a5a6a"))
if film:   # only the CAST part of world.py is read; the world itself is not built
    src = open(os.path.join(H, "..", film, "world.py"), encoding="utf8").read(); ns = {}
    for q in ast.parse(src).body:
        if isinstance(q, ast.Assign) and any(getattr(t, "id", "") in ("CAST", "LK") for t in q.targets): exec(compile(ast.Module([q], []), "cast", "exec"), ns)
    A = {n: (v[0] if isinstance(v, tuple) else v) for n, v in ns["CAST"].items()}
VS = [v for v in B.VIS if v != "rest"]; PO = storykit.PO; acts.add(PO); body == "classic" and (CL.redo(PO), CL.seats(PO)); N_ = [0]; F = list(B.FEEL); names = list(A)
def person(look, pose="idle", at=(0, 0), z=0., deg=-60, k=1., feel=None, fn=None, vis=None, body=body):
    p = dict(PO[pose]); p.update(mw=1., teeth=1., round=0., lid=0.); p.update(B.FEEL[feel] if feel else {}); N_[0] += 1; CLS = body == "classic"; c = (CL.ClassicBlock if CLS else B.Block)("p%d" % N_[0], look, N_[0] + 3); p["el"] = [motion.EL[pose]] * 2 if pose in motion.EL else [motion.elbow(h) for h in p["hands"]]; p["hp"] = acts.HANDS.get(pose, ("relax", "relax")); m = Matrix.Translation((*at, z)) @ Matrix.Rotation(math.radians(deg), 4, "Z") @ Matrix.Scale(k * (CL.SCALE if CLS else 1), 4); fn and fn(m, p); not CLS and vis and p.update(open=B.VIS[vis][0], round=B.VIS[vis][1], mw=B.VIS[vis][2])
    if CLS: CL.feet_wide(p); CL.body_pose(p); p["face"] = feel or CL.nearest(p); p["vis"] = vis
    c.prep([(m, p)] * 3); c.blink = []; c.set(1, (0, -30, 1), (0, 0, 1)); return c
def bar(x0, x1, z): g = B.Mesh(); g.box((x1 - x0, 1.6, .06), ((x0 + x1) / 2, .1, z - .035), "#5a6a8c" if mode != "proof" else "#b98a5e", "cloth", .02); g.make("bar")
TXT = glow("label", "#ffffff", 1.0)
def label(t, x, z, size=.15): storykit.text(t, size, TXT, (x, -1.2, z)).visible_shadow = False
if mode == "check":
    BAD = []; seen = 0; HB = Vector((B.HX, B.HY, B.HZ))
    KNOW = dict(hair="bald buzz crop swoop spikes messy curls bob long ponytail braids buns flat side grey mohawk".split(), wear="hoodie stripe stripes jacket suit emblem number apron coat vest scarf backpack cape badge belt skirt shorts|short sleeves|stripe sleeves|cuffs watch beard earrings glasses headset pocket overalls suspenders".replace("|", ",").split(","), hat="cap beanie band crown helmet chef".split()); KNOW["wear"] = {q for s_ in KNOW["wear"] for q in ([s_] if "sleeves" in s_ else s_.split())}
    if body != "classic": KNOW["wear"] -= {"pocket", "overalls", "suspenders"}   # only painted clothes have these
    for n, l in A.items():
        extra = [k for k in l if k not in B.DEFAULT and k not in ("skirt", "jacket", "coat", "apron", "tie", "scarf", "backpack", "cape", "browc", "glove", "eye", "hatc", "hatt", "glasses", "headset", "head", "boots", "cheeks", "emblem")]; wrong = [q for q in l.get("wear", []) if q not in KNOW["wear"]] + ([l["hair"]] if l.get("hair", "crop") not in KNOW["hair"] else []) + ([l["hat"]] if l.get("hat") and l["hat"] not in KNOW["hat"] else []) + ([l["build"]] if l.get("build", "adult") not in B.BUILD else [])
        if extra or wrong: BAD.append(f"{n}: unknown {extra + wrong}")
    for bn in (("adult", "kid", "big") if not film else ("adult",)):
        if body == "classic":   # this body has no loose parts: its own numbers are asked for (metres before SCALE)
            c = CL.ClassicBlock("chk" + bn, dict(build=bn), 5)
            for pn in ([*acts.POSES] if not film else [*PO]):
                if pn.startswith("~"): continue
                p = dict(PO[pn]); p["el"] = [motion.EL[pn]] * 2 if pn in motion.EL else [motion.elbow(h) for h in p["hands"]]; p["hp"] = acts.HANDS.get(pn, ("relax", "relax")); CL.feet_wide(p); CL.body_pose(p); p["face"] = CL.nearest(p); p["vis"] = None; want = [Vector(f) for f in p["feet"]]; c.prep([(Matrix(), p)] * 3); c.blink = []; c.set(1, (0, -9, 1), (0, 0, 1)); seen += 1; say = lambda t: BAD.append(f"{bn} {pn}: {t}"); HI, CI = c.HD.inverted(), c.ob["chest"].matrix_world.inverted(); U = CL.U
                for i, sd in enumerate("LR"):
                    c.miss[i] > .15 and say(f"{sd} hand {c.miss[i]:.2f} short of its place"); M = c.HM[i]; Q = [M @ Vector((x * U * .47, y * U * .47, z * U)) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (0, -.2)]
                    q = [HI @ v for v in Q]; any(abs(v.z) < .57 * U and v.xy.length < CL.radius(v.z) - .02 for v in q) and say(f"{sd} hand inside the head"); q = [CI @ v for v in Q]; any(abs(v.x) < .5 * U - .02 and abs(v.y) < .97 * U - .02 and .03 < v.z < 1.95 * U for v in q) and say(f"{sd} hand inside the chest"); min(v.z for v in Q) < -.05 and say(f"{sd} hand under the ground")
                    S_ = c.ob["shoe" + sd].matrix_world; lo = min((S_ @ Vector((x * U, y * U, -.201 * U))).z for x in (-.5, .5) for y in (-.5, .5)); lo < -.035 and say(f"{sd} foot {lo:.2f} under the ground"); f = (c.O + c.r * 0 + Vector(want[i]) - S_.translation); f.z = 0; f.length > .15 and say(f"{sd} foot {f.length:.2f} away from its place")
            continue
        c = B.Block("chk" + bn, dict(build=bn), 5); ST = {k: [tuple(v.co) for v in o.data.vertices] for k, o in c.ob.items()}
        for pn in ([*acts.POSES] if not film else [*PO]):
            if pn.startswith("~"): continue
            p = dict(PO[pn]); p["el"] = [motion.EL[pn]] * 2 if pn in motion.EL else [motion.elbow(h) for h in p["hands"]]; p["hp"] = acts.HANDS.get(pn, ("relax", "relax")); c.prep([(Matrix(), p)] * 3); c.blink = []; c.set(1, (0, -9, 1), (0, 0, 1)); seen += 1; C_ = c.ob["chest"].matrix_world.inverted(); HI = c.HD.inverted(); say = lambda t: BAD.append(f"{bn} {pn}: {t}")
            for i, sd in enumerate("LR"):
                d = (c.HM[i].translation - Vector(p["hands"][i])).length; d > .10 and say(f"{sd} hand {d:.2f} away from its place"); tip = c.HM[i] @ Vector((0, 0, -.13)); mid = c.ob["arm2" + sd].matrix_world @ Vector((0, 0, -.14)); el = c.ob["arm2" + sd].matrix_world.translation
                for nm, P in (("hand", tip), ("wrist", c.HM[i].translation), ("forearm", mid), ("elbow", el)):
                    q = C_ @ P; abs(q.x) < .13 and abs(q.y) < .20 * c.wd and .03 < q.z < .46 and say(f"{sd} {nm} inside the chest"); q = HI @ P; abs(q.x) < HB.x - .01 and abs(q.y) < HB.y - .01 and abs(q.z) < HB.z - .01 and say(f"{sd} {nm} inside the head")
                a, b = (c.ob[k + sd].matrix_world.to_3x3() @ Vector((0, 1, 0)) for k in ("arm1", "arm2")); a.dot(b) < .2 and say(f"{sd} arm twisted"); lo = min((c.ob["shoe" + sd].matrix_world @ v.co).z for v in c.ob["shoe" + sd].data.vertices); lo < -.035 and say(f"{sd} foot {lo:.2f} under the ground"); f = (c.ob["shoe" + sd].matrix_world.translation - Vector(p["feet"][i]) - Vector((0, 0, .082))).length; f > .09 and say(f"{sd} foot {f:.2f} away from its place")
        for k, o in c.ob.items():
            if [tuple(v.co) for v in o.data.vertices] != ST[k]: BAD.append(f"{bn}: part {k} changed its shape")
    if film:
        pf = os.path.join(H, "../../../src/films", film, "plan.json"); P = json.load(open(pf, encoding="utf8")) if os.path.exists(pf) else dict(shots=[]); size = {}
        for s in P["shots"]:
            for n, q in s["people"].items(): n in A or BAD.append(f"shot {s['k']}: {n} is not in CAST"); any(v["at"] and 0 < v["at"][0] < 1 and 0 < v["at"][1] < 1 for v in q) or BAD.append(f"shot {s['k']}: the face of {n} is never in the picture")
    json.dump(dict(poses=seen, bad=BAD), open(out, "w"), indent=1); print("CHECK", seen, "poses,", len(A), "people,", len(BAD), "findings"); [print("  ", q) for q in BAD[:90]]; sys.exit(0)
co = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(co); sc.camera = co; co.data.type = "ORTHO"; co.data.clip_end = 100
def sheet(cells, cols, cw, ch, up=0., px=190):
    """cells: [(label, function(x, z))]"""
    rows = math.ceil(len(cells) / cols); W, HH = cols * cw, rows * ch
    for i, (t, f) in enumerate(cells):
        x, z = (i % cols + .5) * cw - W / 2, -(i // cols + 1) * ch; f(x, z + .38 - up); up or bar(x - cw / 2 + .03, x + cw / 2 - .03, z + .38); label(t, x, z + .20)
    HH += .30; co.location = (0, -30, -HH / 2 + .32 + 30 * math.tan(.10)); co.rotation_euler = (PI / 2 - .10, 0, 0); co.data.ortho_scale = max(W, HH); sc.render.resolution_x, sc.render.resolution_y = int(W * px), int(HH * px)
GOLD = mode == "proof"
if not GOLD: light("SUN", (-3, -7, 5), 3.4, col="#ffe2bc", tgt=(0, 0, 0)); light("SUN", (5, -6, 2), 1.0, col="#a8c4ff", tgt=(0, 0, 0))
if mode == "characters": sheet([(f"{n} {v}", lambda x, z, n=n, d=d: person(A[n], "idle", (x, 0), z, d)) for n in names for v, d in (("front", -90), ("three quarter", -40), ("side", 0), ("back", 70))], 8 if len(names) > 2 else 4, 1.25, 2.6, px=170)
if mode == "expressions": sheet([(f, lambda x, z, f=f, i=i: [setattr(o, "hide_render", True) for c_ in [person(A[names[(i // 8) % len(names)]], "idle", (x, 0), z, -80, 1, f)] for o in c_.objs if o not in (c_.ob["head"], c_.face_) and not o.name.endswith("_Head")]) for i, f in enumerate(F)], 8, .95, 1.20, up=1.25, px=240)
if mode == "speech": sheet([(f"{v}  {f}", lambda x, z, f=f, v=v: [setattr(o, "hide_render", True) for c_ in [person(A[names[1 % len(names)]], "idle", (x, 0), z, -80, 1, f, None, v)] for o in c_.objs if o not in (c_.ob["head"], c_.face_) and not o.name.endswith("_Head")]) for f in ("happy", "sad", "angry") for v in VS], 11, .95, 1.20, up=1.25, px=200)
if mode == "outfits":
    O = [("hoodie",), ("stripe", "cuffs"), ("stripes",), ("jacket",), ("suit",), ("emblem", "cape"), ("number", "shorts"), ("apron",), ("coat",), ("vest",), ("scarf",), ("backpack",), ("skirt", "short sleeves"), ("belt", "badge"), ("stripe sleeves", "watch"), ("glasses",), ("headset",), ("earrings", "beard")]; HR = "bald buzz crop swoop spikes messy curls bob long ponytail braids buns flat side grey mohawk".split(); HT = "cap beanie band crown helmet chef".split(); base = A[names[0]]
    sheet([(" + ".join(o), lambda x, z, o=o: person(dict(base, wear=list(o)), "idle", (x, 0), z, -58)) for o in O] + [(h, lambda x, z, h=h: person(dict(base, hair=h), "idle", (x, 0), z, -58)) for h in HR] + [(h, lambda x, z, h=h: person(dict(base, hat=h), "idle", (x, 0), z, -58)) for h in HT], 10, 1.2, 2.6, px=150)
if GOLD:   # the new body above, the old one below, in the light of the look gold
    import stage; from looks import LOOKS as LK_; lk = LK_["gold"]; lk = dict(lk, hdr=film) if film else lk; SP = stage.spec(lk); sc.view_settings.exposure = SP[0]; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (*lin(lk["low"]), 1); bg.inputs[1].default_value = lk["sky"]; stage.Sky(w, bg).use(lk["hdr"], lk["dir"]); d_ = lk["dir"]; o = light("SUN", (0, 0, 9), lk["sun"], col=lk["suncol"], tgt=d_ and (d_[0] * 9, d_[1] * 9, 9 + d_[2] * 9)); o.data.angle = .03; CS = {}; film = ""
    who = dict(skin="#e9b48a", hair="swoop", hairc="#5a3420", top="#3f8fd0", trim="#f4f1ea", pants="#39405e", wear=["hoodie"])
    def cell(b, pose, deg, feel, vis=None, prop=None):
        def f(x, z):
            c = person(who, pose, (x, 0), z, deg, 1., feel, None, vis, b); CS[c.nm] = (c, math.radians(deg)); g = B.Mesh(); bpy.context.view_layer.update()
            if prop == "box": q = [c.both(i) if b == "classic" else c.grip(i) for i in (0, 1)]; g.box((.34, .36, .32), (0, 0, 0), "#8f6fe0", "plastic", .02); g.box((.35, .06, .33), (0, 0, 0), "#ffd84a", "plastic", .006); g.box((.06, .37, .33), (0, 0, 0), "#ffd84a", "plastic", .006); g.make("box").matrix_world = Matrix.Translation((q[0].translation + q[1].translation) / 2) @ Matrix.Rotation(math.radians(deg), 4, "Z")
            if prop == "stool": g.box((.46, .50, .44), (0, 0, .22), "#a06a3c", "plastic", .02); g.make("stool").matrix_world = Matrix.Translation((x, 0, z)) @ Matrix.Rotation(math.radians(deg), 4, "Z")
        return f
    PO["walkx"] = storykit.P(hip=(0, 0, .925), lean=.05, tw=.16, feet=[(.30, .13, 0), (-.32, -.13, .04)], toe=(-.25, .45), hands=[(-.16, .34, .96), (.30, -.34, 1.02)]); W_ = [("front", "idle", -90, "happy"), ("side", "idle", 0, "happy"), ("three quarter", "idle", -48, "happy"), ("walk", "walkx", -20, "determined"), ("hold", "carry", -40, "grin", None, "box"), ("sit", "sittype", -30, "hopeful", None, "stool"), ("talk", "finger", -62, "happy", "AI")]
    co.location = (0, -30, 1); old = light
    def go():
        S_ = stage.Stars({n: c for n, (c, _) in CS.items() if c.__class__ is CL.ClassicBlock}); [S_.aim(n, CS[n][0], 0, (CS[n][0].headP.x, -30, CS[n][0].headP.z), CS[n][1], SP, lk["dir"]) for n in S_.L]
    add = [(f"{'new' if b == 'classic' else 'old'}: {t}", cell(b, *q)) for b in ("classic", "toon") for t, *q in W_]; sheet(add, 7, 1.95, 2.75, px=190); go()
    im = bpy.data.images.new("back", 4, 256); a_ = np.linspace(0, 1, 256)[:, None, None]; g_ = (np.array([.86, .52, .34]) * (1 - a_) + np.array([.36, .40, .62]) * a_); im.pixels.foreach_set(np.concatenate([np.repeat(g_, 4, 1), np.ones((256, 4, 1))], 2).astype(np.float32).ravel()); im.update()
    m_ = bpy.data.materials.new("back"); m_.use_nodes = True; n_, l_ = m_.node_tree.nodes, m_.node_tree.links; e_ = n_.new("ShaderNodeEmission"); t_ = n_.new("ShaderNodeTexImage"); t_.image = im; e_.inputs[1].default_value = .55; l_.new(t_.outputs[0], e_.inputs[0]); l_.new(e_.outputs[0], n_["Material Output"].inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 9, -3.6), rotation=(PI / 2, 0, 0)); bk = bpy.context.object; bk.scale = (20, 9, 1); bk.data.materials.append(m_); bk.visible_shadow = bk.visible_diffuse = bk.visible_glossy = False
PN = list(acts.POSES)
if mode in ("poses", "poses2", "poses3"): L_ = PN[:len(PN) // 2 + 1] if mode == "poses" else PN[len(PN) // 2 + 1:] if mode == "poses2" else [n for n in PO if n not in acts.POSES and "~" not in n];   # poses3: the ones every style has (storykit)
if mode in ("poses", "poses2", "poses3"): sheet([(n, lambda x, z, n=n, i=i: person(A[names[i % len(names)]], n, (x, 0), z, -42)) for i, n in enumerate(L_)], 9, 1.55, 2.85, px=140)
if mode == "acts":   # the same jump and gestures, moment by moment
    C = [(f"jump {t:+.2f}", lambda x, z, t=t: person(A[names[0]], "idle", (x, 0), z, -35, 1, None, lambda m, p: acts.jump(m, p, t, .6, .5))) for t in (-.26, -.12, -.03, .05, .15, .3, .45, .57, .66, .85)]
    for g, T in (("nod", (.12, .3)), ("shake", (.2, .45)), ("shrug", (.12, .5)), ("wave", (.3, .55)), ("clap", (.35, .5)), ("laugh", (.3, .45)), ("bow", (.3, .65))): C += [(f"{g} {t}", lambda x, z, g=g, t=t: person(A[names[1 % len(names)]], "idle", (x, 0), z, -35, 1, None, lambda m, p: acts.gesture(p, t, g))) for t in T]
    sheet(C, 8, 1.4, 3.1, px=150)
if mode == "fx":
    import fx
    def one(k, t):
        def f(x, z): e = dict(k=k, t=0, at=(0, 0, .6 if k in ("debris", "sparks", "smoke", "confetti") else 0), power=.45 if k in ("debris", "sparks", "confetti", "ring") else 1.); k in ("rain", "snow", "leaves") and e.update(area=(1.3, 1, 1.9), n=dict(rain=60, snow=40, leaves=10)[k]); q = fx.Fx(); q.draw([e], t); q.o.location = (x, 0, z)
        return f
    sheet([(f"{k} {t}", one(k, t)) for k, T in dict(debris=(.1, .4, 1.3), sparks=(.05, .2, .4), confetti=(.15, .5, 1.6), smoke=(.1, .5, 1.), ring=(.1, .3, .5), magic=(.5, 1.2, 2.), embers=(.5, 1.2, 2.), rain=(1., 1.1, 1.2), snow=(1., 1.5, 2.), leaves=(1., 1.5, 2.)).items() for t in T], 10, 1.5, 2.6, px=130)
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92; sc.render.filepath = out; bpy.ops.render.render(write_still=True)
