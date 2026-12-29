"""Part r1d: the scenes mark, cocoa, cup, notwarm, burn. Everything in ../shots.py can be used here as it is. New names begin with r1d_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- mark: he steadies his own wrist while she follows the line. The right hand never leaves its place; its wrist is bent (wr) so that the palm lies open to Juno and to the camera and the scar is seen from the front, not from its edge
r1d_PM = dict(tw=-.25, el=[(-.95, .25, -.3), (-.2, .8, -1.)], feet=A.APART, wr=(None, (.62, -1.04, -.11)))
r1d_palm = P(**r1d_PM, lean=.03, curl=.2, nod=.34, yaw=.85, hands=two((-.02, .24, .80), (.21, .24, 1.04)))
# a bent wrist is lost while one pose melts into the next (mixp does not know wr), so both keep ONE pose here and move by cling and eyes only
r1d_YK = (-.36, .10, -92)
r1d_LINE = [(x - .012, y - .018, z) for x, y, z in b6_LINE]            # her fingertips on the pale line itself
r1d_SHAKE = [(t, t + .01, "R", (-.2066, -.040, .686 + d)) for t, d in ((2.90, .022), (3.07, .018), (3.24, .014))]
r1d_WRIST = [(.90, 2.62, "L", (-.205, .065, .555)), (1.03, 2.47, "L", (-.212, .020, .585)), (1.16, 2.32, "L", (-.219, -.017, .612))]      # up under his own wrist, and down again the same way
# ---- notwarm: the cup lies against the edge of the cheek, never in front of the face and never in the head
r1d_cheek = P(**_SK, lean=.04, curl=.3, nod=.10, tilt=-.20, hands=two((.365, .150, 1.165), (.375, .010, 1.155)), el=b7_DN)
r1d_cheek1 = P(**_SK, lean=.05, curl=.5, nod=.22, tilt=-.34, side=.02, hands=two((.400, .165, 1.170), (.410, .025, 1.160)), el=b7_DN)
# ---- burn: nobody waits like a doll
r1d_ylean = P(**_SK, lean=.17, curl=.5, nod=.12, hands=sym(.53, .07, 1.01), el=b7_DN)
r1d_yback = P(**_SK, lean=.02, curl=.3, nod=.20, tilt=-.10, hands=sym(.46, .07, 1.05), el=b7_DN)
r1d_peek2 = P(**_SK, lean=.05, side=-.17, tw=-.16, curl=.2, nod=.06, yaw=-.2, hands=sym(.45, .07, 1.05), el=b7_DN)
r1d_grub = P(**_SK, lean=.12, curl=.9, nod=.24, tilt=-.10, hands=two((.40, .065, .95), (.33, -.065, .95)), el=b7_DN)
r1d_gdeep = P(**_SK, lean=.04, curl=.3, nod=.10, tilt=.04, hands=two((.33, .065, .98), (.39, -.065, .98)), el=b7_DN)
r1d_read = P(**_SK, lean=.17, curl=.8, nod=.50, hands=sym(.42, .17, 1.05), el=b7_DN)
r1d_sway = P(**_SK, lean=.06, curl=.3, nod=.28, tilt=.14, side=.05, hands=sym(.38, .17, .95), el=b7_DN)
r1d_up2 = P(**_SK, lean=.12, curl=.3, nod=.02, tilt=-.14, hands=two((.42, .21, .96), (.42, -.13, 1.07)), el=b7_DN)
r1d_POSES = dict(r1d_palm=r1d_palm, r1d_cheek=r1d_cheek, r1d_cheek1=r1d_cheek1, r1d_ylean=r1d_ylean, r1d_yback=r1d_yback, r1d_peek2=r1d_peek2, r1d_grub=r1d_grub, r1d_gdeep=r1d_gdeep, r1d_read=r1d_read, r1d_sway=r1d_sway, r1d_up2=r1d_up2)
r1d_reg = [A.POSES.update(r1d_POSES), SMO.BUSY.update(r1d_POSES)]
SHOTS = [
    sh(word("s14", None, -.1), "mark", "kitchen", push((-.05, -.95, 1.56), (-.12, .04, .80), 58, "the one mark that stays", to=((-.03, -.36, 1.50), (-.14, -.03, .76), 74), t=(.0, .50)),
       dict(YK=[st("r1d_palm", *r1d_YK)], JK=[st("b6_trace", *b6_JK)]),
       eyes=dict(YK=[(0, (-.095, -.324, .985)), (.40, (-.110, -.290, .935)), (1.45, (.10, -.10, 1.20)), (2.10, (-.095, -.324, .985))], JK=[(0, (-.26, .08, .914)), (.85, (-.26, .00, .96)), (1.70, (-.36, .05, 1.15)), (2.45, (-.26, .08, .914))]),
       look=("kitmorn", "kitthin", .0, 1.6), cling=dict(YK=r1d_WRIST + r1d_SHAKE, JK=[(-1, .80, "R", r1d_LINE[0]), (1.05, 1.35, "R", r1d_LINE[1]), (1.55, 1.85, "R", r1d_LINE[2]), (2.05, 2.35, "R", r1d_LINE[3]), (2.55, 9, "R", r1d_LINE[4])]),
       ache=[(0, .22), (2.7, .25), (3.05, .75), (3.5, .4)], fingers=dict(YK="open", JK="open"), hold=dict(nbclosed=[(0, ("JK", "hangL", RX(.3)))]), size=dict(nbclosed=KID)),
    sh(sec(92), "cocoa", "kitchen", hold((-.62, -3.6, 1.30), (-.62, .5, 1.08), 52, "one hour of love in one still picture"),
       dict(G=[st("b7_stir", .90, .58, 0), (3.45, "b7_reach", .90, .58, 0, .55), (4.12, "b7_smell", .90, .58, 0, .65)], YK=[st("b7_wait", *SEATL), (1.7, "b7_bored", *SEATL, .9), (4.15, "b7_there", *SEATL, .35)]),
       later="another afternoon: he sits at the table and waits, the pot is already on the stove", look=("kitwarm", "kitthin", .8, 4.6), z=dict(YK=ZKL), clock=[(0, 4), (4.9, 5)], fire=[(0, 1), (5, .7)], show=("pot",), pane="spring", swap=[(1.5, "pane_spring", "pane_day"), (2.8, "pane_day", "pane_winter"), (3.9, "pane_winter", "pane_dusk")],
       lay=dict(apple=[(0, (-2.3, 1.95, 1.15)), (4.6, (.9, 1.95, 1.9))]), size=dict(apple=.01), lit=dict(apple=[(0, .55), (2.6, .5), (4.4, 0)]),
       hold=dict(spoon=[(0, ("G", "hangR", RX(PI)))], cup=[(0, (1.21, .72, .78)), (4.05, ("G", "hangL", TR((.06, 0, .02))), .15)]), eyes=dict(YK=[(0, "G"), (.9, (-1.1, 2.36, 1.95)), (1.9, "G"), (3.0, (-1.1, 2.36, 1.95)), (4.1, "G")]),
       fx=[dict(k="steam", t=0, at=(1.46, .55, .95), size=1.3), dict(k="steam", t=4.0, at=("G", "L"), size=.8)]),
    sh(word("s16", None, -.1), "cup", "kitchen", push((-1.35, -1.25, 1.28), (-2.27, .80, 1.13), 53,"the best thing in this house goes from old hands to young ones", by=.12),
       dict(YK=[st("b7_want", -2.62, .55, 20), (.08, "b7_take", -2.62, .55, 20, .42), (.90, "b7_mine", -2.62, .55, 0, .5)], G=[st("b7_hold_out", *b7_CHAIR), (.72, "b7_letgo", *b7_CHAIR, .26), (1.05, "b7_empty", *b7_CHAIR, .5)]),
       later="the cup is full and Grandpa has carried it from the stove to the table", look="kitthin", z=dict(YK=ZKL), fingers=b7_GRIP, hold=dict(cup=[(0, ("G", "both", b7_CUP)), (.62, ("YK", "both", b7_CUP), .2)]), eyes=dict(YK=[(0, "G"), (.9, (-2.30, .65, .80))]), fx=[dict(k="steam", t=0, at=(-2.36, .72, .97), size=.6)]),
    sh(word("s16", "It", -.35), "notwarm", "kitchen", hold((-1.86, -.13, 1.02), (-2.42, .49, .90), 50, "nothing happens, and that is the terrible thing"),
       dict(YK=[st("b7_cup0", *SEATL), (.35, "b7_cup1", *SEATL, .6), (1.45, "r1d_cheek", *SEATL, .75), (2.75, "r1d_cheek1", *SEATL, .6)]),
       look="kitthin", z=dict(YK=ZKL), ache=.15, fingers=b7_GRIP, hold=dict(cup=[(0, ("YK", "both", b7_CUP))]), fx=[dict(k="steam", t=0, at=("YK", "L"), size=.55)], focus=[(0, (-2.29, .50, .81)), (1.45, (-2.29, .50, .81)), (2.1, (-2.38, .55, .92))], fstop=4.0),
    sh(word("s17", None, -.1), "burn", "kitchen", hold((-3.0, -1.5, 1.18), (-1.43, .44, .95), 47, "the old hands get warm and the young ones do not"),
       dict(YK=[st("b7_cup0", *SEATL), (.20, "r1d_ylean", *SEATL, .80), (1.10, "r1d_yback", *SEATL, .75), (1.9, "b7_cup1", *SEATL, .6), (3.0, "b7_peek", *SEATL, .8), (3.95, "r1d_peek2", *SEATL, .8)],
            G=[st("b7_gcup", *SEATR), (.35, "b7_gin", *SEATR, .8), (1.4, "b7_gsink", *SEATR, .9), (2.32, "r1d_grub", *SEATR, .6), (2.95, "r1d_gdeep", *SEATR, .65), (3.65, "b7_gcup", *SEATR, .9)],
            JK=[st("b7_turn0", *STOOL, 215), (.30, "r1d_read", *STOOL, 215, .75), (1.15, "r1d_sway", *STOOL, 215, .70), (1.90, "b7_turn0", *STOOL, 215, .6), (2.6, "b7_up", *STOOL, 215, .5), (3.35, "r1d_up2", *STOOL, 215, .7), (4.20, "b7_up", *STOOL, 215, .6)]),        # Juno sits behind them from here on: in turnbook she is no surprise from nowhere
       look="kitthin", show=("stool",), z=dict(YK=ZKL, G=-.03, JK=ZST), fire=.8, fingers=b7_GRIP, hold=dict(cup1=[(0, ("YK", "both", b7_CUP))], cup2=[(0, ("G", "both", b7_CUP))], nbclosed=[(0, ("JK", "both", NBC))]), size=dict(nbclosed=KID), eyes=dict(YK=[(0, "G"), (1.9, (-2.29, .55, .95)), (2.9, (1.2, -.9, .5))], JK=[(0, (-.6, .0, .4)), (2.6, "YK")]), fx=[dict(k="steam", t=0, at=("G", "L"), size=.7), dict(k="steam", t=0, at=("YK", "L"), size=.6)], fstop=4.0),
]
