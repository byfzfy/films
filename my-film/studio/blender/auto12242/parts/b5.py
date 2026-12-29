"""Part b5: the scenes bin, piece, grip, breath, laces. Everything in ../shots.py can be used here as it is. New names begin with b5_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b5_F = two((-.03, .10, 0), (.07, -.10, 0))                          # the feet of "slump": he does not step between the scenes
# hip heights: the film adds .04 to every standing pose of a part, and moves the hands of a seat between .5 and .6, so they are written .04 lower and .605 here
b5_OVER = dict(hip=(-.03, 0, .845), lean=.17, curl=1.1, nod=.44, yaw=.30, brow=.9, wide=.8, feet=b5_F)
b5_EL = [(-.7, .7, -.3), (-.1, .3, -1.)]                            # right elbow low, so the hand lies level over the shoes
POSES = dict(
    b5_over=P_(**{**b5_OVER, "hands": two((-.04, .20, .80), (.55, -.05, 1.12))}),
    b5_sag=P_(**{**b5_OVER, "nod": .54, "lean": .20, "hands": two((-.03, .20, .79), (.55, -.05, 1.075))}),
    b5_loose=P_(hip=(0, 0, .885), lean=.08, curl=.8, nod=.50, hands=two((-.03, .20, .80), (.288, -.446, 1.09)), feet=b5_F, el=b5_EL),
    b5_tight=P_(hip=(0, 0, .885), lean=.02, curl=.3, nod=.42, hands=two((-.03, .20, .80), (.265, -.440, 1.135)), feet=b5_F, el=b5_EL),
    b5_low=P_(hip=(-.03, 0, .845), lean=.20, curl=1.25, nod=.60, brow=1., wide=.35, hands=two((.08, .18, .78), (.13, -.25, .80)), feet=A.APART),
    b5_sink=P_(hip=(-.04, 0, .825), lean=.25, curl=1.45, nod=.68, brow=1., wide=.30, hands=two((.10, .17, .76), (.15, -.24, .785)), feet=A.APART),
    b5_fill=P_(hip=(.01, 0, .895), lean=-.11, curl=-1.0, nod=-.12, brow=.1, wide=1.2, hands=two((-.02, .27, .84), (.06, -.295, .845)), feet=A.APART),
    b5_calm=P_(hip=(0, 0, .890), lean=-.05, curl=-.7, nod=.02, brow=-.12, wide=1.05, hands=two((.0, .25, .82), (.08, -.28, .83)), feet=A.APART),
    b5_tie=Q("sit", hip=(0, 0, .605), lean=.88, curl=.8, nod=.10, yaw=.25, hands=two((.52, .15, .26), (.52, .05, .26))),
    b5_dip=Q("sit", hip=(0, 0, .605), lean=.95, curl=.9, nod=.14, yaw=.25, hands=two((.52, .13, .23), (.52, .07, .23))),
    b5_pull=Q("sit", hip=(0, 0, .605), lean=.66, curl=.3, nod=.10, yaw=.30, hands=two((.62, .30, .46), (.62, -.10, .46))),
    b5_up=Q("sit", hip=(0, 0, .605), lean=.62, curl=.1, nod=-.34, yaw=.34, hands=two((.61, .29, .45), (.61, -.09, .45))),
    b5_uneasy=P_(hip=(-.05, 0, .86), lean=-.14, curl=.7, nod=.02, hands=two((.20, .20, 1.00), (.16, -.20, .94)), feet=A.APART))
b5_HOOK = RZ(-.96) @ TR((.045, 0, -.262))                           # shoes over the bin, toes to the left, while he is turned half to us
b5_HELD = RZ(-.96) @ TR((.030, -.030, -.212))                       # pulled up into the closed fist
SHOTS = [
    sh(AT, "bin", "room", hold((-1.25, -3.0, 1.02), (-1.52, .28, 1.02), 40, "nothing moves: he has to decide this alone"), Y((-1.0, "slump", -1.30, .28, 180), (-.12, "b5_over", -1.30, .28, 180, .62), (.62, "b5_sag", -1.30, .28, 180, .36)),
       look="roomcold", grey=dict(Y=.45), fingers=dict(Y=("R", [(.50, .95), (.90, .35)])), hold={"wpair": [(0, ("Y", "hangR", GRIP))]}, fx=[dict(k="motes", n=26, col="#c8d4ff")]),
    sh(AT, "piece", "room", push((-.98, -2.05, .62), (-1.14, -.40, .36), 40, "one piece is left, and the hill is in it", by=.22, ease=(.1, .5)), Y((-1, "b5_sag", -1.30, .28, 180)),
       look="roomcold", grey=dict(Y=.45), hold={"wpair": [(0, ("Y", "hangR", GRIP))], "piecelow": [(0, (-1.12, -.42, 0, 14)), (.02, (-1.12, -.42, 0, 4), .40)]}, focus=(-1.12, -.42, .22), fstop=2.8, fx=[dict(k="halo", t=-.1, at=(-1.12, -.50, .24), dz=0, r=.80, dur=.2, col="#ffb52a", a=.5), dict(k="motes", n=60)]),
    sh(AT, "grip", "room", push((-2.30, -.80, 1.42), (-1.84, .28, 1.03), 46, "the hand answers before he does", by=.12), Y((-1, "b5_loose", -1.30, .28, 235), (.12, "b5_tight", -1.30, .28, 235, .28)),
       look=("roomcold", "roomgold", .1, .9), grey=dict(Y=[(.1, .45), (.45, 0)]), shine=dict(Y=[(.1, .1), (.45, .9)]), fingers=dict(Y=("R", [(.06, .30), (.36, 1)])), hold={"wpair": [(0, ("Y", "hangR", b5_HOOK)), (.14, ("Y", "hangR", b5_HELD), .20)]}, focus=(-1.84, .20, 1.08), fstop=3.2),
    sh(AT, "breath", "room", push((-1.70, -2.60, 1.34), (-1.34, .28, 1.24), 44, "slowly to the lowered head, until it comes up", to=((-1.50, -1.34, 1.54), (-1.32, .28, 1.56), 48)), Y((-1, "b5_low", -1.30, .28, -105), (0, "b5_sink", -1.30, .28, -105, .24), (.22, "b5_fill", -1.30, .28, -105, .52), (.72, "b5_calm", -1.30, .28, -105, .3)), wind=(.3, 1.7),
       look=("roomcold", "roomgold", -.4, .45), grey=dict(Y=0.), gold=[(.1, 0), (.8, 1)], eyelight=dict(Y=[(.40, 0), (.62, 1)]), shine=dict(Y=[(0, .5), (.7, .65)]), hold={"wpair": [(0, ("Y", "hangR", GRIP))]}, focus="Y", fx=[dict(k="halo", t=.36, at=("Y", "head"), dz=0, r=1.25, dur=.62, col="#ffb52a", a=.36), dict(k="embers", n=60, col="#ffc84a"), dict(k="motes", n=90)]),
    sh(AT, "laces", "room", crane((.98, -1.20, .66), (1.14, .62, .66), ((.98, -1.06, .28), (1.12, .62, .62)), 27, "down to the laces first, then we see who is afraid of them", t=(0., .8)), dict(Y=[(-1, "b5_tie", 1.80, .72, 180), (.06, "b5_dip", 1.80, .72, 180, .2), (.27, "b5_pull", 1.80, .72, 180, .24), (.60, "b5_up", 1.80, .72, 180, .3)], S=[(-1, "stare", .80, 1.98, -61), (.58, "b5_uneasy", .64, 2.24, -61, .32)]),
       look="roomgold", gold=1., wear=WORN, eyelight=LIT, shine=dict(Y=.6), smile=dict(S=[(0, .8), (.46, .8), (.62, 0)]), eyes=dict(S=[(0, "Y")]), focus=[(0, 1.75), (.54, 1.75), (.76, 3.2)], fstop=1.8, hit=[round(B, 3)], hitk=.25, fx=[dict(k="lace", who="Y", foot="L", size=1.5, keys=[(.18, 0), (round(B, 3), 1)]), dict(k="motes", n=70)]),
]
