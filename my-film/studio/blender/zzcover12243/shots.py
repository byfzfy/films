"""Cover pictures of auto12243: same people, same poses, same evening, only the camera is new.   node studio/web/cli.mjs look zzcover12243 <key> 0"""
import os; _s = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../auto12243/shots.py")
exec(compile(open(_s, encoding="utf8").read(), _s, "exec"))
import bpy
_r = bpy.context.scene.render
if _r.resolution_percentage == 50: _r.resolution_percentage = 100   # a single picture (look) comes out in full size, 1080x1920
_F = {s["key"]: s for s in SHOTS}; HUD, EVENTS = [], []
HALO = dict(k="halo", t=-1., at=(29.2, 0, 2.5), dz=0, r=4.2, a=.95, col="#ffc02e")
def still(p, a, lens, roll=0.): return dict(move="hold", why="cover", hand=0, fn=lambda c, tr: (Vector(p), Vector(a), lens, roll))
def tries(L, n=119):
    """twelve cameras in one strip"""
    return dict(move="hold", why="cover", hand=0, fn=lambda c, tr: (lambda q: (Vector(q[0]), Vector(q[1]), q[2], 0.))(L[max(0, min(len(L) - 1, round((tr * 30 / n - .04) / .92 * (len(L) - 1))))]))
GW, PW = (-.70, -.08, -1.10), (-.66, -.17, -.50)  # the two wrists: a clear gap between the hands
POSES_C = dict(   # the moment of "reach", but both faces can be seen from the front
    c_lunge=P(hip=(0, 0, .115), lean=1.62, curl=-.5, feet=two(b8_FOOT, (-1.0, -.16, .03)), toe=(1.55, 1.35), hands=two((.40, .15, -.40), (.10, -.35, .05)), nod=-1.18, yaw=.05, brow=.35, lz=-2.6, wide=1.15, el=b8_EL),
    c_go=P(hip=(-.05, 0, .60), lean=.84, curl=.1, nod=-.62, hands=two((.44, .22, .66), (-.30, -.30, .86)), feet=two((.24, .13, 0), (-.38, -.13, 0)), toe=(0, .75), brow=.35, lz=-1.6, wide=1.15),
    c_float=P(hip=(-.02, -.02, .955), side=.10, hands=two((.10, .52, 1.55), (.05, -.30, 1.86)), feet=two((.30, .16, .38), (-.06, -.12, .16)), toe=(.4, .9), nod=-.42, yaw=.0, tilt=.10, brow=1.6, wide=1.4))
A.FREE.update({"c_lunge", "c_float"}); A.LOW.add("c_lunge")
_poses_c = poses
def poses(): _poses_c(); motion.relax(POSES_C); PO.update(POSES_C)
GX = (-.72, -.40)  # where Gold falls
def reaching(at, key, cam, **k):
    """Gold in the air, Purple over the edge, the hands not yet closed (the moment at 20.25 s)"""
    return sh(at, key, "canyon", cam, dict(G=[(0, "c_float", *GX, -172)], P=[(0, "c_lunge", .10, -.02, 180)]), **{**dict(
        z=dict(G=[(0, GW[2] - 1.94)]), cling=dict(P=held("L", PW) + b8_BRACE, G=held("R", GW)), strut=[(0, 14)], strutgone=-.25, eyelight=dict(P=1),
        fingers=[dict(WRAP("P", "L", "G", "R", .02), free=1), dict(WRAP("G", "R", "P", "L", .02), free=1)],
        fx=[FALLBITS(-.55, 26, (-.25, -.5, -.2), spread=.5, size=1.5, dur=9), FALLBITS(-.3, 14, (.0, .3, -.1), spread=.3, size=1.4, dur=9), HALO, DRIFT], focus="G", fstop=9.), **k})
def film(key, at): return dict(_F[key], at=at)   # a scene of the film itself, unchanged, in full size
SHOTS = [
    reaching(0., "rival", still((-2.72, -.62, .52), (0, -.24, -.36), 28)),
    sh(1., "turned", "canyon", still((23.9, -.85, .62), (26.0, -.24, 1.12), 30), dict(P=[(0, "c_go", 26.0, -.42, 184)]), look="canyon", eyelight=dict(P=1.6), fx=[HALO, DRIFT], focus="P", fstop=9.),
    film("open", 2.), film("reach", 5.6), film("tear", 6.05)]
LENGTH = 6.05 + 26 / 30
