"""Part r1p: the scenes knock, farlight, pushup, slip. Everything in ../shots.py can be used here as it is. New names begin with r1p_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
import math
# he swims with the LEFT arm (camera side) and holds her with the right one: every pull and every kick can be seen, and she swings behind it
def r1p_go(t): return .10 * math.sin(2 * math.pi * (.12 + t / 1.25 - .47))
def r1p_carry(t):
    n = .12 + t / 1.25; f = 4 * math.pi * n; go, lean, R, feet, toe = r1p_go(t), 1.08 + .07 * math.sin(f / 2 + .6), b24_pull(n % 1), [], []; hip = (go, 0, .92 + .025 * math.sin(f / 2))
    for sy, o in ((1, 0.), (-1, math.pi)): q = f + o; tt = 2.0 + .30 * math.sin(q); toe.append(tt); feet.append(b24_leg(sy, 34 + 23 * math.cos(q), .80 - .10 * max(0., math.cos(q - 1.25 * math.pi)) ** 2, tt, hip, lean))
    return P(hip=hip, lean=lean, curl=.15, nod=-.60 - .12 * math.sin(2 * math.pi * n), tw=.20 * math.sin(2 * math.pi * (n + .30)), hands=[(R[0] + go, R[1], R[2]), (.27 + go, -.49, .84)], el=[(-.05, 1, .12), (-.3, -1, .25)], feet=feet, toe=tuple(toe))
def r1p_borne(t):
    w = 2 * math.pi * t / 1.25; s, c = math.sin(w - .9), math.cos(w - .4); return P(hip=(r1p_go(t) / .95, 0, .92), lean=.98 + .07 * s, curl=.45 + .15 * c, nod=.12 + .12 * s, tilt=-.10, hands=[(-.02 + .12 * s, .18, .74 + .05 * c), (.08 + .10 * c, -.20, .68 + .04 * s)], el=[(-.95, .25, -.3), (-.95, -.25, -.3)], feet=[(-.66, .10, .46 + .12 * s), (-.61, -.10, .38 + .11 * c)], toe=(1.3, 1.3))
r1p_CLIPS = dict(r1p_swim=b24_clip(r1p_carry), r1p_towed=b24_clip(r1p_borne))
r1p_reg = [A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in r1p_CLIPS.items()}), A.CLIPS.update(r1p_CLIPS), A.AIRY.update(r1p_CLIPS), SMO.BUSY.update(r1p_CLIPS)]
SHOTS = [
    sh(word("s49", None, -.1), "knock", "under", hold((11.45, -2.45, 1.72), (9.78, .05, 2.42), 43, "the same fist that broke everything breaks nothing"),
       dict(Y=b24_way("b24_knock", (-1, 9.9, 0, 0)), J=b24_way("b24_held", (-1, 10.46, .11, 180))), soft=1.5, later="he has brought her up to the ice",
       z=dict(Y=[(0, .90), (.15, .95), (.42, .88), (.82, .89), (.96, .95), (1.25, .93), (1.6, .95)], J=[(0, .92), (.18, .96), (.48, .89), (.85, .90), (1.0, .96), (1.3, .94), (1.65, .96)]), hit=[.14, .95], hitk=.45, lay=dict(slab1=[(0, (9.95, .25, 3.195, 0, 0, 20))], slab2=[(0, (8.1, 1.0, 3.11, 0, 0, 100))], slab3=[(0, (11.6, 1.3, 3.12, 0, 0, 200))]), size=dict(slab1=2.5, slab2=1.8, slab3=1.9), glove=dict(Y=0), hatoff=dict(J=1), frost=1, ache=.3, fingers=dict(Y="grip"),
       fx=[drift(v=.5), dict(k="ring", t=.14, at=(9.98, -.20, 2.92), size=.35, flat=1, col="#9fd0e8", dur=.6), dict(k="ring", t=.95, at=(9.98, -.20, 2.92), size=.28, flat=1, col="#9fd0e8", dur=.6), bub((9.98, -.22, 2.75), 8, t=.14), bub((9.98, -.22, 2.75), 7, t=.95), bub((10.05, -.1, 2.5), 8, t=1.45)]),
    sh(sec(335.5), "farlight", "under", hold((5.55, -4.6, 1.10), (5.30, .6, 1.72), 40, "the only light is far, and he has two people to carry"), later="he gives up on the ice and swims back toward the light",
       act=dict(Y=b24_way("r1p_swim", (-1, 8.55, .02, 165), (-.9, 4.10, 1.21, 165, 3.7)), J=b24_way("r1p_towed", (-1, 8.56, .287, 165), (-.9, 4.11, 1.477, 165, 3.7))), look=("underdark", "underlight", .9, 2.8), soft=1.4,
       z=dict(Y=[(0, .62), (2.7, 1.0)], J=[(0, .38), (2.7, .76)]), glove=dict(Y=0), hatoff=dict(J=1), frost=1, ache=.3, fx=[drift(v=.5), bub((6.9, .4, 1.9), 10, t=.3), bub((5.3, .8, 2.1), 10, t=1.5)]),
    sh(sec(338), "pushup", "lake", push((1.95, -2.55, .72), (1.25, 0, .14), 40, "she comes out first, that was the whole point: we go along with her", to=((2.20, -2.30, .66), (1.74, .02, .12), 39), t=(.1, .85)), dict(
        Y=[st("b25_ya", .06, 0, 0), (.12, "b25_yb", .42, 0, 0, .50), (.68, "b25_yc", .00, 0, 0, .42), (1.25, "b25_yd", .44, 0, 0, .45), (1.85, "b25_yhang", .60, 0, 0, .7)],
        J=[st("b25_j0", .66, 0, 0), (.12, "b25_j1", 1.06, 0, 0, .50), (.72, "b25_j2", 1.28, 0, 0, .42), (1.25, "u_hand", 1.95, 0, 0, .45), (1.72, "b25_side", 2.30, .10, 10, .50), (2.26, "b25_side1", 2.30, .10, 10, .14), (2.42, "b25_side", 2.30, .10, 10, .28), (2.74, "b25_side1", 2.30, .10, 10, .14)]), look="lakelow",
        z=dict(Y=[(0, -1.20), (.12, -1.20), (.62, -1.0), (1.15, -1.05), (1.25, -1.05), (1.70, -.95), (2.1, -1.10), (3.0, -1.42)], J=[(0, 0), (1.15, 0), (1.30, .05), (1.75, .05), (2.15, 0)]),
        cling=dict(Y=b25_pair([(0, .60, -.02), (.12, .60, -.02), (.62, 1.0, .14), (.80, .92, .16), (1.12, .40, .11), (1.25, .40, .11), (1.70, 1.12, .09), (1.92, 1.14, .06)], .15), J=[q for h, y, a, b in (("L", .18, (2.42, .36, .12), (2.65, .51, .06)), ("R", -.18, (2.48, .02, .06), (2.61, .44, .15))) for q in b25_way(h, [(0, (1.50, y, .06)), (.58, (1.50, y, .06)), (.76, (1.72, y, .16)), (.95, (1.95, y, .07)), (1.62, (1.95, y, .07)), (1.90, a), (2.16, b)])]),
        glove=dict(Y=0), hatoff=dict(J=1), frost=1, fx=[snow(70), dict(k="splash", t=0, at=(.55, 0, -.12), size=.7), dict(k="splash", t=1.22, at=(.70, 0, -.12), size=.5, n=14), dict(k="ring", t=1.9, at=(.60, 0, -.15), size=.5, flat=1, col="#d8ecfa", dur=1.2), breath("J", .62)]),
    sh(sec(341), "slip", "lake", hold((2.02, -.92, .36), (.98, -.02, .04), 45, "one hand lets go, then the other, and we cannot reach them"), dict(
        Y=[st("b25_yhang", .60, 0, 0), (.70, "b25_yslip", .57, 0, 0, .40), (1.30, "b25_ysink", .50, 0, 0, .45)], J=[st("b25_side", 2.30, .10, 10), (.25, "b25_side1", 2.30, .10, 10, .14), (.42, "b25_side", 2.30, .10, 10, .3)]), look="lakelow", z=dict(Y=[(0, -1.42), (.55, -1.44), (.85, -1.55), (1.25, -1.62), (1.50, -1.82), (1.72, -2.15), (1.95, -2.8)]),
        cling=dict(Y=b25_way("L", [(0, (1.14, .15, .06)), (.22, (1.14, .15, .06)), (.32, (1.11, .15, .06)), (.44, (1.10, .15, .06)), (.60, (1.02, .16, .05)), (.72, (.90, .18, -.10)), (.86, (.80, .20, -.45))]) + b25_way("R", [(0, (1.14, -.15, .06)), (.72, (1.14, -.15, .06)), (.84, (1.10, -.15, .06)), (1.10, (1.09, -.15, .06)), (1.22, (1.05, -.16, .06)), (1.36, (1.04, -.16, .05)), (1.54, (.94, -.17, .0)), (1.72, (.84, -.17, -.24)), (1.86, (.78, -.16, -.6))])),
        glove=dict(Y=0), hatoff=dict(J=1), frost=1, fingers=dict(Y="open"), fx=[snow(60), dict(k="ring", t=.78, at=(.82, .18, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.0), dict(k="ring", t=1.70, at=(.82, -.16, -.15), size=.45, flat=1, col="#d8ecfa", dur=1.2), dict(k="ring", t=1.45, at=(.62, 0, -.15), size=.5, flat=1, col="#d8ecfa", dur=1.2)]),
]
