"""Part r2c: the scenes drops, take, look. Everything in ../shots.py can be used here as it is. New names begin with r2c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# take: while both hold it, the yellow hand lies in front of the stick and closes round it there where the stick really is (it hangs in the blue hand, a little left of the middle)
def r2c_grip(dx=0., dy=0., dz=0.): return (round(b7_AT[0] + dx, 4), round(b7_AT[1] + dy, 4), round(b7_AT[2] + dz, 4))
r2c_CL = [(-1., 3., "R", r2c_grip(-.030, -.030, .060)), (.36, 3., "R", r2c_grip(-.030, -.030, .025))] + [(1.15 + .07 * i, 3., "R", r2c_grip(-.030 - .015 * ss((i + 1) / 11), -.030, .025 - .005 * i / 11)) for i in range(11)]
# the blue hand opens to the front and sinks, the elbow stays behind it and away from the stick
r2c_p_open = A.P(hip=(-.01, 0, .915), lean=.10, curl=.35, hands=two((.30, .10, 1.12), b7_HANG), el=[(-.6, .10, -1.), (-.95, .25, -.3)])
r2c_p_sink = A.P(hip=(0, .01, .920), lean=.04, curl=.10, hands=two((.10, .20, .84), b7_HANG), el=[(-1., .1, -1.), (-.95, .25, -.3)])
# drops: both simply stand and hold on, they only breathe
def r2c_f_stay(t): return b7_plus(b7_p_up, hz=.006 * math.sin(t * 3.), curl=.06 * math.sin(t * 3.), R=(.008 * math.sin(t * 2.6), 0, 0))
def r2c_f_held(t): return b7_plus(b7_m, hz=.006 * math.sin(t * 3.4 + 1), curl=.06 * math.sin(t * 3.4 + 1), L=(.008 * math.sin(t * 2.9), 0, 0))
def r2c_f_letgo(t): return b7_plus(b7_keys([(0, b7_p_bowed, "s"), (.44, b7_p_hold, "s"), (.55, b7_plus(b7_p_hold, hz=-.006, curl=.15), "o"), (1.05, r2c_p_open, "s"), (1.25, r2c_p_open, "l"), (1.85, r2c_p_sink, "s")], t), curl=-.06 * math.sin(t * 2.7))
# look: chin up, and the open hand feels beside his cheek that no rain comes. It stays well under the cloth
r2c_up = A.P(hip=(-.02, 0, .930), lean=-.13, curl=-.45, nod=-.40, hands=two((.02, .20, .78), (.36, -.27, 1.42)), el=[A.elbow((.02, .20, .78)), (-.25, .35, -.95)])
def r2c_f_look(t):
    a = b8_ap(t); free = 1 - ss(t / .3); return b8_plus(b8_keys([(.0, b8_off, "s"), (.20, b8_mid, "i"), (.44, r2c_up, "o"), (.66, r2c_up, "l"), (.86, b8_mid2, "i"), (1.14, b8_him, "o")], t), L=(-.10 * a, 0, .02 * abs(a)), R=(.10 * a * free, 0, .015 * math.sin(t * 6)))
r2c_ready = [b7_still("r2c_stay", r2c_f_stay, .9), b7_still("r2c_held", r2c_f_held, .9), b7_still("r2c_letgo", r2c_f_letgo, 1.8), b8_play("r2c_look", b8_SLOW, r2c_f_look, 1.35)]
SHOTS = [
    # both drops fall on the OUTER side, where the wet hands hang: his blue spot is there already, the yellow one begins now
    sh(bar(15), "drops", "porch", hold((0., -2.62, 1.55), (0., -.25, .20), 34, "two drops, one on each outer side, say it without a word"), dict(P=[(0, "r2c_stay", *MIDP, -72)], M=[(0, "r2c_held", *MIDM, -108)]),
       um=dict(by=None, hands={"P": ("L", -.02), "M": ("R", .13, .51)}, k=(*MIDG, 0., 0.)), cling=dict(M=[(-1., 3., "R", b7_grip(0., .050))]), wash=dict(P=1.1, M=.03), run=dict(P=.3, M=.3), street=dict(blue=.5, gut=1., front=.4), rain=dict(n=260, slant=.0),
       bead=[(-1.5, (-.53, -.42), "blue"), (.20, (-.53, -.42), "blue"), (.45, (.53, -.42), "yel")], splash=[(.20, (-.53, -.42), "blue", .5), (.45, (.53, -.42), "yel", .5)]),
    sh(bar(16), "take", "porch", push((-.03, -1.42, 1.16), (-.03, -.10, 1.25), 44, "close on two hands: one closes, one may let go at last", by=.06), dict(P=[(0, "r2c_letgo", *MIDP, -72)], M=[(0, "b7_take", *MIDM, -108)]),
       um=dict(by=None, hands={"P": ("L", .015, [(.80, 1.), (1.10, 0.)]), "M": ("R", .155, .51)}, k=[(.34, *MIDG, 0., 0.), (.46, *MIDG, .035, 0.), (.66, *MIDG, 0., 0.), (1.10, *MIDG, 0., 0.), (2.50, MIDG[0] - .06, *MIDG[1:], -.34, 0.)]), cling=dict(M=r2c_CL), wash=dict(P=1.1, M=.03), run=dict(P=.4, M=.5), street=dict(blue=1., gut=1., front=.4), rain=dict(n=460, slant=.0),
       eyes=dict(P=[(0, (-.05, -.30, 1.05)), (1.20, "M")], M=[(0, (0., -.17, 1.30)), (.50, "P")])),
    sh(bar(18), "look", "morning", along("closer: he cannot believe that it covers him", (-.03, -3.05, 1.42), (-.03, 0., 1.42), 37, to=((-.01, -2.65, 1.44), (-.01, 0., 1.44)), _n="push"), dict(P=b8_way("r2c_look", PX, 10.79, b8_SLOW), M=b8_way("b8_nod", MX - .02, 10.75, b8_QUICK)),
       um=umM(UM), wash=dict(P=1.1, M=.05), run=dict(M=1.), street=st(.12, .15, yel=.5), rain=dict(n=360, slant=-.10), eyes=dict(P=[(0, (-.2, 9.2, 2.6)), (.66, "M")])),
]
