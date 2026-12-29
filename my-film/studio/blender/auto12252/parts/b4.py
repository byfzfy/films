"""Part b4: the scenes behind, sides, throw, jersey. Everything in ../shots.py can be used here as it is. New names begin with b4_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # Gold: left hand stays on the strap. The elbow of the right arm goes out in front, so that the finger comes back to his own chest
    b4_stare=P(hip=(-.03, 0, .91), lean=-.05, curl=.2, hands=two((.10, .15, 1.16), (.08, -.20, .84)), brow=1.3, wide=1.3, feet=AP),
    b4_back=P(hip=(-.02, .02, .90), lean=.03, curl=.3, tw=.45, hands=two((.10, .15, 1.16), (.16, -.22, .90)), brow=1., wide=1.2, feet=two((-.06, .17, 0), (.08, -.17, 0))),
    b4_me=P(hip=(-.02, 0, .905), lean=.05, curl=.4, hands=two((.08, .25, .84), (.21, -.13, 1.23)), el=[(-.7, .5, -.5), (.6, 1., -.5)], nod=.04, tilt=.10, brow=1.5, wide=1.3, feet=AP),
    b4_me2=P(hip=(-.01, 0, .90), lean=.10, curl=.4, hands=two((.14, .28, .88), (.19, -.12, 1.21)), el=[(-.7, .5, -.5), (.6, 1., -.5)], nod=-.02, tilt=.14, brow=1.6, wide=1.3, feet=AP),
    # Red and Blue: shoulder against shoulder. side: + is to his own left
    b4_rbump=P(hip=(0, .07, .895), lean=.02, side=.17, curl=-.3, hands=two((-.04, .20, .84), (.06, -.34, .92)), feet=WIDE_, brow=-.3),
    b4_rcool=P(hip=(0, .02, .91), lean=-.09, side=.04, curl=-.6, nod=-.08, hands=two((-.02, .22, .86), (.02, -.30, .90)), feet=WIDE_, brow=-.4),
    b4_bready=P(hip=(0, -.03, .91), lean=.0, side=-.07, hands=two((.02, .24, .84), (-.02, -.20, .84)), feet=AP, brow=.1),
    b4_bbump=P(hip=(0, .07, .90), lean=.03, side=.13, hands=two((.08, .36, .96), (-.02, -.20, .86)), feet=AP, brow=.4),
    b4_bcool=P(hip=(0, -.01, .915), lean=-.07, curl=-.5, side=-.03, nod=-.05, hands=two((.0, .27, .88), (-.02, -.21, .85)), feet=AP, brow=-.1),
    # Purple: the right hand comes across the body and flings the cloth out to his right, to our left
    b4_wind0=P(hip=(-.01, .03, .89), lean=.05, tw=.45, hands=two((-.22, .27, .92), (.30, .20, 1.10)), feet=two((-.02, .22, 0), (.06, -.22, 0)), brow=-.1),
    b4_wind=P(hip=(-.02, .07, .86), lean=.09, side=.06, tw=.65, hands=two((-.26, .24, .94), (.24, .31, 1.12)), feet=two((-.02, .22, 0), (.06, -.22, 0)), brow=-.2),
    b4_fling=P(hip=(.03, -.07, .89), lean=.08, side=-.09, tw=-.45, hands=two((-.10, .30, .92), (.30, -.52, 1.42)), feet=two((-.02, .22, 0), (.06, -.22, 0)), brow=-.2),
    b4_after=P(hip=(.02, -.05, .90), lean=.03, side=-.05, tw=-.38, hands=two((-.04, .25, .86), (.22, -.55, 1.30)), feet=two((-.02, .22, 0), (.06, -.22, 0))),
)
b4_fast = A.FAST.update({"b4_fling", "b4_bbump"})
def b4_m(x, y, z, a=0., b=0., c=0.): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(a), 4, "Z") @ Matrix.Rotation(b, 4, "X") @ Matrix.Rotation(c, 4, "Y")
b4_grip = b4_m(0, .17, -.33, 90)     # the cloth hangs from the hand by one shoulder strap, its flat side to us
SHOTS = [
    sh(beat(19), "behind", "court", hold((-4.45, .55, 1.42), (-5.74, 3.40, 1.20), 50, "still: the joke and the hurt are in his body"),
       dict(G=[(-1, "b4_stare", *GATE, -38), (.16, "b4_back", *GATE, 28, .24), (.62, "b4_stare", *GATE, -40, .24), (.84, "b4_me", *GATE, -40, .20), (1.10, "b4_me2", *GATE, -40, .16)]),
       hold=dict(pack=[(-1, ("G", "back"))]), eyes=dict(G=[(-1, (0, .6, 1.7)), (.14, (-6.2, 6.5, 1.3)), (.60, (0, .3, 1.65))]),
       fingers=[dict(who="G", hand="R", on=None, k=[[(0, .5), (.74, .5), (.92, .22)], [(0, .5), (.74, .5), (.92, 1.)], [(0, .5), (.74, .5), (.92, 1.)], [(0, .5), (.74, .5), (.92, 1.)]])], focus="G", fstop=4., fx=[MIST]),
    sh(beat(21), "sides", "court", hold((1.68, -1.95, 1.35), (2.38, 1.5, 1.17), 41, "two against one glance"),
       dict(R=[(-1, "r_proud", .95, 1.40, 12), (-.50, "r_proud", 1.98, 1.66, 12, .66), (.14, "b4_rbump", 2.13, 1.62, 240, .24), (.45, "b4_rcool", 2.10, 1.62, 240, .22)],
            B=[(-1, "b_join", 2.66, 1.50, 188), (.10, "b4_bready", 2.65, 1.50, 240, .24), (.36, "b4_bbump", 2.69, 1.49, 240, .10), (.50, "b4_bcool", 2.66, 1.50, 240, .20)]),
       hit=[.36], hitk=.15, eyes=dict(B=[(-1, "R"), (.44, (-2.4, -.2, 1.45))], R=[(-1, "B"), (.40, (-2.4, -.2, 1.45))]), focus="R", fstop=5.6, fx=[MIST]),
    sh(beat(22), "throw", "court", hold((-.62, -2.80, 1.25), (-.12, .6, 1.20), 34, "one short throw and he belongs somewhere"),
       dict(P=[(-1, "b4_wind0", 0, .60, 243), (-.06, "b4_wind", 0, .60, 249, .24), (.22, "b4_fling", 0, .60, 222, .14), (.42, "b4_after", 0, .60, 219, .26)]),
       hold=dict(shirt=[(-1, ("P", "hangR", b4_grip)), (.32, (-3.0, 1.2, 1.62, 12), .80, .16)]), eyes=dict(P=[(-1, (-4., 0., 1.5))]), fingers=F("P", "R", on=None, k=[(0, .95), (.30, .95), (.38, .1)]), focus="P", fstop=5.6, fx=[MIST]),
    sh(beat(23), "jersey", "court", hold((-3.65, 1.55, 1.45), (0, .60, 1.35), 34, "the cloth comes to us until there is nothing else"),
       dict(P=[(-1, "b4_after", 0, .60, 163), (.12, "p_still", 0, .60, 163, .4)]), eyes=dict(P=[(-1, "camera")]),
       hold=dict(shirt=[(-1, ("P", "back", b4_m(.62, -.24, .08, -45, .55, .60))), (0, (-3.46, 1.50, 1.42, 75.4), .58, .10)]), focus=[(0, "P"), (.25, (-2.2, 1.2, 1.5)), (.55, (-3.40, 1.49, 1.42))], fstop=8., fx=[MIST]),
]
