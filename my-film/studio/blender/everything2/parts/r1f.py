"""Part r1f: the scenes roof, putback, sandwich, oneglove, xray, paper. Everything in ../shots.py can be used here as it is. New names begin with r1f_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- roof: the wind pushes him back and he pushes against it
r1f_shield1 = P(hip=(-.07, 0, .885), lean=-.09, nod=-.36, tilt=.06, hands=two((.22, .13, 1.70), (-.02, -.27, .90)), feet=A.APART)
r1f_shield2 = P(hip=(.01, 0, .875), lean=.15, curl=.3, nod=-.34, hands=two((.31, .07, 1.61), (.14, -.22, .84)), feet=A.APART)
# ---- sandwich: he stands a little behind the hand that holds the crane, so the arm goes up BESIDE the head. The sandwich comes to the front edge of the face, not into it
r1f_SY = (-.12, .05, 0)
r1f_bite = P(lean=.07, side=-.05, curl=.3, nod=.20, hands=two((.34, .26, 1.85), (.41, -.05, 1.37)), el=[b10_LE, (-.1, .5, -1.)], feet=A.APART)
r1f_tear = P(lean=-.05, side=-.05, curl=.0, nod=-.05, hands=two((.34, .26, 1.85), (.46, -.10, 1.28)), el=[b10_LE, (-.1, .5, -1.)], feet=A.APART)
# ---- oneglove: the hand stays behind the back, he does not know where to look
r1f_hide1 = P(hip=(0, .03, .905), lean=.04, side=.03, curl=.4, nod=.20, tilt=.10, hands=two((.12, .21, .86), (-.24, -.02, 1.00)), el=[(-.95, .25, -.3), (-.4, .9, .0)], feet=A.APART)
r1f_hide2 = P(hip=(0, -.02, .905), lean=-.05, curl=.1, nod=.0, tilt=-.06, hands=two((.03, .22, .81), (-.24, -.05, .93)), el=[(-.95, .25, -.3), (-.4, .9, .0)], feet=A.APART)
# ---- xray, paper: he sits and nobody talks to him. He rubs the glove, looks up, looks down
r1f_bench3 = P(**b11_S, lean=.24, curl=.7, nod=.46, yaw=.10, hands=[(.37, .02, .80), (.31, -.10, .74)])
r1f_bench4 = P(**b11_S, lean=.02, curl=.2, nod=-.02, yaw=.55, hands=[(.26, .12, .70), (.33, -.09, .75)])
r1f_POSES = dict(r1f_shield1=r1f_shield1, r1f_shield2=r1f_shield2, r1f_bite=r1f_bite, r1f_tear=r1f_tear, r1f_hide1=r1f_hide1, r1f_hide2=r1f_hide2, r1f_bench3=r1f_bench3, r1f_bench4=r1f_bench4)
r1f_reg = [A.POSES.update(r1f_POSES), SMO.BUSY.update(r1f_POSES)]
SHOTS = [
    sh(word("s22", None, -.1), "roof", "school", push((-3.4, -5.7, .60), (-.5, 1.6, 2.25), 30, "low behind him: the storm is stronger than a school", to=((-2.5, -5.7, .60), (2.0, 1.8, 3.0), 30)),
       dict(Y=[st("b9_shield", -2.3, -1.2, 50), (.08, "r1f_shield1", -2.3, -1.2, 50, .40), (.58, "r1f_shield2", -2.3, -1.2, 50, .45), (1.15, "ready", -2.3, -1.2, 5, .25), (1.45, "stand", 1.9, -1.0, 0, 1.5)]), scale=dict(Y=.92), eyes=dict(Y=[(0, (0, 2.2, 3.8)), (1.4, (6, 3.4, 4.2))]),
       lay=dict(roof=[(0, b9_lift(2)), (.16, b9_lift(5)), (.32, b9_lift(2)), (.56, b9_lift(9)), (.70, b9_lift(6)), (1.0, b9_lift(15)), (3.3, (10.5, 5.5, 7.8, 24, 52, 28))]),
       fx=[dict(k="storm", n=260, box=(9, 5, 7)), dict(k="rain", n=170, slant=.8), dict(k="shards", t=.45, at=(-3.6, 1.7, 2.7), n=8, col="#a8503a", v=(4.5, -.4, 2.6), size=1.5), dict(k="shards", t=.95, at=(-1.5, 1.7, 2.9), n=14, col="#a8503a", v=(5.5, -.4, 3.0), size=1.7)]),
    sh(word("s22", "You", -.1), "putback", "school", hold((4.5, -3.1, 1.70), (1.50, 1.5, 2.08), 45, "the camera stands still, because for him this is as easy as closing a lunch box"),
       dict(Y=[st("b9_lid0", b9_X, 1.24, 90), (.86, "b9_lid1", b9_X, 1.24, 90, .24), (1.42, "b9_dust", b9_X, 1.18, -40, .5), (2.85, "b9_seetile", b9_X, 1.18, -40, .3)]), scale=dict(Y=.92), z=dict(Y=.80), cling=dict(Y=[(-1, .84, "both", b9_EDGE(1.42, 2.54)), (1.10, 1.30, "both", b9_EDGE(1.58, 2.36))]), eyes=dict(Y=[(0, (b9_X, 2.2, 3.4)), (1.45, (b9_X + .3, .4, 1.9)), (2.72, (b9_X + .55, 1.1, .8)), (3.35, (b9_X + .5, 2.0, 3.2))]),
       later="he has caught the roof and carried it back, now he stands on the wall with it",
       lay=dict(roof=[(0, (0, 1.46, 2.76, 12, 0, 0)), (.40, (0, 1.46, 2.76, 15, 0, 0)), (.84, (0, 1.46, 2.76, -2.3, 0, 0)), (1.06, (0, 1.62, 2.58, 0, 0, 0))]),
       hold=dict(tile_=[(0, (b9_X + .55, 2.6, 1.2)), (1.90, (b9_X + .55, 1.90, 2.92)), (1.92, (b9_X + .55, 1.50, 2.70), .26), (2.18, (b9_X + .55, 1.14, .825), .60, .47, 1), (2.78, (b9_X + .60, 1.10, .825, 25), .20, .07)]), hit=[.84, 1.04], hitk=.5,
       fx=[dict(k="storm", n=150, box=(9, 5, 7)), dict(k="rain", n=120, slant=.6), dict(k="dust", t=.84, at=(3.9, 3.6, 2.6), n=10, size=1.6), dict(k="dust", t=1.04, at=(1.0, 1.6, 2.5), n=8), dict(k="dust", t=1.04, at=(2.6, 1.6, 2.5), n=8), dict(k="dust", t=2.78, at=(b9_X + .55, 1.1, .82), n=6, size=.6)]),
    sh(word("s23", "The", -.1), "sandwich", "city", hold((1.08, -2.55, 1.43), (.18, 0, 1.56), 48, "the joke is how calm he is"),
       dict(Y=[st("b10_got", *r1f_SY), (.25, "b10_first", *r1f_SY, .45), (1.05, "r1f_bite", *r1f_SY, .40), (1.62, "r1f_tear", *r1f_SY, .28), (2.0, "b10_chew", *r1f_SY, .35)]),
       lay=dict(crane=b10_crane(b10_sag, 4.7)), cling=dict(Y=b10_under(b10_sag, -.1, 4.65)), hold=dict(sandwich=[(0, b10_SW)]), size=dict(sandwich=[(0, 1.35), (1.55, 1.35), (1.62, 1.0)]), focus="Y", fstop=5.6,
       eyes=dict(Y=[(0, (.8, -.1, 1.2)), (.95, (.9, -.05, 1.5)), (1.9, (4, -1.5, 1.5)), (2.95, (1.0, .7, 3.0))]),
       fx=[dict(k="shards", t=1.62, at=(.22, -.05, 1.52), n=7, col="#d8a860", v=(.3, -.2, .6), size=.35), dict(k="dust", t=2.80, at=(.1, .5, 2.0), n=6, size=.5)]),
    sh(word("s24", "Nobody", -.1), "oneglove", "shopwin", hold((2.05, -3.3, 1.12), (2.0, 0, 1.0), 50, "they copy the glove, not one of them asks"),
       dict(Y=[st("stand", b10_XY, 0, 8), (.35, "b10_own", b10_XY, 0, 8, .45), (1.25, "b10_hide", b10_XY, 0, 8, .5), (1.90, "r1f_hide1", b10_XY, 0, 8, .55), (2.55, "r1f_hide2", b10_XY, 0, 8, .55), (3.20, "b10_hide", b10_XY, 0, 8, .5)],
            B=[st("b10_cheer", 2.02, -.10, 160), (1.95, "b10_hide", 2.02, -.10, 160, .4), (2.7, "b10_proud", 2.02, -.10, 160, .4)], b10_C=[st("b10_cheer@1.1+.2", 2.50, .15, 165), (2.2, "b10_hide", 2.50, .15, 165, .4), (2.95, "b10_proud", 2.50, .15, 165, .4)], D=[st("b10_cheer@.9+.33", 2.95, -.12, 160), (2.45, "b10_hide", 2.95, -.12, 160, .4)]),
       scale=dict(B=.64, b10_C=.68, D=.66), glove=dict(B=1, D=1), hold=dict(glove=[(0, ("b10_C", "R"))]), size=dict(glove=.92), soft=2.2, eyes=dict(Y=[(0, (2.4, 0, .9)), (.4, (1.75, 0, 1.0)), (1.2, (2.4, 0, .9))], B=[(0, "Y")], b10_C=[(0, "Y")], D=[(0, "Y")]), focus="Y", fstop=5.6,
       fx=[snow(110), breath("Y", 1.5), breath("B", 1.2, size=.6)]),
    sh(word("s25", None, -.1), "xray", "clinic", push((.10, -2.75, 1.50), (-.62, 1.60, 1.30), 30, "the whole room admires the strong half of the picture", to=((.02, -.70, 1.62), (.02, 2.2, 1.60), 33), t=(.12, .95)),
       dict(A=b11_on(-.50, 1.38, 88, "b11_chin", (.25, "b11_near", .45), (1.25, "b11_tell", .35), (2.05, "b11_near", .40), (3.0, "b11_chin", .40)),
            B=b11_on(.52, 1.72, 95, "b11_show", (.9, "b11_show1", .35), (1.6, "b11_show", .35), (2.6, "b11_show1", .40)),
            b11_C=[st("stand", -1.38, .96, 60), (.10, "b11_crane", -1.04, 1.44, 74, .80), (1.55, "b11_crane1", -1.04, 1.44, 74, .30), (2.15, "b11_crane", -1.04, 1.44, 74, .35), (2.95, "b11_crane1", -1.04, 1.44, 74, .30)],
            Y=b11_on(-2.3, .9, 0, "b11_bench", (.35, "b11_bench1", .35), (1.5, "b11_bench2", .35), (2.0, "r1f_bench3", .50), (2.65, "r1f_bench4", .50), (3.30, "b11_bench2", .45))),
       cling=dict(B=b11_way("L", [(0, (.17, 2.17, 1.72)), (.5, (.17, 2.17, 1.72)), (1.2, (.17, 2.17, 1.42)), (1.6, (.17, 2.17, 1.45)), (2.1, (.17, 2.17, 1.72)), (2.9, (.17, 2.17, 1.46))])), z=dict(Y=-.02), fx=[dict(k="motes", n=40, col="#cfeaff")]),
    sh(word("s25", "Where"), "paper", "clinic", push((.30, .35, 1.24), (-.03, 2.2, 1.10), 40, "the weak place gets covered, and then we look where the hand is that belongs to it", to=((.55, -1.95, 1.45), (-1.35, 1.95, 1.02), 41), t=(.47, .74)),
       dict(A=[st("b11_sheet", -.60, 1.72, 32), (.55, "b11_hang", -.35, 1.84, 42, .75), (2.10, "b11_done", -.62, 1.62, 60, .45), (3.05, "b11_done1", -.62, 1.62, 60, .40)],
            Y=b11_on(-2.3, .9, 0, "b11_bench1", (.15, "r1f_bench4", .55), (.85, "r1f_bench3", .55), (1.55, "b11_bench1", .55), (2.30, "b11_bench2", .35), (2.85, "b11_arm", .45), (3.65, "b11_arm1", .50))),
       show=("xline",), blur=.3, z=dict(Y=-.02), lay=dict(paper=[(t, (*p, 0, r, 0)) for (t, p), r in zip(b11_PAPER, (-7, -7, -5, 3, 0, 0))]),
       cling=dict(A=b11_way("L", b11_off(b11_PAPER, -.15, -.045, -.04), -1, 2.0) + b11_way("R", b11_off([k for k in b11_PAPER if k[0] < 1.7], .09, -.045, -.04) + [(1.80, (.09, 2.127, 1.26)), (2.05, (.07, 2.127, 1.10))], -1, 2.08)), fx=[dict(k="motes", n=40, col="#cfeaff")]),
]
