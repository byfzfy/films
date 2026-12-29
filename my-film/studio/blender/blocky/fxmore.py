"""More effects for the Roblox Style, in a file of its own: engine.py and fx.py stay as they are. A film switches them on with one line in its world.py, after "from places import *":
  import fxmore
Then a scene may also use, next to the effects of fx.py:
  fx=[dict(k="water", level=[(0, -.3), (2.5, .5)], area=(34, 26), at=(0, 6), wave=[dict(t=.8, frm=(0, 16), dir=-90, speed=5., h=1.4, length=2.2)])]
     a real surface: the level rises and falls, waves run over it with foam on their edge, foam lies around everybody who stands in it, and a camera under the level sees blue, thick air
  dict(k="lava", ...) the same with glowing crust          dict(k="band", a=(x, y), b=(x, y), t=.4, dur=.5, w=.16, col="#ff4a3a")   a rule on the floor: a glowing line that draws itself
  dict(k="crack", a=(x, y), b=(x, y), t=.6, dur=.35, w=.12, glow="#ff8a3a" or None)   the floor splits from a to b, with side cracks and crumbs
  dict(k="fire", at=(x, y, z), size=1.), dict(k="steam", ...)      dict(k="stream", a=.., b=.., of="water" | "fire", arc=.6)   runs from a to b
  dict(k="lightning", t=.7, at=(x, y))    a bolt far away that lights the whole scene for .15 s
  on="Bo" | ("Bo", "head" | "chest" | "L" | "R") | "thing"   every effect may hang on a person or a thing. fire, steam, dust and glow then leave a real trail, because every bit starts where the person was at that moment
Everything is a pure function of the time, like the rest: the same picture every time and in every program."""
import math, sys, zlib
import numpy as np, bpy
import fx, places, people
from people import stuff, lin
NEW = ("water", "lava", "band", "crack", "fire", "steam", "dust", "glow", "stream", "lightning")
def ss(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def rnd(e, i, n, m=8): return np.random.default_rng(zlib.crc32(e["k"].encode()) + 97 * i + e.get("seed", 0)).random((n, m))
def eye(n): return np.repeat(np.eye(3)[None], n, 0)
def level(e, t):
    L = e.get("level", 0.)
    if not isinstance(L, (list, tuple)): return float(L)
    for p, q in zip(L, L[1:]):
        if t < q[0]: return p[1] + (q[1] - p[1]) * float(ss((t - p[0]) / max(1e-6, q[0] - p[0])))
    return L[-1][1]
def rise(e, x, y, t, small=1.):
    """height of the surface, how much of it is the edge of a wave (0..1), and how far the edge leans forward"""
    z = np.full_like(x, level(e, t)); foam = np.zeros_like(x); lx, ly = np.zeros_like(x), np.zeros_like(x); c = e.get("chop", 1.) * small
    z += c * (.050 * np.sin(x * .9 + t * 1.5) + .038 * np.sin(y * 1.25 - t * 1.9 + x * .3) + .022 * np.sin(x * 2.3 - y * 1.7 + t * 2.7))
    for w in e.get("wave", ()):
        q0 = t - w.get("t", 0)
        if q0 < 0: continue
        a = math.radians(w.get("dir", -90)); d = (math.cos(a), math.sin(a)); fx_, fy = w.get("frm", (0, 14)); s = w.get("speed", 5.) * q0; side = (x - fx_) * -d[1] + (y - fy) * d[0]; q = (x - fx_) * d[0] + (y - fy) * d[1] - s + .35 * np.sin(side * .55 + 1.); ln = w.get("length", 2.); h = w.get("h", 1.2) * float(ss(q0 / w.get("grow", .6))) * (float(1 - ss((q0 - w["dur"]) / .8)) if "dur" in w else 1.)
        if "wide" in w: h = h * (1 - ss((np.abs(side) - w["wide"] / 2) / 2.))
        p = np.where(q > 0, np.exp(-(q / (ln * .34)) ** 2), np.exp(-(q / ln) ** 2)); z += h * p - .10 * h * np.exp(-((q - ln * .95) / (ln * .6)) ** 2); foam = np.maximum(foam, np.where(q > 0, p ** 3, np.exp(-(q / (ln * .42)) ** 2)) * np.clip(h / .5, 0, 1)); k = p ** 2 * h * .42; lx += d[0] * k; ly += d[1] * k
    return z, foam, lx, ly
def _surface(k):
    """the material: clear enough to see legs under it, seen from both sides"""
    if k == "lava":
        m = people._M.get("fx:lava")
        if not m: m = stuff("glow").copy(); m.name = "bk_lava"; b = m.node_tree.nodes["Principled BSDF"]; a = next(q for q in m.node_tree.nodes if q.type == "ATTRIBUTE"); m.node_tree.links.new(a.outputs["Alpha"], b.inputs["Emission Strength"]); people._M["fx:lava"] = m
        return m
    m = people._M.get("fx:water")
    if m: return m
    m = places._mk("water"); m.name = "bk_fxwater"; b = m.node_tree.nodes["Principled BSDF"]; a = next(q for q in m.node_tree.nodes if q.type == "ATTRIBUTE"); m.node_tree.links.new(a.outputs["Alpha"], b.inputs["Alpha"]); b.inputs["Roughness"].default_value = .10; m.surface_render_method = "BLENDED"; m.use_transparent_shadow = True; m.show_transparent_back = False; people._M["fx:water"] = m; return m
class Sheet:
    """one surface made of flat facets; its points move for every picture"""
    def __init__(s, k): me = bpy.data.meshes.new("bk_fx_" + k); me.materials.append(_surface(k)); s.k = k; s.o = bpy.data.objects.new("bk_fx_" + k, me); s.o.visible_shadow = False; bpy.context.scene.collection.objects.link(s.o); s.now = None
    def clear(s):
        if s.now is not None: s.now = None; s.o.data.clear_geometry(); s.o.data.update()
    def draw(s, e, t, feet):
        W, D = e.get("area", (34, 26)); ax, ay = e.get("at", (0, 6))[:2]; n = e.get("n", 120); m = max(8, int(n * D / W)); me = s.o.data; key = (W, D, ax, ay, n)
        if s.now != key:
            u, v = np.linspace(-1, 1, n + 1), np.linspace(-1, 1, m + 1); f = lambda q: .45 * q + .55 * q ** 3   # small facets where people act, large ones far away
            X, Y = np.meshgrid(ax + W / 2 * f(u), ay + D / 2 * f(v)); s.X, s.Y = X.ravel(), Y.ravel(); i = (np.arange(m)[:, None] * (n + 1) + np.arange(n)[None]).ravel(); F = np.stack([i, i + 1, i + n + 2, i + n + 1], 1).ravel(); me.clear_geometry(); me.vertices.add(len(s.X)); me.loops.add(len(F)); me.loops.foreach_set("vertex_index", F.astype(np.int32)); me.polygons.add(n * m); me.polygons.foreach_set("loop_start", np.arange(0, len(F), 4, dtype=np.int32)); me.update(calc_edges=True); me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); me.shade_flat(); s.now = key
        z, foam, lx, ly = rise(e, s.X, s.Y, t); lv = level(e, t); me.vertices.foreach_set("co", np.stack([s.X + lx, s.Y + ly, z], 1).ravel().astype(np.float32))
        if s.k == "lava": R = np.sin(s.X * 1.7 + 2.1 * np.sin(s.Y * .9 + t * .25)) * np.sin(s.Y * 2.1 + 1.7 * np.sin(s.X * 1.1 - t * .2)); hot = np.clip(.5 - R * 1.5 + foam, 0, 1); a_, b_ = np.array(lin("#3a1210")), np.array(lin("#ff7a1e")); C = a_ + (b_ - a_) * hot[:, None]; A = .15 + 3.0 * hot ** 2
        else:
            c0, c1, c2 = (np.array(lin(c)) for c in e.get("cols", ("#1f7fb0", "#4cc0dc", "#f2fdff"))); u = np.clip((z - lv) / .9 + .25, 0, 1)[:, None]; C = c0 + (c1 - c0) * u; f = np.clip(foam * 1.5 - .45 + .35 * np.sin(s.X * 5.1 + s.Y * 3.3) * foam, 0, 1)
            for x, y, r in feet: d = np.hypot(s.X - x, s.Y - y) - r; f = np.maximum(f, .75 * np.exp(-(d / .10) ** 2) + .30 * np.exp(-((d - .30 - .12 * math.sin(t * 2.6)) / .07) ** 2))
            C = C + (c2 - C) * f[:, None]; A = np.clip(e.get("alpha", .70) + .3 * f + .28 * np.clip((z - lv) / .6, 0, 1), 0, 1)
        me.color_attributes["Col"].data.foreach_set("color", np.concatenate([C, A[:, None]], 1).ravel().astype(np.float32)); me.update()
class More(fx.Fx):
    def __init__(s): super().__init__(); s.sheet = {k: Sheet(k) for k in ("water", "lava")}; s.objs = [s.o, *[q.o for q in s.sheet.values()]]; s.G = s.S = None
    def floor(s, x, y):
        """height of the floor at many places: marks climb a kerb like the feet do"""
        G = s.G["GROUNDS"].get(s.S["set"]); return np.array([G(a, b) if G else 0. for a, b in zip(np.atleast_1d(x), np.atleast_1d(y))], float)
    # ---- where a person or a thing is
    def root(s, n, t):
        """the place on the floor at an earlier time too"""
        G, S = s.G, s.S
        if n in G["CAST"]:
            if n in S["ride"]: v, off, _ = (*S["ride"][n], 0)[:3]; p = G["follow"](S, n)(t); return np.array((*p[:2], 0.))
            L = G["frames"](S, n); i = min(max(t * 30, 0), len(L) - 1); a, b = L[int(i)][0].translation, L[min(int(i) + 1, len(L) - 1)][0].translation; return np.array(a.lerp(b, i - int(i)))
        if n in S["go"]: x, y, _, _ = G["path"](S, n, max(0, t)); return np.array((x, y, 0.))
        return np.array(places.THINGS[n].matrix_world.translation)
    def spot(s, on, t):
        n, part = on if isinstance(on, (tuple, list)) else (on, "floor")
        if n not in s.G["CAST"]: return s.root(n, t)
        c = s.G["CAST"][n]; p = {"head": lambda: c.headP, "chest": lambda: c.ob["chest"].matrix_world.translation, "L": lambda: c.grip(0).translation, "R": lambda: c.grip(1).translation}.get(part, lambda: None)(); r = s.root(n, t)
        return r if p is None else r + np.array(p) - s.root(n, s.tr)
    def draw(s, L, tr):
        q = sys._getframe(1); s.G, s.S, s.tr = q.f_globals, q.f_locals["s"], tr; pos = q.f_locals.get("pos"); used = set(); K = []
        for i, e in enumerate(L):
            k = e["k"]
            if k in ("water", "lava"):
                if tr >= e.get("t", 0) and k not in used: used.add(k); s.wet(e, tr, k, pos, K, i)
            elif k == "lightning": s.bolt_light(e, tr); K.append((i, e))
            elif e.get("on") and k not in NEW: r = s.spot(e["on"], max(tr, 0) if k in ("magic", "embers", "rain", "snow", "leaves") else min(tr, e.get("t", 0))); K.append((i, dict(e, at=tuple(r + np.array(e.get("at", (0, 0, 0)), float)))))
            else: K.append((i, e))
        [w.clear() for k, w in s.sheet.items() if k not in used]; s.order = [i for i, _ in K]; super().draw([e for _, e in K], tr)
    def wet(s, e, tr, k, pos, K, i):
        feet = []; C = s.G["CAST"]
        for n in s.S["act"]:
            r = s.root(n, tr); z = float(rise(e, np.array([r[0]]), np.array([r[1]]), tr)[0][0])
            if r[2] - .05 < z < C[n].headP.z: feet.append((r[0], r[1], .30 * C[n].k))
        s.sheet[k].draw(e, tr, feet); K.append((i, dict(e, k="spray", of=k)))
        if pos is not None and k == "water" and pos.z < float(rise(e, np.array([pos.x]), np.array([pos.y]), tr)[0][0]) - .02: places.fog(lin(e.get("deep", "#1c6f9e")), .2, 4.2, .95)   # the camera is under water
    def bolt_light(s, e, tr):
        t = tr - e.get("t", 0); u = 0 if t < 0 or t > .28 else (1 if t < .06 else .35 if t < .10 else .9 if t < .15 else .9 * (1 - (t - .15) / .13)); S = s.G["SUN"].data
        if u > 0: S.energy = S.energy + e.get("power", 5.) * u; c = S.color; S.color = [a + (b - a) * u * .7 for a, b in zip(c, (.80, .88, 1.))]
    # ---- effects made of cubes: position, rotation, size, colour, glow
    def one(s, e, tr, i):
        k = e["k"]; i = s.order[i] if i < len(s.order) else i
        if k not in NEW and k != "spray": return super().one(e, tr, i)
        t = tr - e.get("t", 0)
        return None if t < 0 else getattr(s, "_" + k)(e, t, tr, i)
    def _spray(s, e, t, tr, i):
        """drops that fly off the edge of every wave"""
        o = []
        for j, w in enumerate(e.get("wave", ())):
            q = tr - w.get("t", 0)
            if q < .15 or q > w.get("dur", 99) + .4: continue
            n = e.get("spray", 170); U = rnd(dict(e, k="spray"), i + 7 * j, n); a = math.radians(w.get("dir", -90)); d = np.array((math.cos(a), math.sin(a))); sd = np.array((-d[1], d[0])); life = .55 + .35 * U[:, 0]; c = q / life + U[:, 1]; p = c % 1; b = q - p * life; ok = (b > .1) & (b < w.get("dur", 99)); wide = w.get("wide", e.get("area", (34, 26))[0] * .8); side = (U[:, 2] - .5) * wide; f = np.array(w.get("frm", (0, 14)))
            base = f + d * (w.get("speed", 5.) * b - .35 * np.sin(side * .55 + 1.) + w.get("length", 2.) * .10)[:, None] + sd * side[:, None]
            h = np.array([rise(e, base[m:m + 1, 0], base[m:m + 1, 1], b[m] + w.get("t", 0)) for m in range(n)]).reshape(n, 4); g = p * life; v = w.get("speed", 5.) * (.75 + .55 * U[:, 3]); P = np.stack([base[:, 0] + h[:, 2] + d[0] * v * g + sd[0] * (U[:, 4] - .5) * g, base[:, 1] + h[:, 3] + d[1] * v * g + sd[1] * (U[:, 4] - .5) * g, h[:, 0] + (.5 + 2.4 * U[:, 5]) * g - 4.9 * g * g], 1); S = (.035 + .075 * U[:, 6]) * np.sin(np.pi * np.clip(p * 1.05, 0, 1)) ** .6 * ok * np.clip(w.get("h", 1.2), .4, 1.6); o.append((P, U[:, 2:5] * 6 + g[:, None] * 5, S))
        if not o: return None
        P, A, S = (np.concatenate(q) for q in zip(*o)); n = len(P); hot = e.get("of") == "lava"; return P, fx.rot(A), np.repeat(S[:, None], 3, 1), np.repeat(np.array([lin("#ff9a3a" if hot else "#f4fdff")]), n, 0), np.full(n, 2. if hot else .30)
    def _band(s, e, t, tr, i):
        """tiles that light up one after the other; the light then breathes"""
        a, b = np.array(e["a"], float)[:2], np.array(e["b"], float)[:2]; L = np.linalg.norm(b - a); n = max(2, int(L / e.get("tile", .24))); u = (np.arange(n) + .5) / n; dur = e.get("dur", .5); on = np.clip((t - u * dur) / .09, 0, 1); off = 1 - ss((t - e["till"]) / .3) if "till" in e else 1.; w = e.get("w", .16); an = math.atan2(*(b - a)[::-1]); XY = a + (b - a) * u[:, None]; P = np.column_stack([XY, s.floor(*XY.T) + e.get("z", .012)]); pop = 1 + .5 * np.sin(np.pi * np.clip((t - u * dur) / .22, 0, 1)); S = np.stack([np.full(n, L / n * .90), w * pop, np.full(n, .02)], 1) * (on * off)[:, None]; c = np.repeat([lin(e.get("col", "#ff2a14"))], n, 0); glow = (.95 + .22 * np.sin(t * 4.2 - u * 7)) * on + 1.6 * np.exp(-np.clip(t - u * dur, 0, 9) * 7) * on; return P, fx.rot(np.repeat([[0, 0, an]], n, 0)), S, c, glow
    def _crack(s, e, t, tr, i):
        """a zigzag that runs from a to b; side cracks follow; crumbs jump out where it opens"""
        a, b = np.array(e["a"], float)[:2], np.array(e["b"], float)[:2]; L = np.linalg.norm(b - a); n = max(4, int(L / .22)); R = np.random.default_rng(11 + 97 * i + e.get("seed", 0)); d = (b - a) / L; sd = np.array((-d[1], d[0])); u = np.arange(n + 1) / n; off = np.concatenate([[0], np.where(np.arange(n - 1) % 2, 1, -1) * R.uniform(.04, .15, n - 1), [0]]); Q = a + (b - a) * u[:, None] + sd * off[:, None]; seg = [(Q[j], Q[j + 1], u[j], 1.) for j in range(n)]
        for j in range(2, n - 1, 3):
            p = Q[j]; q = R.choice((-1, 1)); an = R.uniform(.5, 1.0) * q; v = d * math.cos(an) + sd * math.sin(an)
            for m in range(R.integers(2, 5)): v2 = v + sd * R.uniform(-.5, .5); v2 /= np.linalg.norm(v2); r = p + v2 * R.uniform(.12, .24); seg.append((p, r, u[j] + .05 * (m + 1), .55 * .72 ** m)); p = r
        dur = e.get("dur", .35); A, B_ = np.array([q[0] for q in seg]), np.array([q[1] for q in seg]); at, k = np.array([q[2] for q in seg]), np.array([q[3] for q in seg]); on = ss((t - at * dur) / .10); w = e.get("w", .12) * k * (.55 + .45 * np.sin(np.pi * np.clip(at, .06, .94))) * (1 + .25 * R.uniform(-1, 1, len(k))) * on; D = B_ - A; ln = np.linalg.norm(D, axis=1); an = np.arctan2(D[:, 1], D[:, 0]); mid = A + D * (on * .5)[:, None]; m = len(ln); z = e.get("z", 0.) + s.floor(*mid.T); Z = fx.rot(np.stack([an * 0, an * 0, an], 1)); O = [(np.column_stack([mid, z + .004]), Z, np.stack([ln * on * 1.12, w, np.full(m, .012)], 1), "#120e14", 0.)]
        if e.get("glow"): O.append((np.column_stack([mid, z + .009]), Z, np.stack([ln * on * 1.02, w * .42, np.full(m, .010)], 1), e["glow"], 1.25 + .25 * math.sin(t * 5)))
        nrm = np.stack([-np.sin(an), np.cos(an)], 1)
        for q in (-1, 1): h = .022 * k * on; O.append((np.column_stack([mid + nrm * (w * .5 + .018)[:, None] * q, z + h * .5]), Z, np.stack([ln * on * .92, np.full(m, .030), h + 1e-5], 1), e.get("edge", "#b8aca4"), .03))   # the raised edge catches the light
        N = min(60, 3 * n); U = rnd(e, i, N); g = t - U[:, 0] * dur; T = .16 + .30 * U[:, 1]; q = np.clip(g / T, 0, 1); p = a + (b - a) * U[:, 0:1]; z = e.get("z", 0.) + s.floor(*p.T); an2 = U[:, 2] * 6.28; r = (.10 + .45 * U[:, 3]) * q; O.append((np.stack([p[:, 0] + np.cos(an2) * r, p[:, 1] + np.sin(an2) * r, z + .02 + 4 * (.10 + .30 * U[:, 4]) * q * (1 - q)], 1), fx.rot(U[:, 4:7] * 6 * (1 + q[:, None])), np.repeat(((.018 + .040 * U[:, 5]) * (g > 0))[:, None], 3, 1), e.get("edge", "#b8aca4"), .03))
        return tuple(np.concatenate(q) for q in zip(*[(P, R_, S, np.repeat([lin(c)], len(P), 0), np.full(len(P), gl)) for P, R_, S, c, gl in O]))
    def born(s, e, t, U, life):
        """an endless stream of bits: how old each one is (0..1), when it began, where that was"""
        c = t / life + U[:, 0]; q = c % 1; b = t - q * life; ok = (b >= 0) & (b <= e.get("dur", 99)); at = np.array(e.get("at", (0, 0, 0)), float); P = np.repeat(at[None], len(q), 0)
        if e.get("on"): P = P + np.array([s.spot(e["on"], x + e.get("t", 0)) for x in b])
        return q, b, ok, P
    def _fire(s, e, t, tr, i):
        z = e.get("size", 1.); n = e.get("n", 90); U = rnd(e, i, n); life = .45 + .35 * U[:, 1]; q, b, ok, P = s.born(e, t, U, life); a = U[:, 2] * 6.28; r = .26 * z * np.sqrt(U[:, 3]) * (1 - .75 * q); fl = .07 * z * np.sin(b * 9 + q * 5 + a); P = P + np.stack([np.cos(a) * r + fl, np.sin(a) * r, .05 + z * (.95 + .55 * U[:, 4]) * (1 - U[:, 3] * .55) * q], 1); S = z * .20 * (1 - q) ** .75 * np.clip(q * 8, .3, 1) * (.55 + .7 * U[:, 5]) * ok; K = np.array([lin(c) for c in ("#ffd860", "#ff9a14", "#f04a00", "#8a1200")]); w = np.clip(q * 3.1 + U[:, 3] * .7, 0, 2.999); j = w.astype(int); C = K[j] + (K[j + 1] - K[j]) * (w - j)[:, None]; return P, fx.rot(np.stack([a, a * 2, a * 3], 1) + q[:, None] * 2), np.repeat(S[:, None], 3, 1) * [[1, 1, 1.25]], C, 1.7 - 1.1 * q
    def _steam(s, e, t, tr, i):
        z = e.get("size", 1.); n = e.get("n", 34); U = rnd(e, i, n); life = 1.1 + .8 * U[:, 1]; q, b, ok, P = s.born(e, t, U, life); a = U[:, 2] * 6.28; P = P + np.stack([z * (np.cos(a) * .14 + .22 * q * np.sin(b * 2 + a)), z * np.sin(a) * .14 * (1 + q), z * 1.5 * q ** .8], 1); S = z * (.05 + .16 * q) * np.sin(np.pi * np.clip(q, 0, 1)) ** .7 * (.6 + .6 * U[:, 5]) * ok; return P, fx.rot(U[:, 3:6] * 6 + q[:, None]), np.repeat(S[:, None], 3, 1), np.repeat([lin(e.get("col", "#eef2f8"))], n, 0), np.full(n, .22)
    def _dust(s, e, t, tr, i):
        z = e.get("size", 1.); n = e.get("n", 70); U = rnd(e, i, n); life = .8 + .7 * U[:, 1]; q, b, ok, P = s.born(e, t, U, life); a = U[:, 2] * 6.28; h = e.get("high", 1.5) * U[:, 3]; g = q * life; P = P + np.stack([np.cos(a) * (.26 + .30 * q) * z, np.sin(a) * (.22 + .26 * q) * z, np.maximum(.012, h - .55 * g * g)], 1); c = np.array([lin(x) for x in e.get("cols", ("#e8c878", "#d8a850", "#fff0c0"))]); S = z * .034 * (.5 + U[:, 5]) * np.clip(q * 8, 0, 1) * np.clip((1 - q) * 3, 0, 1) * ok; return P, fx.rot(U[:, 3:6] * 6 + g[:, None] * 4), np.repeat(S[:, None], 3, 1), c[(U[:, 6] * len(c)).astype(int)], np.full(n, e.get("shine", .25))
    def _glow(s, e, t, tr, i):
        z = e.get("size", 1.); n = e.get("n", 44); U = rnd(e, i, n); life = .7 + .7 * U[:, 1]; q, b, ok, P = s.born(e, t, U, life); a = U[:, 2] * 6.28 + q * 2.4; P = P + np.stack([np.cos(a) * .46 * z, np.sin(a) * .40 * z, .05 + 1.7 * z * (.15 * U[:, 3] + .85 * q)], 1); S = .040 * z * (.5 + U[:, 5]) * np.sin(np.pi * q) * ok; return P, fx.rot(U[:, 3:6] * 6 + q[:, None] * 3), np.stack([S, S, S * 2.2], 1), np.repeat([lin(e.get("col", "#7fd0ff"))], n, 0), np.full(n, 2.2)
    def _stream(s, e, t, tr, i):
        fire = e.get("of", "water") == "fire"; n = e.get("n", 190); U = rnd(e, i, n); a = s.spot(e["a"], tr) if isinstance(e["a"], (str, tuple)) and isinstance(e["a"][0], str) else np.array(e["a"], float); b = s.spot(e["b"], tr) if isinstance(e["b"], str) or isinstance(e["b"][0], str) else np.array(e["b"], float); T = e.get("fly", .42); q = (t / T + U[:, 0]) % 1; st = t - q * T; ok = (st >= 0) & (st <= e.get("dur", 99)); w = e.get("w", .13) * (1 + (1.6 if fire else .9) * q); an = U[:, 2] * 6.28 + q * 6; r = w * np.sqrt(U[:, 3]); d = (b - a) / max(1e-6, np.linalg.norm(b - a)); x = np.cross(d, [0, 0, 1.]); x /= max(1e-6, np.linalg.norm(x)); y = np.cross(x, d); P = a + (b - a) * q[:, None] + x * (np.cos(an) * r)[:, None] + y * (np.sin(an) * r)[:, None]; P[:, 2] += 4 * e.get("arc", .35) * q * (1 - q); S = (.05 + .07 * U[:, 5]) * (1 + q * (1.3 if fire else .3)) * ok * np.clip(q * 14, 0, 1); K = np.array([lin(c) for c in (("#ffd860", "#ff8a10", "#e83c00") if fire else ("#e8fbff", "#7fd6f0", "#3aa6d8"))]); C = K[np.clip((U[:, 3] * 1.6 + q * 1.4 * fire).astype(int), 0, 2)]; o = [(P, fx.along(np.repeat([d], n, 0)), np.stack([S, S, S * 1.7], 1), C, np.full(n, 1.15 if fire else .22))]
        m = 60; V = rnd(dict(e, k="hit"), i, m); g = (t / .38 + V[:, 0]) % 1; ok = (t - g * .38 > T) & (t - g * .38 < e.get("dur", 99) + T); an = V[:, 1] * 6.28; v = (.5 + 1.3 * V[:, 2]); f = g * .38; p = b - d * .05 + np.stack([np.cos(an) * v * f, np.sin(an) * v * f, (1. + 2. * V[:, 3]) * f - 4.9 * f * f], 1); z = (.03 + .05 * V[:, 4]) * (1 - g) * ok; o.append((p, fx.rot(V[:, 2:5] * 6), np.repeat(z[:, None], 3, 1), np.repeat(K[:1], m, 0), np.full(m, 1.3 if fire else .3))); return tuple(np.concatenate(z) for z in zip(*o))
    def _lightning(s, e, t, tr, i):
        if t > .26: return None
        R = np.random.default_rng(5 + 97 * i + e.get("seed", 0)); x, y = e.get("at", (3, 26))[:2]; H = e.get("high", 16.); n = 13; z = np.linspace(H, 0, n + 1); p = np.stack([x + np.concatenate([[0], np.cumsum(R.uniform(-1, 1, n))]) * H * .05, np.full(n + 1, float(y)), z], 1); G = [(p[j], p[j + 1], 1.) for j in range(n)]
        for j in (4, 7): q = p[j].copy(); sg = R.choice((-1, 1)); [G.append((q.copy(), (q := q + np.array((sg * R.uniform(.3, .8), 0, -R.uniform(.7, 1.2))) * H * .05), .5)) for _ in range(4)]
        A, B_, k = np.array([g[0] for g in G]), np.array([g[1] for g in G]), np.array([g[2] for g in G]); D = B_ - A; ln = np.linalg.norm(D, axis=1); w = H * .010 * k * (1 if t < .06 or .10 <= t < .15 else .45) * (1 if t < .15 else 1 - (t - .15) / .11); m = len(k); return (A + B_) / 2, fx.along(D), np.stack([w, w, ln * 1.06], 1), np.repeat([lin("#dfeaff")], m, 0), np.full(m, 7.)
fx.Fx = More   # engine.py asks for fx.Fx() after it has read world.py
