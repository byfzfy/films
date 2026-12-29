"""Shared story kit for 3D films: set builder helpers, a pose library and a walking, posing actor.  from storykit import *
Taken from onepct/story.py so new films do not copy it. An actor key is (time s, pose, x, y, facing deg, transition s)."""
import math, random
import bpy, bmesh
from toonrig import *
PI = math.pi; SETS = {}
class Set:
    """objects created inside the block belong to this set and are only rendered in its shots"""
    def __init__(s, n): s.n = n
    def __enter__(s): s.b = set(bpy.data.objects); return s
    def __exit__(s, *a): SETS[s.n] = [o for o in bpy.data.objects if o not in s.b]
_T = {}
def tn(h, d=.55):
    if (h, d) not in _T: _T[(h, d)] = toon("m" + h + str(d), h, d)
    return _T[(h, d)]
def S(size, loc, h, d=.55, hull=.03, rot=None):
    o = slab("s", size, h if not isinstance(h, str) else tn(h, d), hull); o.location = loc
    if rot: o.rotation_mode = "XYZ"; o.rotation_euler = rot
    return o
def rod(a, b, r, h, hull=.02): o = limb("r", r, r, h if not isinstance(h, str) else tn(h), hull); between(o, Vector(a), Vector(b)); return o
def cyl(r, depth, h, hull=.02, r2=None, seg=24):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=depth); return obj("cy", bm, h if not isinstance(h, str) else tn(h), hull)
def text(body, size, mat, loc=(0, 0, 0), rot=(PI / 2, 0, 0), align="CENTER"):
    c = bpy.data.curves.new("t", "FONT"); c.body = body; c.size = size; c.align_x = align; c.align_y = "CENTER"; c.extrude = .01; o = bpy.data.objects.new("t", c); bpy.context.scene.collection.objects.link(o); c.materials.append(mat); o.location = loc; o.rotation_euler = rot; return o
def star(r, depth, mat, hull=.02):
    """flat five-point star in the yz plane, facing +x"""
    bm = bmesh.new(); rim = [[], []]
    for k, x in enumerate((-depth / 2, depth / 2)):
        for i in range(10): a = PI / 2 + i * PI / 5; q = r if i % 2 == 0 else r * .45; rim[k].append(bm.verts.new((x, q * math.cos(a), q * math.sin(a))))
    for i in range(10): j = (i + 1) % 10; bm.faces.new((rim[0][i], rim[0][j], rim[1][j], rim[1][i]))
    c0, c1 = bm.verts.new((-depth / 2, 0, 0)), bm.verts.new((depth / 2, 0, 0))
    for i in range(10): j = (i + 1) % 10; bm.faces.new((c0, rim[0][j], rim[0][i])); bm.faces.new((c1, rim[1][i], rim[1][j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return obj("star", bm, mat, hull, False)
def hide(o, h):
    o.hide_render = h
    for c in o.children: hide(c, h)

IDLE = dict(hip=(0, 0, .9), lean=.02, side=0, feet=[(-.04, .15, 0), (.07, -.15, 0)], hands=[(.06, .37, .92), (.08, -.37, .92)], yaw=0, nod=0, brow=0, open=0, wide=1, smile=0, lx=0, lz=0)
def P(**k): d = dict(IDLE); d.update(k); return d
def sym(x, y, z, z2=None): return [(x, y, z), (x, -y, z2 if z2 is not None else z)]
PO = {
 "idle": IDLE, "sad": P(lean=.12, nod=.22, brow=1, hands=sym(.1, .3, .85), hip=(0, 0, .88)), "happy": P(smile=1, brow=.4, lean=-.03), "proud": P(smile=1, brow=.2, lean=-.1, hands=sym(-.02, .5, 1.02)), "shock": P(lean=-.14, brow=1.3, open=1.2, wide=1.3, hands=sym(.3, .42, 1.55)), "scared": P(lean=-.12, brow=1.2, wide=1.2, hands=sym(.25, .2, 1.4), hip=(-.05, 0, .86)),
 "hold": P(hands=sym(.42, .13, 1.12), nod=.18, lz=-1), "strain": P(hands=sym(.4, .12, 1.16), lean=.2, nod=.15, brow=-1.3, side=.06, hip=(0, 0, .84), feet=sym(0, .24, 0), open=.35), "strain2": P(hands=sym(.3, .13, 1.3), lean=-.22, nod=-.15, brow=-1.2, wide=.6, hip=(-.05, 0, .82), feet=sym(.02, .26, 0), open=.6), "give": P(hands=[(.12, .36, .95), (.62, -.1, 1.2)], smile=1, brow=.3, lean=.08), "openj": P(hands=sym(.36, .1, 1.15), smile=1, brow=.3, nod=.1),
 "talk": P(hands=[(.25, .42, 1.15), (.34, -.3, 1.2)], brow=.2), "finger": P(hands=[(.05, .4, .95), (.3, -.32, 1.62)], brow=-.35, lean=.06), "think": P(hands=[(.15, .3, .98), (.28, -.06, 1.5)], brow=-.3, nod=.1),
 "upA": P(hip=(0, 0, .44), lean=1.28, feet=[(-.82, .13, .02), (-.82, -.13, .02)], hands=sym(.44, .27, .04), nod=-.75, brow=-.8), "upB": P(hip=(0, 0, .22), lean=1.42, feet=[(-.82, .13, .02), (-.82, -.13, .02)], hands=sym(.44, .33, .04), nod=-.8, brow=-1.2, open=.5), "flop": P(hip=(0, 0, .17), lean=1.5, feet=[(-.84, .16, .02), (-.84, -.16, .02)], hands=[(.6, .6, .05), (.5, -.62, .05)], nod=-.3, brow=1.1, open=.8, wide=.5),
 "shove": P(hands=sym(.62, .2, 1.3), lean=.3, brow=-.8, smile=1, feet=[(-.4, .15, 0), (.25, -.15, 0)]), "squash": P(hands=sym(.15, .28, 1.3), lean=.05, brow=1.1, wide=1.2, open=.6, hip=(0, 0, .82)), "side": P(hands=[(.12, .4, 1.0), (.12, -.62, 1.15)], brow=.3, lean=-.03, smile=0), "carryd": P(hands=sym(.45, .34, 1.05), brow=.2, lean=-.06), "lift": P(hands=sym(.42, .3, 1.72), lean=-.12, brow=-.2, smile=1, feet=sym(0, .22, 0)), "liftlow": P(hands=sym(.5, .32, .5), lean=.75, hip=(-.2, 0, .6), brow=-.7, feet=sym(0, .24, 0)), "reachd": P(hands=[(.1, .36, .95), (.5, -.12, 1.02)], brow=.1), "lookp": P(hands=[(.12, .34, .95), (.4, -.1, 1.38)], nod=.12, brow=.9, lz=-.6),
 "arms": P(hands=[(.3, .72, 1.35), (.3, -.72, 1.35)], smile=1, brow=.5, lean=.05), "stepb": P(lean=-.16, hands=sym(.18, .22, 1.35), brow=1.1, hip=(-.08, 0, .88)), "hug": P(lean=.16, hands=[(.42, .14, 1.42), (.44, -.1, 1.28)], nod=.2, brow=.8, wide=.12, smile=1, hip=(.04, 0, .88)),
 "sit": P(hip=(0, 0, .56), feet=[(.42, .14, 0), (.44, -.14, 0)], hands=sym(.42, .2, .86), nod=.12), "sitsad": P(hip=(0, 0, .56), lean=.16, feet=[(.42, .14, 0), (.44, -.14, 0)], hands=[(.4, .22, .84), (.42, -.18, .86)], nod=.3, brow=1.1), "sithold": P(hip=(0, 0, .56), lean=.3, feet=[(.42, .14, 0), (.44, -.14, 0)], hands=[(.68, .1, 1.05), (.66, -.12, 1.03)], nod=.15, brow=1), "sithug": P(hip=(.2, 0, .6), lean=.95, feet=[(.35, .14, 0), (.4, -.14, 0)], hands=[(1.0, .3, 1.15), (1.05, -.25, 1.15)], nod=.1, brow=1, wide=.12, smile=1),
 "grip": P(hands=[(.52, .06, 1.12), (.3, -.06, 1.06)], lean=-.42, hip=(-.22, 0, .76), feet=[(.38, .2, 0), (-.12, -.22, 0)], brow=-1.4, open=.2, wide=.72), "grip2": P(hands=[(.5, .06, 1.16), (.28, -.06, 1.1)], lean=-.52, hip=(-.3, 0, .7), feet=[(.42, .2, 0), (-.05, -.22, 0)], brow=-1.5, open=.45, wide=.6, side=.04), "catch": P(hands=[(.72, .08, 1.3), (.6, -.08, 1.2)], lean=.25, hip=(.05, 0, .84), feet=[(.45, .16, 0), (-.5, -.16, 0)], brow=-1, open=1, wide=1.2), "cheer": P(hands=[(.05, .5, 1.98), (.05, -.5, 1.98)], open=1.2, brow=.6, lean=-.05), "lie": P(hip=(0, 0, .16), lean=-.24, feet=sym(.86, .13, .02), hands=[(.72, .56, .36), (.42, -.3, .22)], yaw=-.5, brow=.7, nod=.1, wide=.6), "liesm": P(hip=(0, 0, .16), lean=-.26, feet=sym(.86, .13, .02), hands=[(.52, .34, .3), (.42, -.3, .22)], yaw=-.35, brow=.6, smile=1, wide=.62), "liehug": P(hip=(0, 0, .16), lean=-.2, feet=sym(.86, .13, .02), hands=[(.42, .5, .72), (.42, -.3, .22)], yaw=-.15, nod=.14, brow=.8, smile=1, wide=.12), "sithug2": P(hip=(.02, 0, 1.0), lean=.34, feet=[(.1, .16, .1), (.02, -.16, .1)], hands=[(.56, .2, 1.45), (.58, -.22, 1.36)], nod=.15, brow=.9, smile=1, wide=.12), "sitr": P(hip=(0, 0, 1.0), lean=.14, feet=sym(.42, .14, .45), hands=[(.64, .06, 1.56), (.6, -.12, 1.53)], nod=.12, brow=1), "sitlow": P(hip=(-.02, 0, .95), lean=.24, feet=sym(.42, .14, .45), hands=[(.5, .2, 1.26), (.5, -.2, 1.25)], nod=.34, brow=1.2, wide=.7),
}
def bk(t, s=1.5): t = clamp(t) - 1; return t * t * ((s + 1) * t + s) + 1
def blend(a, b, t):
    o = {}
    for k in IDLE:
        x, y = a.get(k, IDLE[k]), b.get(k, IDLE[k])
        o[k] = [[mix(p, q, t) for p, q in zip(m, n)] for m, n in zip(x, y)] if k in ("feet", "hands") else [mix(p, q, t) for p, q in zip(x, y)] if k == "hip" else mix(x, y, t)
    return o
def live(nm, t):
    if nm == "pushup": return blend(PO["upA"], PO["upB"], .5 - .5 * math.cos(t * 4.6))
    if nm == "pushslow": return blend(PO["upA"], PO["upB"], ss(clamp(t / 1.6)) if t < 2 else 1 - .55 * ss((t - 2) / 1.6))
    if nm == "pushfast": return blend(PO["upA"], PO["upB"], .5 - .5 * math.cos(t * 13))
    if nm == "jumpy": p = dict(PO["cheer"]); h = abs(math.sin(t * 7)) * .22; p["hip"] = (0, 0, .9 + h); p["feet"] = [(x, y, z + h * .9) for x, y, z in p["feet"]]; p["hands"] = [(x, y, z + h) for x, y, z in p["hands"]]; return p
    if nm == "strainx": return blend(PO["strain"], PO["strain2"], ss(.5 + .7 * math.sin(t * 5)))
    if nm == "gripx": return blend(PO["grip"], PO["grip2"], ss(.5 + .6 * math.sin(t * 3.2)))
    return PO[nm]
def actor(keys, t):
    """keys: (time s, pose, x, y, facing deg, transition s). Walks when the distance is large; otherwise a pose change with overshoot."""
    i = max([j for j, k in enumerate(keys) if k[0] <= t] or [0]); k = keys[i]; pv = keys[max(0, i - 1)]; tr = k[5] if len(k) > 5 else .3; u = clamp((t - k[0]) / tr) if i else 1
    d = math.hypot(k[2] - pv[2], k[3] - pv[3]); mv = i > 0 and d > .55 and u < 1; e = ss(u) if mv else bk(u, .8) if u < 1 else 1
    x, y = mix(pv[2], k[2], e), mix(pv[3], k[3], e); a0, a1 = pv[4], k[4]; a1 += 360 * round((a0 - a1) / 360); fa = mix(a0, a1, ss(u * (4 if mv else 1.3)))
    p = blend(live(pv[1], t), live(k[1], t), ss(u) if mv else bk(u)) if u < 1 else dict(live(k[1], t - k[0] if k[1] == "pushslow" else t))
    if mv and not k[1].startswith("crawl"):
        run = d / tr > 3.4; ph = d * e * (4.4 if run else 5.6); st = math.sin(ph); q = .46 if run else .32
        p["feet"] = [(q * st, .14, max(0, math.cos(ph)) * (.26 if run else .12)), (-q * st, -.14, max(0, -math.cos(ph)) * (.26 if run else .12))]; p["hip"] = (0, 0, .88 + .035 * abs(math.cos(ph))); p["lean"] = .3 if run else .1
        if k[1] not in ("carryd", "hold", "ladder", "phone"): p["hands"] = [(-.32 * st + .08, .38, 1.0), (.32 * st + .08, -.38, 1.0)]
    br = math.sin(t * 3.6 + k[2]) * .01; p["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + br); p["hands"] = [(a, b, c + br * 1.4) for a, b, c in p["hands"]]
    return p, x, y, fa
