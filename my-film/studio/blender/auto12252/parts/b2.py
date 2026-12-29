"""Part b2: the scenes fetch, taps, band, pack. Everything in ../shots.py can be used here as it is. New names begin with b2_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b2_el = [(-.5, .5, -.8), (-.45, .55, -.75)]                      # the tapping elbow hangs, so the arm does not cover chest and ball
POSES = dict(
    # fetch: he takes the ball, comes up with it half way, then holds it like something that is only his
    b2_pick=P(hip=(-.17, 0, .495), lean=1.02, hands=sym(.46, .165, .15), feet=AP, nod=-.20, brow=.7),
    b2_rise=P(hip=(-.10, 0, .74), lean=.48, curl=.6, hands=sym(.38, .165, .66), feet=AP, nod=.05, brow=.8),
    b2_hug=P(hip=(-.02, 0, .90), lean=.10, curl=1.0, hands=sym(.29, .165, 1.02), feet=AP, nod=.30, brow=.9),
    # taps: the hand comes high off the ball, so both taps are seen without sound; afterwards it rests there
    b2_up=P(lean=.06, curl=.6, hands=[(.40, .03, .87), (.45, -.17, 1.36)], el=b2_el, feet=AP, nod=.20, brow=.6),
    b2_tap=P(hip=(-.01, 0, .915), lean=.09, curl=.7, hands=[(.40, .03, .85), (.41, -.05, 1.19)], el=b2_el, feet=AP, nod=.26, brow=.6),
    b2_rest=P(hip=(-.02, 0, .90), lean=.12, curl=1.0, hands=[(.39, .03, .86), (.40, -.05, 1.195)], el=b2_el, feet=AP, nod=.36, brow=.9),
    b2_away=P(hands=sym(.04, .20, .80), lean=-.02, curl=-.2, feet=AP, yaw=.80),
    b2_hark=P(hip=(0, 0, .925), hands=sym(.05, .21, .83), lean=-.03, curl=-.4, feet=AP, yaw=.72, nod=-.10),
    b2_snap=P(hip=(0, 0, .925), hands=sym(.05, .21, .83), lean=-.02, curl=-.3, feet=AP, yaw=-1.22, nod=.04, brow=.5, wide=1.25),
    # band: the hand hangs in front of the leg, then the whole arm gets tight
    b2_hang=P(hands=[(.30, .23, .84), (.04, -.20, .80)], feet=AP),
    b2_fist=P(hands=[(.29, .23, .875), (.04, -.20, .80)], feet=AP),
    # pack: right hand leaves the ball, left hand has the bag already, up, and round onto the back
    b2_grab=P(hip=(-.17, 0, .61), lean=.95, tw=.15, hands=[(.0, .38, .55), (.40, -.18, .32)], feet=AP, nod=-.05, brow=.8),
    b2_swing=P(hip=(-.03, 0, .85), lean=.20, curl=.5, tw=.25, hands=[(-.16, .38, 1.12), (.14, -.20, .92)], feet=AP, nod=.15, brow=.8),
    b2_strap=P(hip=(-.02, 0, .905), lean=.13, curl=.9, nod=.20, hands=sym(.17, .12, 1.18), feet=AP, brow=.8))
b2_G = (-1.05, -.70, 190)                                        # Gold beside the puddle
b2_P = (-2.10, 2.2, 10)                                         # Purple with his back to him
b2_H = (-2.47, 2.05, .95)                                        # Purple's left wrist in "band"
SHOTS = [
    sh(beat(6), "fetch", "court", hold((-1.95, -3.10, .42), (-1.25, -.7, .88), 32, "low beside him, he does not fight back"),
       dict(G=[(-1, "g_left2", .25, -.58, 188), (-.95, "g_left2", *b2_G, 1.18), (.28, "b2_pick", *b2_G, .34), (.74, "b2_rise", *b2_G, .20), (.90, "b2_hug", *b2_G, .40)]),
       ball=[(-1, (-1.48, -.775, .125)), (.62, ("G", "both"), .08)], fingers=F("G"), eyes=dict(G=[(-1, (-1.9, -.85, .1)), (1.0, (-1.75, -.85, .75))]),
       fx=[dict(k="ripple", t=-.3, at=(-1.48, -.775, 0), n=2, size=.6), dict(k="ripple", t=.64, at=(-1.48, -.775, 0), n=2, size=.8), dict(k="drops", t=.66, at=(-1.48, -.775, .08), n=18, size=.75), dict(k="drops", t=.92, at=(-1.42, -.76, .62), n=5, size=.3), dict(k="drops", t=1.12, at=(-1.36, -.76, .82), n=4, size=.25), dict(k="ripple", t=1.22, at=(-1.38, -.78, 0), n=1, size=.35), MIST], focus="G", fstop=5.6),
    sh(bar(2), "taps", "court", hold((-2.0, -2.60, 1.30), (-1.22, 1.0, 1.10), 28, "tap and turning head are one picture: cause and effect"),
       dict(G=[(-1, "b2_up", *b2_G), (-.12, "b2_tap", *b2_G, .12), (.10, "b2_up", *b2_G, .15), (.27, "b2_tap", *b2_G, .11), (.47, "b2_up", *b2_G, .24), (.84, "b2_rest", *b2_G, .34)], P=[(-1, "b2_away", *b2_P), (.08, "b2_hark", *b2_P, .16), (.44, "b2_snap", *b2_P, .20)]),
       ball=[(-1, ("G", "onL"))], fingers=F("G"), fx=[dict(k="drops", t=.02, at=("G", "R"), n=6, size=.4), dict(k="drops", t=.38, at=("G", "R"), n=6, size=.4), MIST], focus="P", fstop=9.),
    sh(beat(10), "band", "court", push((-2.72, 1.05, 1.02), b2_H, 50, "he wears something that does not fit him", by=.12),
       dict(P=[(-1, "b2_hang", -2.10, 2.2, 165), (.24, "b2_fist", -2.10, 2.2, 165, .22)]), fingers=[dict(who="P", hand="L", on=None, k=[(0, .12), (.10, .25), (.22, .15), (.44, .62)])], glow=[dict(at=(-3.05, 1.45, 1.35), k=.30, col="#ffc890")], focus=b2_H, fstop=2.8),
    sh(beat(11), "pack", "court", hold((-3.30, -.75, 1.05), (-2.98, 2.4, .90), 36, "still: he is packing up and nobody stops him"),
       dict(G=[(-1, "b2_hug", -2.70, 2.45, 186), (-.28, "g_down", -2.70, 2.45, 186, .30), (.05, "b2_grab", -2.70, 2.45, 186, .14), (.20, "b2_swing", -2.70, 2.45, 186, .20), (.40, "b2_strap", -2.98, 2.52, 174, .36)]),
       ball=[(-1, ("G", "both")), (.04, (-3.135, 2.405, .125), .04), (.08, (-3.72, 1.98, .125), 1.2)], ballspin=[(.08, 0), (1.28, -.9)], fingers=F("G", "R"),
       hold=dict(pack=[(-1, (-2.826, 2.075, .29, 186)), (.17, ("G", "hangL", Matrix.Translation((.20, 0, -.25))), .05), (.36, ("G", "back"), .18)]), eyes=dict(G=[(-1, (-3.3, 2.3, .1)), (.44, (-6., 3.2, 1.2))]), focus="G", fstop=5.6, fx=[MIST]),
]
