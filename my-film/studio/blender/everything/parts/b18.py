"""Part b18: the scenes checkd, checkn, window, ring84, polish. Everything in ../shots.py can be used here as it is. New names begin with b18_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b18_L = {**_LIE, "wide": 1.15, "brow": .6}
POSES = dict(
    # dinner: the phone in the left hand, the fork stops halfway and is forgotten
    b18_bite=Q("sit", lean=.14, curl=.6, nod=.22, brow=.3, hands=two((.36, .10, .98), (.40, -.18, 1.02))),
    b18_forget=Q("sit", lean=.20, curl=1.0, nod=.50, brow=.7, wide=1.2, hands=two((.37, .08, .97), (.42, -.22, .92))),
    # three o'clock: the phone over the face, the arm gets heavy, the phone falls on the nose
    b18_night=P_(**b18_L, yaw=.05, nod=.34, hands=two((-.54, .06, .68), (-.02, -.19, .14))),
    b18_nightlow=P_(**{**b18_L, "wide": .35, "brow": .2}, yaw=.10, nod=.28, hands=two((-.56, .08, .60), (-.02, -.19, .14))),
    b18_wide=P_(**{**b18_L, "wide": 1.35, "brow": 1.2}, yaw=.0, nod=.38, hands=two((-.53, .05, .70), (-.02, -.19, .14))),
    b18_bonk=P_(**{**b18_L, "wide": .3, "brow": 1.3}, yaw=-.06, nod=.16, hands=two((-.42, .30, .60), (-.16, -.30, .36))),
    b18_fetch=P_(**{**b18_L, "wide": .7, "brow": 1.}, yaw=.0, nod=.20, hands=two((-.62, .12, .50), (-.04, -.20, .16))),
    # the friends: one looks at the free seat, one wins
    b18_win=P_(**_SEAT, lean=-.10, curl=-.3, nod=-.12, brow=.5, hands=two((.30, .13, .82), (.08, -.24, 1.62))),
    b18_nudge=P_(**_SEAT, lean=.10, curl=.4, side=.10, nod=.10, hands=two((.24, .44, .72), (.34, -.08, .82))),
    # his phone rings: he sees the friends, he sees the number
    b18_see=P_(**_BED, lean=.10, curl=.5, tw=-.12, yaw=-.30, nod=.18, brow=.8, wide=1.2, hands=two((.24, .15, .72), (.26, -.17, .73))),
    b18_over=P_(**_BED, lean=.30, curl=.5, tw=-.36, yaw=-.10, nod=.16, brow=.9, wide=1.1, hands=two((.24, .15, .72), (.52, -.44, .98))),
    b18_doubt=P_(**_BED, lean=.26, curl=.6, tw=-.32, yaw=-.22, nod=.12, tilt=.10, brow=1.1, wide=1.1, hands=two((.24, .15, .72), (.48, -.42, 1.02))),
    b18_mute=P_(**_BED, lean=.42, curl=.5, tw=-.40, yaw=-.02, nod=.16, brow=.4, wide=.7, hands=two((.24, .15, .72), (.58, -.48, .82))),
    b18_glad=P_(**_BED, lean=.14, curl=.5, tw=-.12, yaw=-.26, nod=.14, tilt=-.08, brow=.1, wide=.8, hands=two((.26, .13, .73), (.28, -.13, .75))),
    # the shadow and its cloth: small loving circles on the gold
    b18_rubup=P_(hip=(.0, .02, .90), lean=.14, curl=.4, nod=.10, tilt=.10, hands=two((.04, .24, .84), (.54, -.02, 1.16)), feet=A.STEP),
    b18_rubdown=P_(hip=(-.04, -.01, .84), lean=.26, curl=.6, nod=.16, tilt=.04, hands=two((.06, .25, .80), (.55, -.10, .94)), feet=A.STEP),
    b18_rubside=P_(hip=(-.02, .02, .87), lean=.20, curl=.5, nod=.12, tilt=-.06, hands=two((.05, .24, .82), (.55, .08, 1.06)), feet=A.STEP),
    b18_adore=P_(hip=(-.05, 0, .90), lean=.04, curl=.2, nod=.10, yaw=-.80, tilt=.20, hands=two((.14, .14, .98), (.30, -.10, 1.02)), feet=A.STEP),
    b18_dab=P_(hip=(-.01, .02, .88), lean=.20, curl=.4, nod=.14, yaw=-.60, tilt=.18, hands=two((.12, .16, .94), (.55, .02, 1.12)), feet=A.STEP))
b18_UP = TR((-.10, 0, .02)) @ RX(-.55) @ RY(-1.30)                   # the glass looks down at the face of somebody who lies
b18_NOSE = TR((.205, .0, -.06)) @ RY(.06)               # the phone lies on his face
b18_S = (-2.45, .48, 25)
def b18_ring(t0, t1, x=1.20, y=1.20, z=.60, d=50):
    """the phone hums on the wood in bursts: small steps to and fro"""
    K, i, t = [(0, (x, y, z, d))], 0, t0
    while t < t1:
        on = (t - t0) % 1.0 < .62; s = (-1) ** i if on else 0; K.append((round(t, 3), (x + .007 * s, y, z + (.006 if s > 0 else 0), d + 5 * s), .05)); i += 1; t += .07
    return K + [(round(t1, 3), (x, y, z, d), .05)]
def b18_walk(c, t):
    """from behind the shadow, in front of the number, to the smile over the gold"""
    e = ss(t / 3.9); a = math.radians(mix(-46, 50, e)); r = mix(3.5, 2.5, e); o = Vector((-1.62, .62, 1.22)).lerp(Vector((-2.12, .55, 1.74)), e)
    return o + Vector((math.sin(a) * r, -math.cos(a) * r, .10)), o, 36, 0.
SHOTS = [
    sh(word("s29", "dinner", -.5), "checkd", "kitchen", hold((1.05, -1.35, 1.28), (-.02, .52, 1.10), 54, "the same bowed head at dinner"),
       dict(Y=[(-1, "b18_bite", *CHAIR), (.12, "b18_forget", *CHAIR, .45)]), look="roomblue", size=dict(chisel=1., sphone=1.2),
       hold=dict(salad=[(0, (.30, .50, .762))], chisel=[(0, ("Y", "hangR", TR((.02, 0, .02)) @ RY(-.45)))], **INL), phone=[(0, "76")], blueface=1, focus="Y", fstop=4.),
    sh(word("s29", "three", -.2), "checkn", "room", push((1.05, .92, 1.16), (2.26, 1.78, .86), 42, "the same bowed head in the middle of the night", by=.14),
       dict(Y=[(-1, "b18_night", *LIE), (.30, "b18_nightlow", *LIE, 2.4), (3.15, "b18_wide", *LIE, .16), (3.6, "b18_nightlow", *LIE, .55), (4.22, "b18_bonk", *LIE, .14), (4.95, "b18_night", *LIE, .60)]),
       look="roomblue", z=dict(Y=.44), noblob=1, noant=1, quilt=1, size=dict(sphone=1.2), hold=dict(sphone=[(0, ("Y", "hangL", b18_UP)), (4.12, ("Y", "head", b18_NOSE), .12), (5.10, ("Y", "hangL", b18_UP), .16)]), phone=[(0, "79")], blueface=1, focus="Y", fstop=4.),
    sh(word("s30", None, -.2), "window", "den", travel([(0, (-1.25, -4.7, 1.45), (-.55, 1.5, 1.05), 42), (1, (.66, -4.3, 1.40), (.02, 1.5, .98), 46)], "we slide along the glass like somebody who does not go in"),
       dict(F1=[(-1, "b2_playl", *F_["F1"][0][2:]), (.45, "b2_playr", *F_["F1"][0][2:], .35), (.95, "b18_nudge", *F_["F1"][0][2:], .40), (1.6, "b2_playl", *F_["F1"][0][2:], .40)], F2=FP["F2"], F3=[(-1, "b2_playr", *F_["F3"][0][2:]), (.35, "b2_playl", *F_["F3"][0][2:], .35), (1.0, "b18_win", *F_["F3"][0][2:], .28), (1.75, "b2_playr", *F_["F3"][0][2:], .40)]),
       show=("winframe",), z=FZ, hold=dict(**PADS, pad4=[(0, (0, 1.50, .53, -70))]), eyes=dict(F1=[(.8, (0, 1.4, .7)), (1.7, None)]), fx=[dict(k="storm", n=160, at=(0, -3.8, 0), box=(4, .5, 4.5))], focus=(0, 1.7, 1.), fstop=4.),
    sh(sec(273.7), "ring84", "room", push((.10, -.55, 1.22), (1.48, 1.05, .98), 38, "the friends are only a small light beside the big one", to=((.36, -.15, 1.12), (1.44, 1.10, .94), 41)),
       dict(Y=[(-1, "b18_see", *BESIDE), (.45, "b18_over", *BESIDE, .50), (1.15, "b18_doubt", *BESIDE, .45), (1.80, "b18_mute", *BESIDE, .22), (2.30, "b18_glad", *BESIDE, .65)]),
       look="roomgold", without=("alarm",), hold=dict(sphone=b18_ring(.05, 1.92)), phone=[(0, "call"), (1.98, "dark")], num=dict(t="84", at=(1.36, 1.46, .505), size=.46, turn=-12, lum=1.4),
       eyes=dict(Y=[(0, (1.20, 1.20, .65)), (1.15, (1.36, 1.46, .75)), (1.65, (1.20, 1.20, .65)), (2.35, (1.36, 1.46, .75))]), smile=dict(Y=[(2.3, 0), (3.0, .4)]), focus=(1.3, 1.2, .7), fstop=4.),
    sh(word("s31", None, -.2), "polish", "room", dict(move="orbit", why="we walk round the shadow and see how gently it does this", fn=b18_walk, hand=.2),
       dict(S=[(-1, "b18_rubup", *b18_S), (.05, "b18_rubside", *b18_S, .80), (.95, "b18_rubdown", *b18_S, .85), (1.95, "b18_rubup", *b18_S, .95), (3.05, "b18_adore", *b18_S, .60), (4.35, "b18_dab", *b18_S, .60)],
            Y=[(-1, "e_phoneL", *BESIDE), (1.6, "b4_phonesink", *BESIDE, .8), (3.2, "e_phoneL", *BESIDE, .8)]),
       look="roomgold", without=("bin",), scale=dict(S=1.30), hold=dict(rag=[(0, ("S", "R"))], **INL), phone=[(0, "99")], num=dict(t="99", at=(-1.15, .92, 0), size=1.55, turn=0, lum=1.35), gold=.6, smile=dict(S=[(0, .2), (1.3, .2), (3.2, .9)]), eyes=dict(S=[(0, (-1.6, .8, 1.3)), (2.9, None)]), vio=dict(S=1.6)),
]
