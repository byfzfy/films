"""Places that explain: the world itself is cut open or becomes the scale. No chart is laid over the picture; words stay with the captions."""
from rooms.kit import *
from rooms.kit import np, bmesh, cinema
from rooms.out import tree, house_
def arrow(name, a, b, col="#ff6a4a", r=.05, y_=None):
    """an arrow that grows from a to b: parts=dict(<name>=[(0, 0), (.4, 1)]). Thickness and length show how strong the force is"""
    a, b = Vector(a), Vector(b); d = b - a; L_ = d.length; m = G(col, 1.35); s = rod((0, 0, 0), (0, 0, 1), r, m, .012); t = cone("tip", r * 2.3, r * 4.2, m, .012); q = d.to_track_quat("Z", "Y").to_matrix().to_4x4(); base_ = s.matrix_basis.copy()
    def grow(v):
        v = max(v, 0); ln = max(L_ * v - r * 3.4, .001); s.matrix_basis = TR(a) @ q @ Matrix.Diagonal((1, 1, ln, 1)) @ base_; t.matrix_basis = TR(a + d.normalized() * (ln + r * 1.9)) @ q @ Matrix.Scale(clamp(v * 4), 4); s.hide_render = t.hide_render = v < .02
    part(name, [s, t], grow); return s, t
def cutaway(name="cutaway", colours=("#6a4a34", "#8a5a3a", "#5a4a5a", "#3f4460", "#2a2c48"), tunnel=True):
    """the ground is cut open like a cake: grass and a house on top, five layers below, a tunnel with small lamps. People stand in the tunnel at y = 0. Looks: evening, night, under. Lamp: tunnel. Part: lift 0..1 (a cage goes from the top down to the tunnel)"""
    with Room(name):
        T0, T1, W = -.02, 2.3, 9.; z = 5.6; tops = [z, z - .8, z - 1.75, 2.75, -.05, -2.2]
        for i, c in enumerate(colours):
            hi, lo = tops[i], tops[i + 1]; Y = .9
            for x0, x1, a, b in (((-W, W, lo, hi),) if not (tunnel and lo < T1 and hi > T0 + .01) else ((-W, W, T1, hi), (-W, -3.4, lo, T1), (3.4, W, lo, T1))):
                if b - a > .02: S((x1 - x0, 1.8, b - a), ((x0 + x1) / 2, Y + .1, (a + b) / 2), concrete(c, .9), hull=0)
            S((2 * W, .03, .05), (0, -.02, hi - .02), dark(c, .45), hull=0) if i not in (3,) else None
            for _ in range(34):
                x, q = rnd.uniform(-4.4, 4.4), rnd.uniform(lo + .12, hi - .12)
                if tunnel and -3.5 < x < 3.5 and T0 - .1 < q < T1 + .15: continue
                r = rnd.uniform(.05, .15); (rock(x, 0, q, r, dark(c, rnd.choice((.7, 1.35))), .7) if i % 2 else S((r * 2.6, .06, r * .5), (x, -.01, q), dark(c, rnd.choice((.72, 1.3))), hull=0, rot=(0, rnd.uniform(-.3, .3), 0)))
        S((2 * W, 2.2, .16), (0, .9, z + .04), tn("#4a8a4c"), hull=.014); lift_(z + .12, lambda: (grass(-4.4, 4.4, -.15, .1, 90, "#5aa054", .2), house_(-1.7, 1.2, 2.2, 1.9, "#c08a5a", floors=1), tree(1.6, 1.0, 2.2, .1, leaf="#3f7a4c")))
        if tunnel:
            S((7, 1.6, .08), (0, .9, -.05), concrete("#4a3a34", .7), hull=0); S((7, .1, 2.4), (0, 1.75, 1.15), concrete("#3a2c30", .9), hull=0); [S((.14, .14, 2.25), (x, .15, 1.13), wood("#8a5c38"), hull=.014) for x in (-3.2, -1.6, 1.6, 3.2)]; S((6.8, .16, .16), (0, .15, 2.25), wood("#7a4e30"), hull=.014)
            gl = [at(ball("tb", .055, G("#ffd890", 1.7), 0), x, .4, 2.02) for x in (-2.4, 0, 2.4)]; lamp("tunnel", "AREA", (0, .3, 2.1), 90, "#ffb868", gl, size=5, tgt=(0, .8, 0)); air(*[cinema.disc((x, .3, 2.02), .5, "#ffc880", .4) for x in (-2.4, 0, 2.4)])
            cage = [S((.9, .7, .06), (2.35, .8, .06), metal("#d8a83c"), hull=.010), S((.9, .7, .06), (2.35, .8, 1.95), metal("#d8a83c"), hull=.010)] + [S((.05, .05, 1.9), (2.35 + g * .42, .8 + q * .3, 1.0), metal("#d8a83c"), hull=.008) for g in (-1, 1) for q in (-1, 1)]; C0 = [o.location.copy() for o in cage]; part("lift", cage, lambda v: [setattr(o, "location", c + Vector((0, 0, (1 - v) * z))) for o, c in zip(cage, C0)])
def lift_(dz, build):
    """build something as if the ground were at 0 and set it down dz higher"""
    old = set(bpy.data.objects); build(); [setattr(o, "location", o.location + Vector((0, 0, dz))) for o in bpy.data.objects if o not in old and not o.parent]
def deep(name="deep", zones=(("#4a9aa8", "#2a7a90"), ("#256a8a", "#1a4a78"), ("#173a68", "#102650"), ("#0c1c40", "#060e28")), step=2.6):
    """a column of water whose depth is the scale: marks at the left, four zones that get darker, light from above. Camera and people sink: change z of the person and the camera. Looks: xray, night. Lamp: surface. People at y = 0 with nogs=(name,) in the scene (they float, so no ground shadow), surface at z = 0, zone n starts at -n * step"""
    with Room(name):
        for i, (a, b) in enumerate(zones):
            for k in range(6): u = k / 6; ca, cb = lin(a), lin(b); h = "#%02x%02x%02x" % tuple(round(255 * (max(mix(x, y, u), 0) ** (1 / 2.2))) for x, y in zip(ca, cb)); S((26, .1, step / 6 + .01), (0, 6, -(i + (k + .5) / 6) * step), G(h, .8), hull=0)
            S((3.2, .02, .012), (0, .9, -i * step), G("#d8f4ff", .8), hull=0); [S((.34 if j % 5 == 0 else .18, .02, .02), (-1.5, .4, -(i + j / 10) * step), G("#d8f4ff", 1.), hull=0) for j in range(10)]
        S((26, .1, 5), (0, 6, 2.5), G("#9ad0e8", .9), hull=0); S((26, 7, .05), (0, 2.6, .02), G("#c8f0f8", .7), hull=0); lamp("surface", "AREA", (0, -1, 2.5), 220, "#d8f4ff", size=4, tgt=(0, 0, -3)); [at(ball("bub", rnd.uniform(.02, .06), G("#d8f4ff", .8), 0, sub=2), rnd.uniform(-1.6, 1.9), rnd.uniform(.3, 1.6), -rnd.uniform(.2, 10)) for _ in range(60)]
        air(*[cinema.shaft((x, 3.0, .1), (x + .9, 3.0, -6), .5, 1.6, "#c8f4ff", .22) for x in (-2.2, -.6, 1.1)])
