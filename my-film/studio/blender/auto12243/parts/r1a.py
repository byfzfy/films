"""Part r1a: the scenes open, loosen, drop. Everything in ../shots.py can be used here as it is. New names begin with r1a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1a_free = A.FREE.update({"r1a_plead", "r1a_fall", "r1a_grab"})
r1a_EL = [(.05, .95, -.35), (-.25, .55, -.8)]   # his left elbow points to his left, never in front of his face
POSES = dict(
    r1a_plead=b2_hang((.22, .36, 1.16), (.20, .10, .24), (-.10, -.10, .18), nod=-.42, yaw=-.12, side=0., brow=1.75, wide=1.35, el=r1a_EL),
    r1a_fall=Q(_OH, hip=(-.04, 0, .92), lean=-.10, side=0., tilt=0., hands=two((.10, .54, 1.52), (.12, -.16, 1.92)), el=r1a_EL, feet=two((.30, .13, .34), (-.16, -.13, .20)), nod=-.40, yaw=0., toe=(.4, .8), brow=1.7, wide=1.35),
    r1a_grab=b2_strut((.16, -.38, 1.60), (.22, .12, .36), (-.22, -.12, .26), hip=(-.02, -.02, .935), side=-.10, nod=-.30, el=r1a_EL))
# the fingers of Blue open one after the other and stay a little bent, each one differently: a hand, not a fork
r1a_open = [[(.10, 1), (.24, .08)], [(.38, 1), (.52, .13)], [(.63, 1), (.77, .19)], [(0, 1), (.70, 1), (.9, .85)]]
r1a_blue = [[(-.06, .08), (.12, .28), (1, .45)], [(-.06, .13), (.12, .34), (1, .50)], [(-.06, .19), (.12, .40), (1, .55)], [(0, .85), (.38, .62), (.50, .30), (1, .40)]]
# Gold's thumb lies tight on Blue's wrist, under Blue's fingers (above 1 = tighter), so they never go through each other
r1a_gold = [[(0, 1), (.42, .85), (.54, .34), (1, .42)]] * 3 + [[(0, 1.5), (.42, 1.), (.54, .34), (1, .42)]]
SHOTS = [
    sh(0.0, "open", "canyon", travel([(0, *near(W0)), (.24, *near(W0, .94)), (.50, (-2.25, -.80, .15), (-.25, -.12, -.58), 31), (.76, (-3.25, -1.12, 1.12), (.30, -.33, -.32), 26), (1, (-3.36, -1.17, 1.22), (.32, -.34, -.30), 26)], "first only fear and a slipping hand, then the drop and the finish he could lose", hand=.5),
       dict(G=b1_G([(-1, "b1_fear2"), (-.15, "b1_fear", .4), (.43, "b1_slip", .16), (.80, "b1_fear2", .45), (1.33, "b1_pain", .22), (1.62, "b1_up", .42), (2.25, "b1_miss", .22), (2.62, "b1_end2", .5), (3.05, "b1_end", .5)]),
            B=b1_B([(-1, "b1_hold"), (.43, "b1_strain", .14), (1.33, "b1_haul", .30), (2.60, "b1_glance", .42)]), P=[(-1, "run", 4.5, 0, 0), (-.95, "run", 17.5, 0, 0, 4.95)]),
       gait=dict(P="run"), z=dict(G=b1_ZG), cling=dict(B=held("L", b1_dn(b1_SB), off=TOPOFF), G=held("R", b1_dn(b1_SG))), fingers=LOCK("B", [(0, 1), (.38, .93), (.52, .80), (1.30, .84), (1.50, 1)], [(0, 1), (.40, 1), (.54, .72), (1.30, .78), (1.50, 1)]), hit=[.45], hitk=.35,
       fx=[FALLBITS(-.5, 26, (-.20, -.36, .30), spread=.75, size=1.3, v=(-.1, 0, .2)), FALLBITS(-.35, 9, (-.05, .30, -.05), spread=.6, size=1.2), FALLBITS(.45, 12, (-.05, -.55, -.05), spread=.5, size=1.3), FALLBITS(1.5, 12, (-.08, -.75, -.15), spread=1.4, size=1.7), dict(k="dust", t=.45, at=(-.05, -.5, -.1), n=6, size=.5), dict(k="sweat", who="G", t=-.2, dur=2.2), dict(k="halo", t=-1., at=(29.2, 0, 2.5), dz=0, r=4.2, a=.95, col="#ffc02e"), DRIFT], focus=[(0, "G"), (2.2, "G"), (3.2, (6, 0, .5))], fstop=4., life=1.3),
    sh(5.4, "loosen", "canyon", push(add(W0, (-.10, -1.02, .06)), add(W0, (-.015, 0, .005)), 52, "the friendship ends finger by finger", by=.18),
       dict(G=[(0, "b2_trust", *G0[:2], GA), (.42, "b2_see", *G0[:2], GA, .22)], B=[(0, "b2_glance", *BLIE)]), z=dict(G=[(t, round(G0[2] + d, 4)) for t, d in b2_S]),
       cling=dict(B=held("L", W0, off=TOPOFF), G=held("R", [(t, add(W0, (0, 0, d))) for t, d in b2_S])),
       fingers=[WRAP("B", "L", "G", "R", r1a_open), WRAP("G", "R", "B", "L", [[(0, 1)], [(0, 1)], [(0, 1)], [(0, 1.9)]])], focus=add(W0, (0, -.06, .03)), fstop=3.2, fx=[DRIFT]),
    sh(6.3, "drop", "canyon", travel([(0, (-1.55, -.94, -.50), (-.36, -.12, -.38), 30), (.36, (-1.46, -.88, -.52), (-.36, -.12, -.38), 30), (.70, (-2.35, -1.85, -1.28), (-.26, -.36, -1.20), 28), (1, (-2.62, -2.10, -1.30), (-.12, -.32, -.98), 27)], "we fall with him and stop as hard as he does", hand=.25),
       dict(G=[(0, "b2_hand", *G0[:2], GA), (.10, "b2_know", *G0[:2], GA, .20), (.33, "r1a_plead", *G0[:2], GA, .17), (.52, "r1a_fall", *G0[:2], GA, .14), (.66, "r1a_grab", GS[0], -.28, GA, .17), (.835, "b2_jerk", *GS[:2], GA, .11), (1.0, "b2_sway", *GS[:2], GA, .18), (1.18, "strut2", *GS[:2], GA, .20)],
            B=[(0, "b2_glance", *BLIE), (.56, "b2_push", *BLIE, .20), (.78, "crouch", .85, .17, 180, .20), (.99, "ready", .95, .17, 0, .28)]),
       z=dict(G=b2_Z), cling=dict(B=held("L", W0, -1, .52, TOPOFF), G=held("R", add(W0, (0, 0, -.038)), -1, .49) + [(.80, 9., "L", strutw(0))] + [(t, 9., "L", strutw(d)) for t, d in ((.90 + .03 * i, at_(b2_D, .90 + .03 * i)) for i in range(15))]),
       strut=b2_D, fingers=[WRAP("B", "L", "G", "R", r1a_blue), WRAP("G", "R", "B", "L", r1a_gold), WRAP("G", "L", "strut", None, [(.74, .34), (.88, 1)])],
       hit=[b2_T1], fx=[FALLBITS(b2_T1, 14, (-.4, -.6, -1.0), size=1.3), dict(k="dust", t=b2_T1, at=(-.36, -.62, -.95), n=7, size=.6), DRIFT], focus="G", fstop=3.6, blur=.6),
]
