"""Part r3b: the scenes pull, up. Everything in ../shots.py can be used here as it is. New names begin with r3b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r3b_free = A.FREE.update({"r3b_over", "r3b_flat", "r3b_prop", "r3b_kneel"})
r3b_low = A.LOW.update({"r3b_over", "r3b_flat", "r3b_prop", "r3b_kneel", "r3b_haul", "r3b_throw", "r3b_sat", "r3b_breath"})
# ---- pull: Gold hangs with his chest to us, exactly as at the end of "slide", and is lifted like that. Purple comes up in steps: over the edge, flat, on his arm, on his knees
r3b_W = [(0, (*W1[:2], -.98)), (.41, (*W1[:2], -1.0)), (.86, (-.43, -.32, -.55)), (.94, (-.43, -.32, -.55)), (1.22, (-.42, -.32, -.29)), (1.32, (-.42, -.32, -.30)), (1.74, (-.32, -.34, .02))]
r3b_G1 = (round(-.32 - r1c_o[0], 4), round(-.34 - r1c_o[1], 4))
r3b_Z = [(0, -2.90), (.41, -2.95), (.86, -2.46), (.94, -2.46), (1.22, -2.21), (1.32, -2.22), (1.76, -1.89)]
# ---- up: both hands of Purple hold the wrist, no hand has to stand on the metal; more room between the two
r3b_U = [(0, (.06, .10, .40)), (.05, (.06, .10, .40)), (.36, (.88, .14, .58)), (.52, (1.12, .17, .50)), (.62, (1.13, .17, .47))]
r3b_EL = [(-.6, .7, -.4), (-.6, .7, -.4)]
def r3b_sitting(**k): return P(**{**dict(hip=(-.06, 0, .14), lean=-.20, curl=.5, hands=two((.20, .14, .55), (.13, -.16, .55)), feet=two((.40, .13, 0), (.32, -.15, 0)), nod=.16, brow=-.3, wide=.85, el=r3b_EL), **k})
POSES = dict(
    r3b_over=P(hip=(0, 0, .10), lean=2.24, curl=1.3, feet=two((-.998, .10, .193), (-.995, -.18, .05)), toe=(1.55, 1.35), hands=two((.30, .15, -1.05), (-.14, -.35, .05)), nod=-.85, yaw=.30, brow=-.9, wide=.8, el=b8_EL),
    r3b_flat=b9_lie(lean=1.62, curl=.6, hip=(.0, 0, .15), feet=sym(-1.03, .12, .08)),
    r3b_prop=b9_lie(lean=1.42, curl=.5, hip=(-.02, 0, .27),feet=two((-.90, .12, .08), (-.84, -.12, .08)), nod=-.45, brow=-1., wide=.65),
    r3b_kneel=b9_lie(hip=(-.10, 0, .47), lean=1.38, curl=.5, feet=sym(-.55, .12, .07), toe=(2.5, 2.5), nod=-.25, yaw=.35, brow=-1., wide=.7),
    r3b_haul=P(hip=(-.02, 0, .50), lean=.62, hands=two((.50, .15, .40), (.50, -.12, .42)), feet=two((-.42, .11, .03), (.30, -.13, 0)), toe=(.9, 0), nod=.10, brow=-.9, wide=.75, el=r3b_EL),
    r3b_throw=r3b_sitting(hip=(-.12, 0, .30), lean=-.22, curl=.2, hands=two((.42, .13, .62), (.42, -.10, .62)), feet=two((.32, .13, 0), (.24, -.15, 0)), nod=.14, brow=-1., wide=.6),
    r3b_sat=r3b_sitting(hands=two((.42, .13, .50), (.42, -.10, .50))),
    r3b_breath=r3b_sitting(lean=-.02, curl=1.1, nod=.12, brow=.1, wide=.8))
SHOTS = [
    sh(22.5, "pull", "canyon", travel([(0, (-2.45, -2.35, -1.15), (-.22, -.24, -.96), 30), (.21, (-2.45, -2.35, -1.15), (-.22, -.24, -.96), 30), (.53, (-2.35, -2.25, -.80), (-.20, -.22, -.68), 30), (.68, (-2.35, -2.25, -.80), (-.20, -.22, -.68), 30), (1, (-2.25, -2.15, -.12), (-.12, -.20, -.16), 30)], "we rise with every pull, it costs all he has", hand=.3),
       dict(G=[(0, "r1c_grip", *r1c_G, r1c_D), (.05, "r1c_tense", *r1c_G, r1c_D, .34), (.44, "r1c_kick", *r1c_G, r1c_D, .40), (.88, "r1c_rest", *r1c_G, r1c_D, .28), (1.18, "r1c_tense", *r3b_G1, r1c_D, .54)],
            P=[(0, "r3b_over", -.105, -.17, 180), (.36, "r3b_flat", .16, -.17, 180, .54), (.88, "r3b_prop", .24, -.17, 180, .36), (1.20, "r3b_kneel", .30, -.20, 180, .54)]),
       z=dict(G=r3b_Z), cling=dict(P=held("L", r3b_W, off=TOPOFF) + b9_PH, G=held("R", r3b_W) + held("L", r3b_W, off=r1c_LO)), wind=(4., 2.), strut=[(0, 14)], strutgone=-9, fingers=[*LOCK("P"), WRAP("G", "L", "P", "L")], hit=[.45, 1.35], hitk=.35,
       fx=[FALLBITS(.48, 7, (0, -.2, -.05), size=.7), FALLBITS(1.38, 9, (0, -.1, -.05), size=.7), dict(k="sweat", who="P", t=.4, dur=1.4), DRIFT], focus="G", fstop=4.),
    sh(24.3, "up", "canyon", push((1.95, -3.05, 1.80), (.46, .22, .40), 32, "now we see his face: one knee on the metal and he is back", to=((2.05, -3.0, 1.85), (1.04, .28, .40), 32), t=(.0, .62)),
       dict(G=[(0, "r2b_climb", -.34, .30, 0), (.01, "b9_knee", -.08, .34, 0, .29), (.30, "b9_swing", .14, .36, 0, .13), (.43, "b9_all", .34, .38, 0, .17), (.64, "b9_spent", .34, .38, 0, .24)],
            P=[(0, "r3b_haul", .80, .20, 180), (.03, "r3b_throw", 1.34, .20, 180, .33), (.36, "r3b_sat", 1.66, .20, 180, .16), (.62, "r3b_breath", 1.66, .20, 180, .28)]),
       z=dict(G=[(0, -1.24), (.28, 0)]), cling=dict(P=held("L", r3b_U, off=(.09, 0, .05), t1=.62) + held("R", r3b_U, off=(.05, .08, .07), t1=.60), G=held("R", r3b_U, t1=.58) + held("L", (.10, .52, .10), -1, .34)), strut=[(0, 14)], strutgone=-9,
       wind=(-.35, .05), fingers=[dict(f, free=[(0, 0), (.60, 0), (.63, 1)]) for f in LOCK("P", [(0, 1), (.60, 1), (.63, .6)], [(0, 1), (.60, 1), (.63, .5)])], hit=[.45], hitk=.5,
       fx=[FALLBITS(.22, 8, (-.02, .25, -.05), size=.7), dict(k="dust", t=.26, at=(.10, .28, 0), n=4, size=.4, col="#a86a5c"), dict(k="dust", t=.46, at=(1.70, .16, 0), n=8, size=.6, col="#a86a5c"), DRIFT], focus="G", fstop=5.),
]
