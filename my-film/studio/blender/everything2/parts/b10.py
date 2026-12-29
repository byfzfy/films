"""Part b10: the scenes crane, sandwich, screens, oneglove. Everything in ../shots.py can be used here as it is. New names begin with b10_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- the crane. It lies beyond him, so that its near lower beam ends exactly over his left hand and nothing goes through his head
b10_Y, b10_HX, b10_HY, b10_REST = .65, .22, .31, 11.0                  # where the crane stands, where his hand is, the angle at which it rests
def b10_hand(a):
    """his left wrist right under the beam, when the crane has this angle"""
    r = math.radians(a); d = (12.5 - b10_HX - .3775 * math.sin(r)) / math.cos(r); return (b10_HX, b10_HY, d * math.sin(r) - .3775 * math.cos(r) - .150)
b10_T = 1.95                                                            # the second of the catch
def b10_drop(t): return 62 - (62 - b10_REST) * ((t + .45) / (b10_T + .45)) ** 2.3 if t < b10_T else b10_REST - 1.1 * math.exp(-6 * (t - b10_T)) * math.sin(15 * (t - b10_T))      # tips ever faster; the arm gives way a little and carries
def b10_sag(t): return b10_REST + .09 * math.sin(2.3 * t) - .75 * ss((t - 2.75) / .16) * (1 - ss((t - 3.05) / .40))      # creaks, and once it slips a hand's width
def b10_crane(f, end): return [(round(i / 30, 4), (12.5, b10_Y, 0, 0, round(f(i / 30), 3), 0)) for i in range(int(end * 30) + 2)]
def b10_under(f, t0, end): return [(round(t0 + .05 * i + .03, 3), 99, "L", b10_hand(f(t0 + .05 * i))) for i in range(int((end - t0) / .05) + 1)]
# ---- movements
b10_LE = (-.1, 1., -.1)                                                 # left elbow outwards, past the head
b10_look = P(lean=.03, curl=.3, nod=.30, hands=two((.06, .20, .80), (.36, -.12, 1.14)), el=[(-.8, .4, -.3), (-.3, .4, -1.)], feet=A.APART)      # looks forward to his lunch
b10_see = P(lean=-.05, curl=-.1, nod=-.25, hands=two((.08, .22, .84), (.34, -.14, 1.10)), el=[(-.7, .6, -.3), (-.3, .4, -1.)], feet=A.APART)
b10_up = P(lean=-.03, side=-.05, nod=-.20, hands=two((.22, .32, 1.80), (.34, -.14, 1.08)), el=[b10_LE, (-.3, .4, -1.)], feet=A.APART)
b10_got = P(lean=.00, side=-.05, nod=-.10, hands=two((.22, .31, 1.85), (.36, -.13, 1.12)), el=[b10_LE, (-.3, .4, -1.)], feet=A.APART)
b10_first = P(lean=.02, side=-.05, curl=.2, nod=.25, hands=two((.22, .31, 1.85), (.38, -.10, 1.20)), el=[b10_LE, (-.2, .4, -1.)], feet=A.APART)
b10_bite = P(lean=.07, side=-.05, curl=.3, nod=.24, hands=two((.22, .31, 1.85), (.29, -.07, 1.34)), el=[b10_LE, (-.1, .5, -1.)], feet=A.APART)
b10_tear = P(lean=-.05, side=-.05, curl=.0, nod=-.05, hands=two((.22, .31, 1.85), (.38, -.10, 1.27)), el=[b10_LE, (-.1, .5, -1.)], feet=A.APART)
b10_ch0 = P(lean=.0, side=-.05, nod=.10, hands=two((.22, .31, 1.85), (.36, -.13, 1.12)), el=[b10_LE, (-.3, .4, -1.)], feet=A.APART)
b10_ch1 = P(lean=.02, side=-.05, curl=.2, nod=.26, tilt=.05, hands=two((.22, .31, 1.85), (.36, -.13, 1.10)), el=[b10_LE, (-.3, .4, -1.)], feet=A.APART)
b10_own = P(lean=.05, curl=.5, nod=.42, hands=two((.06, .20, .80), (.34, -.10, 1.16)), el=[(-.8, .4, -.3), (-.2, .5, -1.)], feet=A.APART)       # looks at his own glove
b10_kid0 = P(hip=(0, 0, .895), lean=-.03, nod=-.16, hands=two((.06, .20, .82), (.14, -.27, 1.74)), el=[(-.8, .4, -.3), (-.1, 1., -.2)], feet=A.APART)
b10_kid1 = P(hip=(0, 0, .945), lean=-.06, nod=-.24, hands=two((.04, .24, .88), (.10, -.27, 1.90)), el=[(-.8, .4, -.3), (-.1, 1., -.2)], feet=A.APART, toe=(.25, .25))
b10_hide = P(lean=-.02, curl=.2, nod=.06, hands=two((.05, .20, .80), (-.24, -.04, .96)), el=[(-.95, .25, -.3), (-.4, .9, .0)], feet=A.APART)
b10_proud = P(lean=-.07, curl=-.4, nod=-.12, tilt=.06, hands=two((.05, .20, .80), (-.24, -.04, .96)), el=[(-.95, .25, -.3), (-.4, .9, .0)], feet=A.APART)
b10_CLIPS = dict(b10_chew=_shk(b10_ch0, b10_ch1, .42), b10_cheer=_shk(b10_kid0, b10_kid1, .52))
b10_POSES = dict(b10_look=b10_look, b10_see=b10_see, b10_up=b10_up, b10_got=b10_got, b10_first=b10_first, b10_bite=b10_bite, b10_tear=b10_tear, b10_own=b10_own, b10_hide=b10_hide, b10_proud=b10_proud)
b10_PEOPLE = dict(b10_C=dict(trait="Crowd", name="C", col="#d8d0c0", face=False, size=.93))      # only in oneglove: C of the plan looks too much like B and D there
b10_reg = [CAST.update(b10_PEOPLE), A.POSES.update(b10_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b10_CLIPS.items()}), A.CLIPS.update(b10_CLIPS), SMO.BUSY.update({*b10_POSES, *b10_CLIPS})]
b10_SW = ("Y", "R", TR((0, 0, .12)) @ RY(PI / 2))                       # the sandwich looks out of the glove
b10_XY = 1.2                                                        # where he stops, before the last screen
b10_WALK = (-4.1,-.8, 4.55)                                            # from x, sets off at second, needs so long
b10_pass = lambda x: round(b10_WALK[1] + (x - b10_WALK[0]) / (b10_XY - b10_WALK[0]) * b10_WALK[2], 2)      # when he passes this place
SHOTS = [
    sh(word("s23", None, -.1), "crane", "city", push((-.9, -5.3, .55), (2.7, .3, 3.0), 24, "low beside a boy with lunch in his hand, the heaviest thing in the city comes down on us", to=((1.35, -3.9, .80), (.62, .3, 1.32), 50), t=(.34, .86)),
       dict(Y=[st("b10_look", 0, 0, 0), (.45, "b10_see", 0, 0, 0, .4), (1.30, "b10_up", 0, 0, 0, .45), (b10_T, "b10_got", 0, 0, 0, .3)], A=[st("stand", 3.6, 2.0, 180), (-.3, "stand", -8, 2.2, 180, 2.7)], B=[st("stand", -.5, -1.3, 180), (-.3, "stand", -9, -1.5, 180, 2.3)]),
       lay=dict(crane=b10_crane(b10_drop, 2.9)), cling=dict(Y=b10_under(b10_drop, b10_T, 2.85)), hold=dict(sandwich=[(0, b10_SW)]), size=dict(sandwich=1.35), focus="Y", fstop=8.0,
       eyes=dict(Y=[(0, (.6, -.1, 1.1)), (.5, (6, .7, 8)), (1.5, (3, .7, 4)), (2.45, (.8, -.1, 1.2))]), hit=[b10_T], hitk=1.6,
       fx=[dict(k="dust", t=b10_T + .02, at=(0, 0, 0), n=18, size=1.7), dict(k="dust", t=b10_T + .08, at=(.2, .3, 0), n=10, size=2.4), dict(k="shards", t=b10_T, at=(.1, .5, 2.2), n=9, col="#c98a28", v=(-.3, -.5, 1.2), size=.8), dict(k="sparks", t=b10_T, at=(.22, .31, 2.02), n=16, size=.7)]),
    sh(word("s23", "The", -.1), "sandwich", "city", push((1.15, -2.75, 1.42), (.18, 0, 1.56), 48, "the joke is how calm he is", by=.10),
       dict(Y=[st("b10_got", 0, 0, 0), (.25, "b10_first", 0, 0, 0, .45), (1.05, "b10_bite", 0, 0, 0, .40), (1.62, "b10_tear", 0, 0, 0, .28), (2.0, "b10_chew", 0, 0, 0, .35)]),
       lay=dict(crane=b10_crane(b10_sag, 4.7)), cling=dict(Y=b10_under(b10_sag, -.1, 4.65)), hold=dict(sandwich=[(0, b10_SW)]), size=dict(sandwich=[(0, 1.35), (1.55, 1.35), (1.62, 1.0)]), focus="Y", fstop=5.6,
       eyes=dict(Y=[(0, (.8, -.1, 1.2)), (1.9, (4, -1.5, 1.5)), (2.95, (1.0, .7, 3.0))]),
       fx=[dict(k="shards", t=1.62, at=(.36, -.08, 1.52), n=7, col="#d8a860", v=(.3, -.2, .6), size=.35), dict(k="dust", t=2.80, at=(.1, .5, 2.0), n=6, size=.5)]),
    sh(word("s24", None, -.1), "screens", "shopwin", track("Y", "he passes himself on every screen and does not look", off=(.75, -3.3, .06), h=1.08, lens=36),
       dict(Y=[st("stand", b10_WALK[0], 0, 0), (b10_WALK[1], "stand", b10_XY, 0, 0, b10_WALK[2])]), soft=3.4, eyes=dict(Y=[(0, (9, 0, 1.4))]),
       fx=[snow(110), breath("Y", 1.3), *[dict(k="halo", at=(x, 1.42, z), t=max(.01, b10_pass(x) - .25 + .07 * j), dur=.22, dz=0, r=.62, a=.42, col="#a8dcff") for x in (-2.25, -.95, .35) for j, z in enumerate((.95, 1.79, 2.63))]]),
    sh(word("s24", "Nobody", -.1), "oneglove", "shopwin", hold((2.05, -3.3, 1.12), (2.0, 0, 1.0), 50, "they copy the glove, not one of them asks"),
       dict(Y=[st("stand", b10_XY, 0, 8), (.35, "b10_own", b10_XY, 0, 8, .45), (1.25, "b10_hide", b10_XY, 0, 8, .5)],
            B=[st("b10_cheer", 2.02, -.10, 160), (1.95, "b10_hide", 2.02, -.10, 160, .4), (2.7, "b10_proud", 2.02, -.10, 160, .4)], b10_C=[st("b10_cheer@1.1+.2", 2.50, .15, 165), (2.2, "b10_hide", 2.50, .15, 165, .4), (2.95, "b10_proud", 2.50, .15, 165, .4)], D=[st("b10_cheer@.9+.33", 2.95, -.12, 160), (2.45, "b10_hide", 2.95, -.12, 160, .4)]),
       scale=dict(B=.64, b10_C=.68, D=.66), glove=dict(B=1, D=1), hold=dict(glove=[(0, ("b10_C", "R"))]), size=dict(glove=.92), soft=2.2, eyes=dict(Y=[(0, (2.4, 0, .9)), (.4, (1.75, 0, 1.0)), (1.2, (2.4, 0, .9))], B=[(0, "Y")], b10_C=[(0, "Y")], D=[(0, "Y")]), focus="Y", fstop=5.6,
       fx=[snow(110), breath("Y", 1.5), breath("B", 1.2, size=.6)]),
]
