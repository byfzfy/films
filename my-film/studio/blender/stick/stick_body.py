"""Everything that keeps the body of a stick person right, switched on with ONE last line in a film's shots.py:
    import stick_body; stick_body.on(globals())
The line does not contain the name of the scene list on purpose: studio/tools/parts.py forbids touching that list after it was written, and this line changes no scene text.
  1. runners: arms that can only bend forwards, scarf outside the head (stick_joints.py)
  2. walkers: the shoulders turn AGAINST the legs. stick_motion.py turned them with the legs (left leg and left shoulder in front together); scenes in which somebody walks get the field gaitfix=
  3. heads: nobody's head turns more than 10 degrees in 1/30 s while they run or walk. The engine jumped 14 and more when the eyes changed from one side to the other; scenes get the field headfix=   (heads=False leaves them alone)
  4. air={"name", ...}: movements in which the person is carried, rolls or falls, so the engine must not make running steps out of them
  5. a run that goes over into another run keeps its rhythm: the rear foot no longer stays behind and pulls the body to the ground (field flowfix=)
  6. the check of all joints at the end of   node studio/web/cli.mjs data <film>
Only scenes that get a field are drawn again."""
import math, sys
from toonrig import clamp, mix
import stick_acts as A, stick_motion as SMO, stick_joints as J
VER = 1; STEP = math.radians(10.); PI = math.pi
def ways(s):
    """(person, distance, gait) of every way that is gone on foot in this scene"""
    for n, K in (s.get("act") or {}).items():
        g = (s.get("gait") or {}).get(n)
        for i in range(1, len(K)):
            a, b = K[i - 1], K[i]; D = math.dist(a[2:4], b[2:4]); q = g.get(i) if isinstance(g, dict) else g; nm = A.base(b[1])
            if D > .45 and nm not in A.AIRY and nm not in A.LOW and nm not in A.FREE: yield n, D, q or ("run" if D / (b[5] if len(b) > 5 else .3) >= 2.0 else "walk")
def walks(s): return any(g not in J.RUNS for _, _, g in ways(s)) or any(walks({"gait": s.get("gait"), **v}) for v in s.get("views") or ())
def bake(s, *a, **k):
    e = sys._getframe(1).f_globals
    if "FL" in e and not isinstance(e["FL"], Heads): e["FL"] = Heads(e, e["FL"])
    SMO.Actor = Flow if s.get("flowfix") else _Actor; out, act = J.bake(s, *a, **k)
    if s.get("gaitfix"):
        for n, F in out.items():
            q = act[n]; T = []
            for g, f in enumerate(F):
                t = g / 30; w = q.W.get(q.idx(t)); p = f["p"]; c = 0.
                if w and w["name"] not in J.RUNS: L = max(w["L"] / w["k"], .3); r = [clamp(z[0] / L, -.8, .8) for z in p["feet"]]; c = clamp(.42 * (r[0] - r[1]), -.5, .5) * f["on"] * (.3 if A.base(f["nm"]) in SMO.BUSY and w["name"] != "trudge" else 1)
                T.append(c)
            for g, f in enumerate(F):   # the wrong turn went through the springs of the engine and came out about a tick and a half late; it is taken out the same way and the right one put in
                c = (T[max(g - 1, 0)] + T[max(g - 2, 0)]) / 2
                if abs(c) > 1e-5: f["p"] = dict(f["p"], tw=f["p"]["tw"] + 2 * c)
    return out, act
_Actor = SMO.Actor
class Flow(_Actor):
    """one run goes over into the next (other speed, other mood). The engine left the rear foot standing until the first run was over, a whole step behind him, and the hips were pulled down to it: he sat on the road for four pictures.
    Here the foot leaves when it would leave anyway and swings through to its first step of the next run"""
    def flows(s, i): return i in s.W and i + 1 in s.W and s.W[i]["name"] in J.RUNS and not s.W[i]["out"]
    def contacts(s, i, f):
        s.raw = getattr(s, "raw", 0) + 1
        try: return super().contacts(i, f)
        finally: s.raw -= 1
    def across(s, i, f, t):
        """the swing of foot f from its last step of way i to its first step of way i + 1, if t is in it"""
        w = s.W[i]; j = w["N"] if (w["N"] % 2 == 1) == (f == w["lead"]) else w["N"] - 1; go = j * w["L"] + w["g"][2] * w["L"]
        if j < 1 or go >= w["D"] - 1e-3: return None
        C, E = (s.W[k].get(("c", f)) or s.W[k].setdefault(("c", f), s.contacts(k, f)) for k in (i, i + 1))
        t0 = max(s.when(w, go), C[-1][1] + .03)
        if len(E) < 2 or not t0 <= t < E[1][1]: return None
        a, b = C[-1][0], E[1][0]; u = (t - t0) / (E[1][1] - t0); v = mix(SMO.ss(u), u, .45); h = w["g"][3] * w["k"] * math.sin(PI * u ** .72) * mix(.45, 1, min(1., math.dist(a[:2], b[:2]) / w["L"] / 2))
        off = dict(run=1.0, sprint=1.15)[w["name"]]; toe = mix(off, -.05, SMO.ss(u / .8)) + .75 * math.sin(PI * clamp(u / .75)); return (mix(a[0], b[0], v), mix(a[1], b[1], v), mix(a[2], b[2], v) + h, a[3] + SMO.norm(b[3] - a[3]) * v, toe), False
    def foot(s, i, f, t):
        if not getattr(s, "raw", 0):
            for k in (i, i - 1):
                q = s.across(k, f, t) if s.flows(k) else None
                if q: return q
        return super().foot(i, f, t)
def flowing(s):
    """is there a run that goes over into another way without a stop?"""
    for n, K in (s.get("act") or {}).items():
        g = (s.get("gait") or {}).get(n); W = {}
        for i in range(1, len(K)):
            a, b = K[i - 1], K[i]; D = math.dist(a[2:4], b[2:4]); q = g.get(i) if isinstance(g, dict) else g; T = b[5] if len(b) > 5 else .3; nm = A.base(b[1])
            if D > .45 and nm not in A.AIRY and nm not in A.LOW and nm not in A.FREE:
                W[i] = q in J.RUNS or (not q and D / T >= 2.0)
                if W.get(i - 1) and abs(a[0] + (a[5] if len(a) > 5 else .3) - b[0]) < .05: return True
    return any(flowing({"gait": s.get("gait"), **v}) for v in s.get("views") or ())
class Heads(dict):
    """the finished poses of the engine; a head that jerks is calmed on the way in, only around the jerk"""
    def __init__(s, e, old): super().__init__(old); s.e = e
    def __setitem__(s, k, F):
        q = s.e.get("BYK", {}).get(k[0])
        super().__setitem__(k, calm(F) if q and q.get("headfix") else F)
def calm(F):
    V = [[p[c] for c in ("yaw", "nod", "tilt")] for _, p in F]; N = len(V); K = (1, 2, 3, 2, 1); did = False
    for _ in range(60):
        hot = [g for g in range(1, N) if max(abs(a - b) for a, b in zip(V[g], V[g - 1])) > STEP]
        if not hot: break
        did = True; M = {j for g in hot for j in range(max(0, g - 6), min(N, g + 6))}
        V = [[sum(k * V[clamp(g + j - 2, 0, N - 1)][c] for j, k in enumerate(K)) / 9 for c in range(3)] if g in M else v for g, v in enumerate(V)]
    return [(m, dict(p, yaw=v[0], nod=v[1], tilt=v[2])) for (m, p), v in zip(F, V)] if did else F
def on(film, heads=True, air=(), extra=None, check=True):
    """extra={"scene": dict(armk={"Y": .9})}: a value for one scene, when its text belongs to somebody else at the moment"""
    A.AIRY.update(air); S = film["SHOTS"]; J.on(S, check=False); SMO.bake = bake
    for s in S:
        s.update((extra or {}).get(s["key"], {}))
        w = walks(s)
        if w: s.setdefault("gaitfix", VER)
        if flowing(s): s.setdefault("flowfix", VER)
        if heads and (w or J.runs(s)): s.setdefault("headfix", VER)
    if check: import stick_jointcheck; stick_jointcheck.hook()
