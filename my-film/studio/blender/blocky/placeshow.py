"""Test pictures of the block worlds:   blender -b --factory-startup -P placeshow.py -- <out folder> [place ...|all] [tall|wide|both] [look=night] [pct=100] [crowd=cheer] [part=chair:1] [cam=x,y,z,tx,ty,tz,lens] [nopeople]
     body=toon   the old body (without it: classic, with the sky picture, the exposure and the lights of the engine)      hdr=name   try another sky picture      set=gold   the same as look=gold
     seat=0      somebody sits on SEATS[place][0], seen from the side; pose=sittype, k=.78 for a child      ride=car   a car with everybody it carries, in place of the two people"""
import sys, os, math, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..")]
import bpy, storykit, motion, cinema, toonrig, lib as L; from storykit import *; import people as B, places as P, acts, stage
from mathutils import Matrix, Vector
A = sys.argv[sys.argv.index("--") + 1:]; OUT = A[0]; KV = dict(a.split("=", 1) for a in A[1:] if "=" in a); W = [a for a in A[1:] if "=" not in a and a not in ("tall", "wide", "both", "all", "nopeople")]; FM = ["wide"] if "wide" in A else ["tall"] if "tall" in A else ["tall", "wide"]
SHOW = dict(street=("morning", 1.6), city=("dusk", 1.6), school=("day", 1.6), playground=("golden", 1.6), forest=("morning", 1.5), mountain=("day", 1.6), island=("day", 1.6), castle=("dusk", 1.7), arena=("night", 1.8), classroom=("indoor_day", 1.7), hallway=("indoor_day", 1.6), bedroom=("indoor_evening", 1.6), kitchen=("indoor_day", 1.6), living=("indoor_evening", 1.6), hospital=("indoor_day", 1.6), lab=("lab", 1.7), underground=("cave", 1.6), darkroom=("dark", 1.7))
KV.get("body", "classic") == "classic" and SHOW.update({k: (n, SHOW[k][1]) for k, n in dict(street="gold", playground="gold", classroom="room_day", hallway="room_day", kitchen="room_day", hospital="room_day", bedroom="room_evening", living="room_evening").items()}); W = W or list(SHOW); t00 = time.time(); os.makedirs(OUT, exist_ok=True)
CLS = KV.get("body", "classic") == "classic"; P.BODYIS[0] = "classic" if CLS else "toon"; acts.add(PO)
if CLS: import classic as CL; CL.redo(PO)
PEOPLE = [("a", dict(skin="#e8b48c", hair="swoop", hairc="#5a3420", top="#ff8a3c", trim="#fff3dc", wear=["hoodie"], pants="#39405e", shoe="#f2f0ea", eyes="#3f7a4a"), -.62, "talk", "happy"), ("b", dict(skin="#8a5634", hair="puffs" if 0 else "buns", hairc="#2a1f22", top="#3fc0b0", trim="#ffd84a", wear=["stripe", "skirt"], pants="#5a3f7a", shoe="#ffffff", eyes="#5a3a20"), .62, "stand", "worried")]
RM = "nopeople" in A
for w in W:
    sc = toonrig.setup(OUT, 10, (1080, 1920), "#8fc8f0", pct=50, samples=int(KV.get("spp", 32))); [d.clear() for d in (P.SETS, P.AIR, P.MOVING, P.LAMPS, P.PARTS, P.SWAY, P.DRIFT, P.CROWD, P.AUTO, P.THINGS, P.WHEELS, P.BACK, P.SEATS, P.EMPTY, P.RIDES)]; P.FRONT.clear(); B._M.clear(); P._T.clear(); P._C.clear(); P._seen.clear(); [bpy.data.node_groups.remove(g) for g in list(bpy.data.node_groups) if g.name.startswith("BK_")]
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type in ("LIGHT", "MESH", "CAMERA")]
    L.add_glare(threshold=1.1, size=.62, strength=.30); sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; E = sc.eevee; E.shadow_pool_size = "1024"; E.use_raytracing = True; E.use_fast_gi = True; E.fast_gi_method = "GLOBAL_ILLUMINATION"; E.fast_gi_distance = 3.; hasattr(cinema, "grade") and cinema.grade("#8a90c8", "#fff0dc", 1.0, 1.04)
    t0 = time.time(); xt = {k: True for k in ("turned", "reverse") if k in KV}; LOOK = KV.get("look", SHOW[w][0]); dk = P.ALL[LOOK]["night"] > .5; getattr(P, w)(w, **xt, **(dict(sun=False) if dk and w in ("classroom", "bedroom", "kitchen", "living", "hospital") else dict(night=True) if dk and w == "forest" else {})); tb = time.time() - t0; look = LOOK; a = dict(P.ALL[look]); a.update(hdr=KV["hdr"]) if "hdr" in KV else None; SP = stage.spec(a); T = 1.3
    wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; n, l = wd.node_tree.nodes, wd.node_tree.links; n.clear(); o = n.new("ShaderNodeOutputWorld"); bg = n.new("ShaderNodeBackground"); r = n.new("ShaderNodeValToRGB"); g = n.new("ShaderNodeTexCoord"); x = n.new("ShaderNodeSeparateXYZ"); m = n.new("ShaderNodeMapRange"); m.inputs[1].default_value = -.02; m.inputs[2].default_value = .55; l.new(g.outputs["Generated"], x.inputs[0]); l.new(x.outputs[2], m.inputs[0]); l.new(m.outputs[0], r.inputs[0]); r.color_ramp.elements[0].color = (*lin(a["low"]), 1); r.color_ramp.elements[1].color = (*lin(a["high"]), 1); l.new(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = a["sky"]; l.new(bg.outputs[0], o.inputs[0])
    def lt(k, loc, e, c, **q): d = bpy.data.lights.new("l", k); d.energy = e; d.color = lin(c); [setattr(d, i, v) for i, v in q.items()]; o = bpy.data.objects.new("l", d); sc.collection.objects.link(o); o.location = loc; return o
    sun = lt("SUN", (0, 0, 9), a["sun"], a["suncol"], angle=.03); sun.rotation_mode = "QUATERNION"; sun.rotation_quaternion = Vector(a["dir"]).to_track_quat("-Z", "Y"); key = lt("AREA", (-.4, -2.6, 3.8), a["key"], a["keycol"], size=3.); key.rotation_mode = "QUATERNION"; key.rotation_quaternion = (Vector((0, 0, 1.2)) - key.location).to_track_quat("-Z", "Y"); rim = lt("AREA", (-1.9, 2.6, 3.35), a["rimk"] * 2, a["rim"], size=1.2); rim.data.use_shadow = False; sun.data.specular_factor, key.data.specular_factor, rim.data.specular_factor = .5, .3, .12; rim.rotation_mode = "QUATERNION"; rim.rotation_quaternion = (Vector((0, 0, 1.3)) - rim.location).to_track_quat("-Z", "Y")
    s = dict(set=w, crowd=KV.get("crowd", "cheer" if w == "arena" else "idle"), parts={}, lamps={}); [s["parts"].update({q.split(":")[0]: float(q.split(":")[1])}) for q in KV.get("part", "").split(",") if q]; [s["lamps"].update({q.split(":")[0]: float(q.split(":")[1])}) for q in KV.get("lamps", "").split(",") if q]; tr = 1.
    co = bpy.data.collections.new("rimme"); ch = []; tgt = Vector((0, 0, 1.45)); ST = P.SEATS.get(w, [])
    if CLS:
        stage.Sky(wd, bg).use(a.get("hdr"), a["dir"]); sc.view_settings.exposure = SP[0]; rim.data.energy = 0; GL = next((q for q in sc.compositing_node_group.nodes if q.type == "GLARE"), None) if getattr(sc, "compositing_node_group", None) else None
        if GL: GL.inputs["Strength"].default_value = SP[1]
        def one(i, x, y, z, deg, pose, feel, k):
            nm, lk = PEOPLE[i % 2][:2]; p = dict(PO[pose]); p.update(mw=1., teeth=1., round=0., lid=0.); p.update(B.FEEL[feel]); p["el"] = [motion.EL[pose]] * 2 if pose in motion.EL else [motion.elbow(h) for h in p["hands"]]; p["hp"] = acts.HANDS.get(pose, ("relax", "relax")); CL.feet_wide(p); CL.body_pose(p); p["face"] = feel; p["vis"] = None; c = CL.ClassicBlock(f"{nm}{i}", lk, 3 + i); c.prep([(Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(deg), 4, "Z") @ Matrix.Scale(k * CL.SCALE, 4), p)] * 3); c.blink = []; c.deg = deg; ch.append(c)
        K = float(KV.get("k", .78 if w == "classroom" else 1.))
        if "ride" in KV:
            v = P.thing("ride", KV["ride"]); v.matrix_world = Matrix.Rotation(math.radians(float(KV.get("deg", 0))), 4, "Z"); P.wheels("ride", 0.)
            for i, (x, y, z) in enumerate(P.RIDES[KV["ride"]]): q = v.matrix_world @ Vector((x, y, z)); one(i, *q, float(KV.get("deg", 0)), KV.get("pose", "sittype" if i == 0 else "situp"), "happy", 1.)
        elif "seat" in KV: x, y, d_ = ST[int(KV["seat"])]; one(0, x, y, 0, d_, KV.get("pose", "situp"), "happy", K)
        elif not RM: one(0, -.92, 0, 0, -68, "talk" if "talk" in PO else "idle", "happy", 1.); one(1, .92, -.1, 0, -112, "idle", "worried", .78)
        NOP = bpy.data.collections.new("no_people"); [NOP.objects.link(o) for c in ch for o in c.objs]
        if ch:
            key.light_linking.receiver_collection = NOP
            for q in NOP.collection_objects: q.light_linking.link_state = "EXCLUDE"
        STARS = stage.Stars({c.nm: c for c in ch})
    elif not RM:
        for nm, lk, px, ps, fe in PEOPLE:
            motion.relax(PO); ps = ps if ps in PO else next(iter(PO)); p = dict(PO[ps]); p.update(B.FEEL.get(fe, {})); c = B.Block(nm, lk, 3); p["el"] = [motion.elbow(h) for h in p["hands"]]; f = [(Matrix.Translation((px, 0, 0)) @ Matrix.Rotation(math.radians(-90 + (18 if px < 0 else -18)), 4, "Z") @ Matrix.Scale(.95, 4), p)] * 3; c.prep(f); c.blink = []; ch.append(c); [co.objects.link(o) for o in c.objs if o.name not in co.objects]
        rim.light_linking.receiver_collection = co
    else: rim.data.energy = 0
    if w == "classroom" and "seat" not in KV: b = P.thing("box", "ballotbox"); b.matrix_world = Matrix.Translation((-2.35, 6.2, .815)) @ Matrix.Rotation(0, 4, "Z")
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.rotation_mode = "QUATERNION"; cam.data.clip_end = 300
    P.fog(lin(a["fog"][0]), *a["fog"][1:]); kv = lambda v, t: float(v); P.live(s, tr, T, kv, a["night"]); P.move(s, tr, T, a["night"], {}, kv)
    for fm in FM:
        sc.render.resolution_x, sc.render.resolution_y = (1080, 1920) if fm == "tall" else (1920, 1080); sc.render.resolution_percentage = int(KV.get("pct", 50))
        if "cam" in KV: v = [float(q) for q in KV["cam"].split(",")]; cam.location, at, cam.data.lens = v[:3], Vector(v[3:6]), v[6]
        else: cam.location = (.35, -6.0, 1.55) if fm == "tall" else (.5, -5.6, 1.5); at = Vector((0, 0, SHOW[w][1] if fm == "tall" else 1.35)); cam.data.lens = 34 if fm == "tall" else 30
        if CLS and "seat" in KV and "cam" not in KV: x, y, d_ = ST[int(KV["seat"])]; f_ = Vector((math.cos(math.radians(d_)), math.sin(math.radians(d_)), 0)); s_ = Vector((-f_.y, f_.x, 0)); s_ = s_ if s_.y < -.01 or (abs(s_.y) <= .01 and x * s_.x < 0) else -s_; at = Vector((x, y, .85)) + f_ * .25; cam.location = at + s_ * 3.4 + f_ * .9 + Vector((0, 0, .35)); cam.data.lens = 36
        cam.rotation_quaternion = (at - cam.location).to_track_quat("-Z", "Y"); [c.set(1, cam.location.copy(), cam.location.copy() if CLS else Vector((0, -6, 1.5))) for c in ch]; [STARS.aim(c.nm, c, 0, cam.location, math.radians(c.deg), SP, a["dir"]) for c in (ch if CLS else ())]; t1 = time.time(); sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 88; sc.render.filepath = os.path.join(OUT, f"{w}{KV.get('tag', '')}_{fm}.jpg"); bpy.ops.render.render(write_still=True); print(f"PLACE {w} {look} {fm} built {tb:.1f}s drawn {time.time() - t1:.1f}s triangles {sum(len(o.data.loops) for o in bpy.data.objects if o.type == 'MESH') // 1000}k", flush=True)
