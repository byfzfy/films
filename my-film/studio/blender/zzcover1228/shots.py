"""Cover pictures of auto1228: same people, same ice, same light, only camera and poses are new.   node studio/web/cli.mjs look zzcover1228 <key> 0"""
import os, importlib; _d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../auto1228")
import stick_beats; _e0 = os.environ["STICK_FILM"]; os.environ["STICK_FILM"] = os.path.abspath(_d); importlib.reload(stick_beats); os.environ["STICK_FILM"] = _e0   # the beats and lines of the film, only for its sums
_s = _d + "/shots.py"; exec(compile(open(_s, encoding="utf8").read().replace("import stick_body; stick_body.on(globals())", ""), _s, "exec"))
import bpy
_r = bpy.context.scene.render
if _r.resolution_percentage == 50: _r.resolution_percentage = 100   # a single picture (look) comes out in full size
HUD, EVENTS, GAP, HEAD, TAIL, WANT = [], [], {}, .1, .1, {}
def still(p, a, lens): return hold(p, a, lens, "a picture for the cover only")
C_ = dict(
    c_slide=P(hip=on(0, .17), lean=1.36, curl=-.5, feet=two(on(-.80, .10, .18), on(-.66, .34, -.22)), toe=(1.3, 1.3), hands=two(on(1.02, .10, .42), on(.94, .42, -.44)), nod=-.35, yaw=.2),
    c_laugh=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.24, .16, .74), (.62, -.16, 1.16)), lean=-.22, nod=-.22, curl=-.2),
    c_point=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.24, .16, .74), (.60, -.10, 1.30)), lean=.16, nod=-.10),
    c_down=P(hip=(0, 0, .15), lean=1.30, curl=-.4, feet=sym(-.80, .13, .05), toe=(1.4, 1.4), hands=two((.62, .32, .08), (.58, -.34, .08)), nod=.35),
    c_hang=P(hip=on(-.02, .24), lean=1.36, feet=two(on(-.80, .07, .13), on(-.42, .46, -.24)), toe=(1.2, 1.4), hands=two(on(.62, .05, .26), on(1.16, .05, -.10)), nod=-.55, tw=-.15))
A.POSES.update(C_); A.FREE |= {"c_hang"}; A.AIRY |= {"c_slide"}; A.LOW |= {"c_down"}
_p = poses
def poses(): _p(); PO.update(C_)
def seat(x, y, r=12): return dict(seat=[(0, (x, y, 0, r))])
SHOTS = [
    dict(at=0., key="slide", set="ice0", look="iceblue", cam=still((-1.95, -4.5, 1.0), (.12, .05, 1.98), 27), act=dict(Y=[(-1, "c_slide", .98, -.25, 0)], M=[(-1, "c_laugh", -1.35, -.35, 0)]), hold=seat(-1.38, -.35), size=SZ, eyes=dict(M=[(-1, "Y")]),
         fx=[AIRS, dict(k="shards", t=-.22, at=(.75, -.1, .95), n=14, k_=1.2, col=ICE, v=(-1.8, -.9, 1.8)), dict(k="dust", t=-.2, at=(.35, -.1, .45), n=10, col="#ffffff")]),
    dict(at=1., key="quit", set="ice5", look="iceblue", cam=still((.30, -2.75, .60), (-.80, .25, 1.02), 34), act=dict(Y=[(-1, "c_down", LX + .08, 0, 0)], M=[(-1, "c_point", -1.62, .72, -8)]), hold=seat(-1.65, .72), size=SZ, eyes=dict(M=[(-1, "Y")]), fx=[AIRS]),
    dict(at=2., key="reach", set="ice5", look="iceblue", cam=still((.95, -3.0, 2.55), (2.72, .1, 3.45), 34), act=dict(Y=[(-1, "c_hang", 2.55, 0, 0)]), hold=dict(chunk=[(0, (1.62, -.55, -.12, 35))]), size=dict(chunk=.38), eyes=dict(Y=[(-1, (3.6, .6, 4.7))]),
         fx=[AIRS, dict(k="shards", t=-.18, at=(1.95, -.25, 1.98), n=9, k_=1.1, col=ICE, v=(-1.2, -.8, 1.0))]),
    dict(at=3., key="count", set="ice0", look="iceblue", cam=still((-2.0, -3.3, 1.0), (-.10, .35, 1.72), 25), act=dict(M=[(-1, "c_point", -1.40, -.30, 4)], Y=[(-1, "c_slide", 1.02, .10, 0)]), hold=seat(-1.43, -.30), size=SZ, eyes=dict(M=[(-1, "Y")]),
         fx=[AIRS, dict(k="shards", t=-.2, at=(1.1, -.1, 1.3), n=12, k_=1.1, col=ICE, v=(-1.6, -.8, 1.6))]),
    dict(at=4., key="touch", set="ice5", look="iceblue", cam=still((-1.15, -2.55, .95), (-.02, .05, 1.06), 34), act=dict(Y=[(-1, "touch", -.40, 0, 0)]), size=SZ, eyes=dict(Y=[(-1, (.60, 0, .60))]), fx=[AIRS]),
]
LENGTH = 5.0
import stick_body; stick_body.on(globals())
