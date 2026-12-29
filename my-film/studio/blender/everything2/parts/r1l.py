"""Part r1l: the scenes twitch, six, flat. Everything in ../shots.py can be used here as it is. New names begin with r1l_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- six: she comes down on her hands AND knees, so the next picture (flat on the ice) is only the next step
# ---- flat: her belly lies on the ice, she does not hang above it like a bridge
r1l_POSES = dict(
    r1l_knee=P(hip=(-.10, 0, .43), lean=1.02, curl=.25, nod=-.55, feet=sym(-.46, .12, .03), toe=(1.2, 1.2), hands=[(.50, .19, .05), (.54, -.17, .05)]),
    r1l_cr0=P(hip=(0, 0, .085), lean=1.46, nod=-.64, feet=sym(-.90, .13, .02), toe=(1.4, 1.4), hands=sym(1.0, .12, .06), el=b19_out),
    r1l_cr1=P(hip=(0, .02, .09), lean=1.44, nod=-.62, tw=.10, feet=[(-.90, .13, .02), (-.68, -.25, .03)], toe=(1.4, 1.4), hands=sym(1.0, .12, .06), el=b19_out),
    r1l_cr2=P(hip=(0, -.02, .09), lean=1.44, nod=-.62, tw=-.10, feet=[(-.68, .25, .03), (-.90, -.13, .02)], toe=(1.4, 1.4), hands=sym(1.0, .12, .06), el=b19_out),
    r1l_have=P(hip=(0, 0, .09), lean=1.40, nod=-.72, feet=sym(-.88, .17, .02), toe=(1.4, 1.4), hands=sym(1.0, .10, .12), el=b19_out),
    r1l_brace=P(hip=(0, 0, .10), lean=1.42, curl=-.1, nod=-.57, feet=sym(-.84, .20, .02), toe=(1.4, 1.4), hands=sym(1.0, .10, .12), el=b19_out))
r1l_reg = [A.POSES.update(r1l_POSES), A.LOW.update(r1l_POSES), SMO.BUSY.update(r1l_POSES)]
SHOTS = [
    sh(word("s44", None, -.2), "twitch", "lake", push((.66, -1.22, .30), (.15, -.18, .08), 54, "the hand he hid is the first thing that answers, and he follows it up", to=((.96, -1.96, .64), (.16, -.03, .44), 47), t=(.36, .74)),
       dict(Y=b19_on(0, 0, 0, "h_gone", (.36, "b19_jolt", .08), (.46, "h_gone", .16), (.80, "b19_jolt1", .09), (.92, "b19_see", .22), (1.26, "b19_jolt1", .09), (1.38, "b19_see", .20), (1.68, "b19_lift", .55), (2.38, "b19_lift1", .08), (2.48, "b19_lift", .18))),
       look="lakelow", blur=.5, z=dict(Y=INW), fx=[snow(40), breath("Y", 1.2)]),
    sh(word("s45", None, -.2), "six", "lake", push((1.62, -3.05, .74), (1.60, 0, .34), 40, "the same hole, but he is small and somebody comes", to=((1.44, -2.45, .60), (1.42, 0, .26), 45), t=(.35, 1.)),
       dict(YK=b19_on(.72, -.02, 0, "b19_gasp", (.35, "b19_push", .40), (b19_broke, "b19_slip", .16), (b19_broke + .40, "b19_push", .34), (b19_took, "b19_slip", .22), (b19_took + .42, "b19_low", .30)),
            JK=[st("stand", 4.10, .12, 180), (0, "b19_stop", 2.18, .06, 180, .92), (1.20, "b19_stare", 2.18, .06, 180, .35), (b19_took - .15, "r1l_knee", 2.32, .06, 180, .42)]),
       later="many years earlier: he is six and it is a bright day", look="lakesix", scale=dict(YK=.94), ice="six", z=dict(YK=[(0, -.84), (.26, -.66), (.60, -.68), (1.0, -.60), (b19_broke, -.60), (b19_broke + .20, -.76), (b19_broke + .70, -.66), (b19_took, -.66), (b19_took + .28, -.90), (b19_took + .62, -.80)]),
       cling=dict(YK=[(-1, 9, "R", EDGE)] + b19_way("L", (0, (.62, .32, .24)), (.16, (.78, .34, .40)), (.36, (1.14, .17, .07)), (b19_broke, (1.14, .17, .07)), (b19_broke + .16, (.96, .20, -.06)), (b19_broke + .36, (.84, .30, .32)), (b19_broke + .56, (1.12, .18, .07)), (b19_took, (1.12, .18, .07)), (b19_took + .26, (.92, .20, -.04)), (b19_took + .50, (.80, .20, -.28)))),
       fx=[dict(k="splash", t=0, at=(.62, 0, -.08), size=.55), dict(k="shards", t=b19_broke, at=(1.08, .17, .04), n=9, size=.55, col="#cfeaf8", v=(-.2, 0, 1.8)), dict(k="splash", t=b19_broke + .08, at=(.86, .10, -.08), size=.45), dict(k="splash", t=b19_took + .10, at=(.74, 0, -.08), size=.6), dict(k="dust", t=.86, at=(2.04, .06, 0), n=9, size=.55, col="#eef3fa"), breath("JK", .7), breath("YK", .9)]),
    sh(word("s45", "Juno", -.1), "flat", "lake", push((1.95, -2.35, .52), (1.72, 0, .16), 42, "she makes herself flat and does not think about it, and we slide with her", to=((1.42, -1.72, .42), (1.34, 0, .13), 42), t=(.05, .62)),
       dict(YK=b19_on(.72, -.02, 0, "b19_low", (b19_f(1.62), "b19_tug", .20), (b19_f(1.62) + .55, "b19_low", .40)),
            JK=[st("r1l_cr0", 2.72, 0, 180), (b19_f(.10), "r1l_cr1", 2.38, 0, 180, b19_f(.42)), (b19_f(.56), "r1l_cr2", 2.10, .01, 180, b19_f(.42)), (b19_f(1.02), "r1l_cr1", 1.88, .02, 180, b19_f(.42)), (b19_f(1.62), "r1l_have", 1.87, .02, 180, .30), (b19_f(1.62) + .55, "r1l_brace", 1.90, .02, 180, .35)]),
       look="lakesix", scale=dict(YK=.94), ice="six", z=dict(YK=[(0, -.80), (b19_f(1.0), -.82), (b19_f(1.45), -.87), (b19_f(1.62), -.87), (b19_f(1.62) + .24, -.78), (b19_f(1.62) + .6, -.80)]),
       cling=dict(YK=b19_way("R", (0, EDGE), (b19_f(.95), EDGE), (b19_f(1.45), (1.11, -.12, .06)), (b19_f(1.62), (1.11, -.12, .06)), (b19_f(1.62) + .24, b19_G)) + b19_way("L", (0, (.80, .20, -.28)), (b19_f(1.62) + .30, (.80, .20, -.28)), (b19_f(1.62) + .52, (.88, .24, .20)), (b19_f(1.62) + .74, b19_YL)),
                  JK=b19_way("L", (0, (2.06, -.14, .05)), (b19_f(.08), (2.06, -.14, .05)), (b19_f(.22), (1.96, -.17, .14)), (b19_f(.38), (1.86, -.16, .05)), (b19_f(.92), (1.86, -.16, .05)), (b19_f(1.08), (1.66, -.19, .15)), (b19_f(1.24), (1.46, -.18, .05)), (b19_f(1.66), (1.46, -.18, .05)), (b19_f(1.78), (1.32, -.22, .19)), (b19_f(1.92), b19_JL))
                  + b19_way("R", (0, (2.06, .14, .05)), (b19_f(.46), (2.06, .14, .05)), (b19_f(.62), (1.86, .18, .15)), (b19_f(.78), (1.68, .15, .05)), (b19_f(1.26), (1.68, .15, .05)), (b19_f(1.40), (1.44, .10, .18)), (b19_f(1.52), (1.17, -.05, .10)), (b19_f(1.62), (1.17, -.05, .10)), (b19_f(1.62) + .24, b19_JR))),
       fingers=dict(YK=[(0, "open"), (b19_f(1.56), "grip")]), hit=[b19_f(1.55)], hitk=.35,
       fx=[dict(k="dust", t=b19_f(q), at=(x, -.05, 0), n=6, size=.35, col="#eef3fa") for q, x in ((.15, 2.5), (.60, 2.2), (1.05, 1.95))] + [dict(k="ring", t=b19_f(1.62) + .12, at=(.74, 0, -.15), size=.5, flat=1, col="#d8ecfa", dur=1.2), breath("JK", .7), breath("YK", .9)]),
]
