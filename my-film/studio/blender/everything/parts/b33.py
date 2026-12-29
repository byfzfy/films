"""Part b33: the scenes ridge, rise, slide, sitdown, day1, away2. Everything in ../shots.py can be used here as it is. New names begin with b33_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def b33_pan(who, pos, off, lens, why, to=None, hand=.25):
    """the camera stands at pos and turns with somebody who comes closer; off counts from the ground under him, to=(off, lens) at the end"""
    p, a, b = Vector(pos), Vector(off), Vector(to[0]) if to else Vector(off); l1 = to[1] if to else lens
    def f(c, t): x, y, z, k = c["where"](who, t); e = ss(t / c["dur"]); return p, Vector((x, y, z)) + a.lerp(b, e), mix(lens, l1, e), 0.
    return dict(move="track", why=why, fn=f, hand=hand)
b33_SOFT = ("summitblue", "sunrise", -640., 360.)      # the side of the sky away from the sun: a little cooler, so his gold stays gold
# ------------------------------------------------------------------ poses on the bench (his left hand holds the phone)
b33_EL = [(-.15, .35, -1.), (-.25, .55, -.8)]; b33_KNEE = (.27, -.13, .70)
POSES = dict(
    b33_turn=P_(lean=-.02, curl=-.1, nod=.02, tw=.18, hands=two((.10, .24, .84), (.08, -.22, .82)), feet=A.APART),
    b33_touched=P_(hip=(-.01, 0, .915), lean=.05, curl=.2, nod=.16, tilt=.10, hands=two((.08, .19, .80), (.10, -.19, .82)), feet=A.APART),
    b33_lower=Q("sit", hip=(.12, 0, .74), lean=.66, curl=.2, nod=-.12, hands=two((.40, .17, .74), (.02, -.31, .66))),
    b33_sat=Q("sit", hip=(0, 0, .545), lean=.24, curl=.6, nod=.12, hands=two((.34, .14, .70), (.30, -.15, .70))),
    b33_sigh=Q("sit", hip=(0, 0, .565), lean=-.10, curl=-.45, nod=-.14, hands=sym(.24, .14, .70)),
    b33_shift=Q("sit", hip=(0, .06, .60), lean=.26, side=.12, nod=.06, yaw=-.40, hands=two((.02, .34, .58), (.04, -.26, .60))),
    b33_feel=Q("sit", lean=-.03, curl=-.1, nod=-.06, hands=two((.20, .19, .72), b33_KNEE)),
    b33_dip=Q("sit", lean=-.02, curl=.3, nod=.46, yaw=.32, brow=.6,hands=two((.17, .20, .70), b33_KNEE)),
    b33_draw=Q("sit", lean=.02, curl=.3, nod=.40, yaw=.34, brow=.7,hands=two((.30, .26, .88), b33_KNEE), el=b33_EL),
    b33_see=Q("sit", lean=.05, curl=.3, nod=.26, yaw=.46, brow=.8, wide=1.1,hands=two((.43, .28, 1.05), b33_KNEE), el=b33_EL),
    b33_sun=Q("sit", lean=-.08, curl=-.5, nod=-.22, yaw=.05, hands=sym(.25, .13, .70)),
    b33_glance=Q("sit", hip=(0, 0, .566), lean=-.07, curl=-.4, nod=-.10, yaw=1.30, tw=.35, brow=.6, hands=sym(.25, .13, .70)))
def b33_pk(x=0., y=0.): return ("Y", "back", TR((.09 + x, .06 + y, -.36)))      # the phone in the belt pocket
def b33_hand(turn): return ("Y", "hangL", TR((0, 0, .085)) @ RZ(turn) @ RY(.25))      # held at its lower end, so the number stays free
def b33_half(x=0., z=0.): return ("Y", "hangL", TR((.02 + x, .01, .02 + z)) @ RZ(-1.05) @ RY(.25))      # his hand lies round it, half out of the pocket
b33_HUM = [(round(.05 + .045 * i, 3), b33_half(.007 * (-1) ** i, .005 * (-1) ** (i // 2)), .04) for i in range(1, 11)]   # it hums: half a second of trembling
SHOTS = [
    sh(word("s50", None, -.2), "ridge", "hill", b33_pan("Y", up(22.6, 2.7, .95), (0, -.75, 1.25), 80, "a long lens lets him come up to us out of the dark, away from the lamp", to=((0, .12, 1.18), 74)), dict(Y=go(6., 7.5, 3.7, 0, "b8_proud")), look=("hillrain", "hillclear", 0., 4.6), **HOT, gait=dict(Y="run"), focus="Y", eyes=dict(Y=[(1.5, up(40., 2., 3.2))]), fx=[hillrain(n=130), breath(every=1.), dict(k="splash", t=1.75, at=up(12.6, -.1), size=.45)], blur=.3),
    sh(sec(514), "rise", "summit", crane((.75, -7.4, .80), (0, -1.0, 1.35), ((-.60, -3.6, 2.05), (.30, 3.0, 1.60)), 30, "the same way into the light as on day one hundred, but he looks"), dict(Y=[(-.6, "b8_proud", 0, -5.4, 90), (-.55, "b8_proud", *EDGE, 2.5), (2.0, "b3_there", *EDGE, .5), (2.9, "e_breathin", *EDGE, .8), (3.9, "b3_full", *EDGE, .7)], R=[(-1, "e_bench", -2.07, -.78, 90)]), look=("summitblue", "sunrise", 1., 5.), sun=[(0, .72), (5, .96)], gait=dict(Y="run"), feet=WORN, shine=dict(Y=[(0, 1.), (4, .4)]), fx=[dict(k="rain", n=45, t=0, dur=.7), dict(k="rain", n=35, t=0, dur=1.3), dict(k="rain", n=25, t=0, dur=2.1), breath(every=.9), MOTES]),
    sh(sec(519.3), "slide", "summit", hold((-2.6, -3.9, 1.45), (-1.40, .3, 1.08), 45, "she makes room, and the sun stands in the gap between them"), dict(R=[(-1, "e_bench", -2.07, -.78, 90), (.15, "e_benchlook", -2.07, -.78, 90, .35), (.85, "b33_shift", -2.28, -.78, 90, .28), (1.13, "e_benchlook", *BL, .40)], Y=[(-1, "b3_full", -.10, .85, 90), (.30, "b33_turn", -.10, .85, 215, .65), (1.35, "b33_touched", -.10, .85, 215, .45), (1.95, "stand", -.75, .10, 205, .9)]), sun=.96, feet=WORN, shine=dict(Y=.3), eyes=dict(Y=[(.35, "R")]), fx=[MOTES], fstop=4., focus="R"),
    sh(sec(522), "sitdown", "summit", hold((-2.25, 2.45, 1.00), (-2.05, -.70, 1.03), 46, "nothing has to be said, so nothing moves but him"), dict(R=[(-1, "e_benchlook", *BL), (2.0, "e_bench", *BL, .7)], Y=[(-.6, "stand", -.75, .10, 180), (-.5, "stand", -1.70, -.20, 180, .8), (.35, "stand", -1.70, -.36, 90, .45), (.80, "b33_lower", *BR, .40), (1.20, "b33_sat", *BR, .22), (1.55, "b33_sigh", *BR, .65), (2.4, "e_bench", *BR, .6)]), look=b33_SOFT, sun=.96, feet=WORN, shine=dict(Y=.05), eyes=dict(Y=[(0, None), (1.5, "R"), (2.15, (4., 40., 3.))]), fx=[MOTES]),
    sh(sec(525), "day1", "summit", travel([(0, (-2.60, -.26, 1.10), (-1.80, -.56, 1.06), 31), (.30, (-2.60, -.26, 1.10), (-1.80, -.56, 1.07), 31), (1, (-2.58, -.32, 1.22), (-1.90, -.48, 1.19), 36)], "we sit where she sits and see how small the number is now", hand=.15), dict(Y=[(-1, "b33_feel", *BR), (.30, "b33_dip", *BR, .35), (.90, "b33_draw", *BR, .40), (1.3, "b33_see", *BR, .50)], R=[(-1, "e_bench", *BL)]), look=b33_SOFT, sun=.96, feet=WORN, hold=dict(sphone=[(0, b33_half()), *b33_HUM, (.90, b33_hand(-1.05), .30)]), phone=[(0, "dark"), (.9, "DAY 1")], glass=[(1.7, 0), (2.6, .8)], shine=dict(Y=.05), fx=[MOTES], focus=[(0, (-1.85, -.62, .80)), (.95, (-1.85, -.62, .80)), (1.75, (-1.98, -.35, 1.2))], fstop=5.6),
    sh(sec(528.6), "away2", "summit", push((-2.25, -2.10, 1.20), (-2.02, .10, 1.19), 36, "the phone goes down, and behind it stands the sun he once missed", by=.05), dict(Y=[(-1, "b33_see", *BR), (.45, "b33_draw", *BR, .40), (.85, "b33_dip", *BR, .35), (1.35, "b33_sun", *BR, .55), (2.3, "b33_glance", *BR, .50)], R=[(-1, "e_bench", *BL)]), sun=.965, feet=WORN, shine=dict(Y=[(.6, .2), (2.2, .6)]), eyes=dict(Y=[(0, None), (2.3, "R")], R=[(0, None), (1.9, "Y")]), hold=dict(sphone=[(0, b33_hand(-.45)), (1.15, b33_pk(), .15)]), size=dict(sphone=[(0, 1.), (.95, 1.), (1.3, .6)]), phone=[(0, "DAY 1"), (1.0, "dark")], glass=[(0, .8), (.6, 0)], fx=[MOTES], focus=[(0, (-1.98, -.35, 1.2)), (.7, (-1.98, -.35, 1.2)), (1.6, "Y")], fstop=5.6),
]
