"""Living shadows for toon25 films: they are creatures with their own body and their own laws, not scaled-up people.
  Beast   a hunched giant: long arms, claws, horned collar, ragged back, smoke instead of legs, always tied to its owner's feet
  Wisp    a small person-shaped shadow (soft blue): clear silhouette, flame tips, can be torn off, stretched, puddled
  Cast    the shadow a real lamp throws: every point of a drawing is projected from the lamp onto a wall or the floor
  Tether  the dark band on the ground between a shadow and its owner"""
from toon25 import *
import toon25
def nz(x, y, t): return .5 * math.sin(x * 2.1 + t * 1.3) + .3 * math.sin(y * 3.7 - t * 2.1 + x) + .2 * math.sin((x + y) * 6.1 + t * 3.3)
WISP = dict(LOOKS["hero"], dark=dict(body="#0b1030", rim="#7cc4ff", eye="#f2fbff", halo="#3f9cff", rk=1.5, ek=2.2), mat="wraithb")
BEAST = dict(kind="beast", top="#000000", pants="#000000", skin="#000000", hair="#000000", shoe="#000000", hairdef=SLICK, dark=dict(body="#160510", rim="#ff4470", eye="#ffc42e", rk=1.5, ek=2.2), mat="wraith", al=(.56, .56), reach=1.62, sh=.40, hs=1.7, arm=.105, head=1.0)
class Wisp(Toon):
    """warp settings (set every frame by the film): puddle 0..1 sinks into the ground, pull = (x, y) screen lean that grows toward the feet (still held there), flick = flame strength"""
    def __init__(s, nm, look=WISP, off=0): super().__init__(nm, look, off); s.puddle = 0; s.pull = (0, 0); s.flick = 1; s.LW = .020; s.cs = 0
    def set(s, i, cam, tgt, T=0):
        s.start(i, cam, tgt); s.joints(); s.draw(); s.contact(); t = i / 30
        def w(x, y, z):
            h = clamp(y / 1.9); q = (1 - h) ** 2; a = .012 * s.flick; x += a * (1 + 2.2 * q) * nz(x * 4, y * 5, t * 2.4); y += a * .8 * nz(y * 5 + 3, x * 4, t * 2.1)
            if s.pull != (0, 0): x += s.pull[0] * q; y += s.pull[1] * q; x = x if q < .3 else mix(x, s.pull[0] * q, .55 * ss((q - .3) / .7))  # the lower body is drawn out like syrup
            if s.puddle: y *= 1 - .97 * s.puddle; x *= 1 + .9 * s.puddle * (1 - s.puddle * .55)
            return x, y, z
        s.build(w)
class Beast(Toon):
    def __init__(s, nm="B", look=BEAST, off=0): super().__init__(nm, look, off); s.puddle = 0; s.LW = .026; s.cs = 0; s.tail = None; s.rage = 0; s.grow = 1
    def set(s, i, cam, tgt, T=0):
        """tail: world point of the owner's feet; rage 0..1 more spikes and a wider mouth; puddle 0..1 melts into the ground"""
        s.start(i, cam, tgt); s.joints(); s.body(); s.contact(); t = i / 30
        def w(x, y, z):
            h = clamp(y / 2.2); q = (1 - h); a = .020 * (1 + s.rage); x += a * (1 + 2.6 * q * q) * nz(x * 2.6, y * 3.2 - t * 2.2, t * 1.7); y += a * nz(y * 3 + 3, x * 3, t * 1.9)
            if s.puddle: u = s.puddle; y = y * (1 - ss(u)) + .05 * u * (1 + math.sin(x * 7 + t * 9)) * (1 - u); x *= 1 + 1.1 * math.sin(PI * min(u * .62, 1)) * (1 - h * .4)
            return x, y, z
        s.build(w)
    def body(s):
        t = s.i / 30; H, N = Vector(s.Hp[:2]), Vector(s.Np[:2]); ax = N - H; ln = max(ax.length, .3); ax = ax.normalized() if ax.length > 1e-3 else Vector((0, 1)); pv = Vector((-ax.y, ax.x)); B = lambda a, b: tuple(H + ax * a + pv * b); s.ax = ax; s.tz = 0; fz = s.fz; side = clamp(abs(s.fx)); f = 1 if s.fx >= 0 else -1; z = 0
        # smoke instead of legs: a wide skirt that narrows into the tail on the ground
        tl = s.S2(s.tail)[:2] if s.tail is not None else (H.x, 0); tl = (clamp(tl[0], H.x - 1.3, H.x + 1.3), clamp(tl[1], -.06, .10)); W = lambda q, a=.05: a * math.sin(t * 3.1 + q * 1.7) + a * .6 * math.sin(t * 5.3 + q * 2.9)
        L_, R_ = [], []
        for j in range(8): u = j / 7; c = (mix(H.x, tl[0], u ** 1.6) + W(j, .03 + .05 * u), mix(H.y + .10, tl[1] + .02, u ** .85)); w = mix(.40, .16, u) * (1 + .28 * math.sin(PI * u)) + (.05 * (j % 2)) * (1 - u * .4); L_.append((c[0] - w, c[1])); R_.append((c[0] + w, c[1] + .02))
        l_, r_ = spline(L_, False, 4), spline(R_, False, 4); n = len(l_); s.shape(l_ + r_[::-1], z, "#000", 1, faces=[(i, i + 1, 2 * n - 2 - i, 2 * n - 1 - i) for i in range(n - 1)])
        for j in range(7): u = (j + .5) / 7; e = L_ if j % 2 else R_; p = e[min(7, 1 + j)]; g = -1 if j % 2 else 1; ph = (t * .9 + j * .31) % 1; tip = (p[0] + g * (.10 + .30 * ph), p[1] + .12 + .42 * ph); r = .10 * (1 - ph) ** .6; s.tube([p, (p[0] + g * (.08 + .1 * ph), p[1] + .02 + .16 * ph), tip], [r * 1.5, r, r * .06], z, "#000", .8, 0, 0, k=4, cap0=True)
        # hunched trunk: huge shoulders, thin waist
        w1 = mix(.50, .42, side); hp = .12 * side * f; s.shape(spline([B(-.05, .26), B(ln * .35, .25), B(ln * .72, w1 * .96), B(ln * 1.02, w1 * .88), B(ln * 1.20, w1 * .42), B(ln * 1.24, 0), B(ln * 1.20, -w1 * .42), B(ln * 1.02, -w1 * .88), B(ln * .72, -w1 * .96), B(ln * .35, -.25), B(-.05, -.26)], True, 4), z, "#000", 1)
        # ragged back and horned collar: the owner's cape and collar gone wild
        for j in range(9): a = -1 + 2 * j / 8; b = B(ln * (1.14 - .26 * a * a), a * w1 * .92); n = Vector((b[0] - H.x, b[1] - (H.y + ln * .45))).normalized(); q = (.15 + .10 * (j % 2) + .12 * s.rage) * (1 + .22 * math.sin(t * 6 + j * 1.9)); wv = Vector((-n.y, n.x)); c = Vector(b) - n * .06; s.shape([tuple(c + wv * .085), tuple(c + n * q * .55 + wv * (.045 + .03 * math.sin(t * 4 + j))), tuple(c + n * (q + .06) - wv * .03), tuple(c + n * q * .4 - wv * .06), tuple(c - wv * .085)], z, "#000", .9)
        # a ragged web between arm and body: no holes to see the street through, and the more it lifts its arms the more it looks like a wing
        for i in (0, 1):
            a, b, e = s.arms[i]; sd = 1 if a[0] >= H.x else -1; hp_ = (H.x + sd * .20, H.y + .06); el = Vector(b[:2]); P = [(a[0], a[1] + .02), lerp2(a[:2], b[:2], .5), tuple(el)]
            for j in range(1, 6): u = j / 6; m = Vector(lerp2(b[:2], hp_, u)); c = Vector(lerp2(a[:2], hp_, .5)); P.append(tuple(m.lerp(c, (.30 if j % 2 else .02) + .03 * math.sin(t * 4 + j))))
            P += [hp_, (H.x - sd * .05, H.y + .1), (H.x, N.y)]; s.shape(P, z, "#000", .8); s.disc(a[0], a[1] - .01, z, .19, .17, "#000", 1)
        # arms
        for i in (0, 1):
            a, b, e = s.arms[i]; r = s.K["arm"]; s.tube([a, lerp2(a, b, .5), b, lerp2(b, e, .5), e], [r * 1.65, r * 1.45, r * .95, r * 1.25, r * .92], z, "#000", 1, 0, 0, cap0=True); d = Vector((b[0] - a[0], b[1] - a[1])).normalized(); el = Vector((b[0], b[1])); o = Vector((-d.y, d.x)); o = o if o.x * (b[0] - H.x) > 0 else -o; s.shape([tuple(el + d * .10), tuple(el + o * .24 + d * .10), tuple(el - d * .12)], z, "#000", .9); s.hand(i, z)
        s.beast_head(B, ln, f, side)
    def beast_head(s, B, ln, f, side):
        p = s.p; t = s.i / 30; c = Vector(B(ln * 1.30, 0)) + Vector((f * side * .26 + .10 * math.sin(s.th) * 1, -.02 - .10 * p.get("nod", 0))); r = .27; tl = p.get("tilt", 0) + (-.12 * f * side); co, si = math.cos(tl), math.sin(tl); Q = lambda x, y: (c.x + x * co - y * si, c.y + x * si + y * co); sT, cT = math.sin(s.th), math.cos(s.th); op = clamp(p.get("open", 0)); fl = lambda j: .05 * math.sin(t * 7 + j * 2.3)
        top = [Q(r * 1.02, -.02), Q(r * 1.16, .16), Q(r * .92, .24), Q(r * 1.35 + fl(1), .62 + fl(2)), Q(r * .55, .33), Q(r * .30, .50 + fl(3)), Q(r * .04, .35), Q(-r * .28, .52 + fl(4)), Q(-r * .55, .33), Q(-r * 1.35 + fl(5), .62 + fl(6)), Q(-r * .92, .24), Q(-r * 1.16, .16), Q(-r * 1.02, -.02)]; jaw = [Q(-r * .78, -.24 - .10 * op), Q(-r * .26, -.38 - .16 * op), Q(r * .26, -.38 - .16 * op), Q(r * .78, -.24 - .10 * op)]
        s.shape(top + jaw, 0, "#000", 1)
        if cT < -.2: return
        for g in (-1, 1):  # slit eyes, angled down to the nose
            q = clamp(cT + g * sT * .55 + .15); x = g * .125 * (.55 + .45 * abs(cT)) + sT * .13
            if q < .12: continue
            w = .098 * q; h = .052 * (1 + .25 * s.rage) * (1 if p.get("wide", 1) > .3 else .15); wd = clamp((p.get("wide", 1) - 1) * 3) * .05; pts = [Q(x + g * w, .105 + wd), Q(x + g * w * .25, .085 + wd * 1.4), Q(x - g * w, -.005 + wd * .4), Q(x - g * w * .55, -.045), Q(x + g * w * .45, .0 - .2 * h)]; s.eye_glow(pts, Q(x, .04), 0, w * .9, h * 1.2)
        # its owner's curled moustache, grown wild: the one thing that says whose shadow this is
        for g in (-1, 1): s.tube([Q(sT * .12 + g * a, b) for a, b in ((.015, -.085), (.12, -.125), (.25, -.115), (.35, -.02), (.35, .10), (.285, .125))], [.022, .040, .036, .026, .015, .004], .013, "!#ffb52e", 1, 0, 0, k=3, cap0=True)
        if op > .12 or s.rage > .3:  # a torn glowing mouth
            m = max(op, .25 * s.rage); w = .20 * (.5 + .5 * abs(cT)); x0 = sT * .12; U = [Q(x0 - w + 2 * w * j / 8, -.16 + (.030 if j % 2 else -.012)) for j in range(9)]; D = [Q(x0 - w * .82 + 2 * w * .82 * j / 8, -.16 - .20 * m * math.sin(PI * (j + .6) / 9.2) + (.028 if j % 2 else 0)) for j in range(9)]; s.add(U + D[::-1], .012, s.col("!" + s.dark["eye"], 1.9), [(j, j + 1, 16 - j, 17 - j) for j in range(8)], front=.05); s.soft(*Q(x0, -.2), .02, .34, .22, lin(s.dark["eye"]), .22)

class MeshO:
    """world-space mesh with vertex colours, rebuilt every frame"""
    def __init__(s, nm, mat): me = bpy.data.meshes.new(nm); me.materials.append(shared(mat)); s.o = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(s.o); s.o.visible_shadow = False; s.objs = [s.o]
    def put(s, V, F, C):
        me = s.o.data; me.clear_geometry()
        if V: me.from_pydata(V, [], F); at = me.color_attributes.get("Col") or me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", [q for w in C for q in w]); me.update()
class Cast(MeshO):
    def __init__(s, nm, mat="solid"): super().__init__(nm, mat)
    def throw(s, toon, lamp, wall=None, off=.0, only_dark=True):
        """lamp: position; wall: y of a wall that faces the camera (None: floor z=0). True geometry: closer lamp, bigger shadow."""
        V = [Vector(q) for q in ((o_.co) for o_ in toon.o.data.vertices)]; at = toon.o.data.color_attributes["Col"].data; C = [tuple(a.color) for a in at]; F = [tuple(p.vertices) for p in toon.o.data.polygons]; o = []
        for v in V: d = v - lamp; k = (wall - lamp.y) / (d.y if abs(d.y) > .02 else .02) if wall is not None else -lamp.z / (d.z if d.z < -.02 else -.02); q = lamp + d * k; o.append((q.x, wall - off - (v.y - lamp.y) * 0 - (d.dot(Vector((0, -1, 0))) + d.length) * 0, q.z) if wall is not None else (q.x, q.y, .02 + off))
        # keep the drawing order of the original (rim behind fill behind eyes) as tiny distances from the wall
        c = toon.cc; R = toon.O
        for i, v in enumerate(V): e = (v - R).dot(c) / toon.k; x, y, z = o[i]; o[i] = (x, y - .10 - e * .9, z) if wall is not None else (x, y, z + .01 + (e + .06) * .05)
        s.put(o, F, C); return (wall - lamp.y) / max(.02, (toon.O.y - lamp.y)) if wall is not None else 0
class Tether(MeshO):
    def __init__(s, nm, rim="#ff4470", body="#160510"): super().__init__(nm, "solid"); s.rim, s.body = lin(rim), lin(body)
    def lay(s, A, B, w0, w1, t, bow=.12, z=.03, amp=1.):
        """a living band on the ground from A to B"""
        d = Vector((B.x - A.x, B.y - A.y)); ln = d.length
        if ln < .02: s.put([], [], []); return
        d /= ln; n = Vector((-d.y, d.x)); V, F, C = [], [], []; M = 18
        for g, (k, c, h) in enumerate(((1.0, tuple(q * .55 for q in s.rim), z), (.80, s.body, z + .012))):
            b = len(V)
            for j in range(M + 1):
                u = j / M; c0 = Vector((A.x, A.y)) + d * ln * u + n * (bow * math.sin(PI * u) + .05 * amp * math.sin(u * 9 - t * 5) * math.sin(PI * u)); w = mix(w0, w1, u) * (1 - .42 * math.sin(PI * u)) * (1 + .12 * amp * math.sin(u * 14 - t * 7)); w *= min(1, (min(u, 1 - u) / .07 + .05)) ** .5; w = w * .97 if g else w + .010
                for q in (-1, 1): V.append((c0.x + n.x * w * q, c0.y + n.y * w * q, h)); C.append((*c, 0))
            F += [(b + 2 * j, b + 2 * j + 1, b + 2 * j + 3, b + 2 * j + 2) for j in range(M)]
        s.put(V, F, C)
class Strands(MeshO):
    """sticky threads between the soles and a shadow that is being torn away; n threads snap one after the other as k goes from 0 to 1"""
    def __init__(s, nm, rim="#7cc4ff", body="#0b1030"): super().__init__(nm, "solid"); s.rim, s.body = lin(rim), lin(body)
    def pull(s, A, B, k, t, cam, n=7, w=.07):
        V, F, C = [], [], []; M = 14
        for i in range(n):
            cut = (i * 5 % n + 1) / (n + .2); a = Vector(A[i % len(A)]) + Vector((.07 * math.sin(i * 2.1), .05 * math.cos(i * 3.3), .01)); b = Vector(B) + Vector((.13 * math.sin(i * 1.7), .06 * math.cos(i * 2.9), .16 * math.sin(i * 2.3))); back = clamp((k - cut) / .10) if k > cut else 0; ends = [(0, 1)] if not back else [(0, mix(.5, .0, ss(back))), (mix(.5, 1, ss(back)), 1)]
            for u0, u1 in ends:
                if u1 - u0 < .03: continue
                P = []
                for j in range(M + 1): u = mix(u0, u1, j / M); q = a.lerp(b, u); q.z += -.16 * math.sin(PI * u) * (1 - k * .7) + .018 * math.sin(u * 20 + t * 38 + i) * k; q.z = max(q.z, .02); P.append((q, w * (1 - .72 * k * math.sin(PI * u)) * (1 - .5 * i / n) * (1 if not back else .8)))
                for g, (e, c, o) in enumerate(((.013, tuple(q * 1.5 for q in s.rim), 0), (0, s.body, .02))):
                    b0 = len(V)
                    for j, (q, r) in enumerate(P): d = (P[min(j + 1, M)][0] - P[max(j - 1, 0)][0]); vd = (cam - q).normalized(); m = d.cross(vd).normalized(); V += [tuple(q + m * (r / 2 + e) + vd * o), tuple(q - m * (r / 2 + e) + vd * o)]; C += [(*c, 0)] * 2
                    F += [(b0 + 2 * j, b0 + 2 * j + 1, b0 + 2 * j + 3, b0 + 2 * j + 2) for j in range(M)]
        s.put(V, F, C)
