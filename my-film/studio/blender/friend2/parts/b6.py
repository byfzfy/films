"""Part b6: the scenes climb, lamp. Everything in ../shots.py can be used here as it is. New names begin with b6_ . See studio/tools/parts.py."""
import math, random
import motion
from storykit import P, PO, sym
from cinema import *

# ------------------------------------------------------------------ climb: every hand and every boot has its own step in the wall
def b6_marks():
    """the steps world.scrapes() kicked into the wall, lowest first: (side, x, height). Same dice, same order. side 0 = Blue's left while he faces the wall"""
    R = random.Random(9); z, i, O = EDGE_Z - .35, 0, []
    while z > .30:
        s = 1 if i % 2 else -1; X = -1.15 + s * .16 + R.uniform(-.05, .05); R.uniform(.22, .34); R.uniform(-.03, .03); O.append((0 if s < 0 else 1, round(X, 4), round(z, 4))); z -= R.uniform(.34, .46); i += 1
    return O[::-1]
b6_M = b6_marks()
b6_X, b6_Y = -1.15, -.46                                     # Blue's root while he hangs on the wall
def b6_foot(n, Z): return (-.14 - b6_Y, b6_X - b6_M[n][1], round(b6_M[n][2] + .08 - Z, 4))   # boot on step n, in his own directions, when his root is at height Z
def b6_Z(n): return round(b6_M[n][2] - .06, 4)                # his root when the boot has just found step n
def b6_on(n, **k):
    """he stands with one boot on step n, the other one still on step n + 1. (motion.relax adds .04 to the hips)"""
    a, b = b6_foot(n, b6_Z(n)), b6_foot(n + 1, b6_Z(n)); l = b6_M[n][0] == 0
    return P(**{**dict(hip=(.04, .02 if l else -.02, .82), lean=.03, nod=.05, hands=[(.39, .20, 1.45), (.39, -.18, 1.45)], feet=[a, b] if l else [b, a], toe=(.2, .2), **CALM), **k})
#            sets off, how long, pose, height of the root at the end, the pose of the plan that lies under the next move (same hips)
b6_MOVES = [(-.13, .36, "b6_s2", b6_Z(2), "b_climb0"), (.24, .36, "b6_s1", b6_Z(1), "b_climb1"), (.61, .36, "b6_s0", b6_Z(0), "b_climb0"), (.98, .24, "b6_feel", .30, "b_climb0"), (1.225, .207, "b6_touch", 0., "b_climb0"), (1.45, .268, "b6_both", 0., None)]
b6_ZK = [(-.5, b6_Z(3))] + [q for (a, d, n, z, f), z0 in zip(b6_MOVES, [b6_Z(3)] + [m[3] for m in b6_MOVES]) for q in ((a, z0), (round(a + d, 3), z))]
b6_ACT = [(-.5, "b6_s3", b6_X, b6_Y, 90), (-.1301, "b_climb1", b6_X, b6_Y, 90, 1e6)] + [q for i, (a, d, n, z, f) in enumerate(b6_MOVES) for q in [(a, n, b6_X, b6_Y, 90, d)] + ([(round(b6_MOVES[i + 1][0] - .0001, 4), f, b6_X, b6_Y, 90, 1e6)] if f else [])]
def b6_grip(n): return (b6_M[n][1] + (.12 if b6_M[n][0] else -.12), -.11, b6_M[n][2] + .13)     # wrist when the hand lies on the outer end of step n, beside his head and not behind it
def b6_climbhand(hand, K, t1, step=.05):
    """cling along [(second, point, how far away from the wall in the middle of the way there)]"""
    def at(t):
        for (a, p, _), (b, q, w) in zip(K, K[1:]):
            if a <= t < b: u = (t - a) / (b - a); e = ease(u); return (p[0] + (q[0] - p[0]) * e + (1.5 * w * math.sin(math.pi * u) if hand == "R" else -1.5 * w * math.sin(math.pi * u)), p[1] + (q[1] - p[1]) * e - w * math.sin(math.pi * u), p[2] + (q[2] - p[2]) * e)
        return K[0][1] if t < K[0][0] else K[-1][1]
    n = math.ceil((t1 + .2) / step); T_ = [round(-.2 + i * step, 3) for i in range(n)]; return [(t, t1 if t == T_[-1] else t + .30, hand, at(t + .03)) for t in T_]
b6_LH = b6_climbhand("L", [(-1., b6_grip(6), 0), (.33, b6_grip(6), 0), (.64, b6_grip(4), .10), (1.0, b6_grip(4), 0), (1.26, b6_grip(2), .10), (1.56, b6_grip(2), 0), (1.76, (-1.40, -.43, .65), .06)], 1.78)
b6_RH = b6_climbhand("R", [(-1., b6_grip(7), 0), (-.04, b6_grip(7), 0), (.27, b6_grip(5), .10), (.70, b6_grip(5), 0), (1.01, b6_grip(3), .10), (1.33, b6_grip(3), 0), (1.53, b6_grip(1), .08), (1.64, b6_grip(1), 0), (1.80, (-.89, -.43, .65), .05)], 1.82)
b6_GEYES = [(round(i * .12, 2), (-1.15, -1.0, round(at_(b6_ZK, i * .12) + 1.6, 3))) for i in range(16)] + [(1.95, (-1.02, -.95, 1.45))]     # Gold's look comes down the wall with him
b6_CRUMBS = [dict(k="grit", t=t, at=(b6_M[n][1], -.10, b6_M[n][2] + .04), n=7, wide=.09, dur=.18, size=1.) for t, n in ((.23, 2), (.60, 1), (.97, 0), (1.22, 0))]

# ------------------------------------------------------------------ lamp
b6_BK = (-1.12, -.42, -12)                                     # Blue on one knee, a little towards us
b6_WIPE = [(-1., (-.72, -.27, .455)), (.02, (-.72, -.27, .455)), (.14, (-.665, -.45, .435)), (.28, (-.565, -.445, .425)), (.38, (-.53, -.42, .50)), (.55, (-.635, -.338, .474)), (.65, (-.635, -.338, .474)), (.90, (-.62, -.38, .64)), (1.15, (-.60, -.42, .82))]

POSES = dict(
    b6_s3=b6_on(3), b6_s2=b6_on(2), b6_s1=b6_on(1), b6_s0=b6_on(0),
    b6_feel=P(hip=(.04, .02, .82), lean=.06, nod=.05, hands=[(.39, .20, 1.3), (.39, -.18, 1.5)], feet=[b6_foot(0, .30), (.26, -.15, .10)], toe=(.2, .65), **CALM),
    b6_touch=P(hip=(.02, -.02, .78), lean=.10, nod=.08, hands=[(.35, .30, 1.45), (.10, -.24, .80)], feet=[(.26, .18, .34), (.08, -.14, 0)], toe=(.5, 0), **CALM),
    b6_both=P(hip=(-.02, 0, .77), lean=.14, nod=.05, hands=[(.05, .25, .65), (.04, -.26, .65)], feet=[(.03, .14, 0), (.08, -.14, 0)], **CALM),
    b6_turn=P(hip=(0, 0, .87), lean=.05, hands=[(.10, .21, .84), (.05, -.23, .81)], feet=[(.03, .14, 0), (-.03, -.14, 0)], **CALM),
    b6_bow=P(hip=(-.08, 0, .78), lean=.42, curl=.3, hands=[(.34, .18, .74), (.08, -.25, .74)], feet=[(.03, .14, 0), (-.03, -.14, 0)], **CALM),
    b6_wait=P(hip=(-.01, .01, .87), lean=-.06, hands=[(.05, .22, .82), (.32, -.10, 1.14)], feet=[(.02, .19, 0), (-.02, -.19, 0)], brow=.7, wide=1.2),
    b6_wait2=P(hip=(.01, -.02, .865), lean=.0, curl=.2, hands=[(.08, .21, .82), (.30, -.12, 1.08)], feet=[(.02, .19, 0), (-.02, -.19, 0)], brow=.6, wide=1.15),
    b6_give=P(hip=(-.14, 0, .64), lean=.36, curl=.8, hands=[(.20, .26, .58), (.28, -.20, .80)], feet=[(.02, .19, 0), (-.02, -.19, 0)], brow=.75, wide=1.1),
    b6_kneel0=P(hip=(-.06, 0, .49), lean=.48, curl=.4, hands=[(.44, .24, .46), (.06, -.26, .52)], feet=[(.17, .13, 0), (-.42, -.12, .02)], toe=(0, .9), **CALM),
    b6_kneel1=P(hip=(-.05, -.01, .485), lean=.58, curl=.5, tw=-.12, hands=[(.56, .10, .46), (.06, -.26, .52)], feet=[(.17, .13, 0), (-.42, -.12, .02)], toe=(0, .9), **CALM),
    b6_take=P(hip=(-.05, 0, .46), lean=.55, curl=.4, hands=[(.50, .19, .47), (.05, -.26, .50)], feet=[(.17, .13, 0), (-.42, -.12, .02)], toe=(0, .9), **CALM),
    b6_rise=P(hip=(-.01, .01, .69), lean=.24, curl=.2, hands=[(.55, .12, .80), (.02, -.26, .64)], feet=[(.17, .13, 0), (-.40, -.12, .02)], toe=(0, .95), brow=.25, wide=.95),
    b6_sit0=P(hip=(-.05, 0, .15), feet=[(.34, .16, 0), (.25, -.16, 0)], hands=[(-.12, .30, .05), (.20, -.18, .44)], lean=.0, curl=.7, brow=.5, wide=1.05),
    b6_sit1=P(hip=(-.05, 0, .15), feet=[(.34, .16, 0), (.25, -.16, 0)], hands=[(-.12, .30, .05), (.22, -.17, .43)], lean=-.10, curl=.3, brow=.65, wide=1.15))

SHOTS = [
    sh(T["climb"], "climb", "ledge", hold((-.95, -4.60, 1.15), (-.42, -.35, 1.54), 35, "we wait with Gold while he climbs down without a word"),
       dict(G=[(0, "b6_wait", *GOLDL, 172), (.35, "b6_wait2", *GOLDL, 172, .9), (1.80, "b6_give", *GOLDL, 172, .60)], B=b6_ACT + [(1.76, "b6_turn", -1.13, -.46, 12, .38), (2.14, "b6_bow", -1.13, -.46, 12, .42)]),
       z={"B": b6_ZK}, cling={"B": b6_LH + b6_RH}, eyes={"G": b6_GEYES, "B": [(1.62, (.20, -.80, 1.5)), (2.08, (*LAMP, .3))]}, knife=(-.5, -.2, -1, 0, -1, 0), piece=[(0, (.17, 1., 1.))], hold=ONFLOOR, lit=LIT, lampsnow=.8,
       mouth={"B": (0, 0), "G": [(0, (-.3, .35)), (1.4, (-.2, .2)), (1.9, (.1, .15))]}, fingers=[F("G", "R"), F("B", "R", "knife"), F("B", "L", (1, 0, 0), [(0, .85), (1.56, .85), (1.64, 0.)])],
       fx=[SNSOFT, dict(k="puff", t=-.30, at=(-1.15, -.75, 3.45), size=2.6, n=12, dur=1.9), *b6_CRUMBS, PUFF(1.42, (-1.02, -.44, 0), 1.0, 8), PUFF(1.70, (-1.26, -.44, 0), .8, 6)], fstop=8.),
    sh(T["lamp"], "lamp", "ledge", push((-.42, -3.25, .92), (-.42, -.42, .64), 35, "nearer to the only warm thing in the storm", by=.08),
       dict(G=[(0, "b6_sit0", .04, -.50, 188), (.62, "b6_sit1", .04, -.50, 188, .5)], B=[(0, "b6_kneel0", *b6_BK), (.02, "b6_kneel1", *b6_BK, .30), (.38, "b6_take", *b6_BK, .22), (.64, "b6_rise", *b6_BK, .50)]),
       cling={"B": held("L", b6_WIPE[1:], step=.04)}, eyes={"G": [(0, (-.62, -.68, .42)), (.80, (-.62, -.70, .62)), (.95, (-.80, -.75, 1.25))], "B": [(0, (-.50, -.62, .58)), (.78, (.08, -.68, .95))]},
       knife=(-.75, -.1, -.6, 0, -1, 0), hold={"beacon": [(0, LAMPAT), (.616, ("B", "hangL"), .08)]}, lit=LIT, lampsnow=[(0, .8), (.10, .7), (.32, 0.)], mouth={"B": [(0, (.1, 0)), (.75, (.15, 0)), (1.05, (.45, 0))], "G": [(0, (0, .12)), (.8, (.05, .1)), (1.1, (.35, .15))]},
       fingers=[F("B", "R", "knife"), F("B", "L", "lamp", [(.51, 0.), (.57, 1.)])], fx=[SNSOFT, PUFF(.12, (-.56, -.46, .32), .7, 7), dict(k="grit", t=.08, at=(-.55, -.46, .34), n=12, wide=.08, dur=.26, size=1.2)]),
]
