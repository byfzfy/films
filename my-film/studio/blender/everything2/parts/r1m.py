"""Part r1m: the scenes edge, pullout, gloveoff, feel. Everything in ../shots.py can be used here as it is. New names begin with r1m_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1m_L = dict(hip=(0, 0, .13), feet=sym(-.92, .12, .03), toe=(1.4, 1.4), hands=sym(1.04, .07, .12))      # lies with stretched legs: no knee stands up in the air
POSES = dict(
    r1m_hang=P(hip=(0, 0, .24), lean=1.32, feet=sym(-.84, .10, -.12), toe=(1.3, 1.3), hands=two((.95, .10, .12), (1.05, -.06, .13)), nod=-.45),      # the belly on the edge, the legs stretched behind him over the water
    r1m_flat=P(**r1m_L, lean=1.48, nod=-.55), r1m_puff=P(**r1m_L, lean=1.42, curl=-.5, nod=-.75), r1m_sunk=P(**r1m_L, lean=1.48, curl=.1, nod=-.45),
    r1m_drop=P(hip=(-.12, 0, .22), lean=1.00, curl=.1, nod=-.40, feet=sym(-.76, .11, .03), toe=(1.3, 1.3), hands=sym(.75, .08, .20)))      # Juno falls forward from her knees on to her belly
r1m_reg = [A.AIRY.add("r1m_hang"), A.LOW.update({"r1m_flat", "r1m_puff", "r1m_sunk", "r1m_drop"})]
BUSY = {"r1m_hang", "r1m_flat", "r1m_puff", "r1m_sunk", "r1m_drop"}
# where the two hands are: always ahead of his head, so that his arm stays long and her hands never touch his face
r1m_WAY = [(0, (1.16, -.12, .09)), (.20, (1.16, -.12, .09)), (.58, (1.34, -.12, .19)), (.66, (1.34, -.12, .19)), (.86, (1.32, -.13, .13)), (.98, (1.32, -.13, .13)), (1.42, (1.76, -.15, .15)), (1.56, (1.78, -.15, .14)), (1.78, (1.78, -.16, .11)), (2.24, (2.13, -.18, .14)), (2.42, (2.14, -.18, .13)), (2.80, (2.16, -.22, .09)), (3.15, (2.16, -.22, .09)), (3.35, (2.18, -.22, .11)), (3.65, (2.16, -.22, .09))]
def r1m_at(t):
    for (a, p), (b, q) in zip(r1m_WAY, r1m_WAY[1:]):
        if t < b: return tuple(mix(x, y, ss((t - a) / (b - a))) for x, y in zip(p, q))
    return r1m_WAY[-1][1]
def r1m_grip(hand, *off):
    T = [-1] + [round(i / 15, 3) for i in range(1, 58)]; O = [tuple(tuple(a + b for a, b in zip(r1m_at(max(0, t + .03)), o)) for o in off) for t in T]
    return [(t, 9, hand, o if len(off) > 1 else o[0]) for t, o in zip(T, O)]
SHOTS = [
    sh(word("s45", "The", -.1, 1), "edge", "lake", hold(*GRIPCAM(EDGE), "this is the picture the whole film comes back to"),
       dict(YK=b19_on(.70, -.02, 0, "b19_low", (b19_cut, "b19_slip", .16), (b19_cut + .42, "b19_tug", .40), (1.45, "b19_low", .40)),
            JK=[st("b19_brace", 1.90, .06, 180), (b19_cut + .02, "b19_have", 1.86, .06, 180, .16), (b19_cut + .42, "b19_brace", 1.91, .06, 180, .42)]),
       look="lakesix", scale=dict(YK=.94), ice="six", z=dict(YK=[(0, -.80), (b19_cut, -.80), (b19_cut + .16, -.87), (b19_cut + .42, -.87), (b19_cut + .82, -.79), (1.8, -.80)]),
       cling=dict(YK=b19_h("R", b19_G) + [(-1, 9, "L", b19_YL)], JK=b19_h("L", b19_JL) + b19_h("R", b19_JR)), fingers=dict(YK="grip"), ache=[(0, 0), (b19_cut, 0), (b19_cut + .14, .16), (1.9, .06)], hit=[b19_cut + .04], hitk=.25,
       fx=[dict(k="ring", t=b19_cut + .10, at=(.74, -.02, -.15), size=.4, flat=1, col="#d8ecfa", dur=1.2), breath("JK", .7), breath("YK", .8)]),
    sh(sec(283.5), "pullout", "lake", push((1.45, -2.45, .72), (1.38, 0, .20), 48, "one hand was enough, and we go with it", to=((2.20, -2.25, .95), (2.14, -.05, .12), 48), t=(.15, .72)),
       dict(YK=[st("h_edge", .72, -.02, 0), (.20, "u_slow", .84, -.02, 0, .45), (.98, "r1m_hang", 1.12, -.02, 0, .55), (1.78, "r1m_flat", 1.49, -.02, 0, .60), (2.55, "r1m_sunk", 1.49, -.02, 0, .35), (3.05, "r1m_puff", 1.49, -.02, 0, .30), (3.45, "r1m_sunk", 1.49, -.02, 0, .45)],
            JK=[st("b20_low", 1.50, -.06, 180), (.20, "b20_heave", 1.72, -.06, 180, .42), (.66, "b20_low", 1.70, -.06, 180, .24), (.98, "b20_heave", 2.08, -.06, 180, .52), (1.56, "b20_low", 2.06, -.06, 180, .20), (1.78, "b20_heave", 2.50, -.06, 180, .56), (2.38, "r1m_drop", 2.70, -.06, 180, .22), (2.60, "r1m_sunk", 2.87, -.06, 180, .24), (3.25, "r1m_puff", 2.87, -.06, 180, .30), (3.65, "r1m_sunk", 2.87, -.06, 180, .40)]),
       look="lakesix", scale=dict(YK=.94), z=dict(YK=[(0, -.80), (.20, -.80), (.58, -.62), (.98, -.62), (1.45, -.06), (1.78, -.06), (2.28, 0)]), ice="six",
       cling=dict(YK=[(-1, 1.45, "L", (1.14, .13, .06))] + r1m_grip("R", (0, 0, 0)), JK=r1m_grip("both",(.05, -.07, .04), (.06, .07, .04))), fingers=dict(YK="grip"), hit=[2.72], hitk=.4,
       fx=[dict(k="splash", t=.30, at=(.86, 0, -.10), size=.35), dict(k="splash", t=1.05, at=(.92, 0, -.08), size=.5), breath("JK", .8), breath("YK", .9)]),
    sh(word("s46", None, -1.0), "gloveoff", "lake", hold((.22, -1.72, .68), (.12, -.04, .44), 46, "he takes off the thing that kept him strong"), later="the memory is over, we are back with the man in the hole", act=
       dict(Y=b20_on(0, 0, 0, "b20_tip", (.12, "b20_tug", .16), (.32, "b20_tip", .16), (.55, "b20_tug", .16), (.75, "b20_tip", .18), (1.00, "b20_off", .24), (1.34, "b20_toss", .32), (1.72, "b20_bare", .38))),
       look="lakelow", z=dict(Y=INW), glove=dict(Y=[(0, 1), (1.02, 1), (1.03, 0)]),
       lay=dict(glove1=[(0, AWAY), (1.98, AWAY), (1.99, b20_LIES)]), hold=dict(glove=[(0, AWAY), (1.03, ("Y", "R", b20_ONHAND)), (1.05, ("Y", "hangL", TR((-.06, -.03, 0)) @ RY(1.35)), .22), (1.32, ("Y", "hangL", TR((0, 0, -.10)) @ RY(.1)), .22), (1.62, (*b20_LIES[:3], 40), .36, .16, .222), (1.99, AWAY)]),
       ache=[(0, 0), (1.05, 0), (1.35, .35), (1.8, .4), (2.2, .95)], fingers=dict(Y="open"), fx=[snow(60), breath("Y")]),
    sh(word("s46", "And", -.1), "feel", "lake", hold((-1.60, -.85, 1.72), (.42, -.02, -.02), 48, "over his shoulder: left is silent, right hurts, so it is right"),
       dict(Y=b20_on(0, 0, 0, "b20_bare") + b20_on(0, 0, 78, "b20_bare", (.02, "b20_left", .42), (.55, "b20_left1", .35))[1:] + [(.94, "b20_over", 0, 0, 10, .22)] + b20_on(0, 0, -45, "b20_right", (1.16, "b20_right", .24), (1.48, "b20_yank", .10))[1:]), cling=dict(Y=[(round(1.68 + .09 * i, 2), 9, "R", (.38 + .05 * (-1) ** i, -.60 + .04 * (-1) ** i, -.14 + .03 * (-1) ** i)) for i in range(9)]),      # the hand shakes; few keys, because every key makes the feet three times as slow to work out
       look="lakelow", z=dict(Y=INW), glove=dict(Y=0), lay=dict(glove1=[(0, b20_LIES)]), ache=[(0, .95), (.40, .10), (1.42, .10), (1.54, 1.3), (2.3, 1.)], fingers=dict(Y="open"),
       fx=[snow(60), dict(k="ring", t=.38, at=(.12, .62, -.15), size=.28, flat=1, col="#d8ecfa", dur=1.0), dict(k="ring", t=1.36, at=(.30, -.55, -.15), size=.22, flat=1, col="#d8ecfa", dur=.8), dict(k="ring", t=1.55, at=(.40, -.62, -.15), size=.40, flat=1, col="#ffe6c0", dur=1.0), breath("Y", .9)]),
]
