"""Running arms that cannot bend the wrong way, for Normal and Roblox films (Stickman has stick_body.py).
The LAST line of a film's shots.py:   import run_arms; run_arms.on(globals())
Why: the engines move the hands of a runner around one fixed point in front of the hips. When the body leans forward the shoulders leave that point behind, the arm is stretched backwards and the elbow flips.
Here every arm is turned at the shoulder and at the elbow like a real one: it goes with the OTHER leg, and the elbow angle stays between two limits, so it can only close forwards.
Only scenes where somebody runs or changes place fast get the field runarms=, so only those are drawn again (measured: 12 of 37 and 8 of 25). The engine files stay as they are.
CAREFUL: this file is part of the look of these scenes. A change in it draws them again in every film that uses it."""
import hashlib, math, sys
from mathutils import Quaternion, Vector
from toonrig import clamp, mix, ss
import motion
VER = hashlib.sha1(open(__file__, "rb").read()).hexdigest()[:10]; L1, L2 = .31, .30
UPPER, SWING, ELBOW, MORE = -.18, .70, 1.42, .16      # radians: middle of the upper arm (0 hangs down, + forwards), how far it swings, elbow, how much more it closes in front
def arms(p, V, w):
    """p: pose, V: how far forward each arm is (-1..1), w: how much of a run this moment is"""
    if w < .002: return p
    ln, sd = p.get("lean", 0), p.get("side", 0); up = Vector((math.sin(ln), math.sin(sd), math.cos(ln))).normalized(); neck = Vector(p["hip"]) + up * .5; q = Quaternion((0, 0, 1), p.get("tw", 0)); E0 = p.get("el") or [motion.elbow(h) for h in p["hands"]]; H, E = [], []
    for i, sy in enumerate((1, -1)):
        a = UPPER + SWING * V[i] - .35 * ln; f = clamp(ELBOW + MORE * V[i], .5, 2.2); u = Vector((math.sin(a) * .95, sy * .31, -math.cos(a) * .95)).normalized(); inn = mix(.10, -.22, ss((V[i] + 1) / 2)); v = Vector((math.sin(a + f), sy * inn, -math.cos(a + f))).normalized(); el = u * L1; ha = el + v * L2; d = ha.normalized(); o = (el - d * el.dot(d)).normalized(); S = neck + q @ Vector((0, sy * .215, -.06)); H.append(tuple(mix(x, y, w) for x, y in zip(p["hands"][i], S + ha))); e = Vector(E0[i]).normalized().lerp(Vector((o.x, sy * o.y, o.z)), w); E.append(tuple(e))
    return dict(p, hands=H, el=E)
def runs(s):
    if s.get("run"): return True
    for K in (s.get("act") or {}).values():
        for a, b in zip(K, K[1:]):
            D = math.dist(a[2:4], b[2:4])
            if D > .45 and (b[1].strip("~") in ("run", "runs") or D / (b[5] if len(b) > 5 else .3) > 2.4): return True
    return False
_bake = motion.bake; PI = math.pi
def patch(E):
    """run= : the engine's own run, only its arms are new"""
    old = E.get("runcycle")
    if not old or getattr(old, "arms", 0): return
    def runcycle(p, rn, tr, far):
        q = old(p, rn, tr, far); e = ss((tr - rn[0] + .06) / .12) * ss((rn[1] + .10 - tr) / .12)
        if e <= 0 or not patch.now: return q
        w = 2 * PI * far / 1.9 + .6; return arms(dict(q, hands=p["hands"]), [-math.cos(w + PI * i) for i in (0, 1)], e)
    runcycle.arms = 1; E["runcycle"] = runcycle
patch.now = False
def bake(s, *a, **k):
    f = sys._getframe(1)
    while f and "runcycle" not in f.f_globals: f = f.f_back
    f and patch(f.f_globals); out = _bake(s, *a, **k)
    if not (isinstance(s, dict) and s.get("runarms")): return out
    B = out[0] if isinstance(out, tuple) else out
    for n, F in B.items():
        if n in (s.get("run") or {}): continue   # runcycle comes after this
        v = [0.] + [math.dist((x["x"], x["y"]), (y["x"], y["y"])) * 30 for x, y in zip(F, F[1:])]; v = [sum(v[max(0, g - 3):g + 4]) / len(v[max(0, g - 3):g + 4]) for g in range(len(F))]
        for g, q in enumerate(F):
            if q["nm"] in motion.BUSY or q["nm"] in motion.AIR: continue
            ft = q["p"]["feet"]; w = ss((v[g] - 2.2) / .9); d = clamp((ft[1][0] - ft[0][0]) / .55, -1, 1); q["p"] = arms(q["p"], (d, -d), w)
    return out
def on(film):
    motion.bake = bake; patch.now = True
    for s in film["SHOTS"]:
        if isinstance(s, dict) and runs(s): s["runarms"] = VER
