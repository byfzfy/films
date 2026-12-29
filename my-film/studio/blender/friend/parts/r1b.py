"""Part r1b: the scenes stream, heavy, hide. Everything in ../shots.py can be used here as it is. New names begin with r1b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# stream: he tells with the outer arm, the inner hand stays low before his own chest, away from the fist with the umbrella
def r1b_two(l, r): return dict(hands=two(l, r), el=[A.elbow(l), (-.45, .10, -.95)])
r1b_up = A.P(hip=(0, 0, .930), lean=-.10, curl=-.4, nod=-.18, **r1b_two((.22, .36, 1.62), (.30, -.05, 1.06)))
r1b_big = A.P(lean=-.04, curl=-.3, tilt=-.06, side=-.03, **r1b_two((.26, .46, 1.24), (.32, -.04, 1.00)))
r1b_and = A.P(hip=(-.02, 0, .895), lean=.15, curl=.35, **r1b_two((.48, .22, 1.10), (.36, -.03, 1.02)))
def r1b_f_tell(t):
    b = abs(math.sin(math.pi * (t - .25) / .45)); return b3_plus(b3_keys([(0, r1b_and, "s"), (.40, r1b_up, "b"), (.62, r1b_up, "l"), (.95, r1b_big, "s"), (1.08, r1b_big, "l"), (1.38, r1b_and, "i"), (1.50, r1b_and, "l"), (1.85, r1b_up, "s")], t), L=(0, 0, .03 * b), R=(0, 0, .02 * b), curl=-.15 * b)
# heavy: the raised hand is a little in front of him, so that the forearm comes forwards
r1b_EL = [(-.35, .55, -.90), (-.7, .7, -.3)]
r1b_tale = A.P(lean=-.04, curl=-.25, nod=-.08, hands=two((.24, .52, 1.40), b3_H), el=r1b_EL)
r1b_tale2 = A.P(lean=.06, curl=.1, nod=.04, hands=two((.30, .50, 1.20), b3_H), el=r1b_EL)
r1b_stop = A.P(hip=(-.02, 0, .905), lean=.03, curl=.15, nod=.12, hands=two((.27, .50, 1.27), b3_H), el=r1b_EL)
r1b_ask = A.P(hip=(-.02, -.04, .905), lean=.12, side=-.14, tilt=-.18, tw=-.50, curl=.25, nod=.02, hands=two((.12, .21, .82), (.0, -.22, .80)), el=r1b_EL)
def r1b_f_ask(t): return b3_keys([(0, r1b_tale, "s"), (.30, r1b_tale2, "i"), (.52, r1b_stop, "o"), (.72, r1b_stop, "l"), (1.60, r1b_ask, "s")], t)
r1b_ready = [b3_play(*r1b_q) for r1b_q in (("r1b_tell", b3_QUICK, r1b_f_tell), ("r1b_ask", b3_QUICK, r1b_f_ask))]
SHOTS = [
    sh(bar(6), "stream", "eve2", push((-1.42, 3.75, .34), (-.33, 7.95, .32), 25, "low over the kerb: the water takes his colour and carries it away behind them", by=.06), dict(P=b3_way("b3_drip", PX, 9.05, b3_SLOW, .95), M=b3_way("r1b_tell", .38, 9.0, b3_QUICK, .95)),
       um=umP(UP), wash=dict(P=.49), run=dict(P=.45), street=dict(blue=.9, gut=[(0, .08), (1.5, .60)], pud=.6, front="P"), eyes=dict(P=[(0, "M")])),
    sh(bar(8), "heavy", ("eve2", "eve3", .1, 1.3), along("his head comes round and for a moment we hope", (1.46, -1.62, 1.50), (.10, 0., 1.42), 38, to=((1.12, -1.02, 1.50), (.13, -.04, 1.46)), t=(.25, 1.), _n="push"), dict(P=b3_way("b3_guard", PX, 5.32, b3_SLOW), M=b3_way("r1b_ask", .42, 5.00, b3_QUICK, 1.02)),
       um=umP(UP), wash=dict(P=.47), run=dict(P=.45),street=st(1., 1.), rain=dict(n=720, slant=.22),
       eyes=dict(M=b3_look(.42, 5.00, [(0, -8), (.40, -8), (.60, 6), (.76, 12), (1.45, 54), (1.80, 66)]), P=[(0, "M"), (.85, (0., -9., 1.6))])),
    # he takes the umbrella down in front of himself like a shield: his head stays over the edge, the grey arm is gone behind it
    sh(bar(9), "hide", "eve3", along("from the front, so that one sees what he does: the umbrella comes down before the grey arm, on purpose", (.16, -4.30, 1.55), (-.12, 0., 1.14), 41), dict(P=walk(-.45, 3.30, 1.8, [(0, "p_walk"), (.12, "p_tip")]), M=walk(.57, 3.20, 1.8, [(0, "b4_peek"), (.55, "b4_back"), (.88, "m_in"), (1.15, "b4_on")])),   # they walk a little farther apart here: the cloth needs the room
       um=dict(by="P", hands={"P": ("L", .16)}, k=b4_path([(0, .30, -.14, 1.12, .28, .03), (.14, .28, -.16, 1.15, .24, .04), (.46, .12, -.22, 1.04, .12, -.72), (.82, .03, -.20, .87, .10, -1.66), (.98, .03, -.20, .89, .10, -1.56), (1.8, .03, -.20, .89, .10, -1.58)], 1.9)),   # it is closed on the second beat
       wash=dict(P=.47), run=dict(P=.45),street=st(1., 1.), rain=dict(n=720, slant=.22), eyes=dict(M=[(0, (-1.6, 1.95, 1.6)), (.25, (-1.6, 2.25, 1.6)), (.92, (.36, -9., 1.6))], P=[(0, (.0, -9., 1.6)), (.04, "M"), (.50, (-.4, -9., .6)), (1.15, "M")])),
]
