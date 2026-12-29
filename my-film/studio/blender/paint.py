"""Painted 3D world for flat2d people: real light and soft shadows, brushy colour variation, thin ink edges.
Call apply() before building any set: storykit's tn() then gives painted materials and slabs get thinner lines."""
import bpy, storykit, toonrig
import lib as L
from toonrig import lin
LINE = .45
def paint(h, d=.55, rough=.85, amount=.07):
    key = ("paint", h)
    if key not in storykit._T:
        m, n, l = L._mat("pt" + h); b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = rough
        if "Specular IOR Level" in b.inputs: b.inputs["Specular IOR Level"].default_value = .12
        g = n.new("ShaderNodeNewGeometry"); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (.5, .5, 1.5); t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.5; t.inputs["Detail"].default_value = 5; t.inputs["Roughness"].default_value = .62
        r = n.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = "CONSTANT"; c = lin(h); e = r.color_ramp.elements; e[0].position = 0; e[0].color = (*[x * (1 - amount * 1.5) for x in c], 1); e[1].position = .44; e[1].color = (*c, 1); q = r.color_ramp.elements.new(.6); q.color = (*[min(1, x * (1 + amount) + .008) for x in c], 1)
        l.new(g.outputs["Position"], mp.inputs[0]); l.new(mp.outputs[0], t.inputs["Vector"]); l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs["Base Color"]); storykit._T[key] = m
    return storykit._T[key]
_slab, _obj = toonrig.slab, toonrig.obj
def apply(line=LINE):
    storykit.tn = paint
    def slab(name, size, mat, hull=.03): return _slab(name, size, mat, hull * line)
    def obj(name, bm, mat, hull=.03, smooth=True): return _obj(name, bm, mat, hull * line, smooth)
    for m in (toonrig, storykit): m.slab = slab; m.obj = obj
