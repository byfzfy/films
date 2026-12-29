"""Acting engine for story films (opt-in; storykit's old actor() stays as it is for finished films).
Each shot is baked once: keys -> footsteps planted in the world -> performance (weight, breath, eyes, gestures on stressed words) -> springs.
  relax(PO)                     repair a pose library: straight legs, hanging arms, hands on thighs when seated
  bake(shot, ...)               {actor: [frame dict(p, x, y, z, fa)]}, index 0 is the first frame of the shot
Key: (time s, pose, x, y, facing deg, transition s).  Everything is a pure function of the shot, so renders stay deterministic."""
import math, random
from storykit import P, PO, IDLE, blend, ss, mix, clamp
import storykit
PI = math.pi; FPS = 30
SC = ("lean", "side", "yaw", "nod", "brow", "wide", "lx", "lz")
W = dict(lean=11, side=9, yaw=13, nod=14, brow=24, wide=26, lx=30, lz=30); Z = dict(lean=.72, side=.8, yaw=.78, nod=.7, brow=.9, wide=.8, lx=1, lz=1)
AIR = {"jumpy", "leap", "slam", "tuck"}; FAST = {"jumpy", "writex", "leap", "slam", "crouch", "landsq", "blow", "cough"}
BUSY = {"holdc", "holdcl", "phone", "ear", "far", "typing", "holdsw", "tower", "sitphone", "sitear", "spoon", "writex", "write", "wish", "blow", "cough", "lean_ear", "carry", "stoopc", "leap", "slam", "crouch", "landsq", "sittake", "sitgive", "sitpoint", "face", "openj", "peek", "sitcold", "sitaway", "jumpy", "laughm"}
EL = {"proud": (-.25, 1, -.1), "face": (.1, .7, -.7)}
norm = lambda a: (a + PI) % (2 * PI) - PI


def relax(po):
    """fists-on-hips and half-squats came from the old idle numbers; fix them everywhere at once"""
    for n, p in po.items():
        hx, hy, hz = p["hip"]; stand = hz >= .8; seat = .5 <= hz <= .6; h = []
        for sy, (x, y, z) in zip((1, -1), p["hands"]):
            if stand and .82 <= z <= 1.02 and .3 <= abs(y) <= .45 and abs(x) <= .16: x, y, z = .05, sy * .335, .80
            if seat and z < .9 and n not in ("sitcold", "sitaway"): x, y, z = .31, sy * .17, .71
            h.append((x, y, z))
        p["hands"] = h
        if stand: p["hip"] = (hx, hy, hz + .04)


def elbow(h):
    t = max(ss((h[2] - .92) / .4), ss((h[0] - .1) / .3)); a, b = (-.95, .2, -.3), (-.25, .5, -.8)
    return tuple(mix(p, q, t) for p, q in zip(a, b))


def pulse(d, up=5, down=12): return ss((d + up) / up) if d < 0 else 1 - ss(d / down)


def beats(ln):
    """frames of the stressed words of a line: longer words and the last one, never closer than 11 frames"""
    out = []; w = ln["words"]
    for i, (t, s) in enumerate(w):
        f = ln["say"] + s * FPS
        if (len(t.strip(".,!?'")) >= 4 or i == len(w) - 1 or i == 0) and (not out or f - out[-1] >= 11): out.append(f)
    return out


def smooth_env(e):
    o = []; v = 0
    for x in e: v += (x - v) * (.75 if x > v else .38); o.append(v)
    return o


class Plan:
    """root path and footsteps of one actor in one shot"""
    def __init__(s, keys, kf, seatz, raw, step=.62):
        s.k, s.kf, s.seatz, s.raw = keys, kf, seatz, raw; s.steps = [[], []]; s.walks = {}
        r = s.root_key(0); s.cur = [s.foot_world(0, i, r) for i in (0, 1)]; s.init = list(s.cur); alt = 0
        for i in range(1, len(keys)):
            t0, nm = keys[i][0], keys[i][1]; tr = keys[i][5] if len(keys[i]) > 5 else .3; a, b = keys[i - 1], keys[i]; D = math.hypot(b[2] - a[2], b[3] - a[3])
            if D > .5 and nm not in AIR and a[1] not in AIR:
                k = kf(t0); hd = math.atan2(b[3] - a[3], b[2] - a[2]); st = step * (.62 if nm.startswith("stoop") else 1); run = nm in ("run", "runs") or D / tr / k > 3.0
                n = max(1, round(D / ((.86 if run else st) * k))); d = D / n; w = [.8] + [1.] * (n - 1) + [.8]; tot = sum(w); T = [t0]
                for q in w: T.append(T[-1] + tr * q / tot)
                S = [0] + [(j + .5) * d for j in range(n)] + [D]; s.walks[i] = dict(T=T, S=S, D=D, hd=hd, run=run, d=d, k=k)
                if not run:
                    for j in range(n + 1):
                        f = (alt + j) % 2; dist = min(j + 1, n) * d; sy = .13 * k * (1 if f == 0 else -1); w_ = (a[2] + math.cos(hd) * dist - math.sin(hd) * sy, a[3] + math.sin(hd) * dist + math.cos(hd) * sy, 0, hd)
                        L = T[j + 1] - T[j]; s.steps[f].append((T[j] + .08 * L, T[j + 1] - .02 * L, w_, .11 * k, 1))
                    alt = (alt + n + 1) % 2
                t0 = t0 + tr
                if run:
                    for f in (0, 1): s.steps[f].append((t0 - .02, t0 - .01, s.foot_world(i, f, s.root_key(i)), 0, 0))
            if nm in AIR: continue
            tg = [s.foot_world(i, f, s.root_key(i)) for f in (0, 1)]; prev = [s.steps[f][-1][2] if s.steps[f] else s.init[f] for f in (0, 1)]
            need = [math.dist(tg[f][:3], prev[f][:3]) > .05 or abs(norm(tg[f][3] - prev[f][3])) > .35 for f in (0, 1)]; order = sorted((0, 1), key=lambda f: -math.dist(tg[f][:3], prev[f][:3])); t1 = t0 + .02
            for f in order:
                if need[f]: s.steps[f].append((t1, t1 + .2, tg[f], .07 * kf(t0), 0)); t1 += .13
    def root_key(s, i): k = s.k[i]; return k[2], k[3], s.seatz(k[1], s.kf(k[0])), math.radians(k[4])
    def foot_world(s, i, f, r):
        x, y, z, a = r; k = s.kf(s.k[i][0]); fx, fy, fz = PO.get(s.k[i][1], storykit.live(s.k[i][1], 0) if s.k[i][1] not in PO else IDLE)["feet"][f]
        return x + (math.cos(a) * fx - math.sin(a) * fy) * k, y + (math.sin(a) * fx + math.cos(a) * fy) * k, z + fz * k, a
    def idx(s, t): return max([j for j, k in enumerate(s.k) if k[0] <= t] or [0])
    def travel(s, i, t):
        w = s.walks[i]; T, S = w["T"], w["S"]
        def at(q):
            if q <= T[0]: return 0.
            if q >= T[-1]: return w["D"]
            j = max(n for n in range(len(T)) if T[n] <= q); return mix(S[j], S[j + 1], (q - T[j]) / (T[j + 1] - T[j]))
        return sum(at(t + o) for o in (-.066, -.033, 0, .033, .066)) / 5
    def root(s, t):
        i = s.idx(t); x, y, z, a = s.root_key(i); s.walk = None
        if not i: return x, y, z, a
        x0, y0, z0, a0 = s.root_key(i - 1); k = s.k[i]; tr = k[5] if len(k) > 5 else .3
        if i in s.walks:
            w = s.walks[i]; d = s.travel(i, t) / w["D"]; e = w["T"][-1]; s.walk = (w, min(ss((t - w["T"][0]) / .18), 1 - ss((t - e + .16) / .2)))
            fa = a0 + norm(w["hd"] - a0) * ss((t - k[0]) / .25); fa = fa + norm(a - fa) * ss((t - e + .1) / .34); return mix(x0, x, d), mix(y0, y, d), mix(z0, z, d), fa
        u = clamp((t - k[0]) / max(tr, .01)); e = u if k[1] in AIR else ss(u); return mix(x0, x, e), mix(y0, y, e), mix(z0, z, ss(u * 1.15)), a0 + norm(a - a0) * ss((t - k[0]) / max(tr, .3))
    def foot(s, f, t):
        """world position, yaw, toe tilt, planted?"""
        p = s.init[f]
        for ta, tb, q, lift, walk in s.steps[f]:
            if t >= tb: p = q; continue
            if t <= ta: break
            u = (t - ta) / (tb - ta); e = ss(u) if walk else ss(u); z = mix(p[2], q[2], e) + lift * math.sin(PI * u) ** .8; tilt = (.55 * (1 - ss(u / .45)) - .38 * ss((u - .45) / .4) * (1 - ss((u - .9) / .1))) if walk else .25 * math.sin(PI * u) * (1 - u)
            return (mix(p[0], q[0], e), mix(p[1], q[1], e), z, p[3] + norm(q[3] - p[3]) * e), tilt, False
        return p, 0., True


def pose_at(plan, t):
    i = plan.idx(t); k = plan.k[i]; a = storykit.live(k[1], t);
    if not i: return a, k[1], 1
    tr = k[5] if len(k) > 5 else .3
    if i in plan.walks: w = plan.walks[i]; u = clamp((t - w["T"][-1] + .22) / .3); pv = plan.k[i - 1][1]; return blend(storykit.live(pv, t), a, ss(u) if pv not in ("happy",) or k[1] != "happy" else 1), k[1] if u > .5 else pv, u
    u = clamp((t - k[0]) / max(.1, tr * .62)); return blend(storykit.live(plan.k[i - 1][1], t), a, ss(u)), k[1] if u > .3 else plan.k[i - 1][1], u


def bake(s, si, kf, lines, role, cam, ages, seatz):
    """kf(actor, frame) -> scale; lines: timeline lines (env already smoothed); role(actor) -> set of roles it speaks; cam(frame) -> camera x, y; ages: frames where 'you' ages"""
    f0, f1 = s["f0"], s["f1"]; N = f1 - f0; out = {}; plans = {}; vis = [l for l in lines if l["say"] < f1 + 4 and l["say"] + l["n"] > f0 - 14]; B = {l["id"]: beats(l) for l in vis}
    for n, keys in s["act"].items(): plans[n] = Plan(keys, lambda t, n=n: kf(n, f0 + int(t * FPS)), lambda nm, k, n=n: seatz(s, n, nm, k), s.get("raw"))
    for n, keys in s["act"].items():
        pl = plans[n]; rn = random.Random(si * 31 + sum(map(ord, n))); ph = [rn.uniform(0, 6.28) for _ in range(5)]; st = {}; fr = []; amp0 = s.get("life", 1); WARM = 10
        darts = []; q = -1.
        while q < N / FPS + 1: q += rn.uniform(.7, 1.5); darts.append((q, rn.choice((-1, 0, 0, 1)) * rn.uniform(.35, .8), rn.choice((0, 0, 1)) * rn.uniform(-.4, .4)))
        glance = rn.choice((-1, 1)) * .26 if N > 42 and len(keys) == 1 else 0
        def spring(key, tgt, w, z):
            x, v = st.get(key, (tgt, 0.))
            for _ in range(4): v += (w * w * (tgt - x) - 2 * z * w * v) / 120; x += v / 120
            st[key] = (x, v); return x
        for g in range(-WARM, N):
            t = g / FPS; f = f0 + g; k = kf(n, max(f, f0)); x, y, z, fa = pl.root(t); wk = pl.walk; ww = wk[1] if wk else 0
            body, nm, _ = pose_at(pl, t); head, _, _ = pose_at(pl, t + .07); arm, anm, _ = pose_at(pl, t - .07); p = {c: (head if c in ("yaw", "nod", "brow", "wide", "lx", "lz") else body)[c] for c in SC}; p["smile"] = head["smile"]; hip = list(body["hip"]); hands = [list(h) for h in arm["hands"]]
            seated = .4 < body["hip"][2] < .72 and nm not in ("crouch", "landsq"); busy = nm in BUSY or anm in BUSY; raw = s.get("raw") or nm in AIR or (pl.idx(t) and pl.k[pl.idx(t)][1] in AIR); am = amp0 * (.45 if raw else 1)
            # ---- alive while holding still: weight from foot to foot, breath, small head drift, eye darts
            T = 2 * PI * t; sh = math.sin(T / 3.3 + ph[0]) * am * (1 - ww); hip[1] += (.01 if seated else .034) * sh; p["side"] += -.03 * sh; p["lean"] += .014 * math.sin(T / 2.6 + ph[1]) * am; p["yaw"] += .06 * math.sin(T / 3.9 + ph[2]) * am; p["nod"] += .022 * math.sin(T / 2.3 + ph[3]) * am
            br = math.sin(T / 2.2 + ph[4]); hip[2] += .006 * br
            for h in hands: h[2] += .010 * br
            if nm in ("sitcold", "sitaway"): sv = max(0, math.sin(T / 2.1 + ph[0])) ** 2 * .02 * math.sin(f * 2.6); p["side"] += sv; hands[0][1] += sv; hands[1][1] += sv  # shivering comes in waves
            if glance and nm not in ("wish",): gl = pulse(t * 30 - N * .55, 7, 16); p["yaw"] += glance * gl; p["lx"] += (1 if glance > 0 else -1) * .8 * gl
            d = max([q for q in darts if q[0] <= t] or [(0, 0, 0)], key=lambda q: q[0]); p["lx"] += d[1] * am * .7; p["lz"] += d[2] * am
            # ---- speech: smoothed mouth, head and hand beats on stressed words, listeners look at the speaker
            mouth = body["open"]; talk = 0
            for l in vis:
                me = l["r"] in role(n); j = f - l["say"]
                if l["r"] == "narrator" and not me: continue
                on = ss((j + 4) / 6) * (1 - ss((j - l["n"] - 2) / 9)); pb = max([pulse(f - b) for b in B[l["id"]]] or [0])
                if me and on > 0:
                    e = l["env"][j] if 0 <= j < len(l["env"]) else 0; mouth = max(mouth * .3, .22 + .85 * e) if e > .1 else (.14 if 0 < j < l["n"] - 2 and e > .05 else 0); talk = on
                    ga = {"sad": .35, "calm": .6, "warm": .65, "fear": .55, "happy": 1.0, "urgent": 1.0}.get(s.get("mood") or l.get("e"), .7); p["nod"] += (.13 * pb - .03) * on; p["brow"] += .3 * pb * on * (1 if p["brow"] >= 0 else -.6); p["lean"] += .035 * pb * on; hip[2] -= .012 * pb * on
                    if not busy:
                        for i, h in enumerate(hands):
                            sy = 1 - 2 * i; bi = [b for q, b in enumerate(B[l["id"]]) if ga > .9 or q % 2 != i]; pp = max([pulse(f - b, 6, 13) for b in bi] or [0])
                            if h[2] < 1.12: g_ = (.33, sy * .36, (.92 if seated else 1.0)); w_ = on * ga * (.55 + .45 * pp); h[:] = [mix(a, b, w_) for a, b in zip(h, g_)]
                            h[0] += .05 * pp * ga * on; h[2] += .17 * pp * ga * on; h[1] += sy * .05 * pp * ga * on
                elif on > 0 and len(s["act"]) > 1:
                    who = next((q for q in s["act"] if l["r"] in role(q)), None)
                    if who and abs(head["yaw"]) < .4 and nm not in ("wish", "peek", "writex"): X, Y, *_ = plans[who].root(t); p["yaw"] = mix(p["yaw"], clamp(norm(math.atan2(Y - y, X - x) - fa), -1.1, 1.1), .75 * on)
                    p["nod"] += .05 * max([pulse(f - b - 7, 4, 9) for b in B[l["id"]]] or [0]) * on
            # ---- cheat the head toward the camera so we read the face, not an ear
            cx, cy = cam(f); ca = norm(math.atan2(cy - y, cx - x) - fa)
            if abs(ca) < 2.35 and not s.get("nocheat"):
                df = norm(ca - p["yaw"])
                if abs(df) > .8: p["yaw"] = clamp(p["yaw"] + math.copysign(min(abs(df) - .8, .75), df), -1.3, 1.3)
            # ---- getting older hurts for a moment
            if n == "you":
                for a, b in ages:
                    if a <= f <= b and b > a: p["brow"] = max(p["brow"], 1.0); p["wide"] = max(p["wide"], 1.15); hip[2] += .012 * math.sin(f * 1.9); p["lean"] += .02 * math.sin(f * 1.3)
                    dt = f - b
                    if 0 <= dt < 22: q = math.exp(-dt / 5.5) * math.cos(dt * .55); hip[2] -= .085 * q; p["lean"] -= .1 * q; p["nod"] -= .12 * q; p["brow"] += .8 * math.exp(-dt / 7); p["wide"] = max(p["wide"], 1 + .3 * math.exp(-dt / 8)); [h.__setitem__(1, h[1] + (1 - 2 * i) * .09 * q) for i, h in enumerate(hands)]
            # ---- feet
            c_, s_ = math.cos(fa), math.sin(fa); feet, toe, fy = [], [], []; tw = 0.
            for i in (0, 1):
                if raw: q = body["feet"][i]; feet.append(list(q)); toe.append(.35 if nm in AIR else 0); fy.append(0); continue
                if wk and wk[0]["run"]:
                    w = wk[0]; cy_ = (pl.travel(pl.idx(t), t) / (2 * w["d"]) + .5 * i) % 1; c = .36
                    if cy_ < c: q = (mix(.3, -.3, cy_ / c), 0); tl = .5 * ss((cy_ / c - .6) / .4)
                    else: v = (cy_ - c) / (1 - c); q = (mix(-.3, .3, ss(v)) - .12 * math.sin(PI * v) * (v < .5), .34 * math.sin(PI * v) ** 1.2); tl = mix(.9, -.3, ss(v))
                    b0 = body["feet"][i]; feet.append([mix(b0[0], q[0], ww), (1 - 2 * i) * mix(abs(b0[1]), .1, ww), mix(b0[2], q[1], ww)]); toe.append(tl * ww); fy.append(0); continue
                w_, tl, down = pl.foot(i, t); dx, dy = w_[0] - x, w_[1] - y; lx = (c_ * dx + s_ * dy) / k; ly = (-s_ * dx + c_ * dy) / k; lz = (w_[2] - z) / k
                if ww > .2 and down and lx < -.14: q = ss((-lx - .14) / .16); lz += .06 * q; tl = .45 * q  # heel leaves the ground late in the step
                feet.append([lx, ly, lz]); toe.append(tl); fy.append(clamp(norm(w_[3] - fa), -1.2, 1.2))
            if ww > 0:
                df = (feet[1][0] - feet[0][0]) * .5; w = wk[0]; tw = -.55 * df * ww; run = w["run"]; p["lean"] += (.2 if run else .05) * ww; p["nod"] -= (.12 if run else .03) * ww
                stance = 0 if feet[0][2] < feet[1][2] else 1; hip[1] += (.0 if run else .03) * (1 - 2 * stance) * ww
                for i, h in enumerate(hands):
                    if anm in BUSY or (anm.startswith("stoop") and i == 1): continue
                    a = .95 * df * (1 - 2 * i); g_ = (.12 + 1.0 * a, (1 - 2 * i) * .3, 1.02 + .5 * a) if run else (.05 + a * 1.05, (1 - 2 * i) * .33, .81 + .22 * max(0, a)); h[:] = [mix(q, r, ww) for q, r in zip(h, g_)]
                if run: hip[2] += .05 * abs(math.sin(2 * PI * pl.travel(pl.idx(t), t) / (2 * w["d"]) + .6)) * ww - .03
            if not raw and not seated:  # legs decide how high the hips can be: no floating, no over-stretched knees
                for q in feet:
                    if q[2] < .1: hip[2] = min(hip[2], q[2] + .13 + math.sqrt(max(.2, .802 ** 2 - (q[0] - hip[0]) ** 2 - (abs(q[1] - hip[1]) - .11) ** 2)))
            # ---- springs: hips lead, head and hands arrive late and settle
            fast = nm in FAST or anm in FAST; o = {}
            aim = p["yaw"]
            for c in SC: o[c] = spring(c, p[c], W[c] * (1.6 if fast else 1), Z[c])
            o["lx"] = clamp(o["lx"] + 1.6 * (aim - o["yaw"]), -1.15, 1.15)  # eyes get there before the head
            o["hip"] = [spring("hip%d" % i, hip[i], 26 if fast or ww > .1 else 15, .8 if ww > .1 else .68) for i in range(3)]
            o["hands"] = [tuple(spring("h%d%d" % (i, j), h[j], 34 if fast or (busy and ww < .1 and talk < .1) else 20 if ww > .1 else 15, .72 if not busy else .85) for j in range(3)) for i, h in enumerate(hands)]
            o["tw"] = spring("tw", tw + .05 * sh, 16, .8); o["open"] = mouth; o["smile"] = p["smile"]; o["feet"] = [tuple(q) for q in feet]; o["toe"] = tuple(toe); o["fy"] = tuple(fy); o["el"] = [EL.get(anm) or elbow(h) for h in o["hands"]]; o["wide"] = max(.1, o["wide"])
            if g >= 0: fr.append(dict(p=o, x=x, y=y, z=z, fa=fa, nm=nm, seated=seated))
        out[n] = fr
    return out
