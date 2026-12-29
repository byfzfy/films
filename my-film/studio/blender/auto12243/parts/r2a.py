"""Part r2a: the scenes drop, mem2, pass. Everything in ../shots.py can be used here as it is. New names begin with r2a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r2a_low = A.LOW.update({"r2a_turn", "r2a_try", "r2a_up", "r2a_far", "r2a_down"})
r2a_G = dict(feet=two((-.80, .15, .03), (-.76, -.13, .03)), toe=(1.4, 1.4))
r2a_el = [(-.7, .35, -.5), (-.1, -.8, -.5)]      # the elbow of the reaching arm stays bent and points outwards
POSES = dict(
    # Blue does not pop up: he turns low over his feet and is in a start position at the end
    r2a_turn=P(hip=(-.06, 0, .50), lean=.95, curl=.4, hands=two((.40, .24, .12), (.34, -.26, .30)), feet=two((.14, .14, 0), (-.30, -.14, .02)), toe=(.1, .9), nod=-.35, brow=.2),
    # Gold on the ground: pushes himself up, stretches, grasps at nothing, sinks
    r2a_try=P(hip=(0, 0, .14), lean=1.22, curl=-.2, hands=two((.70, .30, .05), (.62, -.40, .24)), nod=-.95, yaw=-.05, brow=1.4, wide=1.1, el=r2a_el, **r2a_G),
    r2a_up=P(hip=(.02, 0, .17), lean=.92, curl=-.45, tw=-.12, hands=two((.66, .30, .05), (.70, -.46, .90)), nod=-.76, yaw=-.15, brow=1.8, wide=1.35, el=r2a_el, **r2a_G),
    r2a_far=P(hip=(.03, 0, .17), lean=1.00, curl=-.35, tw=-.25, hands=two((.68, .30, .05), (.84, -.44, .74)), nod=-.80, yaw=-.35, brow=1.7, wide=1.3, el=r2a_el, **r2a_G),
    r2a_down=P(hip=(0, 0, .13), lean=1.32, curl=.1, hands=two((.70, .30, .05), (.72, -.52, .10)), nod=-.62, yaw=-.20, tilt=-.10, brow=1.5, wide=.8, el=r2a_el, **r2a_G),
    # his free right hand stays well away from his face
    r2a_grab=b2_strut((.20, -.52, 1.46), (.22, .12, .36), (-.22, -.12, .26), hip=(-.02, -.02, .935), side=-.10, nod=-.30, el=[(.05, .95, -.35), (-.25, .75, -.7)]))
r2a_free = A.FREE.update({"r2a_grab"})
BUSY = {"r2a_try", "r2a_up", "r2a_far", "r2a_down"}
SHOTS = [
    sh(6.3, "drop", "canyon", travel([(0, (-1.55, -.94, -.50), (-.36, -.12, -.38), 30), (.36, (-1.46, -.88, -.52), (-.36, -.12, -.38), 30), (.70, (-2.35, -1.85, -1.28), (-.26, -.36, -1.20), 28), (1, (-2.62, -2.10, -1.30), (-.12, -.32, -.98), 27)], "we fall with him and stop as hard as he does", hand=.25),
       dict(G=[(0, "b2_hand", *G0[:2], GA), (.10, "b2_know", *G0[:2], GA, .20), (.33, "r1a_plead", *G0[:2], GA, .17), (.52, "r1a_fall", *G0[:2], GA, .14), (.66, "r2a_grab", GS[0], -.28, GA, .17), (.835, "b2_jerk", *GS[:2], GA, .11), (1.0, "b2_sway", *GS[:2], GA, .18), (1.18, "strut2", *GS[:2], GA, .20)],
            B=[(0, "b2_glance", *BLIE), (.50, "b2_push", *BLIE, .34), (.80, "r2a_turn", .60, .17, -90, .28), (1.06, "coil", .80, .17, 0, .30)]),
       z=dict(G=b2_Z), cling=dict(B=held("L", W0, -1, .52, TOPOFF), G=held("R", add(W0, (0, 0, -.038)), -1, .49) + [(.80, 9., "L", strutw(0))] + [(t, 9., "L", strutw(d)) for t, d in ((.90 + .03 * i, at_(b2_D, .90 + .03 * i)) for i in range(15))]),
       # Blue still hooks him loosely, then opens. A hand that is free closes to a small fist round nothing, it never becomes a flat fan
       strut=b2_D, fingers=[WRAP("B", "L", "G", "R", [[(0, .55), (.36, .50), (.48, .32), (.62, .95)], [(0, .62), (.36, .56), (.48, .36), (.62, 1)], [(0, .70), (.36, .62), (.48, .40), (.62, 1)], [(0, .85), (.38, .70), (.48, .45), (.62, 1)]]), WRAP("G", "R", "B", "L", [[(0, 1), (1, 1)]] * 3 + [[(0, 1.5), (.45, 1.1), (1, 1.1)]]), WRAP("G", "L", "strut", None, [(.74, .75), (.88, 1)])],
       hit=[b2_T1], fx=[FALLBITS(b2_T1, 14, (-.4, -.6, -1.0), size=1.3), dict(k="dust", t=b2_T1, at=(-.36, -.62, -.95), n=7, size=.6), DRIFT], focus="G", fstop=3.6, blur=.6),
    sh(10.35, "mem2", "track", push((3.50, .60, 1.05), (-.10, -.60, .76), 27, "from the front we see both faces and the empty space between them: once he ran past this same hand", by=.05),
       dict(G=[(-.5, "r2a_try", 0, 0, 0), (-.10, "r2a_up", 0, 0, 0, .34), (.26, "r2a_far", 0, 0, 0, .26), (.56, "r2a_down", 0, 0, 0, .34)], P=[(-1, "run", -3.95, -1.14, 0), (-.95, "run", 4.0, -1.14, 0, 2.9)]), later="further on in the same old race: Gold has fallen, Purple runs past",
       gait=dict(P="run"), eyes=dict(P=[(0, (.9, 0, .5)), (.42, (12, -.8, 1.5))]),
       fingers=[dict(who="G", hand="R", on=("P", "L"), k=[(0, .55), (.24, .38), (.46, .42), (.60, 1), (.9, .8)], free=1)], fx=[dict(k="motes", n=60, col="#fff0d0")], focus="G", fstop=5.),
    sh(16.2, "pass", "canyon", b6_with("P", "the others run to the prize and he runs to a person", [(0, (-4.5, .45, 1.50), (.9, .62, 1.05), 26), (.30, (-3.7, .42, 1.50), (.9, .52, 1.05), 25), (.65, (-2.7, .05, 1.45), (1.0, .05, 1.08), 26), (1, (-2.35, -.45, 1.42), (.9, -.02, 1.12), 27)]),   # always in front of him and between the ropes: they come past us, meet him on the WIDE plate with a metre of air between, and go away behind him to the gate
       dict(P=[(-1, "b6_focus", 25.94, -.87, 180), (-.95, "b6_focus", 2.70, .30, 180, 3.678)],
            B=[(-1, "b6_blue", 12.95, .41, 0), (-.95, "b6_blue", 22.13, 1.24, 0, 3.717)],
            R=[(-1, "b6_red", 14.10, .50, 0), (-.95, "b6_red", 23.97, .50, 0, 3.85)]), own_clips=[b6_RED, b6_BLUE],
       gait=dict(P="sprint", B="run", R="run"), eyelight=dict(P=1.4), eyes=dict(R=[(0, "P"), (.75, (40, -.5, 1.5))], B=[(.10, "P")]), strut=[(0, 6)], fx=[dict(k="trail", who="P", t=-1), DRIFT], focus="P", fstop=5.6, blur=.7),
]
