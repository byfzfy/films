"""Cover pictures of auto12252: same people, same poses, same evening, only the camera is new.   node studio/web/cli.mjs look zzcover12252 <key> 0"""
import os, importlib; _d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../auto12252")
import stick_beats; _e0 = os.environ["STICK_FILM"]; os.environ["STICK_FILM"] = os.path.abspath(_d); importlib.reload(stick_beats); os.environ["STICK_FILM"] = _e0   # the beats and lines of the film, only for its sums
_s = _d + "/shots.py"; exec(compile(open(_s, encoding="utf8").read(), _s, "exec"))
import bpy
_r = bpy.context.scene.render
if _r.resolution_percentage == 50: _r.resolution_percentage = 100   # a single picture (look) comes out in full size, 1080x1920
HUD, EVENTS, GAP, HEAD, TAIL = [], [], {}, .1, .1
def still(p, a, lens): return dict(move="hold", why="cover", hand=0, fn=lambda c, tr: (Vector(p), Vector(a), lens, 0.))
C1 = (-2.92, 0., 1.30); _f, _q = (-.516, .856), (.856, .516)
def seen(c, depth, side): return (round(c[0] + _f[0] * depth + _q[0] * side, 3), round(c[1] + _f[1] * depth + _q[1] * side, 3))   # so far in front of the camera, so far to the right
POSES_C = dict(
    # Purple: the arm with the band goes across the picture, the head is half turned to us
    c_point=P(hip=(.0, 0, .915), lean=.03, curl=-.3, tw=-.25, hands=[(.66, -.12, 1.21), (-.04, -.22, .81)], feet=AP, yaw=.75, brow=-.5),
    # Gold: both hands at the straps, cannot believe it
    c_stare=P(hip=(-.03, 0, .91), lean=-.05, curl=.2, hands=sym(.13, .13, 1.16), brow=1.6, wide=1.45, feet=AP),
    c_me=P(hip=(-.01, 0, .90), lean=.06, curl=.3, hands=two((.14, .20, 1.10), (.19, -.12, 1.21)), el=[(-.7, .5, -.5), (.6, 1., -.5)], nod=-.02, tilt=.10, brow=1.6, wide=1.45, feet=AP),
    # Red: fists, chest out, furious
    c_mad=P(hip=(.02, 0, .90), lean=.10, curl=-.5, nod=-.05, hands=sym(.03, .29, .86), feet=WIDE_, brow=-1.1, wide=1.05),
    c_what=P(hip=(-.02, 0, .905), lean=.02, curl=-.2, hands=two((.30, .52, 1.30), (.30, -.50, 1.26)), feet=WIDE_, brow=-1.0, wide=1.2))
A.BUSY = getattr(A, "BUSY", set())
_poses_c = poses
def poses(): _poses_c(); motion.relax(POSES_C); PO.update(POSES_C)
PACK = dict(pack=[(-1, ("G", "back"))])
FIST = [dict(who="R", hand=h, on=None, k=1.) for h in "LR"]
POINT = [dict(who="P", hand="L", on=None, k=[0., 1., 1., 1.])]
SHOTS = [
    sh(0., "picked", "court", still(C1, (C1[0] + _f[0] * 3, C1[1] + _f[1] * 3, 1.18), 28),
       dict(P=[(-1, "c_point", *seen(C1, 2.55, .60), 212)], G=[(-1, "c_stare", *seen(C1, 3.2, -.76), -60)], R=[(-1, "c_mad", *seen(C1, 3.5, .10), -62)]),
       hold=PACK, eyes=dict(P=[(-1, (*seen(C1, 1.5, -1.0), 1.4))], G=[(-1, (*seen(C1, 1.0, .55), 1.5))], R=[(-1, (*seen(C1, 2.0, .7), 1.6))]), fingers=POINT, focus="G", fstop=16., fx=[MIST]),
    sh(1., "nobody", "court", still((0., -1.62, 1.06), (.06, 0., 1.22), 24),
       dict(G=[(-1, "g_shock", *G_O, -90)], R=[(-1, "b1_swat", .74, .22, 208)], P=[(-1, "p_still", -1.10, 3.3, 100)]),
       ball=[(-1, (-.16, -.72, .86))], fingers=F("G", on=None, k=.15) + F("R", "L", on=None, k=.08), eyes=dict(G=[(-1, (.0, -1.4, 1.1))], R=[(-1, "G")]), focus="G", fstop=16., fx=[MIST]),
    sh(2., "me", "court", still((-4.80, 1.45, 1.42), (-5.74, 3.40, 1.40), 38),
       dict(G=[(-1, "c_me", *GATE, -58)], P=[(-1, "c_point", -4.37, 2.74, 200)]),
       hold=PACK, eyes=dict(G=[(-1, (-4.55, 1.70, 1.42))]), fingers=POINT + [dict(who="G", hand="R", on=None, k=[.2, 1., 1., 1.])], focus="G", fstop=11., fx=[MIST]),
    sh(3., "notyou", "court", still((1.86, -1.05, 1.40), (1.76, 1.6, 1.34), 28),
       dict(R=[(-1, "c_mad", 2.27, 1.20, -100)], P=[(-1, "c_point", 1.80, 2.05, 206)]),
       eyes=dict(R=[(-1, "camera")], P=[(-1, (.6, .2, 1.4))]), fingers=POINT, row=1, focus="R", fstop=11., fx=[MIST]),
    sh(4., "last", "final", still((1.50, -1.45, 1.20), (.12, -.05, 1.20), 32),
       dict(G=[(-1, "b8_calm", *GC)], R=[(-1, "b9_wide", -.74, 1.95, -62)]),
       ball=[(-1, ("G", "both"))], fingers=F("G"), eyes=dict(G=[(-1, "camera")], R=[(-1, "G")]), eyelight=dict(G=.75), glow=[dict(at=("G", "chest"), k=.25)],
       fx=[dict(k="wave", at=(.1, -.1, 0), t=-.25, r=5.), dict(k="embers2", at=(.10, .35, .5), t=-.45, n=60, v=2.6), dict(k="bolts", b=(.1, .1, .06), t=-.2, dur=.55, n=5, r=1.5, out=1, col="#ffd45a"), MIST], focus="G", fstop=11.)]
LENGTH = 5.0
