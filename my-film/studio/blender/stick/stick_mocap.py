"""Walking like measured people walk. Opt-in: nothing changes in a film that does not ask for it.
Switch it on in a film's shots.py, AFTER the stick_body line:
    import stick_body; stick_body.on(globals())
    import stick_mocap; stick_mocap.on(globals())
A scene keeps the old walk with mocap=0.  Only scenes in which somebody WALKS change (gait walk; not sneak, trudge, march, limp, heavy; running stays exactly as it was).
What it changes, numbers and sources in research/night-2026-12-26/movement/REPORT.md:
  arms   turned at shoulder and elbow like the runners of stick_joints.py, not a hand on a rail: the upper arm goes before AND behind the body, the elbow stays nearly quiet
  turn   the shoulders turn about 17 degrees from side to side, not 50
  legs   the foot lands nearer to the body and the heel comes up more behind it, so the hips do not drop at every step and the rear knee bends once, not twice
  seam   two ways without a pause between them (walk, then run at once; also run after run): the planted foot stays planted. This one also changes scenes without a walk
The numbers below may be tried with  walk={"arm": .35}  in stick_mocap.on(...)."""
import hashlib, math, sys
from toonrig import clamp, mix, ss
import stick_acts as A, stick_motion as SMO, stick_joints as J, stick_body as SB
PI = math.pi; VER = hashlib.sha1(open(__file__, "rb").read()).hexdigest()[:10]
#          upper arm: middle, swing    elbow: middle, + in front   out to the side: upper arm, forearm   shoulders   heel up when it leaves   hips: highest, lowest in a step of .66 m (m)   when they are lowest, in the time both feet stand
WALK = dict(mid=-.07, arm=.33, elbow=.62, elbow_front=.15, out=.22, fore=.06, turn=.15, heel=1.05, top=.95, bottom=.90, when=.35, late=2.5, back=.12)
ON = [False]; _init, _contacts, _stay, _foot = SMO.Actor.__init__, SMO.Actor.contacts, SMO.Actor.stay, SMO.Actor.foot
def reach(z): return math.sqrt(max(.01, .812 ** 2 - z * z))   # how far a nearly straight leg gets when the hip joint is z above the ankle
def init(s, keys, kf, gait=None, tempo=1., own=None):
    _init(s, keys, kf, gait, tempo, own)
    s.mocap = ON[0]
    if not ON[0]: return
    for i, w in s.W.items():
        if w["name"] != "walk" or A.base(s.K[i][1]) in SMO.HEAVY: continue   # who pushes or drags keeps his own way of walking
        k = w["k"]; v = w["D"] / (w["T"] - w["in_"] / 2 - w["out"] / 2) / k; T = .46 * tempo * clamp((1.35 / v) ** .55, .86, 1.22)   # who walks faster takes longer AND quicker steps
        w["N"] = max(1, round(w["D"] / (v * T * k))); w["L"] = w["D"] / w["N"]; L = w["L"] / k; low = WALK["bottom"] - .2 * clamp(L - .66, -.12, .3); G = list(w["g"])
        while True:   # both feet stand as long as in a real walk; when the step is too long for the legs the hips go lower
            bf = min(.42, (reach(low - .13) - .045) / L); af = min(1.21 - bf, (reach(low - .175) + WALK["back"]) / L)
            if bf + af >= 1.16 or low < .80: break
            low -= .004
        G[1], G[2], G[4], G[7] = bf, af, (WALK["top"] - low) / 2, (WALK["top"] + low) / 2; w["g"] = tuple(G); w["mocap"] = (WALK["top"], low)
    for i, w in s.W.items(): w["lead"] = 0 if (i - 1) in s.W and (s.W[i - 1]["lead"] + s.W[i - 1]["N"]) % 2 == 0 else 1
def contacts(s, i, f):
    o = _contacts(s, i, f)
    return [(*c[:3], WALK["heel"] if abs(c[3] - .70) < 1e-6 else c[3], *c[4:]) for c in o] if s.W[i].get("mocap") else o
def stay(s, w, c, t):
    """the heel comes up slowly and then ever faster until the foot leaves; before, it was up early and waited, and the knee had to give way"""
    if not w.get("mocap") or c[2] > 1e8: return _stay(s, w, c, t)
    (x, y, z, yaw), t1, t2, off, heel = c; n = max(t2 - t1, .02); return x, y, z, yaw, off * clamp((t - t2 + .50 * n) / (.50 * n)) ** WALK["late"] - (.20 * (1 - ss((t - t1) / min(.09, .4 * n))) if heel else 0)
def foot(s, i, f, t):
    """two ways without a pause between them: the last foot of the first way stays where it landed until the next way lifts it; before, it slid (up to 34 cm in 1/30 s) and pulled the hips down to .45 m"""
    if s.mocap and i in s.W and i + 1 in s.W and s.W[i]["out"] <= 0:
        w = s.W[i]; C = w.get(("c", f)) or w.setdefault(("c", f), s.contacts(i, f))
        if t >= C[-1][1]: return s.stay(w, C[-1], t), True
    return _foot(s, i, f, t)
SMO.Actor.__init__, SMO.Actor.contacts, SMO.Actor.stay, SMO.Actor.foot = init, contacts, stay, foot
def walks(s): return any(g == "walk" for _, _, g in SB.ways(s)) or any(walks({"gait": s.get("gait"), **v}) for v in s.get("views") or ())
def onfoot(a, b): return math.dist(a[2:4], b[2:4]) > .45 and A.base(b[1]) not in A.AIRY | A.LOW | A.FREE
def seam(s): return any(len(b) > 5 and abs(b[0] + b[5] - c[0]) < .05 and onfoot(a, b) and onfoot(b, c) for K in (s.get("act") or {}).values() for a, b, c in zip(K, K[1:], K[2:])) or any(seam(v) for v in s.get("views") or ())
def bake(s, kf, traits, lines=(), role=None):
    e = sys._getframe(1).f_globals
    if "FL" in e and not isinstance(e["FL"], SB.Heads): e["FL"] = SB.Heads(e, e["FL"])   # stick_body looks for the engine one step above itself; here that is this file
    if not s.get("mocap"): return _bake[0](s, kf, traits, lines, role)
    ON[0] = True
    try: out, act = _bake[0](s, kf, traits, lines, role)
    finally: ON[0] = False
    for n, F in out.items():
        q = act[n]; R = []
        if not any(w.get("mocap") for w in q.W.values()): continue
        for g, f in enumerate(F):
            w = q.W.get(q.idx(g / 30)); ok = w and w.get("mocap"); R.append((f["on"] if ok and A.base(f["nm"]) not in SMO.BUSY else 0., f["on"] if ok and A.base(f["nm"]) in SMO.BUSY else 0., w if ok else None))
        W, B = (J.smooth([min(1., r[k] * 1.25) for r in R]) for k in (0, 1)); own_ = [i for i, r in enumerate(R) if r[2]]
        if not own_: continue
        for g, f in enumerate(F):
            free, busy = W[g], B[g]
            if free + busy < .002: continue
            w = R[g][2] or R[min(own_, key=lambda i: abs(i - g))][2]; G = w["g"]; t = g / 30; z = q.far(w, t) / w["L"]; v_ = w["D"] / (w["T"] - w["in_"] / 2 - w["out"] / 2) / w["k"]; big = clamp(v_ / 1.4, .7, 1.25) * (s.get("armk") or {}).get(n, 1.)
            V, X = ([math.cos(PI * (z + G[1] + d - (j == w["lead"]))) for j in (0, 1)] for d in (.06, -.10))   # how far in front each LEG is; the forearm comes a moment later
            both = free + busy; p = dict(f["p"]); hi, lo = w["mocap"]; b0 = 1 - G[1]; at = b0 + (G[2] - b0) * WALK["when"]
            h = list(p["hip"]); h[2] = mix(h[2], (hi + lo) / 2 - (hi - lo) / 2 * math.cos(2 * PI * (z - at)), min(1., both)); m = SMO.legs_reach(h, p["lean"], p["feet"], p["toe"]) - .001; d_ = h[2] - m + .010; h[2] = h[2] if d_ < 0 else m - .010 * math.exp(-d_ / .010); p["hip"] = tuple(h)
            p["tw"] = mix(p["tw"], q.pose(t)[0]["tw"] + WALK["turn"] * big * (V[0] - V[1]) / 2 * mix(.3, 1, free / (free + busy)), min(1., free + busy))
            if free > .002:
                say = [0., 0.]
                for l in lines:   # who speaks while walking keeps his small beat of one hand
                    if role and l["r"] == role(n) and len(l["env"]):
                        j = s["f0"] + g - l["say"]
                        if 0 <= j < l["n"]: say[int(l["say"]) % 2] = l["env"][min(int(j), len(l["env"]) - 1)]
                old = p.get("arm"); own = []
                for i in (0, 1): v, x = V[1 - i] * big, X[1 - i] * big; own.append((WALK["mid"] + WALK["arm"] * v - .5 * p["lean"] + .25 * say[i], WALK["elbow"] + WALK["elbow_front"] * x + .9 * say[i], WALK["out"], WALK["fore"] - .10 * x, free, *p["hands"][i]))
                p["arm"] = tuple(own); p = J.aimed(p); p.pop("arm")
                if old: p["arm"] = tuple((*o[:5], *p["hands"][i]) for i, o in enumerate(old))   # a run in the same scene: its arms go on top of these, with their own weight
            f["p"] = p
        for g in own_:   # a run follows at once: the shoulders go over in 5 ticks, without the jump the old walk's big turn made there
            if g + 1 in own_ or g + 6 > len(F) or not q.W.get(q.idx((g + 1) / 30)) or q.W[q.idx((g + 1) / 30)].get("mocap"): continue
            x, y = F[g]["p"]["tw"], F[g + 5]["p"]["tw"]
            for j in range(1, 5): F[g + j]["p"] = {**F[g + j]["p"], "tw": mix(x, y, ss(j / 5))}
    return out, act
_bake = [None]
def on(film, walk=None):
    WALK.update(walk or {})
    if SMO.bake is not bake: _bake[0] = SMO.bake; SMO.bake = bake
    for s in film["SHOTS"]:
        if walks(s) or seam(s): s.setdefault("mocap", VER + str(sorted((walk or {}).items())))
