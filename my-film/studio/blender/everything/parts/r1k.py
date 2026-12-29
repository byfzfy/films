"""Part r1k: the scenes count, polish, ninenine, blue, passlamp. Everything in ../shots.py can be used here as it is. New names begin with r1k_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # he scrolls with his right thumb while it polishes; the phone stays in the left hand
    r1k_tap0=P_(**_SEAT, lean=.16, curl=.8, nod=.30, hands=two((.44, .10, .92), (.30, -.10, .98))), r1k_tap1=P_(**_SEAT, lean=.22, curl=1.0, nod=.38, side=.03, hands=two((.44, .10, .90), (.37, .02, .96))))
r1k_A = word("s28", None, -.2) - word("s27", "Then", -.1)          # length of "again"
r1k_Y = -.26 + 2.80 * (r1k_A - 3.814) - 2.20                      # he goes on where "again" leaves him (2.20 = where he was before in the first picture)
r1k_R = 12.96 - 4.297 * (6.80 - r1k_A)                            # and so does she
r1k_B = b19_X0 - 3.3 * (word("s33", "The", -.1) - sec(286.6))     # "blue" ends where "passlamp" begins
SHOTS = [
    sh(word("s28", None, -.2), "count", "hill", dict(move="orbit", why="we begin with his face and end behind his shoulder: the number is big, she is a dot", fn=b17_round, hand=.25),
       dict(Y=[(-.9, "b16_sunk", 1.0 + r1k_Y, .25, 0), (-.9, "b17_slow", 2.86 + r1k_Y, .25, 0, 1.4), (.5, "e_phonewalk", 5.86 + r1k_Y, .25, 0, 2.3), (2.85, "b17_tally1", 5.86 + r1k_Y, .25, 0, .45), (3.9, "b17_tally2", 5.86 + r1k_Y, .25, 0, .55)], R=go(6., r1k_R, 4.3, -.40, "b8_proud")),
       blur=.3, look="hillclear", gait=dict(R="run"), feet=WORN, hold=dict(sphone=[(0, ("Y", "hangL", PHL)), (2.6, ("Y", "hangL", TR((-.02, 0, .10)) @ RZ(.22) @ RY(.12)), .6)]), size=dict(sphone=[(0, 1.3), (2.0, 1.3), (3.4, 2.1)]), phone=[(0, "71")], fstop=11., fx=[breath(every=1.0)]),
    sh(word("s31", None, -.2), "polish", "room", dict(move="orbit", why="we walk round the shadow and see how gently it does this", fn=b18_walk, hand=.2),
       dict(S=[(-1, "b18_rubup", *b18_S), (.05, "b18_rubside", *b18_S, .80), (.95, "b18_rubdown", *b18_S, .85), (1.95, "b18_rubup", *b18_S, .95), (3.05, "b18_adore", *b18_S, .60), (4.35, "b18_dab", *b18_S, .60)],
            Y=[(-1, "e_phoneL", *BESIDE), (.05, "r1k_tap0", *BESIDE, .32), (.42, "r1k_tap1", *BESIDE, .22), (.74, "r1k_tap0", *BESIDE, .24), (1.10, "r1k_tap1", *BESIDE, .24), (1.6, "b4_phonesink", *BESIDE, .8), (3.2, "e_phoneL", *BESIDE, .8)]),
       look="roomgold", without=("bin",), scale=dict(S=1.30), hold=dict(rag=[(0, ("S", "R"))], **INL), phone=[(0, "99")], num=dict(t="99", at=(-1.15, .92, 0), size=1.55, turn=0, lum=1.35), gold=.6, smile=dict(S=[(0, .2), (1.3, .2), (3.2, .9)]), eyes=dict(S=[(0, (-1.6, .8, 1.3)), (2.9, None)]), vio=dict(S=1.6)),
    sh(word("s32", None, -.2), "ninenine", "room", push((.05, -3.75, .62), (-.15, .70, 1.12), 38, "from the floor the number comes over him, he is only what it shines on", to=((.45, -2.95, .60), (.22, .70, 1.06), 38), t=(.05, .85)),
       dict(Y=[(-1, "b19_low", *BESIDE), (.85, "b19_dazzle", *BESIDE, .30), (1.75, "b19_squint", *BESIDE, .40), (2.75, "b19_bask", *BESIDE, .80)], S=[(-1, "b19_set", -2.41, .62, 6), (.20, "b19_push", -2.20, .62, 6, .55), (.85, "b19_set", -2.10, .62, 6, .45), (1.42, "b19_push", -1.93, .62, 6, .60), (2.30, "b19_show", -1.84, .62, 6, .70)]),
       look="roomgold", soft=1.5, without=("bin",), scale=dict(S=1.33), hold=INL, phone=[(0, "99")], num=dict(t="99", at=[(0, (-1.15, .92, 0)), (.20, (-1.15, .92, 0)), (.75, (-.75, .92, 0)), (1.42, (-.75, .92, 0)), (2.02, (-.33, .92, 0))], size=[(0, 1.55), (.20, 1.55), (.75, 1.70), (1.42, 1.70), (2.02, 1.92)], turn=20, lum=[(0, 1.25), (2.1, 1.6)], light=1.3),
       gold=[(0, .6), (2.1, 1.)], vio=dict(S=2.4), smile=dict(S=[(0, .7), (2.4, .7), (3.1, 1.)]), eyes=dict(S=[(0, "Y")], Y=[(.75, (-.4, .5, 1.3))]), shine=dict(Y=[(0, .1), (.75, .25), (1.42, .25), (2.1, .55)]), fx=[MOTES], fstop=5.6),
    sh(sec(286.6), "blue", "hill", ride("Y", (.6, -3.9, .75), (.15, 0, 1.10), 34, "one long run without a cut in his strength", to=((1.9, -3.7, .95), (.65, 0, 1.18))), dict(Y=go(5., r1k_B, 3.3, 0, "e_runphone")), gait=dict(Y="run"), soft=1.3, feet=WORN, hold=INL, phone=[(0, "99")], shine=dict(Y=.6), fx=[breath(every=.6)], blur=.3),
    sh(word("s33", "The", -.1), "passlamp", "hill", ride("Y", (3.1, -1.15, 1.95), (-.30, .12, 1.02), 34, "we run in front of him: the lamp goes past behind him and he does not look"), dict(Y=go(6., b19_X0, b19_V, 0, "e_runphone")), gait=dict(Y="run"), soft=1.3, feet=WORN, hold=INL, phone=[(0, "99")], shine=dict(Y=.6), eyes=dict(Y=[(2.1 + .2 * i, b19_HAND(2.2 + .2 * i)) for i in range(16)]), fx=[breath(every=.6)], blur=.3),
]
