"""Part b23: the scenes kept, letgo, cold, f1, f2. Everything in ../shots.py can be used here as it is. New names begin with b23_ . See studio/tools/parts.py.
kept starts where grip (b22) stops: his hand and hers at b23_JOIN. cold stops near the first picture of weak (b24). f1 and f2 have the cameras of stove and snow."""
import motion
from storykit import P, PO, sym
from cinema import *
b23_W = dict(hip=(0, 0, .92), toe=(.9, .9))
b23_FA, b23_FB = [(-.24, .10, .20), (-.10, -.10, .12)], [(-.12, .10, .11), (-.22, -.10, .21)]      # the two halves of a slow leg kick
b23_GA, b23_GB = [(-.12, .10, .12), (-.24, -.10, .20)], [(-.20, .10, .18), (-.14, -.10, .12)]
b23_DN = [(-.3, .9, -.4)] * 2
b23_HUG = dict(el=[(-.2, 1, -.2), (-.25, -1, -.2)])
b23_LIE = dict(hip=(0, 0, .13), lean=-1.50, el=[(0, 1, .1), (0, -1, .1)])
b23_POSES = dict(
    # both hang in the water, one hand in the other
    b23_y0=P(**b23_W, lean=.18, nod=.02, hands=[(.10, .36, 1.00), (.60, -.06, 1.20)], feet=b23_FA),
    b23_y1=P(**b23_W, lean=.12, nod=.12, hands=[(.16, .34, 1.06), (.60, -.06, 1.20)], feet=b23_FB),
    b23_j0=P(**b23_W, lean=.10, curl=.3, nod=.45, hands=[(.26, .22, .94), (.62, -.06, 1.24)], feet=b23_GA),
    b23_j1=P(**b23_W, lean=.05, curl=.2, nod=.38, tilt=.10, hands=[(.18, .25, .90), (.60, -.05, 1.22)], feet=b23_GB),
    # he reaches a little, draws her in, both arms go round her, he holds her tighter
    b23_lean=P(**b23_W, lean=.30, nod=.0, hands=[(.34, .30, 1.16), (.60, -.06, 1.20)], feet=b23_FA),
    b23_draw=P(**b23_W, lean=-.10, curl=.1, nod=.12, hands=[(.44, .34, 1.20), (.26, -.10, 1.18)], feet=b23_FB),
    b23_hug=P(**b23_W, **b23_HUG, lean=.02, curl=.2, nod=.08, tilt=-.10, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=b23_FA),
    b23_tight=P(**b23_W, **b23_HUG, lean=.06, curl=.4, nod=.20, tilt=-.16, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=b23_FB),
    b23_tight1=P(**b23_W, **b23_HUG, lean=.02, curl=.3, nod=.16, tilt=-.14, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=b23_FA),
    b23_come=P(**b23_W, lean=.16, curl=.4, nod=.36, hands=[(.04, .26, .86), (.40, -.10, 1.18)], feet=[(-.30, .10, .26), (-.36, -.10, .34)]),
    b23_rest=P(**b23_W, lean=.03, curl=.2, nod=.26, tilt=.14, hands=[(-.04, .25, .80), (.02, -.25, .80)], feet=b23_GA),
    b23_rest1=P(**b23_W, lean=.05, curl=.25, nod=.30, tilt=.16, hands=[(-.02, .25, .80), (.04, -.25, .81)], feet=b23_GB),
    # the cold: first it is only in the hand, then everywhere
    b23_feel=P(**b23_W, **b23_HUG, lean=.04, curl=.3, nod=.30, yaw=-.30, tilt=-.04, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=b23_FA),
    b23_gasp=P(**b23_W, **b23_HUG, lean=-.12, curl=-.5, nod=-.40, tilt=-.04, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=[(-.06, .10, .24), (.06, -.10, .20)]),
    b23_gasp1=P(**b23_W, **b23_HUG, lean=-.09, curl=-.3, nod=-.34, tilt=-.07, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=[(-.04, .10, .26), (.08, -.10, .22)]),
    # the stove
    b23_snap=P(hip=(-.10, 0, .83), lean=-.18, nod=-.24, hands=[(.26, .28, 1.22), (.20, -.22, 1.54)], feet=A.APART),
    b23_clutch=P(hip=(-.12, 0, .77), lean=.50, curl=1.3, nod=.48, hands=[(.25, .04, .98), (.26, -.05, 1.03)], feet=A.APART),
    # the snow
    b23_wide=P(**b23_LIE, feet=sym(.74, .30, .02), hands=sym(-.36, .60, .06)),
    b23_curl=P(hip=(0, 0, .14), lean=-1.42, side=-.42, curl=1.5, nod=.62, tilt=-.25, feet=[(.20, -.36, .10), (.12, -.44, .05)], hands=[(-.24, -.26, .26), (-.18, -.32, .20)], el=[(.4, .5, .6), (.6, -.6, .2)]),
    b23_curl1=P(hip=(.012, -.012, .14), lean=-1.38, side=-.46, curl=1.75, nod=.72, tilt=-.25, feet=[(.17, -.38, .10), (.09, -.46, .05)], hands=[(-.22, -.28, .26), (-.16, -.34, .20)], el=[(.4, .5, .6), (.6, -.6, .2)]))
b23_reg = [A.POSES.update(b23_POSES), SMO.BUSY.update(b23_POSES), A.LOW.update({"b23_wide", "b23_curl", "b23_curl1"}), A.FAST.update({"b23_snap", "b23_curl"}), A.AIRY.update(k for k in b23_POSES if k not in ("b23_snap", "b23_clutch", "b23_wide", "b23_curl", "b23_curl1"))]
def b23_at(K, t):
    i = max([j for j, k in enumerate(K) if k[0] <= t] or [0]); a, b = K[i], K[min(i + 1, len(K) - 1)]; u = 0 if a is b or t < a[0] else ss((t - a[0]) / (b[0] - a[0])); return tuple(round(mix(p, q, u), 4) for p, q in zip(a[1], b[1]))
def b23_way(hand, K, t0=-1, t1=9):
    """a hand goes through points of the world: K = [(second, (x, y, z))], held from t0 to t1"""
    o, t = [(t0, t1, hand, b23_at(K, max(0, t0)))], max(0, t0) + .066
    while t < min(t1, K[-1][0] + .1): o.append((round(t, 3), t1, hand, b23_at(K, t))); t += .066
    return o
b23_off = lambda K, *d: [(t, tuple(a + b for a, b in zip(p, d))) for t, p in K]
def b23_float(T, z, h, per, ph=0.): return [(round(.2 * i, 2), round(z + h * math.sin(2 * PI * (.2 * i / per + ph)), 4)) for i in range(int(T / .2) + 2)]
def b23_shake(p, q, t0, t1, *at, per=.066):
    """trembling between two poses on one place"""
    return [(round(t0 + per * i, 3), (q, p)[i % 2], *at, per) for i in range(int((t1 - t0) / per))]
b23_JOIN = (11.97, -.03, 1.22)
b23_PULL = [(0, b23_JOIN), (.55, b23_JOIN), (.85, (12.0, -.03, 1.22)), (1.95, (11.93, -.04, 1.30)), (2.15, (11.93, -.04, 1.30))]
b23_R, b23_L = (12.18, -.05, 1.38), (12.18, .29, 1.25)                    # his bare hand on her back, his left hand on her other side
b23_KIT = dict(glove=dict(Y=0), hatoff=dict(J=1), soft=2.3)
SHOTS = [
    sh(word("s47", None, -.1), "kept", "under", push((12.0, -4.1, 1.22), (12.0, 0, 1.14), 40, "two people and one light in all this black", to=((12.0, -2.75, 1.26), (12.0, 0, 1.20), 40), t=(.05, 1.)),
       dict(Y=[st("b23_y0", 11.42, 0, 0), (-.2, "b23_y1", 11.44, 0, 0, 1.3), (1.1, "b23_y0", 11.42, 0, 0, 1.4)], J=[st("b23_j0", 12.58, .04, 180), (-.3, "b23_j1", 12.57, .04, 180, 1.5), (1.2, "b23_j0", 12.58, .04, 180, 1.4)]),
       look="undergrip", z=dict(Y=b23_float(2.6, .02, .025, 2.6), J=b23_float(2.6, .02, .025, 2.6, -.12)), cling=dict(Y=[(-1, 9, "R", b23_JOIN)], J=[(-1, 9, "R", (12.05, .05, 1.22))]), ache=[(0, 1.), (1.2, 1.25), (2.4, 1.05)], fingers=dict(Y="grip", J="open"), **b23_KIT,
       fx=[drift(v=.25), dict(k="halo", t=-2, at=(12.0, 0, 1.22), dz=0, r=2.3, a=.13, col="#ffb45e", dur=.1)]),
    sh(word("s47", "It", -.1), "letgo", "under", push((12.0, -2.60, 1.30), (12.0, 0, 1.24), 42, "he holds on, that is all he ever did right", to=((12.02, -1.75, 1.44), (11.90, .04, 1.40), 42), t=(.12, .92)),
       dict(Y=[st("b23_y0", 11.42, 0, 0), (.05, "b23_lean", 11.45, 0, 0, .55), (.70, "b23_draw", 11.66, -.02, 0, 1.15), (1.95, "b23_hug", 11.70, -.02, 0, .65), (2.75, "b23_tight", 11.71, -.02, 0, .80), (3.65, "b23_tight1", 11.70, -.02, 0, .95), (4.65, "b23_tight", 11.71, -.02, 0, .95)],
            J=[st("b23_j0", 12.58, .04, 180), (.72, "b23_come", 12.16, .18, 180, 1.20), (2.0, "b23_rest", 12.09, .20, 180, .75), (2.85, "b23_rest1", 12.07, .20, 180, .95), (3.85, "b23_rest", 12.08, .20, 180, 1.0), (4.9, "b23_rest1", 12.07, .20, 180, .8)]),
       look="undergrip", z=dict(Y=[(0, .02), (.7, .03), (1.9, .12), (2.8, .16), (4.2, .13), (5.7, .16)], J=[(0, .02), (.7, .02), (1.9, .12), (2.8, .17), (4.2, .14), (5.7, .17)]),
       cling=dict(Y=b23_way("R", b23_PULL + [(2.42, (12.03, -.14, 1.40)), (2.72, b23_R), (3.4, b23_off([(0, b23_R)], -.02, .01, .01)[0][1]), (4.4, b23_R), (5.4, b23_off([(0, b23_R)], -.02, .01, .01)[0][1])]) + b23_way("L", [(1.15, (11.86, .42, 1.34)), (1.65, (12.05, .46, 1.26)), (2.25, b23_L)], 1.15),
                  J=b23_way("R", b23_off(b23_PULL, .08, .08, 0), -1, 2.0)),
       ache=[(0, 1.05), (1.8, .9), (3.0, .75), (5.6, .6)], fingers=dict(Y=[(0, "grip"), (2.2, "open")], J="open"), **b23_KIT,
       fx=[drift(v=.25), dict(k="halo", t=-2, at=(11.95, .02, 1.36), dz=0, r=2.3, a=.13, col="#ffb45e", dur=.1), bub((11.95, .1, 1.5), 7, t=2.7, dur=.6)]),
    sh(word("s48", None, -.1), "cold", "under", hold((12.02, -1.42, 1.50), (11.90, .02, 1.56), 40, "everything he gave away comes back at once"),
       dict(Y=[st("b23_tight1", 11.70, -.02, 0), (.0, "b23_feel", 11.70, -.02, 0, .24), (.42, "b23_gasp", 11.69, -.02, 0, .16)] + b23_shake("b23_gasp", "b23_gasp1", .60, 1.15, 11.69, -.02, 0),
            J=[st("b23_rest", 12.08, .20, 180), (.42, "b23_rest1", 12.09, .20, 180, .3)]),
       look=("undergrip", "underdark", .25, .95), z=dict(Y=.16, J=.17), cling=dict(Y=[(-1, 9, "R", b23_R), (-1, 9, "L", b23_L)]), grey=dict(Y=[(0, 0), (.45, 0), (.85, .5)]), ache=[(0, .6), (.12, .3), (.4, .03), (1., .0)],
       frost=[(0, 0), (.06, .02), (.70, 1)], fingers=dict(Y="open"), hit=[.44], hitk=.35, fx=[drift(v=.45), bub((11.90, -.16, 1.70), 110, t=.42)], **b23_KIT),
    sh(sec(327.2), "f1", "kitchen", hold(*C_STOVE, "the first pain comes back"),
       dict(YK=[st("s_touch", *ATSTOVE), (.07, "b23_snap", .84, .45, 0, .12), (.23, "b23_clutch", .80, .45, 0, .18)]), look="kitwarm", fire=.75, hit=[.09], hitk=.5, fx=[dict(k="steam", t=0, at=(1.30, .42, .76), size=.7)]),
    sh(sec(327.7), "f2", "garden", hold(*C_SNOW, "the cold he did not feel comes back"),
       dict(YK=[st("b23_wide", -2.0, .0, -90), (.05, "b23_curl", -2.0, .06, -90, .17)] + b23_shake("b23_curl", "b23_curl1", .22, .62, -2.0, .06, -90)), look="white", fx=[snow(70), breath("YK", .4)]),
]
