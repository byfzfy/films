"""Part b14: the scenes porch, column, list, longer, name, fine. Everything in ../shots.py can be used here as it is. New names begin with b14_ . See studio/tools/parts.py.
The idea of these scenes: his thumb lies on the last line of the page the whole time (list, longer). In "name" it slides away, and there is her name."""
from storykit import P, PO, sym
from cinema import *
# ---- the open notebook: C = its middle, R = how it is turned, a point of the page = (up on the page, to the left, out of the paper)
def b14_R(a, rx=0.): return RY(a) @ RX(rx)
def b14_on(C, R, q): return Vector(C) + R.to_3x3() @ Vector(q)
def b14_grip(C, R, l=(-.04, .30, .01), r=(-.187, -.07, .01), dl=(.8, .3, -.3), dr=(.6, .5, -.3)): return [tuple(b14_on(C, R, q) - Vector(d).normalized() * .045) for q, d in ((l, dl), (r, dr))]
def b14_M(H, C, R): return TR(Vector(C) - (Vector(H[0]) + Vector(H[1])) / 2 - Vector((.025, 0, -.01))) @ R
def b14_ML(H, C, R, d=(.8, .3, -.3)): return TR(Vector(C) - Vector(H[0]) - Vector(d).normalized() * .035) @ R
def b14_move(H, x, y, z): return [(a + x, b + y, c + z) for a, b, c in H]
def b14_P(**k): return P(**{"hip": (0, 0, .885), "feet": [(.02, .15, 0), (-.02, -.15, 0)], **k})
# ---- handing over: the page already looks at him, she holds its upper edge
b14_RJ = RZ(PI) @ b14_R(-.35, .32); b14_CJ = (.758, 0, 1.263); b14_HJ = b14_grip(b14_CJ, b14_RJ, (.17, -.20, 0), (.17, .20, 0), (1, 0, 0), (1, 0, 0))
b14_RT = b14_R(-.35, .32); b14_CT = (.51, 0, 1.02); b14_HT = b14_grip(b14_CT, b14_RT, (-.08, .30, 0), (-.08, -.30, 0), dr=(.8, -.3, -.3))
# ---- reading: left hand at the edge, right thumb on the last line
b14_RR = b14_R(-.75, .20); b14_CR = (.50, 0, 1.13); b14_HR = b14_grip(b14_CR, b14_RR)
b14_RL = b14_R(-.65, -.18); b14_CL = (.49, .03, 1.18); b14_HL = b14_grip(b14_CL, b14_RL, r=(-.190, -.075, .0))
b14_RF = b14_R(-.75, .35); b14_CF = (.50, 0, 1.13); b14_HF = b14_grip(b14_CF, b14_RF)
b14_HF1, b14_HF2, b14_HF3 = [b14_grip(b14_CF, b14_RF, r=q) for q in ((-.05, .0, .27), (-.03, -.29, .02), (-.03, .20, .05))]      # page upright, right edge, left side
# ---- the page seen from above
b14_ATP = (-.84, -.10, 0); b14_ZP = -.10                                 # he stands a little lower here, so the arm comes along the page and not from above
b14_RP = RY(math.radians(-5)); b14_CP = (.67, .10, 1.32); b14_DP = dict(dl=(.8, .5, 0), dr=(.7, .7, 0)); b14_HP = b14_grip(b14_CP, b14_RP, (-.10, .30, .03), (-.171, -.085, .11), **b14_DP); b14_HO = b14_grip(b14_CP, b14_RP, (-.10, .30, .03), (-.155, -.36, .11), **b14_DP); b14_ELP = [(-.2, 1, -.1), (-.2, 1, -.1)]; b14_PAGE = (-.17, 0, 1.22, 0, -5, 0)
# ---- giving back
b14_RG0 = b14_R(-.6, .2); b14_CG0 = (.48, .04, 1.12); b14_HG0 = b14_grip(b14_CG0, b14_RG0, (-.15, .29, 0), (-.05, -.29, 0), dr=(.8, -.3, -.3))
b14_RG1 = RZ(PI) @ b14_R(-.6); b14_CG1 = (.66, 0, .94); b14_HG1 = b14_grip(b14_CG1, b14_RG1, (.15, -.29, 0), (.15, .29, 0))
b14_RG2 = b14_R(-.6); b14_CG2 = (.60, 0, 1.179); b14_HG2 = b14_grip(b14_CG2, b14_RG2, (-.05, .30, 0), (-.05, -.30, 0), dr=(.8, -.3, -.3))
POSES = dict(
    b14_hid=b14_P(lean=.02, curl=.3, nod=.10, hands=[(.06, .19, .80), (.17, .02, 1.24)]),
    b14_take=b14_P(lean=.24, curl=.3, nod=.26, hands=b14_HT),
    b14_read=b14_P(lean=.06, curl=.5, nod=.40, hands=b14_HR),
    b14_light=b14_P(lean=.08, curl=.5, nod=.42, tw=.10, hands=b14_HL),
    b14_close=b14_P(lean=.16, curl=.8, nod=.50, tw=.10, hands=b14_move(b14_HL, -.02, 0, .02)),
    b14_up=b14_P(lean=.08, curl=.5, nod=.36, hands=b14_HF1),
    b14_right=b14_P(lean=.08, curl=.5, nod=.42, hands=b14_HF2),
    b14_left=b14_P(lean=.10, curl=.5, nod=.40, hands=b14_HF3),
    b14_deep=b14_P(lean=.12, curl=.8, nod=.54, hands=b14_HF),
    b14_lookher=b14_P(lean=.02, curl=.2, nod=-.02, hands=b14_HF),
    b14_page=b14_P(lean=.20, curl=.4, nod=.34, hands=b14_HP, el=b14_ELP),
    b14_pageoff=b14_P(lean=.20, curl=.4, nod=.34, hands=b14_HO, el=b14_ELP),
    b14_offer0=b14_P(lean=.04, curl=.2, nod=.02, hands=b14_move(b14_HJ, -.17, 0, -.05)),
    b14_offer=b14_P(lean=.16, curl=.2, nod=.06, hands=b14_HJ),
    b14_wait=b14_P(lean=.04, curl=.5, nod=-.06, hands=[(.21, .045, 1.00), (.22, -.045, .97)]),
    b14_waitdown=b14_P(lean=.08, curl=.7, nod=.30, hands=[(.21, .045, 1.02), (.22, -.045, .99)]),
    b14_back0=b14_P(lean=.06, curl=.4, nod=.34, hands=b14_HG0),
    b14_back1=b14_P(lean=.0, curl=.1, nod=-.02, hands=[b14_HG0[0], (.12, -.22, .86)]),
    b14_shrug=b14_P(lean=-.05, curl=.1, nod=.04, tilt=.20, hands=[tuple(a + b for a, b in zip(b14_HG0[0], (-.03, .02, .05))), (.12, -.50, 1.26)]),
    b14_give=b14_P(lean=.28, curl=.2, nod=.02, hands=[b14_HG1[0], (.06, -.20, .84)]),
    b14_jtake=b14_P(lean=.16, curl=.3, nod=.20, hands=b14_HG2),
    b14_nod=b14_P(lean=.08, curl=.2, nod=.34, hands=[(.08, .20, .84), (.06, -.20, .82)]))
BUSY = {"b14_hid", "b14_take", "b14_read", "b14_light", "b14_close", "b14_up", "b14_right", "b14_left", "b14_deep", "b14_lookher", "b14_page", "b14_pageoff", "b14_offer0", "b14_offer", "b14_wait", "b14_waitdown", "b14_back0", "b14_back1", "b14_shrug", "b14_give", "b14_jtake"}
# ---- small helpers of the scenes
def b14_seen(v, a, b=99.):
    """lies at v only between second a and second b"""
    return [(-1, (*v[:2], -50, *v[3:]))] * (a > 0) + ([(a - .002, (*v[:2], -50, *v[3:]))] if a > 0 else []) + [(max(a, 0), v)] + ([(b, v), (b + .002, (*v[:2], -50, *v[3:]))] if b < 90 else [])
b14_W = lambda C: (C[0] - .78, C[1], C[2] + .18)                         # his own metres -> the porch
b14_BOOK = (*b14_W(b14_CF), 20, -43, 0)
b14_SP = tuple(Vector(b14_W(b14_CF)) + b14_RF.to_3x3() @ Vector((0, 0, .022)))      # the fold of the notebook
b14_LEAF = lambda f: (*b14_SP, 20 + f, -43, 0)                           # a leaf that turns round the fold: -90 lies right, -180 stands, -270 lies left
def b14_flake(x, y, z, t, T=1.1): return [(t, (x + .05, y - .36, z + .10)), (t + T, (x, y, z))]      # a snowflake comes in from the right and stays
b14_ROWS = [(0, -.165, -.03, 45, -.28), (.35, -.165, -.03, 46, -.28), (1.45, -.080, -.115, 84, -.19), (1.90, -.080, -.115, 84, -.19), (2.24, -.112, -.115, 84, -.21), (2.68, -.112, -.115, 84, -.21), (3.02, -.150, -.115, 83, -.25), (3.48, -.150, -.115, 83, -.25), (3.80, -.188, -.112, 81, -.27), (4.02, -.188, -.112, 81, -.27), (4.42, -.246, -.105, 77, -.285), (4.92, -.249, -.104, 78, -.287)]     # when the camera looks at which line; last number: where it stands, so that his glove hides the last line all the time
b14_FL = (("snowball1", -.318, -.105, 1.421), ("snowball2", -.298, -.072, 1.415), ("snowball3", -.337, -.142, 1.413), ("snowball5", -.330, -.074, 1.418))      # the flakes that stay on his glove
b14_SIZE = dict(snowball1=.10, snowball2=.07, snowball3=.08, snowball4=.05, snowball5=.07)
SHOTS = [
    sh(word("s32", None, -.1), "porch", "porch", push((.0, -3.60, 1.55), (-.17, .1, 1.22), 39, "she brings him the truth with both hands", by=.25),
       dict(Y=[st("b14_hid", *STEPY), (.95, "b14_take", *STEPY, .45), (1.95, "b14_read", *STEPY, .5)], J=[st("b14_offer0", *STEPJ), (.40, "b14_offer", *STEPJ, .45), (1.60, "b14_wait", *STEPJ, .5)]), z=dict(Y=.18),
       hold=dict(nbfull=[(0, ("J", "both", b14_M(b14_HJ, b14_CJ, b14_RJ))), (1.42, ("Y", "both", b14_M(b14_HT, b14_CT, b14_RT)), .12), (1.95, ("Y", "both", b14_M(b14_HR, b14_CR, b14_RR)), .42)]), fx=[snow(80), breath("J")]),
    sh(word("s32", "There's", -.1), "column", "porch", push((-1.22, -.80, 2.02), (-.28, -.06, 1.30), 42, "we read over his shoulder: there is a second list", to=((-.62, -.46, 1.88), (-.25, -.12, 1.35), 40), t=(0., .8)),
       dict(Y=[st("b14_read", *STEPY), (.55, "b14_light", *STEPY, .6), (2.3, "b14_close", *STEPY, .8)], J=[st("b14_wait", *STEPJ), (2.0, "b14_waitdown", *STEPJ, .7)]), z=dict(Y=.18),
       hold=dict(nbfull=[(0, ("Y", "both", b14_M(b14_HR, b14_CR, b14_RR))), (.55, ("Y", "both", b14_M(b14_HL, b14_CL, b14_RL)), .5)]), fx=[snow(40)], fstop=5.0),
    sh(word("s33", None, -.1), "list", "porch", travel([(t / 4.92, (c, y, 1.72), (x, y, 1.22), l) for t, x, y, l, c in b14_ROWS], "word by word, and the last one is a person", hand=.05),
       dict(Y=[st("b14_page", *b14_ATP)]), z=dict(Y=b14_ZP), lay=dict(nbfull=[(0, b14_PAGE)], snowball4=b14_flake(-.115, -.235, 1.242, .5), **{k: b14_flake(x, y, z, t) for (k, x, y, z), t in zip(b14_FL, (.2, 1.6, 2.5, 3.5))}), size=b14_SIZE, soft=.6, fstop=11.),
    sh(word("s33", "It's", -.1), "longer", "porch", hold((-.78, -1.90, 2.02), (-.17, 0, 1.44), 57, "the camera waits while he compares: one line, then six"),
       dict(Y=[st("b14_up", *STEPY), (0, "b14_right", *STEPY, .32), (1.05, "b14_up", *STEPY, .28), (1.33, "b14_left", *STEPY, .26), (1.62, "b14_deep", *STEPY, .32), (2.10, "b14_lookher", *STEPY, .45)], J=[st("b14_wait", *STEPJ), (1.35, "b14_waitdown", *STEPJ, .5)]), z=dict(Y=.18),
       lay=dict(nbfront=b14_seen(b14_BOOK, 0, 1.31), nbfull=b14_seen(b14_BOOK, 1.312), paper=[(-.28, b14_LEAF(-270)), (.28, b14_LEAF(-90)), (.282, (*b14_SP[:2], -50, -70, -43, 0)), (1.07, (*b14_SP[:2], -50, -70, -43, 0)), (1.072, b14_LEAF(-90)), (1.56, b14_LEAF(-270)), (1.562, (*b14_SP[:2], -50, -250, -43, 0))]), size=dict(paper=.6), fx=[snow(60), breath("J")], soft=1.35, fstop=5.0),
    sh(word("s34", None, -.1), "name", "porch", push((-.285, -.10, 1.66), (-.254, -.10, 1.215), 84, "his thumb goes away, and we come close to the one name he did not want to see", to=((-.292, -.066, 1.45), (-.274, -.066, 1.212), 150), t=(.36, 1.), hand=0),
       dict(Y=[st("b14_page", *b14_ATP), (.38, "b14_pageoff", *b14_ATP, .6)]), z=dict(Y=b14_ZP),
       lay=dict(nbfull=[(0, b14_PAGE)], **{k: [(.38, (x, y, z)), (.89, (x + .009, y - .275, z))] for k, x, y, z in b14_FL}, snowball4=b14_flake(-.285, -.104, 1.231, 2.3, 1.1)), size=b14_SIZE, soft=.6, fstop=11.),
    sh(word("s35", None, -1.0), "fine", "porch", hold((-.15, -2.85, 1.45), (-.18, .05, 1.30), 42, "he gives it back as if it were a menu, nothing in the picture is moved by it"),
       dict(Y=[st("b14_back0", *STEPY), (.12, "b14_back1", *STEPY, .4), (.55, "b14_shrug", *STEPY[:2], -32, .42), (1.22, "b14_give", *STEPY, .42), (1.82, "b14_nod", *STEPY, .32), (2.14, "p_nod", *STEPY, .3)], J=[st("b14_waitdown", *STEPJ), (.30, "b14_wait", *STEPJ, .4), (1.32, "b14_jtake", *STEPJ, .38), (1.92, "p_take", *STEPJ, .42)]), z=dict(Y=.18),
       hold=dict(nbfull=[(0, ("Y", "hangL", b14_ML(b14_HG0, b14_CG0, b14_RG0))), (1.22, ("Y", "hangL", b14_ML(b14_HG1, b14_CG1, b14_RG1)), .38), (1.70, ("J", "both", b14_M(b14_HG2, b14_CG2, b14_RG2)), .12), (1.92, ("J", "both", NB), .38)]), fx=[snow(70), breath("J")]),
]
