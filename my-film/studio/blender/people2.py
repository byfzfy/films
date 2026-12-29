"""Simple, clean drawn people for NEW Normal films (used by base-next).  toon25.py stays as it is; films that use toon25.Toon keep their people.
What is new against toon25:
  face      round head, plain dark oval eyes with a lid line, strong brows, small mouth. Shock = white rings, laughing = bows, pain = "> <". No glossy iris, no lashes
  far eye   always stays inside the head: it gets narrower while the head turns and is hidden before it reaches the edge
  clothes   K["wear"] = hoodie | jacket | rain | shirt | cardigan | tee | dress | apron, with pockets, collars, strings, seams, folds and patterns (K["pat"] = stripes | checks | dots | knit)
  arms      short or long sleeves, wrist that drags behind a fast hand, elbow that bends away from every head
  gone      an arm that disappears gets shorter from the finger tips to the shoulder, with one clean round end (never cut into pieces)
Extra keys of a pose or of face=...:  smirk -1..1, cock -1..1 (one brow up), blush 0..1, pain 0..1, oo 0..1 (small round mouth), sweat 0..1, teeth 0..1
  p = Simple("Y", PEOPLE["mia"]);  then like toon25.Toon"""
import math
from mathutils import Vector, Matrix, Quaternion
import toon25
from toon25 import Toon, spline, lerp2, normals, SHORT, BUNCH, LONG, CURLY, FLATTOP, SLICK
from toonrig import ik, lin, clamp, ss, mix
PI = math.pi
def ring(kx=1., ky=1., n=13): return [(kx * math.sin(2 * PI * i / n), ky * math.cos(2 * PI * i / n)) for i in range(n)]
ROUND = [(0, 1.0), (.50, .89), (.86, .55), (1.0, .10), (.96, -.34), (.72, -.74), (.27, -.97), (-.27, -.97), (-.72, -.74), (-.96, -.34), (-1.0, .10), (-.86, .55), (-.50, .89)]
SIDE = [(-.02, 1.0), (.47, .89), (.81, .57), (.90, .16), (.89, -.30), (.74, -.72), (.36, -.96), (-.12, -.95), (-.60, -.73), (-.92, -.34), (-1.0, .10), (-.90, .55), (-.50, .89)]
EYE = "#23161f"

class Simple(Toon):
    def __init__(s, nm, look, off=0): super().__init__(nm, look, off); s.others = []; s.pinned = [0, 0]; s.goneK = {}; s.wr = [0., 0.]; s.azs = [0., 0.]
    # ------------------------------------------------------------ joints: elbows keep clear of heads
    def joints(s):
        super().joints(); hs = s.K.get("head", 1.); H = [(*s.S2(s.headP)[:2], .33 * hs)] + [(*s.S2(h)[:2], r / s.k) for h, r in s.others]; up = Vector((s.Np[0] - s.Hp[0], s.Np[1] - s.Hp[1])); up = up.normalized() if up.length > .1 else Vector((0, 1)); H[0] = (s.Np[0] + up.x * (.10 + .27 * hs), s.Np[1] + up.y * (.10 + .27 * hs), .33 * hs)
        for i in (0, 1):
            a, b, e = s.arms[i]; A, B, E = (Vector(q[:2]) for q in (a, b, e)); d = E - A
            if d.length < 1e-3: continue
            near = lambda p: max(((r + .10 - math.hypot(p.x - x, p.y - y)) / .10 for x, y, r in H), default=0)
            w = ss(near(B))
            if w > 0:
                u = d.normalized(); M = A + u * (B - A).dot(u); F = M * 2 - B; F = F if near(F) < near(B) - .2 else M + Vector((0, -1)) * (B - M).length; B = B.lerp(F, w); s.arms[i] = [a, (B.x, B.y, b[2]), e]
    # ------------------------------------------------------------ arms
    def cut(s, i):
        """how much of arm i is still there, 1 = all"""
        return 1 - clamp(s.goneK.get(f"arm{i}", 0))
    def draw_arm(s, i):
        K = s.K
        if s.dark: return super().draw_arm(i)
        a, b, e = s.arms[i]; dep = (b[2] + e[2]) / 2 - s.tz; front = dep > -.05 or abs(e[0] - s.Hp[0]) > .28; z = (s.tz + .075 if front else s.tz - .09) + clamp(dep, -.5, .8) * (.35 if front else .1); z = max(z, e[2] * .85 + .02) if front and e[2] > s.tz + .2 else z
        if s.pinned[i]: z = e[2] + .045 if s.pinned[i] == 1 else s.tz - .16   # 1: the hand really lies in front there; 2: it passes behind the body
        s.az = z; s.azs[i] = z; r = K.get("arm", .055); keep = s.cut(i); L1, L2 = math.dist(a[:2], b[:2]), math.dist(b[:2], e[:2]); T = L1 + L2 or 1e-3; hand_ = keep > .84   # up to .16 gone: the hand is still there, water drops run from it
        def along(q):
            q = clamp(q) * T; return lerp2(a[:2], b[:2], q / max(L1, 1e-3)) if q < L1 else lerp2(b[:2], e[:2], clamp((q - L1) / max(L2, 1e-3)))
        if keep < .06: return
        if hand_:
            w = clamp(s.wr[i], -.7, .7)
            if abs(w) > .02: v = Vector((b[0] - e[0], b[1] - e[1])); c_, s_ = math.cos(w), math.sin(w); s.arms[i] = [a, (e[0] + v.x * c_ - v.y * s_, e[1] + v.x * s_ + v.y * c_, b[2]), e]
            s.hand(i, z - .004 if K.get("sleeve", .94) > .6 else z + .004); s.arms[i] = [a, b, e]
        wet = hand_ and keep < .995; sl = K.get("sleeve", .94) if hand_ else min(K.get("sleeve", .94), keep); full = .97 if hand_ else keep; wet and s.stump(e[:2], z + .02, r * .85, "#c4e4f2"); kb = L1 / T; soft = lambda q0, q1: [q0, mix(q0, q1, .3)] + ([kb - .05, kb + .05] if q0 + .12 < kb < q1 - .12 else [mix(q0, q1, .6)]) + [mix(q0, q1, .85), q1]
        rad = lambda q: r * (1.20 - .26 * ss(q / .55) + .02 * q)
        if sl < full - .05: Q_ = soft(0, full); s.tube([along(q) for q in Q_], [rad(q) * .80 for q in Q_], z + .006, K["skin"], 1, .30, 0, cap1=not hand_, cap0=True, k=4, backz=s.tz - .02)
        Q_ = soft(0, sl); ov = 1.0 if K.get("sleeve", .94) > .6 else 1.12; s.tube([along(q) for q in Q_], [rad(q) * ov for q in Q_], z + .010, K["top"], 1, .34, .10, cap1=not hand_ and sl >= full - .05, cap0=True, k=4, backz=s.tz - .02)
        if not hand_: s.stump(along(full), z + .02, r); return
        (x0, y0), (x1, y1) = along(sl - .06), along(sl); dx, dy = x1 - x0, y1 - y0; q = math.hypot(dx, dy) or 1; dx, dy = dx / q, dy / q; W = rad(sl) * ov * 1.10; c = K.get("trim2", K.get("trim", K["top"])); h = K.get("cuffh", .030)
        s.shape(spline([(x1 - dy * W - dx * h, y1 + dx * W - dy * h), (x1 + dy * W - dx * h, y1 - dx * W - dy * h), (x1 + dy * W + dx * .018, y1 - dx * W + dy * .018), (x1 - dy * W + dx * .018, y1 + dx * W + dy * .018)], True, 2), z + .016, c, .8, .06, shade=.014)
        if K.get("pat") == "stripes" and s.Kpat(): [s.band2(along, t, rad, z + .0125, K["pat2"], ov) for t in ((.18, .36, .54, .72) if sl > .6 else (.12, .24))]
        if sl > .6 and hand_:   # folds on the inside of the elbow
            v = Vector((a[0] - b[0], a[1] - b[1])).normalized() + Vector((e[0] - b[0], e[1] - b[1])).normalized()
            if v.length > .30: v.normalize(); p = Vector((-v.y, v.x)); [s.ink(spline([(b[0] + v.x * r * .8 + p.x * o, b[1] + v.y * r * .8 + p.y * o), (b[0] + v.x * r * .2 + p.x * o * .7, b[1] + v.y * r * .2 + p.y * o * .7), (b[0] - v.x * r * .3 + p.x * o * .2, b[1] - v.y * r * .3 + p.y * o * .2)], False, 3), z + .017, .0062, False, taper=True) for o in (-.022, .014)]
        if K.get("watch") == i: s.shape(spline([(e[0] - dx * .05 - dy * r * .9, e[1] - dy * .05 + dx * r * .9), (e[0] - dx * .05 + dy * r * .9, e[1] - dy * .05 - dx * r * .9), (e[0] - dx * .025 + dy * r * .9, e[1] - dy * .025 - dx * r * .9), (e[0] - dx * .025 - dy * r * .9, e[1] - dy * .025 + dx * r * .9)], True, 2), z + .02, "#3a3f4a", .7, 0)
    def Kpat(s): return bool(s.K.get("pat2"))
    def band2(s, along, t, rad, z, c, ov, w=.030):
        (x0, y0), (x1, y1) = along(t), along(t + w); dx, dy = x1 - x0, y1 - y0; q = math.hypot(dx, dy) or 1; dx, dy = dx / q, dy / q; W = rad(t) * ov * .97; s.add([(x0 - dy * W, y0 + dx * W), (x0 + dy * W, y0 - dx * W), (x1 + dy * W, y1 - dx * W), (x1 - dy * W, y1 + dx * W)], z, s.col(c))
    def stump(s, p, z, r, c=None):
        """the clean end of an arm that is washing away: a few round drops of its own colour, nothing else"""
        for j in range(3): t = (s.i / 30 * 1.3 + j * .37) % 1; q = r * .34 * (1 - t) ** .5; s.disc(p[0] + (j - 1) * r * .55, p[1] - r * .6 - .42 * t * t, z, q * (.62 if c else 1), q * 1.35, c or s.K["top"], 0 if c else .5); c and s.disc(p[0] + (j - 1) * r * .55 - q * .15, p[1] - r * .6 - .42 * t * t + q * .35, z + .001, q * .20, q * .34, "!#ffffff")
    # ------------------------------------------------------------ legs: seam and pocket
    def draw_legs(s):
        """trousers under or over the coat: only a thigh that really points to the camera lies over it (toon25 looks at the knee alone and flickers with the breath)"""
        keep = s.legs; H = s.Hp[2]; s.legs = [[a, (b[0], b[1], max(b[2], H + .25) if b[2] - a[2] > .32 else min(b[2], H + .23)), e] for a, b, e in keep]
        try: s.legs2()
        finally: s.legs = keep
    def legs2(s):
        super().draw_legs(); K = s.K
        if s.dark or not K.get("seam", 1): return
        for i in (0, 1):
            a, b, e = s.legs[i]; r = K.get("leg", .092); zz = e[2] * .7 + b[2] * .3; hz = (s.Hp[2] + s.Np[2]) / 2 - .035; zz = min(zz, hz) if b[2] - s.Hp[2] < .24 else zz; o = -.45 if a[0] > e[0] else .45
            s.ink(spline([(a[0] + r * o, a[1] - .10), (b[0] + r * o * .9, b[1]), (e[0] + r * o * .7, e[1] + .06)], False, 4), zz + .0215, .0042, False, "#2a2338")
    # ------------------------------------------------------------ clothes
    def draw_torso(s):
        K = s.K; wear = K.get("wear")
        if s.dark or not wear: return super().draw_torso()
        ln, B, ax = s.torso_axis(); s.ax = ax; fz, fx = s.fz, s.fx; q = abs(fz); wd = mix(K.get("deep", .74), 1, q ** .8); z = (s.Hp[2] + s.Np[2]) / 2; s.tz = z; w1, w2, wm = K.get("w1", .200) * wd, K.get("w2", .180) * wd, K.get("wm", .172) * wd; bl = fx * .035 * (1 - q); cl = s.V2(s.m["c"]); flare = K.get("flare", 0); top = K["top"]; br = 1 + .016 * math.sin(s.i / 30 * 2.7 + s.off); hem = K.get("hem", -.10)
        up = [B(ln + .005, -w1 * .40), B(ln - .030, -w1 * .90), B(ln * .62, -w1 * .98 * br - bl), B(ln * .28, -wm), B(-.03, -w2)]; dn = [B(-.03, w2), B(ln * .28, wm), B(ln * .62, w1 * .98 * br - bl), B(ln - .030, w1 * .90), B(ln + .005, w1 * .40)]
        if flare:
            sw = clamp(cl[0], -.3, .3) * .8; hy = -flare; f2 = w2 * K.get("fw", 1.45); lift = clamp(cl[1], -.12, .2) * .4; H = s.Hp; hm = [(H[0] - f2 * mix(.8, 1, q) + sw, H[1] + hy + .03 + lift), (H[0] - f2 * .4 + sw, H[1] + hy - .008 + lift), (H[0] + f2 * .4 + sw, H[1] + hy - .008 + lift), (H[0] + f2 * mix(.8, 1, q) + sw, H[1] + hy + .03 + lift)]; left = B(0, w2)[0] < B(0, -w2)[0]; pts = up + (hm[::-1] if left else hm) + dn
        else: pts = up + [B(hem, -w2 * 1.0), B(hem - .012, 0), B(hem, w2 * 1.0)] + dn
        body = spline(pts, True, 4); s.shape(body, z, top, 1, .10, shade=.055, rim=.018); s.B, s.ln, s.wd, s.w1, s.w2, s.wm = B, ln, wd, w1, w2, wm
        sx = -fx * .12 * (1 if ax.y > 0 else -1); F = fz > .02; I = lambda p, w=.0062, c=None, t=False, dz=.008: s.ink(spline(p, False, 4) if len(p) > 2 else p, z + dz, w, False, c, t); tr, t2 = K.get("trim", top), K.get("tee", "#f4ecdc"); g = lambda v: clamp(v, -.94, .94)
        def wid(t): return mix(w2, wm, ss(t / .28)) if t < .28 else mix(wm, w1 * .97, ss((t - .28) / .34))   # half width at height t (0 hip, 1 neck)
        side = 1 if B(0, 1)[0] < B(0, 0)[0] else -1
        # ---- pattern first
        pat, pc = K.get("pat"), K.get("pat2")
        if pat == "stripes" and pc:
            for t in (.02, .22, .42, .62, .80): W = wid(t) * .985 * (1 if t < .75 else .97); dh = .040; s.add([B(ln * t, -W), B(ln * t - .012, 0), B(ln * t, W), B(ln * t + dh, W), B(ln * t + dh - .012, 0), B(ln * t + dh, -W)], z + .0022, s.col(pc))
        elif pat == "dots" and pc: [s.disc(*B(ln * t, wid(t) * u), z + .0022, .013, .013, pc) for j, t in enumerate((-.10, .10, .30, .50, .70)) for u in ((-.75, -.25, .25, .75) if j % 2 else (-.5, 0, .5))]
        elif pat == "checks" and pc:
            for t in (.06, .30, .54, .78): W = wid(t) * .985; I([B(ln * t, -W), B(ln * t, W)], .013, pc, dz=.0022)
            for u in (-.7, -.25, .25, .7): I([B(ln * .92, w1 * u * .9), B(ln * .3, wm * u), B(-.06, w2 * u)], .010, pc, dz=.0024)
        elif pat == "knit" and pc:
            for j, t in enumerate((.10, .26, .42, .58, .74)): W = wid(t) * .9; n = 7; I([p for i in range(n) for p in (B(ln * t + .013, mix(-W, W, i / (n - 1)) - .012), B(ln * t - .010, mix(-W, W, i / (n - 1)) + .012))], .0052, pc, dz=.0024)
        # ---- the garment
        if wear in ("hoodie", "tee"):
            s.shape([B(hem - .004, -w2 * .99), B(hem + .038, -w2 * .995), B(hem + .038, w2 * .995), B(hem - .004, w2 * .99)], z + .003, tr, .6, 0, shade=.02)
        if wear == "hoodie":
            back = not F; hd = spline([B(ln * .97, w1 * .66), B(ln + .055, w1 * .74), B(ln + .085, w1 * .30), B(ln + .085, -w1 * .30), B(ln + .055, -w1 * .74), B(ln * .97, -w1 * .66), B(ln * .86, -w1 * .30), B(ln * (.84 if F else .52), 0), B(ln * .86, w1 * .30)], True, 4); s.shape(hd, z + (.030 if back else .012), top, .95, .12, shade=.03)
            if F:
                s.shape(spline([B(ln * .93, w1 * .36), B(ln + .02, 0), B(ln * .93, -w1 * .36), B(ln * .85, 0)], True, 4), z + .014, toon_dark(top, .55), .6, 0)
                p = [B(ln * .36, sx + .070), B(ln * .36, sx - .070), B(ln * .12, sx - .110), B(-.045, sx - .110), B(-.045, sx + .110), B(ln * .12, sx + .110)]; s.shape(p, z + .005, top, .7, .06, shade=.012); [(I([B(ln * .84, sx + e_ * .035), B(ln * .70, sx + e_ * .040), B(ln * .56, sx + e_ * .034)], .0075, K.get("string", "#f6efe0"), dz=.018), s.disc(*B(ln * .545, sx + e_ * .034), z + .019, .008, .012, K.get("string", "#f6efe0"), .4)) for e_ in (-1, 1)]
        elif wear in ("jacket", "cardigan") and F:
            o = .062 if wear == "jacket" else .045; op = spline([B(ln * .98, sx + .075), B(ln * .55, sx + o), B(hem - .004, sx + o * .7), B(hem - .004, sx - o * .7), B(ln * .55, sx - o), B(ln * .98, sx - .075)], True, 3); s.shape(op, z + .004, t2, .75, .08, shade=.02)
            if K.get("tee2"): [I([B(ln * t, sx - o * .85), B(ln * t, sx + o * .85)], .013, K["tee2"], dz=.0052) for t in (.02, .22, .42, .62)]
            for e_ in (-1, 1):
                if wear == "jacket": s.shape(spline([B(ln * 1.0, sx + e_ * .050), B(ln * .97, sx + e_ * .135 * wd), B(ln * .70, sx + e_ * .110 * wd), B(ln * .60, sx + e_ * .058)], True, 3), z + .012, tr, .8, .08, shade=.012); I([B(ln * .22, e_ * w2 * .80 + sx * .3), B(ln * .06, e_ * w2 * .56 + sx * .3)], .0075, dz=.010)
                else: I([B(ln * .93, sx + e_ * .072), B(ln * .5, sx + e_ * .052), B(hem, sx + e_ * .036)], .016, tr, dz=.009)
            if wear == "cardigan": [s.disc(*B(ln * t, sx + .055), z + .012, .011, .011, "#f2e2c0", .4) for t in (.46, .26, .06)]
            if K.get("badge"): s.disc(*B(ln * .56, sx - .125 * wd), z + .012, .020, .020, K["badge"], .5)
        elif wear in ("jacket", "cardigan"): I([B(ln * .80, -w1 * .7), B(ln * .76, 0), B(ln * .80, w1 * .7)], .006)
        elif wear == "rain":
            if F:
                I([B(ln * .90, sx + .02), B(ln * .4, sx + .024), (B(-.03, sx)[0], s.Hp[1] - flare + .02)], .0068); [s.disc(*B(ln * t, sx - .012), z + .010, .014, .014, tr, .5) for t in (.74, .48, .22, -.04)]
                for e_ in ((-1, 1) if fz > .55 else (0,)): c = B(-.03, sx * .4 + e_ * w2 * .74); s.shape([(c[0] - .052, c[1] - .02), (c[0] + .052, c[1] - .02), (c[0] + .052, c[1] - .058), (c[0], c[1] - .068), (c[0] - .052, c[1] - .058)], z + .006, top, .7, .1)
            s.shape(spline([B(ln * .95, w1 * .70), B(ln + .055, w1 * .62), B(ln + .070, 0), B(ln + .055, -w1 * .62), B(ln * .95, -w1 * .70), B(ln * .82, -w1 * .22), B(ln * (.86 if F else .60), 0), B(ln * .82, w1 * .22)], True, 4), z + (.014 if F else .030), top, .9, .14, shade=.03)
        elif wear in ("shirt", "apron"):
            if F:
                if wear == "apron": s.shape(spline([B(ln * .80, sx + .085), B(ln * .80, sx - .085), B(ln * .30, sx - .105), B(-.22, sx - .125), B(-.22, sx + .125), B(ln * .30, sx + .105)], True, 2), z + .006, K.get("apron", "#f0e6d2"), .85, .08, shade=.02); [I([B(ln * .80, sx + e_ * .080), B(ln * .99, sx + e_ * .055)], .013, K.get("apron", "#f0e6d2"), dz=.0062) for e_ in (-1, 1)]; s.shape([B(ln * .24, sx + .058), B(ln * .24, sx - .058), B(-.03, sx - .058), B(-.03, sx + .058)], z + .008, K.get("apron", "#f0e6d2"), .55, .1)
                else: I([B(ln * .88, sx), B(ln * .3, sx), B(hem, sx)], .0052); [s.disc(*B(ln * t, sx + .010), z + .009, .0075, .0075, "#fffaf0", .35) for t in (.70, .48, .26, .04)]; c = B(ln * .58, sx - .095 * wd); s.shape([(c[0] - .034, c[1] + .03), (c[0] + .034, c[1] + .03), (c[0] + .034, c[1] - .035), (c[0], c[1] - .046), (c[0] - .034, c[1] - .035)], z + .007, top, .6, .06)
                if K.get("tie"): s.shape([B(ln * .90, sx + .020), B(ln * .90, sx - .020), B(ln * .80, sx - .014), B(ln * .22, sx - .034), B(ln * .12, sx), B(ln * .22, sx + .034), B(ln * .80, sx + .014)], z + .011, K["tie"], .7, .1, shade=.01)
                [s.shape([B(ln + .035, sx + e_ * .015), B(ln + .030, sx + e_ * .082), B(ln * .80, sx + e_ * .075), B(ln * .88, sx + e_ * .008)], z + .015, tr, .7, .05) for e_ in (-1, 1)]
        elif wear == "dress":
            s.shape([B(.010, -w2 * .99), B(.050, -wm * 1.03), B(.050, wm * 1.03), B(.010, w2 * .99)], z + .005, tr, .7, .05); F and [s.shape(spline([B(ln * .99, sx + e_ * .012), B(ln * .96, sx + e_ * .105 * wd), B(ln * .76, sx + e_ * .075 * wd)], True, 3), z + .012, tr, .7, .05) for e_ in (-1, 1)]
        # ---- folds: two short lines at the waist, on the side that is pressed together
        k_ = -1 if s.p.get("side", 0) > 0 else 1; [I([B(ln * t, k_ * side * wid(t) * .96), B(ln * t - .016, k_ * side * wid(t) * .66), B(ln * t - .010, k_ * side * wid(t) * .44)], .0058, None, True, .013) for t in (.16, .30)]
        if K.get("pack"):   # rucksack: straps in front, the bag behind
            [s.shape(spline([B(ln * .98, e_ * w1 * .52 + sx * .3), B(ln * .98, e_ * w1 * .78 + sx * .3), B(ln * .40, e_ * w1 * .86 + sx * .2), B(ln * .12, e_ * w2 * .96), B(ln * .40, e_ * w1 * .66 + sx * .2)], True, 3), z + .016, K["pack"], .75, .1) for e_ in (-1, 1)] if fz > -.3 else 0; c = B(ln * .48, 0); bx = c[0] - fx * .20; zb = z - .13 if fz > -.15 else z + .05; W = mix(.13, .20, abs(fz)); s.shape(spline([(bx - W, c[1] + .16), (bx - W * .7, c[1] + .235), (bx + W * .7, c[1] + .235), (bx + W, c[1] + .16), (bx + W * 1.04, c[1] - .20), (bx + W * .85, c[1] - .25), (bx - W * .85, c[1] - .25), (bx - W * 1.04, c[1] - .20)], True, 3), zb, K["pack"], 1, .14, shade=.04)
            if fz < -.1: s.shape(spline([(bx - W * .68, c[1] - .02), (bx + W * .68, c[1] - .02), (bx + W * .70, c[1] - .19), (bx - W * .70, c[1] - .19)], True, 3), zb + .012, K["pack"], .7, .1); s.ink([(bx - W * .9, c[1] + .06), (bx + W * .9, c[1] + .06)], zb + .013, .006, False)
    def draw_collar(s):
        K = s.K
        if not K.get("scarf") and not K.get("cape"): return
        super().draw_collar()
    # ------------------------------------------------------------ head
    def draw_head(s):
        if s.K.get("skull", "round") != "round" or s.dark: return super().draw_head()
        a, b = toon25.FRONT, toon25.PROFILE; toon25.FRONT, toon25.PROFILE = ROUND, SIDE
        try: super().draw_head()
        finally: toon25.FRONT, toon25.PROFILE = a, b
        if s.K.get("cap"): s.cap()
    def cap(s):
        """a cap or a beanie over the hair"""
        K = s.K; O = [(a * 1.10, b * 1.10 + .012) for a, b in s.hout]; R = max(a for a, _ in O); ey = .10 * R; top = [q for q in O if q[1] >= ey]; z = s.hz + .046; top.sort(key=lambda q: math.atan2(q[1] - ey, q[0])); P = [s.Q(*q) for q in top]; s.shape(P, z, K["cap"], 1.05, .12, shade=.05); w = max(a for a, _ in top); h = .070; band = [(-w * 1.02, ey - h * .5), (w * 1.02, ey - h * .5), (w * 1.03, ey + h * .6), (-w * 1.03, ey + h * .6)]
        if K.get("brim"): f = math.sin(s.th); c = math.cos(s.th); x0, x1 = -w * .80 * max(c, .12) + f * w * .85 - .02, w * .80 * max(c, .12) + f * w * .85 + f * .20; x0, x1 = min(x0, x1), max(x0, x1); c > -.3 and s.shape([s.Q(*q) for q in spline([(x0, ey + .02), (mix(x0, x1, .5), ey + .045), (x1, ey + .02), (mix(x0, x1, .85), ey - .045), (mix(x0, x1, .5), ey - .060), (mix(x0, x1, .15), ey - .045)], True, 4)], z + .012, K["brim"], .9, .08)
        else: s.shape([s.Q(*q) for q in band], z + .006, K.get("cap2", K["cap"]), .9, .06); t = s.Q(0, max(b for _, b in O) + .03); s.disc(*t, z + .008, .055, .050, K.get("cap2", K["cap"]), .9)
    def rim_at(s, y):
        """left and right edge of the head at height y"""
        o = s.hout; X = [a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) for a, b in zip(o, o[1:] + o[:1]) if (a[1] > y) != (b[1] > y)]; return (min(X), max(X)) if len(X) > 1 else (-.01, .01)
    def face(s, PL, Q, SP, z, sT, cT, R, RY, roll, back):
        K, p = s.K, s.p
        if K.get("skull", "round") != "round" or s.dark: return super().face(PL, Q, SP, z, sT, cT, R, RY, roll, back)
        if back: return
        g = p.get; br, op, wide, smile = g("brow", 0), g("open", 0), g("wide", 1), g("smile", 0); es = K.get("eye", 1.); ic = s.col(EYE); skin = s.col(K["skin"]); bl = s.lid(s.i) if .35 < wide < 1.2 else 0; pain = g("pain", 0) > .5; E = []
        q0, q1 = Q(0, 0), Q(.1, 0); sl = clamp((q1[1] - q0[1]) / max(abs(q1[0] - q0[0]), .02), -.8, .8) * clamp(1 + br * 3)   # a head that nods in profile must not turn a calm lid or a worried brow into an angry one
        pop = ss((wide - 1.16) / .07)   # 0 = calm dark oval, 1 = white ring of a shock
        for sg in (-1, 1):
            x, y, d = SP(sg * .365, -.045, 1.)
            if d < .10: continue
            q = clamp(d * 1.10) ** .75; w = .044 * es * mix(.40, 1, q); h = .068 * es * K.get("eyeh", 1.); x += clamp(g("lx", 0), -1, 1) * .026 * (1 - pop); y += clamp(g("lz", 0), -1, 1) * .020 * (1 - pop); wr = mix(w, .080 * es * mix(.45, 1, q), pop); lo, hi = s.rim_at(y); m = .020; x = clamp(x, lo + m + wr, hi - m - wr) if hi - lo > 2 * (m + wr) else (lo + hi) / 2; E.append([sg, x, y, d, q, w, h, wr])
        kr = 1.
        if len(E) == 2:   # two eyes never touch: rings get smaller first, then the far eye goes
            kr = (abs(E[0][1] - E[1][1]) - .010) / (E[0][7] + E[1][7])
            if kr < (.62 if pop > .5 else 1.): E.remove(min(E, key=lambda e: e[3])); kr = 1.
            kr = min(kr, 1.)
        if g("blush", 0) > .02:
            for sg, x, y, d, q, w, h, wr in E: s.soft(*Q(x + sg * .035 * q, y - .115), z + .0035, .060 * q, .030, s.col("#ff6a6a"), .55 * g("blush", 0))
        for sg, x, y, d, q, w, h, wr in E:
            inn = -sg; lidc = max(bl, clamp((.93 - wide) / .50), .42 * clamp(-br - .20))
            if pain: s.ink(PL([(x - inn * w * 1.5, y + h * .55), (x + inn * w * 1.3, y), (x - inn * w * 1.5, y - h * .55)]), z + .012, .0150, False)
            elif lidc > .80 or (smile > .7 and wide < .97):
                hp = smile > .45; s.ink(PL([(x + w * 1.35 * u, y + (h * .42 * (1 - u * u) - h * .10 if hp else -h * .30 * (1 - u * u)) - sl * w * 1.35 * u * .9) for u in [i / 6 - 1 for i in range(13)]]), z + .012, .0150, False, taper=True, outer=.5)
            elif pop > .5:
                r = .080 * es * kr * (.92 + .10 * clamp((wide - 1.2) / .2)); o = [(x + r * mix(.45, 1, q) * math.cos(t), y + r * 1.04 * math.sin(t)) for t in (2 * PI * i / 24 for i in range(24))]; s.add(PL(o), z + .010, s.col("#fffdf8")); s.ink(PL(o), z + .0115, .0105, True, outer=.6); s.disc(*Q(x + clamp(g("lx", 0), -1, 1) * r * .42, y + clamp(g("lz", 0), -1, 1) * r * .38), z + .012, .021 * mix(.55, 1, q), .024, ic)
            else:
                T = 12; U = [i / T * 2 - 1 for i in range(T + 1)]; arc = lambda u: h * math.sqrt(max(0, 1 - u * u)); cut = lambda u: h * (1 - 2 * lidc) + h * u * inn * (.45 * clamp(br) * (br > .25) - .75 * clamp(-br)) - sl * w * u * clamp(lidc * 5) - h * .42 * u * u * clamp(lidc * 5) * clamp(1 + br * 3); up = [(u, max(min(arc(u), cut(u)), -arc(u))) for u in U]
                s.add(PL([(x + u * w, y - arc(u)) for u in U] + [(x + u * w, y + v) for u, v in up[::-1]]), z + .010, ic)
                if K.get("iris"): lo_ = [(u * .74, -h * .16 - h * .62 * math.sqrt(max(0, 1 - u * u))) for u in U]; tp = min(-h * .16, h * (1 - 2 * lidc) - h * .3); s.add(PL([(x + u * w, y + v) for u, v in lo_] + [(x + u * w * .74, y + min(tp, v)) for u, v in [(1, tp), (0, tp - h * .10), (-1, tp)]]), z + .0106, s.col(K["iris"]))
                yh = h * .34
                if yh + .012 < min(cut(-.35 * s.sun), h): s.disc(*Q(x - w * .30 * s.sun, y + yh), z + .0115, .0115 * mix(.6, 1, q), .0135, "!#ffffff")
                L_ = [(x + u * w * 1.32, y + (min(arc(clamp(u, -1, 1)) if lidc < .09 else 9, cut(clamp(u, -1, 1)), h) if abs(u) < .99 else min(cut(clamp(u, -1, 1)), h * .35)) + (.003 if abs(u) < .8 else -.005)) for u in ([i / 5 - 1 for i in range(11)])]; lidc >= .09 and s.ink(PL([(x + u * w * 1.30, y + cut(u)) for u in (-1, -.5, 0, .5, 1)]), z + .0125, .0125 * K.get("lash", 1), False, taper=False, outer=.5)
                if K.get("lashes") and lidc >= .09: u = sg; X, Y = x + u * w * 1.30, y + cut(u); s.ink(PL([(X, Y), (X + sg * .020, Y + .014)]), z + .0125, .0090, False, taper=False)
            # brows: the main actors. Inner end up = worried, down = angry; cock lifts one
            ck = g("cock", 0); up_ = .036 * max(0, br) + .030 * clamp((wide - 1) * 4) - .026 * clamp(-br) + (.040 * abs(ck) if ck * sg > 0 else 0); yb = y + max(h, wr * pop) + .046 + up_; bw = .068 * mix(.45, 1, q); tl = .046 * clamp(br, -1.4, 1.4); t0 = K.get("brow", .0165); f = lambda u: yb + .012 * (1 - u * u) + tl * u * inn - .7 * sl * bw * u; V = [i / 5 - 1 for i in range(11)]; tk = lambda u: t0 * mix(.55, 1, clamp((u * inn + 1) / 2)) * (1 - .55 * abs(u) ** 5); lo, hi = s.rim_at(min(yb, max(b for _, b in s.hout) - .03)); xb = clamp(x, lo + bw + .008, hi - bw - .008) if hi - lo > 2 * bw + .02 else x
            ck_ = s.col(K["hair"]); edge = tuple(mix(a_, b_, .5) for a_, b_ in zip(skin, ck_)); zb_ = z + (.046 if d > .3 else .02); s.add(PL([(xb + u * bw * 1.12, f(u) - tk(u) - .007) for u in V] + [(xb + u * bw * 1.12, f(u) + tk(u) * .8 + .007) for u in V[::-1]]), zb_ - .001, edge)   # a thin lighter edge keeps the brow readable on a dark fringe
            s.add(PL([(xb + u * bw, f(u) - tk(u)) for u in V] + [(xb + u * bw, f(u) + tk(u) * .8) for u in V[::-1]]), zb_, s.col(K.get("browc", toon_dark(K["hair"], .55))))
        # nose: a small bump from the side, a tiny mark from the front
        nx, ny, nd = SP(0, -.21, 1.0); a = abs(sT); sg = 1 if sT >= 0 else -1; n0 = K.get("nose", 1)
        if a > .42: tip = (nx + sg * (.012 + a * .030 * n0), ny); o = spline([(nx - sg * .030, ny + .050 * n0), (mix(nx, tip[0], .7), ny + .024 * n0), tip, (nx + sg * a * .020, ny - .024 * n0), (nx - sg * .03, ny - .026 * n0)], False, 4); s.add(PL(o), z + .0045, skin); s.ink(PL(o[2:-1]), z + .0052, .0090, False, outer=.9, taper=True)
        else: s.ink(PL([(nx + sT * .05 - .012, ny + .004), (nx + sT * .05, ny - .006), (nx + sT * .05 + .012, ny + .004)]), z + .0125, .0072, False, taper=True)
        # mouth: a short line, a shape only when it has something to do
        mx, my, md = SP(0, -.50, .99); q = clamp(cT * 1.05 + .12, .40, 1); sm = clamp(smile, -1.2, 1.2); sk = g("smirk", 0); lo, hi = s.rim_at(my); w = (.052 + .024 * max(0, sm)) * q * K.get("mouth", 1); mx = clamp(mx - sT * .010, lo + w + .022, hi - w - .022); zz = z + .0125; sad = clamp((br - .45) * .8) if smile <= .1 else 0
        if g("breath", 0) > .05:   # breath: soft and see-through, out of the mouth and gone again
            for j_ in range(4): t_ = (s.i / 30 * 1.5 + j_ / 4) % 1; s.soft(*Q(mx + sg * (.05 + .34 * t_), my - .02 - .10 * t_ + .018 * math.sin(s.i * .2 + j_ * 2)), z + .35, .034 + .085 * t_, .028 + .062 * t_, lin("#f4faff"), .42 * clamp(g("breath", 0)) * math.sin(PI * t_))
        if g("oo", 0) > .1: r = .012 + .014 * clamp(g("oo", 0)); s.disc(*Q(mx, my), zz, r * q + .003, r * 1.15, s.col("#4a1626")); s.ink(PL([(mx + r * q * 1.05 * math.cos(t), my + r * 1.2 * math.sin(t)) for t in (2 * PI * i / 14 for i in range(14))]), zz + .001, .0085, True, outer=.7)
        elif op > .10:
            h = .014 + .072 * min(op, 1.3); w *= 1 + .25 * clamp(op) * (sm > .3) - .10 * clamp(op - .6) * (sm <= .3); c0 = .016 * sm - .020 * sad; T = [(mx - w, my + c0 + sk * -.010), (mx - w * .5, my + .010 + c0 * .3 + .010 * sad), (mx, my + .012 + .012 * sad), (mx + w * .5, my + .010 + c0 * .3 + .010 * sad), (mx + w, my + c0 + sk * .010)]; D = [(mx + w * .80, my - h * .55), (mx, my - h), (mx - w * .80, my - h * .55)]; o = spline(T + D, True, 4); s.add(PL(o), zz, s.col("#4a1626")); lo_ = [(a_, max(b_, my - h * 1.05)) for a_, b_ in o if b_ < my - h * .48]; len(lo_) > 2 and s.add(PL(lo_), zz + .0008, s.col("#e0606a"))
            if sm > .3 or g("teeth", 0) > .3 or op > .55: tt = spline(T, False, 4); s.add(PL([(mix(mx, a_, .93), b_ - .003) for a_, b_ in tt] + [(mix(mx, a_, .88), b_ - max(.010, h * .24) * (1 - abs((a_ - mx) / w) ** 3)) for a_, b_ in tt[::-1]]), zz + .0011, s.col("#fffaf0"))
            s.ink(PL(o), zz + .002, .0095, True, outer=.6)
        elif g("teeth", 0) > .5:   # clenched
            h = .026; o = spline([(mx - w * 1.05, my + h * .7), (mx + w * 1.05, my + h * .7), (mx + w * 1.05, my - h * .7), (mx - w * 1.05, my - h * .7)], True, 4); s.add(PL(o), zz, s.col("#fffaf0")); s.ink(PL(o), zz + .002, .0090, True, outer=.6); s.ink(PL([(mx - w, my), (mx + w, my)]), zz + .0015, .0050, False)
        else:
            c0 = .026 * sm - .022 * sad; mid = -.014 * sm + .012 * sad; c = spline([(mx - w, my + c0 - sk * .018), (mx - w * .5, my + c0 * .25 + mid * .7 - sk * .004), (mx, my + mid), (mx + w * .5, my + c0 * .25 + mid * .7 + sk * .010), (mx + w, my + c0 + sk * .022)], False, 4); s.ink(PL(c), zz, .0120, False, taper=True, outer=.5)
            if sm > .4: [s.ink(PL([(mx + e_ * w * .97, my + c0 - .009), (mx + e_ * (w + .010), my + c0 + .009)]), zz, .0080, False) for e_ in (-1, 1)]
        if K.get("beard"):   # along the jaw, the mouth stays free
            l0, h0 = s.rim_at(my + .12); m_ = w + .030; T_ = [mix(my - .010, my + .150, ss((abs(e - mx) - .10) / .16)) for e in (l0, h0)]   # seen from the side the beard ends at the chin in front and climbs to the ear behind
            ends = [s.rim_at(y_)[i_] for i_, y_ in enumerate(T_)]; cy = my + .02; A_ = lambda x_, y_: math.atan2(y_ - cy - .12, x_ - mx * .4); a0, a1 = A_(ends[0], T_[0]), A_(ends[1], T_[1]); lowr = sorted([(A_(*q_), q_) for q_ in s.hout if q_[1] < max(T_)]); a0 = a0 if a0 < 0 else a0 - 2 * PI; a1 = min(a1, .0); lowr = [q_ for g_, q_ in lowr if a0 + .03 < g_ < a1 - .03]
            side_ = lambda e, y_: [(mix(mx, e, .86), y_ - .06 * clamp((y_ - my) / .15)), (mix(mx, e, .62), min(y_, my + .012))]
            inner = [(mix(mx, ends[1], .95), T_[1])] + side_(ends[1], T_[1]) + [(mx + min(m_ * 1.05, (ends[1] - mx) * .55), my - .030), (mx + min(m_ * .75, (ends[1] - mx) * .4), my - .054), (mx, my - .060), (mx - min(m_ * .75, (mx - ends[0]) * .4), my - .054), (mx - min(m_ * 1.05, (mx - ends[0]) * .55), my - .030)] + side_(ends[0], T_[0])[::-1] + [(mix(mx, ends[0], .95), T_[0])]
            O_ = [(ends[0] * 1.02, T_[0])] + [(q_[0] * 1.035, q_[1] * 1.045) for q_ in lowr] + [(ends[1] * 1.02, T_[1])]
            s.shape(PL(O_ + inner), z + .006, K["beard"], .8, .06); s.ink(PL(spline([(mx - m_ * .95, my + .030), (mx, my + .040), (mx + m_ * .95, my + .030)], False, 4)), z + .0128, .016 * K.get("tache", 1), False, K["beard"], taper=True)
        if K.get("specs"):
            for sg_, x, y, d, q, w, h, wr in E: o = [(x + .098 * mix(.5, 1, q) * math.cos(t), y + .088 * math.sin(t)) for t in (2 * PI * i / 22 for i in range(22))]; s.ink(PL(o), z + .020, .0085, True, "#2a2230", outer=.5)
            len(E) == 2 and s.ink(PL([(min(e[1] for e in E) + .095, E[0][2] + .02), (max(e[1] for e in E) - .095, E[0][2] + .02)]), z + .020, .0085, False, "#2a2230")
        if g("sweat", 0) > .1: lo, hi = s.rim_at(.10); x = hi - .045 if s.sun < 0 else lo + .045; y = .13 - .05 * ((s.i / 30 * .8) % 1); s.shape(PL(spline([(x, y + .050), (x + .020, y + .004), (x, y - .020), (x - .020, y + .004)], True, 3)), z + .040, "#bfe6ff", .6, 0)
        if p.get("tear"):
            for sg_, x, y, d, q, w, h, wr in E: t = (s.i * .030 + sg_ * .3) % 1; k = ss(t / .2) * ss((1 - t) / .2); s.disc(*Q(x + sg_ * .012, y - h - .02 - .12 * t), z + .02, .0135 * k + .001, .020 * k + .001, "#a9e0ff", .5)
    # ------------------------------------------------------------ everything
    def drag(s, i):
        """a hand follows its wrist: it hangs behind while the arm swings"""
        a = s.F[int(max(0, i - 2.5))][1]["hands"]; o = []
        for j in (0, 1):
            h, g = Vector(s.p["hands"][j]), Vector(a[j]); d = (h - g) if not s.p.get("pinned", (0, 0))[j] else Vector(); R = s.root.to_3x3().normalized() @ d; dx, dy = R.dot(s.r), R.z; k = 1 if (s.root @ h - s.O).dot(s.r) >= 0 else -1; o.append(clamp(-dy * k * 1.7 - dx * .5, -.6, .6))
        return o
    def set(s, i, cam, tgt):
        s.start(i, cam, tgt); s.pinned = [int(q) for q in s.p.get("pinned", (0, 0))]; s.wr = s.drag(i); s.goneK = {k[5:]: v for k, v in s.p.items() if k.startswith("gone_")}; s.joints(); s.draw(); s.contact(); s.build()
def toon_dark(h, k): h = h.lstrip("!"); return "#%02x%02x%02x" % tuple(round(int(h[j:j + 2], 16) * k) for j in (1, 3, 5))

# ------------------------------------------------------------------ hair that reads as a silhouette
BOB = dict(line=[(0, .50), (.45, .46), (.85, .34), (1.15, -.10), (1.5, -.20), (2.0, -.30), (3.15, -.45)], locks=[(-.45, .98, -.10, -.50, .090, .05), (-.08, 1.02, -.04, -.55, .092, .06), (.34, 1.0, .08, -.52, .090, .05), (1.02, .60, .06, -1.02, .090, .10, .04, 1.4), (-1.02, .60, -.06, -1.02, .090, .10, .04, 1.4), (1.6, .3, .04, -.98, .120, .16, .05, 1.5), (-1.6, .3, -.04, -.98, .120, .16, .05, 1.5), (2.3, .3, .02, -.98, .125, .18, .05, 1.5), (-2.3, .3, -.02, -.98, .125, .18, .05, 1.5), (3.0, .3, 0, -.98, .125, .18, .05, 1.5)])
SWEEP = dict(line=[(0, .74), (.5, .62), (.9, .30), (1.2, -.06), (1.45, -.30), (1.75, -.05), (2.3, -.50), (3.15, -.70)], locks=[(-.62, .92, .62, .30, .100, .20, .10, 1.2), (-.20, .98, .60, .28, .105, .26, .10, 1.3), (.26, .98, .50, .10, .095, .22, .06, 1.2), (.72, .90, .24, -.24, .080, .10), (1.12, .60, .08, -.62, .056, .05), (-1.05, .66, -.10, -.66, .060, .05), (2.2, .1, .12, -.60, .078, .12), (-2.2, .1, -.12, -.60, .078, .12), (3.0, .1, 0, -.72, .085, .14)])
MOP = dict(line=[(0, .42), (.5, .40), (.9, .16), (1.2, -.14), (1.5, -.26), (2.1, -.46), (3.15, -.62)], locks=[(-.75, .98, -.10, -.62, .098, .12, .06), (-.35, 1.05, -.06, -.70, .102, .16, .06), (.06, 1.08, .06, -.66, .104, .18, .08), (.48, 1.02, .10, -.68, .100, .14, .06), (.92, .84, .10, -.70, .086, .10), (-1.12, .66, -.08, -.74, .082, .10), (1.35, .50, .08, -.66, .076, .08), (0, 1.35, 1.6, -.10, .10, .22, .14, 1.4), (2.1, .2, .1, -.72, .100, .18), (-2.1, .2, -.1, -.72, .100, .18), (3.0, .1, 0, -.78, .10, .2)])
BUN = dict(line=[(0, .66), (.5, .60), (.95, .36), (1.25, .02), (1.5, -.16), (2.0, -.34), (3.15, -.50)], locks=[(2.95, .98, 0, .34, .150, .34, 0, .5), (-2.95, .98, 0, .30, .140, .30, 0, .5), (1.10, .58, .10, -.52, .040, .05), (-1.10, .58, -.10, -.52, .040, .05)])
CROP = dict(line=[(0, .72), (.6, .66), (.95, .34), (1.2, .02), (1.5, -.22), (2.2, -.42), (3.15, -.58)], locks=[(-.40, 1.15, .8, .10, .120, .05), (.40, 1.15, -.8, .12, .120, .06)])
CURLS = dict(line=[(0, .58), (.5, .52), (.9, .22), (1.2, -.05), (1.5, -.2), (2.2, -.45), (3.15, -.6)], locks=[(a, e, .16, .10, .100, .10) for a, e in ((-.62, .86), (-.18, .92), (.28, .90), (.72, .82), (1.10, .55), (-1.05, .58), (1.45, .30), (-1.45, .30), (-.40, 1.22), (.10, 1.28), (.55, 1.20), (1.9, .55), (-1.9, .55), (2.4, .1), (-2.4, .1), (2.9, .5), (1.75, .0), (-1.75, .0))])

# ------------------------------------------------------------------ people: every one has their own outline, colour and thing
ADULT = dict(kind="plain", sh=.225, w1=.210, w2=.182, wm=.176, arm=.056, leg=.088, head=.82, brow=.0185, sleeve=.94)
KID = dict(kind="plain", sh=.180, w1=.172, w2=.160, wm=.156, arm=.050, leg=.076, head=1.02, brow=.0165, sleeve=.94, eye=1.10)
PEOPLE = dict(
    mia=dict(KID, wear="hoodie", top="#f2b632", trim="#d89420", pants="#4a5f94", cuff="#7f94c6", skin="#f3c6a0", hair="#5a2f22", hairhi="#96583c", shoe="#e8574a", sole="#fff4e2", hairdef=BOB, iris="#6b3f2a"),
    leo=dict(KID, wear="jacket", top="#3f8fc8", trim="#2f6f9f", tee="#fff4e0", tee2="#e8574a", pants="#5a4a6a", cuff="#8a76a0", skin="#f0bd92", hair="#3a2a2c", hairhi="#6e5250", shoe="#fff0dc", sole="#e2483c", hairdef=MOP, badge="#f2b632", iris="#4a5a8a"),
    dad=dict(ADULT, wear="rain", top="#e09a2e", trim="#fbeccb", pants="#3f5468", cuff="#5f7f9a", skin="#e8b083", hair="#3a2420", hairhi="#7a5240", shoe="#5a3a2c", sole="#2a1a1a", hairdef=SWEEP, flare=.17, fw=1.25, sh=.240, w1=.228, w2=.192, wm=.184, arm=.062, leg=.092, beard="#4a3028", iris="#6a4426"),
    mum=dict(ADULT, wear="cardigan", top="#5f9c86", trim="#3f7a68", tee="#fbeedd", pants="#6a4a5e", cuff="#8a6a80", skin="#c98f66", hair="#241a22", hairhi="#5a4450", shoe="#c86a4a", sole="#3a2420", hairdef=BUN, sh=.195, w1=.186, w2=.172, wm=.156, arm=.050, leg=.080, head=.84, lashes=1, pat="knit", pat2="#4c8671", iris="#5a3a22"),
    gran=dict(ADULT, wear="dress", top="#8f6bb0", trim="#f0dcb8", pants="#b89aa8", cuff="#b89aa8", skin="#f0c8a8", hair="#e6e0ea", hairhi="#ffffff", browc="#9a90a4", shoe="#7a4a5a", hairdef=BUN, flare=.26, fw=1.5, sh=.190, w1=.186, w2=.180, wm=.168, arm=.050, leg=.070, head=.86, pat="dots", pat2="#c4a4dc", specs=1, seam=0, lean=.10),
    teacher=dict(ADULT, wear="shirt", top="#e8eef6", trim="#ffffff", tie="#c8443c", pants="#4a5a52", cuff="#667a70", skin="#8f5e40", hair="#17131c", hairhi="#443a4a", shoe="#2c2430", hairdef=CROP, specs=1, iris="#3a2416"),
    baker=dict(ADULT, wear="apron", top="#cf5b45", trim="#f4d8c0", apron="#fff3de", pants="#59493f", cuff="#7a675a", skin="#dca27c", hair="#8a4a22", hairhi="#c87a40", shoe="#4a342a", hairdef=CURLS, w1=.225, w2=.215, wm=.215, sleeve=.52, beard="#7a3f1e"),
    kim=dict(KID, wear="tee", top="#f6efe2", trim="#e8574a", pat="stripes", pat2="#e8574a", pants="#2f7a78", cuff="#5aa8a2", skin="#b9794f", hair="#1e1822", hairhi="#4a3e50", shoe="#f2b632", sole="#fff4e2", hairdef=BUNCH, sleeve=.40, trim2="#e8574a", iris="#4a2a1a"),
    max=dict(ADULT, wear="jacket", top="#4a5a86", trim="#36446a", tee="#d8dfe8", pants="#6a5a48", cuff="#8a7862", skin="#e6ad86", hair="#b8782e", hairhi="#e8b060", shoe="#3a3438", hairdef=SWEEP, cap="#c8443c", cap2="#f4e6d0", pack="#7a8a4a", iris="#3a5a7a"))
