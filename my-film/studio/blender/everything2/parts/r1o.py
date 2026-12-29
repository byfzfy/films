"""Part r1o: the scenes sleeve, grip, kept, letgo, f4, weak. Everything in ../shots.py can be used here as it is. New names begin with r1o_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# legs nearly straight in the hug: bent knees went through the legs of the other one
r1o_FA, r1o_FB = [(-.20, .10, .06), (-.08, -.10, .03)], [(-.12, .10, .03), (-.18, -.10, .06)]
r1o_GA, r1o_GB = [(-.16, .10, .04), (-.26, -.10, .09)], [(-.22, .10, .08), (-.18, -.10, .04)]
r1o_POSES = dict(
    r1o_tug=P(hip=(0, 0, .92), lean=.22, curl=.2, nod=.26, tilt=.10, hands=two((.16, .24, .90), (.62, -.06, 1.24)), feet=two((-.26, .10, .20), (-.32, -.10, .28)), toe=(.9, .9)),      # the grip goes through her: the body follows her hand, the head lags behind
    r1o_y1=P(**b23_W, lean=.04, nod=.18, hands=[(.26, .36, 1.14), (.60, -.06, 1.20)], feet=b23_FB),
    r1o_draw=P(**b23_W, lean=-.10, curl=.1, nod=.08, hands=[(.44, .34, 1.20), (.26, -.10, 1.18)], feet=r1o_FB),
    r1o_hug=P(**b23_W, **b23_HUG, lean=.0, curl=.1, nod=.04, tilt=-.10, hands=[(.48, .34, 1.04), (.50, .06, 1.24)], feet=r1o_FA),
    r1o_tight=P(**b23_W, **b23_HUG, lean=.03, curl=.2, nod=.12, tilt=-.16, hands=[(.48, .34, 1.04), (.50, .06, 1.24)], feet=r1o_FB),
    r1o_tight1=P(**b23_W, **b23_HUG, lean=.0, curl=.15, nod=.07, tilt=-.13, hands=[(.48, .34, 1.04), (.50, .06, 1.24)], feet=r1o_FA),
    r1o_come=P(**b23_W, lean=.10, curl=.2, nod=.24, hands=[(.04, .26, .86), (.40, -.10, 1.18)], feet=[(-.34, .10, .14), (-.42, -.10, .20)]),
    r1o_rest=P(**b23_W, lean=.0, curl=.1, nod=.12, tilt=.14, hands=[(-.04, .25, .80), (.02, -.25, .80)], feet=r1o_GA),
    r1o_rest1=P(**b23_W, lean=.02, curl=.15, nod=.17, tilt=.17, hands=[(-.02, .25, .80), (.04, -.25, .81)], feet=r1o_GB))
r1o_reg = [A.POSES.update(r1o_POSES), A.AIRY.update(r1o_POSES), SMO.BUSY.update(r1o_POSES)]
r1o_R, r1o_L = (12.24, .0, 1.38), (12.22, .38, 1.25)      # his hands on her back
r1o_R1 = (12.22, .01, 1.39)
r1o_SHINE = dict(k="halo", t=-2, dz=0, r=2.5, a=.165, col="#ffb45e", dur=.1)      # the same warm light in kept and letgo
SHOTS = [
    sh(sec(314), "sleeve", "under", hold((11.98, -1.12, 1.00), (11.50, 0, 1.22), 50, "at the edge of his light there is a hand"),
       dict(Y=[st("b22_out", 10.34, 0, 0), (0, "b22_out", 10.50, 0, 0, .8)] + b22_shake("b22_out", "b22_out2", .80, 2.40, 10.50, 10.62, .16), J=[st("b22_given", 12.62, .04, 180), (-.3, "b22_given2", 12.63, .04, 180, 1.1), (.8, "b22_given", 12.62, .04, 180, 1.1)]),
       look=("underdark", "undergrip", .05, .8), z=dict(Y=[(0, .20), (.8, .12)], J=.02), glove=dict(Y=0), hatoff=dict(J=1), ache=1.1, fingers=dict(Y="open", J="open"), fx=[drift()]),
    sh(sec(316), "grip", "under", hold(*GRIPCAM(DEEP), "the same picture as when they were six"),
       dict(Y=[st("b22_out", 10.62, 0, 0), (0, "b22_back", 10.61, 0, 0, .36), (.36, "b22_out", 10.90, 0, 0, .22), (.70, "b22_back", 10.94, 0, 0, .50)], J=[st("b22_given", 12.62, .04, 180), (.78, "r1o_tug", 12.60, .04, 180, .34), (1.14, "b22_given", 12.59, .04, 180, .80)]),
       look="undergrip", z=dict(Y=.12, J=.02), cling=dict(Y=[(.60, 9, "R", (11.97, -.03, 1.22))], J=[(.60, .66, "R", (12.08, .05, 1.23)), (.78, 9, "R", (12.05, .05, 1.22))]), blur=.4,
       glove=dict(Y=0), hatoff=dict(J=1), ache=[(0, 1.1), (.6, 1.3), (1.0, 1.0)], fingers=dict(Y=[(0, "open"), (.62, "grip")], J="open"), fx=[drift(still=.65), bub((12, 0, .9), 10, still=.65)]),
    sh(word("s47", None, -.1), "kept", "under", push((12.0, -4.1, 1.22), (12.0, 0, 1.14), 40, "two people and one light in all this black", to=((12.0, -2.75, 1.26), (12.0, 0, 1.20), 40), t=(.05, 1.)),
       dict(Y=[st("b23_y0", 11.42, 0, 0), (-.1, "r1o_y1", 11.44, 0, 0, 1.1), (1.1, "b23_y0", 11.42, 0, 0, 1.3)], J=[st("b23_j0", 12.58, .04, 180), (-.3, "b23_j1", 12.57, .04, 180, 1.5), (1.2, "b23_j0", 12.58, .04, 180, 1.4)]),
       look="undergrip", z=dict(Y=b23_float(2.6, .02, .025, 2.6), J=b23_float(2.6, .02, .025, 2.6, -.12)), cling=dict(Y=[(-1, 9, "R", b23_JOIN)], J=[(-1, 9, "R", (12.05, .05, 1.22))]), ache=[(0, 1.), (1.2, 1.25), (2.4, 1.05)], fingers=dict(Y="grip", J="open"), **b23_KIT,
       fx=[drift(v=.25), dict(r1o_SHINE, at=(12.0, .45, 1.22))]),
    sh(word("s47", "It", -.1), "letgo", "under", push((12.0, -2.60, 1.30), (12.0, 0, 1.24), 42, "he holds on, that is all he ever did right", to=((12.02, -1.75, 1.44), (11.90, .04, 1.40), 42), t=(.12, .92)),
       dict(Y=[st("b23_y0", 11.42, 0, 0), (.05, "b23_lean", 11.45, 0, 0, .55), (.70, "r1o_draw", 11.64, -.03, 0, 1.15), (1.95, "r1o_hug", 11.68, -.04, 0, .65), (2.75, "r1o_tight", 11.69, -.04, 0, .80), (3.65, "r1o_tight1", 11.68, -.04, 0, .95), (4.65, "r1o_tight", 11.69, -.04, 0, .95)],
            J=[st("b23_j0", 12.58, .04, 180), (.72, "r1o_come", 12.24, .24, 180, 1.20), (2.0, "r1o_rest", 12.13, .28, 180, .75), (2.85, "r1o_rest1", 12.11, .28, 180, .95), (3.85, "r1o_rest", 12.12, .28, 180, 1.0), (4.9, "r1o_rest1", 12.11, .28, 180, .8)]),
       look="undergrip", z=dict(Y=[(0, .02), (.7, .03), (1.9, .12), (2.8, .16), (4.2, .13), (5.7, .16)], J=[(0, .02), (.7, .02), (1.9, .12), (2.8, .17), (4.2, .14), (5.7, .17)]),
       cling=dict(Y=b23_way("R", b23_PULL + [(2.42, (12.05, -.14, 1.40)), (2.72, r1o_R), (3.4, r1o_R1), (4.4, r1o_R), (5.4, r1o_R1)]) + b23_way("L", [(1.15, (11.86, .46, 1.34)), (1.65, (12.07, .54, 1.26)), (2.25, r1o_L)], 1.15),
                  J=b23_way("R", b23_off(b23_PULL, .08, .08, 0), -1, 2.0)),
       ache=[(0, 1.05), (1.8, .9), (3.0, .75), (5.6, .6)], fingers=dict(Y=[(0, "grip"), (2.2, "open")], J="open"), **b23_KIT,
       fx=[drift(v=.25), dict(r1o_SHINE, at=(11.95, .45, 1.36)), bub((11.95, .1, 1.5), 7, t=2.7, dur=.6)]),
    sh(sec(328.7), "f4", "porch", hold(*C_PORCH, "the goodbye he forgot comes back"),
       dict(J=[st("p_chest", 5.3, .22, 4), (-.9, "p_chest", 8.1, .42, 4, 2.5)]), scale=dict(J=[(0, 1), (.24, 1), (.242, .001)]), show=("prints",), fx=[snow(80)]),
    sh(word("s48", "And", -.1), "weak", "under", hold((12.0, -3.05, 1.00), (11.95, 0, .88), 38, "now he is only a boy in cold water"),
       dict(Y=b24_way("b24_weak", (-1, 11.69, -.02, 0)), J=b24_way("b24_limp", (-1, 12.22, .09, 180))), soft=1.5,
       z=dict(Y=[(0, .16), (.7, .16), (3.4, -.45)], J=[(0, .18), (.7, .18), (3.4, -.43)]), glove=dict(Y=0), hatoff=dict(J=1), ache=[(0, .4), (1.5, .4), (2.4, .12)], frost=1, fingers=dict(Y="open"),
       fx=[drift(v=.4), dict(k="halo", t=-2, at=(11.95, .45, 1.05), dz=0, r=3.2, a=.18, col="#4a98c4", dur=.1), bub((11.88, -.1, 1.85), 16), bub((11.72, -.1, 1.45), 9, t=2.75)]),
]
