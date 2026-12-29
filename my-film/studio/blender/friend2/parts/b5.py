"""Part b5: the scenes rock, heads, cut. Everything in ../shots.py can be used here as it is. New names begin with b5_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b5_WALL = dict(feet=two((.03, .15, 0), (.00, -.15, 0)))     # rock: his feet never move
b5_BELLY = dict(hip=(0, 0, .13), curl=-.3, feet=sym(-.80, .12, .03), toe=(1.4, 1.4))     # Red and Purple on their bellies at the edge
b5_IN, b5_OUT = (-1., .25, .05), (-.35, .9, .35)     # elbow of an arm that lies on the edge (behind the shoulder) and of the arm that waves
b5_BY = dict(feet=two((.02, .17, 0), (-.02, -.17, 0)))
def b5_P(**k):
    """a pose of this part. motion.relax lifts the hip of every standing pose of a part by .04, so it is taken off here"""
    x, y, z = k["hip"]; return P(**{**k, "hip": (x, y, z - .04 if z >= .84 else z)})
POSES = dict(
    # rock: flat against the wall, higher, down behind his arm with the face away from the blow, out again
    b5_press=b5_P(hip=(-.11, 0, .885), lean=-.10, curl=-.4, hands=two((-.20, .54, 1.12), (-.18, -.54, 1.02)), el=[(-.5, .8, -.4), (-.5, .8, -.4)], nod=-.42, yaw=.30, lx=.7, lz=.7, brow=1.2, wide=1.35, **b5_WALL),
    b5_brace=b5_P(hip=(-.13, 0, .905), lean=-.14, curl=-.6, hands=two((-.21, .58, 1.28), (-.17, -.58, 1.12)), el=[(-.5, .8, -.4), (-.5, .8, -.4)], nod=-.30, yaw=.22, lx=.8, lz=.5, brow=1.3, wide=1.35, **b5_WALL),
    b5_duck=b5_P(hip=(-.12, -.03, .62), lean=.26, curl=.9, hands=two((.27, .07, 1.52), (.24, -.12, 1.00)), el=[(.2, .9, .5),(-.2, .9, -.4)], nod=.18, yaw=-.55, tilt=-.14, side=-.05, brow=1.1, wide=.30, **b5_WALL),
    b5_shake=b5_P(hip=(-.12, -.04, .59), lean=.31, curl=1.1, hands=two((.31, .05, 1.47), (.24, -.10, .97)), el=[(.2, .9, .5),(-.2, .9, -.4)], nod=.24, yaw=-.60, tilt=-.17, side=-.06, brow=1.1, wide=.30, **b5_WALL),
    b5_peek=b5_P(hip=(-.12, -.02, .70), lean=.14, curl=.6, hands=two((.28, .24, 1.34), (.22, -.14, 1.06)), el=[(.1, .9, .0),(-.2, .9, -.4)], nod=.02, yaw=-.05, tilt=-.05, lx=.9, lz=-.3, brow=1.2, wide=1.35, **b5_WALL),
    b5_after=b5_P(hip=(-.11, 0, .84), lean=-.05, curl=.0, hands=two((-.18, .44, 1.00), (.18, -.20, 1.00)), el=[(-.5, .8, -.4), (-.3, .9, -.4)], nod=.16, yaw=.22, lx=.6, lz=-.8, brow=.9, wide=1.25, **b5_WALL),
    # heads: Gold from behind
    b5_up=b5_P(hip=(0, 0, .915), lean=-.10, curl=-.1, hands=two((.06, .23, .77), (.24, -.27, .92)), nod=-.62, yaw=.10, **b5_BY),
    b5_breath=b5_P(hip=(0, .01, .928), lean=-.15, curl=-.6, hands=two((.04, .28, .81), (.24, -.31, .97)), nod=-.66, yaw=.14, **b5_BY),
    b5_sink=b5_P(hip=(-.02, 0, .89), lean=.08, curl=.7, hands=two((.07, .21, .80), (.34, -.20, 1.10)), nod=.34, yaw=-.45, tilt=.05, **b5_BY),
    # heads: the two at the edge
    b5_rlow=b5_P(lean=1.52, hands=two((.50, .26, .07), (.52, -.28, .07)), el=[b5_IN, b5_IN], nod=-.20, brow=1.1, wide=1.3, **b5_BELLY),
    b5_rsee=b5_P(lean=1.38, hands=two((.68, .24, .05), (.68, -.26, .05)), el=[b5_IN, b5_IN], nod=-.40, brow=1.2, wide=1.35, **b5_BELLY),
    b5_rwave=b5_P(lean=1.30, hands=two((.68, .24, .05), (.62, -.50, .52)), el=[b5_IN, b5_OUT ], nod=-.45, brow=.9, wide=1.25, **b5_BELLY),
    b5_rwave2=b5_P(lean=1.31, hands=two((.68, .24, .05), (.66, -.26, .60)), el=[b5_IN, b5_OUT ], nod=-.42, tilt=.12, brow=.9, wide=1.25, **b5_BELLY),
    # Purple's wide arms tear out a spike when they reach forward (skin of build 1.28), so they lie beside his body behind the snow of the edge
    b5_plow=b5_P(lean=1.52, hands=two((.02, .27, .09), (.02, -.27, .09)), el=[(.1, 1, .1), (.1, 1, .1)], nod=-.30, brow=1.0, wide=1.2, **b5_BELLY),
    b5_psee=b5_P(lean=1.38, hands=two((.05, .27, .09), (.05, -.27, .09)), el=[(.1, 1, .1), (.1, 1, .1)], nod=-.50, brow=1.1, wide=1.3, **b5_BELLY),
    b5_pease=b5_P(lean=1.47, hands=two((.03, .27, .09), (.03, -.27, .09)), el=[(.1, 1, .1), (.1, 1, .1)], nod=-.32, tilt=-.20, brow=.5, wide=.85, **b5_BELLY),
    # cut: looks, looks closer, understands, hears something at the wall
    b5_see=b5_P(hip=(0, 0, .91), lean=.07, curl=.5, hands=two((.06, .20, .82), (.36, -.17, 1.08)), nod=.26, yaw=-.14, lz=-.6, lx=-.3, brow=-.2, wide=.95, **b5_BY),
    b5_closer=b5_P(hip=(.02, 0, .905), lean=.12, curl=.7, hands=two((.07, .20, .82), (.38, -.17, 1.17)), nod=.24, yaw=-.18, tilt=.07, lz=-.8, lx=-.4, brow=-.35, wide=.78, **b5_BY),
    b5_knows=b5_P(hip=(-.03, 0, .915), lean=-.06, curl=-.1, hands=two((.05, .22, .84), (.38, -.18, 1.17)), nod=.12, yaw=-.12, lz=-.9, lx=-.4, brow=1.2, wide=1.35, **b5_BY),
    b5_eyes=b5_P(hip=(-.03, 0, .915), lean=-.05, curl=-.1, hands=two((.05, .22, .84), (.37, -.18, 1.16)), nod=.06, yaw=-.16, lz=.5, lx=-1.1, brow=1.0, wide=1.35, **b5_BY),
    b5_turn=b5_P(hip=(-.01, 0, .915), lean=-.02, curl=.0, hands=two((.05, .22, .82), (.34, -.16, 1.12)), nod=-.20, yaw=-.62, lz=.4, lx=-.6, brow=.8, wide=1.3, **b5_BY))
b5_DUST = lambda t, at, size, n, a, dur=1.3: dict(k="puff", t=t, at=at, size=size, n=n, a=a, dur=dur)
b5_HIT = round(T["break_"] + 1.145 - T["rock"], 3)     # the rock strikes the wall
SHOTS = [
    sh(T["rock"], "rock", "ledge", hold((-3.5, -4.7, 1.35), (-.42, -.76, 2.04), 25, "he sees what would have hit him"),
       dict(G=[(0, "b5_press", -1.42, -.30, -90), (.10, "b5_brace", -1.42, -.30, -90, .28), (b5_HIT - .10, "b5_duck", -1.42, -.30, -90, .14), (.72, "b5_shake", -1.42, -.30, -90, .26), (1.02, "b5_peek", -1.42, -.30, -90, .26), (1.32, "b5_after", -1.42, -.30, -90, .34)]),
       rocktime=round(T["rock"] - T["break_"], 3), crack=1., piece=[(0, (1.0, -.6, .02)), (.52, (.95, .2, .20)), (.80, (.90, -.4, .02)), (1.10, (.90, .15, .18)), (1.40, (.90, -.2, .05)), (1.70, (.90, .0, .12))], hold=ONFLOOR, lit={"beacon": [(0, 1.), (b5_HIT, 1.), (b5_HIT + .09, .45), (b5_HIT + .30, 1.15), (1.15, 1.)]}, lampsnow=[(0, 1.), (.7, .8)],
       mouth={"G": [(0, (-.6, .7)), (.40, (-.6, 1.3)), (b5_HIT + .02, (-.9, .25)), (1.02, (-.8, .2)), (1.25, (-.5, .7)), (1.6, (-.3, .35))]}, fingers=[F("G", "R")], hit=[b5_HIT], hitk=1.6, fstop=9.,
       fx=[SN, b5_DUST(b5_HIT, (.3, -.6, 3.4), 5., 14, .09), b5_DUST(b5_HIT, (1.3, -.7, 2.6), 5., 14, .09), b5_DUST(b5_HIT + .10, (-.1, -1.3, .1), 4., 12, .10), b5_DUST(b5_HIT + .12, (.8, -1.5, .1), 4.5, 14, .12),
           dict(k="grit", t=b5_HIT, at=(.6, -.3, 3.1), n=44, wide=1.4, dur=.7, size=1.7), dict(k="grit", t=b5_HIT, at=(.5, -.45, 3.2), n=10, wide=1.3, dur=.25, size=2.8), dict(k="grit", t=b5_HIT + .05, at=(-1.25, -.55, 3.4), n=20, wide=.45, dur=.6, size=1.5)]),
    sh(T["heads"], "heads", "ledge", hold((-.30, -6.0, -.35), (.10, -.35, 3.08), 54, "over his shoulder up to the two who are safe"),
       dict(G=[(0, "b5_up", *GOLDL, 85), (.10, "b5_breath", *GOLDL, 85, .34), (.50, "b5_up", *GOLDL, 85, .26), (.80, "b5_sink", *GOLDL, 85, .34)],
            R=[(0, "b5_rlow", -.56, .48, -90), (.02, "b5_rsee", -.56, .34, -90, .24), (.36, "b5_rwave", -.56, .34, -90, .20), (.60, "b5_rwave2", -.56, .34, -90, .18), (.82, "b5_rwave", -.56, .34, -90, .18), (1.02, "b5_rwave2", -.56, .34, -90, .18)],
            P=[(0, "b5_plow", .46, .54, -90), (.14, "b5_psee", .46, .40, -90, .30), (.68, "b5_pease", .46, .40, -90, .34)]), z={"R": [(0, EDGE_Z)], "P": [(0, EDGE_Z)]}, piece=[(0, (.9, -.5, 0))], hold=ONFLOOR, lit=LIT, lampsnow=.8,
       mouth={"R": [(0, (-.4, .5)), (.35, (.2, 1.2)), (.70, (.5, .7)), (.95, (.4, 1.2))], "P": [(0, (-.5, .3)), (.65, (-.3, .3)), (1.0, (.6, .1))]}, fingers=[F("G", "R")], fx=[SN, b5_DUST(-.5, (.5, -.7, 3.0), 6., 14, .07, 2.2), b5_DUST(-.4, (-.4, -.9, 2.0), 5., 12, .06, 2.0)], fstop=11.),
    sh(T["cut"], "cut", "ledge", push((-.55, -2.05, 1.30), (.14, -.86, 1.42), 42, "nearer to the clean cut, now he understands", by=.10, t=(0., .7)),
       dict(G=[(0, "b5_see", *GOLDL, -125), (.04, "b5_closer", *GOLDL, -125, .30), (.44, "b5_knows", *GOLDL, -125, .16), (.76, "b5_eyes", *GOLDL, -125, .06), (.82, "b5_turn", *GOLDL, -142, .28)]), piece=[(0, (.18, .60, 1.)), (.8, (.18, .60, 1.)), (1.1, (.17, .9, 1.))], hold=ONFLOOR, lit=LIT, lampsnow=.8,
       mouth={"G": [(0, (-.3, .05)), (.42, (-.4, .05)), (.56, (-.9, .55)), (.80, (-.8, .4)), (1.05, (-.4, .2))]}, fingers=[F("G", "R")], fx=[SNSOFT, dict(k="grit", t=.50, at=(-.04, -.55, 2.35), n=9, wide=.12, dur=.35, size=.8)]),
]
