"""Part b10: the scenes goon, lampa, lampb, lampc, lampd, past1. Everything in ../shots.py can be used here as it is. New names begin with b10_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b10_POLE = (-.56, 1.12, 0)      # beside the lamp: his left hand reaches the pole in front of him, so we see the arm
b10_KERB = 1.95                 # here the duck stands on the kerb
POSES = dict(
    # up from the shoe that was tied all the time
    b10_peek=P_(**{**_KNE, "hip": (-.05, 0, .49)}, lean=.42, curl=.3, nod=-.22, brow=.6, wide=1.2, hands=two((.33, .18, .30), (.33, .02, .30))),
    b10_press=P_(hip=(.06, 0, .62), lean=.62, curl=.8, nod=-.05, brow=.9, wide=.5, hands=two((.33, .15, .60), (.30, -.02, .60)), feet=two((.27, .11, 0), (-.34, -.11, .02)), toe=(0, .8)),
    b10_up=P_(hip=(-.03, 0, .89), lean=.12, curl=.9, nod=.18, brow=.7, hands=two((.08, .20, .78), (.10, -.21, .76)), feet=A.APART),
    # on his belly: he reaches for the hill, the arm falls, the back pumps
    b10_flat=Q(A.DOWN, hip=(.61, 0, .13), lean=1.54, nod=.02, yaw=-1.10, curl=.0, hands=two((1.06, .32, .04), (1.50, -.27, .05)), **_SA),
    b10_heave=Q(A.DOWN, hip=(.60, 0, .20), lean=1.40, nod=-.06, yaw=-1.10, curl=1.2, hands=two((1.06, .32, .04), (1.50, -.27, .05)), **_SA),
    b10_reach=Q(A.DOWN, hip=(.61, 0, .15), lean=1.16, nod=-.62, yaw=-.30, curl=-.6, hands=two((.98, .32, .04), (1.42, -.24, .62)), **_SA),
    # on his knees: down on the hands, then the air comes out
    b10_sink=P_(hip=(-.16, 0, .43), lean=.92, curl=1.2, nod=.35, brow=1.3, wide=.1, hands=two((.50, .18, .05), (.52, -.18, .05)), feet=sym(-.46, .11, .03), toe=(1.2, 1.2)),
    b10_gasp=P_(hip=(-.10, 0, .49), lean=-.10, curl=-.5, nod=-.42, brow=1.3, wide=.3, hands=sym(.10, .21, .50), feet=sym(-.46, .11, .03), toe=(1.2, 1.2)),
    b10_blow=P_(hip=(-.12, 0, .46), lean=.30, curl=1.1, nod=.18, brow=1.1, wide=.5, hands=sym(.16, .20, .46), feet=sym(-.46, .11, .03), toe=(1.2, 1.2)),
    # hands on his knees, and a gust that pushes him
    b10_gust=P_(hip=(-.16, 0, .84), lean=.22, curl=.9, nod=.30, brow=1.3, wide=.1, hands=two((.14, .18, .60), (.36, -.06, 1.42)), feet=two((.16, .13, 0), (-.30, -.13, 0))),
    # one hand on the pole
    b10_lean=P_(hip=(-.22, .02, .82), lean=.62, curl=1.2, nod=.50, brow=.7, wide=.5, hands=two((.50, .27, 1.12), (.16, -.19, .56)), feet=two((.10, .10, 0), (-.18, -.11, 0))),
    b10_head=P_(hip=(.0, .02, .90), lean=.02, curl=-.3, nod=-.30, brow=.1, wide=1.2, hands=two((.50, .27, 1.24), (.04, -.22, .79)), feet=two((.10, .10, 0), (-.18, -.11, 0))),
    b10_tall=P_(hip=(.02, .01, .925), lean=-.05, curl=-.7, nod=-.38, brow=-.1, wide=1.25, hands=two((.50, .27, 1.28), (.02, -.24, .82)), feet=two((.10, .10, 0), (-.18, -.11, 0))))
SHOTS = [
    sh(sec(143.6), "goon", "canal", push((-.4, -3.0, 1.0), (3.2, .2, 1.05), 34, "he goes on although nobody would have seen it", to=((1.1, -2.7, 1.12), (5.6, .2, 1.12), 36), t=(.30, 1.)),
       dict(Y=[(-1, "e_tieknee", 2.0, .1, 0), (.08, "b10_peek", 2.0, .1, 0, .30), (.62, "b10_press", 2.0, .1, 0, .34), (.98, "b10_up", 2.0, .1, 0, .42), (1.55, "hunch", 9.6, .1, 0, 3.6)]), feet=NEW,
       go=dict(duck2=[(0, *b9_FAR, 0)]), hold=dict(duck=[(0, b9_dk(2.92, -.72, 175, .26, -.10)), (.50, b9_dk(2.92, -.72, 175), .20), (1.75, b9_dk(2.94, -.74, 95, .10), .30), (2.25, b9_dk(2.98, -.74, 20, -.10), .30), (2.65, b9_dk(2.98, -.74, 8, .24, -.08), .22)]),
       eyes=dict(Y=[(0, None), (.10, (16, .2, 1.4)), (.60, None), (1.1, (18, 0, 1.6))]), fx=[breath(every=.8), *b9_ICE]),
    sh(word("s17", None, -.2), "lampa", "hill", hold(*LAMPCAM, "always the same picture, so only he can change"),
       dict(Y=[(-1, "b10_flat", *FALL), (.10, "b10_reach", *FALL, .50), (.78, "b10_flat", *FALL, .20), (1.12, "b10_heave", *FALL, .32), (1.48, "b10_flat", *FALL, .32), (1.84, "b10_heave", *FALL, .32)]), look="hillrain", feet=NEW, noblob=1, noant=1,
       fx=[hillrain(), breath(every=.72, size=.8), dict(k="splash", t=.90, at=up(.55, -.27), size=.35)]),
    sh(sec(150.2), "lampb", "hill", hold(*LAMPCAM, "always the same picture, this time he kneels"),
       dict(Y=[(-1, "b10_blow", -.45, 0, 0), (.08, "b10_sink", -.45, 0, 0, .36), (.72, "b10_gasp", -.45, 0, 0, .48), (1.36, "b10_blow", -.45, 0, 0, .50)]), look="hillfog", feet=NEW, noblob=1, noant=1, fx=[breath(every=9., size=1.5) | dict(t=1.38), breath(every=9., size=.9) | dict(t=.30)]),
    sh(sec(152.3), "lampc", "hill", hold(*LAMPCAM, "always the same picture, this time he stands"),
       dict(Y=[(-1, "pant", -.45, 0, 0), (.66, "b10_gust", -.55, 0, 0, .24), (1.32, "pant", -.55, 0, 0, .40)]), look="hillwind", feet=NEW, wind=(-1.2, .2), fx=[dict(k="leaves", n=90, at=(0, 0, 1), box=(6, 2, 3)), breath(every=.62)]),
    sh(sec(154.4), "lampd", "hill", hold(*LAMPCAM, "always the same picture, and now he looks up"),
       dict(Y=[(-1, "b10_lean", *b10_POLE), (.50, "b10_head", *b10_POLE, .75), (1.45, "b10_tall", *b10_POLE, .80)]), look="hillclear", feet=USED, eyes=dict(Y=[(0, None), (.55, (14, 2, 9))]), fx=[breath(every=1.2)]),
    sh(sec(157), "past1", "hill", hold(*LAMPCAM, "the camera waits for him to stop, and he does not"), dict(Y=go(6., -8.2, 2.9, 0, "b8_proud")), look="hillclear", gait=dict(Y="run"), feet=USED,
       eyes=dict(Y=[(1.5, (b10_KERB, -1.6, 1.0)), (3.75, None)]), smile=dict(Y=[(1.6, 0), (2.2, .7)]), size=dict(duck=1.35),
       hold=dict(duck=[(0, (b10_KERB, -1.62, .115, 175)), (1.0, (b10_KERB, -1.62, .115, 150), .25), (2.55, (b10_KERB, -1.62, .115, 195), .22), (3.35, (b10_KERB + .05, -1.62, .115, 90), .26, .07), (3.80, (b10_KERB + .10, -1.62, .115, 15), .26, .05), (5.6, (b10_KERB + .10, -1.62, .115, 170), .50)]),
       fx=[breath(every=.9), dict(k="leaves", t=2.75, n=26, at=(.3, .3, .1), box=(2.2, .9, 1.9))]),
]
