"""Part b19: the scenes twitch, six, flat, edge. Everything in ../shots.py can be used here as it is. New names begin with b19_ . See studio/tools/parts.py.
The last picture of edge is the first one of pullout (b20): his hand at b19_G, hers at b19_JL and b19_JR, his left hand at b19_YL."""
import motion
from storykit import P, PO, sym
from cinema import *
b19_up = [(-.3, .35, 1.)] * 2                                            # elbows up: the forearm comes over the rim from above and does not cut through the ice
b19_out = [(-.2, 1., .15)] * 2                                           # elbows to the outside, for somebody who lies flat
b19_H = dict(hip=(-.02, 0, .90), feet=A.APART)                           # he, big, in the hole
b19_W = dict(hip=(-.05, 0, .88), feet=A.APART, el=b19_up)                # he, six, in the hole
b19_G, b19_JL, b19_JR, b19_YL = (1.16, -.12, .09), (1.21, -.19, .13), (1.22, -.05, .13), (1.14, .13, .06)
b19_POSES = dict(
    # the fist answers by itself, the rest of him comes after it
    b19_jolt=P(**b19_H, lean=.12, curl=.95, nod=.50, hands=[(.12, .22, .86), (.19, -.25, .95)]),
    b19_jolt1=P(**b19_H, lean=.08, curl=.7, nod=.38, tw=.12, yaw=-.15, hands=[(.10, .24, .87), (.29, -.27, 1.05)]),
    b19_see=P(**b19_H, lean=.10, curl=.75, nod=.48, yaw=-.40, hands=[(.10, .24, .87), (.20, -.26, .93)]),
    b19_lift=P(**b19_H, lean=.06, curl=.45, nod=.36, yaw=-.10, hands=[(.12, .25, .90), (.36, -.15, 1.18)]),
    b19_lift1=P(**b19_H, lean=.03, curl=.40, nod=.33, yaw=-.10, hands=[(.13, .25, .91), (.40, -.13, 1.23)]),
    # six years old, in the water
    b19_gasp=P(**b19_W, lean=.16, curl=-.3, nod=-.40),
    b19_push=P(**b19_W, lean=.46, curl=.4, nod=-.15),
    b19_slip=P(**b19_W, lean=.10, side=-.10, tilt=.18, nod=-.45),
    b19_low=P(**b19_W, lean=.24, curl=.3, nod=-.12),
    b19_tug=P(**b19_W, lean=.36, curl=.2, nod=-.28),
    # she comes, stops, sees, goes down
    b19_stop=P(hip=(-.12, 0, .82), lean=-.14, nod=.22, hands=[(.26, .46, 1.10), (.20, -.46, 1.16)], feet=[(.20, .11, 0), (-.10, -.11, 0)]),
    b19_stare=P(hip=(-.06, 0, .85), lean=.34, curl=.5, nod=.12, hands=[(.20, .30, .84), (.24, -.30, .88)], feet=[(.20, .11, 0), (-.10, -.11, 0)]),
    b19_knee=P(hip=(-.12, 0, .44), lean=.62, curl=.2, nod=-.25, feet=sym(-.46, .12, .03), toe=(1.2, 1.2), hands=[(.52, .20, .16), (.56, -.18, .12)]),
    # flat on the ice: one side pulls, the other leg pushes
    b19_cr0=P(hip=(0, 0, .13), lean=1.44, nod=-.62, feet=sym(-.90, .13, .03), toe=(1.4, 1.4), hands=sym(1.0, .12, .08), el=b19_out),
    b19_cr1=P(hip=(0, .02, .14), lean=1.42, nod=-.60, tw=.10, feet=[(-.90, .13, .03), (-.68, -.25, .04)], toe=(1.4, 1.4), hands=sym(1.0, .12, .08), el=b19_out),
    b19_cr2=P(hip=(0, -.02, .14), lean=1.42, nod=-.60, tw=-.10, feet=[(-.68, .25, .04), (-.90, -.13, .03)], toe=(1.4, 1.4), hands=sym(1.0, .12, .08), el=b19_out),
    b19_have=P(hip=(0, 0, .14), lean=1.36, nod=-.70, feet=sym(-.88, .17, .03), toe=(1.4, 1.4), hands=sym(1.0, .10, .12), el=b19_out),
    b19_brace=P(hip=(0, 0, .14), lean=1.40, curl=-.1, nod=-.55, feet=sym(-.84, .20, .03), toe=(1.4, 1.4), hands=sym(1.0, .10, .12), el=b19_out))
b19_reg = [A.POSES.update(b19_POSES), A.LOW.update({"b19_knee", "b19_cr0", "b19_cr1", "b19_cr2", "b19_have", "b19_brace"}), SMO.BUSY.update(b19_POSES)]
def b19_on(x, y, deg, first, *K):
    """somebody who stays on one place: (second, pose, how long)"""
    return [(-1, first, x, y, deg)] + [(t, p, x, y, deg, d) for t, p, d in K]
def b19_way(hand, *keys):
    """a hand goes through points of the world: (second, (x, y, z)). A chain of short holds that melt into each other"""
    o, t = [(-1, 9, hand, keys[0][1])], .066
    while t < keys[-1][0] + .1:
        i = max([j for j, k in enumerate(keys) if k[0] <= t] or [0]); a, b = keys[i], keys[min(i + 1, len(keys) - 1)]; u = 0 if a is b or t < a[0] else ss((t - a[0]) / (b[0] - a[0])); o.append((round(t, 3), 9, hand, tuple(round(mix(p, q, u), 4) for p, q in zip(a[1], b[1])))); t += .066
    return o
b19_add = lambda p, *d: tuple(a + b for a, b in zip(p, d))
b19_s0, b19_f0, b19_e0 = word("s45", None, -.2), word("s45", "Juno", -.1), word("s45", "The", -.1, 1)
b19_broke, b19_took, b19_got = word("s45", "broke") - b19_s0, word("s45", "took") - b19_s0, word("s45", "got") - b19_f0
b19_cut = word("s45", "cut") - b19_e0
b19_f = lambda t: round(t * (b19_got + .10) / 1.50, 3)                   # the crawl fits the voice: her first hand is on his at "got"
def b19_grip(o, t0=.066, t1=9):
    """the three hands of the grip in edge: he slips towards the hole, she holds, brings him back, and it trembles all the time"""
    K = [(0, 0, 0), (b19_cut, 0, 0), (b19_cut + .14, -.050, -.025), (b19_cut + .42, -.045, -.020), (b19_cut + .80, .012, .006), (1.55, .0, .0), (2.2, 0, 0)]; R = [(-1, 9, b19_add(o, 0, 0, 0))]; t = .066; s = 1
    while t < 1.9:
        i = max(j for j, k in enumerate(K) if k[0] <= t); a, b = K[i], K[min(i + 1, len(K) - 1)]; u = 0 if a is b else ss((t - a[0]) / (b[0] - a[0])); q = .005 * s * (t > b19_cut) * (t < 1.75); R.append((round(t, 3), 9, b19_add(o, mix(a[1], b[1], u) + q, q * .4, mix(a[2], b[2], u) + q * .7))); t += .066; s = -s
    return R
b19_h = lambda hand, o: [(a, b, hand, p) for a, b, p in b19_grip(o)]
SHOTS = [
    sh(word("s44", None, -.2), "twitch", "lake", push((.66, -1.22, .30), (.15, -.18, .08), 54, "the hand he hid is the first thing that answers, and he follows it up", to=((.96, -1.96, .64), (.16, -.03, .44), 47), t=(.36, .74)),
       dict(Y=b19_on(0, 0, 0, "h_gone", (.36, "b19_jolt", .08), (.46, "h_gone", .16), (.80, "b19_jolt1", .09), (.92, "b19_see", .22), (1.26, "b19_jolt1", .09), (1.38, "b19_see", .20), (1.68, "b19_lift", .55), (2.38, "b19_lift1", .08), (2.48, "b19_lift", .18))),
       look="lakelow", z=dict(Y=INW), fx=[snow(40), breath("Y", 1.2)]),
    sh(word("s45", None, -.2), "six", "lake", push((1.62, -3.05, .74), (1.60, 0, .34), 40, "the same hole, but he is small and somebody comes", to=((1.44, -2.45, .60), (1.42, 0, .26), 45), t=(.35, 1.)),
       dict(YK=b19_on(.72, -.02, 0, "b19_gasp", (.35, "b19_push", .40), (b19_broke, "b19_slip", .16), (b19_broke + .40, "b19_push", .34), (b19_took, "b19_slip", .22), (b19_took + .42, "b19_low", .30)),
            JK=[st("stand", 4.10, .12, 180), (0, "b19_stop", 2.18, .06, 180, .92), (1.20, "b19_stare", 2.18, .06, 180, .35), (b19_took - .15, "b19_knee", 2.32, .06, 180, .42)]),
       look="lakesix", scale=dict(YK=.94), ice="six", z=dict(YK=[(0, -.84), (.26, -.66), (.60, -.68), (1.0, -.60), (b19_broke, -.60), (b19_broke + .20, -.76), (b19_broke + .70, -.66), (b19_took, -.66), (b19_took + .28, -.90), (b19_took + .62, -.80)]),
       cling=dict(YK=[(-1, 9, "R", EDGE)] + b19_way("L", (0, (.62, .32, .24)), (.16, (.78, .34, .40)), (.36, (1.14, .17, .07)), (b19_broke, (1.14, .17, .07)), (b19_broke + .16, (.96, .20, -.06)), (b19_broke + .36, (.84, .30, .32)), (b19_broke + .56, (1.12, .18, .07)), (b19_took, (1.12, .18, .07)), (b19_took + .26, (.92, .20, -.04)), (b19_took + .50, (.80, .20, -.28)))),
       fx=[dict(k="splash", t=0, at=(.62, 0, -.08), size=.55), dict(k="shards", t=b19_broke, at=(1.08, .17, .04), n=9, size=.55, col="#cfeaf8", v=(-.2, 0, 1.8)), dict(k="splash", t=b19_broke + .08, at=(.86, .10, -.08), size=.45), dict(k="splash", t=b19_took + .10, at=(.74, 0, -.08), size=.6), dict(k="dust", t=.86, at=(2.04, .06, 0), n=9, size=.55, col="#eef3fa"), breath("JK", .7), breath("YK", .9)]),
    sh(word("s45", "Juno", -.1), "flat", "lake", push((1.95, -2.35, .52), (1.72, 0, .16), 42, "she makes herself flat and does not think about it, and we slide with her", to=((1.42, -1.72, .42), (1.34, 0, .13), 42), t=(.05, .62)),
       dict(YK=b19_on(.72, -.02, 0, "b19_low", (b19_f(1.62), "b19_tug", .20), (b19_f(1.62) + .55, "b19_low", .40)),
            JK=[st("b19_cr0", 2.72, 0, 180), (b19_f(.10), "b19_cr1", 2.38, 0, 180, b19_f(.42)), (b19_f(.56), "b19_cr2", 2.10, .01, 180, b19_f(.42)), (b19_f(1.02), "b19_cr1", 1.88, .02, 180, b19_f(.42)), (b19_f(1.62), "b19_have", 1.87, .02, 180, .30), (b19_f(1.62) + .55, "b19_brace", 1.90, .02, 180, .35)]),
       look="lakesix", scale=dict(YK=.94), ice="six", z=dict(YK=[(0, -.80), (b19_f(1.0), -.82), (b19_f(1.45), -.87), (b19_f(1.62), -.87), (b19_f(1.62) + .24, -.78), (b19_f(1.62) + .6, -.80)]),
       cling=dict(YK=b19_way("R", (0, EDGE), (b19_f(.95), EDGE), (b19_f(1.45), (1.11, -.12, .06)), (b19_f(1.62), (1.11, -.12, .06)), (b19_f(1.62) + .24, b19_G)) + b19_way("L", (0, (.80, .20, -.28)), (b19_f(1.62) + .30, (.80, .20, -.28)), (b19_f(1.62) + .52, (.88, .24, .20)), (b19_f(1.62) + .74, b19_YL)),
                  JK=b19_way("L", (0, (2.06, -.14, .05)), (b19_f(.08), (2.06, -.14, .05)), (b19_f(.22), (1.96, -.17, .14)), (b19_f(.38), (1.86, -.16, .05)), (b19_f(.92), (1.86, -.16, .05)), (b19_f(1.08), (1.66, -.19, .15)), (b19_f(1.24), (1.46, -.18, .05)), (b19_f(1.66), (1.46, -.18, .05)), (b19_f(1.78), (1.32, -.22, .19)), (b19_f(1.92), b19_JL))
                  + b19_way("R", (0, (2.06, .14, .05)), (b19_f(.46), (2.06, .14, .05)), (b19_f(.62), (1.86, .18, .15)), (b19_f(.78), (1.68, .15, .05)), (b19_f(1.26), (1.68, .15, .05)), (b19_f(1.40), (1.44, .10, .18)), (b19_f(1.52), (1.17, -.05, .10)), (b19_f(1.62), (1.17, -.05, .10)), (b19_f(1.62) + .24, b19_JR))),
       fingers=dict(YK=[(0, "open"), (b19_f(1.56), "grip")]), hit=[b19_f(1.55)], hitk=.35,
       fx=[dict(k="dust", t=b19_f(q), at=(x, -.05, 0), n=6, size=.35, col="#eef3fa") for q, x in ((.15, 2.5), (.60, 2.2), (1.05, 1.95))] + [dict(k="ring", t=b19_f(1.62) + .12, at=(.74, 0, -.15), size=.5, flat=1, col="#d8ecfa", dur=1.2), breath("JK", .7), breath("YK", .9)]),
    sh(word("s45", "The", -.1, 1), "edge", "lake", hold(*GRIPCAM(EDGE), "this is the picture the whole film comes back to"),
       dict(YK=b19_on(.70, -.02, 0, "b19_low", (b19_cut, "b19_slip", .16), (b19_cut + .42, "b19_tug", .40), (1.45, "b19_low", .40)),
            JK=[st("b19_brace", 1.90, .06, 180), (b19_cut + .02, "b19_have", 1.86, .06, 180, .16), (b19_cut + .42, "b19_brace", 1.91, .06, 180, .42)]),
       look="lakesix", scale=dict(YK=.94), ice="six", z=dict(YK=[(0, -.80), (b19_cut, -.80), (b19_cut + .16, -.87), (b19_cut + .42, -.87), (b19_cut + .82, -.79), (1.8, -.80)]),
       cling=dict(YK=b19_h("R", b19_G) + [(-1, 9, "L", b19_YL)], JK=b19_h("L", b19_JL) + b19_h("R", b19_JR)), fingers=dict(YK="grip"), ache=[(0, 0), (b19_cut, 0), (b19_cut + .14, .16), (1.9, .06)], hit=[b19_cut + .04], hitk=.25,
       fx=[dict(k="ring", t=b19_cut + .10, at=(.74, -.02, -.15), size=.4, flat=1, col="#d8ecfa", dur=1.2), breath("JK", .7), breath("YK", .8)]),
]
