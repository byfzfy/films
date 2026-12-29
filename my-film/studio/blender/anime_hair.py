"""Anime hair clump generator (Blender 5.x, bpy + bmesh).

Each lock is a tapered, curved blade: an elliptical cross-section swept along a quadratic
Bezier from a scalp root to a tip, flattened (anime locks are wider than thick), tapering to
a point. Locks are joined into one mesh with a per-vertex 'tip' attribute (0 root -> 1 tip)
for a root-to-tip colour gradient in the cel shader.

Coordinates are head-local: origin = head centre, +Z up, -Y = face forward, unit = head radius.
place(head_center, head_radius) maps them to world space.
"""
import math
import random

import bmesh
import bpy
from mathutils import Vector


def _bez(p0, p1, p2, t):
    return (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t * t * p2


def _bez_d(p0, p1, p2, t):
    return 2 * (1 - t) * (p1 - p0) + 2 * t * (p2 - p1)


def lock(bm, tip_layer, root, ctrl, tip, width, thick, seg=14, ring=8, normal_hint=None, curl=0.0):
    """Add one lock to bm. root/ctrl/tip are Vectors. width/thick at the root."""
    rings = []
    tips = []
    for i in range(seg + 1):
        t = i / seg
        c = _bez(root, ctrl, tip, t)
        d = _bez_d(root, ctrl, tip, t).normalized()
        # side axis: perpendicular to the lock and to the outward normal (blade lies on the scalp)
        n = (normal_hint or c).normalized()
        side = d.cross(n)
        if side.length < 1e-4:
            side = d.cross(Vector((0, 0, 1)))
        side.normalize()
        up = side.cross(d).normalized()
        # taper: full until 25 %, then to a point; slight belly
        k = 1.0 if t < 0.25 else max(0.0, 1.0 - (t - 0.25) / 0.75) ** 0.85
        w = width * k * (1.0 + 0.15 * math.sin(math.pi * t))
        h = thick * k
        ang0 = curl * t
        verts = []
        for j in range(ring):
            a = 2 * math.pi * j / ring + ang0
            # lens-shaped section, sharp edges left/right (anime lock look)
            ca, sa = math.cos(a), math.sin(a)
            p = c + side * (w * ca) + up * (h * sa * (1 - 0.6 * abs(ca)))
            verts.append(bm.verts.new(p))
        rings.append(verts)
        tips.append(t)
    tip_v = bm.verts.new(tip + _bez_d(root, ctrl, tip, 1.0).normalized() * 0.02)
    for i in range(seg):
        a, b = rings[i], rings[i + 1]
        for j in range(ring):
            bm.faces.new((a[j], a[(j + 1) % ring], b[(j + 1) % ring], b[j]))
    for j in range(ring):
        bm.faces.new((rings[-1][j], rings[-1][(j + 1) % ring], tip_v))
    bm.faces.new(list(reversed(rings[0])))  # cap root (hidden in scalp)
    bm.verts.ensure_lookup_table()
    for i, vs in enumerate(rings):
        for v in vs:
            v[tip_layer] = tips[i]
    tip_v[tip_layer] = 1.0


def sph(theta_deg, phi_deg, r=1.0):
    """theta: azimuth, 0 = face front (-Y), 90 = left side (+X). phi: elevation from the equator."""
    t, p = math.radians(theta_deg), math.radians(phi_deg)
    return Vector((math.sin(t) * math.cos(p) * r, -math.cos(t) * math.cos(p) * r, math.sin(p) * r))


def build(name, specs, center, radius, scalp=0.97, seed=1):
    """specs: list of dicts {theta, phi, length, dir:(dx,dy,dz) local, bend, width, thick, curl}."""
    rnd = random.Random(seed)
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    tip_layer = bm.verts.layers.float.new("tip")
    for s in specs:
        root = sph(s["theta"], s["phi"], scalp)
        out = root.normalized()
        d = Vector(s["dir"]).normalized()
        L = s["length"]
        tip = root + d * L
        # control point pushed outward so the lock arcs off the scalp instead of cutting through
        ctrl = root + d * (L * 0.45) + out * (L * s.get("bend", 0.25))
        lock(bm, tip_layer, root, ctrl, tip, s["width"], s["thick"], normal_hint=out,
             curl=s.get("curl", 0.0) + rnd.uniform(-0.15, 0.15))
    bm.to_mesh(me)
    bm.free()
    me.transform(__import__("mathutils").Matrix.Scale(radius, 4))
    ob = bpy.data.objects.new(name, me)
    ob.location = center
    for p in me.polygons:
        p.use_smooth = True
    return ob


# ---------------------------------------------------------------- presets (generic, original characters)
def fringe_down(seed=7):
    """Fringe style: hair falls forward over the forehead and eyes, messy tapered locks."""
    rnd = random.Random(seed)
    S = []
    # fringe: long locks from the crown front falling down over the forehead/eyes, slightly parted
    for i, th in enumerate(range(-55, 60, 9)):
        S.append(dict(theta=th + rnd.uniform(-3, 3), phi=58 + rnd.uniform(-6, 4),
                      length=1.05 + rnd.uniform(-0.12, 0.18) - abs(th) / 260,
                      dir=(math.sin(math.radians(th)) * 0.5, -0.85, -1.0 + abs(th) / 200),
                      bend=0.32, width=0.17, thick=0.05, curl=rnd.uniform(-0.4, 0.4)))
    # sides: over the ears, down to the jaw, flicking outward
    for side in (-1, 1):
        for k in range(6):
            th = side * (70 + k * 13)
            S.append(dict(theta=th + rnd.uniform(-4, 4), phi=40 + rnd.uniform(-8, 8),
                          length=0.85 + rnd.uniform(-0.1, 0.15),
                          dir=(side * 0.55, 0.05 * k, -1.0), bend=0.3, width=0.16, thick=0.05))
    # crown and back: volume, locks sweeping back and down, tips flaring
    for k in range(18):
        th = 120 + k * 7 + rnd.uniform(-4, 4)
        th = th if th <= 180 else th - 360
        S.append(dict(theta=th, phi=35 + rnd.uniform(-12, 25),
                      length=0.95 + rnd.uniform(-0.1, 0.2),
                      dir=(math.sin(math.radians(th)) * 0.6, math.cos(math.radians(th)) * -0.6 + 0.5, -0.9),
                      bend=0.35, width=0.2, thick=0.06))
    # top cover: fills the crown so no scalp shows
    for k in range(16):
        th = rnd.uniform(-180, 180)
        S.append(dict(theta=th, phi=72 + rnd.uniform(-8, 12), length=0.75,
                      dir=(math.sin(math.radians(th)) * 0.8, -math.cos(math.radians(th)) * 0.8, -0.35),
                      bend=0.35, width=0.22, thick=0.06))
    return S


def spikes_up(seed=11):
    """Band style: a headband pushes the hair up into tall flame-like spikes."""
    rnd = random.Random(seed)
    S = []
    for k in range(44):
        th = rnd.uniform(-180, 180)
        ph = rnd.uniform(40, 85)
        out = sph(th, ph)
        d = (out.x * 0.65 + rnd.uniform(-0.15, 0.15), out.y * 0.65 + 0.12, 1.0)
        S.append(dict(theta=th, phi=ph, length=0.95 + rnd.uniform(-0.15, 0.35) * (ph / 85),
                      dir=d, bend=0.12, width=0.2, thick=0.06, curl=rnd.uniform(-0.6, 0.6)))
    # short locks under the band at the sides/back
    for k in range(14):
        th = rnd.uniform(60, 300)
        th = th if th <= 180 else th - 360
        S.append(dict(theta=th, phi=rnd.uniform(5, 25), length=0.45,
                      dir=(math.sin(math.radians(th)) * 0.5, math.cos(math.radians(th)) * -0.3 + 0.3, -1.0),
                      bend=0.2, width=0.16, thick=0.05))
    return S
