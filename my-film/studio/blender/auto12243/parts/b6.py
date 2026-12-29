"""Part b6: the scenes pass, eyes, tear. Everything in ../shots.py can be used here as it is. New names begin with b6_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
from mathutils import Vector
import motion
def b6_with(who, why, keys, hand=.2):
    """goes along with a runner exactly (no lag), and swings around him on the way: keys = [(progress, camera, target, lens)], both counted from his place on the ground"""
    path = travel(keys, why, hand=hand)
    def fn(c, tr):
        x, y, *_ = c["where"](who, tr); o = Vector((x, y, 0)); p, a, lens, roll = path["fn"](c, tr); return p + o, a + o, lens, roll
    return dict(path, move="track", fn=fn)
b6_OH, b6_H = dict(A.mirror(_OH), hip=(-.02, .02, .915)), (0, 0, .885)   # new poses are lifted by .04 when they are loaded, so they are written .04 lower here
POSES = dict(
    # Purple: the head stays low and still, the eyes are wide open, just under the headband
    b6_focus=P(hip=b6_H, nod=.10, brow=-.1, wide=1.23, lz=-1.6),
    # Gold on the strut. The left hand is always the one that holds
    b6_hang=Q(b6_OH, side=-.10, hands=two((.03, .16, 1.97), (.26, -.34, 1.02)), feet=two((-.12, .09, .06), (.16, -.10, .12)), toe=(.7, .4), nod=-.50, yaw=.10, tilt=-.10, **FEAR),
    b6_kick=Q(b6_OH, side=-.28, hands=two((.03, .16, 1.97), (.32, -.44, 1.20)), feet=two((.24, .10, .20), (-.22, -.10, .10)), toe=(.3, .9), nod=-.28, yaw=.62, tilt=-.10, **FEAR),   # he hears the bolt and looks along the strut
    b6_yank=Q(b6_OH, lean=-.06, side=-.42, hands=two((.03, .16, 1.97), (.30, -.56, 1.50)), feet=two((.34, .14, .36), (.12, -.16, .46)), toe=(.3, .5), nod=-.05, yaw=.1, tilt=-.16, brow=1.3, wide=1.35),
    b6_swing=Q(b6_OH, lean=-.10, side=-.18, hands=two((.03, .16, 1.97), (.34, -.40, 1.42)), feet=two((-.26, .10, .10), (-.12, -.12, .05)), toe=(1., .9), nod=-.40, yaw=.05, tilt=-.14, **FEAR),
    b6_up=Q(b6_OH, side=-.22, hands=two((.03, .16, 1.92), (.17, -.38, 1.96)), feet=two((-.16, .09, .22), (.16, -.10, .10)), toe=(.8, .4), nod=-.62, yaw=-.10, tilt=-.12, el=[(.1, .9, -.6), (-.1, .6, -.7)], **FEAR))
# the two who only see the line, shoulder against shoulder. One clip for each, so that the running feet stay in one way. Clip second 1 = start of the scene
b6_RED = [(0, P(brow=-.7, wide=.9), "s"), (1.02, P(hip=(0, -.05, .925), side=-.07, yaw=.25, brow=-.8, wide=.85), "s"), (1.24, P(hip=(0, .10, .925), side=.26, tilt=-.10, yaw=.40, brow=-1., wide=.8), "s"), (1.42, P(hip=(0, .05, .925), side=.12, yaw=.2, brow=-.9, wide=.85), "s"), (1.66, P(hip=(0, -.09, .925), side=-.20, tilt=.10, yaw=.35, brow=.2, wide=1.1), "s"), (2.05, P(yaw=.3, brow=.4, wide=1.2), "s"), (2.60, P(lean=.10, brow=-.9, wide=.85), "s")]
b6_BLUE = [(0, P(brow=-.2, wide=1.), "s"), (1.10, P(brow=-.2, wide=1.), "s"), (1.30, P(hip=(0, .10, .925), side=.24, tilt=.16, yaw=-.4, brow=.7, wide=1.25), "s"), (1.44, P(hip=(0, .06, .925), side=.10, yaw=-.4, brow=-.5, wide=1.), "s"), (1.62, P(hip=(0, -.09, .925), side=-.20, tilt=-.08, yaw=-.2, brow=-.8, wide=.9), "s"), (1.90, P(tw=.20, yaw=.5, brow=.7, wide=1.3), "s"), (2.8, P(tw=.30, yaw=.8, brow=1.1, wide=1.35), "s")]
b6_clips = A.CLIPS.update(b6_red=("once", 2.60, b6_RED), b6_blue=("once", 2.8, b6_BLUE))
b6_free = A.FREE.update({"b6_hang", "b6_kick", "b6_yank", "b6_swing", "b6_up"})
# the strut creaks, tears on the beat (18.90 s), whips too low, springs back and stays at 14 degrees
b6_TEAR = [(0, 6), (.09, 7.4), (.19, 6.4), (.29, 8.6), (.42, 7.6), (.54, 17.), (.66, 12.6), (.77, 14.7), (.88, 14)]
def b6_deg(t): return at_(b6_TEAR, t)
def b6_z(t, h): return (t, under(strutw(b6_deg(t)), "L", h=h)[2])
b6_Z = [b6_z(t, h) for t, h in ((0, 1.97), (.09, 1.97), (.19, 1.97), (.29, 1.97), (.42, 1.97), (.48, 1.94), (.54, 1.97), (.60, 1.985), (.66, 1.975), (.77, 1.95), (.88, 1.92))]
b6_GX = under(strutw(6), "L")
SHOTS = [
    sh(16.2, "pass", "canyon", b6_with("P", "the others run to the prize and he runs to a person", [(0, (3.0, -1.03, 1.70), (-1.1, -.35, 1.05), 25), (.264, (2.17, -1.50, 1.60), (-.95, -.35, 1.05), 25), (.337, (1.80, -2.08, 1.52), (-.75, -.30, 1.05), 25), (.393, (1.20, -2.68, 1.45), (-.50, -.25, 1.05), 25), (.505, (-.10, -3.20, 1.38), (0, -.2, 1.05), 25), (.684, (-2.10, -2.08, 1.38), (.70, -.25, 1.05), 25), (.763, (-2.50, -1.63, 1.40), (.85, -.25, 1.05), 25), (.897, (-2.80, -1.28, 1.40), (.95, -.25, 1.05), 25), (1, (-2.90, -1.18, 1.40), (1.0, -.25, 1.05), 25)]),   # the path stays inside the arches (x 18.5, 6.6) and outside the cables (x 16.6, 8.4)
       dict(P=[(-1, "b6_focus", 24.36, .58, 180), (-.95, "b6_focus", 4.23, .58, 180, 3.5)],
            B=[(-1, "b6_blue", 9.175, -.05, 0), (-.95, "b6_blue", 18.35, -.05, 0, 3.717)],
            R=[(-1, "b6_red", 8.80, -.54, 0), (-.95, "b6_red", 18.67, -.54, 0, 3.85)]), own_clips=[b6_RED, b6_BLUE],
       gait=dict(P="sprint", B="run", R="run"), eyelight=dict(P=1.4), eyes=dict(B=[(.42, "P")], R=[(.55, "P"), (1.35, (40, -.5, 1.5))]), strut=[(0, 6)], fx=[dict(k="trail", who="P", t=-1), DRIFT], focus="P", fstop=5.6, blur=.7),
    sh(18.0, "eyes", "canyon", b6_with("P", "nothing but Gold exists for him now", [(0, (-2.10, -.70, 1.52), (-.325, .025, 1.52), 52), (1, (-1.36, -.44, 1.54), (-.36, .035, 1.56), 54)], hand=.3),
       dict(P=[(-1, "b6_focus", 13.9, 0, 180), (-.95, "b6_focus", 1.0, 0, 180, 2.0)]), gait=dict(P="sprint"), eyelight=dict(P=[(0, 1.2), (.35, 2.4)]), strut=[(0, 6)], fx=[dict(k="trail", who="P", t=-1), DRIFT], focus="P", fstop=2.4, blur=.4),
    sh(18.45, "tear", "canyon", travel([(0, (-1.80, -1.50, -1.05), (-.36, -.52, -1.22), 36), (.46, (-1.72, -1.42, -1.03), (-.36, -.52, -1.20), 36), (.70, (-2.75, -2.05, -1.10), (-.10, -.50, -1.50), 30), (1, (-2.85, -2.12, -1.05), (-.10, -.50, -1.48), 30)], "the last thing that carries him breaks and we drop with him", hand=.4),
       dict(G=[(0, "b6_hang", *b6_GX[:2], GA), (.04, "b6_kick", *b6_GX[:2], GA, .36), (.45, "b6_yank", *b6_GX[:2], GA, .11), (.56, "b6_swing", *b6_GX[:2], GA, .11), (.64, "b6_up", *b6_GX[:2], GA, .16)]),
       z=dict(G=b6_Z), cling=dict(G=held("L", [(t, strutw(b6_deg(t + .03))) for t in (i * .03 for i in range(31))], step=.034)), strut=b6_TEAR,
       fingers=ONSTRUT, hit=[.45, .54], fx=[dict(k="sparks", t=.45, at=(1.25, -.62, -.97), n=30, size=1.3), dict(k="dust", t=.45, at=(1.20, -.62, -1.02), n=9, size=.7), FALLBITS(.45, 16, (.7, -.6, -1.0)), DRIFT], focus="G", fstop=4.),
]
