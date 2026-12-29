"""Second layer of acting for NEW films (base-next).  motion.py and cinema.py stay as they are; this module works on their finished frames.
  poses2()                    full-body poses that are far apart from each other (weight, back, knees), with fitting hands
  enliven(o, ...)             weight on one leg and a change now and then, head before body, lean with the speed, hands on arcs
  contact(all, s)             the LAST pass: hands on props, on people and on things; one person carried by another; nothing pulls them off again
Shot keys (all optional):
  still=("D",)                this person listens: nearly quiet, only blinks and breath
  touch={"Y": {0: [(0, None), (.4, ("D", "shoulder1")), (2., (1.2, .3, .9)), (3., None)]}}     hand 0 = left, 1 = right.  target: (person, body point[, offset]) or a point of the room
        body points: shoulder0 shoulder1 back chest neck head top waist0 waist1 hand0 hand1 thigh0 thigh1
  ride={"Y": dict(on="D", t=1.2, hop=.45)}     Y hops on D's back at second t (t=-9: sits there from the start). D holds the legs, sinks under the weight and gets up with effort
  gone={"D": dict(arm1=[(0, 0), (2, 1)])}      an arm washes away from the finger tips to the shoulder
Points and time in seconds of the shot. Everything is a pure function of the shot."""
import math, random
from mathutils import Vector, Matrix, Quaternion
PI = math.pi
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
mix = lambda a, b, t: a + (b - a) * t
def ss(x): x = clamp(x); return x * x * (3 - 2 * x)
norm = lambda a: (a + PI) % (2 * PI) - PI
MOUTH = ("smirk", "cock", "blush", "pain", "oo", "sweat", "teeth", "breath")   # keys of the simple faces that motion.py does not know
SW = .47   # neck height over the hip, along the back
def poses2(PO, P, HP):
    """names start with n_ so they never replace an old pose"""
    N = dict(
        n_stand=(P(hands=[(.04, .30, .80), (.06, -.31, .80)], hip=(0, .03, .925), side=-.03), "rr"),
        n_slump=(P(hands=[(.14, .27, .76), (.16, -.27, .76)], lean=.20, nod=.26, hip=(-.05, 0, .90), brow=.7, wide=.90), "rr"),
        n_tall=(P(hands=[(-.02, .32, .84), (-.02, -.32, .84)], lean=-.10, nod=-.06, hip=(.03, 0, .945), smile=.4), "rr"),
        n_hips=(P(hands=[(-.02, .25, .99), (-.02, -.25, .99)], lean=-.06, hip=(.02, .05, .93), side=-.05, brow=-.3), "ff"),
        n_cross=(P(hands=[(.22, -.10, 1.18), (.20, .10, 1.12)], lean=-.06, hip=(.02, -.05, .925), side=.05, brow=-.1, wide=.9), "ff"),
        n_think=(P(hands=[(.20, .02, 1.10), (.23, -.07, 1.46)], lean=.05, nod=.10, tilt=.08, hip=(0, .05, .92), side=-.05, brow=-.2, lz=.6), "fr"),
        n_shrug=(P(hands=[(.20, .52, 1.12), (.20, -.52, 1.12)], lean=-.05, tilt=.16, hip=(0, .04, .90), brow=.9, smile=-.1), "oo"),
        n_point=(P(hands=[(.03, .32, .84), (.60, -.16, 1.36)], lean=.12, hip=(.06, -.03, .91), feet=[(-.18, .15, 0), (.20, -.15, 0)], brow=-.1), "rp"),
        n_explain=(P(hands=[(.38, .28, 1.14), (.40, -.24, 1.24)], lean=.08, hip=(.02, .03, .92), brow=.3), "oo"),
        n_offer=(P(hands=[(.06, .32, .84), (.60, -.08, 1.14)], lean=.22, hip=(-.02, 0, .89), feet=[(-.12, .15, 0), (.16, -.15, 0)], brow=.5, smile=.5, nod=.08), "ro"),
        n_recoil=(P(hands=[(.24, .34, 1.30), (.28, -.26, 1.38)], lean=-.30, hip=(-.10, 0, .84), feet=[(.12, .16, 0), (-.34, -.16, 0)], brow=1.1, wide=1.28, open=.5, nod=.10), "oo"),
        n_cower=(P(hands=[(.26, .12, 1.40), (.26, -.12, 1.46)], lean=.34, nod=.34, hip=(-.10, 0, .70), feet=[(.10, .18, 0), (-.14, -.18, 0)], brow=1.3, wide=.5), "oo"),
        n_crouch=(P(hands=[(.34, .20, .56), (.36, -.20, .56)], lean=.55, nod=-.20, hip=(-.16, 0, .50), feet=[(.12, .17, 0), (-.12, -.17, 0)]), "rr"),
        n_brace=(P(hands=[(.10, .34, .70), (.10, -.34, .70)], lean=.42, nod=-.18, hip=(-.12, 0, .60), feet=[(.20, .20, 0), (-.18, -.20, 0)], brow=.2), "oo"),
        n_reachup=(P(hands=[(.02, .34, .88), (.26, -.20, 1.94)], lean=-.05, nod=-.30, lz=.8, hip=(.03, -.05, .95), side=.08), "ro"),
        n_pickup=(P(hands=[(.10, .30, .60), (.50, -.10, .20)], lean=1.0, nod=-.10, hip=(-.20, 0, .66), feet=[(.10, .16, 0), (-.18, -.16, 0)]), "ro"),
        n_kneel=(P(hands=[(.30, .20, .66), (.52, -.10, .96)], lean=.16, nod=.12, hip=(-.06, 0, .46), feet=[(.28, .17, 0), (-.44, -.16, .02)], brow=.5), "ro"),
        n_kneel2=(P(hands=[(.42, .12, .82), (.46, -.12, .82)], lean=.30, nod=.26, hip=(-.04, 0, .46), feet=[(.28, .17, 0), (-.44, -.16, .02)], brow=.9), "oo"),
        n_breath=(P(hands=[(.05, .32, .84), (.10, -.30, .92)], lean=-.16, nod=-.10, hip=(-.02, 0, .955), oo=1, brow=.4), "rr"),
        n_blow=(P(hands=[(.05, .32, .84), (.10, -.30, .92)], lean=.30, nod=.02, hip=(-.03, 0, .90), oo=1, breath=1, brow=.3, wide=.96), "rr"),
        n_joy=(P(hands=[(.08, .48, 1.70), (.08, -.48, 1.74)], lean=-.14, nod=-.12, hip=(.02, 0, .95), smile=1, open=.8, brow=.6), "ff"),
        n_laugh=(P(hands=[(.20, .12, 1.02), (.16, -.30, .92)], lean=.28, nod=-.06, hip=(-.06, 0, .88), smile=1, open=.9, brow=.4, wide=.94), "or"),
        n_facepalm=(P(hands=[(.04, .30, .82), (.24, -.05, 1.50)], lean=.14, nod=.30, hip=(-.02, .04, .91), wide=.3, brow=.4), "ro"),
        n_overshoulder=(P(hands=[(.06, .32, .84), (.12, -.32, .90)], yaw=1.15, lean=.04, hip=(0, .04, .92), brow=.5, wide=1.08), "rr"),
        n_hug=(P(hands=[(.42, .06, 1.18), (.40, -.06, 1.06)], lean=.20, nod=.14, hip=(.02, 0, .90), wide=.3, smile=.7, brow=.6), "oo"),
        n_carry=(P(hands=[(.14, .30, .92), (.14, -.30, .92)], lean=.24, nod=-.10, hip=(-.05, 0, .88), brow=.1), "gg"),
        n_run=(P(hands=[(.05, .33, .90), (.05, -.33, .90)], lean=.20, nod=-.08, brow=.5, open=.2), "ff"),
        n_tiptoe=(P(hands=[(.16, .34, 1.02), (.18, -.34, 1.04)], lean=.10, hip=(0, 0, .92), brow=.5, wide=1.08), "rr"),
        n_sit=(P(hip=(0, 0, .56), feet=[(.40, .13, 0), (.46, -.15, 0)], hands=[(.32, .14, .70), (.34, -.14, .70)], lean=.08), "rr"),
        n_sitlean=(P(hip=(0, 0, .56), feet=[(.40, .13, 0), (.30, -.15, 0)], hands=[(.46, .10, .82), (.44, -.12, .84)], lean=.40, nod=-.06), "rr"))
    K_ = dict(r="relax", f="fist", o="open", p="point", g="grip")
    for k, (p, h) in N.items(): PO[k] = p; HP[k] = (K_[h[0]], K_[h[1]])
    return list(N)

# ------------------------------------------------------------------ alive bodies
def spring(X, w, z, sub=4):
    x, v, o = X[0], 0., []
    for q in X:
        for _ in range(sub): v += (w * w * (q - x) - 2 * z * w * v) / (30 * sub); x += v / (30 * sub)
        o.append(x)
    return o
def enliven(o, seed, still=False, amount=1.):
    """o = [(root, pose)] of the whole shot"""
    N = len(o); r = random.Random(seed); am = amount * (.30 if still else 1.); fa = [math.atan2(m[1][0], m[0][0]) for m, _ in o]; k = max(.05, o[0][0].to_scale().x); at = [m.translation for m, _ in o]
    V = [(at[min(g + 1, N - 1)] - at[max(g - 1, 0)]) * 15 / k for g in range(N)]; fw = [v.x * math.cos(a) + v.y * math.sin(a) for v, a in zip(V, fa)]; fw = spring(fw, 16, 1.)
    acc = spring([(fw[min(g + 1, N - 1)] - fw[max(g - 1, 0)]) * 15 for g in range(N)], 13, .8)
    st, q, side = [], 0, r.choice((-1, 1))   # which leg carries the weight, and when it changes: uneven on purpose
    while len(st) < N: d = int(r.uniform(1.3, 3.4) * 30); st += [side * r.uniform(.55, 1.)] * d; side = -side if r.random() < .8 else side * .2 or r.choice((-1, 1))
    W = spring(st[:N], 5.2, .82); out = []
    for g, (m, p) in enumerate(o):
        p = dict(p); hip = list(p["hip"]); walk = ss((abs(fw[g]) - .15) / .4); up = ss((hip[2] - .70) / .12); e = W[g] * am * (1 - walk) * up
        hip[1] += .046 * e; hip[2] -= .012 * abs(e); p["side"] = p.get("side", 0) - .075 * e; p["tilt"] = p.get("tilt", 0) + .045 * e; p["lean"] = p.get("lean", 0) + clamp(.024 * acc[g], -.13, .15)
        p["yaw"] = p.get("yaw", 0) + clamp(norm(fa[min(g + 5, N - 1)] - fa[g]), -.65, .65) * .85   # the head turns first
        a, b = o[max(g - 1, 0)][1]["hands"], o[min(g + 1, N - 1)][1]["hands"]; H = []
        for i, h in enumerate(p["hands"]): v = (b[i][2] - a[i][2]) * 15; q = clamp(abs(v) / 2.4) * (1 - walk); H.append((h[0] + .03 * q, h[1] + (1 - 2 * i) * .055 * q, h[2]))   # never on a straight line
        p["hands"] = H; p["hip"] = tuple(hip); out.append((m, p))
    return out

def soft(o, k=.42):
    """the extra face keys change in a few pictures instead of jumping"""
    v = {q: o[0][1].get(q, 0) for q in MOUTH}; out = []
    for m, p in o:
        for q in MOUTH: v[q] += (p.get(q, 0) - v[q]) * k
        out.append((m, dict(p, **{q: x for q, x in v.items() if abs(x) > .01})) if any(q in p or abs(v[q]) > .01 for q in MOUTH) else (m, p))
    return out
# ------------------------------------------------------------------ contact
def frame(p):
    """hip, up along the back, forward, left: in the coordinates of the body"""
    lean, sd = p.get("lean", 0), p.get("side", 0); up = Vector((math.sin(lean), math.sin(sd), math.cos(lean))).normalized(); f = Vector((math.cos(lean), 0, -math.sin(lean))); return Vector(p["hip"]), up, f, Vector((0, 1, 0))
def body(m, p, name, off=(0, 0, 0)):
    h, u, f, l = frame(p); i = int(name[-1]) if name[-1] in "01" else 0; g = 1 - 2 * i; n = name.rstrip("01")
    q = dict(shoulder=h + u * .47 + l * .19 * g, back=h + u * .30 - f * .15, chest=h + u * .32 + f * .15, neck=h + u * .52, head=h + u * .86, top=h + u * 1.20, waist=h + u * .05 + l * .18 * g, hand=Vector(p["hands"][i]), thigh=h + f * .16 - u * .04 + l * .17 * g)[n]
    return m @ (q + f * off[0] + l * off[1] + u * off[2])
def mixpose(a, b, t):
    o = {}
    for k in {**a, **b}:
        x, y = a.get(k, b.get(k)), b.get(k, a.get(k))
        if isinstance(x, bool) or isinstance(x, str) or (isinstance(x, (tuple, list)) and x and isinstance(x[0], str)): o[k] = y if t > .5 else x
        elif isinstance(x, (int, float)): o[k] = mix(x, y, t)
        else: o[k] = [tuple(mix(c, d, t) for c, d in zip(q, w)) if isinstance(q, (tuple, list, Vector)) else mix(q, w, t) for q, w in zip(x, y)]
    return o
def reach(m, p, i, W, w, depth=0):
    """bring hand i to the world point W (w = how much), the body helps when the arm is too short"""
    p = dict(p); T = m.inverted() @ W; H = [tuple(h) for h in p["hands"]]; T = Vector(H[i]).lerp(T, w); hp, u, f, l = frame(p); sh = hp + u * .44 + l * .20 * (1 - 2 * i); d = T - sh; x = d.length - .585
    if x > 0 and depth < 4: x = min(x, .22); n = d.normalized(); hp = hp + n * x * .45; p["hip"] = (hp.x, hp.y, min(hp.z, p["hip"][2] + .02)); p["lean"] = p.get("lean", 0) + clamp(n.x * x * .9, -.2, .3); return reach(m, p, i, W, w, depth + 1)
    H[i] = tuple(T); p["hands"] = H; q = list(p.get("pinned", (0, 0))); q[i] = 1 if w > .5 else q[i]; p["pinned"] = tuple(q)
    if p.get("el"): p["el"] = [tuple(mix(a, b, w) for a, b in zip(e, (-.30, .40, -1.))) if j == i else e for j, e in enumerate(p["el"])]
    return p
def level(keys, t, tr=.22):
    """[(second, target | None)] -> (target, weight, previous target): the hand travels to it in tr seconds, soft start and end"""
    k = [q for q in keys if q[0] <= t + 1e-6]
    if not k: return None, 0., None
    cur = k[-1][1]; old = k[-2][1] if len(k) > 1 else None; u = ss((t - k[-1][0]) / tr) if len(k) > 1 else 1.; return cur, u, old
def riding(rider, carrier, s, q):
    """rider sits on the back of the carrier.  q = dict(on, t, hop)"""
    t0, hop = q.get("t", -9), q.get("hop", .46); N = len(rider); oY, oD = [], []; kY = max(.05, rider[0][0].to_scale().x)
    lag = spring([(m @ frame(p)[0]).z for m, p in carrier], 15, .42)   # the rider arrives late in every bounce
    for g in range(N):
        t = g / 30; (mD, pD), (mY, pY) = carrier[g], rider[g]; e = clamp((t - t0) / hop); land = t - t0 - hop; w = ss((t - t0 - hop * .5) / (hop * .5)); pD = dict(pD); kD = mD.to_scale().x
        if w > 0:
            hit = math.exp(-max(land, 0) * 5.5) * math.cos(max(land, 0) * 11) if land > 0 and t0 > -5 else 0; hp = Vector(pD["hip"]); pD["hip"] = (hp.x - .02 * w, hp.y, hp.z - .075 * hit); pD["lean"] = pD.get("lean", 0) + .06 * w + .10 * hit
        h, u, f, l = frame(pD); Q = mD.to_quaternion(); R = Q.to_matrix().to_4x4() @ Matrix.Scale(kY, 4)
        dz = clamp(lag[g] - (mD @ h).z, -.05, .05) * w; seat = mD @ (h + u * q.get("high", .36) - f * q.get("back", .34)) + Vector((0, -q.get("near", .24), dz)); pm = dict(pY); pm.update(hip=(0, 0, .90), lean=pD.get("lean", 0) * .5 - q.get("off", .04), side=pD.get("side", 0) * .5, tw=0, el=[(-.2, .8, -.8)] * 2, fy=(0, 0), toe=(.25, .25)); mm = Matrix.Translation(seat - R.to_3x3() @ Vector((0, 0, .90))) @ R; inv = mm.inverted()
        pm["feet"] = [tuple(inv @ (mD @ (h + f * .20 - u * .12 + l * .25 * i))) for i in (1, -1)]; pm["hands"] = [tuple(inv @ (mD @ (h + u * .34 + f * .19 + l * .055 * i))) for i in (1, -1)]; pm["pinned"] = (1, 1); pm["hp"] = ("relax", "relax")
        for i in (0, 1):
            if i in q.get("free", ()): pm["hands"][i] = pY["hands"][i]; pm["pinned"] = tuple(0 if j == i else v for j, v in enumerate(pm["pinned"])); pm["hp"] = tuple((pY.get("hp") or ("relax",) * 2)[i] if j == i else v for j, v in enumerate(pm["hp"]))
        wh = ss((t - t0 + .13) / .20); T_ = [h + u * .46 + f * .02 + l * .17 * i for i in (1, -1)]   # the arms reach out before the feet leave the ground
        if e <= 0:
            if wh > 0: inv = mY.inverted(); pY = dict(pY, hands=[tuple(Vector(q_).lerp(inv @ (mD @ a_), wh)) for q_, a_ in zip(pY["hands"], T_)], pinned=(1, 1) if wh > .5 else pY.get("pinned", (0, 0)))
            oY.append((mY, pY)); oD.append((mD, pD)); continue
        x = ss(e); a, b = mY.translation, mm.translation; T = a.lerp(b, x) + Vector((0, -.12 * math.sin(PI * e), .16 * math.sin(PI * e) * kY)); Mx = Matrix.LocRotScale(T, mY.to_quaternion().slerp(mm.to_quaternion(), x), Vector((kY,) * 3)); py = mixpose(pY, pm, x)
        if 0 < e < 1: inv = Mx.inverted(); own = [Vector(q_) for q_ in pY["hands"]]; py["hands"] = [tuple(own[j_].lerp(inv @ (mD @ (h + u * mix(.46, .34, x) + f * mix(.02, .19, x) + l * mix(.17, .055, x) * i)), wh)) for j_, i in enumerate((1, -1))]; py["pinned"] = (1, 1)   # the hands lead: they hold on before the legs leave the ground
        oY.append((Mx, py))
        if w > 0:
            pD["hands"] = [tuple(mix(c, d, w) for c, d in zip(pD["hands"][i], h + f * .05 - u * .02 + l * .275 * (1 - 2 * i))) for i in (0, 1)]; pD["pinned"] = (1, 1) if w > .5 else pD.get("pinned", (0, 0)); pD["hp"] = ("fist", "fist") if w > .5 else pD.get("hp", ("relax", "relax")); pD["el"] = [tuple(mix(c, d, w) for c, d in zip((pD.get("el") or [(-.7, .7, -.3)] * 2)[i], (-1., .35, -.2))) for i in (0, 1)]
        oD.append((mD, pD))
    return oY, oD
def rides(A, s):
    for n, (t0, t1) in (s.get("run") or {}).items():   # a pumping fist stays under the chin: short people with a big head would hit their own mouth
        if n in A: A[n] = [(m, dict(p, hands=[(x, y, min(z, p["hip"][2] + .30 + .12 * max(0, z - p["hip"][2] - .30))) for x, y, z in p["hands"]])) if t0 <= g / 30 <= t1 else (m, p) for g, (m, p) in enumerate(A[n])]
    for n, q in (s.get("ride") or {}).items(): A[n], A[q["on"]] = riding(A[n], A[q["on"]], s, q)
    return A
def contact(A, s, kv):
    """A = {person: [(root, pose)]} of the whole shot, after all springs"""
    N = len(next(iter(A.values()))) if A else 0; T = s.get("touch") or {}
    def point(q, g):
        if q is not None and q[0] == "*": import props2; G = props2.PLAN[q[1]]["G"]; return G[min(g, len(G) - 1)]
        return None if q is None else Vector(q) if not isinstance(q[0], str) else body(*A[q[0]][min(g, N - 1)], q[1], q[2] if len(q) > 2 else (0, 0, 0))
    for turn in (0, 1) if any(isinstance(k[1], tuple) and isinstance(k[1][0], str) and k[1][0] != "*" and "hand" in k[1][1] for h in T.values() for ks in h.values() for k in ks) else (0,):
        new = {}
        for n, hands in T.items():
            new[n] = []
            for g, (m, p) in enumerate(A[n]):
                for i, keys in hands.items():
                    q, w, old = level(keys, g / 30); a, b = point(old, g), point(q, g)
                    if a is None and b is None: continue
                    free = m @ Vector(p["hands"][i]); W_ = (a if a is not None else free).lerp(b if b is not None else free, w); c = w if a is None else 1 - w if b is None else 1.; arc = Vector((0, 0, .05 * math.sin(PI * w))); p = reach(m, p, i, W_ + arc, 1.); far = q is not None and q[0] == "*" and __import__("props2").PLAN[q[1]].get("far"); p["pinned"] = tuple(((2 if far else 1) if c > .5 else 0) if j == i else v for j, v in enumerate(p["pinned"]))
                new[n].append((m, p))
        A.update(new)
    for n, d in (s.get("gone") or {}).items(): A[n] = [(m, dict(p, **{f"gone_{k}": kv(v, g / 30) for k, v in d.items()})) for g, (m, p) in enumerate(A[n])]
    return A
