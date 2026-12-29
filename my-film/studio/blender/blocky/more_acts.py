"""Movements that need more than a pose of motion.py: swimming, being carried by water, lying, falling flat, covering the face, both arms straight up.  Part of more.py.
engine.py loads this file by itself when the world.py of a film says  import more . Films without that line never see it. Only for the classic body.
  add(PO)               the new names, and better versions of facepalm, lie, flop and sprawl
  post(s, n, o, G)      called at the end of engine.frames(): changes root and pose of the ticks that belong to such a movement. o = [(root, pose)], one for each tick
Everything is a pure function of the scene and its time.  Space of the numbers below: the standing person before SIZE, x forward, y to their left, z up, metres: soles 0, hips .94, shoulders y +-.705 z 1.64, a hand reaches .60 from the shoulder.
SWIM   the root is the path of the keys (even speed, no steps), the height comes from the water of the scene (fx k="water", with its waves).  scene key deep={person: metres or [(second, metres)]} = under the surface
FLOOR  the person falls over the edge of the feet: the feet stay at the place of the key, the body then lies 2 m (times SIZE) in front of it (flop) or behind it (lie, sprawl)"""
import math
from mathutils import Matrix, Quaternion, Vector
import classic as CL, motion, people
from classic import U, ARM, HX
from storykit import P, clamp, mix, ss
PI = math.pi; TR = Matrix.Translation; RX, RY, RZ = people.RX, people.RY, people.RZ; SH = (0, .705, 1.642); H = .94
SWIM = ("swim", "swimb", "tread", "swept", "floatback"); FLOOR = dict(lie=-1, sprawl=-1, flop=1); UPRIGHT = ("facepalm", "facehide", "armsup"); ALL = {*SWIM, *FLOOR, *UPRIGHT}; FEELS = dict(swept="scared", flop="cry", sprawl="shocked", lie="asleep", facepalm="embarrassed", facehide="cry", armsup="grin", floatback="relieved", swim="determined", swimb="neutral", tread="worried")
def add(po):
    for n in ALL: po[n] = P(**{k: v for k, v in people.FEEL.get(FEELS[n], {}).items() if k in ("brow", "open", "wide", "smile")})   # for motion.py these are a quiet standing person: the rest happens in post()
    motion.BUSY.update(ALL); motion.AIR.update(SWIM); CL.ClassicBlock.set = _set
    for n in ALL: CL._OF[n] = FEELS[n]
name = lambda k: k[1][1:].split(">")[0] if k[1].startswith("~") else k[1]
def two(f): return [f(0, 1), f(1, -1)]
def loop(K, u):
    """K = [(0..1, value), ...] played round and round, softly"""
    u %= 1.
    for a, b in zip(K, K[1:]):
        if a[0] <= u <= b[0]: e = ss((u - a[0]) / (b[0] - a[0])); return tuple(mix(x, y, e) for x, y in zip(a[1], b[1])) if isinstance(a[1], tuple) else mix(a[1], b[1], e)
    return K[-1][1]
# ------------------------------------------------------------------ the movements: what differs from the standing pose.  t = second of the scene, tau = seconds since the key, c = numbers of this key
def swim(t, tau, c):
    f = clamp(.50 + .34 * c["v"], .62, 1.35); a = 2 * PI * f * t + c["ph"]; q = [a + PI * i for i in (0, 1)]; th = [v + .35 * math.cos(v) for v in q]; up = [max(0, -math.sin(v)) for v in th]; r = [.62 - .12 * v for v in up]
    return dict(hands=two(lambda i, y: (r[i] * math.sin(th[i]), y * (.72 + .12 * up[i]), SH[2] + r[i] * math.cos(th[i]))), el=[(-1., .5, .1)] * 2, feet=two(lambda i, y: (.21 * math.sin(2 * PI * 2.3 * t + PI * i), y * .25, .06)), toe=(1.0, 1.0), nod=-1.45, yaw=c["cam"] * (.34 + .30 * math.sin(a * .5)), pitch=1.40, roll=.30 * math.sin(q[1]), at=1.2, dep=-.03)
def swimb(t, tau, c):
    u = t / clamp(1.9 - .3 * c["v"], 1.2, 1.9) + c["ph"]; h = loop([(0, (0., .27, 2.20)), (.28, (0., .27, 2.20)), (.58, (.14, 1.22, 1.78)), (.78, (.44, .34, 1.46)), (1, (0., .27, 2.20))], u); f = loop([(0, (0., .24, .0)), (.52, (0., .24, .0)), (.80, (-.24, .40, .42)), (.92, (-.05, .62, .16)), (1, (0., .24, .0))], u)
    return dict(hands=two(lambda i, y: (h[0], y * h[1], h[2])), el=[(-.3, 1., 0.)] * 2, feet=two(lambda i, y: (f[0], y * f[1], f[2])), toe=(.9, .9), nod=-1.15 - .25 * loop([(0, 0.), (.45, 0.), (.72, 1.), (1, 0.)], u), yaw=0., pitch=1.40 - .20 * loop([(0, 0.), (.45, 0.), (.72, 1.), (1, 0.)], u), roll=0., at=1.2, dep=.06)
def tread(t, tau, c):
    a = 2 * PI * .85 * t + c["ph"]; b = 2 * PI * 1.25 * t
    return dict(hands=two(lambda i, y: (.30 + .16 * math.cos(a), y * (1.02 + .22 * math.sin(a)), 1.60 + .07 * math.sin(a * 2 + 1))), el=[(-.3, .8, -.6)] * 2, feet=two(lambda i, y: (.24 * math.cos(b + PI * i), y * .30, .16 + .12 * math.sin(b + PI * i))), toe=(.5, .5), nod=-.10, pitch=.12 + .05 * math.sin(a), roll=.05 * math.sin(a * .5), at=1.62, dep=.05 * math.sin(a))
def swept(t, tau, c):
    a = 2 * PI * 1.35 * t + c["ph"]; w = math.sin(1.7 * t + c["ph"]); dip = max(0, math.sin(2.1 * t + c["ph"] * 1.7)) ** 5
    return dict(hands=two(lambda i, y: (.16 + .26 * math.cos(a + PI * i), y * (.92 + .16 * math.cos(a + PI * i + 1)), 1.92 + .30 * math.sin(a + PI * i))), el=[(-.4, 1., -.3)] * 2, feet=two(lambda i, y: (.30 * math.sin(a * .8 + PI * i) + .10, y * .34, .16 + .12 * math.cos(a * .8 + PI * i))), toe=(.4, .4), nod=-.25 + .2 * w, tilt=.25 * math.sin(2.3 * t), yaw=.35 * math.sin(1.1 * t + 1), pitch=-.55 + .38 * w, roll=.0, side=.42 * math.sin(1.25 * t + c["ph"]), spin=.55 * math.sin(.9 * t + c["ph"]), at=1.60, dep=.02 + .42 * dip)
def floatback(t, tau, c):
    a = 1.5 * t + c["ph"]; return dict(hands=two(lambda i, y: (.02, y * (1.20 + .05 * math.sin(a)), 1.60 + .16 * math.sin(a))), el=[(-.3, 1., 0.)] * 2, feet=two(lambda i, y: (.05 * math.sin(a * 1.6 + PI * i), y * .32, .02)), toe=(.7, .7), nod=.10, yaw=0., pitch=-1.47, roll=.05 * math.sin(a * .7), at=1.2, dep=.04)
def lie(t, tau, c): b = math.sin(1.7 * t + c["ph"]); return dict(hands=two(lambda i, y: (.02, y * .80, 1.05 + .01 * b)), el=[(-.5, 1., 0.)] * 2, feet=two(lambda i, y: (0., y * .27, 0.)), toe=(.25, .25), nod=.10 + .03 * b, yaw=.20 * c["cam"], tilt=0., pitch=-PI / 2)
def sprawl(t, tau, c): b = math.sin(1.7 * t + c["ph"]); return dict(hands=two(lambda i, y: (.02, y * (1.17, 1.24)[i], (2.02, 1.72)[i])), el=[(-.3, 1., .3)] * 2, feet=two(lambda i, y: (0., y * (.50, .62)[i], .10)), toe=(.25, .25), nod=.14 + .03 * b, yaw=.25 * c["cam"], tilt=.10, pitch=-PI / 2)
def flop(t, tau, c): w = ss(1 - (tau - c["tr"]) / .5) if tau > c["tr"] else 1.; return dict(hands=two(lambda i, y: (-.30 * w * (tau > .06), y * (.98, 1.16)[i], (2.10, 1.86)[i])), el=[(-.3, 1., .3)] * 2, feet=two(lambda i, y: (0., y * (.30, .38)[i], .02)), toe=(.0, .0), nod=0., yaw=1.30 * c["cam"], tilt=0., pitch=PI / 2)
def facepalm(t, tau, c): b = math.sin(2 * PI * .9 * t); return dict(tw=.34, lean=.17, nod=.58, yaw=-.08 + .07 * b, tilt=.06, palm=(0., 1.), hands=[(.03, .80, 1.04), (.42, -.25, 1.9)])
def facehide(t, tau, c): b = abs(math.sin(2 * PI * 1.15 * t)) ** 3; return dict(tw=0., lean=.26 + .03 * b, nod=.62 + .07 * b, yaw=0., tilt=.03 * math.sin(2.1 * t), palm=(1., 1.), hands=two(lambda i, y: (.45, y * .3, 1.85)), up=-.03 * (1 - b))
def armsup(t, tau, c): b = math.sin(2 * PI * 1.5 * t); return dict(tw=.05 * b, lean=-.05, nod=-.14, tilt=.05 * b, hands=two(lambda i, y: (.05, y * .84, 2.22)), el=[(-.3, 1., .3)] * 2, up=.035 * abs(b), lift=(1., 1.), wave=.10 * b)
MOVE = dict(swim=swim, swimb=swimb, tread=tread, swept=swept, floatback=floatback, lie=lie, sprawl=sprawl, flop=flop, facepalm=facepalm, facehide=facehide, armsup=armsup)
KEYS = ("hands", "feet", "el", "hip", "lean", "side", "tw", "yaw", "nod", "tilt", "toe", "fy", "palm", "aq", "lift", "wave")
def lerp(a, b, e): return mix(a, b, e) if isinstance(a, (int, float)) else [lerp(x, y, e) for x, y in zip(a, b)]
def fx_():
    """fxmore.py, loaded late (it needs shots.py). Its water learns to flow: flow=(x, y) metres a second carries the small waves along, the big ones keep their own way"""
    import fxmore
    if not hasattr(fxmore, "still"):
        fxmore.still = fxmore.rise
        def rise(e, x, y, t, small=1.):
            if "flow" not in e: return fxmore.still(e, x, y, t, small)
            vx, vy = e["flow"]; z, f, lx, ly = fxmore.still(dict(e, chop=0.), x, y, t, small); return z + fxmore.still(dict(e, wave=()), x - vx * t, y - vy * t, t, small)[0] - fxmore.level(e, t), f, lx, ly
        fxmore.rise = rise
    return fxmore
def water(s): return next((e for e in s.get("fx") or () if e["k"] == "water"), None)
def build(nm, m, p, t, tau, e, c, s, n, G):
    """-> root, numbers of the pose, for one tick. m, p: the standing person of motion.py at this tick"""
    d = MOVE[nm](t, tau, c); q = dict(p); up = d.pop("up", 0.); hx, hy, hz = p["hip"]
    if nm in UPRIGHT: q.update(d); q["hip"] = (hx, hy, hz + up); q.setdefault("palm", (0., 0.)); q.setdefault("lift", (0., 0.)); q.setdefault("wave", 0.); return m, dict(q, aq=0.)
    q.update(hip=(0., 0., H), lean=0., side=0., tw=0., tilt=0., fy=(0., 0.), palm=(0., 0.), lift=(0., 0.), wave=0., aq=0.); pitch, roll, side, spin, at, dep = (d.pop(k, 0.) for k in ("pitch", "roll", "side", "spin", "at", "dep")); q.update(d); loc, rot, sca = m.decompose(); k = sca.x
    if nm in FLOOR:
        fall = c["tr"] > .01; u = clamp(tau / c["tr"]) if fall else 1.; a = u ** 2.1; b = tau - c["tr"]; bo = .085 * abs(math.sin(PI * b / .20)) * math.exp(-b * 6.5) if fall and b > 0 else 0.; piv = TR((math.copysign(.235, pitch), 0, 0)); return m @ piv @ RY(pitch * (a - bo)) @ piv.inverted(), q
    E = water(s); fw = rot @ Vector((1, 0, 0)); x, y = loc.x, loc.y; z = loc.z + .9 * k; sl = 0.
    if E:
        import numpy as np; fxmore = fx_()
        w = .75 * k; X = np.array([x, x + fw.x * w, x - fw.x * w, x - fw.y * w * .6, x + fw.y * w * .6]); Y = np.array([y, y + fw.y * w, y - fw.y * w, y + fw.x * w * .6, y - fw.x * w * .6]); Z, _, lx, ly = fxmore.rise(E, X, Y, t); z = float(Z[0] * .4 + (Z[1] + Z[2]) * .3); sl = math.atan2(float(Z[1] - Z[2]), 2 * w); side += .6 * math.atan2(float(Z[3] - Z[4]), 1.2 * w); x += .6 * float(lx[0]); y += .6 * float(ly[0])
    dv = G["kv"]((s.get("deep") or {}).get(n), t); q["aq"] = 1. - ss(dv / .5); flat = abs(math.sin(pitch)); z -= dep * k * (1 - .8 * ss(dv / .5)) + dv; att = RY(-clamp(sl, -.7, .7) * (.35 + .5 * flat)); M = TR((x, y, z)) @ rot.to_matrix().to_4x4() @ RZ(spin) @ att @ RX(clamp(side, -.7, .7)) @ RY(pitch) @ RZ(roll) @ Matrix.Scale(k, 4) @ TR((0, 0, -at)); I = M.inverted().to_3x3(); F = []
    for f in q["feet"]: low = loc.z + .03 - (M @ Vector(f)).z; F.append(tuple(Vector(f) + I @ Vector((0, 0, low))) if low > 0 else f)   # in shallow water the legs are pulled up, no foot goes into the ground
    return M, dict(q, feet=F)
def blend(A, B, e):
    if e <= 0: return A
    if e >= 1: return B
    (m0, p0), (m1, p1) = A, B; l0, r0, s0 = m0.decompose(); l1, r1, s1 = m1.decompose(); p = dict(p1); [p.__setitem__(k, lerp(p0.get(k, IDL[k]), p1.get(k, IDL[k]), e)) for k in KEYS]; h = Vector((0, 0, H)); a, b = m0 @ h, m1 @ h; M = Matrix.LocRotScale(Vector(), r0.slerp(r1, e), s0.lerp(s1, e)); return TR(a.lerp(b, e) - M @ h) @ M, p   # around the hips, so nobody shrinks through the floor
IDL = dict(hands=[(.05, .75, 1.05), (.05, -.75, 1.05)], feet=[(0, .24, 0), (0, -.24, 0)], el=[(-.95, .2, -.3)] * 2, hip=(0, 0, H), lean=0., side=0., tw=0., yaw=0., nod=0., tilt=0., toe=(0., 0.), fy=(0., 0.), palm=(0., 0.), aq=0., lift=(0., 0.), wave=0.)
def post(s, n, o, G):
    K = s["act"][n]
    if n not in s["ride"] and any(name(k) in ALL for k in K): o = _moves(s, n, o, K, G)
    for e in s.get("fx") or ():   # who breaks into blocks stands still from that moment on; who is put together stands still until it is done
        if e["k"] == "dissolve" and e["who"] == n: t = e.get("t", 0); back = e.get("back"); g0 = clamp(math.ceil((t + (e.get("dur", 1.3) + .5 if back else 0)) * 30), 0, len(o) - 1); o = [o[max(g, g0) if back else min(g, g0)] for g in range(len(o))]
    return o
def _moves(s, n, o, K, G):
    ph = sum(map(ord, n)) * .7 + s["ph"]; C = []; out, W = [], []
    for i, k in enumerate(K):
        tr = (k[5] if len(k) > 5 else .3) if i else 0.; D = math.dist(k[2:4], K[i - 1][2:4]) if i else 0.; g = clamp(round((k[0] + tr) * 30), 0, len(o) - 1); m = o[g][0]; cm = Vector(G["campose"](s, s["f0"] + g)[0]); v = m.to_3x3().inverted() @ (cm - m.translation); C.append(dict(tr=max(tr, .34) if i and name(k) in FLOOR else tr, v=D / tr if tr > .05 and D > .3 else 0., ph=ph, cam=1. if v.y >= 0 else -1.))
    def state(i, g):
        t = g / 30; k = K[i]; nm = name(k); c = C[i]; tau = t - k[0]; m, p = o[g]; S = build(nm, m, p, t, tau, 1., c, s, n, G) if nm in ALL else (m, p); w = 1. if nm in ALL else 0.
        if not i: return S, w
        pv = name(K[i - 1]); d = min(c["tr"], .18 if pv in UPRIGHT or pv not in ALL else .4) if nm in FLOOR else min(max(c["tr"], .1), .45); e = ss(tau / d) if d > .01 else 1.   # how fast the arms and the body get into the new movement
        if e >= 1 or (nm not in ALL and pv not in ALL and not any(name(q) in ALL for q in K[:i])): return S, w
        A, w0 = state(i - 1, g); return blend(A, S, e), max(w * e, w0 * (1 - e))
    for g in range(len(o)):
        i = max([j for j, k in enumerate(K) if k[0] <= g / 30] or [0]); S, w = state(i, g); out.append((S[0], dict(S[1], palm=tuple(S[1].get("palm", (0., 0.))), lift=tuple(S[1].get("lift", (0., 0.))), wave=S[1].get("wave", 0.), aq=S[1].get("aq", 0.)))); W.append(w)
    F = G["follow_through"](out, .55); return [(m, p if w <= 0 else dict(p, hands=[tuple(mix(a, b, w) for a, b in zip(x, y)) for x, y in zip(p["hands"], f["hands"])], **{k: mix(p[k], f[k], w) for k in ("lean", "nod", "tilt")})) for (m, p), (_, f), w in zip(out, F, W)]
# ------------------------------------------------------------------ own arms: a hand on the face (palm) and arms straight up (lift).  The real arm ends .3 m before the face and reaches only the height of the hair: the shoulder gives way and the arm gets a little longer (at most 1.22)
_old = CL.ClassicBlock.set
def _set(s, i, cam, tgt):
    _old(s, i, cam, tgt); W, V = s.p.get("palm") or (0, 0), s.p.get("lift") or (0, 0)
    if max(*W, *V) <= 0: return
    S = s.arm.matrix_world @ s.W0i; I = S.inverted(); C = I @ s.ob["chest"].matrix_world; C3 = C.to_3x3(); h = I @ s.HD; both = min(W); R = sum(ARM) * U + .047
    for j, (sd, sy) in enumerate(CL.SIDES):
        up = V[j] > W[j]; w = max(W[j], V[j])
        if w <= 0: continue
        a0, e0, h0 = (I @ q.translation for q in (s.ob["arm1" + sd].matrix_world, s.ob["arm2" + sd].matrix_world, s.HM[j]))
        if up: a1 = C @ Vector((0, sy * 1.49 * U, 1.62 * U)); d = C3 @ Vector((.06, sy * .22 + s.p.get("wave", 0.), 1)); d.normalize(); q = 1.20; t1 = a1 + d * R * q; pole = C3 @ Vector((-.3, sy, .1))
        else: a1 = C @ Vector((.20, sy * .60, 1.52 * U)); t1 = h @ Vector((HX + .19, sy * mix(.05, .22, both), mix(.02, -.02, both))); d = (t1 - a1).normalized(); q = clamp((t1 - a1).length / (R * .97), 1., 1.22); pole = C3 @ Vector((.25, sy * .9, -.75))
        k1, e1 = CL.ik(a1, t1 - d * .047, ARM[0] * U * q, ARM[1] * U * q, pole); a, k, e = a0.lerp(a1, w), e0.lerp(k1, w), h0.lerp(e1, w); nrm = (e - a).cross(pole); nrm = nrm.normalized() if nrm.length > 1e-4 else Vector((0, 1, 0)); l1, l2 = (k - a).length / (ARM[0] * U), (e - k).length / (ARM[1] * U); M1, M2 = CL.limbm(a, k, nrm), CL.limbm(k, e, nrm); HN = TR(e) @ M2.to_quaternion().to_matrix().to_4x4()
        s.bone("Upperarm." + sd, M1 @ Matrix.Diagonal((1, 1, l1, 1))); s.bone("Lowerarm." + sd, M2 @ Matrix.Diagonal((1, 1, l2, 1))); s.bone("Hand." + sd, HN); s.HM[j] = S @ HN; s.hw[j] = s.HM[j] @ Vector((0, 0, -.08)); s.ob["arm1" + sd].matrix_world = S @ M1; s.ob["arm2" + sd].matrix_world = S @ M2; s.miss[j] = 0.
