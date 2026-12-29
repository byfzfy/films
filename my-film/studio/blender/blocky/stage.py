"""Light of the classic people and the sky pictures. Used by engine.py and sheets.py.
  Sky    a panorama from assets/sky/<name>.hdr behind a place, turned so that its sun stands where our sun lamp stands. Without the file the drawn sky stays.
  Stars  every person has an own key, fill and rim light. They touch this person only, stand 45 degrees beside the camera and keep their side for the whole shot, so a face never goes dark and never flickers."""
import math, os
import bpy
import numpy as np
from mathutils import Vector
from toonrig import clamp, lin
PI = math.pi; HOME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sky")
def file_of(name): p = os.path.join(HOME, f"{name}.hdr"); return p if name and os.path.exists(p) else None
def stamp(name): p = file_of(name); return f"{name} {os.path.getsize(p)}" if p else ""
def spec(a):
    """the part of a look that only the classic body uses, as numbers: exposure, glow, sky picture 0/1, key, its colour, fill, its colour, rim, its colour"""
    q = a.get("people") or ((26, a["keycol"]), (8, a["keycol"]), (max(18, a["rimk"] * .30), a["rim"])); return [a.get("expo", 0.), a.get("glow", .30), 1. if file_of(a.get("hdr")) else 0., *[v for e, c in q for v in (float(e), lin(c))]]
class Sky:
    def __init__(s, world, bg):
        s.w, s.t, s.bg, s.pic = world, world.node_tree, bg, {}; s.old = bg.inputs[0].links[0].from_socket if bg.inputs[0].links else None; s.now = None; s.tc = s.t.nodes.new("ShaderNodeTexCoord")
    def load(s, name):
        if name in s.pic: return s.pic[name]
        p = file_of(name); n, l = s.t.nodes, s.t.links; im = bpy.data.images.load(p); w, h = im.size; a = np.empty(w * h * im.channels, np.float32); im.pixels.foreach_get(a); L = a.reshape(h, w, im.channels)[..., :3].mean(2); k = max(1, w // 256); B = L[:h // k * k, :w // k * k].reshape(h // k, k, w // k, k).mean((1, 3)); j, i = np.unravel_index(B.argmax(), B.shape); az = -((i + .5) / B.shape[1] - .5) * 2 * PI   # where the brightest spot of the picture is
        m = n.new("ShaderNodeMapping"); m.vector_type = "POINT"; e = n.new("ShaderNodeTexEnvironment"); e.image = im; q = n.new("ShaderNodeVectorMath"); q.operation = "MINIMUM"; q.inputs[1].default_value = (3., 3., 3.); hs = n.new("ShaderNodeHueSaturation"); l.new(s.tc.outputs["Generated"], m.inputs[0]); l.new(m.outputs[0], e.inputs[0]); l.new(e.outputs[0], q.inputs[0]); l.new(q.outputs[0], hs.inputs["Color"]); s.pic[name] = (m, hs, az); return s.pic[name]   # the sun of the picture is capped: our lamp is the sun
    def use(s, name, sundir, tint=(1., 1.)):
        """sundir: the way the sunlight travels; tint: how colourful, how bright"""
        key = (name if file_of(name) else None, tuple(sundir)[:2])
        if key == s.now: return
        s.now = key; l = s.t.links
        if key[0]: m, hs, az = s.load(name); m.inputs["Rotation"].default_value = (0, 0, az - math.atan2(-sundir[1], -sundir[0])); hs.inputs["Saturation"].default_value, hs.inputs["Value"].default_value = tint; l.new(hs.outputs[0], s.bg.inputs[0])
        elif s.old: l.new(s.old, s.bg.inputs[0])
class Stars:
    PLACE = dict(key=(45, 34, 2.7, 1.5), fill=(-45, 10, 2.7, 1.9), rim=(-142, 40, 2.3, 1.1))   # degrees beside the camera, degrees up, metres away, size
    def __init__(s, cast, home=None):
        s.L, s.C, s.side = {}, {}, {}; home = home or bpy.context.scene.collection
        for n, c in cast.items():
            col = s.C[n] = bpy.data.collections.new("only_" + n); [col.objects.link(o) for o in c.objs]; s.L[n] = {}
            for k, (_, _, _, size) in s.PLACE.items():
                d = bpy.data.lights.new(f"{k}_{n}", "AREA"); d.size = size; o = s.L[n][k] = bpy.data.objects.new(d.name, d); home.objects.link(o); o.rotation_mode = "QUATERNION"; o.light_linking.receiver_collection = col; d.specular_factor = dict(key=.55, fill=.15, rim=.6)[k]
                if k == "key": o.light_linking.blocker_collection = col
                else: d.use_shadow = False
    def aim(s, n, c, shot, cam, face, sp, sun, mid=None):
        """cam, face: where the camera stands and the way the face looks in the middle of the shot. mid: where the head is then; without it the side of the light would depend on the picture that is drawn first"""
        P = c.headP; k = c.k
        if (n, shot) not in s.side: v = Vector(cam) - (mid or P); a = math.atan2(v.y, v.x); d = (face - a + PI) % (2 * PI) - PI; u = (math.atan2(-sun[1], -sun[0]) - a + PI) % (2 * PI) - PI; s.side[n, shot] = a, (1 if d > 0 else -1) if abs(d) > .20 else (1 if u > 0 else -1)
        a, sg = s.side[n, shot]; T = P - Vector((0, 0, .30 * k))
        for i, (q, (az, el, D, size)) in enumerate(s.PLACE.items()): o = s.L[n][q]; A, E = a + sg * math.radians(az), math.radians(el); D *= k; o.location = T + Vector((math.cos(A) * math.cos(E), math.sin(A) * math.cos(E), math.sin(E))) * D; o.rotation_quaternion = (T - o.location).to_track_quat("-Z", "Y"); o.data.size = size * k; o.data.energy = sp[3 + 2 * i] * k * k; o.data.color = sp[4 + 2 * i]
