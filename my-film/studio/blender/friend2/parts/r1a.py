"""Part r1a: the scenes wide, boots, he. Everything in ../shots.py can be used here as it is. New names begin with r1a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    sh(T["wide"], "wide", "cliff", hold((2.6, -14.0, 1.4), (3.10, 0, .0), 35, "the whole danger in one quiet picture"),
       dict(B=[(0, "b1_cout", *BR), (.02, "b1_cin", *BR, .50), (.573, "b1_cout", *BR, .50), (1.146, "b1_cin", *BR, .50), (1.72, "b1_cout", *BR, .50)], G=b1_gold(b1_wk, ["b1_up", "b1_up2", "b1_up", "b1_catch", "b1_up2", "b1_up"]), R=[(0, "b1_rback", *RR), (.22, "b1_rcry", *RR, .22), (1.10, "r_pull1", *RR, .34), (1.80, "b1_rcry", *RR, .40)], P=[(0, "p_pulling", *PR)]),
       cling={"B": b1_hands(b1_ws), "G": held("R", b1_w(b1_wk))}, z={"G": rootz(b1_w(b1_wk))},
       strands=[(0, 2)], knife=KNIFE, saw=b1_ws, mouth={"R": [(0, (-.4, .3)), (.36, (-.4, 1.4)), (1.15, (-.4, 1.2)), (1.35, (-.4, .3)), (1.85, (-.4, .4)), (2.1, (-.4, 1.3))], "G": (-.6, .9), "P": (-.5, 0), "B": (0, 0)}, fingers=FB + FG + FRP, crack=[(0, .28), (1.16, .28), (1.46, .40)], look="galefar",
       fx=[SNFAR, dict(k="grit", t=1.18, at=(1.7, -.35, .6), n=20, wide=.6, dur=.7, size=2.2), PUFF(1.2, (4.25, .45, 0), 1.6, 8), PUFF(1.25, (1.9, -.45, .25), 2.2, 8)], fstop=16.),
    sh(T["boots"], "boots", "cliff", hold((4.42, -2.15, .31), (5.12, .85, .80), 21, "low at the boots: both pull, but only Purple's weight moves"),
       dict(R=[(0, "b1_rcry", *RR), (.50, "b1_rtug", *RR, .30), (.86, "b1_rcry", *RR, .30)], P=[(0, "b1_pdig", *PR), (.02, "b1_pset", *PR, .14), (.20, "b1_pheave", *PR, .95)]), strands=[(0, 2)], gz=-1.9, mouth={"R": [(0, (-.4, 1.2)), (.5, (-.5, .5))], "P": [(0, (-.5, .0)), (.7, (-.8, .12))]},
       fingers=[F("R", "L"), F("R", "R"), F("P", "L", "rope", [(0, .45), (.20, 1.)]), F("P", "R", "rope", [(0, .7), (.14, 1.)])], crack=.42,
       fx=[SN, PUFF(.12, (5.25, .72, .02), 1.3, 12), dict(k="grit", t=.11, at=(5.24, .74, .06), n=14, wide=.10, dur=.12, size=.9), PUFF(.62, (5.30, .72, .02), 1.0, 8)]),
    sh(T["he"], "he", "cliff", travel([(0, (.20, -1.06, -2.08), (-.10, -.40, -.68), 38), (1, (.50, -1.06, -2.08), (.09, -.40, -.68), 38)], "we hang where Gold hangs and swing with him: Blue looks past us", hand=.1),
       dict(B=BLUE()["act"], G=G((0, "g_hope", -.10), (.02, "g_breath", .18, 1.1))), eyes={"B": [(0, b3_FOG)]}, cling={"B": b3_HEHAND + BHANDS[1:], "G": held("R", b3_HESWING)}, z={"G": rootz([(0, WTOP)])}, strands=[(0, 1)], knife=KNIFE, saw=b3_HESAW, mouth={"B": (0, 0), "G": (-.5, .3)}, fingers=FB + FG, crack=1., sink=.045, fstop=8.),
]
