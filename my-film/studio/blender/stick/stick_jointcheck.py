"""Looks at the joints of everybody who runs, on every tick of every scene, and says what a body cannot do. Runs at the end of  node studio/web/cli.mjs data <film>.
Prints one JOINTS line with the measured ranges and one JOINT line per problem. stick_body.on(globals()) switches it on; stick_jointcheck.hook() alone only measures and changes nothing.
Angles in degrees. Elbow: 0 = straight, + = the forearm comes forwards (right), - = it bends backwards (broken). Knee: + = the heel goes back (right)."""
import math, sys
from mathutils import Matrix, Vector
D = math.degrees; RUNS = ("run", "sprint")
ELBOW = (20, 135); SHOULDER = (-85, 80); KNEE = (-2, 155); STEP = dict(elbow=42, shoulder=45, head=12, shift=.27)   # the last ones: most that may change in 1/30 s
def bend(u, f): c = u.cross(f); return D(math.atan2(-c.y, u.dot(f)))      # + = turned from down towards the front
def gap(a, b, p, q, n=9):
    """smallest distance between the pieces a-b and p-q"""
    o = 9.
    for i in range(n):
        x = a.lerp(b, i / (n - 1)); d = q - p; t = max(0., min(1., (x - p).dot(d) / max(1e-9, d.length_squared))); o = min(o, (x - p - d * t).length)
    return o
class Bare:
    """just enough of a Stick to ask for its bones, without building a body"""
    def __init__(s): import stick_people as SP; s.HR = SP.HEADR; s.rest = {k: Matrix() for k in SP.rest()}; s.inv = s.rest
    def arm_rest(s, k): import stick_people as SP; return SP.Stick.arm_rest(s, k)
    def bones(s, p): import stick_people as SP; return SP.Stick.bones(s, Matrix(), p, dict(sq=0))
WALKED = []
def walk(E, v, n, act, F, K, B, bad, A, SMO):
    """walkers: the left shoulder is behind when the left foot is in front, the elbow of a free arm never bends backwards, the head does not jerk"""
    for j, w in act.W.items():
        if w["name"] in RUNS: continue
        both = turn = 0.; worst = 0.; jerk = 0.; last = None; ticks = 0
        for g in range(v["f1"] - v["f0"]):
            tk = E["warp"](v, g); i = min(len(K) - 1, max(0, int(tk)))
            if act.idx(tk / 30) != j or K[i]["on"] < .6: last = None; continue
            p = F[g][1]; f = p["feet"][0][0] - p["feet"][1][0]; ticks += 1; both += f * p["tw"]; turn = max(turn, abs(p["tw"])); y = [p["yaw"], p["nod"], p["tilt"]]
            if last: jerk = max(jerk, D(max(abs(a - b) for a, b in zip(y, last))))
            last = y
            if A.base(p["nm"]) not in SMO.BUSY: worst = min([worst] + [bend(el - sh, ha - el) for sh, el, ha in B.bones(p)["J"][1]])
        if ticks < 4: continue
        WALKED.append((both, turn))
        if both < 0 and turn > .06: bad.append((ticks, f"{v['key']} {n}: shoulders turn WITH the legs ({w['name']}), {ticks} ticks, up to {D(turn):.0f} degrees"))
        if worst < -5: bad.append((ticks, f"{v['key']} {n}: an elbow bends backwards while walking ({w['name']}), worst {worst:.0f} degrees"))
        if jerk > STEP["head"]: bad.append((1, f"{v['key']} {n}: head jerks while walking, {jerk:.1f} degrees in one tick"))
def look(E):
    import stick_acts as A, stick_motion as SMO
    B = Bare(); bad = []; R = dict(elbow=[], shoulder=[], knee=[], torso=[], arm=[]); seen = set()
    only = E.get("PART_KEYS")   # somebody tests a few scenes of a long film: look at these only
    for s in [q for q in E["SH"] if not only or q["key"] in only]:
        for v in E["VIEWS"].get(s["key"], [s]):
            for n in v["act"]:
                act = (E["baked"](v), E["BK"][v["key"]][1][n])[1]
                if not act.W: continue
                F = E["frames"](v, n); K = E["baked"](v)[n]; was = None; hits = {}
                walk(E, v, n, act, F, K, B, bad, A, SMO)
                if not any(w["name"] in RUNS for w in act.W.values()): continue
                def say(what, g, val): h = hits.setdefault(what, [0, g, val]); h[0] += 1; h[1:] = [g, val] if abs(val) > abs(h[2]) else h[1:]
                for g in range(v["f1"] - v["f0"]):
                    tk = E["warp"](v, g); i = min(len(K) - 1, max(0, int(tk))); w = act.W.get(act.idx(tk / 30)); p = F[g][1]
                    if not (w and w["name"] in RUNS and K[i]["on"] > .6) or A.base(p["nm"]) in SMO.BUSY or any(j[0] - .3 < tk / 30 < j[0] + j[1] + .4 for j in v["jump"].get(n, ())) or any(c[0] - .1 < g / 30 < c[1] + .1 for c in v["cling"].get(n, ())): was = None; continue
                    legs, arms, _, H, neck = B.bones(p)["J"]; hip = H.translation; now = [p["yaw"], p["nod"], p["tilt"]], []; seen.add(s["key"])
                    for j, (sh, el, ha) in enumerate(arms):
                        e, u = bend(el - sh, ha - el), D(math.atan2((el - sh).x, -(el - sh).z)); t = gap(el.lerp(ha, .35), ha + (ha - el).normalized() * .05, hip, neck); l = (el - sh).length + (ha - el).length; k, a = legs[j][1], legs[j][0]; th = gap(el.lerp(ha, .4), ha, a, k); kn = -bend(k - a, legs[j][2] - k)
                        R["elbow"].append(e); R["shoulder"].append(u); R["knee"].append(kn); R["torso"].append(t); R["arm"].append(l); now[1].append((e, u, ha - neck)); side = "left right".split()[j]
                        if e < 0: say(f"{side} elbow bends BACKWARDS", g, e)
                        elif not ELBOW[0] <= e <= ELBOW[1]: say(f"{side} elbow too {'straight' if e < ELBOW[0] else 'closed'}", g, e)
                        if not SHOULDER[0] <= u <= SHOULDER[1]: say(f"{side} upper arm too far", g, u)
                        if t < .150: say(f"{side} forearm in the body (m)", g, t)
                        if th < .115: say(f"{side} hand in the thigh (m)", g, th)
                        if not KNEE[0] <= kn <= KNEE[1]: say(f"{side} knee bends wrong", g, kn)
                        if was and abs(e - was[1][j][0]) > STEP["elbow"]: say(f"{side} elbow jumps", g, e - was[1][j][0])
                        if was and abs(u - was[1][j][1]) > STEP["shoulder"]: say(f"{side} shoulder jumps", g, u - was[1][j][1])
                        if was and (ha - neck - was[1][j][2]).length > STEP["shift"]: say(f"{side} hand jumps (m)", g, (ha - neck - was[1][j][2]).length)
                    if was and max(abs(a - b) for a, b in zip(now[0], was[0])) > math.radians(STEP["head"]): say("head jerks", g, D(max(abs(a - b) for a, b in zip(now[0], was[0]))))
                    was = now
                bad += [(k[1] * 0 + k[0], f"{v['key']} {n}: {w_}, {k[0]} ticks, worst {k[2]:.2f} at tick {k[1]}") for w_, k in hits.items()]
    r = lambda k: f"{min(R[k]):.0f} to {max(R[k]):.0f}" if R[k] else "-"
    print(f"JOINTS {len(R['elbow'])} arms looked at in {len(seen)} running scenes: elbow {r('elbow')}, upper arm {r('shoulder')}, knee {r('knee')} degrees" + (f", forearm at least {min(R['torso']):.3f} m from the middle of the body, arm length {min(R['arm']):.3f} to {max(R['arm']):.3f} m" if R["torso"] else "")); print(f"WALKS {len(WALKED)} ways on foot looked at, in {sum(b > 0 or t <= .06 for b, t in WALKED)} the shoulders turn against the legs"); print(len(bad), "joint problems"); [print("JOINT", q) for _, q in sorted(bad, reverse=True)[:40]]
def hook():
    """at the end of the data run, when the engine leaves"""
    f = sys._getframe()
    while f and not ("DATA" in f.f_globals and "WORK" in f.f_globals): f = f.f_back
    if not f or not f.f_globals["DATA"] or getattr(sys, "_joints", 0): return
    E = f.f_globals; leave = sys.exit; sys._joints = 1
    def bye(*a):
        sys.exit = leave
        try: a in ((), (0,)) and look(E)
        except Exception as x: print("JOINTS the check itself failed:", repr(x))   # a checker must never stop somebody's work
        leave(*a)
    sys.exit = bye
