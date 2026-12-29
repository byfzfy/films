"""Camera, light, eyes and faces for new films.  from cinema import *   (used by base/film.py, the template every new film is copied from)

Camera.  A shot says  cam=push((0, -5, 1.2), (0, 0, 1.3), 40, why="he understands it, we come closer")
  hold     the camera stays completely still
  push     comes closer (by=.25 of the way), pull goes back
  travel   free path through keys [(progress, position, target, lens, roll)] without speed jumps
  track    follows a person with a little delay
  orbit    a real circle around a person or a point
  crane    up or down, the look follows a moment later
  reveal   slides out from behind something and comes to rest
  whip     stands, whips to a second target, stands
  dollyzoom  the person keeps their size, the world behind changes
  rack     stands still, the sharpness goes from one thing to the other
Every move needs why= : what the viewer should feel or learn from it. No reason, no move: use hold.
All moves start and stop with changing speed, never with a jolt. A picture height is 36 / lens * distance metres.

Framing.  see(who position, "medium", ...) gives position and target for a wanted size, so sizes stay the same from film to film.
Eyes.     blinks(...)  blink on a turn of the head, not while staring in fear.   looks and faces: see act_face()
Light.    lit_people(k)  drawn people receive the real light and the real shadows of the set.  shaft(), haze(), stripes(), grade()"""
import math, random
from mathutils import Vector, Matrix, Quaternion
PI = math.pi
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
mix = lambda a, b, t: a + (b - a) * t
def ss(x): x = clamp(x); return x * x * (3 - 2 * x)
def glide(u, a=.35, b=.45):
    """0..1 -> 0..1: speeds up over the first part a, even speed, slows down over the last part b. No jolt at either end"""
    u = clamp(u); F = lambda x: x ** 3 - x ** 4 / 2; T = 1 - (a + b) / 2; d = 0.
    d += a * F(min(u / a, 1)) if a else 0
    d += clamp(u - a, 0, 1 - a - b)
    if b and u > 1 - b: d += b * (.5 - F((1 - u) / b))
    return d / T
def _mv(move, why, fn, **k):
    assert isinstance(why, str) and len(why.split()) >= 3, f"camera move '{move}' needs why=: say in a few words what the viewer should feel or learn (or use hold)"
    return dict(move=move, why=why, fn=fn, **k)
V3 = lambda v: Vector(v)

# ------------------------------------------------------------------ framing
SIZES = dict(eyes=.42, face=.80, close=1.15, medium=1.75, full=2.75, wide=4.6, far=8.5)   # metres of world the picture shows from top to bottom
AIM = dict(eyes=1.62, face=1.60, close=1.50, medium=1.20, full=.92, wide=1.10, far=1.6)    # height the camera looks at, for a grown person of size 1
def see(p, size="medium", side=0., low=0., lens=45, k=1., room=0., wide=False):
    """camera position and target to see a person who stands at p=(x, y).  side: degrees around them, + = from the right; low: metres under (-) or over (+) the look height; room: metres of space to the right of them in the picture"""
    h = SIZES[size] * k * (1 if not wide else .92); d = h * lens / 36; a = math.radians(side); t = Vector((p[0] + room * math.cos(a), p[1] + room * math.sin(a), AIM[size] * k + (p[2] if len(p) > 2 else 0)))
    return tuple(t + Vector((math.sin(a) * d, -math.cos(a) * d, low))), tuple(t)

# ------------------------------------------------------------------ moves.  fn(c, tr) -> position, target, lens, roll;  c = context (dur, where)
def hold(pos, at, lens, why, roll=0.): return _mv("hold", why, lambda c, t: (V3(pos), V3(at), lens, roll), hand=0)
def portrait(who, why, size="medium", side=30., low=0., lens=45, by=.0, lag=.30, drop=None, room=.0, hand=.12, floor=None):
    """stays with the head of a person, also when he kneels, climbs, falls or gets up. side: degrees around him, + = from the right; by: part of the way it comes nearer; room: metres of space in front of his face to the right"""
    h = SIZES[size]; dr = dict(eyes=0., face=.03, close=.16, medium=.42, full=.72, wide=1.0).get(size, .4) if drop is None else drop; a = math.radians(side); n_ = Vector((math.sin(a), -math.cos(a), 0)); r_ = Vector((math.cos(a), math.sin(a), 0))
    def f(c, tr):
        t0 = c.get("t0", 0.); key = ("portrait", id(f)); at = c["head"] if "head" in c else (lambda n, t: Vector(c["where"](n, t)[:3]) + Vector((0, 0, 1.55)))
        if key not in c["memo"]:   # a critically damped spring behind the head, worked out once
            X = sum((at(who, t0 + i / 20) for i in range(8)), Vector()) / 8; V = Vector(); w = 2 / max(lag, .02); O = []
            for i in range(int(c["dur"] * 60) + 40): T = at(who, t0 + i / 60 + .10); A = (T - X) * w * w - V * 2 * w; V += A / 60; X = X + V / 60; O.append(X.copy())
            c["memo"][key] = O
        O = c["memo"][key]; i = clamp(tr * 60, 0, len(O) - 1.001); j = int(i); X = O[j].lerp(O[j + 1], i - j); e = glide(tr / c["dur"], .3, .5); lie = 0. if floor is None else 1 - glide((X.z - floor - .35) / .65, .5, .5); d = h * lens / 36 * (1 - by * e) * (1 + max(0., 1.9 / h - 1) * lie); tg = X - Vector((0, 0, dr * (1 - .7 * lie))) + r_ * room; p = tg + n_ * d + Vector((0, 0, (low * (1 - lie) + .75 * lie) * d / 2)); p.z = max(p.z, .16); return p, tg, lens, 0.
    return _mv("portrait", why, f, hand=hand)
def cuts(parts, why, hand=.12):
    """several cameras in one scene: parts = [(0, move), (second, move), ...]. The people go on without a break, only the view changes. s["cuts"] of the engine and the checks read cam["cuts"]"""
    T = [float(p[0]) for p in parts]; M = [p[1] for p in parts]; assert T[0] == 0 and all(b - a > .3 for a, b in zip(T, T[1:])), "cuts: start at 0, every view longer than .3 s"
    def f(c, tr):
        i = max(j for j in range(len(T)) if T[j] <= tr + 1e-6) if tr >= 0 else 0; end = T[i + 1] if i + 1 < len(T) else c["dur"]; k = ("cuts", i, id(f))
        if k not in c["memo"]: c["memo"][k] = dict(c, dur=max(.1, end - T[i]), memo={}, t0=c.get("t0", 0.) + T[i]) if M[i]["move"] != "track" else c
        return M[i]["fn"](c["memo"][k], tr if M[i]["move"] == "track" else tr - T[i])
    return _mv("cuts", why, f, hand=hand, cuts=T[1:], moves=[m["move"] for m in M])
def push(pos, at, lens, why, by=.25, to=None, t=(0., 1.), ease=(.4, .5), roll=(0., 0.), hand=.25, _n="push"):
    """by: part of the way toward the target; or to=(position, target, lens). t: when it starts and ends (0..1 of the shot), so it can wait for a word"""
    p, a = V3(pos), V3(at); q = (V3(to[0]), V3(to[1]), to[2] if len(to) > 2 else lens) if to else (p.lerp(a, by), a, lens)
    def f(c, tr): e = glide((tr / c["dur"] - t[0]) / max(t[1] - t[0], 1e-3), *ease); return p.lerp(q[0], e), a.lerp(q[1], e), mix(lens, q[2], e), mix(*roll, e)
    return _mv(_n, why, f, hand=hand)
def pull(pos, at, lens, why, by=.35, **k): return push(pos, at, lens, why, by=-by, _n="pull", **k)
def travel(keys, why, hand=.3, _n="travel"):
    """a path through several keys: the speed is the same on both sides of every key"""
    K = [(k[0], (*k[1], *k[2], k[3], k[4] if len(k) > 4 else 0.)) for k in keys]
    def f(c, tr):
        u = clamp(tr / c["dur"], K[0][0], K[-1][0]); i = max(j for j in range(len(K) - 1) if K[j][0] <= u + 1e-9) if len(K) > 1 else 0
        if len(K) == 1: q = K[0][1]
        else:
            def tan(j, m): return 0. if j in (0, len(K) - 1) else _pchip(K, j, m)
            h = K[i + 1][0] - K[i][0]; x = (u - K[i][0]) / h; A = (2 * x ** 3 - 3 * x * x + 1, (x ** 3 - 2 * x * x + x) * h, 3 * x * x - 2 * x ** 3, (x ** 3 - x * x) * h); q = [A[0] * K[i][1][m] + A[1] * tan(i, m) + A[2] * K[i + 1][1][m] + A[3] * tan(i + 1, m) for m in range(8)]
        return V3(q[0:3]), V3(q[3:6]), q[6], q[7]
    return _mv(_n, why, f, hand=hand)
def _pchip(K, j, m):
    a, b = [(K[q + 1][1][m] - K[q][1][m]) / (K[q + 1][0] - K[q][0]) for q in (j - 1, j)]
    if a * b <= 0: return 0.
    h0, h1 = K[j][0] - K[j - 1][0], K[j + 1][0] - K[j][0]; w1, w2 = 2 * h1 + h0, h1 + 2 * h0; return (w1 + w2) / (w1 / a + w2 / b)   # never overshoots a key
def point(c, who, tr, h):
    """a person (name) or a fixed point"""
    if isinstance(who, str): x, y, z, k = c["where"](who, tr); return Vector((x, y, z + h * k))
    return Vector((who[0], who[1], who[2] if len(who) > 2 else h))
def orbit(who, why, frm, to, r=3., h=1.2, z=(0., 0.), lens=42, t=(0., 1.), ease=(.4, .45), hand=.2):
    """frm, to: degrees around the person (0 = from the front of the stage, 90 = from the right); z: how far the camera is above the look height at start and end"""
    def f(c, tr): e = glide((tr / c["dur"] - t[0]) / max(t[1] - t[0], 1e-3), *ease); a = math.radians(mix(frm, to, e)); p = point(c, who, tr, h); return p + Vector((math.sin(a) * r, -math.cos(a) * r, mix(*z, e))), p, lens, 0.
    return _mv("orbit", why, f, hand=hand)
def crane(pos, at, to, lens, why, t=(0., 1.), late=.12, hand=.1):
    """to=(position, target): the camera travels, the look follows late (part of the move)"""
    p, a, p1, a1 = V3(pos), V3(at), V3(to[0]), V3(to[1])
    def f(c, tr): u = (tr / c["dur"] - t[0]) / max(t[1] - t[0], 1e-3); e, g = glide(u, .4, .5), glide((u - late) / (1 - late), .4, .5); return p.lerp(p1, e), a.lerp(a1, g), lens, 0.
    return _mv("crane", why, f, hand=hand)
def reveal(pos, at, lens, why, slide=(-1.2, 0, 0), t=(0., .7), hand=.15):
    """starts moved to the side (behind a door frame, a shoulder, a tree) and comes to rest at pos. Something must really stand in front at the start"""
    p, a, d = V3(pos), V3(at), V3(slide)
    def f(c, tr): e = 1 - glide((tr / c["dur"] - t[0]) / max(t[1] - t[0], 1e-3), .2, .7); return p + d * e, a + d * e * .72, lens, 0.
    return _mv("reveal", why, f, hand=hand)
def track(who, why, off=(0., -4., .2), h=1.15, lens=40, lag=.22, lead=.35, hand=.35):
    """goes along with a person. lag: seconds the camera is behind; lead: metres it looks ahead of a walk"""
    def f(c, tr):
        key = ("track", id(f))
        if key not in c["memo"]:   # a critically damped spring behind the person, worked out once for the whole shot
            n = int(c["dur"] * 60) + 40; w = 2 / max(lag, .02); X = point(c, who, 0., h); V = Vector(); O = []
            for i in range(n): T = point(c, who, i / 60, h); A = (T - X) * w * w - V * 2 * w; V += A / 60; X = X + V / 60; O.append((X.copy(), V.copy()))
            c["memo"][key] = O
        O = c["memo"][key]; i = clamp(tr * 60, 0, len(O) - 1.001); j = int(i); X, V = O[j][0].lerp(O[j + 1][0], i - j), O[j][1].lerp(O[j + 1][1], i - j); sp = V.length; d = V / sp * lead * ss(sp / 1.2) if sp > 1e-4 else Vector()
        return X + V3(off) + d * .6, X + d, lens, 0.
    return _mv("track", why, f, hand=hand)
def whip(pos, at, to, lens, why, t=.5, dur=.2, over=.05, hand=.15):
    """t: second it starts; to: the new target. Use blur=1 on the shot. Cut in the middle of it to hide a cut (the next shot arrives with the same direction)"""
    p, a, b = V3(pos), V3(at), V3(to)
    def f(c, tr): u = clamp((tr - t) / dur); v = tr - t - dur; e = glide(u, .35, .35) + (over * math.exp(-v * 11) * math.sin(v * 21) if v > 0 else 0); d0, d1 = a - p, b - p; r = mix(d0.length, d1.length, clamp(e)); q = d0.normalized().rotation_difference(d1.normalized()); d = Quaternion().slerp(q, e) if 0 <= e <= 1 else Quaternion(q.axis, q.angle * e); return p, p + (d @ d0.normalized()) * r, lens, 0.
    return _mv("whip", why, f, hand=hand)
def dollyzoom(who, why, d0=4.5, d1=2.0, lens=60, h=1.3, side=0., low=0., t=(0., 1.), hand=0.):
    """d0 -> d1 metres from the person while the lens changes, so they stay exactly the same size. Once per film at most: the moment the world tips over"""
    def f(c, tr): e = glide((tr / c["dur"] - t[0]) / max(t[1] - t[0], 1e-3), .4, .45); d = mix(d0, d1, e); a = math.radians(side); p = point(c, who, 0., h); return p + Vector((math.sin(a) * d, -math.cos(a) * d, low * d / d0)), p, lens * d / d0, 0.
    return _mv("dollyzoom", why, f, hand=hand)
def rack(pos, at, lens, why, a, b, t, dur=.35):
    """a, b: person or distance in metres; t: second at which the sharpness starts to move. Use a small fstop (1.2 to 1.8)"""
    return _mv("rack", why, lambda c, tr: (V3(pos), V3(at), lens, 0.), hand=0, focus=[(0, a), (t, a), (t + dur, b)])
def where_from(keys, scale=lambda t: 1.):
    """a person's place at any second, from the keys of the shot (walks are even, not springy): what the camera follows"""
    def f(t):
        x, y = keys[0][2], keys[0][3]
        for a, b in zip(keys, keys[1:]): tr = b[5] if len(b) > 5 else .3; e = clamp((t - b[0]) / max(tr, .01)); x, y = (mix(a[2], b[2], e), mix(a[3], b[3], e)) if t > b[0] else (x, y)
        return x, y, 0., scale(t)
    return f
def handheld(t, amount):
    """a breath of life for a moving camera, slower and smaller than shaking hands"""
    w = lambda a, b, c: math.sin(t * a + b) + .45 * math.sin(t * a * 1.93 + c); return Vector((w(1.3, 0, 1), w(.9, 4, 2), w(1.6, 2, 5))) * .011 * amount

# ------------------------------------------------------------------ eyes and faces
def blinks(frames, seed, first=.5):
    """ticks at which a blink starts. People blink when the head turns or the look moves far, about every 2 to 5 s when calm, and not while they stare in fear"""
    r = random.Random(seed); N = len(frames); hd = []
    for m, p in frames: d = m.to_3x3() @ (Quaternion((0, 0, 1), p.get("yaw", 0)) @ Vector((1, 0, 0))); hd.append(math.atan2(d.y, d.x))
    turn = lambda i, n=7: abs((hd[min(i + n, N - 1)] - hd[i] + PI) % (2 * PI) - PI); stare = lambda i: frames[min(int(i), N - 1)][1].get("wide", 1) > 1.22; out = []; nx = r.uniform(.9, 2.6) * 30; i = 0
    while i < N + 30:
        if i < N and i > 3 and turn(i) > .55 and (not out or i - out[-1] > 20): out.append(i + 1); nx = i + r.uniform(2., 4.6) * 30; i += 18; continue
        if i >= nx:
            if not stare(i) and i > first * 30: out.append(i); r.random() < .14 and out.append(i + 9)
            nx = i + r.uniform(1.8, 4.8) * 30
        i += 1
    return out
def act_face(o, faces=(), eyes=(), at=None, cam=None):
    """small acting on top of the poses.
      faces=[(second, dict(brow=.6, wide=1.25, smile=-.4), how long)]    a flash of feeling: in fast (.1 s), out slower (.25 s)
      eyes=[(second, target)]   target: person name, point or None (back). The eyes jump there in one picture, the head follows .1 s later, half the way
    o: [(root matrix, pose)] of the whole shot; at(target, tick) -> world point; cam(tick) -> camera position: the head never turns so far away that we lose the face, the eyes do the rest"""
    out = []; y = [0., 0.]; near, w = True, 1.
    for g, (m, p) in enumerate(o):
        t = g / 30; q = dict(p)
        for t0, d, n in faces:
            e = ss((t - t0) / .10) * (1 - ss((t - t0 - n) / .25))
            if e > 0: q.update({k: mix(q.get(k, 1 if k == "wide" else 0), v, e) for k, v in d.items()})
        if eyes:
            def aim(tt):
                k = [e for e in eyes if e[0] <= tt]
                if not k or k[-1][1] is None: return None
                hd = m @ (Vector(p["hip"]) + Vector((math.sin(p.get("lean", 0)), 0, math.cos(p.get("lean", 0)))) * .86); v = m.to_3x3().inverted() @ (at(k[-1][1], g) - hd); return math.atan2(v.y, v.x), math.atan2(v.z, math.hypot(v.x, v.y))
            a, b = aim(t), aim(max(t - .1, 0)); tg = (clamp(b[0], -1.2, 1.2) * .62, -clamp(b[1], -.7, .7) * .45) if b else None
            for i in (0, 1): y[i] += ((tg[i] - (q.get("yaw", 0), q.get("nod", 0))[i] if tg else 0) - y[i]) * (.24 if g else 1)
            q["yaw"], q["nod"] = q.get("yaw", 0) + y[0], q.get("nod", 0) + y[1]
            if cam and tg:
                v = m.to_3x3().inverted() @ (Vector(cam(g)) - m.translation); c = math.atan2(v.y, v.x); d = (q["yaw"] - c + PI) % (2 * PI) - PI
                near = abs(d) < (2.95 if near else 2.65) if out else abs(d) < 2.85; w = w + clamp(near - w, -.17, .17) if out else float(near)   # slack and a soft change: a head that rests at the limit must not jump
                if abs(d) > 1.12: q["yaw"] = mix(q["yaw"], clamp(q["yaw"] - math.copysign(abs(d) - 1.12, d), -1.45, 1.45), w * ss((abs(d) - 1.12) / .15))
            if a: q["lx"] = clamp((a[0] - q["yaw"]) * 1.7, -1.1, 1.1); q["lz"] = clamp((a[1] + q["nod"]) * 1.7, -1., 1.)
        out.append((m, q))
    return out

def head_angles(o, cam):
    """how far each head is turned away from the camera (radians), measured the way toon25.py does it"""
    A = []
    for g, (m, p) in enumerate(o):
        d = m.to_3x3() @ (Quaternion((0, 0, 1), p.get("yaw", 0)) @ Vector((1, 0, 0))); P, T = map(Vector, cam(g)); O = m.translation; v = Vector((P.x - O.x, P.y - O.y, 0)).normalized(); w = Vector((P.x - T.x, P.y - T.y, 0)).normalized(); v = w.lerp(v, .5); A.append((math.atan2(d.y, d.x) - math.atan2(v.y, v.x) + PI) % (2 * PI) - PI)
    return A
def view_changes(o, cam):
    """[(second, from, to)] every time the drawing of the head changes: three-quarter, side, behind"""
    v = ["behind" if abs(a) > BACK else "side" if abs(a) > 1.03 else "front" for a in head_angles(o, cam)]; return [(round(i / 30, 2), a, b) for i, (a, b) in enumerate(zip(v, v[1:]), 1) if a != b]
BACK = 1.691   # toon25: from here on (97 degrees from the camera) a head is drawn from behind
def steady_view(o, cam, **kw):
    """no flicker between the three drawings of a head: three-quarter, side, from behind"""
    return _steady(_steady(o, cam, **kw), cam, edge=BACK, gap=.06)
def _steady(o, cam, edge=1.03, gap=.075, turn=.15, short=12):
    """a drawn head has a side view and a three-quarter view, and the far eye pops in or out where they meet (about 59 degrees from the camera). A head that rests near that angle flickers.
    So the head stays on its side of the angle until it clearly turns, a visit of less than .4 s to the other view is left out, and the change itself goes fast. cam(tick) -> (camera position, where it looks); the angle is measured the way toon25.py does it"""
    A = head_angles(o, cam)
    side = []; st = abs(A[0]) > edge if A else 0
    for a in A: st = (abs(a) > edge - turn) if st else (abs(a) > edge + turn); side.append(st)
    i = 0
    while i < len(side):
        j = i
        while j < len(side) and side[j] == side[i]: j += 1
        if i > 0 and j < len(side) and j - i < short: side[i:j] = [side[i - 1]] * (j - i); i = 0; continue
        if i == 0 and j < min(len(side), short) and len(set(side[j:j + short])) == 1: side[:j] = [side[j]] * j; continue   # a scene never opens with a view that is gone after a blink
        i = j
    out = []; off = 0.
    for (m, p), a, st in zip(o, A, side):
        b = abs(a)
        if b >= 2.2: off = 0.; out.append((m, p)); continue   # clearly from behind: nothing to hold
        w = max(b, edge + gap) if st else min(b, edge - gap); off += clamp((w - b) - off, -.16, .16) if out else w - b; c = b + off
        if out and (c > edge) != st: c = edge + (gap if st else -gap) * .6; off = c - b
        out.append((m, dict(p, yaw=p.get("yaw", 0) + (c - b) * math.copysign(1, a)) if abs(c - b) > 1e-4 and b < 2.2 else p))
    return out

# ------------------------------------------------------------------ light and air (need bpy; imported late so the camera part can be tested without it)
def lit_people(mats, k=.85, ref=1., keep=.30):
    """drawn people take the real light of the set: a lamp warms them when they come near, blinds put stripes on them, a door frame darkens them.
    k: how much it counts (0 = flat drawing as before), ref: light that leaves the drawn colour as it is, keep: how much colour stays in full shadow.
    The light is measured on a flat card that faces the camera and leans toward the main light, so faces never get ugly shading. Returns the sockets [k, ref, keep, lean] of every material; lean = vector toward the main light plus up"""
    out = []
    for m in mats:
        n, l = m.node_tree.nodes, m.node_tree.links; e = next(q for q in n if q.type == "EMISSION"); src = e.inputs[0].links[0].from_socket
        g = n.new("ShaderNodeNewGeometry"); up = n.new("ShaderNodeVectorMath"); up.operation = "ADD"; up.inputs[1].default_value = (0, 0, .35); nm = n.new("ShaderNodeVectorMath"); nm.operation = "NORMALIZE"; d = n.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = (1, 1, 1, 1); s = n.new("ShaderNodeShaderToRGB")
        l.new(g.outputs["Incoming"], up.inputs[0]); l.new(up.outputs[0], nm.inputs[0]); l.new(nm.outputs[0], d.inputs["Normal"]); l.new(d.outputs[0], s.inputs[0]); V = []
        for v in (k, ref, keep): q = n.new("ShaderNodeValue"); q.outputs[0].default_value = v; V.append(q.outputs[0])
        dv = n.new("ShaderNodeVectorMath"); dv.operation = "DIVIDE"; l.new(s.outputs[0], dv.inputs[0]); l.new(V[1], dv.inputs[1])
        # soft shoulder: x / (1 + .35 x) * 1.35 keeps bright light from burning the skin
        a = n.new("ShaderNodeVectorMath"); a.operation = "SCALE"; a.inputs["Scale"].default_value = .35; b = n.new("ShaderNodeVectorMath"); b.operation = "ADD"; b.inputs[1].default_value = (1, 1, 1); c = n.new("ShaderNodeVectorMath"); c.operation = "DIVIDE"; f = n.new("ShaderNodeVectorMath"); f.operation = "SCALE"; f.inputs["Scale"].default_value = 1.35
        l.new(dv.outputs[0], a.inputs[0]); l.new(a.outputs[0], b.inputs[0]); l.new(dv.outputs[0], c.inputs[0]); l.new(b.outputs[0], c.inputs[1]); l.new(c.outputs[0], f.inputs[0])
        mx = n.new("ShaderNodeVectorMath"); mx.operation = "MAXIMUM"; l.new(f.outputs[0], mx.inputs[0]); l.new(V[2], mx.inputs[1]); w = n.new("ShaderNodeMix"); w.data_type = "RGBA"; I = [q for q in w.inputs if q.type == "RGBA"]; I[0].default_value = (1, 1, 1, 1); l.new(V[0], w.inputs[0]); l.new(mx.outputs[0], I[1])
        t = n.new("ShaderNodeVectorMath"); t.operation = "MULTIPLY"; l.new(src, t.inputs[0]); l.new([q for q in w.outputs if q.type == "RGBA"][0], t.inputs[1]); l.new(t.outputs[0], e.inputs[0]); out.append((*V, up.inputs[1]))
    return out
def _card(name, V, F, A, h, k=1.):
    """see-through glowing card; A = strength at every corner"""
    import bpy; from toon25 import vcol_mat; from toonrig import lin
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); c = lin(h); at.data.foreach_set("color", [q for a in A for q in (*(x * k for x in c), a)]); key = "_cinema_card"; m = bpy.data.materials.get(key) or vcol_mat(key, True); m.name = key; me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; return o
def shaft(a, b, w0, w1, h="#ffd9a0", alpha=.16, n=10):
    """a beam of light in dusty air from a (window, lamp) to b (where it lands): soft at both sides and fading toward the end. Costs almost nothing, real fog costs a lot"""
    a, b = Vector(a), Vector(b); d = (b - a).normalized(); s = d.cross(Vector((0, 1, 0))).normalized(); V, F, A = [], [], []; R = 6
    for i in range(R + 1):
        u = i / R; c = a.lerp(b, u); w = mix(w0, w1, u)
        for j in range(n + 1): q = j / n * 2 - 1; V.append(tuple(c + s * q * w / 2)); A.append(alpha * (1 - ss(abs(q))) * (1 - u) ** .8 * ss(u * 8 + .25))
    for i in range(R):
        for j in range(n): k = i * (n + 1) + j; F.append((k, k + 1, k + n + 2, k + n + 1))
    return _card("shaft", V, F, A, h)
def disc(c, r, h="#ffd9a0", alpha=.5, n=20, rings=6):
    """round soft glow around a lamp, facing the camera"""
    V, F, A = [tuple(c)], [], [alpha]
    for i in range(1, rings + 1): u = i / rings; V += [(c[0] + math.cos(2 * PI * j / n) * r * u, c[1], c[2] + math.sin(2 * PI * j / n) * r * u) for j in range(n)]; A += [alpha * (1 - u) ** 2.2] * n
    F += [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)]; F += [(1 + (i - 1) * n + j, 1 + i * n + j, 1 + i * n + (j + 1) % n, 1 + (i - 1) * n + (j + 1) % n) for i in range(1, rings) for j in range(n)]
    return _card("disc", V, F, A, h)
def haze(y, h, alpha=.22, x=(-9, 9), z=(0, 5.5)):
    """a veil of air at depth y, thick at the ground: what is behind it gets paler. Two or three of them give a set real depth"""
    R = 8; V = [(q, y, mix(*z, i / R)) for i in range(R + 1) for q in x]; return _card("haze", V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(R)], [alpha * (1 - ss(i // 2 / R)) for i in range(2 * R + 2)], h)
def stripes(x, y, z, w, hgt, n=7, open_=.55, mat="#2a2436", tilt=.5):
    """window blinds: the real light behind them puts stripes on the room and on lit people. Returns the slats"""
    from storykit import S; g = hgt / n; return [S((w, .02, g * (1 - open_) / max(math.cos(tilt), .3)), (x, y, z - hgt / 2 + g * (i + .5)), mat, hull=0, rot=(tilt, 0, 0)) for i in range(n)]
def grade(shadow="#ffffff", light="#ffffff", contrast=1., sat=1., amount=1.):
    """colour of the finished picture: cool or purple shadows, warm lights. Goes behind the bloom in the same picture chain"""
    import bpy; from toonrig import lin
    sc = bpy.context.scene; t = sc.compositing_node_group
    if not t: return None
    out = next(n for n in t.nodes if n.bl_idname == "NodeGroupOutput"); src = out.inputs[0].links[0].from_socket; cb = t.nodes.new("CompositorNodeColorBalance"); S_ = {s.name + "/" + s.type: s for s in cb.inputs}
    def put(name, v):
        for s in cb.inputs:
            if s.name == name and s.type == ("RGBA" if isinstance(v, tuple) else "VALUE"): s.default_value = v
    n3 = lambda h: (lambda c: tuple(x / max(sum(c) / 3, 1e-4) for x in c))(lin(h)); a, b = n3(shadow), n3(light); put("Lift", (*[1 + max(0, q - 1) * .012 * amount for q in a], 1)); put("Gain", (*[mix(1, q, .16 * amount) for q in b], 1)); put("Gamma", (1 / contrast,) * 3 + (1,)); t.links.new(src, cb.inputs["Image"]); last = cb.outputs[0]
    if sat != 1: hs = t.nodes.new("CompositorNodeHueSat"); hs.inputs["Saturation"].default_value = sat; t.links.new(last, hs.inputs["Image"]); last = hs.outputs[0]
    t.links.new(last, out.inputs[0]); return cb
