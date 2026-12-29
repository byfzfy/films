"""Measures how our stick people walk, run, sprint and land, in the same numbers a motion capture laboratory uses. Draws nothing (no graphics card).
  blender -b --factory-startup -P studio/blender/zzmocap/measure.py -- <out.json> [mocap]        mocap = with stick_mocap.py switched on
Angles in degrees. hip: thigh against the vertical, + = knee in front. knee: 0 = straight. elbow: 0 = straight. foot: + = heel up. Everything in the middle of a long way at even speed, once per tick (1/30 s)."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, "../stick"); sys.path[:0] = [HERE, LIB, os.path.join(HERE, "..")]
OUT = sys.argv[sys.argv.index("--") + 1]; NEW = "mocap" in sys.argv[sys.argv.index("--") + 1:]
from mathutils import Matrix, Vector
import stick_acts as A, stick_motion as SMO, stick_body, stick_jointcheck as JC
D = math.degrees; B = JC.Bare()
TESTS = [("walk", 1.3), ("walk", 1.6), ("run", 2.8), ("run", 3.4), ("run", 4.2), ("sprint", 6.5), ("sprint", 8.0)]
def scene(gait, v, T=6.): return dict(at=0, key=f"{gait}{v}", f0=0, f1=round(T * 30), act=dict(Y=[(0, "stand", 0, 0, 0), (.1, "stand", v * (T - .4), 0, 0, T - .4)]), gait=dict(Y=gait), views=None)
SHOTS = [scene(*t) for t in TESTS]
if NEW: import stick_mocap
stick_body.on(dict(SHOTS=SHOTS), check=False); NEW and stick_mocap.on(dict(SHOTS=SHOTS), json.loads(os.environ.get("WALK", "{}")))
R = {}
for s, (gait, v) in zip(SHOTS, TESTS):
    F, act = SMO.bake(s, lambda n, f: 1., {}); F = F["Y"]; a = act["Y"]; w = a.W[1]; v = w["D"] / (w["T"] - w["in_"] / 2 - w["out"] / 2); step = w["L"] / v; lo, hi = round(1.5 * 30), round(4.5 * 30); q = dict(speed=round(v, 2), step_s=round(step, 3), steps_min=round(60 / step), step_m=round(w["L"], 2))
    X = []
    for g in range(lo, hi):
        f = F[g]; p = f["p"]; legs, arms, _, H, neck = B.bones(p)["J"]; r = dict(t=g / 30, hz=p["hip"][2], hx=f["x"], lean=D(p["lean"]), tw=D(p["tw"]), nod=D(p["nod"]), L=[])
        for j in (0, 1):
            h, k, e = legs[j]; sh, el, ha = arms[j]; r["L"].append(dict(body=JC.gap(el.lerp(ha, .35), ha + (ha - el).normalized() * .05, H.translation, neck), thigh=min(JC.gap(el.lerp(ha, .4), ha, h, k), JC.gap(el.lerp(ha, .4), ha, legs[1 - j][0], legs[1 - j][1])), arm=(el - sh).length + (ha - el).length, hx=ha.x - H.translation.x, hip=D(math.atan2((k - h).x, -(k - h).z)), knee=-JC.bend(k - h, e - k), foot=D(p["toe"][j]), foot_z=p["feet"][j][2], foot_x=p["feet"][j][0] - p["hip"][0], ank=e.z, sh=D(math.atan2((el - sh).x, -(el - sh).z)), elb=JC.bend(el - sh, ha - el), down=a.foot(1, j, g / 30)[1], z=a.far(w, g / 30) / w["L"], lead=j == w["lead"]))
        X.append(r)
    C = [c for f in (0, 1) for c in w[("c", f)][1:-1] if 1.5 < c[1] < 4.5]; q["duty"] = round(sum(c[2] - c[1] for c in C) / len(C) / (2 * step), 3); q["contact_s"] = round(sum(c[2] - c[1] for c in C) / len(C), 3)
    hz = [r["hz"] for r in X]; q["hip_up_down_m"] = round(max(hz) - min(hz), 3); q["hip_mean_m"] = round(sum(hz) / len(hz), 3)
    # curves over the cycle, 0 = this foot lands
    cyc = {}
    for j in (0, 1):
        for c in [c for c in w[("c", j)][1:-1] if 1.5 < c[1] < 4.2]:
            for r in X:
                u = (r["t"] - c[1]) / (2 * step)
                if 0 <= u < 1: cyc.setdefault(int(u * 40), []).append((r["L"][j], r))
    cur = lambda k: [round(sum(x[0][k] for x in cyc[b]) / len(cyc[b]), 2 if k in ("hip", "knee", "foot", "sh", "elb") else 4) if b in cyc else None for b in range(40)]
    q["curve"] = {k: cur(k) for k in ("hip", "knee", "foot", "foot_z", "foot_x", "sh", "elb")}; q["curve"]["hz"] = [round(sum(x[1]["hz"] for x in cyc[b]) / len(cyc[b]), 4) if b in cyc else None for b in range(40)]; q["curve"]["tw"] = [None]*40
    K = [(b, k) for b, k in enumerate(q["curve"]["knee"]) if k is not None]; st = q["duty"] * 40
    q["knee_landing"] = K[0][1]; q["knee_stance_peak"] = max(k for b, k in K if 1 <= b < st * .7); q["knee_push_off"] = min(k for b, k in K if st * .5 < b <= st + 1); q["knee_swing_peak"] = max(k for b, k in K if b > st); q["knee_swing_peak_at"] = max((k, b) for b, k in K if b > st)[1] * 2.5
    kk = [k for _, k in K]; n = len(kk); q["knee_bends_per_cycle"] = sum(1 for i in range(n) if kk[i] == max(kk[(i + d) % n] for d in range(-3, 4)) and kk[i] - max(min(kk[(i + d) % n] for d in range(0, 14)), min(kk[(i - d) % n] for d in range(0, 14))) > 5)
    al = lambda k: [l[k] for r in X for l in r["L"]]
    q["hip_front"] = round(max(al("hip")), 1); q["hip_back"] = round(min(al("hip")), 1); q["foot_landing"] = q["curve"]["foot"][0]; q["foot_max"] = round(max(al("foot")), 1); q["ankle_top_m"] = round(max(al("ank")), 3)
    q["lean"] = [round(f([r["lean"] for r in X]), 1) for f in (min, max)]; q["shoulder_turn"] = round(max(r["tw"] for r in X) - min(r["tw"] for r in X), 1); q["nod"] = [round(f([r["nod"] for r in X]), 1) for f in (min, max)]
    q["upper_arm"] = [round(min(al("sh")), 1), round(max(al("sh")), 1)]; q["elbow"] = [round(min(al("elb")), 1), round(max(al("elb")), 1)]
    q["forearm_to_body_m"], q["hand_to_thigh_m"] = round(min(al("body")), 3), round(min(al("thigh")), 3); q["hand_front_back_m"] = [round(min(al("hx")), 2), round(max(al("hx")), 2)]
    q["knee_diff_ticks"] = round(max(abs(b["L"][j]["knee"] - c["L"][j]["knee"]) for b, c in zip(X, X[1:]) for j in (0, 1)), 1)
    R[s["key"]] = q
json.dump(R, open(OUT, "w"), indent=1)
for k, q in R.items(): print("GAIT", k, json.dumps({a: b for a, b in q.items() if a != "curve"}))
for k, q in R.items(): print("CURVE", k, *(f"\n   {c} " + " ".join("--" if x is None else f"{x:.0f}" if c in ("hip", "knee", "foot", "sh", "elb") else f"{x:.2f}" for x in q["curve"][c]) for c in ("hip", "knee", "foot", "foot_z", "foot_x", "hz")))
