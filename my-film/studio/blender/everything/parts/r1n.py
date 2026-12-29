"""Part r1n: the scenes greyday, pick, again0, snow, thumb. Everything in ../shots.py can be used here as it is. New names begin with r1n_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # greyday: he breathes in and out, that is all he does; the shadow gets bored: it leans to the side and taps on its knee
    r1n_sigh=Q("sitfloor", hip=(-.04, 0, .16), lean=-.04, curl=.55, nod=.16, hands=two((.27, .18, .51), (.21, -.19, .47)), brow=1.2, wide=.9),
    r1n_bored=P_(**b24_S, lean=.26, curl=.7, nod=.10, side=.12, tilt=.26, hands=two((.32, .28, .28), (.30, -.28, .40))), r1n_tap=P_(**b24_S, lean=.29, curl=.8, nod=.14, side=.10, tilt=.24, hands=two((.32, .28, .28), (.32, -.28, .28))),
    # again0: the shadow looks up to the number before it breaks
    r1n_up=P_(hip=(.0, 0, .90), lean=.02, curl=.1, nod=-.30, yaw=.10, hands=sym(.02, .30, .86), feet=A.APART),
    # snow: the breath he held goes out, the shoulders sink; the hand with the shoe stays
    r1n_out=P_(hip=(-.05, 0, .835), lean=.25, curl=1.2, nod=.50, brow=1.1, wide=.8, hands=two((.05, .20, .78), (.52, -.10, 1.10)), feet=_F, el=_EL),
    # thumb: he bends a little nearer before he understands
    r1n_near=P_(hip=(.0, .02, .88), lean=.13, curl=.6, nod=.27, yaw=-.15, tilt=-.05, brow=.6, wide=.9, hands=two((.05, .22, .86), (.50, -.12, 1.30)), feet=_F))
SHOTS = [
    sh(word("s41", None, -.3), "greyday", "room", hold((2.80, -2.45, .92), (1.10, .62, 1.06), 37, "the day goes by, he does not"),
       dict(Y=[(-1, "b24_floor0", *b24_HIM), (.20, "r1n_sigh", *b24_HIM, .80), (1.05, "b24_floor0", *b24_HIM, .75), (1.9, "b24_floor1", *b24_HIM, 1.6), (4.3, "b24_floor2", *b24_HIM, 1.5)], S=[(-1, "b24_perch0", *b24_PERCH), (.5, "b24_perch1", *b24_PERCH, 1.8), (2.35, "r1n_bored", *b24_PERCH, .60), (3.00, "r1n_tap", *b24_PERCH, .16), (3.20, "r1n_bored", *b24_PERCH, .20), (3.44, "r1n_tap", *b24_PERCH, .16), (3.9, "b24_perch2", *b24_PERCH, 2.4)]),
       later="the whole grey day afterwards: he slid down to the floor, the shadow took the bed", look=("roomgrey", "roomblue", 4.2, 6.3), scale=dict(S=1.5), z=dict(S=.49), noblob=1, noant=1, grey=dict(Y=.70), drain=[(0, .7), (4., .6), (6.2, .35)], num=b24_num([(0, 1.4), (3.8, 1.2), (6.2, .55)], -1.05), without=("chair",),
       hold=dict(wpair=[(0, b24_LAY)], sphone=[(0, b24_PH)], umbrella=b24_brolly(.05, -1.5, 1.6, 1.9, 3.35, .90), umbrella2=b24_brolly(1.5, 1.7, -1.7, 2.0, 3.75, .98), umbrella3=b24_brolly(3.1, -1.7, 1.6, 2.0, 3.45, .88),
                 tape2=[(0, (2.4, 6.8, 5.6)), (.01, (-2.4, 6.8, 3.6), 5.8, .01)]), size=dict(tape2=.01), lit=dict(tape2=[(0, 60), (3.4, 110), (4.9, 80), (6.1, 0)]),      # the sun behind the house: its window light walks over the floor and over him
       phone=[(0, "0")], vio=dict(S=[(0, .7), (4, .8), (6.2, 1.8)]), smile=dict(S=[(0, .1), (4.2, .1), (5.8, .5)]), eyes=dict(S=[(0, "Y")]), fx=[dict(b1_RAIN, n=110), GREYM], focus="Y", fstop=5.6),
    sh(word("s42", None, -.2), "pick", "room", push((-.80, -.95, .30), (.33, .22, .50), 31, "we wait on the floor for the hand, and go up with the shoes because they are heavy", to=((-.95, -1.25, .62), (.42, .20, .84), 32), t=(.30, 1.), ease=(.45, .35), hand=.1),
       dict(Y=[(-1, "b24_reach", .75, .15, 180), (-.05, "b24_down", .75, .15, 180, .52), (.62, "b24_tug", .75, .15, 180, .30), (.86, "b24_carry", .75, .15, 180, .85)]), later="later that evening: he has got up from the floor, the lamp is on", look="roomcold", grey=dict(Y=.55), drain=.45, num=b24_num(.95),
       hold=dict(wpair=[(0, b24_LAY), (.50, ("Y", "hangR", GRIP), .14)], sphone=[(0, b24_PH)]), phone=[(0, "0")], fingers=dict(Y=("R", [(0, .15), (.40, .2), (.60, 1)])), eyes=dict(Y=[(0, b24_LAY[:3]), (1.15, (-1.85, .30, .55))]), focus="Y", fstop=5.6, fx=[GREYM]),
    sh(sec(382.6), "again0", "room", push((-3.90, -3.30, .75), (-.85, .60, 3.05), 25, "we know this picture, but now we stand on the other side and come down to him", to=((-3.20, -2.70, .95), (-1.05, .45, 1.95), 28), t=(.10, 1.)),
       dict(Y=[(-1, "b24_rim", *BINAT), (-.15, "b5_over", *BINAT, .7), (b24_BURST, "e_flinch", *BINAT, .22), (b24_BURST + .45, "b5_sag", *BINAT, .75)], S=[(-1, "b4_loom", *b1_SH), (.25, "r1n_up", *b1_SH, .85), (b24_BURST - .1, "b1_over", *b1_SH, 1.3)]),
       look="roomcold", scale=dict(S=1.45), grey=dict(Y=.45), drain=[(0, .34), (b24_BURST - .1, .08), (2.8, .15)], count=dict(at=(-.62, 1.35, 4.62), size=2.05, burst=b24_BURST, dim=.68), gold=[(0, 0), (b24_BURST - .1, .8), (b24_BURST, .8), (b24_BURST + .8, 0)], hold=SHOES, fingers=dict(Y=("R", 1)), smile=dict(S=.2), eyes=dict(S=[(0, "Y")]), focus="Y", fstop=5.6,
       fx=[dict(k="goldfall", t=.3, n=70, at=(-.9, .6, 0), box=(2.6, 1.2, 4.2)), b1_RAIN, MOTES], shadowres=.7),
    sh(sec(385.2), "snow", "room", push((-2.65, -2.35, 1.22), (-1.56, .28, 1.08), 42, "gold falls like snow, and we wait for one hand", to=((-2.25, -1.25, 1.14), (-1.66, .30, 1.10), 42)), dict(Y=[(-1, "b5_loose", *BINAT), (1.9, "b25_open", *BINAT, 1.5), (b25_SLIP + .12, "b25_catch", *BINAT, .18), (4.35, "b25_hold", *BINAT, .9), (5.30, "r1n_out", *BINAT, .75), (6.15, "b25_hold", *BINAT, .80)]), look="roomcold", grey=dict(Y=.45), drain=.15, noant=1,
       fingers=dict(Y=("R", [(0, 1), (1.7, .95), (b25_SLIP, .25), (b25_SLIP + .15, .25), (b25_SLIP + .30, .75)])),
       hold=dict(wshoe=[(0, ("Y", "hangR", b25_LEFT))], dshoe=[(0, ("Y", "hangR", b25_IN)), (2.3, ("Y", "hangR", TR((.01, 0, -.03)) @ b25_IN), 1.2), (b25_SLIP, b25_hang(.20), .34), (b25_SLIP + .34, b25_hang(-.16, .02), .34), (b25_SLIP + .68, b25_hang(.09), .38), (b25_SLIP + 1.06, b25_hang(), .45)],
                 piece=[(0, (-2.36, -.05, 2.55, 20)), (0, (-2.30, -.05, .10, 200), 6.4, 1e-6)], piece2=[(0, (-.95, .95, 3.0, -30)), (0, (-.85, .95, 1.0, 120), 6.6, 1e-6)], piece3=[(0, (-2.55, .95, 1.9, 70)), (0, (-2.6, .95, .05, -60), 5.6, 1e-6)]),
       size=dict(piece=.30, piece2=.42, piece3=.34), eyes=dict(Y=[(0, (-1.85, .30, .85)), (.9, (-2.0, -.2, 1.95)), (1.7, (-2.0, -.2, 1.70)), (2.5, (-2.0, -.15, 1.40)), (3.2, (-1.95, .0, 1.05)), (b25_SLIP + .05, (-1.88, .20, .75))]),
       fx=[dict(k="goldfall", n=110, at=(-1.6, .1, 0), box=(2.4, 1.6, 3.4)), MOTES], focus="Y", fstop=4.),
    sh(word("s44", None, -1.7), "thumb", "room", travel([(0, tuple(b25_C), tuple(b25_C + Vector((.80, .60, .36))), 27), (.40, tuple(b25_C + Vector((-.02, -.02, 0))), tuple(b25_C + Vector((.80, .57, .38))), 27), (1., (-2.32, -.46, 1.27), (-1.54, .38, 1.36), 42)], "from the tape to the face that remembers it", hand=.1),
       dict(Y=[(-1, "b25_look", *BINAT), (.10, "r1n_near", *BINAT, .80), (1.0, "b25_look2", *BINAT, .9)]), look="roomcold", soft=1.4, noant=1, grey=dict(Y=[(0, .45), (2.6, .36)]), fingers=dict(Y=("R", .85)), cling=dict(Y=[(-1, 9, "R", (b25_O[0], b25_O[1], b25_O[2] + .01))]), hold=dict(dshoe=[(0, (*b25_O, -131))]),
       eyes=dict(Y=[(0, (-1.95, .20, 1.10))]), fx=[*b25_print((.0185, 0), (.0135, .0007), (.0086, .0014), (.0038, .0018)),dict(k="goldfall", n=40, at=(-1.2, .9, 0), box=(1.6, .5, 2.6))], focus=[(0, tuple(b25_T)), (1.15, tuple(b25_T)), (1.8, "Y")], fstop=2.),
]
