"""Part r1g: the scenes oh, phonelit, sofa, padoffer, play. Everything in ../shots.py can be used here as it is. New names begin with r1g_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def r1g_dive(p0, a0, l0, p1, a1, l1, why, t=(0., 1.), ease=(.5, .35), hand=.2):
    """a fall into something small: the picture grows by the same share every moment, so it does not shoot forward at the end"""
    P0, A0, P1, A1 = Vector(p0), Vector(a0), Vector(p1), Vector(a1); d0, d1 = (P0 - A0).length, (P1 - A1).length
    def f(c, tr): e = glide((tr / c["dur"] - t[0]) / (t[1] - t[0]), *ease); u = (1 - (d1 / d0) ** e) / (1 - d1 / d0); return P0.lerp(P1, u), A0.lerp(A1, u), l0 * (l1 / l0) ** e, 0.
    return dict(move="push", why=why, fn=f, hand=hand)
r1g_SCREEN = (1.153, .783, 1.141)
POSES = dict(
    # the shadow helps a little: it leans in and holds the controller nearer to him
    r1g_nudge=P_(hip=(.07, 0, .83), lean=.37, curl=.6, nod=-.08, tilt=.06, hands=two((.02, .22, .82), (.56, -.12, 1.08)), feet=A.STEP))
r1g_up, r1g_up2 = P_(**_SEAT, lean=.02, side=-.05, nod=-.08, hands=two((.28, .14, .74), (.18, -.44, 1.50))), P_(**_SEAT, lean=.05, side=.05, nod=-.04, hands=two((.28, .14, .74), (.14, -.28, 1.62)))
r1g_come, r1g_come2 = P_(**_SEAT, lean=.10, side=-.06, nod=-.04, hands=two((.28, .14, .74), (.44, -.34, 1.14))), P_(**_SEAT, lean=.02, side=-.02, nod=-.10, hands=two((.28, .14, .74), (.22, -.28, 1.36)))
# loops: one key instead of many (every further key of a person makes the engine three times slower)
r1g_clips = A.CLIPS.update(r1g_wave=A.swing_(r1g_up, r1g_up2, .80), r1g_beckon=A.swing_(r1g_come, r1g_come2, .95), r1g_play=A.swing_(P_(**_SEAT, lean=.18, curl=.6, side=.09, tilt=.10, nod=.06, hands=two((.36, .12, .86), (.34, -.02, .78))), P_(**_SEAT, lean=.10, curl=.4, side=-.09, tilt=-.10, nod=.0, hands=two((.34, .02, .78), (.36, -.12, .86))), 1.7))
SHOTS = [
    sh(sec(177), "oh", "busstop", push((3.35, 2.05, 1.72), (5.0, 1.95, 1.66), 40, "the child remembers him, that is the whole joke", by=.10),
       dict(Y=[(-1, "b11_munch", 5.75, 1.45, 180), (.25, "b11_chew", 5.75, 1.45, 180, .35), (.75, "b11_munch", 5.75, 1.45, 180, .30), (1.55, "b11_see", 5.75, 1.45, 180, .30), (2.45, "b11_mine", 5.75, 1.45, 180, .45)]), look="busmorn", z=dict(Y=.48), noblob=1,
       eyes=dict(Y=[(0, (3.4, 1.0, 1.9)), (1.45, (4.6, 2.4, 1.6)), (2.45, (5.42, 1.79, 1.70)), (3.05, (4.6, 2.4, 1.6)), (3.45, (5.42, 1.79, 1.70))]), hold=b11_TOASTF, size=dict(toast=1.35), go=dict(bus=[(0, 8.2, 2.1, 0)]), kid=[(0, 0), (.95, 0), (1.25, 1)], focus=(5.0, 2.0, 1.6), fstop=8., later="he has got on, now he stands inside the bus"),
    sh(word("s19", None, -.2), "phonelit", "room", r1g_dive((2.55, -.42, 1.62), (1.42, .72, 1.12), 42, (1.153 + .326, .783 - .223, 1.141 + .143), r1g_SCREEN, 65, "we fall into the little light until it is a warm room", t=(.22, 1.)),
       dict(Y=[(-1, "b12_dark", *BESIDE), (.20, "b12_read", *BESIDE, .32)]), look=("roomblue", "roomgold", .6, 1.7), hold=dict(sphone=[(0, ("Y", "both", b12_PH))]), size=dict(sphone=1.35), phone=[(0, "dark"), (.18, "call")], num=dict(t="20", at=(1.40, 1.36, .505), size=.20, turn=-15), without=("alarm",), focus=[(0, "Y"), (.3, "Y"), (.8, r1g_SCREEN)], fstop=8., blur=.3),
    sh(word("s19", "Three", -.2), "sofa", "den", hold((.54, -3.65, 1.38), (.45, 1.6, 1.02), 60, "the warm room opens, and exactly one seat is free"),
       dict(F1=[(-1, "r1g_wave", *b12_F1), (1.6, "sit", *b12_F1, .5), (2.45, "r1g_beckon", *b12_F1, .45), (4.6, "r1g_wave", *b12_F1, .4), (5.4, "sit", *b12_F1, .5)],
            F2=[(-1, "b2_playl", *b12_F2), (.95, "b12_hey", *b12_F2, .32), (1.35, "b12_hey2", *b12_F2, .24), (1.70, "b12_hey", *b12_F2, .24), (2.2, "b2_playr", *b12_F2, .45), (3.8, "b2_playl", *b12_F2, .5), (5.4, "b2_playr", *b12_F2, .5)],
            F3=[(-1, "sit", *b12_F3), (.55, "b12_up", *b12_F3, .36), (1.1, "b12_up2", *b12_F3, .3), (2.1, "b12_pat0", *b12_F3, .45), (2.6, "b12_pat1", *b12_F3, .14), (2.82, "b12_pat0", *b12_F3, .18), (3.08, "b12_pat1", *b12_F3, .14), (4.2, "sit", *b12_F3, .55)],
            Y=[(-1, "stand", 2.2, 2.50, -100), (.9, "b12_shy", 2.2, 2.50, -100, .45), (2.3, "stand", 2.2, 2.50, -100, .5), (3.1, "stand", 2.10, 1.15, -105, 1.25), (4.4, "stand", 1.42, -.05, 170, 1.45)]),
       z=FZ, hold=dict(pad2=[(0, ("F2", "both")), (.97, ("F2", "hangR"), .12), (2.45, ("F2", "both"), .15)]), eyes=dict(F1=[(0, "Y"), (1.7, b12_TV), (2.4, "Y")], F2=[(0, b12_TV), (.7, "Y"), (2.3, b12_TV)], F3=[(0, b12_TV), (.45, "Y"), (2.4, b12_SEAT), (2.9, "Y")], Y=[(0, "F1"), (1.1, "F3"), (2.7, b12_SEAT), (3.6, "F3"), (5.2, b12_SEAT)])),
    sh(word("s20", None, -.2), "padoffer", "den", push((-.02, -3.05, 1.30), (.16, 0, 1.24), 60, "it speaks quietly, so we have to come close", by=.12),
       dict(S=[(-1, "b12_s0", *b12_SH), (.15, "b12_s1", *b12_SH, .9), (1.7, "b12_s2", *b12_SH, .9), (2.70, "r1g_nudge", *b12_SH, .45), (3.40, "b12_s2", *b12_SH, .45), (4.55, "b12_s3", *b12_SH, .9)],
            Y=[(-1, "stand", *b12_AT), (2.3, "b12_almost", *b12_AT, .5), (3.75, "b12_take", *b12_AT, .5), (4.65, "b12_got", *b12_AT, .6)],
            F1=[(-1, "r1g_play@1+.70", *b12_F1)], F2=[(-1, "r1g_play@.9+1.3", *b12_F2)], F3=[(-1, "r1g_play@1.1+.2", *b12_F3)]),
       z=FZ, scale=dict(S=1.06), smile=dict(S=[(0, .3), (1.8, .8), (4.4, .8), (5., 1.)]), size=dict(pad=1.4), hold=dict(pad=[(0, ("S", "hangR", b12_PADM)), (4.35, ("Y", "hangR", b12_PADY), .25)], **PADS),
       eyes=dict(S=[(0, "Y")], Y=[(0, "S"), (.75, (.15, -.15, 1.0)), (2.9, "F3"), (3.6, (.15, -.15, 1.0))], F1=[(0, b12_TV)], F2=[(0, b12_TV)], F3=[(0, b12_TV)])),
    sh(word("s21", None, -.1), "play", "den", push((-1.05, -2.4, 1.42), (-.34, 1.7, .98), 55, "from the side of the television we see four friends and no clock", by=.08),
       dict(Y=b12_lean(SOFA, .06), F1=b12_lean(b12_F1, 0.), F2=b12_lean(b12_F2, .14), F3=b12_lean(b12_F3, .10)), z=FZ, size=dict(pad=1.2), hold=dict(pad=[(0, ("Y", "both"))], **PADS), eyes={n: [(0, b12_TV)] for n in ("Y", "F1", "F2", "F3")}, later="he has sat down, the game is running"),
]
