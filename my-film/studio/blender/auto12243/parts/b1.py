"""Part b1: the scenes open, trust, redcome. Everything in ../shots.py can be used here as it is. New names begin with b1_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b1_free = A.FREE.update({"b1_fear", "b1_fear2", "b1_slip", "b1_pain", "b1_up", "b1_miss", "b1_trust", "b1_nod", "b1_end", "b1_end2"})   # carried by the hand
b1_low = A.LOW.update({"b1_strain", "b1_haul", "b1_glance", "b1_hold", "b1_seered", "b1_seegold"})                      # lie on the plate
def b1_hang(left, fl, fr, **k): return Q(_OH, **{**dict(hip=(-.02, -.02, .915), hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.5, .7), tilt=.06, lz=1.2, brow=1.45, wide=1.35), **k})
def b1_lie(right=(.34, -.38, .06), **k): return P(**{**dict(hip=(0, 0, .13), lean=1.54, feet=sym(-.80, .11, .03), toe=(1.4, 1.4), hands=two((.68, .15, -.30), right), nod=-.25, brow=.9, wide=1.1), **k})
POSES = dict(
    # his left hand stays inside y .30: the strut lies next to him at that side and he must not touch it yet
    b1_fear=b1_hang((.24, .28, 1.16), (.26, .10, .18), (-.20, -.10, .10), nod=-.42, yaw=-.08, side=.02),
    b1_fear2=b1_hang((.14, .33, 1.30), (-.16, .10, .12), (.24, -.10, .24), nod=-.36, yaw=.06, side=-.07),
    b1_slip=b1_hang((.40, .22, 1.62), (.36, .12, .36), (-.12, -.11, .26), nod=-.58, yaw=0., side=-.02, curl=.4, brow=1.7),
    b1_pain=b1_hang((.28, .22, 1.36), (-.10, .10, .22), (.16, -.10, .30), nod=-.16, yaw=.05, side=-.06, curl=.5, brow=1.1, wide=.55),
    b1_up=b1_hang((.02, .27, 1.93), (.10, .10, .34), (-.24, -.10, .14), nod=-.66, yaw=-.05, side=-.03, brow=1.3),
    b1_miss=b1_hang((.40, .09, 1.44), (-.20, .11, .14), (.22, -.10, .22), nod=-.50, yaw=-.12, side=.05, brow=1.6),
    b1_end=b1_hang((.30, .15, 1.08), (.22, .10, .16), (-.18, -.10, .08), nod=-.44, yaw=-.08, side=.02),
    b1_end2=b1_hang((.32, .14, 1.26), (-.16, .10, .12), (.24, -.10, .24), nod=-.36, yaw=.06, side=-.05),
    b1_trust=b1_hang((.28, .16, 1.06), (.08, .08, .10), (-.08, -.09, .06), nod=-.86, yaw=.10, side=.13, tilt=-.10, brow=.55, wide=1.15, lz=.5),
    b1_nod=b1_hang((.28, .16, 1.09), (.02, .08, .07), (.02, -.09, .08), nod=-.64, yaw=.10, side=.13, tilt=-.10, brow=.35, wide=1., lz=.7),
    b1_hold=b1_lie(),
    b1_strain=b1_lie((.44, -.40, .05), lean=1.58, nod=-.12, brow=1.4, wide=1.3),
    b1_haul=b1_lie((.30, -.40, .05), lean=1.45, curl=-.3, nod=-.30, brow=-.7, wide=.9),
    b1_glance=b1_lie((.32, -.40, .06), lean=1.42, curl=-.5, nod=.18, yaw=1.60, tilt=-1.1, brow=.5, wide=1.2),   # chin up, over his left shoulder to the finish
    b1_seegold=b1_lie((.34, -.40, .06), lean=1.55, nod=-.05, yaw=.10, brow=.8),
    b1_seered=b1_lie((.30, -.40, .05), lean=1.40, curl=-.6, nod=-1.15, yaw=0., brow=.7, wide=1.3))
b1_dn = lambda K: [(t, add(W0, (0, 0, d))) for t, d in K]
b1_SG = [(0, 0.), (.43, 0.), (.52, -.045), (1.33, -.055), (1.62, 0.)]        # Gold drops through the hand on beat 1, and is pulled back on beat 3
b1_SB = [(0, 0.), (.43, 0.), (.52, -.034), (1.33, -.042), (1.62, 0.)]        # Blue's hand only gives a little: the rest is the slip
b1_ZG = [(t, round(G0[2] + d, 4)) for t, d in b1_SG]
b1_G = lambda K: [(t, n, *G0[:2], GA, *d) for t, n, *d in K]
b1_B = lambda K: [(t, n, *BLIE, *d) for t, n, *d in K]
SHOTS = [
    sh(0.0, "open", "canyon", travel([(0, *near(W0)), (.24, *near(W0, .94)), (.50, (-2.25, -.80, .15), (-.25, -.12, -.58), 31), (.76, (-3.25, -1.12, 1.12), (.30, -.33, -.32), 26), (1, (-3.36, -1.17, 1.22), (.32, -.34, -.30), 26)], "first only fear and a slipping hand, then the drop and the finish he could lose", hand=.5),
       dict(G=b1_G([(-1, "b1_fear2"), (-.15, "b1_fear", .4), (.43, "b1_slip", .16), (.80, "b1_fear2", .45), (1.33, "b1_pain", .22), (1.62, "b1_up", .42), (2.25, "b1_miss", .22), (2.62, "b1_end2", .5), (3.05, "b1_end", .5)]),
            B=b1_B([(-1, "b1_hold"), (.43, "b1_strain", .14), (1.33, "b1_haul", .30), (2.60, "b1_glance", .42)]), P=[(-1, "run", 4.5, 0, 0), (-.95, "run", 17.5, 0, 0, 4.95)]),
       gait=dict(P="run"), z=dict(G=b1_ZG), cling=dict(B=held("L", b1_dn(b1_SB), off=TOPOFF), G=held("R", b1_dn(b1_SG))), fingers=LOCK("B", [(0, 1), (.38, .93), (.52, .80), (1.30, .84), (1.50, 1)], [(0, 1), (.40, 1), (.54, .72), (1.30, .78), (1.50, 1)]), hit=[.45], hitk=.35,
       fx=[FALLBITS(-.5, 26, (-.20, -.36, .30), spread=.75, size=1.3, v=(-.1, 0, .2)), FALLBITS(-.35, 9, (-.05, .30, -.05), spread=.6, size=1.2), FALLBITS(.45, 12, (-.05, -.55, -.05), spread=.5, size=1.3), FALLBITS(1.5, 12, (-.08, -.75, -.15), spread=1.4, size=1.7), dict(k="dust", t=.45, at=(-.05, -.5, -.1), n=6, size=.5), dict(k="sweat", who="G", t=-.2, dur=2.2), dict(k="halo", t=-1., at=(29.2, 0, 2.5), dz=0, r=4.2, a=.95, col="#ffc02e"), DRIFT], focus=[(0, "G"), (2.2, "G"), (3.2, (6, 0, .5))], fstop=4., life=1.3),
    sh(3.6, "trust", "canyon", push((-1.02, -.72, .60), (-.33, -.10, -.60), 31, "we look down with Blue at a face that trusts him", by=.12),
       dict(G=b1_G([(-.5, "b1_end"), (.02, "b1_trust", .40), (.45, "b1_nod", .20), (.66, "b1_trust", .24)]), B=b1_B([(-.5, "b1_glance"), (.04, "b1_seegold", .34)])), z=dict(G=[(0, G0[2])]), cling=GRIPB, fingers=LOCK("B"), focus="G", fstop=4., fx=[FALLBITS(-.2, 6, (.0, -.5, -.1), spread=.8, size=1.1), DRIFT]),
    sh(4.5, "redcome", "canyon", rack((1.95, -.35, .75), (-2.0, .28, .47), 52, "Blue sees that another one will be faster", "B", "R", .10),
       dict(G=b1_G([(0, "b1_trust")]), B=b1_B([(-.5, "b1_seegold"), (.0, "b1_seered", .26), (.45, "b1_glance", .34)]), R=[(-1, "run", -16.0, .75, 0), (-.95, "run", -4.5, .75, 0, 2.3)]), gait=dict(R="sprint"), z=dict(G=[(0, G0[2])]), cling=GRIPB, fingers=LOCK("B"),
       fx=[dict(k="dust", t=.05, at=(-11.2, .75, 0), n=8), dict(k="dust", t=.45, at=(-8.9, .75, 0), n=8), dict(DRIFT, at=(-6., .5, 1.2))], focus=[(0, "B"), (.08, "B"), (.26, "R"), (.52, "R"), (.76, "B")], fstop=3.2),
]
