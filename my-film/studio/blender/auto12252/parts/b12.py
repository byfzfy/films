"""Part b12: the scenes down, alone, tie. Everything in ../shots.py can be used here as it is. New names begin with b12_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- alone: the band hangs in small Gold's hand right in front of the lens, he carries it away from us into the depth
b12_C, b12_A = (-.80, -2.50, .80), (-.36, -.34, .70)             # camera and where it looks
b12_N = add(b12_C, (.031, .152, -.007))                          # middle of the band while it fills the picture
b12_HN = (-.755, -2.27, .765)                                    # small Gold's right hand behind it
# ---- tie: small Purple's left wrist, and the way of the band over the hand
b12_W, b12_K = wrist(p_, "c_give", .62), wrist(p_, "c_give", .62, back=0.)
b12_f = tuple((q - w) / math.dist(b12_K, b12_W) for q, w in zip(b12_K, b12_W))      # along the hand, to the fingertips
b12_deg = math.degrees(math.atan2(-b12_f[0], b12_f[1]))
b12_S = add(b12_W, tuple(.155 * q for q in b12_f))               # in front of the fingertips
def b12_g(p):
    """a point of the world as small Gold's own hand numbers"""
    return tuple(q / .62 for q in rot((p[0] - g_[0], p[1] - g_[1], p[2]), -g_[2]))
def b12_two(c, lo, up): return [b12_g(add(c, up)), b12_g(add(c, lo))]      # left hand above and behind, right hand below: the band stays free to see
b12_lo, b12_hi = (-.092, -.012, -.082), (-.092, .035, .078)
POSES = dict(
    b12_shy2=P(hip=(-.04, 0, .84), lean=.20, curl=1.3, nod=.42, hands=[(.13, .07, .86), (.15, -.07, .85)], feet=[(-.03, .07, 0), (.05, -.09, 0)], brow=1.),
    b12_on0=P(hip=(-.03, 0, .86), lean=.24, hands=b12_two(b12_S, b12_lo, b12_hi), nod=.30, brow=.1),
    b12_on1=P(hip=(.01, 0, .86), lean=.30, hands=b12_two(b12_W, b12_lo, b12_hi), nod=.32, brow=.1),
    b12_pull=P(hip=(-.03, 0, .86), lean=.24, hands=b12_two(b12_W, (-.118, -.020, -.098), (-.118, .040, .098)), nod=.32, brow=-.2),
    b12_knot=P(hip=(.01, 0, .86), lean=.30, hands=b12_two(b12_W, (-.055, -.055, .070), (-.050, .045, .072)), nod=.34, brow=.0),
    b12_tug=P(hip=(-.03, 0, .86), lean=.24, hands=b12_two(b12_W, (-.095, -.075, .082), (-.090, .080, .095)), nod=.34, brow=-.2),
    b12_off=P(hip=(-.03, 0, .87), lean=.14, hands=b12_two(b12_W, (-.20, -.05, -.045), (-.19, .07, -.005)), nod=.24, brow=.4),
    b12_new=P(lean=.02, curl=.2, hands=[(.40, .05, 1.10), (.08, -.17, .80)], nod=.25, brow=.9))
SHOTS = [
    sh(beat(68), "down", "final", travel([(0, (3.55, -1.78, 1.42), (4.28, -.15, 1.36), 42), (.30, (3.60, -1.66, 1.40), (4.27, -.15, 1.33), 43), (.90, add(WR_D, (-.040, -.140, .028)), add(WR_D, (-.031, 0, .013)), 60), (1, add(WR_D, (-.039, -.134, .027)), add(WR_D, (-.031, 0, .013)), 60)], "his look leads us into the threads", hand=0),
       dict(P=[(-1, "p_still", *DOWN_P), (.10, "p_look", *DOWN_P, .42)]), eyes=dict(P=[(-1, (3.3, -.9, 1.5)), (.20, WR_D)]), fingers=[dict(who="P", hand="L", on=None, k=[(0, .3), (.2, .3), (.55, .75)])], bandglow=[(.4, 0), (1.4, .35)], focus=[(0, "P"), (.6, WR_D), (1.25, add(WR_D, (0, -.07, 0)))], fstop=6.),
    sh(beat(70), "alone", "memory", hold(b12_C, b12_A, 32, "one picture for alone and ignored, and one who walks towards him"),
       dict(p=[(-1, "c_shy", *p_[:2], -72), (.78, "b12_shy2", *p_[:2], -72, .45)], g=[(-1, "g_walk", -.98, -2.30, 88), (.06, "g_walk", -.84, -.66, 60, 1.55)]), cling=dict(g=[(-1, .16, "R", b12_HN)]),
       hold=dict(band=[(-1, (*b12_N, 78.5)), (.10, ("g", "R", Matrix.Translation((0, 0, -.02))), .20)]), size=dict(band=[(0, 1.), (.10, 1.), (.40, .75)]), fingers=F("g", "R", on=None, k=.55),
       eyes=dict(p=[(-1, (1.2, 1.2, .8)), (.80, (-.25, -.85, .0))], g=[(-1, "p")]), focus=[(0, .09), (.10, .09), (.42, "p")], fstop=9., fx=[MOTES]),
    sh(beat(72), "tie", "memory", push(add(b12_W, (-.12, -.78, .10)), add(b12_W, (-.055, 0, .0)), 56, "two hands do something for him, nothing else matters", by=.10),
       dict(p=[(-1, "c_give", *p_), (1.06, "b12_new", *p_, .30)], g=[(-1, "b12_on0", *g_), (.04, "b12_on1", *g_, .38), (.44, "b12_pull", *g_, .22), (.68, "b12_knot", *g_, .16), (.86, "b12_tug", *g_, .14), (1.04, "b12_off", *g_, .32)]),
       hold=dict(band=[(-1, (*b12_S, b12_deg)), (.05, (*b12_W, b12_deg), .36), (.66, (0, 0, -9))]), size=dict(band=[(0, .85), (.44, .85), (.64, .64)]), newband=dict(p=[(.65, 0), (.67, 1)]),
       fingers=F("g", on=None, k=[(0, .45), (.66, .5), (.82, .75), (1.0, .75), (1.2, .2)]) + F("p", "L", on=None, k=[(0, .12), (.88, .15), (1.02, .45), (1.35, .15)]), focus=b12_W, fstop=5.6, fx=[MOTES]),
]
