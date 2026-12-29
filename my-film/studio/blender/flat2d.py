"""Hand-drawn 2D people for a 3D world (Blender, headless).  Same poses and joints as toonrig.Rig, but every part is a flat ink-and-colour drawing
that always faces the camera, sits at its real depth (a table in front hides the legs) and casts a real shadow.
  c = Flat("you", top="#2f7bff", ...); c.set(root, pose, frame, cam_pos, cam_target); c.objs, c.hw (hands), c.headP, c.backP
Redraw characters on twos (every second frame) while the camera and the world move on ones: that is what makes them read as drawn."""
import math, random
import bpy
from mathutils import Matrix, Vector, Quaternion
from toonrig import ik, lin, clamp, ss, mix
import lib as L
PI = math.pi; INK = "#1a1420"; OL = .021
def _mat(name, h):
    m, n, l = L._mat(name); out = n["Material Output"]; n.remove(n["Principled BSDF"]); e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = (*lin(h), 1); l.new(e.outputs[0], out.inputs[0]); m["hex"] = h; return m
def arc(cx, cy, rx, ry, a0, a1, n=14): return [(cx + rx * math.cos(a0 + (a1 - a0) * i / n), cy + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
def spline(p, closed=True, k=5):
    """smooth curve through the points (Catmull-Rom)"""
    n = len(p); o = []
    for i in range(n if closed else n - 1):
        a, b, c, d = (p[(i + j) % n] for j in (-1, 0, 1, 2)) if closed else (p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, n - 1)])
        for q in range(k): t = q / k; o.append(tuple(.5 * (2 * b[m] + (c[m] - a[m]) * t + (2 * a[m] - 5 * b[m] + 4 * c[m] - d[m]) * t * t + (3 * b[m] - a[m] - 3 * c[m] + d[m]) * t ** 3) for m in range(len(b))))
    return o if closed else o + [tuple(p[-1])]

class Flat:
    def __init__(s, nm, top, pants, skin, hair, style, shoe="#ffffff", trim=None, off=34, cap=None, short=False, scarf=None, cape=None, dark=None):
        s.nm, s.style, s.off, s.short = nm, style, off, short; s.trim = trim or "#ffffff"; s.C = dict(top=top, pants=pants, skin=skin, hair=hair, shoe=shoe, trim=s.trim, ink=INK, white="#ffffff", mouth="#6a1a2c", tongue="#ff7a86", blush="#ff9a8a", cap=cap or top, hi=None, frost="#ff9ec4", hat="#ff6fa8", hat2="#ffe14a", sock="#ffffff")
        s.C["hi"] = "#" + "".join("%02x" % min(255, int(int(hair[i:i + 2], 16) * 1.25 + 22)) for i in (1, 3, 5)); dk = lambda h, m=(.66, .62, .8): "#" + "".join("%02x" % int(int(h[i:i + 2], 16) * q) for i, q in zip((1, 3, 5), m)); s.sun = 1; [s.C.__setitem__(q + "2", dk(s.C[q])) for q in ("top", "pants", "skin", "hair", "cap", "shoe")]
        s.scarf, s.cape = scarf, cape; s.C["scarf"] = scarf or "#ff5a4a"; s.C["scarf2"] = dk(s.C["scarf"]); s.C["cape"] = cape or "#5a2a7a"; s.C["cape2"] = dk(s.C["cape"])
        if dark: body, rim, eye = dark; s.C = {q: {"ink": rim, "white": eye, "mouth": eye}.get(q, body) for q in s.C}  # a living shadow: one dark colour, a thin rim, glowing eyes
        s.dark = dark; s.keys = list(s.C); s.mats = [_mat(f"fl_{nm}_{k}", s.C[k]) for k in s.keys]; me = bpy.data.meshes.new("fl_" + nm); [me.materials.append(m) for m in s.mats]
        s.o = bpy.data.objects.new("fl_" + nm, me); bpy.context.scene.collection.objects.link(s.o); s.objs = [s.o]; s.hw = [Vector(), Vector()]; s.extra = {}; s.vis = True
    def show(s, on): s.o.hide_render = not on; s.vis = on
    def light(s, mul):
        """match the mood of the set: multiply every colour (the shadow tones too); s.sun = 1 / -1 picks the shadow side"""
        for m in s.mats: c = lin(m["hex"]); m.node_tree.nodes["Emission"].inputs[0].default_value = (*[a * b for a, b in zip(c, mul)], 1)
    # ---- drawing: x to the right, y up, z toward the camera, all in metres from the feet
    def poly(s, pts, z, col, line=OL, ink="ink"):
        i0 = len(s.v); s.v += [(x, y, z) for x, y in pts]; s.f.append(tuple(range(i0, i0 + len(pts)))); s.mi.append(s.keys.index(col))
        if line: s.stroke(pts, z + .0012, line * .62, ink, True)
    def stroke(s, pts, z, w, col="ink", closed=False, taper=False):
        n = len(pts); i0 = len(s.v); zs = z if isinstance(z, (list, tuple)) else [z] * n; m = s.keys.index(col)
        for i, (x, y) in enumerate(pts):
            a = pts[(i - 1) % n] if closed or i else pts[0]; b = pts[(i + 1) % n] if closed or i < n - 1 else pts[-1]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1; q = (w + min(.0022, w * .14) * math.sin(i * 1.7 + s.boil)) * (math.sin(PI * (i + .6) / (n + .2)) ** .5 if taper else 1); s.v += [(x - dy / d * q, y + dx / d * q, zs[i]), (x + dy / d * q, y - dx / d * q, zs[i])]
        for i in range(n if closed else n - 1): j = (i + 1) % n; s.f.append((i0 + 2 * i, i0 + 2 * i + 1, i0 + 2 * j + 1, i0 + 2 * j)); s.mi.append(m)
        if not closed and not taper:
            for i in (0, n - 1): s.disc(pts[i][0], pts[i][1], zs[i] + .0001, w, w, col, 0, n=10)
    def disc(s, x, y, z, rx, ry, col, line=OL, rot=0, n=26):
        c, q = math.cos(rot), math.sin(rot); s.poly([(x + rx * math.cos(a) * c - ry * math.sin(a) * q, y + rx * math.cos(a) * q + ry * math.sin(a) * c) for a in (2 * PI * i / n for i in range(n))], z, col, line)
    def shade(s, xy, zs, r, col):
        """a darker band along the side of a limb that faces away from the light"""
        if col + "2" not in s.keys: return
        o = []
        for i, (x, y) in enumerate(xy):
            a, b = xy[max(i - 1, 0)], xy[min(i + 1, len(xy) - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1; nx, ny = -dy / d, dx / d; k = 1 if nx * s.sun - ny * .35 > 0 else -1; o.append((x + nx * k * r * .62, y + ny * k * r * .62))
        s.stroke(o, [q + .003 for q in zs], r * .38, col + "2", False, True)
    def crescent(s, pts, cx, cy, z, col, q=.8, dx=.07):
        """shadow on a round shape: the outline minus the same shape moved toward the light"""
        n = len(pts); inn = [(cx + (x - cx) * q - dx * s.sun, cy + (y - cy) * (q + .1) + .03) for x, y in pts]; i0 = len(s.v); s.v += [(x, y, z) for x, y in pts] + [(x, y, z) for x, y in inn]; m = s.keys.index(col)
        for i in range(n):
            j = (i + 1) % n
            if (pts[i][0] - cx) * s.sun - (pts[i][1] - cy) * .55 > .02: s.f.append((i0 + i, i0 + j, i0 + n + j, i0 + n + i)); s.mi.append(m)
    def limb(s, P3, r, col, z0, part=None):
        """one bent, round limb through three joints; part = (from, to, colour, radius) paints a sleeve or a sock on it"""
        c = spline([P3[0], P3[1], P3[2]], False, 7); xy, zs = [(q[0], q[1]) for q in c], [q[2] + z0 for q in c]; s.stroke(xy, [q - .002 for q in zs], r + OL, "ink"); s.stroke(xy, zs, r, col); s.shade(xy, zs, r, col)
        if part:
            for a, b, pc, pr in part: i, j = int(a * (len(c) - 1)), max(int(a * (len(c) - 1)) + 1, int(b * (len(c) - 1))); s.stroke(xy[i:j + 1], [q + .008 for q in zs[i:j + 1]], pr, pc); s.shade(xy[i:j + 1], [q + .008 for q in zs[i:j + 1]], pr, pc); e = xy[j]; g = xy[j - 1]; d = math.hypot(e[0] - g[0], e[1] - g[1]) or 1; nx, ny = -(e[1] - g[1]) / d, (e[0] - g[0]) / d; (b < .98) and s.stroke([(e[0] + nx * pr, e[1] + ny * pr), (e[0] - nx * pr, e[1] - ny * pr)], zs[j] + .016, OL * .55, "ink")
    def set(s, root, p, f, cam, tgt):
        s.v, s.f, s.mi = [], [], []; s.boil = (f // 4) % 5 * 1.3; O = root.translation.copy(); k = root.to_scale().x; c = cam - Vector((O.x, O.y, cam.z)); c = Vector((c.x, c.y, 0)).normalized(); vd = (tgt - cam).normalized(); c = Vector((-vd.x, -vd.y, 0)).normalized().lerp(c, .5).normalized(); r = Vector((-c.y, c.x, 0)); u = Vector((0, 0, 1))
        W = lambda v: root @ Vector(v); S2 = lambda P: ((P - O).dot(r) / k, (P - O).z / k, (P - O).dot(c) / k)
        # ---- joints, same as the 3D rig
        hip = Vector(p["hip"]); lean, side = p.get("lean", 0), p.get("side", 0); up = Vector((math.sin(lean), math.sin(side), math.cos(lean))).normalized(); neck = hip + up * .5; tw = Quaternion((0, 0, 1), p.get("tw", 0)); legs, arms = [], []
        for i, sy in enumerate((1, -1)):
            a = hip + Vector((0, sy * .1, -.03)); kn, e = ik(a, Vector(p["feet"][i]) + Vector((0, 0, .1)), .42, .4, Vector((1, sy * .12, .1))); legs.append([S2(W(q)) for q in (a, kn, e)])
            a = neck + tw @ Vector((0, sy * .225, -.07)); eb = p["el"][i] if p.get("el") else (-.7, .7, -.3); kn, e = ik(a, Vector(p["hands"][i]), .3, .29, Vector((eb[0], sy * eb[1], eb[2]))); arms.append([S2(W(q)) for q in (a, kn, e)]); s.hw[i] = W(e)
        R3 = root.to_3x3(); fw = (R3 @ Vector((1, 0, 0))).normalized(); fx, fz = fw.dot(r), fw.dot(c); H, N = S2(W(hip)), S2(W(neck)); yaw = p.get("yaw", 0); hd = (R3 @ (Quaternion((0, 0, 1), yaw) @ Vector((1, 0, 0)))).normalized(); th = math.atan2(hd.dot(r), hd.dot(c)); nod = p.get("nod", 0); th = (th + PI) % (2 * PI) - PI; th = th if abs(th) > 1.95 else clamp(th, -.92, .92)
        s.headP = W(neck + up * .42); s.backP = W(neck - up * .2) ; s.away = fz
        # ---- legs and shoes
        zt = H[2]
        for i in sorted((0, 1), key=lambda q: legs[q][1][2]):
            l_ = legs[i]; s.limb([(q[0], q[1], q[2] if n_ else zt - .02) for n_, q in enumerate(l_)], .098, "pants", -.05, [(.62, 1, "skin", .07), (.8, 1, "sock", .073)] if s.short else [(.9, 1, "sock", .08)])
            fy = p.get("fy", (0, 0))[i]; d = (R3 @ (Quaternion((0, 0, 1), fy) @ Vector((1, 0, 0)))).normalized(); dx = d.dot(r); e = l_[2]; tilt = p.get("toe", (0, 0))[i] * dx; ln = .118 + .06 * abs(dx); cx, cy = e[0] + dx * .075, e[1] - .035; co, si = math.cos(-tilt), math.sin(-tilt)
            sh = [(-ln, -.06), (-ln * .98, .02), (-ln * .55, .085), (ln * .1, .075), (ln * .75, .035), (ln * 1.02, -.02), (ln * .98, -.062)] if dx >= 0 else [(ln, -.06), (ln * .98, .02), (ln * .55, .085), (-ln * .1, .075), (-ln * .75, .035), (-ln * 1.02, -.02), (-ln * .98, -.062)]
            tr = lambda q: (cx + q[0] * co - q[1] * si, cy + q[0] * si + q[1] * co); s.poly([tr(q) for q in spline(sh, True, 4)], e[2] + .015, "shoe"); s.stroke([tr((-ln * .9, -.034)), tr((ln * .9, -.034))], e[2] + .019, OL * .5, "ink")
        # ---- torso
        ax = Vector((N[0] - H[0], N[1] - H[1])); ln = ax.length or 1; ax /= ln; pv = Vector((-ax.y, ax.x)); wd = mix(.78, 1, abs(fz)); B = lambda a, b: (H[0] + ax.x * a + pv.x * b, H[1] + ax.y * a + pv.y * b); zb = (H[2] + N[2]) / 2
        w1, w2 = .225 * wd, .205 * wd; s.poly(spline([B(-.1, w2 * .92), B(-.1, -w2 * .92), B(.05, -w2 * 1.03), B(ln * .55, -w1 * .98), B(ln * .93, -w1 * .9), B(ln + .03, -w1 * .35), B(ln + .03, w1 * .35), B(ln * .93, w1 * .9), B(ln * .55, w1 * .98), B(.05, w2 * 1.03)], True, 4), zb, "top"); s.stroke([B(-.07, -w2 * .8 * s.sun), B(ln * .5, -w1 * .78 * s.sun), B(ln * .86, -w1 * .66 * s.sun)], zb + .002, .042 * wd, "top2")
        s.stroke([B(-.045, w2 * .96), B(-.045, -w2 * .96)], zb + .003, OL * .5, "top2"); sx = -fx * .1  # the middle of the chest slides as he turns
        if fz > .15:
            if s.style in ("capx",): s.poly(spline([B(-.09, sx + .055), B(-.09, sx - .055), B(ln * .6, sx - .06), B(ln + .02, sx - .09), B(ln + .02, sx + .09), B(ln * .6, sx + .06)], True, 3), zb + .004, "trim", OL * .7)
            elif s.style == "bun": s.stroke([B(ln * .98, sx + .06), B(ln * .74, sx + .055)], zb + .004, .011, "trim"); s.stroke([B(ln * .98, sx - .06), B(ln * .7, sx - .055)], zb + .004, .011, "trim"); s.poly(spline([B(.06, sx + .1), B(.06, sx - .1), B(.17, sx - .075), B(.17, sx + .075)], True, 3), zb + .004, "top2", OL * .6)
            else: s.stroke([B(ln * .5, w1 * .93), B(ln * .5, -w1 * .93)], zb + .004, .042, "trim"); s.poly(spline([B(ln * .97, sx + .09), B(ln * .86, sx), B(ln * .97, sx - .09), B(ln + .04, sx)], True, 3), zb + .005, "top2", OL * .6)
        elif s.style not in ("capx", "bun"): s.stroke([B(ln * .5, w1 * .93), B(ln * .5, -w1 * .93)], zb + .004, .042, "trim")
        else: s.poly(spline([B(ln * .98, .13 * wd), B(ln * .62, .1 * wd), B(ln * .55, 0), B(ln * .62, -.1 * wd), B(ln * .98, -.13 * wd)], True, 3), zb + .004, "top2", OL * .6)
        if s.cape and abs(ax.x) > .8: s.poly(spline([B(ln + .02, w1 * .9), B(ln * .4, w1 * 1.7), B(-.45, w1 * 1.9), B(-.62, 0), B(-.45, -w1 * .9), B(ln * .4, -w1 * .6), B(ln + .02, -w1 * .5)], True, 5), zb + .05, "cape")  # fallen: the cape covers him
        elif s.cape:  # hangs from the shoulders and swings late
            sw = .05 * math.sin(f * .16) - p.get("lean", 0) * .25 * fx; bz = zb - .13 if fz > -.2 else zb + .03
            s.poly(spline([B(ln + .02, w1 * .8), B(ln * .5, w1 * 1.45), (H[0] - .36 + sw, .3), (H[0] - .12 + sw * 1.2, .24), (H[0] + .14 + sw * 1.2, .27), (H[0] + .36 + sw, .3), B(ln * .5, -w1 * 1.45), B(ln + .02, -w1 * .8)], True, 5), bz, "cape"); s.stroke([B(ln * .8, -w1 * 1.0), (H[0] + .24 + sw * .8, .5)], bz + .003, .05, "cape2", False, True)
            if fz > -.2: s.poly(spline([B(ln * .84, .27 * wd), B(ln + .1, .22 * wd), B(ln * .9, 0), B(ln + .1, -.22 * wd), B(ln * .84, -.27 * wd), B(ln * .7, 0)], True, 3), zb + .02, "trim", OL * .8)
        if s.scarf:
            wv = lambda q: .035 * math.sin(f * .3 - q * 2.2) * q; sd = -1 if fx > 0 else 1; s.poly(spline([(N[0] + sd * .12, N[1] - .02), (N[0] + sd * (.3 + .1 * abs(fx)), N[1] - .1 + wv(1)), (N[0] + sd * (.4 + .2 * abs(fx)), N[1] - .26 + wv(2)), (N[0] + sd * (.27 + .2 * abs(fx)), N[1] - .32 + wv(2)), (N[0] + sd * .16, N[1] - .16)], True, 4), zb - .03 if fz > 0 else zb + .03, "scarf")
            s.poly(spline([B(ln - .02, .2 * wd), B(ln + .1, .17 * wd), B(ln + .1, -.17 * wd), B(ln - .02, -.2 * wd), B(ln - .1, 0)], True, 4), zb + .03, "scarf"); s.stroke([B(ln - .03, .14 * wd), B(ln - .05, -.12 * wd)], zb + .034, OL * .5, "scarf2")
        # ---- arms: in front of the body unless the hand is really behind it
        for i in sorted((0, 1), key=lambda q: arms[q][2][2]):
            a = arms[i]; dep = (a[1][2] + a[2][2]) / 2 - zb; front = dep > -.06 or abs(a[2][0] - H[0]) > .3; z0 = (.05 - min(0, dep) if front else -.07 - max(0, dep)); mz = a[2][2]; s.limb([(q[0], q[1], mz + (q[2] - mz) * .3) for q in a], .066, "skin", z0, [(0, .5 if s.short else .86, "top", .08)]); h = a[2]; g = a[1]; d = math.atan2(h[1] - g[1], h[0] - g[0]); zz = h[2] + z0 + .024; m = 1 if h[0] >= N[0] else -1
            s.disc(h[0] + math.cos(d + m * 1.15) * .062, h[1] + math.sin(d + m * 1.15) * .062, zz - .003, .036, .036, "skin"); s.disc(h[0], h[1], zz, .088, .08, "skin", OL, d)
        s.head(N, ax, th, nod, p, f)
        me = s.o.data; me.clear_geometry(); me.from_pydata([tuple(O + (r * x + u * y + c * z) * k) for x, y, z in s.v], [], s.f); me.polygons.foreach_set("material_index", s.mi); me.update()
    def head(s, N, ax, th, nod, p, f):
        z = N[2] + .1; roll = math.atan2(-ax.x, ax.y) * .55; cx, cy = N[0] + ax.x * .4, N[1] + ax.y * .4 - .02; co, si = math.cos(roll), math.sin(roll); Q = lambda x, y: (cx + x * co - y * si, cy + x * si + y * co); PL = lambda pts: [Q(*q) for q in pts]; sT, cT = math.sin(th), math.cos(th); back = cT < -.2; dy = -.2 * math.sin(nod); st = s.style; R, RY = .375, .37
        E = lambda x, y, zz, a, b, col, line=OL, rot=0: s.disc(*Q(x, y), z + zz, a, b, col, line, rot + roll)
        # behind the head: long hair, bun, ears
        if st == "bun":
            bx = -sT * .16; E(bx, .47, -.03, .165, .15, "hair"); s.stroke(PL(arc(bx, .47, .08, .07, .4, 2.6, 8)), z - .024, .012, "hi", False, True)
            s.poly(PL(spline([(-.37, .16), (-.43, -.12), (-.4, -.42), (-.3, -.5), (-.2, -.4), (.2, -.4), (.3, -.5), (.4, -.42), (.43, -.12), (.37, .16)], True, 4)), z - .02, "hair")
        for sg in (-1, 1):
            a = th + sg * 1.95; x = R * 1.02 * math.sin(a)
            if (not back or abs(x) > .3) and st != "bun": near = not back and math.cos(a) > .35; E(x, -.03 + dy * .4, .004 if near else -.012, .06, .08, "skin"); near and s.stroke(PL([(x + .02, .0 + dy * .4), (x - .012, -.01 + dy * .4), (x + .008, -.045 + dy * .4)]), z + .009, .008, "ink")
        # head: a slightly squashed circle with cheeks
        s.poly(PL(spline([(0, RY), (.24, RY * .82), (R, .05), (R * .93, -.17), (.2, -.345), (0, -.365), (-.2, -.345), (-R * .93, -.17), (-R, .05), (-.24, RY * .82)], True, 5)), z, "skin" if not back else ("hair" if st != "capx" else "skin"))
        hp = PL(spline([(0, RY), (.24, RY * .82), (R, .05), (R * .93, -.17), (.2, -.345), (0, -.365), (-.2, -.345), (-R * .93, -.17), (-R, .05), (-.24, RY * .82)], True, 5)); s.crescent(hp, cx, cy, z + .002, ("skin2" if not back or st == "capx" else "hair2"))
        if not back:
            bl = 1 if (f + s.off) % 71 > 3 else .08; br, op, wide = p.get("brow", 0), p.get("open", 0), p.get("wide", 1); sm = p.get("smile", 0) > .5
            for sg in (-1, 1):
                a = th * .82 + sg * .4; cs = math.cos(a)
                if cs < .12: continue
                x, y = .345 * math.sin(a), .0 + dy; q = clamp(cs * 1.15, .45, 1); h = .112 * wide * bl; ex = p.get("lx", 0) * .032 + sT * .012; ey = p.get("lz", 0) * .032
                if h < .035 or (sm and wide < .6): s.stroke(PL([(x - .07 * q, y - (.0 if sm else 0)), (x, y + (.045 if sm else -.012)), (x + .07 * q, y)]), z + .012, .015, "ink")
                else: E(x, y, .010, .084 * q, h, "white", OL * .8); E(x + ex, y + ey, .014, .044 * q, min(.056, h * .7), "ink", 0); E(x + ex + .014, y + ey + .02, .016, .014, .016, "white", 0) if h > .06 else None
                if sm: E(x + sT * .03, y - .125, .008, .05 * q, .028, "blush", 0)
                by = y + .152 + .05 * max(0, br) + .03 * (wide - 1); t = br * .055 * sg; s.stroke(PL([(x - .068 * q, by + t), (x, by + .018), (x + .068 * q, by - t)]), z + (.034 if st != "capx" else .0205), .0185, "hair", False)
            mx, my = .33 * math.sin(th * .82) * .96, -.175 + dy; q = clamp(cT * 1.1, .5, 1); s.stroke(PL([(mx - .012 + sT * .03, -.055 + dy), (mx + .022 * (1 if sT >= 0 else -1) + sT * .04, -.085 + dy), (mx - .004 + sT * .03, -.097 + dy)]), z + .012, .0105, "ink")
            if op > .1:
                w, h = (.062 + .03 * sm + .012 * math.sin(f * .9)) * q, .022 + .075 * min(op, 1.25); pts = spline([(mx - w, my + h * .45), (mx, my + h * (.55 if sm else .95)), (mx + w, my + h * .45), (mx + w * .72, my - h * .6), (mx, my - h), (mx - w * .72, my - h * .6)], True, 4); s.poly(PL(pts), z + .012, "mouth", OL * .85); E(mx, my - h * .52, .0145, w * .55, h * .34, "tongue", 0)
            elif sm: s.stroke(PL([(mx - .095 * q, my + .028), (mx - .05 * q, my - .018), (mx, my - .034), (mx + .05 * q, my - .018), (mx + .095 * q, my + .028)]), z + .012, .0155, "ink")
            elif br > .85: s.stroke(PL([(mx - .06 * q, my - .024), (mx, my + .012), (mx + .06 * q, my - .024)]), z + .012, .0155, "ink")
            else: s.stroke(PL([(mx - .058 * q, my), (mx + .058 * q, my + .004)]), z + .012, .0155, "ink")
            if s.extra.get("nose"): E(mx + sT * .05, -.08 + dy, .04, .046, .036, "frost", OL * .6)
        s.hair(PL, E, z, th, sT, cT, back, dy)
        if s.extra.get("hat"): t = .1; s.poly(PL([(-.13 + t, .33), (.15 + t, .3), (.07 + t, .74)]), z + .05, "hat"); s.stroke(PL([(-.08 + t, .45), (.13 + t, .42)]), z + .053, .02, "hat2"); s.stroke(PL([(-.02 + t, .58), (.1 + t, .565)]), z + .053, .017, "hat2"); E(.07 + t, .75, .054, .045, .045, "hat2", OL * .8)
    def hair(s, PL, E, z, th, sT, cT, back, dy):
        st = s.style; o = sT * .13; top = arc(0, .03, .415, .385, -.12, PI + .12, 16)  # over the skull from right to left
        if st == "neat":
            if back: s.poly(PL(spline(top + [(-.36, -.16), (-.24, -.3), (-.12, -.24), (0, -.32), (.12, -.24), (.24, -.3), (.36, -.16)], True, 3)), z + .02, "hair"); s.poly(PL(spline([(-.02, .38), (-.1, .52), (-.2, .48), (-.17, .36)], True, 4)), z + .018, "hair")
            else: s.poly(PL(top + [(-.375, -.09), (-.33, .1 + dy * .3), (-.25 + o, .19 + dy * .4), (-.14 + o, .13 + dy * .4), (-.07 + o, .225 + dy * .4), (.05 + o, .14 + dy * .4), (.13 + o, .235 + dy * .4), (.25 + o * .7, .15 + dy * .3), (.335, .11), (.375, -.09)]), z + .02, "hair"); s.poly(PL(spline([(.02, .38), (.1, .52), (.2, .48), (.17, .36)], True, 4)), z + .018, "hair")
            s.stroke(PL(arc(-.03, .06, .3, .27, 1.75, 2.6, 8)), z + .026, .02, "hi", False, True)
        elif st == "bun":
            if back: s.poly(PL(spline(top + [(-.4, -.2), (-.28, -.36), (0, -.4), (.28, -.36), (.4, -.2)], True, 3)), z + .02, "hair")
            else: s.poly(PL(top + [(-.4, -.16), (-.345, .02), (-.27, .14 + dy * .3), (-.12 + o, .235 + dy * .4), (.03 + o * 1.4, .27 + dy * .4), (.14 + o, .2 + dy * .4), (.27, .11 + dy * .3), (.345, .02), (.4, -.16)]), z + .02, "hair")
            s.stroke(PL(arc(.02, .06, .31, .27, 1.0, 2.2, 9)), z + .026, .02, "hi", False, True)
        elif st == "capx":  # blond hair under a cap, the visor shows where he looks
            if back: s.poly(PL(spline([(-.39, .1), (-.38, -.14), (-.27, -.27), (-.14, -.21), (0, -.29), (.14, -.21), (.27, -.27), (.38, -.14), (.39, .1)], True, 3)), z + .012, "hair")
            else: s.poly(PL([(-.4, .14), (-.41, -.08), (-.345, -.02), (-.31, .06), (-.2 + o, .1 + dy * .3), (-.1 + o, .16), (.02 + o, .1 + dy * .3), (.14 + o, .16), (.24 + o * .5, .1), (.32, .06), (.345, -.02), (.41, -.08), (.4, .14)]), z + .017, "hair")
            s.poly(PL(arc(0, .11, .425, .345, 0, PI, 16)), z + .022, "cap"); E(0, .455, .024, .035, .025, "cap"); s.stroke(PL(arc(-sT * .1, .11, .19, .33, .35, PI - .35, 8)), z + .026, OL * .5, "ink")
            if not back: vx = sT * .3; w = .3 - .05 * abs(sT); s.poly(PL(spline([(vx - w, .14), (vx - w * .6, .185), (vx, .2), (vx + w * .6, .185), (vx + w, .14), (vx + w * .7 + sT * .1, .085), (vx + sT * .12, .07), (vx - w * .7 + sT * .1, .085)], True, 4)), z + .045, "cap")
        elif st == "tails":  # short hair with two bunches, readable as a silhouette
            for q in (-1, 1): bx = q * (.4 - .1 * abs(sT)) - sT * .1; wv = .02 * math.sin(s.boil + q); s.poly(PL(spline([(bx * .86, .2), (bx + q * .12, .24 + wv), (bx + q * .2, .02 + wv), (bx + q * .1, -.2 + wv * 2), (bx - q * .02, -.02)], True, 4)), z - .024, "hair"); E(bx * .93, .19, -.018, .045, .045, "trim", OL * .7)
            if back: s.poly(PL(spline(top + [(-.37, -.14), (-.2, -.27), (0, -.22), (.2, -.27), (.37, -.14)], True, 3)), z + .02, "hair"); s.stroke(PL([(0, .4), (.01, -.2)]), z + .024, .008, "hi")
            else: s.poly(PL(top + [(-.385, -.1), (-.34, .06), (-.25 + o * .6, .16 + dy * .3), (-.08 + o, .21 + dy * .4), (.0 + o, .28 + dy * .4), (.09 + o, .2 + dy * .4), (.25 + o * .6, .15 + dy * .3), (.34, .06), (.385, -.1)]), z + .02, "hair")
            s.stroke(PL(arc(-.03, .06, .3, .27, 1.75, 2.6, 8)), z + .026, .02, "hi", False, True)
        elif st == "slick":  # combed back, grey side, sharp moustache
            if back: s.poly(PL(spline(top + [(-.35, -.18), (0, -.3), (.35, -.18)], True, 3)), z + .02, "hair")
            else:
                s.poly(PL(top + [(-.385, -.12), (-.33, .02), (-.29, .16), (-.17 + o * .6, .25 + dy * .3), (.02 + o, .17 + dy * .4), (.17 + o * .6, .25 + dy * .3), (.29, .16), (.33, .02), (.385, -.12)]), z + .02, "hair"); mx = .33 * math.sin(th * .82) * .96; my = -.135 + dy
                s.poly(PL(spline([(mx, my + .012), (mx + .1, my - .002), (mx + .19, my + .045), (mx + .12, my - .045), (mx, my - .02), (mx - .12, my - .045), (mx - .19, my + .045), (mx - .1, my - .002)], True, 3)), z + .03, "hair", OL * .6)
            for q in (-.13, .04, .2): s.stroke(PL([(q * .6 + o * .5, .27), (q, .36), (q * 1.3, .4)]), z + .026, .011, "hi", False, True)
        elif st == "messy":
            pts = []
            for i in range(12): a = -.2 + (PI + .4) * i / 11; q = .55 if i % 2 else .4; pts.append((q * math.cos(a), .03 + q * .95 * math.sin(a)))
            s.poly(PL(pts + ([(-.34, -.2), (-.18, -.3), (0, -.24), (.18, -.3), (.34, -.2)] if back else [(-.34, .08), (-.2 + o, .2), (-.1 + o, .12), (.02 + o, .22), (.14 + o, .12), (.26, .19), (.34, .08)])), z + .02, "hair")
        elif st == "flat":
            s.poly(PL([(.39, -.04), (.41, .2), (.36, .5), (-.36, .5), (-.41, .2), (-.39, -.04)] + ([(-.32, -.24), (.32, -.24)] if back else [(-.34, .1), (-.27, .17), (.27, .17), (.34, .1)])), z + .02, "hair")
