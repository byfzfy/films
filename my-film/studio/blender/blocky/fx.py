"""Blocky effects, all built from small cubes with numpy: one mesh, made new for every picture, and every cube is a pure function of time (same picture every time, on every worker).
  fx=[dict(k="debris", t=1.2, at=(0, 0, .5), n=40, power=3., cols=["#8a5a34"], size=.09, dur=1.6)]
bursts: debris, sparks, confetti, smoke, ring      streams from t to t + dur: magic, embers      weather in the box area=(wide, deep, high) around at: rain, snow, leaves"""
import math, zlib
import numpy as np, bpy
from people import stuff, lin
CUBE = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]); QUADS = np.array([(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
COLS = dict(debris=["#8a5a34", "#a8743f", "#6a4a34"], sparks=["#ffd27a", "#ffb040", "#fff0c0"], confetti=["#ff5a6e", "#ffcf3f", "#4ab8ff", "#6adf8a", "#b07cff"], magic=["#7fd0ff", "#a8f0ff", "#5a9cff"], rain=["#a8c4e8"], snow=["#ffffff", "#e4eeff"], leaves=["#d8783a", "#e0a83a", "#a8502c"], embers=["#ff8a3a", "#ffc060"], smoke=["#c8c0b8", "#b0a8a4", "#ddd6cc"], ring=["#ffe08a", "#ffffff"])
def rot(a):
    """n rows of three angles -> n rotation matrices"""
    c, s = np.cos(a), np.sin(a); o, z = np.ones(len(a)), np.zeros(len(a)); X = np.stack([o, z, z, z, c[:, 0], -s[:, 0], z, s[:, 0], c[:, 0]], 1).reshape(-1, 3, 3); Y = np.stack([c[:, 1], z, s[:, 1], z, o, z, -s[:, 1], z, c[:, 1]], 1).reshape(-1, 3, 3); Z = np.stack([c[:, 2], -s[:, 2], z, s[:, 2], c[:, 2], z, z, z, o], 1).reshape(-1, 3, 3); return Z @ Y @ X
def along(d):
    """rotation that puts z along d"""
    z = d / np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); up = np.where(np.abs(z[:, 2:3]) > .95, [[1., 0, 0]], [[0, 0, 1.]]); x = np.cross(up, z); x /= np.linalg.norm(x, axis=1, keepdims=True); return np.stack([x, np.cross(z, x), z], 2)
class Fx:
    def __init__(s): me = bpy.data.meshes.new("bk_fx"); me.materials.append(stuff("face")); s.o = bpy.data.objects.new("bk_fx", me); bpy.context.scene.collection.objects.link(s.o); s.objs = [s.o]
    def draw(s, L, tr):
        V, C = [], []
        for i, e in enumerate(L):
            r = s.one(e, tr, i)
            if r is None: continue
            pos, R, size, col, em = r; ok = size.max(1) > 1e-4
            if ok.any(): V.append((np.einsum("nij,nkj->nki", R[ok], CUBE[None] * size[ok][:, None])) + pos[ok][:, None]); C.append(np.concatenate([col[ok], em[ok][:, None]], 1).repeat(8, 0))
        me = s.o.data; me.clear_geometry()
        if not V: me.update(); return
        V = np.concatenate(V).reshape(-1, 3); n = len(V) // 8; F = (QUADS[None] + np.arange(n)[:, None, None] * 8).reshape(-1); me.vertices.add(len(V)); me.vertices.foreach_set("co", V.ravel().astype(np.float32)); me.loops.add(len(F)); me.loops.foreach_set("vertex_index", F.astype(np.int32)); me.polygons.add(n * 6); me.polygons.foreach_set("loop_start", np.arange(0, len(F), 4, dtype=np.int32)); me.update(calc_edges=True); at = me.color_attributes.get("Col") or me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.concatenate(C).ravel().astype(np.float32)); me.shade_flat(); me.update()
    def one(s, e, tr, i):
        k = e["k"]; t = tr - e.get("t", 0); w = k in ("rain", "snow", "leaves"); n = e.get("n", dict(rain=420, snow=300, leaves=46, magic=60, embers=50, confetti=90, smoke=26, ring=30, sparks=36, debris=36)[k]); dur = e.get("dur", 99 if w else dict(debris=1.8, sparks=.6, confetti=3.2, smoke=1.3, ring=.7).get(k, 2.))
        if t < 0 or t > dur + (1.2 if k in ("magic", "embers") else 0): return None
        R = np.random.default_rng(zlib.crc32(k.encode()) + 97 * i + e.get("seed", 0)); U = R.random((n, 8)); at = np.array(e.get("at", (0, 0, 0)), float); P = e.get("power", 1.); S = e.get("size", dict(debris=.10, sparks=.030, confetti=.055, magic=.05, rain=.012, snow=.035, leaves=.085, embers=.03, smoke=.26, ring=.09)[k]); cc = np.array([lin(c) for c in e.get("cols", COLS[k])]); col = cc[(U[:, 7] * len(cc)).astype(int) % len(cc)]; glow = np.zeros(n) + .03; a = U[:, 0] * 2 * np.pi; sz = np.ones((n, 3)) * S * (.55 + .9 * U[:, 1:2]); an = U[:, 2:5] * 6.28; spin = (U[:, 2:5] - .5) * 14
        if k == "debris":
            v = np.stack([np.cos(a) * (.5 + 1.6 * U[:, 5]), np.sin(a) * (.5 + 1.6 * U[:, 5]), 2.2 + 3.4 * U[:, 6]], 1) * P; g = 9.8; z0 = at[2]; T = (v[:, 2] + np.sqrt(v[:, 2] ** 2 + 2 * g * max(z0, .01))) / g; q = np.minimum(t, T); b = np.clip(t - T, 0, .28); pos = at + np.stack([v[:, 0] * (q + b * .5), v[:, 1] * (q + b * .5), v[:, 2] * q - .5 * g * q * q], 1); pos[:, 2] = np.maximum(pos[:, 2], sz[:, 2] * .5) + np.where(t > T, .16 * U[:, 5] * np.sin(np.pi * np.clip(b / .28, 0, 1)), 0); an = an + spin * (q + b * .6)[:, None]; sz = sz * np.clip((dur - t) / .35, 0, 1)
            e = np.clip((t - T) / .28, 0, 1)[:, None]; e = e * e * (3 - 2 * e); E_ = (U[:, 2:5] * 6.28) + spin * (T + .28 * .6)[:, None]; flat = np.round(E_ / (np.pi / 2)) * np.pi / 2; flat[:, 2] = E_[:, 2]; an = an * (1 - e) + flat * e   # comes to rest on a side, softly
        elif k == "sparks": v = np.stack([np.cos(a), np.sin(a), .3 + 1.5 * U[:, 5] - .4], 1) * (2.5 + 4 * U[:, 6:7]) * P; f = (1 - np.exp(-5 * t)) / 5; pos = at + v * f + np.array([0, 0, -3.2 * t * t]); d = v * np.exp(-5 * t) + np.array([0, 0, -6.4 * t]); L = np.linalg.norm(d, axis=1); sz = np.stack([sz[:, 0], sz[:, 0], sz[:, 0] + L * .035], 1) * np.clip(1 - t / (dur * (.5 + .5 * U[:, 1])), 0, 1)[:, None]; return pos, along(d), sz, col, glow + 2.4
        elif k == "confetti": v = np.stack([np.cos(a) * U[:, 5], np.sin(a) * U[:, 5], 1.6 + 1.6 * U[:, 6]], 1) * 1.9 * P; f = (1 - np.exp(-2.6 * t)) / 2.6; pos = at + v * f + np.stack([.12 * np.sin(t * 3 + a), .12 * np.cos(t * 2.6 + a), np.zeros(n) - .85 * max(0, t - .25)], 1); pos[:, 2] = np.maximum(pos[:, 2], .01); an = an + spin * t * (pos[:, 2:3] > .012); sz = np.stack([sz[:, 0], sz[:, 0] * .7, sz[:, 0] * .10], 1) * np.clip((dur - t) / .5, 0, 1); glow += .12
        elif k == "smoke": f = 1 - np.exp(-3.2 * t); pos = at + np.stack([np.cos(a) * U[:, 5] * f, np.sin(a) * U[:, 5] * f * .7, (.25 + .8 * U[:, 6]) * f * .9 + .25 * t], 1) * P; an = an + spin * .12 * t; q = t / (dur * (.6 + .4 * U[:, 1])); sz = sz * (np.clip(q * 6, 0, 1) * np.clip(1 - q, 0, 1) ** .6)[:, None]
        elif k == "ring": a = np.arange(n) / n * 2 * np.pi; r = P * 1.8 * (1 - (1 - min(1, t / dur)) ** 3); pos = at + np.stack([np.cos(a) * r, np.sin(a) * r, np.zeros(n) + S * .5], 1); an = np.stack([a * 0, a * 0, a], 1); sz = np.ones((n, 3)) * S * (1 - t / dur); glow += 1.4
        elif k in ("magic", "embers"):
            life = 1.2 if k == "magic" else 1.6; ph = U[:, 5]; c = t / life + ph; q = c % 1; born = (np.floor(c) - ph) * life; on = (born >= 0) & (born <= dur); r = e.get("r", .55)
            if k == "magic": A_ = a + q * 5.2; pos = at + np.stack([np.cos(A_) * r * (1 - .45 * q), np.sin(A_) * r * (1 - .45 * q), q * 1.9 * P], 1)
            else: pos = at + np.stack([np.cos(a) * r * U[:, 6] + .22 * np.sin(q * 5 + a), np.sin(a) * r * U[:, 6] + .16 * np.cos(q * 4 + a), q * 2.4 * P], 1)
            an = an + spin * .4 * q[:, None]; sz = sz * (np.clip(q * 7, 0, 1) * np.clip((1 - q) * 2.2, 0, 1) * on)[:, None]; glow += 2.6
        else:
            W, D, H = e.get("area", (9, 7, 5)); sp = dict(rain=11., snow=1.05, leaves=.9)[k] * P * (.8 + .4 * U[:, 5]); z = H - (U[:, 6] * H + sp * t) % H; x, y = (U[:, 2] - .5) * W, (U[:, 3] - .5) * D; wd = e.get("wind", .12 if k == "rain" else .35)
            if k == "rain": pos = at + np.stack([x - wd * (H - z), y, z], 1); d = np.stack([np.zeros(n) - wd, np.zeros(n), np.zeros(n) - 1], 1); return pos, along(d), np.stack([sz[:, 0], sz[:, 0], .30 + .25 * U[:, 1]], 1), col, glow + .12
            pos = at + np.stack([(x + wd * t + .25 * np.sin(t * 1.4 + a) + W / 2) % W - W / 2, y + .2 * np.cos(t * 1.1 + a), z], 1); an = an + spin * .16 * t; k == "leaves" and sz.__setitem__((slice(None), 2), .008); k == "snow" and glow.__iadd__(.15); sz = sz * np.clip(np.minimum(z, H - z) / .15, 0, 1)[:, None]
        return pos, rot(an), sz, col, glow
