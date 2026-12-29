"""Part b8: the scenes page2, snow, white, throw, swing. Everything in ../shots.py can be used here as it is. New names begin with b8_ . See studio/tools/parts.py."""
import math
from storykit import P, PO, sym
from cinema import *
def b8_P(**k): return P(**{"feet": [(.02, .13, 0), (-.02, -.13, 0)], "hip": (0, 0, .885), **k})
# ------------------------------------------------------------------ page2: the pencil finishes its line and goes away from the page
b8_TIP = [(-1, (.250, .325, .0)), (.12, (.250, .325, .0)), (.75, (.248, .205, .0)), (.92, (.235, .190, .030)), (1.45, (.120, .150, .035)), (1.75, (.118, .150, .010)), (1.95, (.120, .150, .035)), (9, (.120, .150, .035))]      # x, y in the room, height over the paper
def b8_line(K, x):
    for (a, p), (b, q) in zip(K, K[1:]):
        if x <= b: u = ss(clamp((x - a) / (b - a))); return tuple(mix(m, n, u) for m, n in zip(p, q))
    return K[-1][1]
def b8_tip(t): x, y, h = b8_line(b8_TIP, t); return x, y, .641 + (x - .17) * .123 + h
def b8_pen(t): x, y, z = b8_tip(t); return x - .064, y - .010, z + .025                                  # middle of the pencil, it leans back over the hand
def b8_wrist(t): x, y, z = b8_tip(t); return (x - .125 + .30) / .63, (y - .030 - .35) / .63, (z + .052 - .02) / .63
def b8_writer(t): w = b8_wrist(t); far = clamp((w[0] - .45) / .22); return P(hip=(0, 0, .56), feet=A.SEAT, lean=mix(.13, .27, far), tw=.12 * far, curl=.4, nod=mix(.44, .24, far) + .02 * math.sin(t * 3), hands=[(.42, .34, .86), w], el=[(-.5, .8, -.5), (-.3, -.7, -.6)])
b8_PENCIL = [(0, (*b8_pen(0), 0, 111, 9))] + [(round(.05 * i, 3), (*b8_pen(.05 * i), 0, 111, 9)) for i in range(1, 60)]
# ------------------------------------------------------------------ snow, white
b8_LIE = dict(hip=(0, 0, .13), lean=-1.50)
b8_wide = P(**b8_LIE, feet=sym(.74, .30, .02), hands=sym(-.36, .60, .06), el=[(0, 1, .1), (0, -1, .1)])
b8_up = P(**b8_LIE, feet=sym(.78, .20, .02), nod=.04, hands=sym(-.72, .54, .06), el=[(.3, 1, .1), (.3, -1, .1)])
b8_down = P(**b8_LIE, feet=sym(.72, .36, .02), nod=-.03, hands=sym(-.06, .52, .06), el=[(-.3, 1, .1), (-.3, -1, .1)])
b8_cosy = P(**b8_LIE, feet=[(.44, .13, .02), (.78, -.10, .02)], nod=.22, hands=sym(-.70, .13, .10), el=[(0, 1, .05), (0, -1, .05)])
b8_cosy1 = P(**{**b8_LIE, "hip": (0, 0, .135)}, feet=[(.44, .13, .02), (.78, -.10, .02)], toe=(0, .25), nod=.27, tilt=.06, hands=sym(-.70, .13, .10), el=[(0, 1, .05), (0, -1, .05)])
b8_CO = dict(el=[(-.2, .7, -.9), (-.2, -.7, -.9)])
b8_st0 = P(**b8_CO, hip=(0, .02, .90), lean=.18, curl=.9, nod=.12, hands=sym(.22, .05, 1.42), feet=[(.02, .10, 0), (.05, -.10, .17)])
b8_st1 = P(**b8_CO, hip=(0, -.02, .90), lean=.15, curl=.8, nod=.08, hands=sym(.22, .05, 1.43), feet=[(.05, .10, .17), (.02, -.10, 0)])
b8_wr0 = P(lean=.12, curl=.7, nod=.44, hands=[(.34, .15, 1.02), (.37, -.09, 1.08)], el=b8_CO["el"], feet=[(.02, .09, 0), (-.02, -.09, 0)])
b8_wr1 = P(lean=.13, curl=.75, nod=.45, hands=[(.34, .15, 1.02), (.39, -.03, 1.09)], el=b8_CO["el"], feet=[(.02, .09, 0), (-.02, -.09, 0)])
b8_CLIPS = dict(b8_page=("once", 8, [(i / 30, b8_writer(i / 30 - 1), "l") for i in range(181)]),
    b8_angel=("loop", 1.9, [(0, b8_wide, "s"), (.45, b8_up, "s"), (1.40, b8_down, "s"), (1.9, b8_wide, "s")]),
    b8_rest=_shk(b8_cosy, b8_cosy1, .7), b8_stamp=_shk(b8_st0, b8_st1, .46), b8_write=_shk(b8_wr0, b8_wr1, .28))
b8_reg = [A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b8_CLIPS.items()}), A.CLIPS.update(b8_CLIPS), SMO.BUSY.update(b8_CLIPS), A.LOW.update({"b8_angel", "b8_rest", "b8_wide", "b8_cosy"})]
b8_JK = (-.60, .15, 180)
b8_ARM = (-.644, .046, .655, 90, 8, 0)                                   # the closed notebook under her left arm
# ------------------------------------------------------------------ throw, swing
b8_YK, b8_JT, b8_SW = (-1.5, .2, 36), (1.5, 2.35, 216), (5.90, .66, 6)
POSES = dict(b8_wide=b8_wide, b8_cosy=b8_cosy, b8_wr0=b8_wr0,
    b8_hug=b8_P(lean=.14, curl=.9, nod=.20, hands=[(.20, .04, 1.12), (.17, .06, 1.24)], el=[(-.3, .8, -.5), (-.3, -.8, -.5)]),
    b8_calm=b8_P(lean=.0, nod=-.02, hands=[(.05, .20, .80), (.12, -.21, .82)], feet=A.STEP),
    b8_jolt=b8_P(hip=(-.05, 0, .88), lean=-.14, nod=.10, hands=[(.10, .24, .84), (.16, -.25, .86)], feet=A.STEP),
    b8_after=b8_P(lean=.04, nod=-.12, hands=[(.05, .20, .82), (.14, -.19, .86)], feet=A.STEP),
    b8_glad=b8_P(lean=-.04, nod=-.05, hands=[(.14, .30, 1.36), (.16, -.30, 1.40)], feet=A.STEP),
    b8_above=b8_P(lean=-.10, nod=-.50, hands=[(.14, .26, 1.06), (.16, -.26, 1.10)], feet=A.STEP),
    b8_offer=b8_P(lean=.06, nod=.02, hands=[(.40, .12, 1.12), (.05, -.19, .80)]),
    b8_offer1=b8_P(hip=(.03, .02, .885), lean=.12, nod=-.04, hands=[(.50, .11, 1.19), (.02, -.20, .81)]),
    b8_behind=b8_P(hip=(0, -.02, .885), lean=.02, nod=-.02, yaw=1.15, tw=.32, hands=[(.34, .16, 1.06), (.06, -.19, .80)]),
    b8_lower=b8_P(lean=.05, curl=.5, nod=.24, hands=[(.18, .19, .84), (.05, -.19, .79)]),
    b8_sunk=b8_P(hip=(-.02, 0, .875), lean=.09, curl=1.1, nod=.50, hands=[(.09, .18, .77), (.07, -.18, .77)]))
BUSY = {"b8_wide", "b8_cosy", "b8_wr0", "b8_hug", "b8_calm", "b8_jolt", "b8_after", "b8_glad", "b8_above", "b8_offer", "b8_offer1", "b8_behind", "b8_lower", "b8_sunk"}
b8_burst = lambda t, at, k: [dict(k="dust", t=t, at=at, size=k, col="#f6f9ff", n=12), dict(k="shards", t=t, at=at, size=.8 * k, col="#eef4ff", n=12, v=(-.3, -.3, 1.4))]
SHOTS = [
    sh(sec(113.8), "page2", "kitchen", push((.02, .34, 1.32), (.17, .35, .63), 36, "the same page as before, with the opposite title", by=.12), dict(JK=[st("b8_page", -.30, .35, 0)]), look="kitthin", show=("stool",), z=dict(JK=.02), lay=dict(nbback=[(0, (.17, .35, .62, 0, -7, 0))], pencil=b8_PENCIL), size=dict(pencil=KID), fstop=5.6),
    sh(word("s19", None, -.1), "snow", "garden", push(*C_SNOW, "comfortable where nobody should be comfortable", to=((-1.75, -.55, 4.0), (-1.75, .18, .05), 40)),
       dict(YK=[st("b8_angel", -2.0, .0, -90)], JK=[st("stand", 1.35, .15, 180), (.20, "stand", *b8_JK, 1.75), (1.98, "b8_hug", *b8_JK, .30)]), look="white", hold=dict(nbclosed=[(0, ("JK", "hangL", RX(.3)))]), size=dict(nbclosed=KID), fx=[snow(70), breath("JK", .8)]),
    sh(word("s19", "It's", -.1), "white", "garden", hold((-3.95, -2.25, 1.05), (-1.42, .14, .62), 54, "one feels the winter, the other only sees it"),
       dict(YK=[st("b8_wide", -2.0, .0, -90), (.25, "b8_cosy", -2.0, .0, -90, .85), (1.15, "b8_rest", -2.0, .0, -90, .1)], JK=[st("b8_stamp", *b8_JK), (1.16, "b8_wr0", *b8_JK, .30), (1.50, "b8_write", *b8_JK, .1)]), look="white",
       eyes=dict(JK=[(0, (-2.0, .3, .2)), (1.2, (-1.1, .15, .55))]), lay=dict(nbclosed=[(0, b8_ARM), (1.14, b8_ARM), (1.34, (-.84, .14, .68, 0, 30, 180)), (1.342, (-.84, .14, -50, 0, 30, 180))]),
       hold=dict(nbback=[(0, AWAY), (1.34, ("JK", "both", NB))], pencil=[(0, AWAY), (1.34, ("JK", "R", PENCIL))]), size=dict(nbclosed=KID, nbback=KID, pencil=KID), fx=[snow(70), breath("JK", .6)]),
    sh(word("s20", None, -.1), "throw", "garden", hold((-.90, -2.75, 1.0), (-.30, 1.66, 1.33), 37, "he wins, and she is the one who gets the snow"),
       dict(YK=[st("b8_calm", *b8_YK), (.11, "b8_jolt", *b8_YK, .09), (.21, "b8_calm", *b8_YK, .14), (.36, "k_throw0", *b8_YK, .30), (.71, "k_throw1", *b8_YK, .12), (1.02, "b8_after", *b8_YK, .45)],
            JK=[st("k_throw1", *b8_JT), (.08, "k_throw0", *b8_JT, .20), (.30, "k_throw1", *b8_JT, .10), (.58, "b8_glad", *b8_JT, .22), (.98, "b8_above", *b8_JT, .14), (1.20, "cower", *b8_JT, .18)]), look="white", show=("treesnow",),
       hold=dict(snowball1=[(-.2, (1.2, 2.1, 1.0)), (-.16, (-1.40, .24, .80), .27, .1), (.11, AWAY)], snowball2=[(0, AWAY), (.12, ("JK", "hangR", TR((0, 0, .08)))), (.37, (-1.48, .24, 1.14), .19, .10), (.56, AWAY)],
                 snowball=[(0, ("YK", "hangR", TR((.02, 0, -.08)))), (.40, ("YK", "hangR", TR((-.02, 0, .09))), .2), (.78, (1.35, 2.65, 2.85), .20, .12), (.98, AWAY)], snowball3=[(0, AWAY), (1.62, ("JK", "head", TR((0, 0, .24))))]),
       size=dict(snowball=.8, snowball1=.75, snowball2=.75, snowball3=1.5), swap=[(.98, "treesnow", "nothing")], hit=[1.45], hitk=.35,
       fx=[*b8_burst(.10, (-1.38, .22, .80), .45), *b8_burst(.56, (-1.48, .20, 1.14), .5), dict(k="dust", t=.97, at=(1.35, 2.65, 2.9), size=1.3, col="#f6f9ff", n=16), dict(k="heap", t=.98, at=(1.5, 2.55, 2.2)), dict(k="heap", t=1.04, at=(1.4, 2.35, 2.0), size=.8), dict(k="dust", t=1.55, at=(1.5, 2.1, .7), size=1.4, col="#f6f9ff", n=16), snow(50)]),
    sh(word("s20", "You", -.1, 1), "swing", "garden", push((4.50, -2.10, 1.05), (6.62, .85, .92), 40, "nobody asks him any more, and the picture gets empty", to=((4.40, -4.70, 1.60), (6.45, .80, .85), 41), t=(.12, 1.), _n="pull"),
       dict(YK=[st("b8_offer", *b8_SW), (.35, "b8_offer1", *b8_SW, .7), (1.45, "b8_behind", *b8_SW, .55), (2.35, "b8_offer", *b8_SW, .5), (3.0, "b8_lower", *b8_SW, .7), (3.75, "b8_sunk", *b8_SW, .8)]), look="white", show=("prints",), swing=[(0, 1), (4.6, .03)],
       hold=dict(snowball=[(0, ("YK", "hangL", TR((.05, 0, .09)))), (3.05, ("YK", "hangL", TR((.03, 0, -.09))), .5), (3.72, (6.02, .79, .05), .26)]), size=dict(snowball=.8), fx=[snow(60), breath("YK", 1.5), dict(k="dust", t=3.97, at=(6.02, .79, .02), size=.3, col="#f6f9ff", n=8)]),
]
