"""Part b1: the scenes open, wide, boots. Everything in ../shots.py can be used here as it is. New names begin with b1_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
# ---- Gold on the rope.   K = [(second, metres to the side, metres up or down from W0), ...]; N = the pose he goes into on each way between two keys (first one = where he starts)
def b1_w(K): return [(t, add(W0, (x, 0, z))) for t, x, z in K]
def b1_gold(K, N): return [(-.5, N[0], GR[0] + K[0][1], GR[1], -90)] + [(a[0], n, GR[0] + b[1], GR[1], -90, round(b[0] - a[0], 3)) for a, b, n in zip(K, K[1:], N[1:])]
# ---- Blue saws: the fist goes with the handle, so the knife never slides through his hand.   K = [(second, metres from the handle to the rope), ...]
def b1_hands(K): return held("R", [(t + .02, (round(-.085 - s, 4), -.215, .155)) for t, s in K]) + [(-1., 9., "L", (.335, .040, .562))]     # the left hand lies lower than in BHANDS: the rope runs through the fist
b1_K = dict(KNEES, **CALM)
def b1_B(**k): return P(**{**b1_K, **dict(curl=.3, hands=two((.22, .42, .55), (.515, -.10, .155)), el=[(-.3, .8, .2), (-.5, -.6, .4)]), **k})
def b1_G(left, fl, fr, **k): return P(**{**dict(hip=(-.02, -.02, .885), hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.5, .7), tilt=.04, **FEAR), **k})
b1_RF = dict(feet=two((.34, .14, 0), (-.04, -.16, 0)))
b1_PE = dict(el=[(-.25, .55, -.8), (-.2, .15, -1.)])     # Purple's far elbow hangs straight down, so the hand comes up to the rope from below
POSES = dict(
    b1_up=b1_G((-.08, .32, 1.92), (.24, .11, .22), (-.16, -.11, .10), nod=-.62, yaw=.05, side=.02),
    b1_up2=b1_G((.05, .25, 1.95), (-.14, .11, .12), (.22, -.11, .28), nod=-.66, side=-.03),
    b1_drop=b1_G((.18, .52, 1.66), (.34, .14, .42), (-.26, -.13, .30), nod=-.50, side=-.06),
    b1_catch=b1_G((-.02, .40, 1.86), (.08, .10, .08), (-.10, -.10, .07), nod=-.60, side=.04),
    b1_cout=b1_B(hip=(-.04, .01, .475), lean=.97, nod=-.60, tw=-.08), b1_cin=b1_B(hip=(.0, -.01, .465), lean=1.09, nod=-.62, tw=.08),
    b1_close=b1_B(hip=(.0, 0, .452), lean=1.20, nod=-1.02, tw=.08), b1_close2=b1_B(hip=(-.02, .01, .460), lean=1.14, nod=-.94, tw=-.05),
    b1_rtug=P(hip=(-.13, 0, .78), lean=.02, hands=two((.48, -.06, 1.05), (.22, -.16, 1.01)), nod=.02, yaw=.60, brow=-1., wide=1.2, **b1_RF),
    b1_rcry=P(hip=(-.05, 0, .79), lean=.24, curl=-.2, hands=two((.52, -.06, 1.06), (.26, -.16, 1.02)), nod=.0, yaw=.75, brow=-1.2, wide=1.3, **b1_RF),
    b1_rback=P(hip=(-.20, 0, .76), lean=-.30, hands=two((.46, -.06, 1.05), (.20, -.16, 1.01)), nod=-.18, yaw=.45, brow=-.9, wide=1.2, **b1_RF),
    b1_pdig=P(hip=(-.10, 0, .79), lean=-.08, hands=two((.50, .16, 1.03), (.32, .09, 1.02)), feet=two((.29, .16, .10), (-.06, -.16, 0)), toe=(-.40, 0), nod=.0, yaw=.50, brow=-.6, wide=1., **b1_PE),
    b1_pset=P(hip=(-.17, 0, .75), lean=-.16, hands=two((.48, .16, 1.00), (.30, .09, .99)), feet=two((.32, .16, 0), (-.06, -.16, 0)), toe=(-.08, 0), nod=.12, yaw=.55, brow=-.8, wide=.85, **b1_PE),
    b1_pheave=P(hip=(-.37, 0, .61), lean=-.60, hands=two((.24, .16, .94), (.06, .09, .93)), feet=two((.32, .16, 0), (-.06, -.16, 0)), toe=(-.22, -.06), nod=.32, yaw=.55, brow=-1.1, wide=.75, **b1_PE))
b1_free = A.FREE.update({"b1_up", "b1_up2", "b1_drop", "b1_catch"})     # only my own names: he is carried by his hand, nobody looks for ground under him
# ---- open: 1.145 is the burst of the first strand, on the second beat
b1_o = [(0, 0, 0), (.57, .05, 0), (1.145, -.03, 0), (1.32, -.04, -.17), (1.50, -.02, -.075), (1.70, .0, -.11), (2.30, .04, -.10)]
b1_os = [(-.15, .12), (.26, .25), (.573, .10), (.84, .26), (1.145, .07), (1.46, .09), (1.84, .22), (2.30, .13)]
# ---- wide: they pull together on the second beat (1.146), Gold comes up and the rock answers
b1_wk = [(0, .04, -.10), (.57, -.02, -.10), (1.15, .03, -.06), (1.46, .0, .06), (1.74, -.02, .015), (2.30, .02, .02)]
b1_ws = [(0, .13), (.573, .24), (1.146, .10), (1.72, .24), (2.30, .12)]
SHOTS = [
    sh(T["open"], "open", "cliff", push(*OPEN, "down the rope to Gold, so we feel how far it is", to=((.285, -1.70, 1.09), (.055, -.824, .303), 17.2), hand=.12),
       dict(B=[(0, "b_cut", *BR), (.01, "b1_cout", *BR, .27), (.28, "b1_cin", *BR, .30), (.58, "b1_cout", *BR, .27), (.86, "b1_close", *BR, .32), (1.48, "b1_close2", *BR, .40), (1.88, "b1_close", *BR, .42)],
            G=b1_gold(b1_o, ["b1_up", "b1_up2", "b1_up", "b1_drop", "b1_catch", "b1_up2", "b1_up"])), cling={"B": b1_hands(b1_os), "G": held("R", b1_w(b1_o))}, z={"G": rootz(b1_w(b1_o))},
       strands=[(0, 3), (1.145, 2)], knife=KNIFE, saw=b1_os, mouth={"G": [(0, (-.6, 1.2)), (1.0, (-.6, .8)), (1.2, (-.6, 1.4)), (2.2, (-.6, 1.1))], "B": (0, 0)}, fingers=FB + FG, crack=.05, hit=[1.145], hitk=.3,
       fx=[SN, dict(k="grit", t=1.145, at=(0, -.29, .12), n=9, wide=.05, dur=.12, size=.6), dict(k="grit", t=.25, at=(-.18, -.42, -.08), n=9, wide=.16, dur=1.5, size=.8)], fstop=9.),
    sh(T["wide"], "wide", "cliff", hold((2.6, -14.0, 1.4), (3.10, 0, .0), 35, "the whole danger in one quiet picture"),
       dict(B=BLUE()["act"], G=b1_gold(b1_wk, ["b1_up", "b1_up2", "b1_up", "b1_catch", "b1_up2", "b1_up"]), R=[(0, "b1_rback", *RR), (.22, "b1_rcry", *RR, .22), (1.10, "r_pull1", *RR, .34), (1.80, "b1_rcry", *RR, .40)], P=[(0, "p_pulling", *PR)]),
       cling={"B": b1_hands(b1_ws), "G": held("R", b1_w(b1_wk))}, z={"G": rootz(b1_w(b1_wk))},
       strands=[(0, 2)], knife=KNIFE, saw=b1_ws, mouth={"R": [(0, (-.4, .3)), (.36, (-.4, 1.4)), (1.15, (-.4, 1.2)), (1.35, (-.4, .3)), (1.85, (-.4, .4)), (2.1, (-.4, 1.3))], "G": (-.6, .9), "P": (-.5, 0), "B": (0, 0)}, fingers=FB + FG + FRP, crack=[(0, .28), (1.16, .28), (1.46, .40)], look="galefar",
       fx=[SNFAR, dict(k="grit", t=1.18, at=(1.7, -.35, .6), n=20, wide=.6, dur=.7, size=2.2), PUFF(1.2, (4.25, .45, 0), 1.6, 8), PUFF(1.25, (1.9, -.45, .25), 2.2, 8)], fstop=16.),
    sh(T["boots"], "boots", "cliff", push((4.90, -1.60, .32), (5.36, .98, .75), 25, "low at the boots, and we go back with his weight", to=((4.90, -1.50, .30), (5.72, .98, .73), 25), t=(.1, 1.), hand=.15),
       dict(R=[(0, "b1_rcry", *RR), (.50, "b1_rtug", *RR, .30), (.86, "b1_rcry", *RR, .30)], P=[(0, "b1_pdig", *PR), (.02, "b1_pset", *PR, .14), (.20, "b1_pheave", *PR, .95)]), strands=[(0, 2)], gz=-1.9, mouth={"R": [(0, (-.4, 1.2)), (.5, (-.5, .5))], "P": [(0, (-.5, .0)), (.7, (-.8, .12))]},
       fingers=[F("R", "L"), F("R", "R"), F("P", "L", "rope", [(0, .45), (.20, 1.)]), F("P", "R", "rope", [(0, .7), (.14, 1.)])], crack=.42,
       fx=[SN, PUFF(.12, (5.25, .72, .02), 1.3, 12), dict(k="grit", t=.11, at=(5.24, .74, .06), n=14, wide=.10, dur=.12, size=.9), PUFF(.62, (5.30, .72, .02), 1.0, 8)]),
]
