"""Small, quick pictures of a film while it is still being written: its places, its people and its scenes, as real geometry from the film's own files.
  blender -b --factory-startup -P studio/blender/peek/peek.py -- <film> <folder for the pictures> <job.json>
Loads the film the way studio/tools/scene_audit.py and a render worker do (its own film.py, no pictures asked), so what is seen is what the film really is. Without shots.py only the places of world.py are shown.
Writes only into <folder>: peek-*.jpg, peek-*.glb and index.json (after every picture, so the website shows them one by one). Nothing is ever written into the film.
job: {pct: size in percent of the film, places: [modes], people: [modes], scenes: [modes], first: [scenes that come first], ask: [scenes with every mode], sets: [places of the storyboard], replay: pictures per place, glb: place or null, seconds: longest time, stop: file that ends it, sig}
modes: solid (shapes only, no light), wire (every edge), material (the real colours in plain even light), light (the light of the film, few samples)
Replay: every object of a place remembers when world.py made it. The pictures show the finished place with only its first objects, then more: the real order, put together again afterwards, never "live"."""
import sys, os, json, math, time, hashlib, builtins, importlib.abc, importlib.util
sys.dont_write_bytecode = True; T0 = time.time(); A = sys.argv[sys.argv.index("--") + 1:]; FILM, OUT, JOB = A[0], os.path.abspath(A[1]), json.load(open(A[2], encoding="utf8")); os.makedirs(OUT, exist_ok=True)
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../..")); FD = f"{ROOT}/src/films/{FILM}"
def readj(p, d=None):
    try: return json.load(open(p, encoding="utf8"))
    except (OSError, ValueError): return d
RJ = readj(f"{FD}/render.json", {}) or {}; WIDE = bool(JOB.get("wide", RJ.get("wide"))); SRC = f"{ROOT}/{JOB['film_py']}" if JOB.get("film_py") else f"{ROOT}/{RJ['blender']}" if RJ.get("blender") else f"{ROOT}/studio/blender/{FILM}/film.py"; CODE = os.path.dirname(SRC); PCT = int(JOB.get("pct", 40))
if WIDE: os.environ["SH_WIDE"] = "1"
real = builtins.open
def guard(p, mode="r", *x, **k):
    if isinstance(p, (str, os.PathLike)) and set(mode) & set("wax+") and os.path.abspath(p).replace("\\", "/").lower().startswith((FD.replace("\\", "/").lower(), CODE.replace("\\", "/").lower())): raise PermissionError(f"peek.py never writes into a film: {p}")
    return real(p, mode, *x, **k)
builtins.open = guard
IX = f"{OUT}/index.json"; old = readj(IX, {}) or {}; I = dict(film=FILM, sig=JOB.get("sig"), at=0, state="loading", why="", wide=WIDE, places=old.get("places", {}), people=old.get("people", {}), scenes=old.get("scenes", {}), pid=os.getpid(), started=time.time() * 1000)
def peak():
    """most memory this program needed so far, in MB"""
    try:
        import ctypes
        from ctypes import wintypes
        class C(ctypes.Structure): _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD), ("peak", ctypes.c_size_t), ("now", ctypes.c_size_t), *[(f"x{i}", ctypes.c_size_t) for i in range(6)]]
        c = C(); c.cb = ctypes.sizeof(C); k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = wintypes.HANDLE; ctypes.windll.psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]; ctypes.windll.psapi.GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(c), c.cb); return round(c.peak / 2 ** 20)
    except Exception: return None
def save():
    I["mem"] = peak(); I["ran"] = round(time.time() - T0, 1); t = f"{IX}.{os.getpid()}.tmp"; json.dump(I, real(t, "w", encoding="utf8"), ensure_ascii=False)
    for _ in range(20):
        try: os.replace(t, IX); return
        except PermissionError: time.sleep(.05)   # somebody reads it at this moment
def finish(state, why="", code=0):
    I["state"] = state; I["why"] = str(why)[-600:]; save(); print("PEEK", state, I["ran"], "s", I["mem"], "MB", why, flush=True); sys.stdout.flush(); os._exit(code)
import bpy, numpy as np
from mathutils import Matrix, Vector
STEPS = {}; ORDER = {}; WORLD = {}
def own(e):
    """did this program itself fail, and not the film? The last line that ran tells"""
    t = e.__traceback__
    while t and t.tb_next: t = t.tb_next
    return bool(t) and os.path.basename(t.tb_frame.f_code.co_filename) == "peek.py" and not isinstance(e, SyntaxError)
def tag(m):
    """right after world.py ran, before the engine welds a place into a few big meshes: every face remembers the number of its object"""
    WORLD["m"] = m; S = getattr(m, "SETS", None)
    if not isinstance(S, dict) or hasattr(sys.modules.get("stick_places"), "MAKERS"): return
    for n, L in S.items():
        L = [o for o in L if hasattr(o, "type")]; STEPS[n] = len(L); ORDER[n] = {o.name: i for i, o in enumerate(L)}
        for i, o in enumerate(L):
            if o.type != "MESH" or not len(o.data.polygons): continue
            if o.data.users > 1: o.data = o.data.copy()
            a = o.data.attributes.get("peek_n") or o.data.attributes.new("peek_n", "INT", "FACE"); a.data.foreach_set("value", np.full(len(o.data.polygons), i, np.int32))
class Watch(importlib.abc.MetaPathFinder):
    def find_spec(s, name, path=None, target=None):
        if name != "world": return None
        sys.meta_path.remove(s); sp = importlib.util.find_spec(name); run = sp and sp.loader.exec_module
        if sp: sp.loader.exec_module = lambda m: (run(m), tag(m))
        return sp
sys.meta_path.insert(0, Watch()); g = {}; TOOL = False; FULL = os.path.exists(f"{CODE}/shots.py"); TXT = real(SRC, encoding="utf8").read() if os.path.exists(SRC) else ""; KIND = "stick" if "STICK_FILM" in TXT else "blocky" if "BLOCKY_FILM" in TXT else "normal"; save()
def parts():
    """while several people write scenes, their part files are newer than shots.py: the film as it would be with them, joined in the memory of studio/tools/parts.py. A part that is only half written is left out"""
    d = f"{CODE}/parts"; S0 = f"{CODE}/shots.py"
    if not FULL or JOB.get("parts") is False or not os.path.isdir(d): return
    L = sorted((p for p in (f"{d}/{x}" for x in os.listdir(d) if x.endswith(".py")) if os.path.getmtime(p) > os.path.getmtime(S0)), key=os.path.getmtime, reverse=True)
    if not L: return
    sp = importlib.util.spec_from_file_location("peek_parts", f"{ROOT}/studio/tools/parts.py"); J = importlib.util.module_from_spec(sp); sp.loader.exec_module(J); base = J.read(S0); good = []; out = None
    for p in L:
        try: q = (os.path.basename(p), J.read(p)); out = J.join(base, [*good, q]); good.append(q)
        except (J.Bad, OSError, ValueError, SyntaxError): pass
    if not good: return
    to = f"{OUT}/shots-with-parts.py"; real(to, "w", encoding="utf8", newline="\n").write(out); I["parts"] = [os.path.splitext(n)[0] for n, _ in good]
    class Find(importlib.abc.MetaPathFinder):
        def find_spec(s, name, path=None, target=None): return importlib.util.spec_from_file_location("shots", to) if name == "shots" else None
    sys.meta_path.insert(0, Find())
parts()
def missing(e): return isinstance(e, ImportError) and getattr(e, "name", "") == "shots"
import traceback
if FULL:
    import tempfile
    tmp = tempfile.mkdtemp(); json.dump(dict(run=tmp, chunks=[], scale=PCT, spp=8, sub=1, sub_spp=8, shutter=.3, quality=84, pool=512, gpu_glare=1), real(f"{tmp}/job.json", "w")); sys.argv = [sys.argv[0], "--", f"{tmp}/job.json", "work"]; g = {"__name__": "__main__", "__file__": SRC, "__builtins__": builtins}; why = None
    try: exec(compile(TXT, SRC, "exec"), g)
    except SystemExit as e: why = e.code or None
    except BaseException as e: traceback.print_exc(); TOOL = own(e); why = "".join(traceback.format_exception_only(type(e), e)).strip()
    finally:
        try: os.remove(f"{tmp}/job.json"); os.rmdir(tmp)
        except OSError: pass
    if why or "setframe" not in g or "SETS" not in g: finish("tool" if TOOL or not why else "failed", why or "The film did not load as expected", 3)
    sc, SETS, CAST, SH, co, cam = (g[k] for k in ("sc", "SETS", "CAST", "SH", "co", "cam"))
else:
    os.environ["STICK_FILM"] = os.environ["BLOCKY_FILM"] = CODE; LIB = f"{ROOT}/studio/blender"; sys.path[:0] = [CODE, *([f"{LIB}/{KIND}"] if KIND != "normal" else []), LIB]
    try:
        from storykit import setup
        sc = setup("C:/Users/gabri/studio-cache", 1000, (1920, 1080) if WIDE else (1080, 1920), "#8fc8f0", pct=PCT, samples=8)
        if KIND == "stick": import stick_places as PL
        import world as WD
        if KIND == "stick": want = [n for n in PL.MAKERS if PL.MAKERS[n].__module__ == "world" or n in JOB.get("sets", ())]; [PL.build(n) for n in want if n not in PL.SETS]; SETS = PL.SETS
        else: SETS = dict(WD.SETS)
    except BaseException as e: finish("waiting" if missing(e) else "tool" if own(e) else "failed", "The places use numbers of the scene file, and that is not written yet." if missing(e) else "".join(traceback.format_exception_only(type(e), e)).strip(), 0 if missing(e) else 3)
    CAST, SH = {}, []; cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_width = cam.sensor_height = 36; cam.sensor_fit = "VERTICAL"; cam.clip_end = 600; cam.clip_start = .05; co.rotation_mode = "QUATERNION"
for n, L in SETS.items():   # Stickman keeps every object on its own, in the order it was built
    if n not in STEPS: STEPS[n] = len(L); ORDER[n] = {o.name: i for i, o in enumerate(L)}
bpy.context.view_layer.update(); I["loaded"] = round(time.time() - T0, 1); I["state"] = "drawing"; I["error"] = ""; save()

# ---- the four ways to look at it. Everything is put back afterwards
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 84; EEVEE = sc.render.engine; E = sc.eevee; E.taa_render_samples = 8; W_, H_ = round(sc.render.resolution_x * PCT / 100), round(sc.render.resolution_y * PCT / 100); VIEW = (sc.view_settings.view_transform, sc.view_settings.look); COMP = sc.render.use_compositing; FIRST = {}
ACTORS = {o.name for r in CAST.values() for o in r.objs}
def airy(o):
    """light cones, glows, dust, soft shadows and other things without a solid surface: they would be grey blocks in front of the picture"""
    if o.type not in ("MESH", "CURVE", "FONT", "SURFACE"): return False
    M = [s.material for s in o.material_slots if s.material]
    if M and all("ink" in m.name.lower() and m.use_backface_culling for m in M): return True   # the outline is a second skin around the body
    if o.name in ACTORS: return False
    if not o.visible_shadow or not o.visible_camera: return True
    return bool(M) and all(getattr(m, "surface_render_method", "") == "BLENDED" for m in M)
AIRY = {}
def thin(o): AIRY.setdefault(o.name, None); AIRY[o.name] = airy(o) if AIRY[o.name] is None else AIRY[o.name]; return AIRY[o.name]
LAMPS = []; EVEN = None; WT = sc.world.node_tree if sc.world else None
def even():
    """plain even light for the colours alone: one soft sun from behind the camera and a grey sky"""
    global EVEN
    if EVEN is None: d = bpy.data.lights.new("peek", "SUN"); d.energy = 2.4; d.angle = .5; EVEN = bpy.data.objects.new("peek", d); sc.collection.objects.link(EVEN); EVEN.rotation_mode = "QUATERNION"; EVEN.hide_render = True
    return EVEN
PLAINW = bpy.data.worlds.new("peekw"); PLAINW.use_nodes = True; PLAINW.node_tree.nodes["Background"].inputs[0].default_value = (.42, .45, .52, 1); PLAINW.node_tree.nodes["Background"].inputs[1].default_value = 1.; PLAINW.color = (.035, .042, .06); WORLD0 = sc.world; mode_ = ["light"]
def plain(m):
    """switches the whole picture to a way of looking. light = as the film itself"""
    mode_[0] = m; sc.render.engine = "BLENDER_WORKBENCH" if m == "solid" else EEVEE; sc.world = WORLD0 if m == "light" else PLAINW; sc.view_settings.view_transform = VIEW[0] if m == "light" else "Standard"; sc.render.use_compositing = COMP and m == "light"
    try: sc.view_settings.look = VIEW[1] if m == "light" else "None"
    except TypeError: pass
    if m == "solid": q = sc.display.shading; q.light = "STUDIO"; q.color_type = "SINGLE"; q.single_color = (.62, .65, .72); q.show_cavity = True; q.cavity_type = "BOTH"; q.show_object_outline = True; q.object_outline_color = (.02, .025, .04); q.show_shadows = True; q.shadow_intensity = .35; sc.display.render_aa = "8"
HID = {}
def hide(o, v): HID.setdefault(o.name, (o, o.hide_render)); o.hide_render = v
def back():
    for o, v in HID.values(): o.hide_render = v
    HID.clear()
def dress(only=None):
    """after the film has set a moment: takes away what this way of looking does not show. only = these objects and nothing else"""
    m = mode_[0]
    if m != "light": sc.view_settings.exposure = 0
    for o in sc.objects:
        if o.type == "LIGHT": m != "light" and o is not EVEN and hide(o, True)
        elif o.type in ("MESH", "CURVE", "FONT", "SURFACE") and ((only is not None and o not in only) or (m in ("solid", "wire") and not o.hide_render and thin(o)) or (not FULL and o.name.startswith("cloud"))): hide(o, True)   # clouds lie on the ground until a scene lifts them
    e = even(); e.hide_render = m != "material"; e.rotation_quaternion = co.rotation_quaternion @ Matrix.Rotation(-.5, 4, "X").to_quaternion() @ Matrix.Rotation(.45, 4, "Y").to_quaternion()
if FULL:   # the engine calls its own setframe for every lane of a split screen: this adds our way of looking to each of them
    set0 = g["setframe"]
    def setframe(f, *a, **k): back(); r = set0(f, *a, **k); r_ = r; mode_[0] != "raw" and dress(ONLY[0]); return r_
    g["setframe"] = setframe
ONLY = [None]
def wire(path, warm=()):
    """every edge of the real meshes through the real camera, drawn with numbers only: needs no graphics card"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V = co.matrix_world.inverted(); k = H_ * cam.lens / 36 if cam.sensor_fit == "VERTICAL" else max(W_, H_) * cam.lens / 36; img = np.zeros((2, H_ * W_), np.float32)
    for o in sc.objects:
        if o.type not in ("MESH", "CURVE", "FONT", "SURFACE") or o.hide_render or not o.visible_get() and o.name not in bpy.context.view_layer.objects: continue
        e = o.evaluated_get(dg)
        try: me = e.to_mesh()
        except RuntimeError: continue
        n, ne = len(me.vertices), len(me.edges)
        if n and ne:
            P = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", P); D = np.empty(ne * 2, np.int32); me.edges.foreach_get("vertices", D); M = np.array(V @ e.matrix_world, np.float32); P = P.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; D = D.reshape(-1, 2); a, b = P[D[:, 0]], P[D[:, 1]]; za, zb = -a[:, 2], -b[:, 2]; q = (za > .05) | (zb > .05); a, b, za, zb = a[q], b[q], za[q], zb[q]
            if len(a):
                t = np.clip((.05 - za) / np.where(np.abs(zb - za) < 1e-9, 1e-9, zb - za), 0, 1); a = np.where((za < .05)[:, None], a + (b - a) * t[:, None], a); t = np.clip((.05 - zb) / np.where(np.abs(za - zb) < 1e-9, 1e-9, za - zb), 0, 1); b = np.where((zb < .05)[:, None], b + (a - b) * t[:, None], b); S = lambda p: np.stack([W_ / 2 + p[:, 0] * k / np.maximum(-p[:, 2], .049), H_ / 2 - p[:, 1] * k / np.maximum(-p[:, 2], .049)], 1); a, b = S(a), S(b)
                q = (np.maximum(a[:, 0], b[:, 0]) >= 0) & (np.minimum(a[:, 0], b[:, 0]) < W_) & (np.maximum(a[:, 1], b[:, 1]) >= 0) & (np.minimum(a[:, 1], b[:, 1]) < H_); a, b = np.clip(a[q], -4000, 6000), np.clip(b[q], -4000, 6000); N = np.ceil(np.abs(b - a).max(1)).astype(int) + 1 if len(a) else np.zeros(0, int); ch = 1 if o.name in warm else 0
                for m in (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 10500):   # lines of about the same length together
                    s = N <= m; A_, B_ = a[s], b[s]; a, b, N = a[~s], b[~s], N[~s]
                    for j in range(0, len(A_), 40000): u = np.linspace(0, 1, m, dtype=np.float32)[None, :, None]; p = (A_[j:j + 40000, None] + (B_[j:j + 40000] - A_[j:j + 40000])[:, None] * u).reshape(-1, 2); x, y = p[:, 0].astype(int), p[:, 1].astype(int); ok = (p[:, 0] >= 0) & (x < W_) & (p[:, 1] >= 0) & (y < H_); img[ch] += np.bincount(y[ok] * W_ + x[ok], minlength=W_ * H_).astype(np.float32) * min(1, 24 / m + .25)
        e.to_mesh_clear()
    v = 1 - np.exp(-.55 * img); rgb = np.array([13, 17, 26], np.float32) + v[0][:, None] * np.array([92, 150, 205], np.float32) + v[1][:, None] * np.array([225, 160, 50], np.float32); put(np.clip(rgb, 0, 255).astype(np.uint8).reshape(H_, W_, 3), path)
def put(rgb, path):
    import OpenImageIO as oiio
    o = oiio.ImageOutput.create("x.jpg"); h, w = rgb.shape[:2]; s = oiio.ImageSpec(w, h, 3, "uint8"); s.attribute("CompressionQuality", 84); o.open(path, s); o.write_image(np.ascontiguousarray(rgb)); o.close()
COST = {}
def shoot(m, name, scene=None, f=None, warm=()):
    """one picture. With a scene the film sets the moment itself, without one the camera already stands"""
    t = time.time(); file = f"{name}.jpg"; to = f"{OUT}/{file}"; part = f"{OUT}/.{file}.{os.getpid()}.jpg"; plain(m)
    if scene is not None and scene["key"] in g.get("VIEWS", {}) and m != "wire": g["save"](g["picture"](scene, f, to), part)
    else:
        if scene is not None: g["setframe"](f)
        else: dress(ONLY[0])
        if m == "wire": wire(part, warm)
        else: sc.render.filepath = part; bpy.ops.render.render(write_still=True)
    back(); os.replace(part, to); d = time.time() - t; c = COST.setdefault(m, [0, 0.]); c[0] += 1; c[1] += d; I["cost"] = {k: dict(n=n, s=round(x / n, 2)) for k, (n, x) in COST.items()}; I["at"] = round(time.time() * 1000); print("PICTURE", file, f"{d:.2f}s", flush=True); return dict(file=file, at=I["at"])
def enough():
    if JOB.get("stop") and os.path.exists(JOB["stop"]): finish("stopped", "stopped for something more important")
    if time.time() - T0 > JOB.get("seconds", 240): finish("more", "the rest comes in the next round")
safe = lambda n: "".join(c if c.isalnum() or c in "-_" else "_" for c in str(n))[:40]; H = lambda *x: hashlib.sha1(json.dumps(x, default=str).encode()).hexdigest()[:10]
def drop(d):
    """pictures of an older version that nobody names any more"""
    for p in (d or {}).values():
        if isinstance(p, dict) and p.get("file"):
            try: os.remove(f"{OUT}/{p['file']}")
            except OSError: pass
def aim(pos, tg, lens): pos, tg = Vector(pos), Vector(tg); co.location = pos; co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y"); cam.lens = lens; cam.dof.use_dof = False; cam.shift_x = cam.shift_y = 0; bpy.context.view_layer.update(); return pos, tg
AT = (-1.4, -6.2, 1.8), (.15, 1.2, 1.25), 30
def widest(n):
    """the scene that shows most of this place, or None"""
    L = [(s, g["campose"](s, (s["f0"] + s["f1"]) // 2)) for s in SH if s["set"] == n and s["key"] not in g.get("VIEWS", {})]; L = [((q[1] - q[0]).length * 36 / max(q[2], 1), s) for s, q in L]; return max(L, key=lambda x: x[0], default=(0, None))
def stand(n):
    """camera and light for a place alone. Gives the frame when a scene of the film was used"""
    w, s = widest(n) if FULL else (0, None); f = s and (s["f0"] + s["f1"]) // 2
    if s: g["setframe"](f); back()
    if w < 3.6:
        aim(*AT); q = box(SETS[n]) if not s else None
        if q and (q[0].y > 14 or q[1].y < -5 or q[0].z > 3.2 or q[0].x > 4 or q[1].x < -4): m, r = (q[0] + q[1]) / 2, max((q[1] - q[0]).x, (q[1] - q[0]).z, 1.); aim(m + Vector((-.25, -1.5, .3)) * r, m, 30)   # not where a place usually stands: go and look at it
    else: cam.dof.use_dof = False
    return s
def place(n):
    L = [o for o in SETS[n] if o.name in bpy.data.objects]; I["now"] = dict(kind="place", k=n); fp = H(JOB.get("sig_world") or JOB.get("sig"), PCT, WIDE); q = I["places"].get(n) or {}
    if q.get("fp") != fp: drop(q.get("pics")); [drop(dict(a=p)) for p in q.get("built", [])]; q = I["places"][n] = dict(fp=fp, objects=STEPS.get(n, 0), pics={}, built=[])
    ONLY[0] = set(L); s = None; nm = f"peek-place-{safe(n)}-{fp[:6]}"
    for m in JOB.get("places", ["solid"]):
        if m in q["pics"] or (m == "light" and not FULL): continue
        enough(); plain(m); s = s or stand(n); q["pics"][m] = shoot(m, f"{nm}-{m}"); save()
    k = int(JOB.get("replay", 0)); N = STEPS.get(n, 0)
    if k and N >= 6 and not q["built"] and not q.get("one"):
        enough(); s or stand(n); cuts = sorted({max(1, round(N * j / k)) for j in range(1, k)}); mods = []; T = tree()
        for o in L:
            if o.type == "MESH" and o.data.attributes.get("peek_n"): d = o.modifiers.new("peek", "NODES"); d.node_group = T; mods.append((o, d))
        num = T.nodes["peek_cut"]; before = None
        for c in cuts:
            enough(); num.integer = c
            for o, d in mods: o.update_tag()
            ONLY[0] = {o for o, _ in mods} | {o for o in L if ORDER[n].get(o.name, 1e9) < c and not (o.type == "MESH" and o.data.attributes.get("peek_n"))} if mods else {o for o in L if ORDER[n].get(o.name, 1e9) < c}; bpy.context.view_layer.update(); p = shoot("solid", f"{nm}-b{len(q['built'])}"); x = pixels(p["file"]); drop(dict(a=p)) if x.std() < 2 or (before is not None and np.abs(x - before).mean() < .25) else (q["built"].append(dict(p, n=c, of=N)), save()); before = x if x.std() >= 2 else before
        [o.modifiers.remove(d) for o, d in mods]
        if len(q["built"]) < 2: drop({str(i): p for i, p in enumerate(q["built"])}); q["built"] = []; q["one"] = True   # built in one go: there is nothing to replay
        elif q["pics"].get("solid"): q["built"].append(dict(q["pics"]["solid"], n=N, of=N, whole=True))
        save()
    ONLY[0] = None
def pixels(file):
    """a picture as numbers, to see whether anything is on it and whether it changed"""
    import OpenImageIO as oiio
    i = oiio.ImageInput.open(f"{OUT}/{file}"); a = np.asarray(i.read_image("float"), np.float32) * 255; i.close(); return a
def box(L):
    """where these things really are now: smallest and largest corner, without the outermost points"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); P = []
    for o in L:
        if o.type != "MESH" or o.hide_render or thin(o): continue
        e = o.evaluated_get(dg); me = e.to_mesh(); n = len(me.vertices)
        if n: v = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", v); M = np.array(e.matrix_world, np.float32); P.append((v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3])[::max(1, n // 4000)])
        e.to_mesh_clear()
    if not P: return None
    P = np.concatenate(P); return Vector(np.percentile(P, .5, 0).tolist()), Vector(np.percentile(P, 99.5, 0).tolist())
def tree():
    """takes away every face whose object was made later than the number"""
    t = bpy.data.node_groups.get("peek_tree")
    if t: return t
    t = bpy.data.node_groups.new("peek_tree", "GeometryNodeTree"); t.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry"); t.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry"); N, l = t.nodes, t.links; i, o, a, c, d, v = [N.new(k) for k in ("NodeGroupInput", "NodeGroupOutput", "GeometryNodeInputNamedAttribute", "FunctionNodeCompare", "GeometryNodeDeleteGeometry", "FunctionNodeInputInt")]
    a.data_type = "INT"; a.inputs[0].default_value = "peek_n"; c.data_type = "INT"; c.operation = "GREATER_EQUAL"; d.domain = "FACE"; v.name = "peek_cut"; I_ = [q for q in c.inputs if q.type == "INT" and q.enabled]; l.new(next(q for q in a.outputs if q.enabled and q.type == "INT"), I_[0]); l.new(v.outputs[0], I_[1]); l.new(i.outputs[0], d.inputs[0]); l.new(c.outputs[0], d.inputs["Selection"]); l.new(d.outputs[0], o.inputs[0]); return t
def person(n):
    s = None
    for q in [q for q in SH if n in q["act"] and q["key"] not in g.get("VIEWS", {})][:8]:   # the first scene in which the body is really there (it can be hidden, or broken into pieces)
        mode_[0] = "raw"; g["setframe"]((q["f0"] + q["f1"]) // 2); b = box(CAST[n].objs)
        if b and max(b[1] - b[0]) > .3: s = q; break
    if not s: return
    I["now"] = dict(kind="person", k=n); fp = H(JOB.get("sig"), PCT, WIDE); q = I["people"].get(n) or {}
    if q.get("fp") != fp: drop(q.get("pics")); q = I["people"][n] = dict(fp=fp, pics={})
    for m in JOB.get("people", ["material"]):
        if m in q["pics"]: continue
        enough(); f = (s["f0"] + s["f1"]) // 2; ONLY[0] = None; plain(m); g["setframe"](f); back(); c = CAST[n]; r = c.root; k = max(.3, r.to_scale().x); foot = r.translation.copy(); fw = r.to_3x3() @ Vector((1, 0, 0)); fw = Matrix.Rotation(-.55, 3, "Z") @ Vector((fw.x, fw.y, 0)).normalized(); mid = Vector((foot.x, foot.y, foot.z + 1.0 * k)); d = (3.3 if not WIDE else 3.0) * k * 36 / 30
        pos, tg = aim(mid + fw * d + Vector((0, 0, .25 * k)), mid, 30); c.set(f - s["f0"], pos, tg); b = box(c.objs)
        if b: mid = (b[0] + b[1]) / 2; z = b[1] - b[0]; r = max(z.z * .5, Vector((z.x, z.y)).length * .5 * (1.35 if not WIDE else .56), .25 * k); pos, tg = aim(mid + (fw * 1. + Vector((0, 0, .08))) * r * 2.25 * 36 / 30, mid, 30); c.set(f - s["f0"], pos, tg)
        bpy.context.view_layer.update(); ONLY[0] = {o for o in c.objs}; q["pics"][m] = shoot(m, f"peek-person-{safe(n)}-{fp[:6]}-{m}", warm={o.name for o in c.objs}); save()
    ONLY[0] = None
def scene(s, modes):
    k = s["key"]; I["now"] = dict(kind="scene", k=k)
    try: fp = H(g["fingerprint"](s), PCT, WIDE)
    except Exception: fp = H(JOB.get("sig"), k, PCT, WIDE)
    q = I["scenes"].get(k) or {}
    if q.get("fp") != fp:   # one version back stays, for before and after
        drop(q.get("was")); q = I["scenes"][k] = dict(fp=fp, pics={}, was=q.get("pics") or {}, set=s["set"], people=list(s["act"]))
    for m in modes:
        if m in q["pics"]: continue
        enough(); f = s["f0"] + round((s["f1"] - s["f0"]) * .5); cam.dof.use_dof = True; ONLY[0] = None; q["pics"][m] = shoot(m, f"peek-scene-{safe(k)}-{fp[:6]}-{m}", s, f, warm=ACTORS); save()
def glb(n):
    """a place as a small 3D file for the browser: its shapes with one plain colour for every material"""
    to = f"{OUT}/peek-room-{safe(n)}.glb"; I["now"] = dict(kind="room", k=n); L = [o for o in SETS[n] if o.type == "MESH" and not thin(o) and len(o.data.polygons)]; ONLY[0] = None
    if FULL: q = widest(n)[1]; q and (g["setframe"](q["f0"]), back())
    def colour(m):
        if not m: return (.5, .5, .55)
        for q in (m.node_tree.nodes if m.node_tree else ()):
            if q.type == "BSDF_PRINCIPLED" and not q.inputs["Base Color"].is_linked: return tuple(q.inputs["Base Color"].default_value)[:3]
            if q.type == "VALTORGB": return tuple(q.color_ramp.elements[-1].color)[:3]
            if q.type in ("EMISSION", "RGB"): v = q.inputs[0].default_value if q.type == "EMISSION" and not q.inputs[0].is_linked else q.outputs[0].default_value if q.type == "RGB" else None; v and tuple(v)[:3]
        return tuple(m.diffuse_color)[:3]
    total = sum(len(o.data.polygons) for o in L); ratio = min(1, JOB.get("faces", 160000) / max(1, total)); mats = {}; tmp = []; bpy.ops.object.select_all(action="DESELECT")
    dg = bpy.context.evaluated_depsgraph_get()
    for o in L:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); c = bpy.data.objects.new("peek_" + o.name, me); c.matrix_world = o.matrix_world; sc.collection.objects.link(c); tmp.append(c); att = me.color_attributes.active_color
        for i, m in enumerate(me.materials): nm = m.name if m else "-"; x = mats.get(nm) or bpy.data.materials.new("p_" + nm); mats[nm] = x; x.use_nodes = True; b = x.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*((1, 1, 1) if att else colour(m)), 1); b.inputs["Roughness"].default_value = .85; me.materials[i] = x
        if ratio < .98 and len(me.polygons) > 400: d = c.modifiers.new("few", "DECIMATE"); d.ratio = ratio
        c.select_set(True)
    bpy.ops.export_scene.gltf(filepath=to + ".part.glb", export_format="GLB", use_selection=True, export_apply=True, export_image_format="NONE", export_animations=False, export_cameras=False, export_lights=False, export_vertex_color="ACTIVE", export_all_vertex_colors=False); os.replace(to + ".part.glb", to); [bpy.data.objects.remove(c) for c in tmp]
    p, t = (co.location, Vector(AT[1])); I["places"].setdefault(n, dict(fp="", pics={}, built=[], objects=STEPS.get(n, 0)))["room"] = dict(file=os.path.basename(to), at=round(time.time() * 1000), kb=round(os.path.getsize(to) / 1024), faces=round(total * ratio), sig=JOB.get("sig_world")); I["at"] = round(time.time() * 1000); print("ROOM", n, os.path.getsize(to) // 1024, "KB", total, "faces", flush=True); save()

def each(do, L, *a):
    """one after another. One that cannot be drawn is written down and does not end the round"""
    for n in L:
        try: do(n, *a)
        except Exception as e: traceback.print_exc(); back(); ONLY[0] = None; I.setdefault("skipped", {})[f"{do.__name__} {n['key'] if isinstance(n, dict) else n}"] = str(e)[-160:]; save()
try:
    ALL = ["solid", "material", "wire", "light"]; USED = [n for n in dict.fromkeys([*(s["set"] for s in SH), *JOB.get("sets", ()), *(() if FULL else SETS)]) if n in SETS]; BY = {s["key"]: s for s in SH}; F = [k for k in JOB.get("first", ()) if k in BY]
    if JOB.get("glb") in SETS: glb(JOB["glb"])
    each(scene, [BY[k] for k in JOB.get("ask", ()) if k in BY], ALL)
    if JOB.get("only"): finish("done")
    keep = JOB.get("replay", 0); JOB["replay"] = 0; modes = JOB.get("places", ["solid"]); JOB["places"] = modes[:1]; each(place, USED)   # one picture of every place first, the rest later
    each(person, CAST); S1 = JOB.get("scenes", ["solid"]); O = [*F, *[k for k in BY if k not in F]]
    each(scene, [BY[k] for k in O], S1[:1])
    JOB["replay"], JOB["places"] = keep, modes; each(place, USED)
    each(scene, [BY[k] for k in O], S1)
    if I.get("skipped") and not I.get("cost"): finish("tool", next(iter(I["skipped"].values())), 3)
    if FULL: [(drop(I["scenes"][k].get("pics")), drop(I["scenes"][k].get("was")), I["scenes"].pop(k)) for k in list(I["scenes"]) if k not in BY]
    [(drop(I["places"][n].get("pics")), I["places"].pop(n)) for n in list(I["places"]) if n not in USED]; I.pop("now", None); finish("done")
except SystemExit: raise
except BaseException as e: traceback.print_exc(); finish("tool", "".join(traceback.format_exception_only(type(e), e)).strip(), 3)
