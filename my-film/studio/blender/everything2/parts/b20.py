"""Part b20: the scenes pullout, gloveoff, feel, dive. Everything in ../shots.py can be used here as it is. New names begin with b20_ . See studio/tools/parts.py."""
import math, motion
from storykit import P, PO, sym
from cinema import *
b20_H = dict(hip=(0, 0, .885), feet=A.APART)                             # stands in the hole
b20_K = dict(feet=sym(-.46, .11, .03), toe=(1.2, 1.2))                   # on the knees
b20_L = dict(hip=(0, 0, .13), feet=sym(-.80, .13, .03), toe=(1.4, 1.4), hands=sym(1.04, .07, .12))      # flat on the ice, arms out
b20_EL = [(-.7, .4, .1), (0, 1, -.15)]
def b20_stay(deg):
    """the feet stay where they stood at 0 degrees while the body turns"""
    c, n = math.cos(math.radians(deg)), math.sin(math.radians(deg)); return [(c * x + n * y, c * y - n * x, z) for x, y, z in A.APART]
POSES = dict(
    # Juno on her knees: low over his hand, then the whole body goes back
    b20_low=P(**b20_K, hip=(-.20, 0, .36), lean=.95, curl=.4, nod=-.45, hands=sym(.48, .08, .20)),
    b20_heave=P(**b20_K, hip=(-.28, 0, .31), lean=.30, curl=-.3, nod=-.20, hands=sym(.48, .08, .38)),
    b20_puff=P(**b20_L, lean=1.46, curl=-.5, nod=-.75),
    b20_sunk=P(**b20_L, lean=1.50, curl=.1, nod=-.45),
    # the glove: fingertips, two tugs, off
    b20_tip=P(**b20_H, lean=.06, curl=.4, nod=.34, hands=[(.52, -.03, 1.23), (.34, -.14, 1.19)]),
    b20_tug=P(**b20_H, lean=-.04, curl=.2, nod=.26, hands=[(.60, .00, 1.27), (.35, -.13, 1.19)]),
    b20_off=P(**b20_H, lean=-.12, curl=.0, nod=.18, tw=.15, hands=[(.60, .14, 1.34), (.24, -.18, 1.18)]),
    b20_toss=P(**b20_H, lean=.02, curl=.2, nod=.20, tw=.45, hands=[(-.12, .56, 1.18), (.34, -.24, 1.22)]),
    b20_bare=P(**b20_H, lean=.10, curl=.5, nod=.34, hands=[(.14, .28, .96), (.48, -.26, 1.26)], el=b20_EL),
    # the bare hand asks the water
    b20_left=P(hip=(-.04, 0, .785), lean=.62, curl=.4, nod=.20, tw=.15, hands=[(-.30, .20, .95), (.62, .02, .64)], el=b20_EL, feet=b20_stay(78)),
    b20_left1=P(hip=(-.04, 0, .775), lean=.74, curl=.5, nod=.30, tw=.15, hands=[(-.32, .20, .97), (.70, .08, .61)], el=b20_EL, feet=b20_stay(78)),
    b20_over=P(hip=(-.02, 0, .84), lean=.46, curl=.3, nod=.10, yaw=-.1, hands=[(.04, .32, .90), (.50, -.06, .92)], el=b20_EL, feet=b20_stay(10)),
    b20_right=P(hip=(-.04, 0, .80), lean=.62, curl=.4, nod=.20, hands=[(.02, .34, .88), (.60, -.18, .64)], el=b20_EL, feet=b20_stay(-45)),
    b20_yank=P(hip=(.05, 0, .76), lean=.95, curl=.0, nod=-.15, tw=.15, hands=[(-.14, .42, .98), (.76, -.18, .70)], el=b20_EL, feet=b20_stay(-45)),
    b20_yank1=P(hip=(.05, 0, .765), lean=.91, curl=.1, nod=-.10, tw=.11, hands=[(-.12, .42, .96), (.72, -.16, .71)], el=b20_EL, feet=b20_stay(-45)),
    # the breath, the spring, over and in
    b20_air=P(hip=(-.02, 0, .925), lean=-.28, curl=-.9, nod=-.45, hands=[(-.20, .40, 1.06), (-.16, -.44, 1.10)], feet=A.APART),
    b20_coil=P(hip=(-.08, 0, .70), lean=.62, curl=.6, nod=-.05, hands=[(-.22, .28, .86), (-.18, -.30, .88)], feet=A.APART),
    b20_down=P(hip=(.25, 0, 1.02), lean=2.60, curl=.1, nod=.25, hands=[(.74, .10, .14), (.80, -.08, .08)], feet=[(-.04, .10, 1.80), (-.16, -.10, 1.72)], toe=(1.4, 1.4)))
def b20_on(x, y, deg, first, *K):
    """somebody who stays on one place: (second, pose, how long)"""
    return [(-1, first, x, y, deg)] + [(t, p, x, y, deg, d) for t, p, d in K]
b20_WAY = [(0, (1.16, -.12, .09)), (.20, (1.16, -.12, .09)), (.58, (1.32, -.12, .22)), (.66, (1.32, -.12, .22)), (.86, (1.26, -.12, .13)), (.98, (1.26, -.12, .13)), (1.46, (1.68, -.12, .25)), (1.56, (1.68, -.12, .24)), (1.70, (1.66, -.12, .15)), (1.78, (1.66, -.12, .15)), (2.30, (2.10, -.14, .22)), (2.42, (2.10, -.14, .22)), (2.80, (2.16, -.22, .09)), (3.15, (2.16, -.22, .09)), (3.35, (2.19, -.22, .11)), (3.65, (2.16, -.22, .09))]      # the way of the two hands, one line for both children
def b20_at(t):
    for (a, p), (b, q) in zip(b20_WAY, b20_WAY[1:]):
        if t < b: return tuple(mix(x, y, ss((t - a) / (b - a))) for x, y in zip(p, q))
    return b20_WAY[-1][1]
def b20_grip(hand, *off):
    """hands that stay on the way: a chain of short holds, each one goes over softly into the next"""
    T = [-1] + [round(i / 15, 3) for i in range(1, 58)]; O = [tuple(tuple(a + b for a, b in zip(b20_at(max(0, t + .03)), o)) for o in off) for t in T]
    return [(t, 9, hand, o if len(off) > 1 else o[0]) for t, o in zip(T, O)]
b20_ONHAND = TR((0, -.02, 0)) @ RX(-PI / 2)                              # the glove where it sat on the hand
b20_LIES = (-.55, .95, .08, 0, 80, 40)
SHOTS = [
    sh(sec(283.5), "pullout", "lake", push((1.45, -2.45, .72), (1.38, 0, .20), 48, "one hand was enough, and we go with it", to=((2.20, -2.25, .95), (2.14, -.05, .12), 48), t=(.15, .72)),
       dict(YK=[st("h_edge", .72, -.02, 0), (.20, "u_slow", .84, -.02, 0, .45), (.98, "i_hang", 1.12, -.02, 0, .55), (1.78, "i_flat", 1.49, -.02, 0, .60), (2.55, "b20_sunk", 1.49, -.02, 0, .35), (3.05, "b20_puff", 1.49, -.02, 0, .30), (3.45, "b20_sunk", 1.49, -.02, 0, .45)],
            JK=[st("b20_low", 1.50, -.06, 180), (.20, "b20_heave", 1.72, -.06, 180, .42), (.66, "b20_low", 1.70, -.06, 180, .24), (.98, "b20_heave", 2.08, -.06, 180, .52), (1.56, "b20_low", 2.06, -.06, 180, .20), (1.78, "b20_heave", 2.50, -.06, 180, .56), (2.42, "b20_sunk", 2.85, -.06, 180, .42), (3.25, "b20_puff", 2.85, -.06, 180, .30), (3.65, "b20_sunk", 2.85, -.06, 180, .40)]),
       look="lakesix", scale=dict(YK=.94), z=dict(YK=[(0, -.80), (.20, -.80), (.58, -.62), (.98, -.62), (1.45, -.06), (1.78, -.06), (2.28, 0)]), ice="six",
       cling=dict(YK=[(-1, 1.45, "L", (1.14, .13, .06))] + b20_grip("R", (0, 0, 0)), JK=b20_grip("both", (.05, -.07, .04), (.06, .07, .04))), fingers=dict(YK="grip"), hit=[2.72], hitk=.4,
       fx=[dict(k="splash", t=.30, at=(.86, 0, -.10), size=.35), dict(k="splash", t=1.05, at=(.92, 0, -.08), size=.5), breath("JK", .8), breath("YK", .9)]),
    sh(word("s46", None, -1.0), "gloveoff", "lake", push((.22, -1.72, .68), (.12, -.04, .44), 46, "he takes off the thing that kept him strong", by=.08),
       dict(Y=b20_on(0, 0, 0, "b20_tip", (.12, "b20_tug", .16), (.32, "b20_tip", .16), (.55, "b20_tug", .16), (.75, "b20_tip", .18), (1.00, "b20_off", .24), (1.34, "b20_toss", .32), (1.72, "b20_bare", .38))),
       look="lakelow", z=dict(Y=INW), glove=dict(Y=[(0, 1), (1.02, 1), (1.03, 0)]),
       lay=dict(glove1=[(0, AWAY), (1.98, AWAY), (1.99, b20_LIES)]), hold=dict(glove=[(0, AWAY), (1.03, ("Y", "R", b20_ONHAND)), (1.05, ("Y", "hangL", TR((-.06, -.03, 0)) @ RY(1.35)), .22), (1.32, ("Y", "hangL", TR((0, 0, -.10)) @ RY(.1)), .22), (1.62, (*b20_LIES[:3], 40), .36, .16, .222), (1.99, AWAY)]),
       ache=[(0, 0), (1.05, 0), (1.35, .35), (1.8, .4), (2.2, .95)], fingers=dict(Y="open"), fx=[snow(60), breath("Y")]),
    sh(word("s46", "And", -.1), "feel", "lake", hold((-1.60, -.85, 1.72), (.42, -.02, -.02), 48, "over his shoulder: left is silent, right hurts, so it is right"),
       dict(Y=b20_on(0, 0, 0, "b20_bare") + b20_on(0, 0, 78, "b20_bare", (.02, "b20_left", .42), (.55, "b20_left1", .35))[1:] + [(.94, "b20_over", 0, 0, 10, .22)] + b20_on(0, 0, -45, "b20_right", (1.16, "b20_right", .24), (1.48, "b20_yank", .10))[1:]), cling=dict(Y=[(round(1.68 + .09 * i, 2), 9, "R", (.38 + .05 * (-1) ** i, -.60 + .04 * (-1) ** i, -.14 + .03 * (-1) ** i)) for i in range(9)]),      # the hand shakes; few keys, because every key makes the feet three times as slow to work out
       look="lakelow", z=dict(Y=INW), glove=dict(Y=0), lay=dict(glove1=[(0, b20_LIES)]), ache=[(0, .95), (.40, .10), (1.42, .10), (1.54, 1.3), (2.3, 1.)], fingers=dict(Y="open"),
       fx=[snow(60), dict(k="ring", t=.38, at=(.12, .62, -.15), size=.28, flat=1, col="#d8ecfa", dur=1.0), dict(k="ring", t=1.36, at=(.30, -.55, -.15), size=.22, flat=1, col="#d8ecfa", dur=.8), dict(k="ring", t=1.55, at=(.40, -.62, -.15), size=.40, flat=1, col="#ffe6c0", dur=1.0), breath("Y", .9)]),
    sh(sec(292), "dive", "lake", push((1.35, -2.25, .72), (.28, 0, .30), 44, "he goes where it hurts, and we stay behind", to=((1.15, -2.10, 1.25), (.10, .25, -.02), 44), t=(.55, 1.)),
       dict(Y=[(-1, "b20_yank1", 0, 0, -45)] + b20_on(0, 0, 0, "b20_air", (.05, "b20_air", .46), (.66, "b20_coil", .24))[1:] + [(.947, "h_plunge", -.24, 0, 0, .20), (1.18, "b20_down", -.20, 0, 0, .24)]),
       look="lakelow", z=dict(Y=[(0, INW), (.933, INW), (1.14, -.38), (1.20, -.38), (1.42, -.95), (1.62, -2.0), (1.82, -3.0)]), glove=dict(Y=0), lay=dict(glove1=[(0, b20_LIES)]), ache=.8, fingers=dict(Y="open"),
       fx=[snow(60), dict(k="splash", t=1.20, at=(.50, 0, -.10), size=.8), dict(k="splash", t=1.50, at=(.10, 0, -.10), size=.6), dict(k="ring", t=1.85, at=(.12, 0, -.15), size=.7, flat=1, col="#d8ecfa", dur=1.5), breath("Y", .8, dur=.9)]),
]
