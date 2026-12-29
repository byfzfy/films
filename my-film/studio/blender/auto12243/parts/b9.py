"""Part b9: the scenes pull, up. Everything in ../shots.py can be used here as it is. New names begin with b9_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b9_free = A.FREE.update({"b9_over", "b9_flat", "b9_flat2", "b9_kneel", "b9_grip", "b9_tense", "b9_kick", "b9_rest", "b9_edge", "b9_climb", "b9_knee", "b9_swing"})   # feet follow the body, nobody walks here
b9_low = A.LOW.update({"b9_over", "b9_flat", "b9_flat2", "b9_kneel", "b9_knee", "b9_swing", "b9_all", "b9_spent", "b9_haul", "b9_throw", "b9_sat", "b9_breath"})
b9_ELG = [(.5, 1., .1), (-.2, .9, -.4)]      # Gold: the free elbow stays in front and outside, never before his face
b9_ELP = [(-.1, 1., .2), (.4, .9, .5)]       # Purple: the pulling elbow goes out to the camera, the bracing one up and out
def b9_hang(left, fl, fr, **k): return Q(_OH, **{**dict(hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.6, .7), side=-.02, tilt=.04, nod=-.42, brow=.7, wide=1.15, el=b9_ELG), **k})
def b9_lie(**k): return P(**{**dict(hip=(0, 0, .13), lean=1.54, feet=sym(-.88, .12, .08), toe=(2.4, 2.4), hands=two((.68, .15, -.30), (.32, -.30, .02)), nod=-.70, yaw=.30, brow=-.8, wide=.85, el=b9_ELP), **k})
POSES = dict(
    # Gold on Purple's hand
    b9_grip=b9_hang((.12, .30, 1.88), (.02, .10, .10), (-.12, -.10, .10), nod=-.42, brow=.6, wide=1.1),
    b9_tense=b9_hang((.14, .34, 1.74), (.20, .10, .34), (.02, -.10, .28), nod=-.52, curl=.3, brow=1.0, wide=1.25),
    b9_kick=b9_hang((.18, .36, 1.84), (-.30, .10, .24), (.26, -.10, .20), nod=-.46, side=.05, brow=.3, wide=.8),
    b9_rest=b9_hang((.26, .34, 1.66), (.14, .10, .30), (-.14, -.10, .18), nod=-.36, side=.06, tilt=-.06, curl=.3, brow=.9, wide=1.2),
    b9_edge=b9_hang((.33, .06, 1.68), (.04, .12, .20), (-.28, -.10, .30), nod=-.34, lean=.10, tilt=-.05, side=.05, brow=.1, wide=.95, el=[(-.2, .9, -.5), (-.1, .9, -.5)]),
    # Purple above him
    b9_over=b9_lie(hip=(.04, 0, .02), lean=2.85, curl=-.3, feet=two((-.80, .12, .12), (-.74, -.12, .10)), toe=(1.4, 1.4), nod=-.95, yaw=.25, brow=-.6, wide=1.1),
    b9_flat=b9_lie(),
    b9_flat2=b9_lie(lean=1.66, hip=(.03, 0, .13), nod=-.60, brow=-.3, wide=.6, curl=.3),
    b9_kneel=b9_lie(hip=(-.10, 0, .49), lean=1.25, curl=.2, feet=sym(-.55, .12, .07), toe=(2.5, 2.5), nod=-.25, yaw=.35, brow=-1., wide=.7),
    # Gold over the edge
    b9_climb=P(hip=(0, 0, .925), lean=.38, hands=two((.44, .20, 1.18), (.62, -.15, 1.50)), feet=two((-.08, .10, .06), (-.02, -.10, .18)), toe=(.7, .6), nod=-.25, yaw=-.15, brow=.1, wide=.9, el=[(-.6, .7, .4), (-.4, .7, -.6)]),
    b9_knee=P(hip=(0, 0, .42), lean=.75, hands=two((.22, .20, .12), (.44, -.15, .50)), feet=two((-.12, .12, -.56), (-.30, -.11, 0)), toe=(.8, 1.2), nod=-.30, yaw=-.25, brow=-.2, wide=.75, el=[(-.6, .7, .4), (-.4, .7, -.6)]),
    b9_swing=P(hip=(-.02, 0, .44), lean=.88, hands=two((.30, .20, .20), (.46, -.15, .46)), feet=two((-.62, .12, .10), (-.42, -.11, .02)), toe=(1.3, 1.2), nod=-.30, yaw=-.30, brow=.2, el=[(-.6, .7, .4), (-.4, .7, -.6)]),
    b9_all=P(hip=(-.14, 0, .41), lean=1.05, curl=.6, hands=two((.42, .20, .11), (.44, -.18, .11)), feet=sym(-.50, .11, .03), toe=(1.2, 1.2), nod=-.42, yaw=-.60, brow=1.3, wide=.8, el=[(-.6, .7, .2)] * 2),
    b9_spent=P(hip=(-.17, 0, .40), lean=1.0, curl=1.1, hands=two((.42, .20, .11), (.44, -.18, .11)), feet=sym(-.50, .11, .03), toe=(1.2, 1.2), nod=-.40, yaw=-.80, brow=1.5, wide=.8, el=[(-.6, .7, .2)] * 2),
    # Purple throws himself back
    b9_haul=P(hip=(-.02, 0, .50), lean=.62, hands=two((.50, .15, .40), (.30, -.18, .52)), feet=two((-.42, .11, .03), (.30, -.13, 0)), toe=(.9, 0), nod=.10, brow=-.9, wide=.75),
    b9_throw=P(hip=(-.20, 0, .42), lean=-.42, curl=.3, hands=two((.40, .15, .60), (.04, -.46, .62)), feet=two((.20, .17, 0), (.34, -.18, 0)), nod=.20, brow=-1., wide=.6),
    b9_sat=P(hip=(-.06, 0, .14), lean=-.40, curl=.5, hands=two((.34, .15, .50), (-.34, -.30, .13)), feet=two((.38, .30, 0), (.32, -.30, 0)), nod=.20, brow=-.5, wide=.9),
    b9_breath=P(hip=(-.06, 0, .14), lean=-.26, curl=.9, hands=two((.22, .24, .48), (-.34, -.30, .13)), feet=two((.38, .30, 0), (.32, -.30, 0)), nod=.16, brow=.1, wide=.8))
# ---- pull: a wrist path with two heaves. The effort starts just before the beat (.45 and 1.35), the most speed comes just after it; between them he slips back a little
b9_E = (-.18, -.36, .02)
b9_W = [(0, add(W1, (0, 0, -.03))), (.41, add(W1, (0, 0, -.05))), (.90, (-.43, -.32, -.55)), (1.02, (-.43, -.32, -.555)), (1.24, (-.43, -.32, -.585)), (1.74, b9_E)]
b9_Z = [(0, -3.17), (.41, -3.19), (.90, -2.56), (1.02, -2.565), (1.24, -2.57),(1.79, -1.68)]
b9_GE = (-.40, -.06)                         # Gold at the edge, turned to the plate
b9_PH = held("R", [(0, (-.07, .15, 0.)), (1.24, (-.07, .15, 0.)), (1.44, (.10, .16, .11))])       # Purple braces against the edge
# ---- up
b9_U = [(0, (.08, .01, .40)), (.05, (.08, .01, .40)), (.34, (.84, -.03, .56)), (.50, (1.02, -.08, .47)), (.62, (1.02, -.08, .43))]
SHOTS = [
    sh(22.5, "pull", "canyon", travel([(0, (-2.45, -2.35, -1.15), (-.22, -.24, -1.0), 30), (.21, (-2.45, -2.35, -1.15), (-.22, -.24, -1.0), 30), (.53, (-2.35, -2.25, -.80), (-.20, -.22, -.68), 30), (.68, (-2.35, -2.25, -.80), (-.20, -.22, -.68), 30), (1, (-2.2, -2.1, -.12), (-.10, -.20, -.22), 30)], "we rise with every pull, it costs all he has", hand=.3),
       dict(G=[(0, "b9_grip", *G1[:2], GA), (.08, "b9_tense", *G1[:2], GA, .30), (.44, "b9_kick", *G1[:2], GA, .40), (.90, "b9_rest", -.42, -.12, -115, .33), (1.23, "b9_edge", *b9_GE, 0, .46)],
            P=[(0, "b9_over", *POVER), (.38, "b9_flat", .20, -.17, 180, .50), (.94, "b9_flat2", .20, -.17, 180, .24), (1.22, "b9_kneel", .50, -.17, 180, .50)]),
       z=dict(G=b9_Z), cling=dict(P=held("L", b9_W, off=TOPOFF) + b9_PH, G=held("R", b9_W) + held("L", (-.07, 0., .02), 1.66)), strut=[(0, 14)], strutgone=-9, fingers=LOCK("P"), hit=[.45, 1.35], hitk=.35,
       fx=[FALLBITS(.48, 7, (0, -.2, -.05), size=.7), FALLBITS(1.38, 9, (0, -.1, -.05), size=.7), dict(k="sweat", who="P", t=.4, dur=1.4), DRIFT], focus="G", fstop=4.),
    sh(24.3, "up", "canyon", push((-1.20, -3.05, .70), (.30, .15, .30), 32, "one knee on the metal and he is back", to=((-.62, -3.05, .80), (.88, .15, .42), 32), t=(.05, .80)),
       dict(G=[(0, "b9_climb", -.34, .16, 0), (.01, "b9_knee", -.10, .16, 0, .24), (.25, "b9_swing", .12, .16, 0, .11), (.36, "b9_all", .42, .16, 0, .16), (.62, "b9_spent", .42, .16, 0, .26)],
            P=[(0, "b9_haul", .92, .16, 180), (.03, "b9_throw", 1.16, .16, 180, .29), (.32, "b9_sat", 1.46, .16, 180, .18), (.62, "b9_breath", 1.46, .16, 180, .26)]),
       z=dict(G=[(0, -1.12), (.24, 0)]), cling=dict(P=held("L", b9_U, off=(.09, 0, .05), t1=.62), G=held("R", b9_U, t1=.60) + held("L", (.10, .36, .11), -1, .32)), strut=[(0, 14)], strutgone=-9,
       fingers=LOCK("P", [(0, 1), (.58, 1), (.70, .2)], [(0, 1), (.58, 1), (.70, .2)]), hit=[.45], hitk=.5,
       fx=[FALLBITS(.22, 8, (-.02, .05, -.05), size=.7), dict(k="dust", t=.22, at=(.10, .05, 0), n=4, size=.4, col="#a86a5c"), dict(k="dust", t=.46, at=(1.50, .10, 0), n=8, size=.6, col="#a86a5c"), DRIFT], focus="G", fstop=5.),
]
