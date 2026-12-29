"""Part r2b: the scenes pull, up, gold. Everything in ../shots.py can be used here as it is. New names begin with r2b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# pull: seen from the side. Gold hangs on ONE arm that passes beside his head, the other arm is free and then takes the edge. No arms around the head any more
r2b_ELG = [(-.3, .9, -.5), (-.3, .7, -.5)]
r2b_ELO = [(-.7, .5, -.5), (-.7, .5, -.5)]
def r2b_hang(left, fl, fr, **k): return P(**{**dict(hip=(-.02, 0, .925), side=.10, tilt=-.42, hands=two(left, (-.06, -.24, 1.90)), feet=two(fl, fr), toe=(.6, .7), nod=-.30, brow=.8, wide=1.15, el=r2b_ELG), **k})
r2b_PEND = (.52, -.12)
r2b_Z = [(0, -2.94), (.41, -2.97), (.90, -2.45), (1.06, -2.465), (1.28, -2.49), (1.79, -1.68)]
# up: both climb and pull on a line behind the low bar, clearly away from it. Purple goes down backwards onto his hand
r2b_U = [(0, (.06, .10, .40)), (.05, (.06, .10, .40)), (.36, (.86, .14, .56)), (.52, (1.06, .16, .47)), (.62, (1.06, .16, .43))]
POSES = dict(
    r2b_grip=r2b_hang((.16, .26, 1.74), (.06, .08, .10), (-.10, -.09, .05), brow=.7),
    r2b_tense=r2b_hang((.22, .34, 1.16), (.22, .10, .34), (.0, -.10, .26), nod=-.38, brow=1.1, wide=1.3),
    r2b_kick=r2b_hang((.16, .36, 1.05), (-.28, .10, .24), (.26, -.10, .18), nod=-.34, brow=.4, wide=.85),
    r2b_rest=r2b_hang((.26, .28, 1.24), (.14, .10, .28), (-.14, -.10, .18), nod=-.30, brow=.9, wide=1.2),
    r2b_edge=r2b_hang((.40, .06, 1.70), (.06, .12, .22), (-.28, -.10, .30), side=.04, tilt=-.10, nod=-.30, lean=.08, brow=.1, wide=.95),
    r2b_climb=P(hip=(0, 0, .925), lean=.38, hands=two((.44, .20, 1.30), (.42, -.18, 1.60)), feet=two((-.08, .10, .06), (-.02, -.10, .18)), toe=(.7, .6), nod=-.25, brow=.1, wide=.9, el=r2b_ELG),
    r2b_throw=P(hip=(-.14, 0, .30), lean=-.26, curl=.3, hands=two((.40, .13, .62), (-.44, -.27, .14)), feet=two((.30, .13, 0), (.22, -.15, 0)), nod=.14, brow=-1., wide=.6),
    r2b_sat=P(hip=(-.06, 0, .14), lean=-.34, curl=.5, hands=two((.34, .15, .50), (-.36, -.29, .13)), feet=two((.40, .13, 0), (.30, -.15, 0)), nod=.18, brow=-.5, wide=.9, el=r1d_EL),
    r2b_breath=P(hip=(-.06, 0, .14), lean=-.24, curl=.9, hands=two((.20, .13, .55), (-.36, -.29, .13)), feet=two((.40, .13, 0), (.30, -.15, 0)), nod=.16, brow=.1, wide=.8, el=r1d_EL),
    # gold: the open hand stays low beside the body, never in front of chest and scarf
    r2b_ask=b10_kg(lean=.16, curl=.2, tw=.10, tilt=.08, hands=two((.30, .20, .56), (.35, -.25, .76)), brow=1.2, wide=1.2, el=r2b_ELO),
    r2b_ask2=b10_kg(lean=.25, curl=.4, tw=.06, tilt=.12, nod=.10, hands=two((.32, .20, .58), (.37, -.26, .70)), brow=1.3, wide=1.2, el=r2b_ELO))
r2b_free = A.FREE.update({"r2b_grip", "r2b_tense", "r2b_kick", "r2b_rest", "r2b_edge", "r2b_climb"})
r2b_low = A.LOW.update({"r2b_throw", "r2b_sat", "r2b_breath", "r2b_ask", "r2b_ask2"})
SHOTS = [
    sh(22.5, "pull", "canyon", travel([(0, (-.85, -3.55, .10), (-.10, -.24, -.98), 33), (.21, (-.85, -3.55, .10), (-.10, -.24, -.98), 33), (.53, (-.82, -3.45, .30), (-.10, -.24, -.65), 33), (.68, (-.82, -3.45, .30), (-.10, -.24, -.65), 33), (1, (-.75, -3.35, .62), (-.02, -.20, -.22), 33)], "we rise with every pull, it costs all he has", hand=.3),
       dict(G=[(0, "r2b_grip", -.23, -.21, -50), (.03, "r2b_tense", -.23, -.21, -50, .34), (.44, "r2b_kick", -.23, -.21, -50, .40), (.88, "r2b_rest", -.23, -.18, -40, .24), (1.14, "r2b_edge", *b9_GE, 0, .54)],
            P=[(0, "r1c_holds", -.105, -.17, 180), (.38, "r1c_flat", .20, -.17, 180, .50), (.94, "r1c_flat2", .20, -.17, 180, .24), (1.22, "b9_kneel", *r2b_PEND, 180, .50)]),
       z=dict(G=r2b_Z), cling=dict(P=held("L", r1c_W, off=(.04, -.03, .035)) + b9_PH, G=held("R", r1c_W) + held("L", (.05, -.02, .07), 1.50)), strut=[(0, 14)], strutgone=-9, fingers=LOCK("P"), hit=[.45, 1.35], hitk=.35,
       fx=[FALLBITS(.48, 7, (0, -.2, -.05), size=.7), FALLBITS(1.38, 9, (0, -.1, -.05), size=.7), dict(k="sweat", who="P", t=.4, dur=1.4), DRIFT], focus="G", fstop=4.),
    sh(24.3, "up", "canyon", push((1.95, -3.05, 1.80), (.42, .22, .40), 32, "now we see his face: one knee on the metal and he is back", to=((2.05, -3.0, 1.85), (1.0, .28, .40), 32), t=(.0, .62)),
       dict(G=[(0, "r2b_climb", -.34, .30, 0), (.01, "b9_knee", -.08, .34, 0, .29), (.30, "b9_swing", .16, .38, 0, .13), (.43, "b9_all", .52, .42, 0, .17), (.64, "b9_spent", .52, .42, 0, .24)],
            P=[(0, "b9_haul", .80, .20, 180), (.03, "r2b_throw", 1.24, .20, 180, .33), (.36, "r2b_sat", 1.50, .20, 180, .16), (.62, "r2b_breath", 1.50, .20, 180, .26)]),
       z=dict(G=[(0, -1.24), (.28, 0)]), cling=dict(P=held("L", r2b_U, off=(.09, 0, .05), t1=.62), G=held("R", r2b_U, t1=.60) + held("L", (.10, .52, .10), -1, .34)), strut=[(0, 14)], strutgone=-9,
       wind=(-.35, .05), fingers=[dict(f, free=[(0, 0), (.60, 0), (.63, 1)]) for f in LOCK("P", [(0, 1), (.60, 1), (.63, .25)], [(0, 1), (.60, 1), (.63, .25)])], hit=[.45], hitk=.5,
       fx=[FALLBITS(.22, 8, (-.02, .25, -.05), size=.7), dict(k="dust", t=.26, at=(.10, .28, 0), n=4, size=.4, col="#a86a5c"), dict(k="dust", t=.46, at=(1.54, .16, 0), n=8, size=.6, col="#a86a5c"), DRIFT], focus="G", fstop=5.),
    sh(27.0, "gold", "canyon", push((2.35, -1.30, 1.16), (b10_G[0] + .05, b10_G[1] + .04, .99), 47, "he does not understand why anybody would do this", by=.14, t=(.15, 1.)),
       dict(G=[(-.3, "b10_kg2", *b10_G), (0, "b10_kg1", *b10_G, .34), (.34, "r2b_ask", *b10_G, .34), (.82, "r2b_ask2", *b10_G, .26), (1.22, "b10_lost", *b10_G, .42)]), wind=(-.35, .05),   # the ends of the scarf stay on his back, as in "both"
       fingers=[dict(who="G", hand=h, on=("G", o), k=[(0, .30), (.40, .06), (1.2, .06), (1.6, .35)], free=1) for h, o in (("R", "L"), ("L", "R"))],
       eyes=dict(G=[(0, (28, 0, 1.6)), (.26, (4, -.8, 1.3)), (.36, b10_PO)]), strut=[(0, 14)], strutgone=-9, focus="G", fstop=3.2, fx=[DRIFT]),
]
