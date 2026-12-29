"""Part b28: the scenes offer, over, dark, ring, laces. Everything in ../shots.py can be used here as it is. New names begin with b28_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b28_AWAY = dict(tape2=[(0, -30., -30., 0)])      # a roll of tape far outside the house: the phone on the night table hangs on it, because only then it can lie on its face
b28_FACEUP = ("Y", "hangL", TR((.03, 0, .045)) @ RX(.75) @ RY(1.25)); b28_FACEDOWN = RX(PI) @ RY(PI / 2)
b28_TURNED = ("Y", "hangL", TR((0, 0, -.040)) @ b28_FACEDOWN); b28_LAID = ("tape2", TR((31.22, 31.19, .512)) @ b28_FACEDOWN)
b28_AT = (.66, 1.10, 0)            # he stands at the night table
b28_PH = (-.36, .25, 1.36)         # the phone in the hands of the shadow
POSES = dict(
    # offer: he. (motion.relax lifts the hips of standing poses by .04)
    b28_hear=P_(hip=(0, 0, .875), lean=.0, curl=.3, nod=.02, hands=two((.05, .20, .80), (.10, -.22, .86)), feet=A.APART),
    b28_flinch=P_(hip=(-.09, 0, .80), lean=-.12, curl=.9, nod=.12, brow=1.2, wide=1.2, hands=two((.16, .22, .98), (.02, -.25, .84)), feet=A.APART),
    b28_shoes=P_(hip=(-.02, 0, .865), lean=.08, curl=.6, nod=.42, yaw=-.35, brow=.6, hands=two((.06, .20, .79), (.30, -.22, 1.03)), feet=A.APART),
    b28_firm=P_(hip=(0, 0, .885), lean=-.05, curl=-.5, nod=-.04, hands=two((.04, .21, .80), (.12, -.24, .86)), feet=A.APART),
    b28_reach=P_(hip=(.02, 0, .875), lean=.09, curl=-.1, nod=.02, hands=two((.43, .10, 1.24), (.08, -.24, .85)), feet=A.APART),
    # offer: the shadow, phone between both palms
    b28_keep=P_(hip=(-.02, 0, .83), lean=.12, curl=.6, nod=.25, hands=sym(.27, .068, 1.05), feet=A.APART), b28_give=P_(hip=(.02, 0, .82), lean=.32, curl=.6, nod=.06, hands=sym(.52, .068, 1.02), feet=A.STEP),
    b28_give2=P_(hip=(.05, 0, .81), lean=.40, curl=.5, nod=-.02, hands=sym(.58, .068, 1.05), feet=A.STEP), b28_give3=P_(hip=(.0, 0, .82), lean=.24, curl=.6, nod=.10, tilt=.14, hands=sym(.51, .068, 1.02), feet=A.STEP),
    # over
    b28_hold=P_(hip=(-.02, 0, .87), lean=.14, curl=.3, nod=.05, hands=two((.36, .12, 1.06), (.02, -.24, .82)), feet=A.STEP),
    b28_lift=P_(hip=(-.03, 0, .87), lean=.10, curl=.1, nod=.0, hands=two((.40, .12, 1.16), (.0, -.24, .82)), feet=A.STEP),
    b28_lay=P_(hip=(-.16, 0, .70), lean=.88, curl=.5, nod=-.25, hands=two((.56, .09, .565), (-.04, -.26, .68)), feet=A.STEP),
    b28_leave=P_(hip=(-.06, 0, .84), lean=.34, curl=.5, nod=.10, hands=two((.36, .16, .82), (-.02, -.24, .78)), feet=A.STEP),
    b28_done=P_(hip=(-.01, 0, .88), lean=.02, curl=.2, nod=.10, hands=two((.06, .20, .80), (.02, -.21, .80)), feet=A.STEP),
    # dark: the hands of the shadow look for something to do
    b28_empty=P_(hip=(0, 0, .86), lean=.16, curl=.5, nod=.02, hands=sym(.46, .09, 1.04), feet=A.APART), b28_palms=P_(hip=(-.01, 0, .86), lean=.08, curl=.7, nod=.40, hands=sym(.33, .15, 1.14), feet=A.APART),
    b28_fold=P_(hip=(0, 0, .88), lean=.02, curl=.5, nod=.10, hands=sym(.19, .035, .88), feet=A.APART), b28_behind=P_(hip=(.01, 0, .885), lean=-.05, curl=-.2, nod=-.02, hands=sym(-.20, .05, .92), feet=A.APART),
    b28_neck=P_(hip=(0, .03, .875), lean=.03, curl=.5, nod=.12, tilt=.16, hands=two((.06, .20, .80), (-.02, -.20, 1.56)), el=[(-.7, .7, -.3), (.2, 1., .1)], feet=A.APART), b28_hang=P_(hip=(-.03, 0, .84), lean=.14, curl=1.1, nod=.28, hands=sym(.10, .19, .74), feet=A.APART),
    # ring, laces: he sits on the edge of the bed (hip .604 and more, so motion.relax leaves the hands alone)
    b28_rest=P_(**_BED, lean=.31, curl=.6, tw=-.38, yaw=-.12, nod=.22, brow=.1, wide=.9, hands=two((.24, .15, .72), (.485, -.60, .858))),
    b28_half=Q("sit", hip=(0, 0, .605), lean=.80, curl=.6, nod=.10, yaw=.25, hands=two((.55, .23, .35), (.55, -.03, .35))),
    b28_loop=Q("sit", hip=(0, 0, .605), lean=.84, curl=.7, nod=.10, yaw=.25, hands=two((.55, .21, .37), (.55, -.01, .37))),
    b28_loop2=Q("sit", hip=(0, 0, .605), lean=.85, curl=.8, nod=.12, yaw=.25, hands=two((.54, .185, .33), (.54, .015, .33))))
SHOTS = [
    sh(word("s47", None, -2.), "offer", "room", push((-.75, -2.40, 1.30), (-.42, .25, 1.22), 37, "the picture slides from the polite hands to the one who decides", to=((-.85, -2.15, 1.28), (-.50, .25, 1.24)), t=(.42, 1.)), dict(Y=[(-1, "e_hug", -1.10, .26, -179), (-.40, "b28_hear", -.95, .25, 0, .65), (2.15, "b28_flinch", -.95, .25, 0, .30), (3.05, "b28_shoes", -.95, .25, 0, .55), (4.15, "b28_firm", -.95, .25, 0, .60), (5.10, "b28_reach", -.95, .25, 0, .75)], S=[(-1, "b28_keep", .35, .25, 180), (.45, "b28_give", .35, .25, 180, .85), (1.95, "b28_give2", .35, .25, 180, .40), (4.45, "b28_give3", .35, .25, 180, .60)]), look="roomcold", scale=dict(S=1.30),
       hold=dict(sphone=[(0, ("S", "both", PHB @ RZ(PI + .95)))], **SHOES), phone=[(0, "0")], num=dict(t="0", at=(-2.15, 1.55, .35), size=1.5, red=1, lum=1.1, light=1.2), smile=dict(S=[(3.2, .45), (4.8, .08)]), eyes=dict(S=[(0, "Y")], Y=[(0, (.10, -.50, 1.80)), (2.05, (-.36, -.12, 1.36)), (3.0, (-.62, 0., .70)), (4.15, (.10, -.50, 1.90)), (5.05, (-.36, -.12, 1.36))]), fx=[MOTES], fstop=5.),
    sh(word("s48", None, -.2), "over", "room", hold((.55, -1.15, 1.35), (.66, 1.15, .98), 40, "the camera stays calm like him: only the light changes"), dict(Y=[(-1, "b28_hold", *b28_AT), (.05, "b28_lift", *b28_AT, .25), (.40, "b28_lay", *b28_AT, .52), (1.42, "b28_leave", *b28_AT, .35), (1.80, "b28_done", *b28_AT, .45)]), look=("roomcold", "roomblue", .98, 1.35),
       go=b28_AWAY, hold=dict(sphone=[(0, b28_FACEUP), (.24, b28_TURNED, .24), (.92, b28_LAID, .06)], wpair=[(0, ("Y", "hangR", GRIP))]), phone=[(0, "0"), (.90, "dark")], num=dict(t="0", at=(-.55, 1.55, .35), size=1.5, red=1, lum=[(0, 1.1), (.98, 1.1), (1.02, .25), (1.09, .85), (1.20, .02)], out=1.22, light=1.2), eyes=dict(Y=[(0, (1.5, -.30, 1.25)), (1.45, (1.30, .30, .95)), (1.85, (1.7, -.2, 1.15))]), fx=[MOTES], fstop=5.),
    sh(word("s48", "weeks", -.1), "dark", "room", hold((-1.35, -2.6, 1.55), (.77, 1.40, .95), 43, "for the first time there is nothing to do for the shadow, not even for the camera"), dict(Y=[(-1, "sleeping", *LIE)], S=[(-1, "b28_empty", -.20, .75, -25), (.70, "b28_palms", -.20, .75, -25, .45), (1.60, "b28_fold", -.20, .75, -25, .45), (2.45, "b28_behind", -.20, .75, -25, .55), (3.35, "b28_neck", -.20, .75, -25, .50), (4.30, "b28_fold", -.20, .75, -25, .50), (5.25, "b28_hang", -.20, .75, -25, .60)]), look="roomblue", soft=1.7, vio=dict(S=1.8), scale=dict(S=1.15), z=dict(Y=.44), quilt=1, noant=1, noblob=1,
       go=b28_AWAY, hold=dict(sphone=[(0, b28_LAID)], wpair=[(0, (1.18, .28, 0, 200))]), phone=[(0, "dark")], eyes=dict(S=[(0, (2.28, 1.9, .7)), (.75, (.2, .55, 1.1)), (1.55, (2.28, 1.9, .7)), (3.3, (-.2, -2.5, 1.)), (4.25, (2.28, 1.9, .7)), (5.3, (.5, .2, .2))]), fx=[dict(k="storm", n=170, at=(.35, 4.6, 0), box=(2.4, 1.2, 5)), MOTES], focus="S", fstop=5.6),
    sh(sec(443), "ring", "room", push((.80, .45, .86), (1.32, 1.32, .72), 48, "one ring is enough now, and we come close enough to see how quiet the hand is", by=.10), dict(Y=[(-1, "b2_hover", *BESIDE), (.10, "b2_press", *BESIDE, .18), (.62, "b28_rest", *BESIDE, .55)]), look="roomblue", soft=1.4, ring=[(0, .27)], go=b28_AWAY, hold=dict(sphone=[(0, b28_LAID)]), phone=[(0, "dark")], fx=[MOTES], focus=(1.28, 1.32, .70), fstop=4.),
    sh(sec(445), "laces", "room", hold((.40, -.48, .56), (1.36, .66, .66), 35, "down at the laces, where it is really decided, the hands have the whole picture"), dict(Y=[(-1, "b5_tie", *BESIDE), (.10, "b5_dip", *BESIDE, .25), (.50, "b28_half", *BESIDE, .28), (1.05, "b5_dip", *BESIDE, .28), (1.50, "b28_loop", *BESIDE, .32), (2.10, "b28_loop2", *BESIDE, .35)]), look="roomblue", soft=1.4, feet=WORN, fx=[dict(k="lace", who="Y", foot="L", size=1.6, keys=[(.50, .15), (.78, .95), (1.1, .5), (1.8, .45), (2.4, .3)]), MOTES]),
]
