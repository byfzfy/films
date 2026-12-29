"""Cover pictures of auto1225: same two brothers, same tower, same rule (the water stands two steps under your feet), own camera.   node studio/web/cli.mjs look zzcover1225 <key> <tick>"""
import os; _s = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../auto1225/shots.py")
exec(compile(open(_s, encoding="utf8").read(), _s, "exec"))
import bpy
_r = bpy.context.scene.render
if _r.resolution_percentage == 50: _r.resolution_percentage = 100   # a single picture (look) comes out in full size, 1080x1920
GAP, HEAD, TAIL, EVENTS = {}, .1, .1, []
_p0 = poses
def poses():
    _p0()
    PO.update(
        c_back=P(hip=(.0, 0, .93), lean=.06, yaw=-.75, nod=.16, lx=-.9, lz=-.7, hands=[(.24, .52, 1.10), (.06, -.60, 1.04)], feet=[(-.06, .15, 0), (.10, -.15, 0)]),
        # his left arm (our right) comes out of the water through the wide gap and goes up to you
        c_help=P(hip=(.02, 0, 1.02), lean=.0, hands=[(.62, .42, 1.70), (.32, -.12, 1.20)], nod=-.20, open=1., toe=(.5, .5)),
        c_calls=P(hip=(.02, 0, .95), lean=.04, nod=.24, hands=[(.34, .52, 1.10), (.30, -.52, 1.06)]),
        c_bell=P(hip=(.05, 0, .97), lean=.02, yaw=-.85, nod=.16, lx=-.9, lz=-.7, hands=[(.30, .56, 1.62), (.02, -.44, .92)], feet=[(-.10, .15, 0), (.10, -.15, 0)]),
        c_hang=dict(PO["b8_low"], hands=[(.10, .56, .98), (.06, -.44, .94)]))
def c(at, key, cam, act, n, **k): return sh(at, key, cam, act, W(sea(n), *k.pop("more", [])), wet=k.pop("wet", sea(n) - .07 * (n == 3)), fstop=k.pop("fstop", 16), cheat=False, **k)
one = "one look, a cover"
def you(pose, n, a, dx=0.): return [(0, pose, X(n) + dx, YY, a)]
def him(pose, a=-60, x=BX): return [(0, pose, x, BY, a)]      # x: his face stands between two bars, seen from this camera
BOTH = dict(You="shocked", Bro="shocked"); AT = dict(Bro=[(0, "You")])
W0 = W
def W(level, *more): return W0(level - (.07 if abs(level - sea(3)) < 1e-6 else 0), *more)      # at the shoulders: the lowest place of the waves in the film
SHOTS = [
    c(0., "step", hold((6.15, -3.75, 3.15), (2.30, -.62, 2.02), 41, one), dict(You=you("c_back", 3, -40), Bro=him("c_help", -78, .20)), 3, face=BOTH, eyes=AT, focus="You", parts=dict(bell=3.6)),   # the bell is swung out of the picture: only its rim would stick in
    c(1., "down", still_((.10, .0, 1.20), 22, 2.7, 50, one, up=.36), dict(Bro=him("c_help", -72)), 3, face=dict(Bro="shocked"), eyes=dict(Bro=[(0, (1.2, -2.6, 2.4))]), focus="Bro"),
    c(2., "bell", hold((5.3, -3.5, 4.2), (3.02, -1.0, 2.80), 26, one), dict(You=you("c_bell", 3, -30), Bro=him("c_help", -78, .10)), 3, face=BOTH, eyes=AT, focus="You"),
    c(3., "wrong", hold((.35, -4.2, 1.75), (2.95, -.6, 2.32), 36, one), dict(You=you("c_hang", 2, -165)), 2, wet=sea(3), face=dict(You="scared"), focus="You"),
    c(4., "gate", hold((-2.2, -4.2, 1.42), (1.20, -.62, 1.78), 30, one), dict(You=you("c_calls", 3, -160, -.10), Bro=him("c_help", -100, .14)), 3, face=BOTH, eyes=dict(Bro=[(0, (-1.2, -3.0, 2.0))]), focus="Bro")]
LENGTH = 5.0
