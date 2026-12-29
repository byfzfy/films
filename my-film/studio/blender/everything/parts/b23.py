"""Part b23: the scenes dusty, drain1, drain2, tower. Everything in ../shots.py can be used here as it is. New names begin with b23_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b23_PH = dict(sphone=[(0, ("Y", "both", TR((.01, 0, .085)) @ RZ(-.90) @ RY(.35)))])      # held at its lower end and turned a little to us, so the number stays free
b23_ARM = two((.02, .17, .12), (-.46, -.65, .09))
b23_S = (.02, .42, 12)      # where the shadow stands when it has grown
b23_00 = (NR[0] + .585, NR[1] + .02, 0)      # a second pair of zeros inside those of the 100: only they carry the cracks, beside the 1 a crack would hang in the air
POSES = dict(
    b23_sleep=P_(**{**_LIE, "wide": .06, "brow": .4}, yaw=-.75, nod=.12, hands=b23_ARM),
    b23_blink=P_(**{**_LIE, "wide": .45, "brow": .5}, yaw=-.80, nod=.14, hands=b23_ARM),
    b23_shut=P_(**{**_LIE, "wide": .10, "brow": .5}, yaw=-.70, nod=.20, hands=two((.02, .17, .12), (-.44, -.58, .14))),
    b23_open=P_(**{**_LIE, "wide": 1.35, "brow": 1.1}, yaw=-.75, nod=.22, hands=two((.02, .17, .12), (-.42, -.52, .18))),
    b23_up=P_(**{**_LIE, "lean": -1.10, "wide": 1.5, "brow": 1.3}, yaw=-.80, nod=.30, hands=sym(-.18, .26, .10)),
    b23_read=P_(**_SEAT, lean=.12, curl=.6, nod=.26, brow=.8, wide=1.1, hands=sym(.46, .045, .93)),
    b23_jolt=P_(**_SEAT, lean=.02, curl=.3, nod=.14, brow=1.3, wide=1.5, hands=sym(.47, .045, .95)),
    b23_look=P_(**_SEAT, lean=.10, curl=.6, nod=-.16, brow=1.3, wide=1.4, hands=sym(.38, .045, .76)),
    b23_small=P_(**_SEAT, lean=.32, curl=1.4, nod=.50, brow=1.4, wide=.7, hands=sym(.40, .045, .72)),
    b23_glance=P_(**_SEAT, lean=.10, curl=1.1, nod=-.34, brow=1.4, wide=1.4, hands=sym(.40, .045, .74)),
    b23_rise=P_(hip=(-.12, 0, .74), lean=.50, curl=.7, nod=-.10, hands=sym(.24, .24, .66), feet=A.APART),
    b23_ear=P_(hip=(-.10, 0, .70), lean=.84, curl=.7, nod=-.02, tilt=.14, hands=two((.30, .34, .56), (.26, -.26, .54)), feet=A.STEP),
    b23_ear2=P_(hip=(-.07, 0, .67), lean=.92, curl=.8, nod=.02, tilt=.20, hands=two((.32, .34, .52), (.28, -.26, .50)), feet=A.STEP))
SHOTS = [
    sh(sec(357.4), "dusty", "room", push((1.28, 1.02, 1.36), (2.22, 1.98, .72), 38, "we wait with the dust until he understands the light", by=.16),
       dict(Y=[(-1, "b23_sleep", *LIE), (.75, "b23_blink", *LIE, .25), (1.10, "b23_shut", *LIE, .20), (1.65, "b23_open", *LIE, .16), (2.35, "b23_up", *LIE, .28)]), look="roommorn", without=("alarm",), z=dict(Y=.44), quilt=1, noblob=1, noant=1, patch=[(0, .62), (3.6, .74)], fx=[dict(k="motes", n=90, at=(1.9, 1.7, 0), box=(.8, .6, 2.2))], focus="Y"),
    sh(sec(361), "drain1", "room", push((1.72, -.12, 1.36), (1.44, .68, 1.09), 50, "close beside his cheek we read it with him", by=.12),
       dict(Y=[(-1, "b23_read", *BESIDE), (.9, "b23_jolt", *BESIDE, .14), (1.35, "b23_read", *BESIDE, .7)]), look="roommorn", hold=b23_PH, phone=[(0, "100"), (.9, "0")], drain=[(0, 0), (1.0, 0), (2.4, .60)], grey=dict(Y=[(1.0, 0), (2.4, .5)]), hit=[.9], hitk=.3, focus=(1.34, .72, 1.0), fstop=5.6,
       fx=[dict(k="halo", t=.95, dur=1.4, at=(1.30, .74, 1.0), dz=0, r=1.7, a=.85, col="#5c616a")]),
    sh(sec(363.4), "drain2", "room", pull((.15, -4.6, 1.40), (.25, .8, 1.15), 42, "the colour leaves the room, and we have to leave with it", by=.10),
       dict(Y=[(-1, "b23_read", *BESIDE), (.30, "b23_look", *BESIDE, .35), (1.20, "b23_small", *BESIDE, .55)]), look=("roomgold", "roomgrey", .2, 1.7), hold=b23_PH, phone=[(0, "0")], num=[dict(t="100", at=NR, size=2.35, lum=[(0, 1.15), (1.5, 1.7)], grey=[(.2, 0), (1.5, .74)]), dict(t="00", at=b23_00, size=2.35, lum=[(0, 1.15), (1.5, 1.7)], grey=[(.2, 0), (1.5, .74)], light=0, crack=[(.75, 0), (1.6, 1)])], drain=[(0, .06), (.35, .12), (1.6, .92)], grey=dict(Y=[(0, .3), (1.6, .8)]), hit=[.80], hitk=.4, shadowres=.7,
       fx=[dict(k="dust", t=.85, at=(-.60, .92, 1.5)), dict(k="dust", t=1.15, at=(.10, .92, .5))]),
    sh(word("s40", None, -.8), "tower", "room", push((.75, -2.30, .38), (.88, .70, 1.42), 26, "from the floor it does not stop growing", to=((.95, -1.75, .66), (1.12, .62, 1.52), 29), t=(.48, .95)),
       dict(S=[(-1, "sit", .30, .55, 5), (.15, "b23_rise", *b23_S, .45), (.60, "b4_loom", *b23_S, .55), (2.1, "e_ceiling", *b23_S, .60), (3.1, "b23_ear", *b23_S, 1.0), (4.6, "b23_ear2", *b23_S, .8)], Y=[(-1, "b23_small", *BESIDE), (1.1, "b23_glance", *BESIDE, .7), (3.2, "b23_small", *BESIDE, .8)]),
       look="roomgrey", show=("ceiling",), scale=dict(S=[(0, 1.05), (.55, 1.05), (.95, 1.30), (1.2, 1.30), (1.6, 1.62), (1.85, 1.62), (2.4, 1.98)]), grey=dict(Y=.8), drain=.45, hold=b23_PH, phone=[(0, "0")],
       num=[dict(t="0", at=(.30, .46, 0), size=.56, red=.8, lum=1.1), dict(t="100", at=NR, size=2.35, lum=1.7, grey=.74), dict(t="00", at=b23_00, size=2.35, lum=1.7, grey=.74, light=0, crack=1)], vio=dict(S=[(0, 1), (2.4, 2)]), smile=dict(S=.7), eyes=dict(S=[(0, "Y")])),
]
