"""Part r2c: the scenes tower, greyday, offer. Everything in ../shots.py can be used here as it is. New names begin with r2c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # tower: while the shadow grows to the ceiling his head goes up with it, he leans away and pulls the hands to his chest
    r2c_upat=P_(**_SEAT, lean=-.12, curl=.5, nod=-.62, side=.04, brow=1.5, wide=1.6, hands=sym(.27, .06, .92)),
    # greyday: the light walks over him, he turns his face away from it and pulls the knees closer
    r2c_away=Q("sitfloor", hip=(-.05, 0, .16), lean=.24, curl=1.2, nod=.42, yaw=.55, tilt=.12, hands=two((.36, .15, .53), (.30, -.16, .50)), brow=1.2, wide=.5),
    # greyday: the bored finger goes higher before it taps
    r2c_bored=P_(**b24_S, lean=.24, curl=.7, nod=.08, side=.14, tilt=.32, hands=two((.32, .28, .28), (.28, -.30, .54))),
    # offer: it holds the phone still and bends down over it, to see whether he takes it
    r2c_greedy=P_(hip=(.05, 0, .79), lean=.40, curl=.7, nod=.20, tilt=-.12, hands=sym(.51, .068, 1.02), feet=A.STEP))
SHOTS = [
    sh(word("s40", None, -.8), "tower", "room", push((.75, -2.30, .38), (.88, .70, 1.42), 26, "from the floor it does not stop growing", to=((.95, -1.75, .66), (1.12, .62, 1.52), 29), t=(.48, .95)),
       dict(S=[(-1, "sit", .30, .55, 5), (.15, "b23_rise", *b23_S, .45), (.60, "b4_loom", *b23_S, .55), (2.1, "e_ceiling", *b23_S, .60), (3.1, "b23_ear", *b23_S, 1.0), (4.6, "b23_ear2", *b23_S, .8)], Y=[(-1, "b23_small", *BESIDE), (1.1, "b23_glance", *BESIDE, .7), (1.95, "r2c_upat", *BESIDE, .95), (3.2, "b23_small", *BESIDE, .8), (4.25, "r1m_shrink", *BESIDE, .65), (5.10, "b23_small", *BESIDE, .70)]),
       look="roomgrey", show=("ceiling",), scale=dict(S=[(0, 1.05), (.55, 1.05), (.95, 1.30), (1.2, 1.30), (1.6, 1.62), (1.85, 1.62), (2.4, 1.98)]), grey=dict(Y=.8), drain=.45, hold=b23_PH, phone=[(0, "0")],
       num=[dict(t="0", at=(.30, .46, 0), size=.56, red=.8, lum=1.1), dict(t="100", at=NR, size=2.35, lum=1.7, grey=.74), dict(t="00", at=b23_00, size=2.35, lum=1.7, grey=.74, light=0, crack=1)], vio=dict(S=[(0, 1), (2.4, 2)]), smile=dict(S=.7), eyes=dict(S=[(0, "Y")])),
    sh(word("s41", None, -.3), "greyday", "room", hold((2.80, -2.45, .92), (1.10, .62, 1.06), 37, "the day goes by, he does not"),
       dict(Y=[(-1, "b24_floor0", *b24_HIM), (.20, "r1n_sigh", *b24_HIM, .80), (1.05, "b24_floor0", *b24_HIM, .75), (1.9, "b24_floor1", *b24_HIM, 1.2), (3.15, "r2c_away", *b24_HIM, .95), (4.3, "b24_floor2", *b24_HIM, 1.5)], S=[(-1, "b24_perch0", *b24_PERCH), (.5, "b24_perch1", *b24_PERCH, 1.8), (2.35, "r2c_bored", *b24_PERCH, .60), (3.00, "r1n_tap", *b24_PERCH, .16), (3.20, "r2c_bored", *b24_PERCH, .20), (3.44, "r1n_tap", *b24_PERCH, .16), (3.9, "b24_perch2", *b24_PERCH, 2.4)]),
       later="the whole grey day afterwards: he slid down to the floor, the shadow took the bed", look=("roomgrey", "roomblue", 4.2, 6.3), scale=dict(S=1.5), z=dict(S=.49), noblob=1, noant=1, grey=dict(Y=.70), drain=[(0, .7), (4., .6), (6.2, .35)], num=b24_num([(0, 1.4), (3.8, 1.2), (6.2, .55)], -1.05), without=("chair",),
       hold=dict(wpair=[(0, b24_LAY)], sphone=[(0, b24_PH)], umbrella=b24_brolly(.05, -1.5, 1.6, 1.9, 3.35, .90), umbrella2=b24_brolly(1.5, 1.7, -1.7, 2.0, 3.75, .98), umbrella3=b24_brolly(3.1, -1.7, 1.6, 2.0, 3.45, .88),
                 tape2=[(0, (2.4, 6.8, 5.6)), (.01, (-2.4, 6.8, 3.6), 5.8, .01)]), size=dict(tape2=.01), lit=dict(tape2=[(0, 60), (3.4, 110), (4.9, 80), (6.1, 0)]),      # the sun behind the house: its window light walks over the floor and over him
       phone=[(0, "0")], vio=dict(S=[(0, .7), (4, .8), (6.2, 1.8)]), smile=dict(S=[(0, .1), (4.2, .1), (5.8, .5)]), eyes=dict(S=[(0, "Y")]), fx=[dict(b1_RAIN, n=110), GREYM], focus="Y", fstop=5.6),
    sh(word("s47", None, -2.), "offer", "room", push((-.75, -2.40, 1.30), (-.42, .25, 1.22), 37, "the picture slides from the polite hands to the one who decides", to=((-.85, -2.15, 1.28), (-.50, .25, 1.24)), t=(.42, 1.)), dict(Y=[(-1, "e_hug", -1.10, .26, -179), (-.40, "b28_hear", -.95, .25, 0, .65), (.70, "r1p_wary", -.95, .25, 0, .50), (1.42, "r1p_peek", -.95, .25, 0, .55), (2.15, "b28_flinch", -.95, .25, 0, .30), (3.05, "b28_shoes", -.95, .25, 0, .55), (4.15, "b28_firm", -.95, .25, 0, .60), (5.10, "b28_reach", -.95, .25, 0, .75)], S=[(-1, "b28_keep", .35, .25, 180), (.45, "b28_give", .35, .25, 180, .85), (1.95, "b28_give2", .35, .25, 180, .40), (2.65, "r1p_urge", .35, .25, 180, .50), (3.35, "r1p_plead", .35, .25, 180, .45), (3.95, "b28_give2", .35, .25, 180, .45), (4.45, "b28_give3", .35, .25, 180, .60), (5.20, "r2c_greedy", .35, .25, 180, .95)]), look="roomcold", scale=dict(S=1.30),
       hold=dict(sphone=[(0, ("S", "both", PHB @ RZ(PI + .95)))], **SHOES), phone=[(0, "0")], num=dict(t="0", at=(-2.15, 1.55, .35), size=1.5, red=1, lum=[(0, .06), (.45, .06), (.62, .7), (.72, .3), (.95, 1.1)], light=1.2), smile=dict(S=[(3.2, .45), (4.8, .08)]), eyes=dict(S=[(0, "Y")], Y=[(0, (.10, -.50, 1.80)), (2.05, (-.36, -.12, 1.36)), (3.0, (-.62, 0., .70)), (4.15, (.10, -.50, 1.90)), (5.05, (-.36, -.12, 1.36))]), fx=[MOTES], fstop=5.),
]
