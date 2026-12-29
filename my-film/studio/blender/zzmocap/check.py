"""Old walk against stick_mocap.py in the places where such a change usually breaks: stop and go, walk to run and back, a turn, hands that hold something, one single step, a big and a small person. Draws nothing.
  blender -b --factory-startup -P studio/blender/zzmocap/check.py
slide: how far a planted foot moves (mm a tick). hand, hip: largest jump between two ticks (m), measured from the neck / from the ground. elbow, knee: smallest and largest (degrees). thigh, body: how near the hand and forearm come (m; the running check asks for .115 and .150)"""
import copy, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "../stick"), os.path.join(HERE, "..")]
import stick_motion as SMO, stick_acts as A, stick_body, stick_mocap, stick_jointcheck as JC
D = math.degrees; B = JC.Bare(); S = "stand"
T = dict(stop=([(0, S, 0, 0, 0), (.5, S, 1.9, 0, 0, 1.5), (3., S, 4.5, 0, 0, 1.9)], None, 1), walk_run_walk=([(0, S, 0, 0, 0), (.5, S, 2.6, 0, 0, 2.), (2.5, S, 9.6, 0, 0, 2.), (4.5, S, 12.4, 0, 0, 2.)], {1: "walk", 2: "run", 3: "walk"}, 1), turn=([(0, S, 0, 0, 0), (.5, S, 2.6, 0, 90, 2.), (2.6, S, 2.6, 2.4, 90, 1.9)], None, 1), carry=([(0, "carry", 0, 0, 0), (.5, "carry", 3.4, 0, 0, 2.6)], None, 1),
         push=([(0, "push", 0, 0, 0), (.5, "push", 3., 0, 0, 2.6)], "walk", 1), one_step=([(0, S, 0, 0, 0), (.5, S, .6, 0, 0, .6)], None, 1), slow=([(0, S, 0, 0, 0), (.5, S, 2.4, 0, 0, 3.)], None, 1), big=([(0, S, 0, 0, 0), (.5, S, 5.4, 0, 0, 3.)], "walk", 1.6), small=([(0, S, 0, 0, 0), (.5, S, 2.2, 0, 0, 3.)], "walk", .6))
if "carry" not in A.POSES and "carry" not in A.CLIPS: T["carry"] = ([(0, "carrybox" if "carrybox" in A.POSES else "phone", 0, 0, 0), (.5, "carrybox" if "carrybox" in A.POSES else "phone", 3.4, 0, 0, 2.6)], None, 1)
for new in (0, 1):
    SHOTS = [dict(at=0, key=f"{k}{new}", f0=0, f1=round((a[-1][0] + a[-1][5] + .6) * 30), act=dict(Y=a), gait=dict(Y=g) if g else {}, views=None) for k, (a, g, _) in T.items()]
    stick_body.on(dict(SHOTS=SHOTS), check=False); new and stick_mocap.on(dict(SHOTS=SHOTS))
    for s, (k, (_, _, kk)) in zip(SHOTS, T.items()):
        F, act = SMO.bake(s, lambda n, f: kk, {}); F, act = F["Y"], act["Y"]; was = None; m = dict(slide=0, hand=0, hip=0, turn=0); lo = dict(elbow=999, knee=999, thigh=9, body=9); hi = dict(elbow=0, knee=0)
        for g, f in enumerate(F):
            t = g / 30; i = act.idx(t); p = f["p"]; legs, arms, _, H, neck = B.bones(p)["J"]; ft = [act.foot(i, j, t) for j in (0, 1)]; now = [a[2] - neck for a in arms], p["hip"][2], ft, p["tw"]
            for j, (sh, el, ha) in enumerate(arms):
                e, kn = JC.bend(el - sh, ha - el), -JC.bend(legs[j][1] - legs[j][0], legs[j][2] - legs[j][1]); lo["elbow"], hi["elbow"], lo["knee"], hi["knee"] = min(lo["elbow"], e), max(hi["elbow"], e), min(lo["knee"], kn), max(hi["knee"], kn); lo["thigh"] = min(lo["thigh"], JC.gap(el.lerp(ha, .4), ha, legs[j][0], legs[j][1])); lo["body"] = min(lo["body"], JC.gap(el.lerp(ha, .35), ha + (ha - el).normalized() * .05, H.translation, neck))
                if was: m["hand"] = max(m["hand"], (now[0][j] - was[0][j]).length); ft[j][1] and was[2][j][1] and m.update(slide=max(m["slide"], 1000 * math.dist(ft[j][0][:2], was[2][j][0][:2])))
            if was: m["hip"] = max(m["hip"], abs(now[1] - was[1])); m["turn"] = max(m["turn"], D(abs(now[3] - was[3])))
            was = now
        print(f"{'NEW' if new else 'OLD'} {k:14s} mocap={'on' if s.get('mocap') else '-':3s} slide {m['slide']:.1f}  hand {m['hand']:.3f}  hip {m['hip']:.3f}  turn {m['turn']:.1f}  elbow {lo['elbow']:.0f}..{hi['elbow']:.0f}  knee {lo['knee']:.0f}..{hi['knee']:.0f}  thigh {lo['thigh']:.3f}  body {lo['body']:.3f}")
        if os.environ.get("SHOW") == k and new in (0, 1):
            for g, f in enumerate(F):
                t = g / 30; i = act.idx(t); q = [act.foot(i, j, t) for j in (0, 1)]; print("  ", g, i, round(f["x"], 2), "hip", round(f["p"]["hip"][2], 3), "feet", *[(round(a[0][0], 2), round(a[0][2], 2), int(a[1])) for a in q])
        if os.environ.get("SHOW") == k: print("   turn a tick", [(g, round(D(b["p"]["tw"] - a["p"]["tw"]), 1)) for g, (a, b) in enumerate(zip(F, F[1:]), 1) if abs(b["p"]["tw"] - a["p"]["tw"]) > .10]); print("   low hips", [(g, round(f["p"]["hip"][2], 2)) for g, f in enumerate(F) if f["p"]["hip"][2] < .80])
        if os.environ.get("SHOW") == k: print("   turn 68-84", [round(D(f["p"]["tw"])) for f in F[68:84]], "arm", [round(f["p"]["arm"][0][4], 2) if f["p"].get("arm") else 0 for f in F[68:84]])
