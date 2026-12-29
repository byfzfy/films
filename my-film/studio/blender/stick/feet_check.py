"""Measures foot sliding on the skin that is really drawn (deformed mesh), not on the targets of the movement.
  blender -b --factory-startup -P studio/blender/stick/feet_check.py -- <film>
A foot counts as standing when skin points of its sole are within 8 mm of the floor in two pictures that follow each other (1/30 s).
Slip = how far the point that moved least went: a rolling foot has one resting point, a sliding foot has none."""
import sys, os, json, tempfile
import numpy as np
FILM = sys.argv[sys.argv.index("--") + 1]; ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))
J = json.load(open(f"{ROOT}/src/films/{FILM}/render.json", encoding="utf8")) if os.path.exists(f"{ROOT}/src/films/{FILM}/render.json") else {}
if J.get("wide"): os.environ["SH_WIDE"] = "1"
src = f"{ROOT}/studio/blender/{FILM}/film.py"; tmp = tempfile.mkdtemp(); json.dump(dict(run=tmp, chunks=[], scale=25, spp=1, sub=1, sub_spp=1, shutter=.3, quality=80, pool=512, gpu_glare=1), open(f"{tmp}/job.json", "w")); sys.argv = [sys.argv[0], "--", f"{tmp}/job.json", "work"]; g = {"__name__": "__main__", "__file__": src}
try: exec(compile(open(src, encoding="utf8").read(), src, "exec"), g)
except SystemExit as e:
    if e.code: raise
import bpy
SH, CAST, setframe, GR = g["SH"], g["CAST"], g["setframe"], g["GROUNDS"]; R = []
def sole(c, j):
    dg = bpy.context.evaluated_depsgraph_get(); o = c.body.evaluated_get(dg); me = o.to_mesh(); P = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", P); P = P.reshape(-1, 3); M = np.array(o.matrix_world); o.to_mesh_clear(); vg = c.body.vertex_groups["foot" + "LR"[j]].index
    if not hasattr(c, "_sole"): c._sole = {}
    if j not in c._sole: c._sole[j] = np.array([v.index for v in c.body.data.vertices if any(q.group == vg and q.weight > .6 for q in v.groups)])
    return P[c._sole[j]] @ M[:3, :3].T + M[:3, 3]
for s in SH:
    G = GR.get(s["set"])
    if s.get("views") or not s["act"]: continue
    last = {}
    for f in range(s["f0"], s["f1"]):
        setframe(f); bpy.context.view_layer.update()
        for n in s["act"]:
            for j in (0, 1):
                P = sole(CAST[n], j); z = P[:, 2] - (np.array([G(x, y) for x, y in P[:, :2]]) if G else 0); q = last.get((n, j)); last[n, j] = (P, z)
                if q is None: continue
                m = (z < .008) & (q[1] < .008)
                if m.sum() >= 4: d = np.linalg.norm(P[m] - q[0][m], axis=1); R.append((float(d.min()), float(np.median(d)), s["key"], n, "LR"[j], f - s["f0"]))
R.sort(reverse=True); a = np.array([r[0] for r in R]) if R else np.zeros(1)
print(f"SKIN {FILM}: {len(R)} looks at a standing foot | slip mm: median {1000 * np.median(a):.1f}, 95% {1000 * np.quantile(a, .95):.1f}, worst {1000 * a.max():.1f} | over 10 mm: {int((a > .01).sum())}")
[print("SKIN  ", f"{1000 * r[0]:.1f} mm (middle of the sole {1000 * r[1]:.1f})", *r[2:]) for r in R[:14] if r[0] > .004]
