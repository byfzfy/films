"""Cover pictures of friend: same two, same umbrella, same street, own camera.   node studio/web/cli.mjs look zzcoverfriend <key> <tick>"""
import os; _d = os.path.dirname(os.path.abspath(__file__)); _s = os.path.join(_d, "../friend/shots.py")
_e0 = os.environ["STICK_FILM"]; os.environ["STICK_FILM"] = os.path.abspath(os.path.join(_d, "../friend")); import stick_beats; os.environ["STICK_FILM"] = _e0   # the beats of friend, its scenes are counted in them
exec(compile(open(_s, encoding="utf8").read(), _s, "exec"))
import bpy
_r = bpy.context.scene.render
if _r.resolution_percentage == 50: _r.resolution_percentage = 100   # a single picture (look) comes out in full size, 1080x1920
_F = {s["key"]: s for s in SHOTS}; GAP, HEAD, HUD, EVENTS = {}, .1, [], []
def film(key, at, **k): return dict(_F[key], at=at, **k)   # a scene of the film itself, in full size
def still(p, a, lens): return along("one look: he pays, the other one laughs", p, a, lens, hand=0.)
SHOTS = [
    # both from the front: he is half grey and wet, the other one laughs in the dry
    sh(0., "half", "eve2", still((.13, -3.05, 1.02), (.13, 0., 1.17), 38), dict(P=b1_way("b1_after", PX - .04, 15., b1_SLOW), M=b1_way("b1_laugh", MX + .02, 15.05, b1_QUICK)),
       um=umP([(0, .36, -.15, 1.27, .36, .03)]), wash=dict(P=1.1), run=dict(P=1.), street=dict(blue=1., gut=1., pud=1., wide=1.5, front="P"), rain=dict(n=900, slant=.16), eyes=dict(P=[(0, (PX, -9., 1.5))])),
    film("grey", 1.8), film("gust", 3.6), film("flood", 5.4), film("laugh", 7.2)]
LENGTH = 9.0
stick_body.on(globals(), check=False)
