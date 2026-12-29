"""Part b21: the scenes wait, shoeson, gone, full, w95. Everything in ../shots.py can be used here as it is. New names begin with b21_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def b21_hand(turn, up_=.085): return dict(sphone=[(0, ("Y", "hangL", TR((0, 0, up_)) @ RZ(turn) @ RY(.25)))])      # the phone as in the scene before
b21_MIST = [dict(k="halo", t=-3, dur=.1, at=q, dz=0, r=r, a=.9, col="#b4bec8") for q, r in (((22, 60, -13), 16), ((44, 60, -13), 20), ((62, 70, -13), 24), ((90, 80, -13), 34), ((80, 120, -13), 34))]      # grey mist where the city ends
b21_ZERO = 1.86                                             # x of the last zero: he pulls it down into the floor and climbs over it, the bed is right behind it
POSES = dict(
    b21_near=P_(hip=(.01, -.02, .915), lean=.07, curl=.9, nod=.42, tilt=.05, brow=.7, wide=1.1, hands=two((.37, .15, 1.11), (.07, -.19, .82)), feet=A.APART),
    b21_top=P_(lean=.02, curl=.7, nod=.36, brow=.6, hands=two((.39, .17, 1.08), (.06, -.20, .80)), feet=A.APART),
    # the photo: he turns a little away from her and holds it up beside his head, the right finger presses
    b21_dip=P_(hip=(-.01, 0, .895), lean=.10, curl=.8, nod=.40, brow=.5, hands=two((.32, .10, 1.02), (.18, -.20, .94)), feet=A.APART),
    b21_snap=P_(lean=-.03, curl=.0, nod=-.02, tw=-.34, yaw=-.30, tilt=-.08, brow=.6, wide=1.1, hands=two((.42, -.16, 1.54), (.30, -.42, 1.40)), feet=A.APART),
    b21_press=P_(lean=-.01, curl=.1, nod=.0, tw=-.34, yaw=-.30, tilt=-.08, brow=.6, wide=.7, hands=two((.42, -.16, 1.53), (.39, -.27, 1.50)), feet=A.APART),
    # the runner on the bench
    b21_ask=Q("sit", lean=.04, yaw=-.95, nod=-.04, brow=1., hands=two((.26, .13, .70), (.08, -.42, .62))),
    b21_hope=Q("sit", lean=.18, curl=.1, side=-.06, yaw=-1.0, nod=-.06, brow=1.2, wide=1.2, hands=two((.28, .13, .70), (.10, -.44, .62))),
    b21_pat=Q("sit", lean=.06, side=-.10, yaw=-.70, nod=.14, brow=.9, hands=two((.26, .13, .70), (.08, -.46, .63))),
    b21_patup=Q("sit", lean=.04, side=-.06, yaw=-.85, nod=.02, brow=1., hands=two((.26, .13, .70), (.12, -.44, .77))),
    b21_give=Q("sit", lean=.10, curl=.9, yaw=-.15, nod=.34, brow=1., wide=.7, hands=two((.28, .10, .71), (.28, -.09, .72))),
    b21_lace=Q("sit", lean=.88, curl=.8, nod=.10, hands=two((.50, .15, .25), (.50, .06, .25))),
    b21_tug=Q("sit", lean=.66, curl=.4, nod=.14, hands=two((.58, .27, .45), (.58, -.07, .45))),
    b21_knees=Q("sit", lean=.24, curl=.3, yaw=.60, nod=-.04, brow=1.1, hands=two((.30, .14, .68), (.30, -.14, .68))),
    b21_rise=Q("sit", hip=(.12, 0, .72), lean=.62, curl=.3, nod=-.10, hands=two((.30, .16, .72), (.30, -.16, .72))),
    b21_last=P_(lean=.02, curl=.4, yaw=.55, nod=.06, tilt=.08, brow=1.1, wide=.9, hands=two((.10, .20, .81), (.08, -.20, .80)), feet=A.APART),
    # an ordinary morning
    b21_up=P_(hip=(0, 0, .915), lean=-.03, curl=.1, nod=-.12, brow=.9, wide=1.35, hands=two((.24, .18, .92), (.05, -.20, .80)), feet=A.APART),
    b21_blink=P_(hip=(-.01, 0, .905), lean=.02, curl=.3, nod=.02, yaw=.25, brow=1., wide=.9, hands=two((.16, .20, .86), (.05, -.20, .80)), feet=A.APART),
    b21_see=P_(hip=(.02, 0, .91), lean=.08, curl=.1, nod=.04, yaw=.10, brow=1.2, wide=1.4, hands=two((.14, .20, .84), (.12, -.21, .86)), feet=A.APART),
    b21_late=P_(hip=(-.02, 0, .875), lean=.10, curl=1.1, nod=.24, tilt=.10, brow=1.4, wide=.9, hands=two((.10, .19, .79), (.08, -.19, .77)), feet=A.APART),
    # the number in his room
    b21_shade=P_(hip=(-.05, 0, .87), lean=-.10, curl=.2, nod=-.30, brow=.9, wide=.6, hands=two((.10, .24, .84), (.28, -.10, 1.62)), feet=A.APART),
    b21_grab=P_(hip=(.02, 0, .93), lean=.08, curl=-.2, nod=-.25, brow=.4, hands=two((.34, .24, 1.72), (.34, -.24, 1.76)), feet=A.STEP),
    b21_haul=P_(hip=(-.12, 0, .62), lean=.62, curl=.6, nod=.0, brow=.3, wide=.6, hands=two((.42, .24, .98), (.42, -.24, .98)), feet=A.STEP),
    b21_wind=P_(hip=(-.02, 0, .70), lean=.48, curl=.5, nod=-.10, hands=two((-.18, .26, .74), (-.18, -.26, .74)), feet=A.APART, brow=.5),
    b21_ontop=Q("sit", hip=(0, 0, .604), lean=.16, curl=.5, nod=-.04, brow=.9, wide=1.1, hands=two((-.04, .28, .52), (-.04, -.28, .52))),
    b21_roll=P_(hip=(0, 0, .30), lean=-1.15, curl=.5, nod=.10, feet=two((.36, .16, 1.02), (.44, -.14, .90)), toe=(-.6, -.6), hands=two((.02, .46, .52), (.02, -.46, .58)), brow=1.3, wide=1.5),
    b21_sunk=P_(hip=(-.05, 0, .15), lean=-.10, curl=1.1, nod=.20, feet=two((.52, .14, .06), (.46, -.14, .06)), hands=two((.10, .30, .16), (.10, -.30, .16)), brow=1., wide=.5),
    b21_glare=P_(hip=(-.05, 0, .15), lean=.10, curl=.6, nod=.0, feet=two((.52, .14, .06), (.46, -.14, .06)), hands=two((.34, .14, .30), (.34, -.14, .30)), brow=1.2, wide=.8),
    b21_sigh=P_(**{**_LIE, "wide": 1.35, "brow": 1.1, "lean": -1.44}, yaw=.16, nod=.36, hands=sym(-.04, .22, .17)))
SHOTS = [
    sh(sec(319.8), "wait", "summit", push((.30, -3.35, 1.34), (-1.24, .05, .90), 47, "nobody says a word, the free seat says it", by=.06), dict(Y=[(-1, "b21_near", *EDGE), (.40, "b21_dip", *EDGE, .30), (.72, "b21_snap", *EDGE, .42), (1.55, "b21_press", *EDGE, .16), (1.78, "b21_snap", *EDGE, .22), (2.40, "b21_near", *EDGE, .75)], R=[(-1, "b21_ask", *BL), (.15, "b21_hope", *BL, .50), (1.15, "b21_patup", *BL, .20), (1.35, "b21_pat", *BL, .13), (1.55, "b21_patup", *BL, .18), (1.73, "b21_pat", *BL, .13), (2.05, "b21_hope", *BL, .35), (2.75, "b21_give", *BL, .80)]), look=("sunrise", "summitgrey", 1., 9.), feet=dict(Y=("worn", "worn"), R=(None, None)), hold=dict(upair=[(0, (-1.62, -.20, 0, 80))], **b21_hand(-.45)), phone=[(0, "100")], eyes=dict(R=[(0, "Y"), (1.15, (-1.70, -.70, .60)), (1.95, "Y"), (2.9, (-1.75, -.10, .1))]), fx=[dict(k="ring", t=1.62, at=(.22, 1.36, 1.60), size=.26, dur=.35, col="#fff2c4"), dict(k="motes", n=30)]),
    sh(sec(323.6), "shoeson", "summit", push((-2.60, 3.40, 1.42), (-1.24, -.34, .84), 38, "she gives up waiting without a bad word", by=.05), dict(R=[(-1, "b21_lace", *BL), (.20, "b21_tug", *BL, .28), (.62, "b21_lace", *BL, .24), (.88, "b21_tug", *BL, .24), (1.22, "b21_knees", *BL, .40), (1.80, "b21_rise", -2.45, -.62, 90, .28), (2.08, "b21_last", -2.45, -.26, 80, .42), (2.78, "stand", -6.2, -.20, 180, 2.0)], Y=[(-1, "b21_near", *EDGE), (1.0, "b21_top", *EDGE, .9), (2.6, "b21_near", *EDGE, .8)]), look=("sunrise", "summitgrey", -4., 5.), feet=WORN, hold=b21_hand(-.45), phone=[(0, "100")], blueface=1, eyes=dict(R=[(0, None), (1.25, "Y"), (2.72, None)]), fx=[dict(k="motes", n=30)]),
    sh(word("s37", None, -.2), "gone", "summit", travel([(0, (-1.15, -2.6, 1.85), (.55, 4.5, 1.55), 34), (.36, (-1.15, -2.6, 1.85), (.55, 4.5, 1.55), 34), (.78, (-.35, -4.6, 1.66), (-.94, .60, .98), 43), (1., (-.30, -4.5, 1.64), (-.94, .60, .98), 45)], "the same picture as the sunrise, then we step back and the empty bench comes in"), dict(Y=[(-1, "b21_near", *EDGE), (.70, "b21_up", *EDGE, .60), (1.75, "b21_blink", *EDGE, .55), (2.45, "b21_blink", 0, .95, 150, .55), (3.05, "b21_see", 0, .95, 212, .60), (4.30, "b21_late", 0, .95, 212, .95)]), look="summitgrey", without=("sun",), drain=.22, feet=WORN, hold=b21_hand(-.45), phone=[(0, "100")], eyes=dict(Y=[(0, None), (2.6, (-1.70, -.78, .60))]), fx=[*b21_MIST, breath(every=1.6, size=.4)]),
    sh(sec(334.2), "full", "room", travel([(0, (.0, -5.85, 1.45), (-.12, .2, 1.48), 32), (.42, (.05, -5.70, 1.45), (-.05, .2, 1.46), 32), (.86, (.42, -5.05, 1.95), (.30, .2, 1.34), 33), (1., (.46, -4.95, 1.98), (.34, .2, 1.33), 33)], "the number has eaten the room, he has to climb over it to his bed"), dict(Y=[(-1, "b21_shade", -1.75, -1.70, 20), (.50, "stand", b21_ZERO, -1.36, 5, 1.45), (1.95, "b21_grab", b21_ZERO, -1.32, 90, .28), (2.30, "b21_haul", b21_ZERO, -1.32, 90, .42), (2.80, "b21_wind", b21_ZERO, -1.30, -90, .32), (3.14, "b21_ontop", b21_ZERO, -.58, -90, .30), (3.62, "b21_roll", 1.98, .22, -90, .34), (4.02, "b21_sunk", 2.12, .86, -90, .36), (4.55, "b21_glare", 2.12, .82, -90, .50)]), look="roomgold", show=("ceiling",), num=[dict(t="10", at=(-1.26, -.55, -.45), size=3.74, lum=1.35, light=.65), dict(t="0", at=[(0, (b21_ZERO, -.55, -.45)), (2.32, (b21_ZERO, -.55, -.45)), (2.68, (b21_ZERO, -.55, -3.15)), (2.80, (b21_ZERO, -.55, -3.03)), (3.40, (b21_ZERO, -.55, -3.03)), (3.46, (b21_ZERO, -.55, -3.09)), (4.40, (b21_ZERO, -.55, -3.09)), (4.75, (b21_ZERO, -.55, -3.03))], size=3.74, lum=1.35, light=.12)], z=dict(Y=[(0, 0), (3.14, 0), (3.28, .38), (3.44, .20), (3.62, .20), (3.80, .56), (4.02, .52), (4.30, .47)]), gold=1., shine=dict(Y=[(0, .1), (2.3, .3), (2.8, 1.5)]), eyes=dict(Y=[(0, (0, -.6, 2.4)), (1.9, None), (4.5, (-.4, -.9, 2.2))]), fx=[MOTES, dict(k="dust", t=2.6, at=(b21_ZERO, -1.0, 0), size=.8)], shadowres=.7),
    sh(sec(340), "w95", "room", hold((2.05, .35, 3.15), (2.25, 1.62, .50), 38, "from above every night looks the same"), dict(Y=[(-1, "e_awake", *LIE), (.10, "b21_sigh", *LIE, .45), (.85, "e_sider", *LIE, .55)]), look="roomblue", z=dict(Y=.44), quilt=1, noblob=1, noant=1, num=dict(t="95", at=(.55, .6, 0), size=1.2, turn=60, lum=.9)),
]
