"""Takes a film of the Roblox Style out of Blender so that Roblox Studio can play it: props, people, hair, faces and every movement. Draws nothing, changes nothing in the film.
  blender -b --factory-startup -P studio/roblox/export.py -- <film> <out.bin> [shot,shot]
The PLACE is not exported: it is built in Roblox Studio (studio/roblox/places/*.luau). Blender axes x right, y away, z up (metres) -> Roblox x, z up, -y (studs). STUD studs = 1 metre, so that a person of size 1 is as tall as a normal Roblox person.
File: 4 bytes length of the JSON, JSON, binary part. The JSON says where every piece of the binary part begins."""
import sys, os, json, math, struct, tempfile
import numpy as np
A = sys.argv[sys.argv.index("--") + 1:]; FILM, OUT = A[0], A[1]; ONLY = A[2].split(",") if len(A) > 2 else None; FPS = 60
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")); src = f"{ROOT}/studio/blender/{FILM}/film.py"; tmp = tempfile.mkdtemp()
json.dump(dict(run=tmp, chunks=[], scale=25, spp=1, sub=1, sub_spp=1, shutter=.3, quality=80, pool=512, gpu_glare=1), open(f"{tmp}/job.json", "w")); sys.argv = [sys.argv[0], "--", f"{tmp}/job.json", "work"]; g = {"__name__": "__main__", "__file__": src}
try: exec(compile(open(src, encoding="utf8").read(), src, "exec"), g)
except SystemExit as e:
    if e.code: raise
import bpy
from mathutils import Matrix, Vector
SH, CAST, setframe, campose, CL, THINGS, TK, PUFF, WD = (g[k] for k in ("SH", "CAST", "setframe", "campose", "CL", "THINGS", "TK", "PUFF", "WD")); import more, places
U = CL.U; STUD = 1 / (U * CL.SCALE); X = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1))); Xi = X.inverted()
BLOB = []; at = [0]
def put(a): b = a.tobytes(); BLOB.append(b); o = at[0]; at[0] += len(b); return [o, len(b)]
srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
MESH, NODES, NAMES, IMG = [], [], {}, []
def mesh(P, N, C, T, UV=None):
    """points in Blender metres (already in the space of the node) -> one mesh in studs around its own middle"""
    P = np.asarray(P, float) @ np.array(X.to_3x3()).T * STUD; N = np.asarray(N, float) @ np.array(X.to_3x3()).T; N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); lo, hi = P.min(0), P.max(0); m = (lo + hi) / 2; C = np.clip(np.asarray(C, float), 0, 1)
    T = np.asarray(T); use = np.unique(T); re = np.zeros(len(P), int); re[use] = np.arange(len(use)); T = re[T]; P, N, C = P[use], N[use], C[use]; UV = None if UV is None else np.asarray(UV)[use]; lo, hi = P.min(0), P.max(0); m = (lo + hi) / 2
    key = np.concatenate([np.round(P, 4), np.round(N, 3), np.round(C, 3)] + ([np.round(UV, 5)] if UV is not None else []), 1); _, i, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); T = inv.ravel()[np.asarray(T)]; T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    MESH.append(dict(nv=len(i), nt=len(T), at=[round(float(v), 5) for v in m], size=[round(float(max(v, .002)), 5) for v in hi - lo], p=put((P[i] - m).astype("<f4")), n=put(N[i].astype("<f4")), c=put((C[i] * 255 + .5).astype("u1")), t=put(T.astype("<u4")), **(dict(uv=put(UV[i].astype("<f4"))) if UV is not None else {}))); return len(MESH) - 1
MATS = dict(stone="Slate", wood="Wood", woody="Wood", woodz="Wood", metalb="Metal", metal="Metal", cloth="SmoothPlastic", leaf="Grass", grass="Grass", lampg="Neon", glow="Neon", sand="Sand", snow="Snow", bark="Wood")
def of_objects(L, inv):
    """mesh objects -> [[mesh number, material]], one for every material"""
    G = {}
    for o in L:
        if o.type != "MESH" or not len(o.data.polygons): continue
        me = o.data; me.calc_loop_triangles(); M = inv @ rel(o); R = np.array(M.to_3x3().inverted_safe().transposed()); n = len(me.loops); vi = np.empty(n, int); me.loops.foreach_get("vertex_index", vi); co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3) @ np.array(M.to_3x3()).T + np.array(M.translation); nn = np.empty(n * 3, np.float32); me.corner_normals.foreach_get("vector", nn); nn = nn.reshape(-1, 3) @ R.T
        a = me.color_attributes.get("Col"); cc = np.ones((n, 3)) * .8
        if a: q = np.empty(len(a.data) * 4, np.float32); a.data.foreach_get("color", q); q = q.reshape(-1, 4)[:, :3]; cc = q[vi] if a.domain == "POINT" else q
        nt = len(me.loop_triangles); T = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get("loops", T); T = T.reshape(-1, 3); mi = np.empty(nt, np.int32); me.loop_triangles.foreach_get("material_index", mi)
        q = co[vi]; fl = np.einsum("ij,ij->i", np.cross(q[T[:, 1]] - q[T[:, 0]], q[T[:, 2]] - q[T[:, 0]]), nn[T].mean(1)) < 0; T[fl] = T[fl][:, ::-1]   # Roblox draws only the side that looks outwards (drawn faces have mixed sides)
        for k in set(mi.tolist()):
            nm = me.materials[k].name if k < len(me.materials) and me.materials[k] else ""; kind = nm.split("_")[-1].split(".")[0].split(":")[-1]; G.setdefault(MATS.get(kind, "SmoothPlastic"), []).append((co[vi], nn, srgb(cc), T[mi == k]))
    out = []
    for kind, q in G.items():
        off = 0; T = []
        for p in q: T.append(p[3] + off); off += len(p[0])
        T = np.concatenate(T); A = [np.concatenate([p[u] for p in q]) for u in range(3)]; out += [[mesh(*A, T[u:u + 15000]), kind] for u in range(0, len(T), 15000)]   # Roblox: at most 20000 triangles a mesh
    return out
rel = None   # where a part sits in its thing: set by of_things
def node(name, parts, img=None):
    if name not in NAMES: NAMES[name] = len(NODES); NODES.append(dict(name=name, parts=parts, **({"img": img} if img is not None else {})))
    return NAMES[name]
# ------------------------------------------------------------------ things
def thing(k):
    if "thing:" + k in NAMES: return NAMES["thing:" + k]
    root = THINGS[k]; L = []
    for o in TK[k]: L.append(o)
    keep = root.matrix_world.copy(); root.matrix_world = Matrix(); q = of_things(L, root); root.matrix_world = keep; return node("thing:" + k, q)
def of_things(L, root):
    global rel; old = rel
    def rel(o): return Matrix() if o is root else (rel(o.parent) if o.parent else Matrix()) @ o.matrix_parent_inverse @ o.matrix_basis
    globals()["rel"] = rel
    try: return of_objects(L, Matrix())
    finally: globals()["rel"] = old
# ------------------------------------------------------------------ people: our own boxes with the seams of an R15 body
SEG = {"Uppertorso": ("Torso", 2.40, 4.), "Lowertorso": ("Torso", 2., 2.44)}
for s in "LR": SEG.update({f"Upperarm.{s}": (f"Arm.{s}", 3.0, 4.), f"Lowerarm.{s}": (f"Arm.{s}", 2.20, 3.03), f"Hand.{s}": (f"Arm.{s}", 2., 2.23), f"Upperleg.{s}": (f"Leg.{s}", 1., 2.), f"Lowerleg.{s}": (f"Leg.{s}", .20, 1.03), f"Foot.{s}": (f"Leg.{s}", 0., .23)})
def segment(b):
    """one stiff piece of the body: points around its joint, normals, triangles and the place in the painted picture"""
    pt, z0, z1 = SEG[b]; q = CL.PARTS[pt]; H = [v * U / 2 for v in q["size"]]; zc = q["at"][2]; h = [H[0], H[1], (z1 - z0) / 2 * U]; mid = (z0 + z1) / 2; P, N, F, K = CL.cbox(h, .055 * U, []); J = Vector(CL.JOINTS[b]); off = Vector((q["at"][0] * U, q["at"][1] * U, mid * U)) - J; VP, VN, UV, T = [], [], [], []
    ends = {1: z1 >= zc + q["size"][2] / 2 - 1e-6, -1: z0 <= zc - q["size"][2] / 2 + 1e-6}
    def uv(ax, sg, c):
        c = Vector(c) + Vector((0, 0, (mid - zc) * U))
        if ax == 2 and not ends[sg]: return CL.uv_of(pt, 0, 1, (H[0], c[1] * .9, c[2] - sg * .03 * U), H)
        return CL.uv_of(pt, ax, sg, c, H)
    for f, k in zip(F, K):
        i0 = len(VP)
        for i, (ax, sg, c) in zip(f, k): VP.append(P[i] + off); VN.append(N[i]); UV.append(uv(ax, sg, c))
        T += [(i0, i0 + j, i0 + j + 1) for j in range(1, len(f) - 1)]
    if b.split(".")[0] in ("Lowerarm", "Lowerleg"):   # a round piece inside the joint: a bent knee shows no hole
        r, w, n = .485 * U, .485 * U, 20; u, v = CL.uv_of(pt, 0, 1, (H[0], 0, J.z - zc * U), H); i0 = len(VP)
        for y in (-w, w):
            for j in range(n): a = 2 * math.pi * j / n; VP.append(Vector((r * math.cos(a), y, r * math.sin(a)))); VN.append(Vector((math.cos(a), 0, math.sin(a)))); UV.append((u, v))
        for j in range(n): a, c = i0 + j, i0 + (j + 1) % n; T += [(a, a + n, c + n), (a, c + n, c)]
        for y, sg in ((-w, -1), (w, 1)):
            i1 = len(VP)
            for j in range(n): a = 2 * math.pi * j / n; VP.append(Vector((r * math.cos(a), y, r * math.sin(a)))); VN.append(Vector((0, sg, 0))); UV.append((u, v))
            T += [(i1, i1 + j, i1 + j + 1)[::-1 if sg > 0 else 1] for j in range(1, n - 1)]
    return VP, VN, T, np.array([(u, 1 - v) for u, v in UV])
def fixwind(P, N, T):
    P, N, T = np.array([tuple(p) for p in P]), np.array([tuple(n) for n in N]), np.array(T); f = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); bad = (f * N[T].mean(1)).sum(1) < 0; T[bad] = T[bad][:, ::-1]; return P, N, T
SEGM = {}
def rich(h):   # light skin loses its colour in the sun of Roblox: a little deeper before it goes in
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return h if sum(c) / 3 < .62 else "#" + "".join(f"{round(255 * v ** 1.45):02x}" for v in c)
for c in CAST.values(): c.K = dict(c.K, skin=rich(c.K["skin"]))
def image(nm):
    a = np.clip(CL.paint(CAST[nm].K), 0, 1); h, w = a.shape[:2]; W, H = 1024, round(1024 * h / w); y = np.clip((np.arange(H) + .5) * h / H - .5, 0, h - 1); x = np.clip((np.arange(W) + .5) * w / W - .5, 0, w - 1); y0, x0 = y.astype(int), x.astype(int); y1, x1 = np.minimum(y0 + 1, h - 1), np.minimum(x0 + 1, w - 1); fy, fx = (y - y0)[:, None, None], (x - x0)[None, :, None]
    b = (a[y0][:, x0] * (1 - fy) + a[y1][:, x0] * fy) * (1 - fx) + (a[y0][:, x1] * (1 - fy) + a[y1][:, x1] * fy) * fx; o = np.full((H, W, 4), 255, np.uint8); o[..., :3] = (b * 255 + .5).astype(np.uint8); IMG.append(dict(w=W, h=H, d=put(o))); return len(IMG) - 1
def person(nm):
    if f"{nm}:Head" in NAMES: return
    im = image(nm); c = CAST[nm]
    for b in SEG:
        if b not in SEGM: P, N, T, UV = segment(b); P, N, T = fixwind(P, N, T); SEGM[b] = mesh(P, N, np.ones((len(P), 3)), T, UV)
        node(f"{nm}:{b}", [[SEGM[b], "SmoothPlastic"]], im)
    P, N, F = CL.headgeo(40); T = [(f[0], f[j], f[j + 1]) for f in F for j in range(1, len(f) - 1)]; P, N, T = fixwind(P, N, T); sk = srgb(np.array([tuple(CL.lin(c.K["skin"]))[:3]])); parts = [[mesh(P, N, np.repeat(sk, len(P), 0), T), "SmoothPlastic"]]
    h = c.ob["head"]
    if hasattr(h, "data"): parts += [[m, "SmoothPlastic"] for m, _ in of_things([h], h)]
    node(f"{nm}:Head", parts)
    if c.back: node(f"{nm}:Back", of_things([c.back], c.back))
FACES = {}
def facemesh(nm):
    c = CAST[nm]; k = (nm, c._k); 
    if k not in FACES:
        n = sum(1 for q in FACES if q[0] == nm); FACES[k] = node(f"{nm}:face{n}", [[m, "SmoothPlastic"] for m, _ in of_things([c.face_], c.face_)])
    return FACES[k]
REC = {}; FX = g["FX"]; FXN = {}
for nm, c in CAST.items():
    def wrap(c=c, nm=nm):
        old = c.bone
        def bone(b, m): REC[nm, b] = m.copy(); old(b, m)
        c.bone = bone
    wrap()
# ------------------------------------------------------------------ every picture of every scene
SHOTS = []
def cf(M):
    """Blender matrix -> place in studs, turn (x y z w), size"""
    p = X.to_3x3() @ M.translation * STUD; s = M.to_scale(); k = abs(s.x * s.y * s.z) ** (1 / 3); q = (X.to_3x3() @ M.to_quaternion().to_matrix() @ Xi.to_3x3()).to_quaternion(); return p.x, p.y, p.z, q.x, q.y, q.z, q.w, k
for s in SH:
    if ONLY and s["key"] not in ONLY: continue
    n = round((s["f1"] - s["f0"]) * FPS / 30); [person(q) for q in s["act"]]; things = [*s["hold"], *s["go"]]; [thing(k) for k in things]; W = more.WALK.get(s["set"], []) if hasattr(more, "WALK") and s.get("walk", "calm") not in (None, "none") else []; walk = [o for w in W for o in w["o"]]
    for o in walk: node("walk:" + o.data.name, of_things([o], o))
    puffs = PUFF if s.get("puff") else []; puffs and node("puff:" + PUFF[0].data.name, of_things([PUFF[0]], PUFF[0])); inst = []   # one row per moving thing: number of its node
    for nm in s["act"]: inst += [NAMES[f"{nm}:{b}"] for b in (*SEG, "Head")] + ([NAMES[f"{nm}:Back"]] if CAST[nm].back else [])
    inst += [NAMES["thing:" + k] for k in things] + [NAMES["walk:" + o.data.name] for o in walk] + [NAMES["puff:" + PUFF[0].data.name]] * len(puffs); D = np.zeros((n, len(inst), 8), "<f4"); C = np.zeros((n, 8), "<f4"); FA = np.zeros((n, len(s["act"])), "<u2")
    for i in range(n):
        f = s["f0"] + i * 30 / FPS; setframe(f); r = []
        for j, nm in enumerate(s["act"]):
            c = CAST[nm]; S = c.arm.matrix_world @ c.W0i; r += [cf(S @ REC[nm, b]) for b in SEG]; r.append(cf(c.HD)); FA[i, j] = facemesh(nm)
            if c.back: r.append(cf(c.back.matrix_world))
        r += [cf(THINGS[k].matrix_world) for k in things]
        for o in (*walk, *puffs): q = cf(o.matrix_world); r.append((*q[:7], 0. if o.hide_render else q[7]))
        D[i] = r; pos, tg, ln, ro = campose(s, f); R = (Vector(tg) - Vector(pos)).to_track_quat("-Z", "Y").to_matrix().to_4x4() @ Matrix.Rotation(ro, 4, "Z"); R.translation = Vector(pos); q = cf(Matrix.Translation(pos) @ R.to_3x3().to_4x4()); 
        look = (X.to_3x3() @ R.to_3x3()).to_quaternion(); C[i] = (*q[:3], look.x, look.y, look.z, look.w, math.degrees(2 * math.atan(18 / ln)))
    fxd = None
    if s.get("fx"):   # flying cubes: place, turn, three sizes; the colour stays
        L = []; fc = []
        for i in range(n):
            tr = i / FPS; row = []; k0 = 0
            for j, e in enumerate(s["fx"]):
                r = FX.one(e, tr, j); m = FXN.get((s["key"], j)) or next(len(q[0]) for q in (FX.one(e, e.get("t", 0) + x, j) for x in (.05, .2, .5)) if q is not None); FXN[s["key"], j] = m
                if i == 0: q = r or next(q for q in (FX.one(e, e.get("t", 0) + x, j) for x in (.05, .2, .5)) if q is not None); fc += [[*(np.clip(srgb(q[3][u]), 0, 1) * 255).round().astype(int).tolist(), int(q[4][u] > 1), int(e["k"] in ("smoke", "dust"))] for u in range(m)]
                if r is None: row += [(0, -900, 0, 0, 0, 0, 1, 0, 0, 0)] * m; continue
                po, Ro, sz = r[:3]
                for u in range(m): v = cf(Matrix.Translation(po[u]) @ Matrix(Ro[u].tolist()).to_4x4()); row.append((*v[:7], *(sz[u] * STUD)[[0, 2, 1]]))
            L.append(row)
        fxd = dict(n=len(fc), col=fc, d=put(np.array(L, "<f4")))
    SHOTS.append(dict(k=s["key"], **(dict(fx=fxd) if fxd else {}), f=s["f0"], n=n, set=s["set"], look=s["look"] if isinstance(s["look"], str) else s["look"][0], people=list(s["act"]), things=things, focus=s.get("focus") if isinstance(s.get("focus"), str) else None, inst=inst, d=put(D), c=put(C), face=put(FA))); print("shot", s["key"], n, len(inst), flush=True)
G_ = g.get("GROUNDS", {}); FLOOR = {k: [[x, y, round(float(v(x, y)), 3)] for x in (-3, 0, 3) for y in (-1, 0, 1, 3, 6.5, 9)] for k, v in G_.items() if v}
J = json.dumps(dict(film=FILM, fps=FPS, stud=STUD, meshes=MESH, nodes=NODES, images=IMG, shots=SHOTS, floor=FLOOR), separators=(",", ":")).encode(); open(OUT, "wb").write(struct.pack("<I", len(J)) + J + b"".join(BLOB)); print("EXPORT", FILM, len(SHOTS), "scenes", len(NODES), "nodes", len(MESH), "meshes", sum(m["nt"] for m in MESH), "triangles", round((len(J) + at[0]) / 1e6, 1), "MB")
