"""Running arms that cannot bend the wrong way, and a scarf that cannot go through the head.
Switch it on at the END of a film's shots.py:   import stick_joints; stick_joints.on(SHOTS)
Why it exists: stick_motion.py moved the hands of a runner around one fixed point in front of the hips. When the body leaned forward the shoulders left that point behind, the arm was stretched
backwards, and the side to which the elbow bends was no longer defined, so it flipped. Here an arm is turned at the shoulder and at the elbow like a real one: the elbow angle is a number between two limits, so it can only close forwards.
Only scenes in which somebody runs get the field joints=; only those are drawn again. The checks are in stick_jointcheck.py, so that a change there costs no render.
CAREFUL: this file is part of the look of a scene. Any change in it draws the running scenes of every film that uses it again."""
import hashlib, math, sys
from mathutils import Matrix, Quaternion, Vector
from toonrig import clamp, mix, ss
import stick_acts as A, stick_motion as SMO, stick_people as SP
PI = math.pi; VER = hashlib.sha1(open(__file__, "rb").read()).hexdigest()[:10]; RUNS = ("run", "sprint")
#            upper arm: middle, swing   elbow: middle, + in front, + at both ends   shoulders turn   (radians; 0 = hangs down, + = forwards)
ARMS = dict(run=(-.06, .62, 1.42, .10, .16, .20), sprint=(-.08, .80, 1.30, .14, .26, .27))
LIMIT = dict(shoulder=(-1.35, 1.25), elbow=(.45, 2.25))   # an arm never leaves these while running
def runs(s):
    """does somebody run in this scene?"""
    for n, K in (s.get("act") or {}).items():
        g = (s.get("gait") or {}).get(n)
        for i in range(1, len(K)):
            a, b = K[i - 1], K[i]; D = math.dist(a[2:4], b[2:4]); q = g.get(i) if isinstance(g, dict) else g
            if D > .45 and (q in RUNS or (not q and D / (b[5] if len(b) > 5 else .3) >= 2.0)): return True
    return any(runs({"gait": s.get("gait"), **v}) for v in s.get("views") or ())
def shoulders(p):
    """where both shoulders are; the same sums as in stick_people.Stick.bones"""
    lean, side = p.get("lean", 0), p.get("side", 0); up = Vector((math.sin(lean), math.sin(side), math.cos(lean))).normalized(); hip = Vector(p["hip"]); fw = Vector((math.cos(lean), 0, -math.sin(lean))); fw = (fw - up * fw.dot(up)).normalized()
    q0 = Matrix((fw, up.cross(fw), up)).transposed().to_quaternion(); neck = hip + up * SP.SPINE; b = hip + up * .33 + fw * (-.050 * p.get("curl", 0) - .014 * clamp(lean, -1.2, 1.2) * 2); c = Quaternion(up, p.get("tw", 0)) @ (up.rotation_difference((neck - b).normalized()) @ q0)
    return [neck + c @ Vector((0, sy * SP.SHY, SP.SHZ - SP.SPINE)) for sy in (1, -1)]
def aimed(p):
    """the arms of a runner, worked out from where his shoulders really are now"""
    H, E, S = list(p["hands"]), list(p.get("el") or [A.elbow(h) for h in p["hands"]]), shoulders(p); AL = p.get("al", (1, 1))
    for i, (a, f, ab, fl, w, *h) in enumerate(p["arm"]):
        w *= 1 - ss((math.dist(H[i], h) - .02) / .10)   # somebody else moved this hand on purpose (cling, a jump): leave it there
        if w < .002: continue
        sy = 1 - 2 * i; a = clamp(a, *LIMIT["shoulder"]); f = clamp(f, *LIMIT["elbow"]); u = Vector((math.sin(a) * math.cos(ab), sy * math.sin(ab), -math.cos(a) * math.cos(ab))); v = Vector((math.sin(a + f) * math.cos(fl), sy * math.sin(fl), -math.cos(a + f) * math.cos(fl)))
        el = u * SP.UA * AL[i]; ha = el + v * SP.FA * AL[i]; d = ha.normalized(); o = (el - d * el.dot(d)).normalized(); e = Vector(E[i]).normalized().lerp(Vector((o.x, sy * o.y, o.z)), w); E[i] = tuple(e); H[i] = tuple(mix(x, y, w) for x, y in zip(H[i], S[i] + ha))
    return dict(p, hands=H, el=E)
def smooth(X):
    K = (1, 2, 3, 2, 1); N = len(X); return [sum(k * X[clamp(i + j - 2, 0, N - 1)] for j, k in enumerate(K)) / 9 for i in range(N)]
_bake, _mixp, _bones, _prep = SMO.bake, A.mixp, SP.Stick.bones, SP.Stick.prep
def bake(s, *a, **k):
    out, act = _bake(s, *a, **k)
    if not s.get("joints"): return out, act
    for n, F in out.items():
        q = act[n]; R = []; last = None
        for g, f in enumerate(F):
            t = g / 30; w = q.W.get(q.idx(t)); on = f["on"] if w and w["name"] in RUNS and A.base(f["nm"]) not in SMO.BUSY else 0.
            if w and w["name"] in RUNS:
                z = q.far(w, t) / w["L"]; V = [math.cos(PI * (z + .72 - (1 if j == w["lead"] else 0))) for j in (0, 1)]; X = [math.cos(PI * (z + .66- (1 if j == w["lead"] else 0))) for j in (0, 1)]; last = (w["name"], V, X)   # how far forward each KNEE is (it is in front about .3 step before the foot is); the forearm follows a moment later than the upper arm
            R.append((on, last))
        W = smooth([min(1., r[0] * 1.25) for r in R]); first = next((r[1] for r in R if r[1]), None)
        for g, f in enumerate(F):
            nm, V, X = R[g][1] or first or ("run", (0, 0), (0, 0)); w = W[g]; m, sw, e0, e1, e2, tw = ARMS[nm]; p = f["p"]; k_ = (s.get("armk") or {}).get(n, 1.); arm = []
            for i in (0, 1): v, x = V[1 - i] * k_, X[1 - i] * k_; arm.append((m + sw * v - .35 * p["lean"], e0 + e1 * x + e2 * x * x, .33 - .04 * v, mix(.10, -.27,ss((x + 1) / 2)), w))   # the arm goes with the OTHER leg; in front the hand comes inwards, behind it passes outside the hip
            p = dict(p); p["tw"] = mix(p["tw"], q.pose(g / 30)[0]["tw"] + tw * (V[0] - V[1]) / 2 * k_, w); p["arm"] = tuple((*c, *p["hands"][i]) for i, c in enumerate(arm)); p = aimed(p); p["arm"] = tuple((*c, *p["hands"][i]) for i, c in enumerate(arm)); f["p"] = p
    return out, act
def mixp(a, b, t):
    """slow motion must not lose the arms"""
    o = _mixp(a, b, t)
    if t not in (0, 1) and (a.get("arm") or b.get("arm")): x, y = a.get("arm") or tuple((*c[:4], 0., *c[5:]) for c in b["arm"]), b.get("arm") or tuple((*c[:4], 0., *c[5:]) for c in a["arm"]); o["arm"] = tuple(tuple(mix(p, q, t) for p, q in zip(m, n)) for m, n in zip(x, y))
    return o
def bones(s, root, p, m): return _bones(s, root, aimed(p) if p.get("arm") else p, m)
def prep(s, frames, *a, **k):
    """the scarf, belt and headband ends stay outside the head and the back"""
    fix = s.tails and any(p.get("arm") for _, p in frames); early = None
    if fix and len(frames) > 2:   # who is already running when the scene starts was running before it: otherwise the cloth stands still for a moment and then whips over the head
        v = frames[1][0].translation - frames[0][0].translation
        if .02 < v.length < .5: n = 45; _prep(s, [(Matrix.Translation(v * (g - n)) @ frames[0][0], frames[0][1]) for g in range(n)] + list(frames), *a, **k); early = [T[n:] for T in s.TL]
    _prep(s, frames, *a, **k)
    if not fix: return
    if early: s.TL = early
    for g, (root, p) in enumerate(frames):
        W = s.bones(root, p, s.sim[g]); z = root.to_scale().x; S, hip, neck = W["J"][2], W["J"][3].translation, W["J"][4]; a, b = S @ hip, S @ neck; ab = b - a; hd = W["HD"].translation; back = root.to_3x3().normalized() @ Vector((-1, 0, 0))
        for T, (key, _a, ln, _w) in zip(s.TL, s.tails):
            if key in ("scarf", "band"):   # it streams behind him: every piece points backwards and hardly up, so it can neither wrap around the face nor climb over the head
                C = T[g]; sg = ln * z / (len(C) - 1); P = [C[0].copy()]
                for j in range(1, len(C)): d = (C[j] - C[j - 1]) / sg; f = d.dot(back); d += back * (max(f, .34 - .06 * min(1., abs(d.z))) - f); d.z = min(d.z, .10); P.append(P[-1] + d.normalized() * sg)
                T[g] = P
            for j in range(1, len(T[g])):
                c = T[g][j]; near = min(1., j / 3); q = a + ab * clamp((c - a).dot(ab) / ab.length_squared); r = .135 * z * near; d = c - q
                if d.length < r: c = q + (d + back * .02).normalized() * r
                d = c - hd; r = (s.HR + .035) * z * mix(.8, 1., near)
                if d.length < r: c = hd + (d + back * .02).normalized() * r
                T[g][j] = c
def on(shots, check=True):
    """switch it on for the scenes of this film in which somebody runs"""
    SMO.bake = bake; A.mixp = mixp; SP.Stick.bones = bones; SP.Stick.prep = prep
    for s in shots:
        if runs(s): s.setdefault("joints", VER)
    if check: import stick_jointcheck; stick_jointcheck.hook()
