"""Part r1c: the scenes page1, dance, spoon, ball, fridge. Everything in ../shots.py can be used here as it is. New names begin with r1c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- spoon: the bowl stops at his forehead, and while both laugh the spoon hangs down between them, away from both heads
r1c_SPDN = RY(PI / 2 + .60)
# ---- ball: the ball knocks his head back, the head comes back by itself, and he has not noticed
r1c_POSES = dict(r1c_knock=P(lean=-.05, nod=-.26, hands=sym(.05, .19, .79)), r1c_back=P(lean=.0, nod=.05, tilt=.05, hands=sym(.05, .19, .79)),
                 r1c_ffoot=P(hip=(0, .06, .92), lean=-.02, side=.05, nod=.30, hands=two((.08, .25, 1.87), (.05, -.21, 1.89)), feet=two((.02, .13, 0), (.10, -.19, .30))))
r1c_reg = [A.POSES.update(r1c_POSES), SMO.BUSY.update(r1c_POSES)]
SHOTS = [
    sh(word("s8", "Things", -.1), "page1", "kitchen", push((.12, .28, 1.36), (.205, .28, .62), 54, "the rule gets its first line", by=.13),
       dict(JK=[st("b4_hold", -.25, .35, 0)], YK=[st("b4_byside", .12, -.34, 90), (1.95, "b4_tapup", .12, -.34, 90, .40)]),
       look="kitmorn", show=("stool",), z=dict(JK=.02), lay=dict(nbfront=[(0, (.17, .35, .62, 0, -7, 0))]), fingers=dict(YK="open", JK="open"), ache=.12,
       cling=dict(JK=[(-1, 99, "L", (.06, .675, .635))] + b4_way("R", [(0, (.165, .20, .675)), (1.05, (.160, .02, .675)), (1.45, (.165, .02, .69)), (1.80, (.06, .025, .635))]),
                  YK=b4_way("R", [(2.15, (.235, -.04, .80)), (2.42, (.248, .070, .690)), (2.60, (.245, .062, .755)), (2.76, (.248, .070, .690)), (3.05, (.246, .064, .720)), (3.30, (.248, .070, .690)), (3.70, (.246, .055, .690))])), fstop=5.6),
    sh(word("s9", None, -.1), "dance", "kitchen", orbit((.60, -.20, .78), "the happiest moment, the room turns with them", -30, 24, r=2.75, h=.80, z=(.28, .28), lens=56),
       dict(YK=[st("b4_groove", *b4_Y), (1.62, "b4_wide", *b4_Y, .35)], JK=[st("b4_groove1", *b4_J), (.1, "b4_groove", *b4_J, .2), (1.42, "b4_grab", *b4_J, .26), (1.86, "b4_aim", *b4_J, .34)]),
       later="the same evening: the lamp is on and they dance", blur=.5, look="kitwarm", jump=dict(YK=[(-.18, .40, .17), (.80, .38, .15)], JK=[(-.14, .40, .15), (.74, .38, .17)]),
       cling=dict(JK=[(1.62, 1.82, "R", (1.23, .135, .84))]), hold=dict(cup=[(0, (1.25, .22, .785, 90))], spoon=[(0, ("cup", TR((0, 0, .07)) @ RX(.18))), (1.74, ("JK", "hangR", b4_SP), .24)])),
    sh(word("s9", "It's", -.1), "spoon", "kitchen", push((.42, -2.70, 1.02), (.64, -.20, .80), 64, "the best rule in the world and the best friend for it", by=.14),
       dict(YK=[st("b4_wide", *b4_Y), (.02, "b4_chest", *b4_Y, .30), (1.12, "b4_chest2", *b4_Y, .30), (2.15, "b4_ylaugh", *b4_Y, .30)],
            JK=[st("b4_aim", *b4_J), (.42, "b4_poke", *b4_J, .15), (.72, "b4_aim", *b4_J, .26), (1.45, "b4_poke", *b4_J, .15), (2.25, "b4_jlaugh", *b4_J, .32)]),
       look="kitwarm", cling=dict(JK=[(.55, .64, "R", (.64, -.20, 1.08)), (1.58, 1.95, "R", (.69, -.20, 1.05)), (2.30, 9, "R", (.72, -.16, .70))]), hold=dict(cup=[(0, (1.25, .22, .785, 90))], spoon=[(0, ("JK", "hangR", b4_SP)), (1.95, ("JK", "hangR", r1c_SPDN), .28)])),
    sh(word("s11", None, -.1), "ball", "gymhall", hold((-.05, -2.85, 1.02), (-.28, .1, .82), 38, "the hall holds its breath, he does not even blink"), dict(
        YK=[st("b5_still", .75, 0, 180), (.29, "r1c_knock", .75, 0, 180, .08), (.40, "r1c_back", .75, 0, 180, .42), (1.12, "b5_stilldown", .75, 0, 180, .4)], A=[(-1, "k_throw0", -1.85, 0, 0), (-.16, "k_throw1", -1.85, 0, 0, .18), (.42, "b5_stare", -1.85, 0, 0, .35)], B=[st("b5_wait", 1.75, 1.1, 180), (.24, "b5_brr", 1.75, 1.1, 180, .16), (1.0, "b5_wait", 1.75, 1.1, 180, .4)]), scale=dict(A=.68, B=.68),
        lay=dict(dodgeball=b5_keys(b5_hitball, 0, 1.7)), hit=[.30], hitk=.45, fx=[dict(k="star", t=.29, at=(.56, -.05, 1.15), size=.55), dict(k="dust", t=1.08, at=(.35, 0, .02), n=6, size=.45)]),
    sh(word("s12", "The", -.1), "fridge", "kitchen", push((-.02, -4.2, 1.20), (.22, -.35, 1.40), 44, "the smallest arms in the house and the heaviest thing", by=.11),
       dict(YK=[st("b6_f0", -.15, -.35, 0), (.05, "b6_f1", -.15, -.35, 0, .75), (.85, "b6_f0", -.15, -.35, 0, .70), (1.80, "b6_flook", -.15, -.35, 0, .28), (2.32, "r1c_ffoot", -.15, -.35, 0, .32)],
            G=[st("b6_sweep", 1.0, -.45, 180), (1.52, "b6_taps", 1.0, -.45, 180, .15), (2.45, "b6_below", 1.0, -.45, 180, .20)]),
       later="a little later: he has carried it into the middle of the room, and Grandpa sweeps", look="kitmorn", without=("fridge",), hold=dict(fridge=[(0, ("YK", "both", TR((0, 0, .06))))], broom=[(0, ("G", "both", b6_BROOM))])),
]
