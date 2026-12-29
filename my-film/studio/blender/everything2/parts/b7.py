"""Part b7: the scenes cocoa, cup, notwarm, burn, nods, turnbook. Everything in ../shots.py can be used here as it is. New names begin with b7_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- movements. Elbows hang down, so that no arm hides a head. The head of a child is .28 wide on each side: a cup stays outside of it
b7_DN = [(-.15, .30, -1.)] * 2                                          # elbows down, close to the body
b7_BACK = (-.7, .7, .1)
def b7_ring(a, lean=.17): return P(lean=lean + .025 * math.cos(a), curl=.7, nod=.34, hands=two((-.14, .10, .97), (.575 + .065 * math.cos(a), -.03 + .065 * math.sin(a), 1.11)), el=[b7_BACK, (-.5, .5, -.8)], feet=A.APART)      # old man at the pot: one hand on his back, the spoon goes round
b7_reach = dict(b7_ring(0), lean=.24, nod=.40, hands=two((.30, .145, .84), (.64, -.03, 1.11)), el=[(-.5, .6, -.6), (-.5, .5, -.8)])        # the left hand goes to the cup beside the pot
b7_smell = dict(b7_ring(0), lean=.08, nod=.30, hands=two((.40, .06, 1.34), (.60, -.05, 1.10)), el=[(-.1, .5, -1.), (-.5, .5, -.8)])       # lifts the full cup under his nose
b7_ft = lambda a, b: [(.36 + a, .10, .10), (.36 + b, -.10, .10)]        # legs of a child that do not reach the floor
b7_wait0 = P(hip=(0, 0, .56), feet=b7_ft(.10, -.10), lean=.22, curl=.5, nod=.10, hands=sym(.52, .09, 1.01), el=b7_DN)
b7_wait1 = P(hip=(0, 0, .56), feet=b7_ft(-.10, .10), lean=.25, curl=.6, nod=.12, hands=sym(.52, .09, 1.01), el=b7_DN)
b7_bored = P(hip=(0, 0, .56), feet=b7_ft(.02, -.02), lean=.40, curl=1.1, nod=.30, side=-.08, tilt=-.22, hands=two((.62, .07, 1.0), (.58, -.10, 1.01)), el=b7_DN)      # sinks over the table: an hour is long
b7_there = P(hip=(0, 0, .56), feet=b7_ft(.0, .04), lean=.04, curl=.0, nod=-.05, hands=sym(.46, .15, 1.01), el=b7_DN)                      # straight at once: it is ready
b7_hold_out = P(hip=(-.08, 0, .84), lean=.42, curl=.6, nod=.30, hands=sym(.54, .075, .93), el=b7_DN, feet=A.STEP)
b7_letgo = P(hip=(-.06, 0, .86), lean=.34, curl=.6, nod=.28, hands=sym(.44, .20, .94), el=b7_DN, feet=A.STEP)                             # hands stay open under it for a moment: careful, hot
b7_empty = P(hip=(-.04, 0, .89), lean=.14, curl=.6, nod=.26, hands=sym(.20, .27, .97), el=b7_DN, feet=A.STEP)
b7_want = P(**_SK, lean=.02, curl=.2, nod=-.08, hands=sym(.36, .14, 1.02), el=b7_DN)
b7_take = P(**_SK, lean=.14, tw=.15, nod=-.02, hands=two((.42, .26, 1.17), (.48, .12, 1.17)), el=b7_DN)
b7_mine = P(**_SK, lean=.05, curl=.4, nod=.28, hands=sym(.50, .07, 1.02), el=b7_DN)
b7_cup0 = P(**_SK, lean=.06, curl=.4, nod=.26, hands=sym(.50, .07, 1.02), el=b7_DN)                                                      # the cup stands on the edge of the table, both hands round it
b7_cup1 = P(**_SK, lean=.13, curl=.7, nod=.42, hands=sym(.48, .065, 1.02), el=b7_DN)                                                     # holds it tighter, looks in
b7_cheek = P(**_SK, lean=.04, curl=.3, nod=.10, tilt=-.20, hands=two((.31, -.08, 1.10), (.30, -.22, 1.09)), el=b7_DN)
b7_cheek1 = P(**_SK, lean=.05, curl=.5, nod=.24, tilt=-.34, side=-.05, hands=two((.30, -.09, 1.12), (.29, -.23, 1.11)), el=b7_DN)       # presses it harder: nothing
b7_peek = P(**_SK, lean=.10, side=-.24, tw=-.22, curl=.1, nod=-.04, yaw=-.2, hands=sym(.49, .07, 1.02), el=b7_DN)                        # leans out to see past Grandpa
b7_gcup = P(**_SK, lean=.12, curl=.7, nod=.30, hands=sym(.37, .07, .92), el=b7_DN)
b7_gin = P(**_SK, lean=-.03, curl=-.1, nod=.02, hands=sym(.34, .07, 1.00), el=b7_DN)                                                     # breathes in, the shoulders go up
b7_gsink = P(**_SK, lean=.17, curl=1.2, nod=.34, tilt=.08, hands=sym(.35, .065, .90), el=b7_DN)                                          # and sink with the sigh
b7_gback = P(hip=(.02, 0, .56), feet=A.SEAT, lean=-.17, curl=.0, nod=-.06, hands=sym(.27, .07, .94), el=b7_DN)
b7_nod0 = P(**_SK, lean=-.05, curl=.0, nod=-.15, hands=sym(.53, .07, 1.02), el=b7_DN)
b7_nod1 = P(**_SK, lean=.25, curl=.9, nod=.60, hands=sym(.56, .07, 1.02), el=b7_DN)
b7_sip = P(**_SK, lean=-.04, curl=.0, nod=-.16, hands=sym(.33, .07, 1.14), el=b7_DN)
b7_sip1 = P(**_SK, lean=-.08, curl=.0, nod=-.26, hands=sym(.31, .07, 1.17), el=b7_DN)
b7_turn0 = P(**_SK, lean=.10, curl=.5, nod=.38, hands=sym(.40, .17, .98), el=b7_DN)
b7_turn1 = P(**_SK, lean=.12, curl=.5, nod=.42, hands=two((.42, .10, 1.06), (.38, -.20, .92)), el=b7_DN)
b7_write0 = P(**_SK, lean=.17, curl=.7, nod=.46, hands=two((.40, .22, .90), (.42, -.10, 1.00)), el=b7_DN)
b7_write1 = P(**_SK, lean=.17, curl=.7, nod=.46, hands=two((.40, .22, .90), (.45, -.02, 1.01)), el=b7_DN)
b7_up = P(**_SK, lean=.05, curl=.2, nod=-.12, hands=two((.40, .22, .90), (.40, -.12, 1.02)), el=b7_DN)
b7_wash0 = P(lean=.24, curl=.7, nod=.40, hands=two((.40, .12, 1.02), (.46, -.10, 1.04)), feet=A.APART)
b7_wash1 = P(lean=.24, curl=.7, nod=.40, hands=two((.44, .08, 1.04), (.38, -.06, 1.02)), feet=A.APART)
b7_CLIPS = dict(b7_stir=("loop", 1.8, [(1.8 * i / 8, b7_ring(-PI * i / 4), "l") for i in range(9)]), b7_wait=_shk(b7_wait0, b7_wait1, 1.1), b7_write=_shk(b7_write0, b7_write1, .30), b7_nodding=_shk(b7_nod0, b7_nod1, .40), b7_wash=_shk(b7_wash0, b7_wash1, .8))
b7_POSES = dict(b7_reach=b7_reach, b7_smell=b7_smell, b7_bored=b7_bored, b7_there=b7_there, b7_hold_out=b7_hold_out, b7_letgo=b7_letgo, b7_empty=b7_empty, b7_want=b7_want, b7_take=b7_take, b7_mine=b7_mine, b7_cup0=b7_cup0, b7_cup1=b7_cup1, b7_cheek=b7_cheek, b7_cheek1=b7_cheek1, b7_peek=b7_peek, b7_gcup=b7_gcup, b7_gin=b7_gin, b7_gsink=b7_gsink, b7_gback=b7_gback, b7_nod0=b7_nod0, b7_nod1=b7_nod1, b7_sip=b7_sip, b7_sip1=b7_sip1, b7_turn0=b7_turn0, b7_turn1=b7_turn1, b7_up=b7_up)
b7_reg = [A.POSES.update(b7_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b7_CLIPS.items()}), A.CLIPS.update(b7_CLIPS), SMO.BUSY.update({*b7_POSES, *b7_CLIPS})]
b7_CUP = TR((0, 0, .045))                                               # chip to the camera, handle between the wrists
b7_GRIP = dict(YK="grip")
b7_CHAIR = (-2.0, 1.12, 222.6)                                          # Grandpa behind the corner of the table: the cup goes over it, and nobody stands before it
SHOTS = [
    sh(sec(92), "cocoa", "kitchen", hold((-.62, -3.6, 1.30), (-.62, .5, 1.08), 52, "one hour of love in one still picture"),
       dict(G=[st("b7_stir", .90, .58, 0), (3.45, "b7_reach", .90, .58, 0, .55), (4.12, "b7_smell", .90, .58, 0, .65)], YK=[st("b7_wait", *SEATL), (1.7, "b7_bored", *SEATL, .9), (4.15, "b7_there", *SEATL, .35)]),
       look=("kitwarm", "kitthin", .8, 4.6), z=dict(YK=ZKL), clock=[(0, 4), (4.9, 5)], fire=[(0, 1), (5, .7)], show=("pot",), pane="spring", swap=[(1.5, "pane_spring", "pane_day"), (2.8, "pane_day", "pane_winter"), (3.9, "pane_winter", "pane_dusk")],
       lay=dict(apple=[(0, (-2.3, 1.95, 1.15)), (4.6, (.9, 1.95, 1.9))]), size=dict(apple=.01), lit=dict(apple=[(0, .55), (2.6, .5), (4.4, 0)]),
       hold=dict(spoon=[(0, ("G", "hangR", RX(PI)))], cup=[(0, (1.21, .72, .78)), (4.05, ("G", "hangL", TR((.06, 0, .02))), .15)]), eyes=dict(YK=[(0, "G"), (.9, (-1.1, 2.36, 1.95)), (1.9, "G"), (3.0, (-1.1, 2.36, 1.95)), (4.1, "G")]),
       fx=[dict(k="steam", t=0, at=(1.46, .55, .95), size=1.3), dict(k="steam", t=4.0, at=("G", "L"), size=.8)]),
    sh(word("s16", None, -.1), "cup", "kitchen", push((-1.35, -1.25, 1.28), (-2.27, .80, 1.13), 53,"the best thing in this house goes from old hands to young ones", by=.12),
       dict(YK=[st("b7_want", -2.62, .55, 20), (.08, "b7_take", -2.62, .55, 20, .42), (.90, "b7_mine", -2.62, .55, 0, .5)], G=[st("b7_hold_out", *b7_CHAIR), (.72, "b7_letgo", *b7_CHAIR, .26), (1.05, "b7_empty", *b7_CHAIR, .5)]),
       look="kitthin", z=dict(YK=ZKL), fingers=b7_GRIP, hold=dict(cup=[(0, ("G", "both", b7_CUP)), (.62, ("YK", "both", b7_CUP), .2)]), eyes=dict(YK=[(0, "G"), (.9, (-2.30, .65, .80))]), fx=[dict(k="steam", t=0, at=(-2.36, .72, .97), size=.6)]),
    sh(word("s16", "It", -.1), "notwarm", "kitchen", hold((-1.86, -.13, 1.02), (-2.42, .49, .90), 50, "nothing happens, and that is the terrible thing"),
       dict(YK=[st("b7_cup0", *SEATL), (.35, "b7_cup1", *SEATL, .6), (1.45, "b7_cheek", *SEATL, .75), (2.75, "b7_cheek1", *SEATL, .6)]),
       look="kitthin", z=dict(YK=ZKL), ache=.15, fingers=b7_GRIP, hold=dict(cup=[(0, ("YK", "both", b7_CUP))]), fx=[dict(k="steam", t=0, at=("YK", "L"), size=.55)], focus=[(0, (-2.29, .50, .81)), (1.45, (-2.29, .50, .81)), (2.1, (-2.42, .42, .88))], fstop=4.0),
    sh(word("s17", None, -.1), "burn", "kitchen", hold((-3.0, -1.5, 1.18), (-1.43, .44, .95), 47, "the old hands get warm and the young ones do not"),
       dict(YK=[st("b7_cup0", *SEATL), (1.9, "b7_cup1", *SEATL, .5), (3.0, "b7_peek", *SEATL, .8)], G=[st("b7_gcup", *SEATR), (.35, "b7_gin", *SEATR, .8), (1.4, "b7_gsink", *SEATR, .9), (3.6, "b7_gcup", *SEATR, .9)]),
       look="kitthin", z=dict(YK=ZKL, G=-.03), fire=.8, fingers=b7_GRIP, hold=dict(cup1=[(0, ("YK", "both", b7_CUP))], cup2=[(0, ("G", "both", b7_CUP))]), eyes=dict(YK=[(0, "G"), (1.9, (-2.29, .55, .75)), (2.9, (1.2, -.9, .5))]), fx=[dict(k="steam", t=0, at=("G", "L"), size=.7), dict(k="steam", t=0, at=("YK", "L"), size=.6)], fstop=4.0),
    sh(word("s18", None, -.1), "nods", "kitchen", hold((-2.10, -1.75, 1.20), (-1.80, .55, 1.0), 52, "he nods too often, and only we notice"),
       dict(YK=[st("b7_nod0", *SEATL), (.10, "b7_nodding", *SEATL, .1), (2.02, "b7_sip", *SEATL, .4), (2.5, "b7_sip1", *SEATL, .35)], G=[st("b7_gcup", *SEATR), (.75, "b7_gback", *SEATR, .8)]),
       look="kitthin", z=dict(YK=ZKL, G=-.03), fire=.8, fingers=b7_GRIP, hold=dict(cup1=[(0, ("YK", "both", b7_CUP))], cup2=[(0, ("G", "both", b7_CUP))]), fx=[dict(k="steam", t=0, at=("G", "L"), size=.7), dict(k="steam", t=0, at=("YK", "L"), size=.6)], fstop=4.0),
    sh(sec(112), "turnbook", "kitchen", rack((-3.90, -.10, 1.20), (-.60, .72, .92), 82, "somebody did notice, and starts a second list", 1.40, 3.75, .10, .4),
       dict(YK=[st("b7_sip1", *SEATL), (.9, "b7_cup0", *SEATL, .6)], JK=[st("b7_turn0", *STOOL, 215), (.05, "b7_turn1", *STOOL, 215, .3), (.4, "b7_turn0", *STOOL, 215, .2), (.66, "b7_write", *STOOL, 215, .18), (1.38, "b7_up", *STOOL, 215, .25)], G=[st("b7_wash", 1.9, 1.40, 90)]),
       look="kitthin", show=("stool",), z=dict(YK=ZKL, JK=ZST), fire=.8, fingers=b7_GRIP, eyes=dict(JK=[(0, (-.6, .0, .4)), (1.38, (-2.62, .55, 1.0))]),
       hold=dict(cup=[(0, ("YK", "both", b7_CUP))], nbclosed=[(0, ("JK", "both", NBC)), (.08, ("JK", "both", NBC @ RX(PI)), .42), (.62, AWAY)], nbblank=[(0, AWAY), (.62, ("JK", "both", NB))], pencil=[(0, ("JK", "R", PENCIL))]), size=dict(nbclosed=KID, nbblank=KID), fx=[dict(k="steam", t=0, at=("YK", "R"), size=.7)], fstop=2.0),
]
