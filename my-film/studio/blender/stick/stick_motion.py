"""How the stick people get from one key to the next: planted steps, weight, overlap.  bake(shot, ...) -> {person: [dict(p, x, y, z, fa, nm, seated) for every tick]}
The feet are solved in the WORLD: a foot that carries weight stands on one spot until it is lifted, whatever the body does. So it cannot slide; engine.py still measures it.
Gaits (shot field gait={person: "sneak"}, or by speed): walk, run, sprint, sneak, trudge (exhausted), march, limp, heavy (pushing, carrying)."""
import math, random, zlib
from toonrig import clamp, mix, ss
import os, motion, stick_acts as A
PI = math.pi; FPS = 30.; norm = motion.norm
#             step   weight on the foot before / after the body passes (in steps)   lift   up-down   forward lean   arm swing   hip height
GAITS = dict(walk=(.68, .48, .74, .10, .022, .05, .62, .925), run=(1.12, .24, .46, .30, .055, .24, .95, .885), sprint=(1.55, .20, .38, .42, .060, .42, 1.2, .865), sneak=(.50, .55, .78, .16, .015, .34, .30, .80), trudge=(.46, .58, .80, .05, .030, .34, .34, .86), march=(.72, .46, .72, .20, .020, -.02, .80, .930), limp=(.50, .50, .72, .08, .055, .16, .40, .90), heavy=(.44, .62, .82, .07, .012, .0, .0, .84))
HEAVY = {"push", "pushhard", "pushing", "straining", "carryback", "drag", "pull"}; BUSY = {k for k in (*A.POSES, *A.CLIPS)} - {"stand", "ready", "chest", "hunch", "loose", "tired", "slump", "lookup", "lookdown", "bounce", "lounge", "hunched", "still", "calm", "shaky", "tiredstand", "crouched", "lookingup", "breathe", "pant"}   # both hands have work: they do not swing
def legs_reach(hip, lean, feet, toe):
    """how high the hips can be with these feet"""
    z = 9.
    for i, (f, t) in enumerate(zip(feet, toe)):
        if f[2] > .06: continue
        ax, az = (f[0] + .10 - .10 * math.cos(t) + (.088) * math.sin(t), f[2] + .012 + .10 * math.sin(t) + .088 * math.cos(t)) if t > 0 else (f[0] + .10 * math.sin(t), f[2] + .10)
        dx, dy = ax - hip[0], abs(f[1] - hip[1]) - .072; z = min(z, az + .03 + math.sqrt(max(.10, .812 ** 2 - dx * dx - dy * dy)))
    return z
# seconds per step, shortest and longest step. The step time is what the eye knows; the length follows the speed.  walk: MindFrame about .40, Becker .50; run: MindFrame .33, race .28; sprint: Day One .20
STEP = dict(walk=(.46, .46, .84), run=(.31, .78, 1.34), sprint=(.20, 1.15, 1.90))
class Actor:
    def __init__(s, keys, kf, gait=None, tempo=1., own=None):
        s.steps = []
        """keys: (second, name, x, y, degrees[, seconds to get there]);  own(name) turns idle / win / fail into what this trait does"""
        s.K = [(k[0], own(k[1]) if own else k[1], k[2], k[3], math.radians(k[4]), (k[5] if len(k) > 5 else .3)) for k in keys]; s.kf = kf; s.W = {}
        for i in range(1, len(s.K)):
            a, b = s.K[i - 1], s.K[i]; D = math.dist(a[2:4], b[2:4]); nm = A.base(b[1])
            if D > .45 and nm not in A.AIRY and nm not in A.LOW - {"crawl"} and nm not in A.FREE and nm != "crawl":
                k = kf(b[0]); v = D / b[5] / k; name = (gait or {}).get(i) if isinstance(gait, dict) else gait; name = name or ("heavy" if nm in HEAVY else "trudge" if nm in ("tired", "slump") else "walk" if v < 2.0 else "run" if v < 5.2 else "sprint"); g = GAITS[name]; st = clamp(v * STEP[name][0] * tempo, *STEP[name][1:]) * k if name in STEP else g[0] * k * tempo; s.steps = [*s.steps, (name, D / max(1, round(D / st)) / k / v)]
                N = max(1, round(D / st)); flow0 = i - 1 in s.W and abs(a[0] + a[5] - b[0]) < .05; W = s.W[i] = dict(i=i, D=D, N=N, L=D / N, hd=math.atan2(b[3] - a[3], b[2] - a[2]), t0=b[0], T=b[5], g=g, name=name, k=k, in_=0. if flow0 else min(.30 if name != "walk" else .22, b[5] * .3), out=min(.34 if name in ("run", "sprint") else .22, b[5] * .3))
                if flow0: s.W[i - 1]["out"] = 0.
        s.first = {}
        for i, w in s.W.items(): w["lead"] = 0 if (i - 1) in s.W and (s.W[i - 1]["lead"] + s.W[i - 1]["N"]) % 2 == 0 else 1
    def idx(s, t): return max([j for j, k in enumerate(s.K) if k[0] <= t] or [0])
    def far(s, w, t):
        """distance travelled: speeds up, keeps the speed, slows down"""
        T, a, b = w["T"], w["in_"], w["out"]; u = clamp(t - w["t0"], 0, T); v = w["D"] / (T - a / 2 - b / 2)
        return v * u * u / (2 * a) if u < a else v * (u - a / 2) if u < T - b else w["D"] - v * (T - u) ** 2 / (2 * b) if b else v * (u - a / 2)
    def when(s, w, d):
        lo, hi = w["t0"], w["t0"] + w["T"]
        for _ in range(22): m = (lo + hi) / 2; lo, hi = (m, hi) if s.far(w, m) < d else (lo, m)
        return (lo + hi) / 2
    def root(s, t):
        i = s.idx(t); k = s.K[i]
        if not i: return k[2], k[3], k[4]
        a = s.K[i - 1]
        if i in s.W:
            w = s.W[i]; d = s.far(w, t) / w["D"]; e = w["t0"] + w["T"]; back = w["name"] in ("limp", "sneak") and False; hd = w["hd"]; tn = .20 / 1; fa = a[4] + norm(hd - a[4]) * ss((t - k[0] + .04) / .26)
            nxt = i + 1 in s.W and abs(s.K[i + 1][0] - e) < .05; fa = fa if nxt else fa + norm(k[4] - fa) * ss((t - e + .12) / .32); return mix(a[2], k[2], d), mix(a[3], k[3], d), fa
        u = clamp((t - k[0]) / max(k[5], .01)); e = u if A.base(k[1]) in A.AIRY else ss(u); return mix(a[2], k[2], e), mix(a[3], k[3], e), a[4] + norm(k[4] - a[4]) * ss(u)
    def body(s, i, t): return A.pose(s.K[i][1], t - s.K[i][0] - (s.W[i]["T"] - .1 if i in s.W else 0))
    def pose(s, t):
        """the pose without the legs' work: old key fading into the new one"""
        i = s.idx(t); p = s.body(i, t)
        if not i: return p, s.K[i][1]
        k = s.K[i]; tr = k[5]; q = s.body(i - 1, t)
        if i in s.W:
            w = s.W[i]; mv = A.base(k[1]) in BUSY and not A.CLIPS.get(A.base(k[1]), ("", 0))[0] == "once"; u = clamp((t - k[0]) / .25) if mv or w["name"] in ("trudge", "sneak") else clamp((t - k[0] - w["T"] + .20) / .3); return A.mixp(q, p, ss(u)), k[1] if u > .5 else s.K[i - 1][1]
        fast = A.base(k[1]) in A.FAST; u = clamp((t - k[0]) / max(.05, (min(tr, .12) if fast and tr == .3 else tr * .85))); return A.mixp(q, p, ss(u)), k[1] if u > .3 else s.K[i - 1][1]
    def stand(s, i, f, t):
        """where foot f of key i is in the world: x, y, z, yaw, toe"""
        k = s.K[i]; p = s.body(i, t); q = p["feet"][f]; kk = s.kf(t); c, n = math.cos(k[4]), math.sin(k[4]); return k[2] + (c * q[0] - n * q[1]) * kk, k[3] + (n * q[0] + c * q[1]) * kk, q[2] * kk, k[4] + p["fy"][f], p["toe"][f]
    def foot(s, i, f, t):
        """-> (x, y, z, yaw, toe), planted?   worked out from the last key backwards"""
        if i == 0: q = s.stand(0, f, t); return q, q[2] < .01
        k = s.K[i]
        if i in s.W:
            w = s.W[i]; e = w["t0"] + w["T"]; C = w.get(("c", f)) or w.setdefault(("c", f), s.contacts(i, f)); q = C[0]
            for a, b in zip(C, C[1:]):
                if t < a[2]: return s.stay(w, a, t), True
                if t < b[1]:
                    u = (t - a[2]) / (b[1] - a[2]); g = w["g"]; run = w["name"] in ("run", "sprint"); e_ = mix(ss(u), u, .45); long = min(1., math.dist(a[0][:2], b[0][:2]) / w["L"]); h = g[3] * w["k"] * (math.sin(PI * u ** (.72 if run else .85))) * mix(.45, 1, long); A0, B0 = a[0], b[0]
                    toe = mix(a[3], -.20 if not run else -.05, ss(u / .8)) + (.75 * math.sin(PI * clamp(u / .75)) if run else .0); return (mix(A0[0], B0[0], e_), mix(A0[1], B0[1], e_), mix(A0[2], B0[2], e_) + h, A0[3] + norm(B0[3] - A0[3]) * e_, toe * (1 - ss((u - .9) / .1) * (b is C[-1]))), False
            q = s.stand(i, f, t); l = C[-1]; u = ss((t - l[1]) / .2) if math.dist(l[0][:3], q[:3]) > .02 else 1; return tuple(mix(x, y, u) for x, y in zip((*l[0][:3], l[0][3], 0.), (*q[:3], l[0][3] + norm(q[3] - l[0][3]), q[4]))), q[2] < .01
        a, _ = s.foot(i - 1, f, t); b = s.stand(i, f, t); nm = A.base(k[1])
        if nm in A.AIRY or A.base(s.K[i - 1][1]) in A.AIRY or nm in A.FREE or A.base(s.K[i - 1][1]) in A.FREE: u = ss((t - k[0]) / max(.06, k[5])); return tuple(mix(x, y, u) for x, y in zip(a, (*b[:3], a[3] + norm(b[3] - a[3]), b[4]))), False
        r = s.stand(i, f, k[0] + .3); d0 = math.dist(s.foot(i - 1, 0, k[0])[0][:2], s.stand(i, 0, k[0] + .3)[:2]); d1 = math.dist(s.foot(i - 1, 1, k[0])[0][:2], s.stand(i, 1, k[0] + .3)[:2]); far = (d0, d1)[f]; T = clamp(k[5] * .62, .10, .24) if nm not in A.FAST else .10; t0 = k[0] + (0 if far >= (d0, d1)[1 - f] and (far > (d0, d1)[1 - f] or f == 0) else T * .75 * (min(d0, d1) > .05)); u = clamp((t - t0) / T); low = nm in A.LOW or A.base(s.K[i - 1][1]) in A.LOW
        if u >= 1: return b, b[2] < .01
        e = ss(u); h = .08 * s.kf(t) * math.sin(PI * u) * min(1, far / .15) * (.45 if low else 1) if far > .03 else 0; return tuple(mix(x, y, e) + (h if j == 2 else 0) for j, (x, y) in enumerate(zip(a, (*b[:3], a[3] + norm(b[3] - a[3]), b[4])))), u <= 0 and a[2] < .01
    def stay(s, w, c, t):
        """the foot stands: only the heel comes up at the end, around the ball of the foot, and the toes go down at the start"""
        (x, y, z, yaw), t1, t2, off, heel = c; n = max(t2 - t1, .02); toe = off * ss((t - t2 + .45 * n) / (.45 * n)) - (.20 * (1 - ss((t - t1) / min(.09, .4 * n))) if heel else 0); return x, y, z, yaw, toe
    def contacts(s, i, f):
        """[((x, y, z, yaw), time it lands, time it leaves, how far the heel is up when it leaves, lands on the heel?), ...] of one foot on this way"""
        w = s.W[i]; a, b = s.K[i - 1], s.K[i]; L, N, D, hd, g, k = w["L"], w["N"], w["D"], w["hd"], w["g"], w["k"]; c, n = math.cos(hd), math.sin(hd); fast = w["name"] in ("run", "sprint"); off = dict(run=1.0, sprint=1.15, trudge=.35, heavy=.6).get(w["name"], .70); wd = (.055 if fast else .085) * k * (1 - 2 * f)
        p0 = s.foot(i - 1, f, w["t0"])[0]; o = [((p0[0], p0[1], max(0., min(p0[2], .02)), p0[3]), w["t0"] - 9, None, off, 0)]; mine = [j for j in range(1, N + 1) if (j % 2 == 1) == (f == w["lead"])]
        o[0] = (*o[0][:2], s.when(w, max(.012 * D if f == w["lead"] else 0, (mine[0] - 2) * L + g[2] * L if mine else D - L + g[2] * L)) if (mine and mine[0] > 1) or not mine else w["t0"] + .01, *o[0][3:])
        for j in mine:
            d = j * L; last = j == N and w["out"] > 0; dl = (d - .02) if last else d + .06 * k * (not fast); land = s.when(w, max(0., d - g[1] * L)); leave = s.when(w, min(D, d + g[2] * L)) if d + g[2] * L < D - 1e-3 else w["t0"] + w["T"] + (9 if w["out"] > 0 else 0.)
            if o[-1][2] > land - .10: land = o[-1][2] + .10
            if last: x, y, _, yw, _ = s.stand(i, f, w["t0"] + w["T"] + .5); o.append(((x, y, 0., yw), land, 1e9, 0., 1))
            else: o.append(((a[2] + c * dl - n * wd, a[3] + n * dl + c * wd, 0., hd), land, max(leave, land + .03), off, not fast))
        if o[-1][2] < 1e8:   # the other foot closes the last step
            if w["out"] > 0: x, y, _, yw, _ = s.stand(i, f, w["t0"] + w["T"] + .5); t2 = min(o[-1][2], w["t0"] + w["T"] - .02); o[-1] = (*o[-1][:2], t2, .45, o[-1][4]); o.append(((x, y, 0., yw), max(t2 + .16, w["t0"] + w["T"] + .08), 1e9, 0., 0))
            else: o[-1] = (*o[-1][:2], 1e9, *o[-1][3:])
        return o
def springs(o, amp, soft):
    """nothing alive stops dead: hands, head and spine arrive late, go a little too far and settle"""
    G = lambda p: [c for h in p["hands"] for c in h] + [p["lean"], p["nod"], p["tilt"], p["yaw"], p["curl"], p["tw"]]; W0 = [25] * 6 + [21, 16, 14, 17, 17, 22]; X = G(o[0]); V = [0.] * len(X); out = []
    for g, p in enumerate(o):
        A0, B0 = G(o[max(g - 1, 0)]), G(p); q = 1 + 1.3 * soft[g]
        for j in range(6):
            for i in range(len(X)): w = W0[i] * q; V[i] += (w * w * (mix(A0[i], B0[i], (j + 1) / 6) - X[i]) - 2 * .56 * w * V[i]) / 180; X[i] += V[i] / 180
        Y = [mix(a, b, amp) for a, b in zip(B0, X)]; out.append(dict(p, hands=[tuple(Y[:3]), tuple(Y[3:6])], lean=Y[6], nod=Y[7], tilt=Y[8], yaw=Y[9], curl=Y[10], tw=Y[11]))
    return out
def bake(s, kf, traits, lines=(), role=None):
    """traits: person -> dict of stick_cast (tempo, life, idle, wins, fails)"""
    out = {}; N = s["f1"] - s["f0"]; WARM = 12
    for n, keys in s["act"].items():
        T = traits.get(n, {})
        def own(nm, T=T):
            """idle, win and fail are different for everybody"""
            b = nm.split("@")[0].rstrip("!"); k = dict(idle="idle", win="wins", fail="fails").get(b)
            if not k or not T: return nm
            return T[k] + (nm[len(b):] if "@" in nm else f"@{T.get('tempo', 1.):g}" + ("!" if nm.endswith("!") else ""))
        a = Actor(keys, lambda t, n=n: kf(n, s["f0"] + max(0, t) * 30), (s.get("gait") or {}).get(n), tempo=(.92, 1., 1.08)[sum(map(ord, n)) % 3], own=own); os.environ.get("STICK_STEPS") and a.steps and print("STEPS", s["key"], n, *[f"{w} {t:.2f}s" for w, t in a.steps]); out_, soft, ro = [], [], []; life = T.get("life", 1.) * s.get("life", 1.); ph = [q * 2.1 + sum(map(ord, n)) % 7 for q in range(5)]
        for g in range(-WARM, N):
            t = g / FPS; x, y, fa = a.root(t); p, nm = a.pose(t); i = a.idx(t); k = kf(n, max(s["f0"] + g, s["f0"])); b = A.base(nm); w = a.W.get(i); on = 0.; c, sn = math.cos(fa), math.sin(fa); feet, toe, fy = [], [], []; low = b in A.LOW or b in A.AIRY or b in A.FREE
            for f in (0, 1): q, dn = a.foot(i, f, t); dx, dy = q[0] - x, q[1] - y; feet.append(((c * dx + sn * dy) / k, (-sn * dx + c * dy) / k, q[2] / k)); toe.append(q[4]); fy.append(clamp(norm(q[3] - fa), -1.3, 1.3))
            p["feet"], p["toe"], p["fy"] = feet, tuple(toe), tuple(fy); hip = list(p["hip"])
            if w:
                on = min(1 if not w["in_"] else ss((t - w["t0"] + .03) / .2), 1 if not w["out"] else 1 - ss((t - w["t0"] - w["T"] + .10) / .22)); G_ = w["g"]; L = w["L"] / k; run = w["name"] in ("run", "sprint"); fz = a.far(w, t) / w["L"]; mid = (G_[2] - G_[1]) / 2; wave = math.cos(2 * PI * (fz - mid)); r = [clamp(q[0] / max(L, .3), -.8, .8) for q in feet]; busy = b in BUSY and w["name"] != "trudge"; keep = b in HEAVY
                hip[2] = mix(hip[2], min(hip[2], G_[7]) if not keep else hip[2] - .02, on) + (-1 if run else 1) * G_[4] * wave * on; hip[1] += (.0 if run else .022) * math.sin(PI * (fz - mid) + PI * w["lead"]) * on; p["lean"] += G_[5] * on * (0 if keep else 1); p["nod"] -= .55 * G_[5] * on * (not keep); p["tw"] += clamp(-.42 * (r[0] - r[1]), -.5, .5) * on * (.3 if busy else 1); p["side"] += .035 * math.sin(PI * (fz - mid) + PI * w["lead"]) * on
                if not busy:
                    H = []
                    for j, h in enumerate(p["hands"]): v = r[1 - j]; sy = 1 - 2 * j; q = (.10 + .50 * G_[6] * v, sy * (.18 - .06 * max(0, v)), 1.00 + .30 * v + .08 * abs(v)) if run else (.05 + G_[6] * .62 * v, sy * .175, .795 + .16 * max(0, v) * G_[6] + .05 * abs(v)); H.append(tuple(mix(m, z, on) for m, z in zip(h, q)))
                    p["hands"] = H; p.pop("el", None)
                    if run: p["el"] = [tuple(mix(m, z, on) for m, z in zip(A.elbow(h), (-.75, .22, -.95))) for h in H]
                e = w["t0"] + w["T"]
                if run and w["out"] and t > e - .30: q = ss((t - e + .30) / .16) * (1 - ss((t - e - .10) / .40)); hip[2] -= .11 * q; hip[0] -= .10 * q; p["lean"] -= .34 * q   # stopping costs something: the weight goes back
                if run and w["in_"] and t < w["t0"] + .3: q = ss((t - w["t0"] + .12) / .12) * (1 - ss((t - w["t0"] - .06) / .24)); p["lean"] += .16 * q; hip[2] -= .05 * q
            q = (1 - on) * life * (.35 if b in A.FAST or low else 1); hip[1] += .012 * math.sin(t * 1.9 + ph[0]) * q; p["side"] += .012 * math.sin(t * 1.9 + ph[0] + .5) * q; p["yaw"] += .05 * math.sin(t * 1.35 + ph[1]) * q; p["nod"] += .02 * math.sin(t * 2.2 + ph[2]) * q; br = math.sin(t * 2.7 + ph[3]); hip[2] += .004 * br; p["curl"] -= .10 * br * (.4 + .6 * life); p["hands"] = [(m, o, z + .006 * br) if not low else (m, o, z) for m, o, z in p["hands"]]
            for l in lines:   # who speaks moves: a small beat of the hands and head on every loud syllable
                if role and l["r"] == role(n):
                    j = s["f0"] + g - l["say"]
                    if 0 <= j < l["n"]: v = l["env"][min(int(j), len(l["env"]) - 1)] if len(l["env"]) else .5; p["nod"] += .12 * v; p["lean"] += .03 * v; p["hands"] = [(m + .16 * v * (b not in BUSY), o, z + .20 * v * (b not in BUSY)) if u_ == int(l["say"]) % 2 else (m, o, z) for u_, (m, o, z) in enumerate(p["hands"])]
            p["hip"] = tuple(hip); out_.append(p); soft.append(max(1. if b in A.FAST else 0., .5 * on, .8 if low else 0)); ro.append((x, y, fa, nm, b, on))
        out_ = springs(out_, .9, soft); hz = None; fr = []
        for p, (x, y, fa, nm, b, on) in zip(out_, ro):   # the hips follow on a softer spring; legs decide how high they can be
            hip = p["hip"]
            if hz is None: hz = [list(hip), [0., 0., 0.]]
            for _ in range(6):
                for j in range(3): wv = 30 if b in A.FAST or on > .1 else 17; hz[1][j] += (wv * wv * (hip[j] - hz[0][j]) - 2 * .72 * wv * hz[1][j]) / 180; hz[0][j] += hz[1][j] / 180
            h = list(hz[0]) if b not in A.LOW else [mix(u, v, .5) for u, v in zip(hz[0], hip)]
            if b not in A.FREE and b not in A.AIRY: m = legs_reach(h, p["lean"], p["feet"], p["toe"]); h[2] = h[2] if h[2] < m - .012 else m - .012 * math.exp(-(h[2] - m + .012) / .012) if h[2] - m < .3 else m
            q = dict(p, hip=tuple(h)); fr.append(dict(p=q, x=x, y=y, z=0., fa=fa, nm=nm, seated=.4 < h[2] < .72 and b.startswith(("sit", "write", "type", "read", "cry")), on=on))
        out[n] = fr[WARM:]; out[n + "\0"] = a
    return {k: v for k, v in out.items() if "\0" not in k}, {k[:-1]: v for k, v in out.items() if "\0" in k}
