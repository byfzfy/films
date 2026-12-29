"""Part r1a: the scenes smile, d50offer, d50out. Everything in ../shots.py can be used here as it is. New names begin with r1a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# the shadow offers with its face half to us, so that the smile can be read; the hands stay as they were
POSES = dict(
    r1a_offer0=P_(lean=.14, curl=.5, nod=.06, yaw=-.55, hands=two((.06, .22, .82), (.30, -.14, .84)), feet=A.STEP),
    r1a_offer1=P_(hip=(.05, 0, .84), lean=.34, curl=.6, nod=-.02, yaw=-.60, hands=two((.02, .24, .84), (.52, -.10, .82)), feet=A.STEP),
    r1a_offer2=P_(hip=(.02, 0, .86), lean=.24, curl=.5, nod=.10, yaw=-.45, hands=two((.02, .24, .84), (.44, -.10, .78)), feet=A.STEP))
SHOTS = [
    sh(AT, "smile", "room", push((.02, -1.75, 1.12), (-.90, 1.65, 1.86), 40, "past his bowed head we see the thing that enjoys it", to=((.13, -1.47, 1.14), (-.88, 1.65, 1.90), 42)), dict(S=[(-1, "b1_loom", -1.02, 1.75, -72), (.12, "b1_smug", -1.02, 1.75, -72, .85)], Y=[(-1, "b1_kneel", *RUG)]),
          smile=dict(S=[(0, 0), (.22, 0), (.88, 1)]), count=dict(at=(1.05, 1.05, 3.0), size=.80, zero=-9, dim=1.7), hold={"wpair": [(0, b1_SHOES)]}, eyes=dict(S=[(0, (0, -.4, .9)), (.16, "camera")]), focus="S", fstop=1.8, fx=[dict(k="motes", n=40), dict(k="halo", at=("S", "head"), r=1.3, dz=0, dur=.1, col="#6a35ff", a=.35, t=-1)]),
    sh(AT, "d50offer", "den", push((.80, -3.75, 1.35), (.04, .4, 1.22), 30, "the warm side of the room comes closer, that is the danger", by=.07),
       dict(Y=[(-1, "b2_phoneup", .70, -.10, 215), (.10, "b2_friends", .70, -.10, 215, .24), (round(B, 3), "b2_padlook", .70, -.10, 215, .22), (round(2 * B - .10, 3), "b2_noB", .70, -.10, 215, .14), (round(2 * B + .08, 3), "b2_noA", .70, -.10, 300, .24), (round(2 * B + .22, 3), "b2_go", 1.17, -.04, 350, .38)],
            S=[(-1, "r1a_offer0", -.86, .0, -14), (round(B - .22, 3), "r1a_offer1", -.86, .0, -14, .24), (round(2 * B + .10, 3), "r1a_offer2", -.86, .0, -14, .30)], **b2_F),
       smile=dict(S=[(0, .5), (.5, .9), (1.05, .9), (1.4, .25)]), phone=[(0, "call")], size={"pad": 1.7, "sphone": 1.35},
       hold={"pad": [(0, ("S", "hangR", TR((.10, -.02, .07)) @ Matrix.Rotation(1.0, 4, "X") @ RZ(PI / 2)))], "pad1": [(0, ("F1", "both"))], "pad2": [(0, ("F2", "both"))], "pad3": [(0, ("F3", "both"))], "sphone": [(0, ("Y", "hangL", b2_PH))], "pair": [(0, ("Y", "hangR", b2_SIDE))]}, day=dict(n=50, at=(.35, 2.35, 3.10), size=.55, t=0.)),
    sh(AT, "d50out", "den", hold((-.25, -2.7, 1.45), (1.52, 1.2, 1.12), 34, "we stay in the warm room and see him choose the cold"),
       dict(Y=[(-.40, "b2_go", 1.43, -.08, 55), (-.30, "b2_go", 2.28, 2.35, 78, 1.50)], **b2_F),
       size={"pad": 1.2}, hold={"pad": [(0, (.54, .45, .505, -65))], "pad1": [(0, ("F1", "both"))], "pad2": [(0, ("F2", "both"))], "pad3": [(0, ("F3", "both"))], "pair": [(0, ("Y", "hangR", b2_SIDE))]},
       eyes=dict(Y=[(0, "F3"), (.32, (2.2, 7., 1.7))], F2=[(0, "Y")], F3=[(.35, "Y")]), fx=[dict(k="breath", who="Y", t=.60, dur=1.)]),
]
