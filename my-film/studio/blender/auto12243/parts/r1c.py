"""Part r1c: the scenes tear, slide, pull. Everything in ../shots.py can be used here as it is. New names begin with r1c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1c_free = A.FREE.update({"r1c_out", "r1c_over", "r1c_both", "r1c_slid", "r1c_holds", "r1c_grip", "r1c_tense", "r1c_kick", "r1c_rest", "r1c_flat", "r1c_flat2"})
r1c_low = A.LOW.update({"r1c_slid", "r1c_holds", "r1c_flat", "r1c_flat2"})
# ---- tear: the wrist lies a little lower, so the palm stays under the strut and the fingers never change sides
r1c_DN = (0, 0, -.035)
# ---- slide: the weight pulls Purple less far down, so he stays a body that lies over an edge and not one long tube
r1c_ZE = -1.04
r1c_SZ = [(0, b8_ZC), (.40, r1c_ZE), (.45, r1c_ZE - .018), (.56, r1c_ZE + .014), (.70, r1c_ZE - .004), (.9, r1c_ZE)]
r1c_SH = [(0, 1.99), (.45, 1.995), (.56, 1.985), (.66, 1.975), (.88, 1.92), (.9, 1.92)]
r1c_LO = (.066, -.054, 0.)                  # Gold's left hand on the same arm, counted from his right wrist
r1c_EL = [(-.2, 1., -.2), (-.2, .9, -.4)]   # both elbows stay outside, beside the head: the face is free
# ---- both hands: he hangs centred under the grip with his chest to us, so both arms and both legs can be seen and keep one colour until he turns to the edge
r1c_D = -140
r1c_o = turn((0., -.03, 0.), r1c_D)
r1c_G = (round(W1[0] - r1c_o[0], 4), round(W1[1] - r1c_o[1], 4))
r1c_W = [(0, (*W1[:2], r1c_ZE)), (.41, (*W1[:2], r1c_ZE - .03)), *b9_W[2:]]
r1c_Z = [(0, r1c_ZE - 1.92), (.41, r1c_ZE - 1.96), (.90, -2.47), (1.06, -2.485), (1.28, -2.565), (1.79, -1.68)]
def r1c_hang(fl, fr, **k): return P(**{**dict(hip=(-.02, -.01, .925), hands=two((-.04, .07, 1.92), (.0, -.03, 1.92)), feet=two(fl, fr), toe=(.6, .7), brow=.7, wide=1.15, el=r1c_EL), **k})
POSES = dict(
    r1c_out=P(hip=(.08, -.02, .965), side=-.05, lean=-.08, hands=two((.12, .50, 1.40), (.03, -.16, 1.98)), feet=two((.26, .07, .14), (.12, -.08, .05)), toe=(.4, .7), nod=-.42, yaw=.10, brow=1.1, wide=1.2, el=r1c_EL),
    r1c_over=P(hip=(.03, -.02, .955), side=-.04, lean=-.04, hands=two((-.02, .34, 1.84), (.02, -.12, 1.97)), feet=two((.08, .06, .10), (.08, -.08, .04)), toe=(.6, .8), nod=-.42, yaw=.05, brow=.8, wide=1.15, el=r1c_EL),
    r1c_both=r1c_hang((-.08, .08, .10), (.05, -.09, .05), nod=-.36, brow=.6, wide=1.1),
    r1c_slid=P(hip=(0, 0, .070), lean=2.46, curl=.1, feet=two((-.998, .10, .193), (-.90, -.22, .33)), toe=(1.55, 1.2), hands=two((.30, .15, -1.05), (-.14, -.35, .05)), nod=-.95, yaw=.35, brow=-1., wide=1.3, el=b8_EL),
    r1c_holds=P(hip=(0, 0, .075), lean=2.44, curl=.0, feet=two((-.998, .10, .193), (-.995, -.18, .05)), toe=(1.55, 1.35), hands=two((.30, .15, -1.05), (-.14, -.35, .05)), nod=-1.0, yaw=.30, brow=-.9, wide=.8, el=b8_EL),
    r1c_flat=b9_lie(feet=sym(-1.03, .12, .08)),
    r1c_flat2=b9_lie(lean=1.66, hip=(.03, 0, .13), feet=sym(-1.03, .12, .08), nod=-.60, brow=-.3, wide=.6, curl=.3),
    r1c_grip=r1c_hang((-.08, .08, .10), (.05, -.09, .05), nod=-.36, brow=.6, wide=1.1),
    r1c_tense=r1c_hang((.20, .10, .34), (.02, -.10, .28), nod=-.44, curl=.3, brow=1.0, wide=1.25),
    r1c_kick=r1c_hang((-.26, .10, .22), (.24, -.10, .18), nod=-.40, side=.03, brow=.3, wide=.8),
    r1c_rest=r1c_hang((.12, .10, .28), (-.12, -.10, .18), nod=-.34, curl=.3, brow=.9, wide=1.2))
SHOTS = [
    sh(18.45, "tear", "canyon", travel([(0, (-1.80, -1.50, -1.05), (-.36, -.52, -1.22), 36), (.52, (-1.72, -1.42, -1.03), (-.36, -.52, -1.20), 36), (.80, (-2.75, -2.05, -1.10), (-.10, -.50, -1.50), 30), (1, (-2.85, -2.12, -1.05), (-.10, -.50, -1.48), 30)], "the last thing that carries him breaks and we drop with him", hand=.4),
       dict(G=[(0, "b6_hang", *b6_GX[:2], GA), (.04, "b6_kick", *b6_GX[:2], GA, .36), (.45, "b6_yank", *b6_GX[:2], GA, .11), (.56, "b6_swing", *b6_GX[:2], GA, .11), (.64, "b6_up", *b6_GX[:2], GA, .16)]),
       z=dict(G=[(t, z - .03) for t, z in b6_Z]), cling=dict(G=held("L", [(t, strutw(b6_deg(t + .03))) for t in (i * .03 for i in range(31))], off=r1c_DN, step=.034)), strut=b6_TEAR,
       fingers=ONSTRUT, hit=[.45, .54], fx=[dict(k="sparks", t=.45, at=(1.25, -.62, -.97), n=30, size=1.3), dict(k="dust", t=.45, at=(1.20, -.62, -1.02), n=9, size=.7), FALLBITS(.45, 16, (.7, -.6, -1.0)), DRIFT], focus="G", fstop=4., blur=.6),
    sh(21.6, "slide", "canyon", crane((-2.30, -1.60, 1.10), (-.10, -.24, -.30), ((-2.45, -1.68, .88), (-.14, -.26, -.66)), 31, "he could go down with him, one foot at the bar decides"),
       dict(G=[(0, "b8_kick", *G1[:2], GA), (.02, "b8_back", *G1[:2], GA, .36), (.36, "r1c_out", *G1[:2], GA, .22), (.56, "r1c_over", *G1[:2], -150, .16), (.68, "r1c_both", *r1c_G, r1c_D, .21)], P=[(0, "b8_yank", .03, -.17, 180), (.01, "r1c_slid", -.105, -.17, 180, .41), (.44, "r1c_holds", -.105, -.17, 180, .26)]),
       z=dict(G=b8_root(r1c_SZ, r1c_SH, .9)),
       cling=dict(P=held("L", b8_path([(t, z + .10) for t, z in r1c_SZ], .9, x=.05, y=-.02)) + b8_BRACE, G=held("R", b8_path(r1c_SZ, .9)) + [(.80, 9, "L", add((*W1[:2], r1c_ZE), r1c_LO))]),
       strut=[(0, 14)], strutgone=-9, fingers=[*LOCK("P"), WRAP("G", "L", "P", "L", [(0, .1), (.74, .15), (.88, 1)])],
       hit=[.42], hitk=.7, fx=[FALLBITS(.05, 7, (.02, -.35, -.05), size=.8), FALLBITS(.42, 12, (.0, -.35, -.25), size=1.1), DRIFT], focus="G", fstop=5.),
    sh(22.5, "pull", "canyon", travel([(0, (-2.45, -2.35, -1.15), (-.22, -.24, -1.0), 30), (.21, (-2.45, -2.35, -1.15), (-.22, -.24, -1.0), 30), (.53, (-2.35, -2.25, -.80), (-.20, -.22, -.68), 30), (.68, (-2.35, -2.25, -.80), (-.20, -.22, -.68), 30), (1, (-2.2, -2.1, -.12), (-.10, -.20, -.22), 30)], "we rise with every pull, it costs all he has", hand=.3),
       dict(G=[(0, "r1c_grip", *r1c_G, r1c_D), (.08, "r1c_tense", *r1c_G, r1c_D, .30), (.44, "r1c_kick", *r1c_G, r1c_D, .40), (.86, "r1c_rest", *r1c_G, r1c_D, .24), (1.12, "b9_edge", *b9_GE, 0, .56)],
            P=[(0, "r1c_holds", -.105, -.17, 180), (.38, "r1c_flat", .20, -.17, 180, .50), (.94, "r1c_flat2", .20, -.17, 180, .24), (1.22, "b9_kneel", .50, -.17, 180, .50)]),
       z=dict(G=r1c_Z), cling=dict(P=held("L", r1c_W, off=TOPOFF) + b9_PH, G=held("R", r1c_W) + held("L", r1c_W[:5], t1=1.26, off=r1c_LO) + held("L", (-.07, 0., .02), 1.62)), strut=[(0, 14)], strutgone=-9, fingers=[*LOCK("P"), WRAP("G", "L", "P", "L", [(0, 1), (1, 1)])], hit=[.45, 1.35], hitk=.35,
       fx=[FALLBITS(.48, 7, (0, -.2, -.05), size=.7), FALLBITS(1.38, 9, (0, -.1, -.05), size=.7), dict(k="sweat", who="P", t=.4, dur=1.4), DRIFT], focus="G", fstop=4.),
]
