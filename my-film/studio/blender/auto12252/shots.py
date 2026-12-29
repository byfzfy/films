"""Shot list of "Everyone Picked Him Last. Until Today." (60.13 s, one beat = .7158 s, drop 34.361 = bar(12)). Plan: src/films/auto12252/PLAN.md. What a scene may carry (ball, dribble, fingers, glow, mouth ...): head of world.py.
People: G Gold, P Purple, R Red, B Blue, g small Gold, p small Purple.
Everything above the scene list is shared: do not change a helper or a pose here, add your own with the prefix of your part. Where people stand is written once, in PLACES WHERE PEOPLE STAND."""
import math
from cinema import *
from cinema import hold, push, pull, travel, track, orbit, crane, rack
from mathutils import Matrix, Vector
from storykit import P, PO, sym
import motion
from stick_beats import beat, bar, _lines
from toonrig import ik
import stick_acts as A, stick_motion as SMO
P, Q, sym, two = A.P, A.Q, A.sym, A.two
FINISH = "round"
CAST = dict(G=dict(trait="You", name="GOLD", col="#ffb71c", mark=(), face=True, size=.95, build=.92, aura="#ffc238"),
            P=dict(trait="You", name="PURPLE", col="#7d45d8", mark=(), face=True, size=1.08, build=1., aura="#a65cff"),
            R=dict(trait="You", name="RED", col="#e2362e", mark=(), face=True, size=1.03, build=1.24),
            B=dict(trait="You", name="BLUE", col="#2f8cf0", mark=(), face=True, size=.99, build=.86),
            g=dict(trait="You", name="GOLD", col="#ffb71c", mark=(), face=True, size=.62, build=1.),
            p=dict(trait="You", name="PURPLE", col="#7d45d8", mark=(), face=True, size=.62, build=1.))
for _n in "RPgp": CAST[_n]["skin2"] = 1   # marks who wears the repaired skin below, so that these scenes are drawn again
import numpy as np, stick_people as SP_
_body0, _BW = SP_.body, {}
def body_(w=1.):
    """strong people: the underside of hands and forearms hung partly on the chest (arms thicker than 6.5 cm), so every hand grew a pointed blade to the side. Here everything out on the arm belongs to the arm alone"""
    if w < .99: return _body0(w)
    if w not in _BW:
        P_, F_, W_ = _body0(w); W_ = {k: v.copy() for k, v in W_.items()}; m = np.clip((np.abs(P_[:, 1]) - .17) / .06, 0, 1) * (P_[:, 2] > SP_.HIPZ + .2); arm = [a + s for a in ("arm", "fore", "hand") for s in "LR"]; core = ("pelvis", "spine", "chest", "neck"); a, c = sum(W_[k] for k in arm), sum(W_[k] for k in core)
        for k in arm: W_[k] *= 1 + m * c / np.maximum(a, .05)
        for k in core: W_[k] *= 1 - m
        _BW[w] = P_, F_, W_
    return _BW[w]
SP_.body = body_
VOICE, HUD, EVENTS, GROUND, SIZE = {}, [], [], {}, {}
LENGTH = 59.77   # half a beat before bar(21). It must stay under 60: YouTube blocks a Short of more than a minute when the song in it has a claim
WANT = dict(s1=.10, s2=2.90, s3=9.50, s4=12.90, s5=33.10, s6=46.60, s7=53.70, s8=55.90); HEAD = WANT["s1"]; GAP = {}; _e = None   # the pauses are set by hand: long silences belong to this story
for _i, _d, _w in _lines(): GAP.update({_i: round(WANT[_i] - _e, 4)} if _e is not None else {}); _e = WANT[_i] + _d
def sh(at, key, set_, cam, act, **k):
    """jerseys, band and the ball thing come by themselves"""
    d = dict(at=at, key=key, set=set_, cam=cam, act=act, look=dict(court="dusk", final="lights", memory="sun")[set_])
    if set_ == "final": d["jersey"] = tuple(n for n in act if n in "GPRB")
    if "P" in act: d["band"] = ("P",)
    if "ball" in k: k["hold"] = {"bball": [(0, (0, 0, -9))], **k.get("hold", {})}
    return {**d, **k}

# ------------------------------------------------------------------ places where people stand (x, y, degrees)
CAM0 = ((0., -1.42, .98), (0., 0., 1.12), 22)     # camera of picture 0 AND of the last picture
BALL0 = (.05, -.80, 1.00)                         # ball in picture 0 AND in the last picture. Its turn is 0 there
RIM = (6., 0., 3.05); MISS = (.55, -.2, 0); SPOT = (-.45, -.4, 4)   # inside the line, behind the line
GATE = (-5.85, 3.45); GC = (.10, -.10, 2); PS = (4.30, .10); RSIT = (1.50, .90, 190); BST = (2.15, 1.25, 215)
G_O, P_O = (0, 0), (.95, -.10, 185)               # today again: Gold and Purple in the last scenes
g_, p_ = (-1.00, -.30, 5), (-.35, -.30, 185)      # the children while the band is tied
def rot(q, deg): a = math.radians(deg); return (math.cos(a) * q[0] - math.sin(a) * q[1], math.sin(a) * q[0] + math.cos(a) * q[1], q[2])
def add(a, *b): return tuple(a[i] + sum(q[i] for q in b) for i in range(3))
def wrist(root, pose, k, i=0, back=.05):
    """the point of the band in the world: root (x, y, degrees), name of a pose, size of the person"""
    q = PO.get(pose) or MINE[pose]; le, si = q["lean"], q["side"]; up = Vector((math.sin(le), math.sin(si), math.cos(le))).normalized(); fw = Vector((math.cos(le), 0, -math.sin(le))); fw = (fw - up * fw.dot(up)).normalized(); M = Matrix((fw, up.cross(fw), up)).transposed(); sy = 1 - 2 * i; s = Vector(q["hip"]) + up * .5 + M @ Vector((0, sy * .118, -.065)); eb = q["el"][i] if q.get("el") else (-.7, .7, -.3); e, h = ik(s, Vector(q["hands"][i]), .32, .30, Vector((eb[0], sy * eb[1], eb[2]))); w = h - (h - e).normalized() * back; return add((root[0], root[1], 0), rot(tuple(w * k), root[2]))
def arc(a, b, h, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u + 4 * h * u * (1 - u))
def F(who, hand="LR", k=.2, on="bball"): return [dict(who=who, hand=h, on=on, k=k) for h in hand]
MIST = dict(k="mist", n=16); AIRD = dict(k="drift", n=34)
MOTES = dict(k="motes", n=60, col="#fff0d0")
LET, REL = (-.17, -.47, 2.02), 41.40              # the last throw: point and second at which the ball leaves the fingers
UP2 = 43.668 - REL                                # flight until it is in the rim

# ------------------------------------------------------------------ poses (all basketball movement of the film)
AP = A.APART; WIDE_ = two((.10, .30, 0), (-.06, -.30, 0)); SAD = dict(lean=.12, curl=.8, nod=.10, brow=.8)
MINE = dict(
    # Gold, insecure
    g_shock=P(hip=(-.03, 0, .915), lean=-.06, curl=.3, hands=sym(.33, .20, 1.06), brow=1.3, wide=1.35, feet=AP), g_left=P(hip=(-.02, 0, .905), hands=sym(.08, .19, .80), **SAD), g_left2=P(hip=(-.03, 0, .89), lean=.20, curl=1.1, nod=.30, hands=sym(.12, .17, .78), brow=.9),
    g_pick=P(hip=(-.16, 0, .52), lean=1.02, hands=sym(.46, .165, .19), feet=AP, nod=-.25, brow=.6), g_belly=P(lean=.10, curl=.7, hands=sym(.31, .165, 1.0), nod=.22, brow=.7),
    g_palm=P(lean=.06, curl=.6, hands=two((.38, .03, .93), (.40, -.10, 1.34)), el=[(-.5, .5, -.8), (-.3, .9, .5)], nod=.30, brow=.6), g_tap=P(lean=.07, curl=.6, hands=two((.38, .03, .915), (.40, -.05, 1.27)), el=[(-.5, .5, -.8), (-.2, .9, .5)], nod=.33, brow=.6),
    g_down=P(hip=(-.18, 0, .50), lean=1.05, hands=sym(.46, .165, .18), feet=AP, nod=-.10, brow=.7), g_strap=P(lean=.10, curl=.5, hands=sym(.16, .15, 1.22), nod=.15, brow=.7), g_reach=P(lean=.10, curl=.4, hands=two((.10, .15, 1.16), (.50, -.10, 1.14)), brow=.6, feet=A.STEP), g_froze=P(lean=.05, curl=.3, hands=two((.10, .15, 1.16), (.40, -.12, 1.10)), brow=1., wide=1.2, feet=A.STEP),
    g_turn=P(lean=.02, curl=.4, yaw=.9, tw=.35, hands=sym(.10, .18, .86), brow=.9), g_me=P(lean=-.02, curl=.4, hands=two((.05, .19, .80), (.17, .00, 1.21)), el=[(-.9, .3, -.3), (-.2, .9, -.3)], nod=.03, tilt=.10, brow=1.3, wide=1.2),
    # ball in the hands
    b_wait=P(hip=(-.03, 0, .86), lean=.12, hands=sym(.34, .24, 1.12), feet=WIDE_, brow=.4), b_chest=P(hip=(-.02, 0, .88), lean=.10, hands=sym(.30, .165, 1.20), feet=AP), b_dip=P(hip=(-.10, 0, .74), lean=.28, hands=sym(.32, .165, .96), feet=AP, nod=-.15), b_set=P(hip=(0, 0, .90), lean=.0, hands=two((.22, .13, 1.66), (.20, -.17, 1.62)), el=[(.3, .6, -.7), (.5, .25, -.8)], feet=AP, nod=-.22),
    b_bad=P(hip=(0, 0, .92), lean=-.10, side=.06, hands=two((.24, .15, 1.66), (.20, -.18, 1.64)), el=[(.2, .9, -.3), (.0, 1., -.1)], feet=AP, yaw=-.5, brow=.9), b_badend=P(hip=(0, 0, .925), lean=-.14, side=.08, hands=two((.12, .30, 1.60), (.38, -.24, 1.78)), el=[(.2, .9, -.3), (.0, 1., -.1)], feet=AP, yaw=-.7, toe=(.4, .4), brow=1.),
    b_rel=P(hip=(0, 0, .93), lean=.02, hands=two((.20, .20, 1.62), (.25, -.08, 1.93)), feet=AP, nod=-.25, toe=(.5, .5), brow=-.3), b_follow=P(hip=(0, 0, .925), lean=.03, hands=two((.14, .24, 1.45), (.30, -.08, 1.90)), feet=AP, nod=-.20, brow=-.2),
    b_pass0=P(hip=(-.03, 0, .87), lean=.05, hands=sym(.24, .165, 1.20), feet=A.STEP), b_pass=P(hip=(.06, 0, .85), lean=.22, hands=sym(.60, .10, 1.28), feet=A.STEP), b_dribR=P(hip=(-.06, 0, .76), lean=.38, hands=two((.28, .28, .96), (.30, -.28, .84)), feet=two((.20, .20, 0), (-.18, -.20, 0)), nod=-.30, brow=-.6), b_dribL=P(hip=(-.06, 0, .76), lean=.38, hands=two((.30, .28, .84), (.28, -.28, .96)), feet=two((-.18, .20, 0), (.20, -.20, 0)), nod=-.30, brow=-.6),
    b_steal=P(hip=(.04, 0, .82), lean=.28, hands=sym(.40, .165, 1.16), feet=A.LUNGE, brow=-.5), b_brake=P(hip=(-.20, 0, .74), lean=-.10, hands=sym(.30, .165, 1.08), feet=two((.32, .14, 0), (-.06, -.14, 0)), brow=-.2), b_plant=P(hip=(-.16, .02, .66), lean=.32, hands=two((.24, .20, .95), (.30, -.16, .90)), feet=two((-.26, .14, .02), (.40, -.14, 0)), toe=(.7, 0), nod=-.35, brow=-.7), b_back=P(hip=(-.04, 0, .84), lean=.16, hands=sym(.32, .165, 1.05), feet=AP, nod=-.20, brow=-.5),
    b_catch=P(hip=(-.05, 0, .86), lean=.06, curl=.3, hands=sym(.30, .165, 1.18), feet=AP, brow=.5, wide=1.2), b_calm=P(hip=(-.02, 0, .90), lean=.04, curl=-.3, hands=sym(.30, .165, 1.04), feet=AP, nod=-.04, brow=-.6, wide=.95),
    # Purple
    p_still=P(hands=sym(.04, .20, .80), lean=-.02, curl=-.2, feet=AP), p_away=P(hands=sym(.04, .20, .80), lean=-.02, curl=-.2, feet=AP, yaw=.75), p_point=P(lean=.04, tw=-.30, hands=two((.60, .10, 1.36), (.03, -.20, .80)), feet=AP, brow=-.1), p_back=P(lean=-.06, tw=.35, hands=two((.14, .20, .90), (-.24, -.30, 1.10)), feet=A.STEP), p_throw=P(lean=.16, tw=-.35, hands=two((.04, .22, .84), (.52, -.10, 1.50)), feet=A.STEP),
    p_palm=P(lean=.03, hands=two((.38, .03, .94), (.40, -.10, 1.35)), el=[(-.5, .5, -.8), (-.3, .9, .5)], nod=.24), p_tap=P(lean=.04, hands=two((.38, .03, .925), (.40, -.05, 1.28)), el=[(-.5, .5, -.8), (-.2, .9, .5)], nod=.27),
    p_band=P(lean=.03, curl=.2, hands=two((.30, -.02, 1.12), (.22, -.06, 1.12)), nod=.35), p_look=P(lean=.02, curl=.2, hands=two((.30, -.04, 1.16), (.04, -.20, .80)), nod=.42), p_show=P(lean=-.01, hands=two((.30, -.04, 1.16), (.04, -.20, .80)), nod=.10, brow=.3), p_smile=P(lean=-.02, hands=two((.24, .10, .98), (.04, -.20, .80)), tilt=.12, nod=.04, brow=.4),
    p_hold=P(lean=.02, hands=two((.36, .06, .92), (.05, -.20, .80)), el=[(-.5, .5, -.8), (-.9, .3, -.3)], nod=.10), p_knock=P(lean=.10, hands=two((.56, .06, 1.06), (.05, -.20, .80)), nod=.05, brow=.3),
    # Red and Blue
    r_knock=P(hip=(.02, 0, .88), lean=.22, tw=.30, hands=two((-.06, .32, .92), (.62, -.04, 1.13)), feet=A.LUNGE, brow=-.7), r_proud=P(lean=-.09, curl=-.6, hands=sym(-.02, .30, .86), feet=WIDE_), r_open=P(lean=-.12, curl=-.6, hands=sym(.16, .56, 1.26), feet=WIDE_, nod=-.10), r_hand=P(lean=.02, curl=-.4, hands=two((.0, .30, .90), (.56, -.14, 1.12)), feet=WIDE_), r_air=P(lean=.04, hands=two((.02, .26, .84), (.52, -.16, 1.08)), feet=WIDE_, yaw=.6, brow=.9),
    r_laugh=P(hip=(-.02, 0, .90), lean=-.34, curl=-.5, nod=-.35, hands=sym(.16, .16, 1.08), feet=WIDE_, brow=.6), r_laugh2=P(hip=(-.10, 0, .82), lean=.42, curl=.5, nod=-.10, hands=two((.20, .14, .98), (.66, -.12, 1.10)), feet=WIDE_, brow=.6), r_guard=P(hip=(-.06, 0, .72), lean=.36, hands=sym(.34, .52, 1.12), feet=WIDE_, nod=-.25, brow=-.8), r_lean=P(hip=(.02, .22, .74), lean=.26, side=.34, hands=two((.36, .46, .92), (.34, -.20, .98)), feet=two((.10, .46, 0), (-.05, -.24, .03)), yaw=.7, brow=.4),
    r_slip=P(hip=(-.18, 0, .50), lean=-.45, hands=two((.10, .55, 1.0), (.05, -.55, .95)), feet=two((.42, .20, .12), (.30, -.18, .06)), toe=(-.4, -.4), brow=1.3, wide=1.3), r_sit=P(hip=(-.05, 0, .15), feet=two((.54, .20, 0), (.42, -.18, 0)), hands=two((-.24, .30, .05), (-.22, -.30, .05)), lean=-.22, curl=.5, brow=1.1, wide=1.25),
    b_join=P(lean=-.05, curl=-.3, hands=sym(.0, .25, .84), feet=AP), b_lost=P(lean=.06, curl=.5, nod=.35, hands=sym(.06, .19, .80), brow=.8), b_high=P(hip=(0, 0, .94), lean=.0, hands=sym(.16, .165, 1.90), feet=two((.10, .10, .10), (-.16, -.10, .22)), toe=(.7, .8), nod=-.35, brow=-.6),
    # the children
    c_shy=P(hip=(-.03, 0, .90), lean=.14, curl=1.1, nod=.35, hands=two((.12, .08, .84), (.14, -.08, .84)), brow=.9), c_give=P(lean=.06, curl=.3, hands=two((.40, .06, 1.06), (.08, -.17, .80)), nod=.25, brow=.7), c_tie=P(hip=(-.03, 0, .90), lean=.26, hands=sym(.58, .09, 1.08), nod=.30, brow=.1), c_tie2=P(hip=(-.03, 0, .90), lean=.26, hands=two((.56, .13, 1.13), (.58, -.05, 1.03)), nod=.32, brow=.1), c_tall=P(lean=-.04, curl=-.3, hands=two((.30, -.04, 1.16), (.04, -.20, .80)), nod=.10, brow=.4), c_hold=P(lean=.03, hands=sym(.32, .22, 1.02), nod=.0, brow=.2),
    c_palm=P(lean=.03, hands=two((.40, .03, .84), (.42, -.12, 1.38)), el=[(-.5, .5, -.8), (-.3, .9, .5)], nod=.15), c_tap=P(lean=.04, hands=two((.40, .03, .825), (.42, -.06, 1.31)), el=[(-.5, .5, -.8), (-.2, .9, .5)], nod=.18),
    # after the game
    g_ask=P(lean=.04, hands=sym(.34, .30, 1.06), brow=.9, tilt=.06), g_whyme=P(lean=.02, hands=two((.08, .20, .84), (.16, .00, 1.20)), el=[(-.9, .3, -.3), (-.2, .9, -.3)], brow=1.1, tilt=.10), g_know=P(lean=.04, curl=-.1, hands=sym(.16, .19, .94), nod=.25, brow=.5), g_open=P(lean=-.02, curl=-.2, hands=sym(.33, .20, 1.06), nod=-.05, brow=.8, wide=1.2), g_walk=P(lean=.05, hands=sym(.06, .19, .80), brow=.1), g_end=P(hip=(-.02, 0, .915), lean=.02, curl=.1, hands=sym(.33, .20, 1.06), brow=.7, wide=1.15, feet=AP))
def poses(): PO.update(MINE)
A.LOW.update({"r_sit", "r_slip"}); A.AIRY.update({"b_high"}); SMO.BUSY.update({"b_dribR", "b_dribL", "b_steal"}); A.FAST.update({"r_knock", "g_tap", "p_tap", "c_tap", "b_rel", "b_badend", "b_pass", "p_throw", "b_plant", "b_dribR", "b_dribL", "r_slip"})
def tapping(a, b, xyd, t0, n=2): return [(t0 - .30, a, *xyd), *[(round(t0 - .06 + .36 * i + d, 3), m, *xyd, .07 if m == b else .16) for i in range(n) for d, m in ((0, b), (.09, a))]]   # the fingers touch the ball at t0 and t0 + .36
def go(name, x0, y0, x1, y1, deg, t0, t1): return [(-1, name, x0, y0, deg), (t0, name, x1, y1, deg, round(t1 - t0, 3))]
WR_P, WR_p = wrist(P_O, "p_show", 1.08), wrist(p_, "c_tall", .62)
def bandcam(w, k, z=1.): return (add(w, (-.12 * k * z, -.95 * k * z, .10 * k * z)), w)   # the match cut: the same picture round the wrist, bigger person = farther camera
DOWN_P = (4.40, -.10, 185); WR_D = wrist(DOWN_P, "p_look", 1.08)
SITS = dict(R=[(-1, "r_sit", *RSIT)], B=[(-1, "b_lost", *BST)])
# ---- b3
POSES_0_ = dict(
    # Gold: both hands hold the straps, then the right one goes to the post of the gate, beside the body so that the back does not hide it
    b3_straps=P(hip=(-.02, 0, .905), lean=.13, curl=.9, nod=.26, hands=sym(.17, .12, 1.18), brow=.8),
    b3_reach=P(hip=(.02, 0, .90), lean=.15, curl=.5, nod=.10, hands=[(.16, .12, 1.18), (.52, -.30, 1.20)], feet=[(-.16, .10, 0), (.17, -.10, 0)], brow=.6),
    b3_froze=P(hip=(-.02, 0, .905), lean=.01, curl=.2, nod=-.04, yaw=-.45, hands=[(.15, .12, 1.18), (.41, -.34, 1.17)], feet=[(-.16, .10, 0), (.17, -.10, 0)], brow=1., wide=1.25),
    # Red: the whole chest is an invitation, then one hand waits for the handshake
    b3_open=P(hip=(.01, 0, .915), lean=-.15, curl=-.7, nod=-.12, hands=sym(.10, .70, 1.27), feet=WIDE_, brow=-.2),
    b3_offer=P(hip=(.02, 0, .90), lean=.08, curl=-.4, nod=-.04, hands=[(-.04, .32, .90), (.57, -.12, 1.14)], feet=WIDE_, brow=-.1),
    b3_air=P(hip=(-.02, 0, .905), lean=-.03, curl=.1, tw=-.12, hands=[(.02, .26, .84), (.50, -.17, 1.08)], feet=WIDE_, brow=1.1, wide=1.25),
    # Purple: a small swing back, then the straight left arm
    b3_load=P(hip=(-.03, 0, .90), lean=-.04, curl=-.2, tw=.22, hands=[(-.06, .25, .86), (.04, -.20, .80)], feet=AP),
    b3_point=P(hip=(.03, 0, .915), lean=.08, curl=-.3, tw=-.35, hands=[(.62, .33, 1.35), (.00, -.21, .80)], feet=AP, brow=-.2),
    b3_point2=P(hip=(.05, 0, .91), lean=.11, curl=-.3, tw=-.38, nod=.05, hands=[(.66, .35, 1.34), (-.02, -.22, .81)], feet=AP, brow=-.3))
b3_busy = SMO.BUSY.update({"b3_straps"})
b3_RP = (2.20, 1.55)
b3_T, b3_PX = 2.80, (5.70, -.10)
def b3_walk(t0): return [(-1.9, "p_still", b3_PX[0], .85, 180), (t0, "p_still", b3_PX[1], .85, 180, b3_T)]
# ---- b13
POSES_1_ = dict(
    # small Gold: the hand comes clearly off the ball between the two taps (in front of him, never over the face), and he offers the word with his whole body
    b13_up=P(lean=.0, hands=[(.40, .03, .84), (.44, -.15, 1.49)], el=[(-.5, .5, -.8), (-.2, .8, -.8)], nod=.08, brow=.2),
    b13_tap=P(lean=.04, hands=[(.40, .03, .825), (.42, -.06, 1.31)], el=[(-.5, .5, -.8), (-.2, .9, -.5)], nod=.12),
    b13_offer=P(hip=(.03, 0, .90), lean=.13, hands=sym(.40, .22, 1.08), nod=-.08, brow=.5),
    # small Purple: head up first, shoulders still in; a small sink; then c_tall
    b13_peek=P(hip=(-.03, 0, .90), lean=.10, curl=.8, nod=.05, hands=[(.16, .06, .90), (.13, -.10, .84)], brow=1.),
    b13_sink=P(hip=(-.05, 0, .84), lean=.20, curl=1., nod=.10, hands=[(.18, .05, .92), (.12, -.12, .82)], brow=.8),
    # Purple today: the wrist with the band goes a little toward Gold
    b13_lift=P(lean=.05, hands=[(.37, -.02, 1.22), (.04, -.20, .80)], nod=.02, brow=.5))
FAST_1_ = {"b13_up", "b13_tap"}
b13_g = (-1.00, -.30, -12)
b13_eyeg, b13_eyep = (-1.00, -.80, 1.0), (-.35, -.75, 1.0)
b13_wp, b13_wP = wrist(p_, "c_tall", .62), wrist(P_O, "p_look", 1.08)
b13_warm = [dict(at=(.05, -1.00, 2.05), k=.40, col="#ffc890")]
# ---- b10
b10_feet = [(-.05, .17, 0), (.08, -.16, 0)]
b10_up = [(.20, .60, -.75), (.45, .25, -.85)]
POSES_2_ = dict(
    b10_land=P(hip=(-.13, 0, .68), lean=.40, hands=sym(.33, .165, .90), feet=b10_feet, nod=-.30, brow=-.6),
    b10_ready=P(hip=(-.02, 0, .87), lean=.10, curl=-.1, hands=sym(.31, .165, 1.16), feet=b10_feet, nod=-.12, brow=-.35, wide=1.05),
    b10_hard=P(hip=(-.02, 0, .865), lean=.10, curl=-.2, hands=sym(.31, .165, 1.15), feet=b10_feet, nod=-.14, brow=-.95, wide=.80),
    b10_lift=P(hip=(-.05, 0, .84), lean=.10, hands=sym(.36, .165, 1.36), el=[(-.10, .65, -.75), (.10, .40, -.85)], feet=b10_feet, nod=-.14, brow=-.95, wide=.80),
    b10_set=P(hip=(-.04, 0, .82), lean=.04, hands=[(.33, .07, 1.70), (.32, -.11, 1.54)], el=b10_up, feet=b10_feet, nod=-.20, brow=-.8, wide=.85),
    b10_rel=P(hip=(0, 0, .93), lean=.04, hands=[(.28, .15, 1.70), (.34, -.10, 1.85)], el=b10_up, feet=b10_feet, nod=-.25, toe=(.5, .5), brow=-.6, wide=.9),
    b10_follow=P(hip=(0, 0, .925), lean=.05, hands=[(.24, .22, 1.58), (.45, -.10, 1.77)], el=b10_up, feet=b10_feet, nod=-.25, toe=(.4, .4), brow=-.3, wide=1.))
b10_D = bar(15) - beat(58)
b10_U = (bar(15) - REL) / UP2
b10_P0 = (.02, -.46, 2.50)
b10_P1 = arc(LET, RIM, 4.6, b10_U)
b10_H = 4.6 * b10_U ** 2
def b10_b(u): return arc(b10_P0, b10_P1, b10_H, u)
def b10_m(a, b, e): return tuple(mix(x, y, e) for x, y in zip(a, b))
def b10_fly(u):
    """one key of the camera: under the ball, beside it (the clock runs out below), over it (the hoop far down)"""
    b = b10_b(u); e = ss((u + .05) / .42); f = ss((u - .40) / .60)
    off = b10_m(b10_m((-.50, -.90, -1.00), (-.55, -1.55, -.22), e), (-1.30, -1.30, 1.05), f)
    aim = b10_m(b10_m((.10, .10, -.10), (.15, .40, -.50), e), (-.07, -.50, -.585), f)
    return (u, add(b, off), add(b, aim), mix(mix(30, 28, e), 26, f))
b10_spin = [(-1., .671), (2.4, -4.709)]
# ---- b5
b5_LET = (.95, -.20, 1.75)
b5_HITS = (5.775, 0, 3.19)
b5_PP, b5_RP, b5_BP = (2.90, .10, 180), (3.50, -.45, 137), (2.08, 1.00, -48)
b5_hop = [(.50, 0.), *[(round(.52 + .40 * i / 8, 3), round(.16 * 4 * i / 8 * (1 - i / 8), 4)) for i in range(9)], (.94, 0.)]
b5_WING = [(.2, .9, -.3), (.0, 1., -.1)]
POSES_3_ = dict(
    b5_tight=P(hip=(0, 0, .915), lean=.03, curl=.35, hands=sym(.08, .22, .84), feet=WIDE_, brow=.9, wide=1.1),
    b5_low=P(hip=(-.06, 0, .80), lean=.20, hands=sym(.24, .27, .92), feet=WIDE_, nod=-.12, brow=.6),
    b5_ask=P(hip=(-.04, 0, .84), lean=.14, hands=sym(.37, .20, 1.20), feet=WIDE_, nod=-.08, brow=.3),
    b5_wind=P(hip=(-.07, 0, .85), lean=-.02, hands=sym(.20, .165, 1.24), feet=A.STEP),
    b5_press=P(hip=(-.06, 0, .74), lean=.32, hands=two((.32, .34, .98), (.42, -.34, 1.24)), feet=WIDE_, nod=-.22, brow=-.8),
    b5_press2=P(hip=(-.06, 0, .76), lean=.28, hands=two((.30, .40, 1.46), (.32, -.32, 1.02)), feet=WIDE_, nod=-.18, brow=-.5),
    b5_late=P(hip=(.03, 0, .80), lean=.28, hands=two((.24, .38, 1.00), (.60, -.10, 1.38)), feet=A.STEP, nod=-.15, brow=-.2),
    b5_dip=P(hip=(-.11, 0, .71), lean=.30, hands=sym(.32, .165, .96), feet=AP, nod=-.20),
    b5_set=P(hip=(-.01, 0, .88), lean=.02, hands=two((.36, .165, 1.48), (.36, -.165, 1.46)), el=b5_WING, feet=AP, nod=-.10),   # pushed from the chin, so his near arm stays under his eyes
    b5_bad=P(hip=(0, 0, .925), lean=-.09, side=.05, hands=two((.42, .175, 1.67), (.43, -.175, 1.64)), el=b5_WING, feet=AP, toe=(.6, .6), brow=.9),
    b5_end=P(hip=(0, 0, .92), lean=-.13, side=.08, hands=two((.14, .34, 1.50), (.46, -.26, 1.62)), el=b5_WING, feet=AP, toe=(.4, .4), brow=1.),
    b5_land=P(hip=(-.08, 0, .79), lean=.02, side=.06, hands=two((.14, .36, 1.36), (.42, -.30, 1.50)), el=b5_WING, feet=AP, brow=1.),
    b5_end2=P(hip=(-.04, 0, .885), lean=-.09, side=.05, hands=two((.12, .33, 1.24), (.38, -.32, 1.48)), el=b5_WING, feet=AP, brow=1.1),
    b5_yell=P(hip=(-.02, 0, .90), lean=-.05, curl=-.5, hands=sym(.30, .30, 1.80), feet=WIDE_, brow=-.5), b5_yell2=P(hip=(-.05, 0, .84), lean=.12, curl=-.3, hands=two((.46, .34, 1.52), (.38, -.30, 1.76)), feet=WIDE_, brow=-.5),
    b5_watch=P(hip=(-.03, 0, .88), lean=-.05, hands=sym(.22, .28, 1.08), feet=A.STEP, nod=-.30), b5_box=P(hip=(-.09, 0, .74), lean=.18, hands=sym(.24, .30, 1.36), feet=A.STEP, nod=-.35))
# ---- b8
b8_el = [(-.5, .5, -.8), (-.45, .55, -.75)]
POSES_4_ = dict(
    # Purple: the hand comes high off the ball, so both taps are seen without sound
    b8_up=P(lean=.02, hands=[(.40, .03, .87), (.45, -.17, 1.36)], el=b8_el, nod=.04, brow=-.1),
    b8_tap=P(hip=(-.01, 0, .915), lean=.05, hands=[(.40, .03, .85), (.41, -.05, 1.19)], el=b8_el, nod=.08, brow=-.1),
    b8_close=P(lean=.02, tw=-.12, hands=[(.39, .05, .90), (.39, -.17, 1.08)], el=b8_el, nod=.0, brow=-.2),
    b8_wind=P(hip=(-.08, 0, .85), lean=-.05, hands=sym(.21, .165, 1.17), feet=A.STEP, brow=-.3),
    b8_throw=P(hip=(.09, 0, .84), lean=.24, hands=sym(.62, .11, 1.30), feet=A.STEP, brow=-.3),
    b8_after=P(hip=(.10, 0, .85), lean=.20, hands=[(.60, .13, 1.24), (.57, -.12, 1.22)], feet=A.STEP, nod=-.04, brow=.1),
    # Gold behind him: head on the chest, then the head, then the back, then the hands
    b8_down=P(hip=(-.03, 0, .885), lean=.20, curl=1.2, nod=.40, hands=sym(.12, .17, .77), feet=AP, brow=.9),
    b8_hears=P(hip=(-.02, 0, .905), lean=.04, curl=.4, hands=sym(.08, .19, .80), feet=AP, brow=1.2, wide=1.25),
    b8_hope=P(hip=(-.04, 0, .885), lean=.08, curl=.1, hands=sym(.27, .22, 1.02), feet=AP, brow=1., wide=1.2),
    # Gold catches: long arms, the ball drives them back into the chest, then all fear goes out of the shoulders
    b8_meet=P(hip=(.02, 0, .885), lean=.12, curl=.3, hands=sym(.42, .165, 1.17), feet=A.STEP, brow=.8, wide=1.3),
    b8_smack=P(hip=(-.09, 0, .85), lean=-.13, curl=.5, hands=sym(.25, .165, 1.15), feet=A.STEP, nod=.14, brow=.9, wide=1.35),
    b8_draw=P(hip=(-.05, 0, .885), lean=.02, curl=.5, hands=sym(.29, .165, 1.09), feet=A.STEP, nod=.22, brow=-.1, wide=.9),
    b8_calm=P(hip=(-.02, 0, .905), lean=.01, curl=-.5, hands=sym(.31, .165, .97), feet=A.STEP, nod=-.02, brow=-.65, wide=.92))
# ---- b2
b2_el = [(-.5, .5, -.8), (-.45, .55, -.75)]
POSES_5_ = dict(
    # fetch: he takes the ball, comes up with it half way, then holds it like something that is only his
    b2_pick=P(hip=(-.17, 0, .495), lean=1.02, hands=sym(.46, .165, .15), feet=AP, nod=-.20, brow=.7),
    b2_rise=P(hip=(-.10, 0, .74), lean=.48, curl=.6, hands=sym(.38, .165, .66), feet=AP, nod=.05, brow=.8),
    b2_hug=P(hip=(-.02, 0, .90), lean=.10, curl=1.0, hands=sym(.29, .165, 1.02), feet=AP, nod=.30, brow=.9),
    # taps: the hand comes high off the ball, so both taps are seen without sound; afterwards it rests there
    b2_up=P(lean=.06, curl=.6, hands=[(.40, .03, .87), (.45, -.17, 1.36)], el=b2_el, feet=AP, nod=.20, brow=.6),
    b2_tap=P(hip=(-.01, 0, .915), lean=.09, curl=.7, hands=[(.40, .03, .85), (.41, -.05, 1.19)], el=b2_el, feet=AP, nod=.26, brow=.6),
    b2_rest=P(hip=(-.02, 0, .90), lean=.12, curl=1.0, hands=[(.39, .03, .86), (.40, -.05, 1.195)], el=b2_el, feet=AP, nod=.36, brow=.9),
    b2_away=P(hands=sym(.04, .20, .80), lean=-.02, curl=-.2, feet=AP, yaw=.80),
    b2_hark=P(hip=(0, 0, .925), hands=sym(.05, .21, .83), lean=-.03, curl=-.4, feet=AP, yaw=.72, nod=-.10),
    b2_snap=P(hip=(0, 0, .925), hands=sym(.05, .21, .83), lean=-.02, curl=-.3, feet=AP, yaw=-1.22, nod=.04, brow=.5, wide=1.25),
    # band: the hand hangs in front of the leg, then the whole arm gets tight
    b2_hang=P(hands=[(.30, .23, .84), (.04, -.20, .80)], feet=AP),
    b2_fist=P(hands=[(.29, .23, .875), (.04, -.20, .80)], feet=AP),
    # pack: right hand leaves the ball, left hand has the bag already, up, and round onto the back
    b2_grab=P(hip=(-.17, 0, .61), lean=.95, tw=.15, hands=[(.0, .38, .55), (.40, -.18, .32)], feet=AP, nod=-.05, brow=.8),
    b2_swing=P(hip=(-.03, 0, .85), lean=.20, curl=.5, tw=.25, hands=[(-.16, .38, 1.12), (.14, -.20, .92)], feet=AP, nod=.15, brow=.8),
    b2_strap=P(hip=(-.02, 0, .905), lean=.13, curl=.9, nod=.20, hands=sym(.17, .12, 1.18), feet=AP, brow=.8))
b2_G = (-1.05, -.70, 190)
b2_P = (-2.10, 2.2, 10)
b2_H = (-2.47, 2.05, .95)
# ---- b1
POSES_6_ = dict(
    # Gold: picture 0 keeps the open hands of g_shock / g_end, so the last picture of the film fits
    b1_jolt=P(hip=(.0, 0, .905), lean=.10, curl=.5, hands=sym(.42, .17, .97), nod=.10, brow=1.4, wide=1.35, feet=AP),
    b1_rock=P(hip=(-.10, 0, .89), lean=-.17, curl=.2, hands=sym(.34, .22, 1.16), nod=-.04, brow=1.5, wide=1.35, feet=two((-.16, .19, 0), (-.02, -.19, 0))),
    b1_empty=P(hip=(-.06, 0, .895), lean=.07, curl=.8, hands=sym(.33, .19, 1.04), nod=.30, brow=1.4, wide=1.2, feet=two((-.16, .19, 0), (-.02, -.19, 0))),
    b1_sees=P(hip=(-.03, 0, .905), lean=.05, curl=.7, hands=sym(.33, .19, 1.04), nod=.12, brow=.55, wide=1.0, feet=AP),
    b1_wide=P(hip=(-.03, 0, .915), lean=-.05, curl=.1, hands=sym(.33, .19, 1.06), brow=1.6, wide=1.35, feet=AP),
    b1_dart=P(hip=(-.03, 0, .915), lean=-.04, curl=.2, hands=sym(.33, .19, 1.05), brow=1.6, wide=1.35, lx=1.5, feet=AP),
    b1_sink=P(hip=(-.03, 0, .895), lean=.04, curl=.9, hands=sym(.24, .19, .94), brow=1.25, wide=1.08, lx=.8, feet=AP),
    b1_hang=P(hip=(-.02, 0, .915), lean=.02, curl=.4, hands=sym(.27, .19, .98), brow=1., feet=AP),
    b1_drop=P(hip=(-.04, 0, .885), lean=.20, curl=1.2, hands=sym(.11, .17, .78), nod=.34, brow=.9, feet=AP),
    # Red: the near (left) arm goes across the picture above the ball, sweeps down on our side of Gold and lets the chest turn
    b1_swing0=P(hip=(-.04, 0, .88), lean=.02, tw=.45, hands=two((.16, .46, 1.62), (.16, -.28, .96)), feet=two((.28, .13, 0), (-.34, -.13, 0)), brow=-.9),
    b1_swat=P(hip=(.04, 0, .87), lean=.20, tw=-.35, hands=two((.77, .24, 1.213), (-.10, -.32, .98)), feet=two((.28, .13, 0), (-.34, -.13, 0)), brow=-.9),
    b1_thru=P(hip=(.05, 0, .85), lean=.26, tw=-.50, hands=two((.44, .50, .90), (-.16, -.30, 1.04)), feet=two((.28, .13, 0), (-.34, -.13, 0)), brow=-.7),
    b1_smug=P(lean=-.10, curl=-.6, hands=sym(.0, .30, .88), feet=WIDE_, nod=-.08, brow=-.35),
    b1_talk=P(lean=-.08, curl=-.5, tw=-.20, hands=two((.0, .30, .88), (.14, -.42, 1.12)), el=[(-.9, .3, -.3), (-.4, .6, -.8)], feet=WIDE_, nod=-.06, brow=-.45),
    b1_wind=P(lean=-.05, curl=-.4, tw=.05, hands=two((.0, .30, .88), (.34, -.14, 1.16)), el=[(-.9, .3, -.3), (-.4, .7, -.7)], feet=WIDE_, nod=-.04, brow=-.45),
    b1_shoo=P(lean=-.10, curl=-.6, tw=-.35, hands=two((.0, .30, .88), (.22, -.62, 1.16)), el=[(-.9, .3, -.3), (-.4, .6, -.8)], feet=WIDE_, nod=-.10, brow=-.5),
    # Blue
    b1_near=P(lean=.02, curl=.2, hands=sym(.04, .21, .82), feet=AP, brow=.5),
    b1_over=P(lean=.02, curl=.35, hands=sym(.03, .22, .82), feet=AP, nod=.06, brow=1.1),
)
b1_fast = A.FAST.update({"b1_swat", "b1_thru", "b1_jolt", "b1_shoo", "b1_dart"})
# ---- b11
b11_sit = [(.54, .20, 0), (.42, -.18, 0)]
b11_me = [(-.9, .3, -.3), (-.2, .9, -.3)]
POSES_7_ = dict(
    # Gold: the shooting hand stays up, comes down, he looks at it, then the back gets long
    b11_up=P(hip=(-.01, 0, .92), lean=.02, hands=[(.22, .22, 1.50), (.42, -.10, 1.74)], el=[(.20, .60, -.75), (.45, .25, -.85)], feet=[(-.05, .17, 0), (.08, -.16, 0)], nod=-.20, brow=.6),
    b11_hand=P(hip=(-.03, 0, .90), lean=.03, curl=.5, hands=[(.08, .20, .84), (.32, -.08, 1.16)], el=[(-.9, .3, -.3), (-.35, .5, -.8)], feet=[(-.05, .17, 0), (.08, -.16, 0)], nod=.34, brow=.9),
    b11_tall=P(lean=.0, curl=-.3, hands=sym(.05, .19, .80), feet=AP, nod=-.05, brow=.3),
    b11_ask=P(hip=(.02, 0, .905), lean=.10, hands=sym(.34, .33, 1.10), feet=A.STEP, brow=1., tilt=.05),
    b11_ask2=P(hip=(-.01, 0, .915), lean=.02, hands=sym(.27, .42, 1.17), feet=A.STEP, brow=1.15, tilt=.10),
    b11_whyme=P(hip=(-.02, 0, .91), lean=.03, curl=.3, hands=[(.08, .20, .84), (.17, .0, 1.20)], el=b11_me, feet=A.STEP, brow=1.3, tilt=.12, wide=1.15),
    # Purple: the right hand pulls the band straight, twice
    b11_tug=P(lean=.02, curl=.1, hands=[(.33, .0, 1.13), (.25, -.05, 1.17)], nod=.30),
    b11_away=P(lean=.0, curl=.1, hands=sym(.04, .20, .81), feet=AP, nod=.05, brow=.2),
    # Red sinks into himself, Blue shifts his weight and does not know where to go
    b11_sad=P(hip=(-.05, 0, .15), feet=b11_sit, hands=[(.24, .24, .42), (.16, -.24, .40)], lean=.12, curl=1.2, nod=.45, brow=1.),
    b11_lost=P(hip=(-.02, .04, .90), lean=.08, curl=.8, side=.05, nod=.30, hands=[(.06, .19, .80), (.10, -.16, .86)], brow=.9))
b11_lows = A.LOW.update({"b11_sad"})
b11_R = [(-1, "r_sit", *RSIT), (.40, "b11_sad", *RSIT, .60)]
# ---- b9
POSES_8_ = dict(
    # Gold: the hand goes down with the ball and comes up with it
    b9_Lp=P(hip=(-.06, 0, .75), lean=.40, hands=[(.31, .27, .73), (.28, -.28, .97)], feet=[(-.18, .20, 0), (.20, -.20, 0)], nod=-.32, brow=-.6),
    b9_Rp=P(hip=(-.06, 0, .75), lean=.40, hands=[(.28, .28, .97), (.31, -.27, .73)], feet=[(.20, .20, 0), (-.18, -.20, 0)], nod=-.32, brow=-.6),
    b9_sell=P(hip=(-.04, .10, .70), lean=.36, side=.24, hands=[(.30, .36, .80), (.30, -.22, 1.02)], feet=[(.06, .36, 0), (-.04, -.24, 0)], nod=-.25, yaw=.35, brow=-.7),   # everything says: I go left
    b9_go=P(hip=(-.02, -.08, .70), lean=.42, side=-.22, hands=[(.32, .16, .96), (.34, -.22, .80)], feet=[(-.06, .28, 0), (.12, -.30, 0)], nod=-.30, yaw=-.25, brow=-.8),
    b9_load=P(hip=(-.03, .04, .84), lean=.10, hands=[(.24, .19, 1.02), (.30, -.15, 1.00)], feet=[(-.18, .13, 0), (.30, -.14, .34)], toe=(0., -.25), nod=-.10, brow=-.7),   # knee up, then the foot comes down
    b9_deep=P(hip=(-.15, .02, .58), lean=.44, hands=[(.25, .20, .86), (.31, -.16, .81)], feet=[(-.26, .14, .02), (.40, -.14, 0)], toe=(.7, 0), nod=-.45, brow=-.8),
    # Red
    b9_wide=P(hip=(-.05, 0, .74), lean=.30, hands=sym(.24, .60, 1.26), feet=[(.10, .30, 0), (-.06, -.30, 0)], nod=-.24, brow=-.9),
    b9_turn=P(hip=(-.04, .02, .72), lean=.10, side=.26, hands=[(.42, .32, 1.52), (-.34, -.36, 1.14)], feet=[(.06, .30, 0), (-.04, -.30, 0)], tw=.3, brow=1.1, wide=1.2))
b9_on = (SMO.BUSY.update({"b9_Lp", "b9_Rp", "b9_sell", "b9_go"}), A.FAST.update({"b9_Lp", "b9_Rp", "b9_go"}))
def b9_pump(up, down, xyd, t0, per, n): return [k for i in range(n) for k in ((round(t0 + i * per, 3), down, *xyd, .12), (round(t0 + i * per + .17, 3), up, *xyd, .16))]
b9_G = (GC[0], GC[1], -12)
b9_E = (.52, -.72, -6)
# ---- b12
b12_C, b12_A = (-.80, -2.50, .80), (-.36, -.34, .70)
b12_N = add(b12_C, (.031, .152, -.007))
b12_HN = (-.72, -2.15, .72)   # far enough behind the band that no finger goes through it
b12_W, b12_K = wrist(p_, "c_give", .62), wrist(p_, "c_give", .62, back=0.)
b12_f = tuple((q - w) / math.dist(b12_K, b12_W) for q, w in zip(b12_K, b12_W))
b12_deg = math.degrees(math.atan2(-b12_f[0], b12_f[1]))
b12_S = add(b12_W, tuple(.155 * q for q in b12_f))
def b12_g(p):
    """a point of the world as small Gold's own hand numbers"""
    return tuple(q / .62 for q in rot((p[0] - g_[0], p[1] - g_[1], p[2]), -g_[2]))
def b12_two(c, lo, up): return [b12_g(add(c, up)), b12_g(add(c, lo))]
b12_lo, b12_hi = (-.092, -.012, -.082), (-.092, .035, .078)
POSES_9_ = dict(
    b12_shy2=P(hip=(-.04, 0, .84), lean=.20, curl=1.3, nod=.42, hands=[(.13, .07, .86), (.15, -.07, .85)], feet=[(-.03, .07, 0), (.05, -.09, 0)], brow=1.),
    b12_on0=P(hip=(-.03, 0, .86), lean=.24, hands=b12_two(b12_S, b12_lo, b12_hi), nod=.30, brow=.1),
    b12_on1=P(hip=(.01, 0, .86), lean=.30, hands=b12_two(b12_W, b12_lo, b12_hi), nod=.32, brow=.1),
    b12_pull=P(hip=(-.03, 0, .86), lean=.24, hands=b12_two(b12_W, (-.118, -.020, -.098), (-.118, .040, .098)), nod=.32, brow=-.2),
    b12_knot=P(hip=(.01, 0, .86), lean=.30, hands=b12_two(b12_W, (-.055, -.055, .070), (-.050, .045, .072)), nod=.34, brow=.0),
    b12_tug=P(hip=(-.03, 0, .86), lean=.24, hands=b12_two(b12_W, (-.095, -.075, .082), (-.090, .080, .095)), nod=.34, brow=-.2),
    b12_off=P(hip=(-.03, 0, .87), lean=.14, hands=b12_two(b12_W, (-.20, -.05, -.045), (-.19, .07, -.005)), nod=.24, brow=.4),
    b12_new=P(lean=.02, curl=.2, hands=[(.40, .05, 1.10), (.08, -.17, .80)], nod=.25, brow=.9))
# ---- b7
b7_K = 1.08
b7_V = 4.2
def b7_far(t, t0, T, D, a, b):
    """how far a runner has come t seconds into the scene (the same sums as the engine): a, b = seconds to speed up and to slow down"""
    u = clamp(t - t0, 0, T); v = D / (T - a / 2 - b / 2)
    return v * u * u / (2 * a) if a and u < a else v * (u - a / 2) if u < T - b else D - v * (T - u) ** 2 / (2 * b) if b else v * (u - a / 2)
def b7_steps(D, T): v = D / T / b7_K; return max(1, round(D / (clamp(v * .31 * 1.08, .78, 1.34) * b7_K)))
def b7_hand(x, y, t, tc, per):
    """right hand on the ball: highest when the ball arrives (tc), then it follows it down"""
    c = math.cos(2 * math.pi * (t - tc) / per); return (x + (.37 + .03 * c) * b7_K, y - .27 * b7_K, (.875 + .06 * c) * b7_K)
def b7_lead(f, i0, i1): return [(i / 30, i / 30, "R", f(i / 30 - .02)) for i in range(i0, i1)]
b7_T, b7_D = 2.9, b7_V * (2.9 - .32)
b7_L = b7_D / b7_steps(b7_D, b7_T)
b7_PER = 2 * b7_L / b7_V
b7_TC = -.80 + 1.28 * b7_L / b7_V
def b7_run(x, y):
    """act keys and cling of Purple who is at x when the scene begins"""
    x0 = x - b7_V * .80; return dict(act=[(-1, "b7_sprint", x0, y, 0), (-.95, "b7_sprint", x0 + b7_D, y, 0, b7_T)], cling=b7_lead(lambda t: b7_hand(x0 + b7_far(t, -.95, b7_T, b7_D, .30, .34), y, t, b7_TC, b7_PER), -4, 48))
def b7_splash(x, y, n=7):
    """a little water at every foot that comes down"""
    x0 = x - b7_V * .80; return [dict(k="drops", t=round(-.80 + (j - .24) * b7_L / b7_V, 3), at=(round(x0 + j * b7_L + .10, 3), y, .02), n=n, size=.45) for j in range(1, 10) if 0 < -.80 + (j - .24) * b7_L / b7_V < 1.3]
b7_DRIVE, b7_TRAIL = b7_run(-4.2, .20), b7_run(-.95, .35)
b7_SMOKE = dict(k="smoke", who="P", t=-1, n=60, a=.66, col="#4b3bc4", col2="#7a4ff0")
b7_TS = 1.836
b7_DS = b7_V * (b7_TS - .32)
b7_XA = PS[0] - b7_DS
b7_TG = .55
def b7_sx(t): return b7_XA + b7_far(t, -1.08, b7_TS, b7_DS, .30, .34)
def b7_ballc(t):
    """middle of the ball from the moment it is in the hands: down with the weight, then up to the chest"""
    u = ss((t - b7_TG) / .17); w = ss((t - .74) / .24); return (b7_sx(t) + mix(.40, mix(.29, .30, w), u) * b7_K, PS[1] + mix(-.27, 0, u) * b7_K, (mix(.935 - .167, 1.0, u) + .20 * w) * b7_K)
def b7_gather(t, i):
    x, y, z = b7_ballc(t); u = ss((t - b7_TG) / .15); return (x, y + .178, z) if i == 0 else (x, y - .178 * math.sin(u * math.pi / 2), z + .18 * math.cos(u * math.pi / 2))
b7_STOPC = b7_lead(lambda t: b7_hand(b7_sx(t), PS[1], t, b7_TG, .56) if t < b7_TG else b7_gather(t, 1), -4, 31) + [(i / 30, i / 30, "L", b7_gather(max(i / 30 - .02, b7_TG), 0)) for i in range(16, 31)]
POSES_10_ = dict(
    b7_sprint=P(hip=(-.02, 0, .87), lean=.13, hands=sym(.20, .22, 1.0), nod=-.12, brow=-.6),
    b7_low=P(hip=(-.10, 0, .76), lean=.26, hands=sym(.28, .30, 1.0), feet=two((.12, .26, 0), (-.08, -.26, 0)), nod=-.15, brow=-.6),
    b7_tuck=P(hip=(-.08, 0, .76), lean=.26, hands=sym(.36, .165, 1.02), feet=two((.22, .13, 0), (-.24, -.13, 0)), nod=-.20, brow=-.6),
    b7_go=P(hip=(.08, 0, .80), lean=.36, hands=sym(.44, .165, .98), feet=two((.36, .11, 0), (-.36, -.11, 0)), toe=(0, .7), nod=-.30, brow=-.6),
    b7_rgrab=P(hip=(.03, 0, .84), lean=.26, hands=sym(.54, .15, 1.20), feet=two((.24, .15, 0), (-.20, -.17, 0)), nod=-.10, brow=.2),
    b7_rempty=P(hip=(-.04, 0, .87), lean=-.04, curl=.2, hands=sym(.24, .46, 1.10), feet=two((.24, .15, 0), (-.20, -.17, 0)), nod=.12, brow=1.2, wide=1.3),
    b7_oops=P(hip=(-.06, 0, .87), lean=-.10, curl=.3, hands=sym(.20, .38, 1.12), feet=two((.27, .10, 0), (-.27, -.10, 0)), brow=1.3, wide=1.35),
    b7_hold=P(hip=(-.02, 0, .87), lean=.06, hands=sym(.33, .165, 1.08), feet=two((.02, .19, 0), (-.02, -.19, 0)), nod=.12, brow=-.2),
    b7_brake=P(hip=(-.06, 0, .78), lean=.22, hands=sym(.30, .165, 1.02), feet=two((.24, .15, 0), (-.12, -.15, 0)), nod=-.05, brow=-.3))
# ---- b14
b14_el = [(-.5, .5, -.8), (-.9, .3, -.3)]
b14_PP = (.74, .24, 212)
b14_PK = (1.20, -.12, 183)
POSES_11_ = dict(
    b14_arm=P(lean=-.02, hands=[(.53, .05, 1.00), (.04, -.20, .80)], tilt=.12, nod=.04, brow=.4),
    b14_arm2=P(lean=-.02, hands=[(.26, .12, .95), (.04, -.20, .80)], tilt=.10, nod=.02, brow=.4),
    # Gold: bent to the band, then the breath of the one who understands, then the open hands
    b14_band=P(hip=(-.01, 0, .905), lean=.12, curl=.35, hands=sym(.14, .19, .90), nod=.32, brow=.45),
    b14_lean=P(hip=(.01, 0, .90), lean=.15, curl=.30, hands=sym(.17, .19, .92), nod=.34, brow=.25),
    b14_spark=P(hip=(-.02, 0, .925), lean=-.03, curl=-.1, hands=sym(.20, .19, .96), nod=.02, brow=1.35, wide=1.32),
    b14_open=P(hip=(0, 0, .915), lean=.03, curl=-.2, hands=sym(.34, .21, 1.09), nod=-.05, brow=.85, wide=1.18),
    # Gold in the last picture: he sees Purple, gets ready, then exactly g_end
    b14_sees=P(hip=(-.02, 0, .905), lean=.03, curl=.1, hands=sym(.27, .18, 1.00), nod=.02, brow=.5, feet=AP),
    b14_ready=P(hip=(-.03, 0, .885), lean=.07, curl=.1, hands=sym(.29, .20, 1.02), nod=.0, brow=.8, wide=1.15, feet=AP),
    # Purple: a small playful toss, back with the arm, a soft push
    b14_hold=P(lean=.02, hands=[(.36, .06, .92), (.05, -.20, .80)], el=b14_el, nod=.12, brow=.2),
    b14_dip=P(hip=(-.02, 0, .895), lean=.05, hands=[(.36, .06, .88), (.05, -.20, .80)], el=b14_el, nod=.10, brow=.3),
    b14_wind=P(hip=(-.05, 0, .875), lean=-.02, hands=[(.28, .10, .90), (.07, -.21, .82)], el=b14_el, nod=.04, brow=.4),
    b14_push=P(hip=(.04, 0, .90), lean=.14, hands=[(.56, .06, 1.06), (.02, -.21, .81)], el=b14_el, nod=.04, brow=.35),
    b14_after=P(hip=(.03, 0, .905), lean=.10, hands=[(.53, .05, 1.10), (.03, -.21, .81)], el=b14_el, nod=.0, brow=.5))
# ---- b6
POSES_12_ = dict(
    # Red, turned to us: head back and belly out, then he folds over, one hand on his belly, the far one points at Gold, so his face stays free
    b6_ha=P(hip=(.03, 0, .90), lean=-.36, curl=-.6, nod=-.25, hands=sym(.17, .16, 1.04), feet=WIDE_, brow=.8),
    b6_point=P(hip=(-.12, 0, .81), lean=.32, curl=.4, nod=-.20, hands=[(.27, .13, .98), (.50, -.52, 1.30)], feet=WIDE_, brow=.6),
    b6_point2=P(hip=(-.14, 0, .75), lean=.50, curl=.6, nod=-.30, hands=[(.31, .13, .88), (.54, -.52, 1.16)], feet=WIDE_, brow=.7),
    # Gold: the throwing hands are still up, sink, and he turns away
    b6_stare=P(hip=(-.02, 0, .905), lean=-.06, hands=[(.14, .30, 1.20), (.36, -.29, 1.36)], feet=AP, nod=-.18, brow=1.1, wide=1.2),
    b6_sink=P(hip=(-.04, 0, .89), lean=.10, curl=.7, hands=[(.10, .22, .86), (.14, -.24, .88)], feet=AP, nod=.0, brow=1.),
    b6_away=P(hip=(-.04, 0, .885), lean=.15, curl=1., hands=sym(.08, .18, .79), nod=.14, brow=1.1),
    b6_want=P(hip=(.02, 0, .90), lean=.10, curl=.8, hands=sym(.10, .18, .80), nod=.05, brow=.9),
    # Blue in the air and landing
    b6_down=P(hip=(-.02, 0, .92), lean=.12, hands=sym(.47, .165, 1.55), feet=[(.06, .12, .06), (-.14, -.12, .16)], toe=(.5, .6), nod=-.10, brow=-.5),
    b6_land=P(hip=(-.14, 0, .62), lean=.46, hands=sym(.40, .165, .92), feet=WIDE_, nod=-.35, brow=-.4),
    b6_look=P(hip=(-.04, 0, .84), lean=.12, hands=sym(.32, .165, 1.10), feet=WIDE_, nod=-.10, brow=-.3))
b6_on = (A.AIRY.update({"b6_down"}), A.FAST.update({"b6_ha", "b6_point", "b6_point2", "b6_land"}))
b6_R = (2.0, -.95, 224)
b6_fall = [(0, .50), *[(round(.04 + .04 * i, 2), round(.50 - 4.9 * (.04 * i) ** 2, 4)) for i in range(1, 8)], (.36, 0.)]
# ---- b4
POSES_13_ = dict(
    # Gold: left hand stays on the strap. The elbow of the right arm goes out in front, so that the finger comes back to his own chest
    b4_stare=P(hip=(-.03, 0, .91), lean=-.05, curl=.2, hands=two((.10, .15, 1.16), (.08, -.20, .84)), brow=1.3, wide=1.3, feet=AP),
    b4_back=P(hip=(-.02, .02, .90), lean=.03, curl=.3, tw=.45, hands=two((.10, .15, 1.16), (.16, -.22, .90)), brow=1., wide=1.2, feet=two((-.06, .17, 0), (.08, -.17, 0))),
    b4_me=P(hip=(-.02, 0, .905), lean=.05, curl=.4, hands=two((.08, .25, .84), (.21, -.13, 1.23)), el=[(-.7, .5, -.5), (.6, 1., -.5)], nod=.04, tilt=.10, brow=1.5, wide=1.3, feet=AP),
    b4_me2=P(hip=(-.01, 0, .90), lean=.10, curl=.4, hands=two((.14, .28, .88), (.19, -.12, 1.21)), el=[(-.7, .5, -.5), (.6, 1., -.5)], nod=-.02, tilt=.14, brow=1.6, wide=1.3, feet=AP),
    # Red and Blue: shoulder against shoulder. side: + is to his own left
    b4_rbump=P(hip=(0, .07, .895), lean=.02, side=.17, curl=-.3, hands=two((-.04, .20, .84), (.06, -.34, .92)), feet=WIDE_, brow=-.3),
    b4_rcool=P(hip=(0, .02, .91), lean=-.09, side=.04, curl=-.6, nod=-.08, hands=two((-.02, .22, .86), (.02, -.30, .90)), feet=WIDE_, brow=-.4),
    b4_bready=P(hip=(0, -.03, .91), lean=.0, side=-.07, hands=two((.02, .24, .84), (-.02, -.20, .84)), feet=AP, brow=.1),
    b4_bbump=P(hip=(0, .07, .90), lean=.03, side=.13, hands=two((.08, .36, .96), (-.02, -.20, .86)), feet=AP, brow=.4),
    b4_bcool=P(hip=(0, -.01, .915), lean=-.07, curl=-.5, side=-.03, nod=-.05, hands=two((.0, .27, .88), (-.02, -.21, .85)), feet=AP, brow=-.1),
    # Purple: the right hand comes across the body and flings the cloth out to his right, to our left
    b4_wind0=P(hip=(-.01, .03, .89), lean=.05, tw=.45, hands=two((-.22, .27, .92), (.30, .20, 1.10)), feet=two((-.02, .22, 0), (.06, -.22, 0)), brow=-.1),
    b4_wind=P(hip=(-.02, .07, .86), lean=.09, side=.06, tw=.65, hands=two((-.26, .24, .94), (.24, .31, 1.12)), feet=two((-.02, .22, 0), (.06, -.22, 0)), brow=-.2),
    b4_fling=P(hip=(.03, -.07, .89), lean=.08, side=-.09, tw=-.45, hands=two((-.10, .30, .92), (.30, -.52, 1.42)), feet=two((-.02, .22, 0), (.06, -.22, 0)), brow=-.2),
    b4_after=P(hip=(.02, -.05, .90), lean=.03, side=-.05, tw=-.38, hands=two((-.04, .25, .86), (.22, -.55, 1.30)), feet=two((-.02, .22, 0), (.06, -.22, 0))),
)
b4_fast = A.FAST.update({"b4_fling", "b4_bbump"})
def b4_m(x, y, z, a=0., b=0., c=0.): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(a), 4, "Z") @ Matrix.Rotation(b, 4, "X") @ Matrix.Rotation(c, 4, "Y")
b4_grip = b4_m(0, .17, -.33, 90)
# ---- r1b
r1b_P = (.95, .78)
# ---- r1e
POSES_14_ = dict(
    # Purple under the ball: a small sink, then the whole body goes up after it, hands half open in front of the chest
    r1e_sink=P(hip=(-.05, 0, .83), lean=.14, curl=.2, hands=sym(.20, .27, .92), feet=A.STEP, nod=-.20, brow=.3),
    r1e_rise=P(hip=(.04, 0, .915), lean=-.06, curl=-.3, hands=sym(.36, .22, 1.24), el=[(-.35, .30, -.9), (-.35, .30, -.9)], feet=A.STEP, nod=-.35, brow=.6, wide=1.15),
    r1e_rise2=P(hip=(.05, 0, .92), lean=-.10, curl=-.4, hands=sym(.38, .20, 1.40), el=[(-.35, .30, -.9), (-.35, .30, -.9)], feet=A.STEP, nod=-.40, brow=.7, wide=1.2),
    # Blue: the head comes up, the back gives way, the open hands go out: he cannot do anything any more
    r1e_up=P(hip=(-.02, 0, .91), lean=-.05, curl=.1, hands=sym(.18, .28, .98), feet=AP, nod=-.25, brow=1.),
    r1e_help=P(hip=(-.07, 0, .87), lean=-.12, curl=.1, hands=sym(.28, .42, 1.22), feet=AP, nod=-.35, brow=1.2, wide=1.2))
# ---- r1a
POSES_15_ = dict(
    # band: he has turned to Gold, the left hand comes a little forward, so the wrist stands free in front of the court
    r1a_hang=P(hands=[(.43, .25, .89),(-.12, -.22, .82)], feet=[(.03, .10, 0), (-.03, -.10, 0)]),
    r1a_fist=P(hands=[(.42, .25, .93),(-.12, -.22, .82)], feet=[(.03, .10, 0), (-.03, -.10, 0)]),
    # gate: the right hand goes out to the gate in front of him, then everything stops
    r1a_reach=P(hip=(.02, 0, .90), lean=.15, curl=.5, nod=.10, hands=[(.16, .12, 1.18), (.62, .04, 1.33)], feet=[(-.16, .10, 0), (.17, -.10, 0)], brow=.6),
    r1a_froze=P(hip=(-.02, 0, .905), lean=.01, curl=.2, nod=-.04, yaw=.20, hands=[(.15, .12, 1.18), (.54, .02, 1.30)], feet=[(-.16, .10, 0), (.17, -.10, 0)], brow=1., wide=1.25))
# ---- r2 (review 2026-12-26)
r2_top, r2_bot = (-.085, .030, .075), (-.085, .015, -.078)   # finger and thumb on the upper and on the lower edge of the band
POSES_16_ = dict(
    # pick: Red shows on himself before the hand goes out
    r2_chest=P(hip=(.0, 0, .915), lean=-.12, curl=-.6, nod=-.08, hands=[(-.02, .30, .88), (.16, -.02, 1.22)], el=[(-.7, .7, -.3), (-.2, .9, -.3)], feet=WIDE_, brow=-.3),
    # throw: the jersey hangs from the right fist, far away from the body, from the first picture to the throw
    r2_held=P(hip=(-.01, 0, .905), lean=.02, tw=-.15, hands=[(-.06, .25, .86), (.36, -.44, 1.36)], feet=two((-.02, .22, 0), (.06, -.22, 0)), brow=-.1),
    r2_dip=P(hip=(-.04, .04, .85), lean=.08, tw=.15, hands=[(-.14, .27, .90), (.30, -.38, 1.12)], feet=two((-.02, .22, 0), (.06, -.22, 0)), brow=-.2),
    # jersey: the same arm is still out toward us, the weight on the front foot
    r2_out=P(hip=(.05, 0, .875), lean=.14, tw=.25, hands=[(-.08, .25, .88), (.38, -.50, 1.46)], feet=A.STEP, brow=-.1),
    # rush: more upright, so that knees and arms have room
    r2_rush=P(hip=(-.02, 0, .85), lean=.20, hands=sym(.24, .26, 1.04), feet=WIDE_, nod=-.18, brow=-.85),
    # crowd: he understands, then both arms go up, then he is quiet again
    r2_sees=P(hip=(-.03, 0, .90), lean=-.06, curl=.1, hands=[(.14, .28, 1.08), (.10, -.33, 1.02)], feet=AP, nod=-.04, brow=1.5, wide=1.35),   # hands low, so that nothing is in front of the face
    r2_calm=P(lean=.0, curl=-.3, hands=sym(-.05, .24, .84), feet=AP, nod=-.05, brow=.3),
    r2_give=P(lean=.06, curl=.3, hands=two((.40, .06, 1.06), (-.12, -.20, .82)), nod=.25, brow=.7), r2_new=P(lean=.02, curl=.2, hands=[(.40, .05, 1.10), (-.12, -.20, .82)], nod=.25, brow=.9),
    # taps3, team, worn: his far hand is behind the hip, in front of the hips it looked like a lump
    r2_shy=P(hip=(-.03, 0, .90), lean=.14, curl=1.1, nod=.35, hands=two((.20, .09, .92), (-.12, -.20, .82)), brow=.9), r2_peek=P(hip=(-.03, 0, .90), lean=.10, curl=.8, nod=.05, hands=[(.22, .08, .95), (-.12, -.20, .82)], brow=1.),
    r2_sink=P(hip=(-.05, 0, .84), lean=.20, curl=1., nod=.10, hands=[(.24, .07, .96), (-.14, -.20, .78)], brow=.8), r2_tall=P(lean=-.04, curl=-.3, hands=two((.30, -.04, 1.16), (-.14, -.20, .82)), nod=.10, brow=.4),
    r2_look=P(lean=.02, curl=.2, hands=two((.30, -.04, 1.16), (-.16, -.20, .82)), nod=.42), r2_show=P(lean=-.01, hands=two((.30, -.04, 1.16), (-.16, -.20, .82)), nod=.10, brow=.3),
    r2_joy=P(hip=(.0, 0, .925), lean=-.09, curl=-.4, hands=[(.10, .36, 1.74), (.12, -.36, 1.76)], feet=AP, nod=-.10, brow=1.1, wide=1.15),
    # tie: one hand over the wrist and one under it, both behind the band seen from us
    r2_on0=P(hip=(-.03, 0, .86), lean=.24, hands=b12_two(b12_S, r2_bot, r2_top), nod=.30, brow=.1),
    r2_on1=P(hip=(.01, 0, .86), lean=.30, hands=b12_two(b12_W, r2_bot, r2_top), nod=.32, brow=.1),
    # the near hand stays UNDER the wrist the whole time, so that no forearm crosses the band; the far hand on top does the tying
    r2_knot=P(hip=(.01, 0, .86), lean=.30, hands=b12_two(b12_W, (-.075, .010, -.088), (-.040, .045, .085)), nod=.34, brow=.0),
    r2_tug=P(hip=(-.03, 0, .86), lean=.24, hands=b12_two(b12_W, (-.095, .005, -.098), (-.085, .065, .130)), nod=.34, brow=-.2),
    # knock: a low push, the ball stays at the height of the belly
    r2_wind=P(hip=(-.05, 0, .87), lean=-.02, hands=[(.28, .10, .84), (.07, -.21, .82)], el=b14_el, nod=.04, brow=.4),
    r2_push=P(hip=(.04, 0, .89), lean=.16, hands=[(.56, .06, .86), (.02, -.21, .81)], el=b14_el, nod=.04, brow=.35),
    r2_after=P(hip=(.03, 0, .90), lean=.10, hands=[(.53, .05, .95), (.03, -.21, .81)], el=b14_el, nod=.0, brow=.5))
A.FAST.update({"r2_push", "r2_joy"})
r2_grip = b4_m(0, -.17, -.33, 90)   # the fist holds the near shoulder strap
r2_GIFT = (.015, -.47, .99)   # between his open hands
r1a_P = (-2.10, 2.2, -68)
r1a_W = (-1.71, 1.87, .99)
r1a_S = (-4.93, 3.15)
SHOTS = [
    sh(0.0, "open", "court", hold(*CAM0, "low and still: the ball does the moving, straight at us"),
       dict(G=[(-1, "g_shock", *G_O, -90), (.0, "b1_jolt", *G_O, -90, .08), (.12, "b1_rock", *G_O, -90, .18), (.38, "b1_empty", *G_O, -90, .26)],
            R=[(-1, "b1_swing0", .72, .22, 200), (-.24, "b1_swat", .72, .22, 200, .12), (.02, "b1_thru", .72, .22, 203, .14), (.22, "b1_smug", .59, .50, 262, .40)],
            B=[(-1, "b1_near", .44, 1.05, 215), (.08, "b1_near", .40, 1.22, 30, .46)], P=[(-1, "p_still", -1.10, 3.3, 100)]),
       ball=[(-1, BALL0), (0, (-.42, -2.0, .86), .55, .03)], ballspin=[(-.7, -1.1), (.7, 1.1)], fingers=F("G", on=None, k=.15) + F("R", "L", on=None, k=.08),
       eyes=dict(G=[(-1, (.1, -1.2, 1.2)), (.36, (0, -.75, 1.05))], B=[(-1, "G"), (.10, (4., 2., 1.5))], R=[(-1, (.05, -.5, 1.2)), (.24, (.45, -1.5, 1.45))]),
       hit=[.03], hitk=.4, fx=[MIST, dict(k="drops", t=0, at=(.05, -.45, 1.02), n=12, size=.32, dur=.45)], focus="G", fstop=11.),
    sh(beat(1), "shock", "court", push((.10, -1.02, 1.55), (.01, -.10, 1.575), 58, "the hurt is the subject, nothing else", to=((.12, -.90, 1.58), (.05, -.10, 1.59), 60), t=(.0, .75)),
       dict(G=[(-1, "b1_sees", *G_O, -90), (.05, "b1_wide", *G_O, -90, .16), (.70, "b1_dart", *G_O, -90, .08), (.98, "b1_sink", *G_O, -90, .40)]),
       eyes=dict(G=[(0, (.03, -1., 1.35)), (.05, "camera"), (.80, (.50, -1.25, 1.52))]), focus="G", fstop=3.2, fx=[MIST]),
    sh(beat(3), "back", "court", push((.35, -1.55, 1.35), (1.42, 1.25, 1.20), 38, "one look back is all Gold gets, and we go on with them", to=((.72, -1.55, 1.35), (1.92, 1.25, 1.20), 38), ease=(.1, .1), hand=.1),
       dict(B=go("b1_over", .35, 1.14, 1.85, 1.32, 8, -.6, .85), R=go("r_proud", .98, .92, 2.62, 1.12, 8, -.66, .85)), eyes=dict(B=[(-1, (0, 0, 1.5)), (.38, (5, 1.7, 1.5))]), focus="B", fstop=4., fx=[MIST]),
    sh(bar(1), "away", "court", hold((-.95, -1.35, 1.45), (1.65, .75, 1.12), 28, "we are left behind together with Gold"),
       dict(G=[(-1, "b1_hang", *G_O, 25), (.76, "b1_drop", *G_O, 25, .60)],
            R=[(-1, "b1_talk", 1.80, .72, -102), (.22, "b1_wind", 1.80, .72, -102, .22), (.46, "b1_shoo", 1.80, .72, -102, .13), (.72, "b1_smug", 1.86, .76, -28, .22), (.92, "b1_smug", 3.30, 1.75, 34, 1.0)],
            B=go("b_join", .87, .44, 3.27, 2.76, 44, -1, 1.5)),   # as in the last picture he is on the left of Red, and he stays visible there while he leaves
       eyes=dict(R=[(-1, "G"), (1.12, (8, 3, 1.5))]), fingers=F("R", "R", on=None, k=[(0, .45), (.44, .5), (.56, .05), (.76, .1), (.92, .7)]) + F("R", "L", on=None, k=.65),
       mouth=dict(R=[(0, (.3, .1)), (.07, (.3, .7)), (.16, (.3, .25)), (.24, (.3, .8)), (.33, (.3, .2)), (.47, (.4, 1.)), (.64, (.4, .2)), (.78, (.2, .7)), (.90, (.2, .2)), (1.0, (.2, .7)), (1.10, (.3, .1)), (1.20, (.3, .8)), (1.36, (.4, 0.))]),
       focus="R", fstop=5.6, fx=[MIST]),
    sh(beat(6), "fetch", "court", travel([(0, (-1.62, -3.25, .46), (-.96, -.62, .90), 28), (.50, (-1.95, -3.10, .42), (-1.25, -.7, .88), 31), (1, (-1.95, -3.10, .42), (-1.25, -.7, .88), 32)], "low beside him: we go with him to the ball, he does not fight back"),
       dict(G=[(-1, "g_left2", -.33, -.20, 25), (-.06, "g_left2", b2_G[0], b2_G[1], -170, .56), (.46, "b2_pick", b2_G[0], b2_G[1], -170, .28), (.80, "b2_rise", b2_G[0], b2_G[1], -170, .20), (.98, "b2_hug", b2_G[0], b2_G[1], -170, .38)]),
       gait=dict(G="trudge"), ball=[(-1, (-1.48, -.775, .125)), (.716, ("G", "both"), .08)], fingers=F("G"), eyes=dict(G=[(-1, (-1.9, -.85, .1)), (1.08, (-1.75, -.85, .75))]),
       fx=[dict(k="ripple", t=-.3, at=(-1.48, -.775, 0), n=2, size=.6), dict(k="ripple", t=.73, at=(-1.48, -.775, 0), n=2, size=.8), dict(k="drops", t=.75, at=(-1.48, -.775, .08), n=18, size=.75), dict(k="drops", t=1.0, at=(-1.42, -.76, .62), n=5, size=.3), dict(k="drops", t=1.18, at=(-1.36, -.76, .82), n=4, size=.25), dict(k="ripple", t=1.27, at=(-1.38, -.78, 0), n=1, size=.35), MIST], focus="G", fstop=5.6),
    sh(bar(2), "taps", "court", hold((-2.0, -2.60, 1.30), (-1.22, 1.0, 1.10), 28, "tap and turning head are one picture: cause and effect"),
       dict(G=[(-1, "b2_up", *b2_G), (-.12, "b2_tap", *b2_G, .12), (.10, "b2_up", *b2_G, .15), (.27, "b2_tap", *b2_G, .11), (.47, "b2_up", *b2_G, .24), (.84, "b2_rest", *b2_G, .34)], P=[(-1, "b2_away", *b2_P), (.08, "b2_hark", *b2_P, .16), (.44, "b2_snap", *b2_P, .20)]),
       ball=[(-1, ("G", "onL"))], fingers=F("G"), fx=[dict(k="drops", t=.02, at=("G", "R"), n=6, size=.4), dict(k="drops", t=.38, at=("G", "R"), n=6, size=.4), MIST], focus="P", fstop=9.),
    sh(beat(10), "band", "court", push((2.70, -.12, 1.10), r1a_W, 220, "he wears something that does not fit him", by=.08),
       dict(P=[(-1, "r1a_hang", *r1a_P), (.24, "r1a_fist", *r1a_P, .22)]), fingers=[dict(who="P", hand="L", on=None, k=[(0, .10), (.10, .18), (.22, .10), (.44, .80)])], glow=[dict(at=(-1.15, 1.45, 1.35), k=.30, col="#ffc890")], focus=r1a_W, fstop=9.),
    sh(beat(11), "pack", "court", hold((-3.30, -.75, 1.05), (-2.98, 2.4, .90), 36, "still: he is packing up and nobody stops him"),
       dict(G=[(-1, "b2_hug", -2.70, 2.45, 186), (-.28, "g_down", -2.70, 2.45, 186, .30), (.05, "b2_grab", -2.70, 2.45, 186, .14), (.20, "b2_swing", -2.70, 2.45, 186, .20), (.40, "b2_strap", -2.98, 2.52, 174, .36)]),
       ball=[(-1, ("G", "both")), (.04, (-3.135, 2.405, .125), .04), (.08, (-3.72, 1.98, .125), 1.2)], ballspin=[(.08, 0), (1.28, -.9)], fingers=F("G", "R"),
       hold=dict(pack=[(-1, (-2.826, 2.075, .29, 186)), (.17, ("G", "hangL", Matrix.Translation((.20, 0, -.25))), .05), (.36, ("G", "back"), .18)]), eyes=dict(G=[(-1, (-3.3, 2.3, .1)), (.44, (-6., 3.2, 1.2))]), focus="G", fstop=5.6, fx=[MIST]),
    sh(bar(3), "gate", "court", travel([(0, (-2.15, -1.10, 1.40), (-3.50, 2.50, 1.12), 36), (.60, (-3.55, -.40, 1.40), (-5.10, 3.20, 1.14), 40), (1, (-3.62, -.10, 1.42), (-5.16, 3.28, 1.18), 41)], "we go with him and stop when he stops"),
       dict(G=[(-1, "b3_straps", -2.98, 2.52, 168), (-.20, "b3_straps", *r1a_S, 158, 1.02), (.74, "r1a_reach", *r1a_S, 152, .24), (1.00, "r1a_froze", *r1a_S, 152, .16)]),
       gait=dict(G="walk"), hold=dict(pack=[(-1, ("G", "back"))]), fingers=F("G", "R", on=None, k=[(0, .8), (.68, .8), (.90, .15), (1.02, .15), (1.25, .5)]), focus="G", fstop=5.6, fx=[MIST]),
    sh(beat(14), "pick", "court", hold((2.05, -3.7, 1.55), (2.05, 2.2, 1.36), 34, "wide: everybody waits for one name"),
       dict(R=[(-1, "r_proud", 2.30, 2.60, -90), (-.32, "r_proud", *b3_RP, -62, .90), (.48, "b3_open", *b3_RP, -58, .20), (.76, "r2_chest", *b3_RP, -46, .18), (1.06, "b3_offer", *b3_RP, -18, .28)], P=b3_walk(.14), B=[(-1, "b_join", .85, 1.95, -72), (.95, "r_proud", .85, 1.95, -50, .3)]),
       row=1, eyes=dict(R=[(0, (2.6, -3., 1.6)), (.85, "P")], B=[(0, (2.6, -3., 1.6)), (.35, "R"), (1.05, "P")]), fingers=F("R", "R", on=None, k=[(0, .65), (.45, .65), (.60, .12)]) + F("R", "L", on=None, k=[(0, .65), (.45, .65), (.60, .15), (.95, .5)]), focus="R", fstop=8., fx=[dict(MIST, n=9, a=.06)]),
    sh(bar(4), "pass", "court", travel([(0, (2.52, -2.25, 1.45), (2.50, 1.1, 1.30), 36), (1, (1.98, -2.25, 1.45), (1.96, 1.1, 1.30), 36)], "we go with Purple and leave Red's hand behind"),
       dict(R=[(-1, "b3_offer", *b3_RP, -18), (.30, "b3_air", *b3_RP, -18, .3)], P=b3_walk(.14 - (bar(4) - beat(14)))), row=1, eyes=dict(R=[(-1, "P")]), fingers=F("R", "R", on=None, k=.12), focus="R", fstop=7., fx=[MIST]),
    sh(beat(17), "him", "court", hold((1.89, -1.50, 1.50), (.006, .834, 1.28), 24.5, "the arm and the one it points at must be in one picture"),
       dict(P=[(-1.2, "p_still", 3.40, .85, 180), (-1, "p_still", *r1b_P, 168, 1.26), (.26, "b3_load", *r1b_P, 168, .18), (.44, "b3_point", *r1b_P, 158, .28), (.98, "b3_point2", *r1b_P, 158, .3)], G=[(-1, "b3_froze", *GATE, 92), (.95, "g_turn", *GATE, 55, .4)]),
       hold=dict(pack=[(-1, ("G", "back"))]), eyes=dict(P=[(.02, "G")]), fingers=[dict(who="P", hand="L", on=None, k=[0., 1., 1., 1.])], focus="G", fstop=9., fx=[MIST]),
    sh(beat(19), "behind", "court", hold((-4.45, .55, 1.42), (-5.74, 3.40, 1.20), 50, "still: the joke and the hurt are in his body"),
       dict(G=[(-1, "b4_stare", *GATE, -38), (.16, "b4_back", *GATE, 28, .24), (.62, "b4_stare", *GATE, -40, .24), (.84, "b4_me", *GATE, -40, .20), (1.10, "b4_me2", *GATE, -40, .16)]),
       hold=dict(pack=[(-1, ("G", "back"))]), eyes=dict(G=[(-1, (0, .6, 1.7)), (.14, (-6.2, 6.5, 1.3)), (.60, (0, .3, 1.65))]),
       fingers=[dict(who="G", hand="R", on=None, k=[[(0, .5), (.74, .5), (.92, .22)], [(0, .5), (.74, .5), (.92, 1.)], [(0, .5), (.74, .5), (.92, 1.)], [(0, .5), (.74, .5), (.92, 1.)]])], focus="G", fstop=4., fx=[MIST]),
    sh(beat(21), "sides", "court", hold((1.68, -1.95, 1.35), (2.38, 1.5, 1.17), 41, "two against one glance"),
       dict(R=[(-1, "r_proud", .95, 1.40, 12), (-.83, "r_proud", 1.98, 1.66, 12, .66), (-.19, "b4_rbump", 2.13, 1.62, 240, .24), (.18, "b4_rcool", 2.10, 1.62, 240, .26)],
            B=[(-1, "b_join", 2.66, 1.50, 188), (-.23, "b4_bready", 2.65, 1.50, 240, .24), (.03, "b4_bbump", 2.69, 1.49, 240, .10), (.22, "b4_bcool", 2.66, 1.50, 240, .24)]),
       hit=[.03], hitk=.28, eyes=dict(B=[(-1, "R"), (.30, (-2.4, -.2, 1.45))], R=[(-1, "B"), (.18, (-2.4, -.2, 1.45))]), focus="R", fstop=5.6, fx=[MIST]),
    sh(beat(22), "throw", "court", hold((-.62, -2.80, 1.25), (-.12, .6, 1.20), 34, "one short throw and he belongs somewhere"),
       dict(P=[(-1, "r2_held", 0, .60, 228), (.02, "r2_dip", 0, .60, 236, .20), (.22, "b4_fling", 0, .60, 222, .14), (.42, "b4_after", 0, .60, 219, .26)]),
       hold=dict(shirt=[(-1, ("P", "hangR", r2_grip)), (.32, (-3.0, 1.2, 1.62, 12), .80, .16)]), eyes=dict(P=[(-1, (-4., 0., 1.5))]), glow=[dict(at=(-1.0, -.75, 1.55), k=.30, col="#ffe2c8")], fingers=F("P", "R", on=None, k=[(0, .95), (.30, .95), (.38, .1)]), focus="P", fstop=5.6, fx=[MIST]),
    sh(beat(23), "jersey", "court", hold((-3.65, 1.55, 1.45), (0, .60, 1.35), 34, "the cloth comes to us until there is nothing else"),
       dict(P=[(-1, "r2_out", 0, .60, 163), (.20, "p_still", 0, .60, 163, .42)]), eyes=dict(P=[(-1, "camera")]), fingers=F("P", "R", on=None, k=.12),
       hold=dict(shirt=[(-1, ("P", "back", b4_m(.95, -.42, -.02, -45, .55, .60))), (0, (-3.25, 1.445, 1.46, 75.4), .58, .10)]), focus=[(0, "P"), (.25, (-2.2, 1.2, 1.5)), (.55, (-3.25, 1.445, 1.44))], fstop=8., fx=[MIST],
       glow=[dict(at=(-1.05, .55, 1.95), k=.35, col="#ffe2c8"), dict(at=(-3.52, 2.02, 1.72), k=[(0, 0.), (.25, 0.), (.50, .45)], col="#d8c8ff")]),
    sh(bar(6), "final", "final", travel([(0, (.93, -.205, .975), (.55, -.205, .955), 66), (.10, (.98, -.22, .99), (.55, -.20, .965), 52), (.45, (2.35, -2.5, 1.30), (.90, -.05, 1.25), 34), (.82, (1.95, -6.7, 1.65), (1.85, .5, 2.22), 30), (1, (1.9, -7.2, 1.70), (1.9, .5, 2.30), 30)], "the same cloth, and then how big it has become"),
       dict(G=[(-1, "b5_tight", *MISS), (.40, "b5_low", *MISS, .45)], P=[(-1, "b_dribL", 3.15, .15, 180), (.35, "b_dribL", *b5_PP, .40), (.98, "b_pass0", *b5_PP, .28)], R=[(-1, "b5_press", 3.85, -.62, 145), (.40, "b5_press", *b5_RP, .45)], B=[(-1, "b5_press2", 1.85, 1.32, -45), (.55, "b5_press2", *b5_BP, .45)]),
       dribble=[(-1, .96, "P", "L", .32667)], ball=[(-1, ("P", "underL")), (.96, ("P", "both"), .16)], fingers=F("P"),eyes=dict(G=[(-1, (5, -.2, 1.5)), (.5, "P")], R=[(-1, "P")], B=[(-1, "P")], P=[(-1, (.5, .6, 1.5)), (.9, "G")]), cheer=.35, focus=[(0, (.68, -.2, 1.0)), (.45, "G")], fstop=8., fx=[MIST], blur=.5, glow=[dict(at=(.86, .02, .78), k=[(0, .10), (.10, .08), (.32, 0)], col="#d8b8ff")]),
    sh(beat(26), "dish", "final", hold((-.60, -4.60, 1.45), (2.02, -.10, 1.35), 27, "beside Gold: the ball comes to him, the two others are left behind"),
       dict(G=[(-1, "b5_low", *MISS), (.10, "b5_ask", *MISS, .24), (.52, "b_chest", *MISS, .22)], P=[(-1, "b_pass0", *b5_PP), (.0, "b5_wind", *b5_PP, .16), (.18, "b_pass", *b5_PP, .15)], R=[(-1, "b5_press", *b5_RP), (.36, "b5_late", 3.42, -.50, 178, .32)], B=[(-1, "b5_press2", *b5_BP), (.42, "b5_late", 2.02, .98, -140, .32)]),
       ball=[(-1, ("P", "both")), (.32, ("G", "both"), .396, .17)], ballspin=[(.32, 0), (.72, -.6)], fingers=F("G") + F("P"), eyes=dict(G=[(-1, "P")], P=[(-1, "G")], R=[(-1, "P"), (.38, "G")], B=[(-1, "P"), (.44, "G")]), cheer=.35, focus="G", fstop=9., fx=[MIST]),
    sh(beat(27), "shot", "final", hold((1.30, -4.5, 1.15), (1.30, 0, 1.55), 31, "side view, whole body: one can read why it goes wrong"),
       dict(G=[(-1, "b_chest", *MISS), (.02, "b5_dip", *MISS, .28), (.34, "b5_set", *MISS, .20), (.55, "b5_bad", *MISS, .16), (.73, "b5_end", *MISS, .16), (.90, "b5_land", *MISS, .14), (1.06, "b5_end2", *MISS, .32)],
            R=[(-1, "b5_late", 3.42, -.50, 178), (-.20, "b5_yell", 2.0, -.95, 153, .70), (.62, "b5_yell2", 2.0, -.95, 153, .22), (.90, "b5_yell", 2.0, -.95, 153, .22), (1.18, "b5_yell2", 2.0, -.95, 153, .22)]), gait=dict(R="run"), z=dict(G=b5_hop),
       ball=[(-1, ("G", "both")), (.69, b5_LET, .03), (.72, b5_HITS, 1.436, 2.5)], ballspin=[(0, 0), (.72, 0), (2.1, -2.)], fingers=F("G"), eyes=dict(G=[(-1, RIM), (.36, "R")], R=[(-1, "G")]), mouth=dict(R=(.6, 1.)), cheer=[(.2, .35), (.7, 0.)], focus="G", fstop=9., fx=[MIST]),
    sh(beat(29), "rim", "final", push((4.40, -3.60, 1.20), (4.65, 0, 3.75), 25, "from below the hoop is far away, and we come closer until the blow", to=((4.90, -1.90, 1.70), (5.85, 0, 3.35), 30), t=(0., .5), hand=0),
       dict(B=[(-1, "b5_watch", 4.75, .55, 0), (.10, "b5_watch", 5.10, .45, 0, .45), (.80, "b5_box", 5.10, .45, 0, .30)], P=[(-1, "b5_watch", 4.05, .90, 0)]), eyes=dict(B=[(-1, (3.8, 0, 5.)), (.4, (5.3, 0, 4.)), (.74, (5.9, 0, 4.2))], P=[(-1, (3.8, 0, 5.)), (.45, (5.3, 0, 4.)), (.78, (5.9, 0, 4.2))]),
       ball=[(-1, b5_LET), (-.72, b5_HITS, 1.436, 2.5), (.716, (5.90, 0, 4.35), .70, .28)], ballspin=[(-.7, 0), (.7, -2), (1.4, -2.6)], net=[(.72, .35)], hit=[.716], hitk=.7, fx=[dict(k="drops", t=.716, at=(5.77, 0, 3.06), n=18, size=.45)], focus=(5.9, 0, 3.1), fstop=7.),
    sh(beat(31), "laugh", "final", hold((1.12, -3.95, .98), (1.80, -.95, 1.08), 36, "low and still: he enjoys it with the whole body"),
       dict(R=[(-1, "r_laugh", *b6_R), (-.04, "b6_ha", *b6_R, .12), (.12, "r_laugh", *b6_R, .10), (.24, "b6_point", *b6_R, .16), (.42, "b6_point2", *b6_R, .10), (.54, "b6_point", *b6_R, .10), (.65, "b6_point2", *b6_R, .10)]),
       fingers=[dict(who="R", hand="R", on=None, k=[[(.22, .4), (.36, 0.)], .95, .95, .95]), dict(who="R", hand="L", on=None, k=.35)], mouth=dict(R=[(0, (1., 1.)), (.12, (1., .55)), (.24, (1., 1.)), (.40, (1., .6)), (.50, (1., 1.)), (.60, (1., .6)), (.70, (1., 1.))]), eyes=dict(R=[(-1, (.9, -2.4, 2.1)), (.20, (.7, -2.3, 1.5))]), focus="R", fstop=4., fx=[MIST]),
    sh(bar(8), "hang", "final", push((-.95, -1.35, 1.28), (1.35, -.23, 2.02), 23, "time stands still: the ball stays up there and he turns away from it to us", by=.07),
       dict(G=[(-1, "b6_stare", *MISS), (.05, "b6_sink", *MISS, .34), (.34, "b6_away", MISS[0], MISS[1], -95, .46)]), slow=[(0, 1.43, .6)], eyes=dict(G=[(-1, (5.9, 0, 4.3)), (.32, (-6, -1.1, 1.15))]),
       ball=[(-1, (5.88, 0, 4.33)), (0, (5.92, 0, 4.37), 2.)], ballspin=[(0, 0), (2, -.2)], focus=[(0, (5.9, 0, 4.35)), (.45, (5.9, 0, 4.35)), (.85, "G")], fstop=4., fx=[MIST, dict(k="drift", n=34, sp=.05)]),
    sh(beat(34), "open2", "final", push((-2.55, -1.53, 1.55), (-6.45, 3.92, 1.45), 38, "over his shoulder: the way out is open, and it comes nearer", by=.05),
       dict(G=[(-1, "b6_away", -3.60, -.60, 187), (.0, "b6_away", -3.60, -.60, 117, .40), (.40, "b6_want", -3.67, -.47, 117, .40)]), eyes=dict(G=[(-1, (-6, 4.2, 1.3))]), focus=(-6, 4.2, 1.2), fstop=5., fx=[MIST], without=("crowd_down", "crowd_up", "stands")),
    sh(beat(35), "rebound", "final", travel([(0, (4.50, -1.75, 2.12), (5.42, 0, 2.38), 42), (.12, (4.50, -1.75, 2.10), (5.42, 0, 2.34), 42), (.62, (4.25, -2.35, 1.28), (5.02, 0, 1.20), 36), (1, (4.22, -2.40, 1.26), (4.98, 0, 1.22), 36)], "the clap brings time and sound back, and we fall with him", hand=0),
       dict(B=[(-1, "b_high", 5.55, 0, 180), (.03, "b6_down", 5.38, 0, 182, .20), (.27, "b6_land", 5.26, 0, 186, .10), (.46, "b6_look", 5.26, 0, 190, .22)]), z=dict(B=b6_fall), ball=[(-1, ("B", "both"))], fingers=F("B"), eyes=dict(B=[(-1, (5.3, 0, 3.0)), (.14, (4.6, -.2, 1.6)), (.36, (1.4, -.8, 1.5))]),
       hit=[0., .36], hitk=.5, fx=[dict(k="drops", t=.36, at=(5.2, 0, 0), n=16, size=.7), MIST], focus="B", fstop=5.6, cheer=.2),
    sh(beat(36), "steal", "final", hold((5.20, -4.65, .70), (3.73, .1, 1.17), 29.5, "low in the line of the pass, all three can be read"),
       dict(B=[(-1, "b_pass0", 4.91, .05, 212), (.30, "b_pass", 4.91, .05, 182, .22), (.80, "b7_oops", 4.91, .05, 180, .26)],
            R=[(-1, "b_wait", 2.47, .05, 0), (.50, "b7_rgrab", 2.47, .05, 0, .20), (.84, "b7_rempty", 2.47, .05, 0, .28)],
            P=[(-1, "b7_low", 3.63, .78, -48), (.12, "b_steal", 3.59, .25, -10, .48), (.78, "b7_tuck", 3.59, .25, -30, .24), (1.06, "b7_go", 3.81, .10, -14, .34)]),
       gait=dict(P="walk"), ball=[(-1, ("B", "both")), (.50, ("P", "both"), .216, .03)], ballspin=[(.5, 0), (.72, .4)], fingers=F("B") + F("P"),
       eyes=dict(P=[(-1, "B"), (.95, (8, 0, 1.5))], R=[(-1, "B"), (.80, "P")], B=[(-1, "R"), (.76, "P")]), hit=[.716], hitk=.6, focus="P", fstop=8., fx=[MIST]),
    sh(beat(38), "drive", "final", track("P", "low in front of him: speed, and his calm face", off=(1.75, -3.15, -.62), h=1.02, lens=29, lag=.12),
       dict(P=b7_DRIVE["act"]), gait=dict(P="run"), cling=dict(P=b7_DRIVE["cling"]), dribble=[(-1 + (b7_TC + 1) % b7_PER, 9, "P", "R", b7_PER)], ball=[(-1, ("P", "underR"))], ballspin=[(0, 0), (1.43, 1.2)],
       fx=[b7_SMOKE, dict(k="bolts", b=("P", "L"), t=.35, dur=1.1, n=2, r=.40, w=.007), MIST] + b7_splash(-4.2, .2), glow=[dict(at=("P", "feet"), k=.12, col="#6a4cff")], eyelight=dict(P=.5), eyes=dict(P=[(-1, (9, -.6, 1.7))]), fingers=F("P", "R"), focus="P", fstop=5.6, blur=.6),
    sh(beat(40), "trail", "final", hold((4.0, -2.0, .98), (.10, -.34, 1.10), 34, "Purple leaves, Gold gives up in the same picture"),
       dict(P=b7_TRAIL["act"], G=[(-1, "g_walk", -4.068, -.1, 0), (-.95, "g_walk", -1.40, -.1, 0, 1.07), (.12, "g_left", *GC, .95), (1.05, "g_left2", *GC, .36)]), gait=dict(P="run", G="run"), cling=dict(P=b7_TRAIL["cling"]),
       dribble=[(-1 + (b7_TC + 1) % b7_PER, 9, "P", "R", b7_PER)], ball=[(-1, ("P", "underR"))], ballspin=[(0, 0), (1.43, 1.2)], fx=[b7_SMOKE, MIST] + b7_splash(-.95, .35), glow=[dict(at=("P", "feet"), k=.12, col="#6a4cff")], eyelight=dict(P=.5),
       eyes=dict(P=[(-1, (9, .2, 1.7))], G=[(-1, "P"), (.80, (2.6, -.4, .5))]), fingers=F("P", "R"), focus="G", fstop=7., blur=.5),
    sh(beat(42), "stop", "final", travel([(0, (3.5, -4.1, .80), (2.55, 0, 1.50), 27), (.45, (5.35, -4.1, .84), (4.45, 0, 1.62), 27), (.72, (6.05, -4.0, .88), (4.98, 0, 1.66), 27), (1, (6.10, -3.95, .90), (5.0, 0, 1.66), 27)], "the free hoop comes into the picture with him, and then he does not take it"),
       dict(P=[(-1.5, "b7_sprint", b7_XA, PS[1], 0), (-1.08, "b7_brake", *PS, 0, b7_TS), (.80, "b_chest", *PS, 0, .34), (1.06, "b7_hold", *PS, -12, .34)]), gait=dict(P="run"), cling=dict(P=b7_STOPC),
       dribble=[(b7_TG - 1.12, b7_TG, "P", "R", .56)], ball=[(-1, ("P", "underR")), (b7_TG, ("P", "both"), .15)], ballspin=[(0, 0), (.55, .5)],
       fx=[dict(b7_SMOKE, dur=1.5), dict(k="mist", n=22, t=.45, at=(3.0, .1, 0), box=(.6, .35), size=.62, a=.75, col="#5a48d8", push=(.60, 2.2, .1)), dict(k="drops", t=.70, at=(4.55, 0, .02), n=16, size=.7), dict(k="ripple", t=.72, at=(4.45, -.25, 0), n=3), MIST],
       glow=[dict(at=("P", "feet"), k=.12, col="#6a4cff")], eyelight=dict(P=[(0, .5), (1.2, .2)]), eyes=dict(P=[(-1, (6.4, 0, 2.6)), (.95, (6.2, -.5, 1.2))]), fingers=F("P"), hit=[.716], hitk=.35, focus="P", fstop=6., blur=.5),
    sh(bar(11), "taps2", "final", hold((8.0, -1.60, 1.70), (4.21, -.324, 1.24), 45, "the same picture as at the beginning, with other hands"),
       dict(P=[(-1, "b8_up", *PS, 0), (-.12, "b8_tap", *PS, 0, .12), (.10, "b8_up", *PS, 0, .15), (.27, "b8_tap", *PS, 0, .11), (.47, "b8_up", *PS, 0, .24), (.88, "b8_close", *PS, 0, .30)], G=[(-1, "b8_down", *GC), (.45, "b8_hears", *GC, .18), (.92, "b8_hope", *GC, .34)]),
       ball=[(-1, ("P", "onL"))], fingers=F("P"), eyes=dict(P=[(-1, (5.8, -.4, 1.35)),(.90, (1., -3., 1.5))], G=[(-1, (.9, -.2, .2)), (.44, "P")]),
       fx=[dict(k="smoke", who="P", t=-1, dur=3., n=34, a=.5, pull=(.5, .6)), dict(k="inflow", at=("P", "L"), t=.45, dur=1., r=.9), dict(k="bolts", b=("P", "L"), t=.45, dur=.9, n=3, r=.6), dict(k="vortex", at=(4.3, .1, 0), t=-.2, dur=1.6, r=1.0), MIST],
       bandglow=[(.4, 0), (1.2, 1)], glow=[dict(at=("P", "L"), k=[(.4, .1), (1.2, .5)], col="#a65cff")], focus="G", fstop=13.),
    sh(beat(46), "again", "final", hold((2.85, -2.15, 1.40), (3.97, .05, 1.34), 37, "one word, then the ball leaves the picture"),
       dict(P=[(-1, "b_chest", *PS, 286), (-.04, "b_chest", *PS, 182, .44), (.48, "b8_wind", *PS, 180, .24), (.77, "b8_throw", *PS, 180, .10), (1.0, "b8_after", *PS, 180, .3)]),
       ball=[(-1, ("P", "both")), (.87, (.52, -.10, 1.13), .56, .10)], ballspin=[(.8, 0), (1.43, -1.)], fingers=F("P"), slow=[(.90, 1.43, .6)], eyes=dict(P=[(-1, (*GC[:2], 1.5))]),
       mouth=dict(P=[(.16, (0., 0.)), (.23, (0., .55)), (.33, (0., .12)), (.41, (0., .45)), (.56, (.15, 0.))]), fx=[dict(k="inflow", at=("P", "L"), t=0, dur=.75, r=.7, n=18), dict(k="bolts", b=("P", "L"), t=0, dur=.7, n=2, r=.45), MIST], bandglow=[(0, 1), (.8, 1), (1.2, .3)], focus="P", fstop=4.),
    sh(bar(12), "catch", "final", push((1.55, -1.45, 1.22), (.17, -.10, 1.20), 38, "we go to the eyes: he believes it", to=((1.14, -.74, 1.50), (.17, -.10, 1.53), 46), t=(.18, .88)),
       dict(G=[(-1, "b8_meet", *GC), (-.02, "b8_smack", *GC, .10), (.16, "b8_draw", *GC, .26), (.46, "b8_calm", *GC, .46)]), ball=[(-1, ("G", "both"))], fingers=F("G"), eyes=dict(G=[(-1, (1.6, -.3, 1.1)), (.44, (5., -1.2, 1.75))]),
       eyelight=dict(G=[(0, 0), (.10, 0), (.22, 1.), (.7, .62), (1.43, .72)]), hit=[0.], hitk=.9,
       fx=[dict(k="wave", at=(.1, -.1, 0), t=0, r=5.), dict(k="embers2", at=(.40, .25, 1.0), t=0, n=50, v=2.6), dict(k="bolts", b=(.1, .1, .06), t=0, dur=.55, n=5, r=1.5, out=1, col="#ffd45a"), dict(k="mist", n=18, push=(0, .1, -.1)), dict(k="ripple", at=(1.25, .95, 0), t=.1), dict(k="drops", at=(1.25, .95, 0), t=.06, n=16), dict(k="ribbons", who="G", t=.1, dur=1.4, a=.4)],
       glow=[dict(at=("G", "chest"), k=[(0, .8), (.5, .22)])], cheer=.2, focus="G", fstop=4.),
    sh(beat(50), "rush", "final", hold((-1.70, -1.25, 1.24), (1.75, -.29, 1.08), 27, "from behind Gold: the danger comes at both of us"),
       dict(G=[(-1, "b_dribL", *b9_G), *b9_pump("b_dribL", "b9_Lp", b9_G, -.364, .36, 3)], R=[(-1, "r_guard", 7.0, -.10, 180), (-.95, "r2_rush", 1.95, -.25, 180, 1.42), (.49, "b9_wide", 1.72, -.22, 180, .22)]),
       gait=dict(R="run"), armk=dict(R=1.3), dribble=[(-1.084, 9, "G", "L", .36)], ball=[(-1, ("G", "underL"))], fingers=F("G") + F("R", on=None, k=[(0, .9), (.45, .9), (.64, .2)]), eyelight=dict(G=.8), eyes=dict(R=[(-1, "G")]), glow=[dict(at=("G", "chest"), k=.25), dict(at=(1.05, -.45, 1.25), k=[(0, .2), (.6, .65)])], fx=[dict(k="trail2", who="G", t=-1, a=.4), MIST], focus="R", fstop=5.6),
    sh(beat(51), "cross", "final", push((-1.65, -2.55, 1.14), (.55, .17, .98), 26, "behind Gold: left is the double, right is he, both ways can be read at once", to=((-1.52, -2.62, 1.04), (.69, .03, .96), 26), t=(.25, .95), hand=0),
       dict(G=[(-1, "b_dribL", *b9_G), (.04, "b9_sell", .16, .16, 14, .30), (.42, "b9_go", .26, -.23, -16, .20), (.62, "b_dribR", .43, -.60, -14, .22), (.86, "b9_Rp", .48, -.67, -8, .16), (1.04, "b_dribR", *b9_E, .16), (1.20, "b9_Rp", *b9_E, .10), (1.31, "b_dribR", *b9_E, .12)],
            R=[(-1, "b9_wide", 1.55, -.10, 180), (.02, "b9_wide", 1.34, -.02, 178, .20), (.26, "r_guard!", 1.20, .22, 176, .20), (.52, "r_lean!", 1.10, .45, 174, .26), (.84, "r_lean!", 1.02, .60, 176, .26)]),
       dribble=[(-.72, .36, "G", "L", .36), (.73, 9, "G", "R", .351)], ball=[(-1, ("G", "underL")), (.42, (.58, -.08, .125), .15, .002), (.57, ("G", "underR"), .16, .03)], ballspin=[(.40, 0), (.75, -.8)], fingers=F("G"), eyelight=dict(G=.8),
       glow=[dict(at=("G", "chest"), k=.28), dict(at=(.80, .15, 1.1), k=[(.38, .35), (.55, .75), (1.3, .3)])],
       fx=[dict(k="after", who="G", t=.40, dur=1.0, v=(-.10, 1.9), a=.95), dict(k="trail2", who="G", t=.42, a=.8), dict(k="embers2", at=(.2, -.05, .15), t=.42, n=24, v=2.), dict(k="drops", at=(.2, .3, 0), t=.43, n=14, size=.7), MIST],
       eyes=dict(R=[(-1, "G"), (.44, (.75, 1.3, 1.3)), (.75, (.95, 2.4, 1.3)), (1.20, "G")]), focus="G", fstop=8., blur=.4),
    sh(beat(53), "plant", "final", travel([(0, (-.80, -2.55, .26), (.66, -.10, .86), 29), (.20, (.62, -3.05, .28), (.88, -.1, .80), 27), (.40, (2.00, -2.88, .33), (1.10, -.1, .75), 25), (.46, (2.12, -2.80, .32), (1.12, -.1, .74), 25), (1, (2.12, -2.80, .32), (1.12, -.1, .74), 25)], "round him while he goes past Red, then still and low at the foot where the light runs out", hand=0),
       dict(G=[(-1, "b_dribR", *b9_E), (.0, "b9_Rp", .56, -.71, -4, .12), (.17, "b_dribR", .60, -.70, -2, .16), (.36, "b9_load", .70, -.69, 0, .22), (.60, "b_plant", .78, -.68, 0, .15), (.75, "b9_deep", .78, -.68, 0, .12), (.96, "b_plant", .78, -.68, 0, .34)],
            R=[(-1, "r_lean!", 1.02, .60, 176), (.06, "b9_turn", 1.10, .64, 200, .28), (.70, "r_slip", 1.36, .86, 192, .22), (.93, "r_sit", *RSIT, .16)]),
       dribble=[(-.36, .36, "G", "R", .36)], ball=[(-1, ("G", "underR")), (.36, ("G", "both"), .16)], fingers=F("G"), hit=[.716, 1.074], hitk=.9, eyelight=dict(G=.8),
       fx=[dict(k="wave", at=(1.16, -.81, 0), t=.716, r=6.5, dur=.8), dict(k="wave", at=(1.16, -.81, 0), t=.84, r=4., dur=.55, a=.6), dict(k="embers2", at=(1.16, -.81, .1), t=.716, n=60, v=3.4), dict(k="bolts", b=(1.16, -.81, .06), t=.716, dur=.5, n=5, r=1.6, out=1, col="#ffd45a"), dict(k="drops", at=(1.16, -.81, 0), t=.716, n=20, size=.9), dict(k="drops", at=(3.3, -.95, 0), t=.80, n=22, size=1.2), dict(k="drops", at=(1.35, .85, 0), t=1.074, n=34, size=1.3), dict(k="ripple", at=(1.25, .95, 0), t=.78), dict(k="mist", n=18, push=(.716, 1.1, -.8))],
       glow=[dict(at=(1.25, -1.05, .45), k=[(.70, 0), (.75, .34), (1.4, .12)]), dict(at=("G", "chest"), k=.2)], eyes=dict(G=[(-1, (4., -1.6, 1.3))], R=[(-1, "G"), (.72, (1.16, -.81, .1)), (1.0, "G")]), focus=(1.1, -.6, .4), fstop=8., cheer=.3),
    sh(beat(55), "step", "final", push((.72, -4.6, .92), (.72, -.1, 1.10), 31, "low and from the side: feet and line must be seen, he is farther away than at the miss", to=((.34, -4.5, .92), (.34, -.1, 1.10), 31), t=(0., .75), hand=0),
       dict(G=[(-1, "b_plant", .78, -.68, 0), (.0, "tuck", *SPOT, .26), (.26, "b10_land", *SPOT, .11), (.40, "b10_ready", *SPOT, .26)], R=[(-1, "r_sit", *RSIT)]),
       z=dict(G=[(.0, 0), (.26, -.20), (.37, 0)]), cling=dict(R=[(.14, .52, "L", (.92, .55, .62))]), ball=[(-1, ("G", "both"))], fingers=F("G"), eyes=dict(G=[(-1, (4., -1.6, 1.3)), (.30, RIM)], R=[(-1, "G")]), eyelight=dict(G=.8), hit=[.36], hitk=.35,
       glow=[dict(at=("G", "chest"), k=.25), dict(at=(-.05, -.95, .30), k=[(.32, 0), (.38, .55), (.72, .25)])],
       fx=[dict(k="wave", at=(1.12, -.82, 0), t=0, r=2.4, dur=.5, a=.6), dict(k="trail2", who="G", t=0, a=.7), dict(k="drops", at=(-.45, -.45, 0), t=.36, n=20, size=.8), dict(k="wave", at=(-.45, -.42, 0), t=.36, r=1.5, dur=.45, a=.5), dict(k="mist", n=16, push=(.36, -.45, -.4))], focus="G", fstop=9.),
    sh(beat(56), "focus", "final", hold((.84, -1.04, 1.50), (-.235, -.42, 1.55), 102, "the breath is held between two moves: no look at Red and no look at the gate, only the hoop"),
       dict(G=[(-1, "b10_ready", *SPOT), (.08, "b10_hard", *SPOT, .22), (.36, "b10_lift", *SPOT, .34)]), eyes=dict(G=[(-1, RIM)]), ball=[(-1, ("G", "both"))], fingers=F("G"), eyelight=dict(G=[(0, .40), (.30, .62)]), soft=.10,
       fx=[dict(k="embers2", at=(-1.0, .5, 1.1), t=-.3, n=40, v=1.6, dur=1.6, spread=.8)], focus=(-.22, -.42, 1.56), fstop=8.),
    sh(beat(57), "release", "final", push((-.42, -1.95, 1.40), (-.11, -.42, 1.72), 26.5, "face, fingertips and clock in one picture: he is in time", to=((-.36, -1.80, 1.44), (-.06, -.44, 1.93), 26.5), t=(.15, 1.), hand=0),
       dict(G=[(-1, "b10_lift", *SPOT), (-.12, "b10_set", *SPOT, .34), (.28, "b10_rel", *SPOT, .32), (.60, "b10_follow", *SPOT, .16)]), z=dict(G=[(.28, 0), (.60, .13), (.95, .15)]), eyes=dict(G=[(-1, (6., -4.2, 3.05))]),   # a little on our side of the hoop, so that his eye is seen
       ball=[(-1, ("G", "both")), (-.02, ("G", "onR"), .22), (.46, ("G", "byR"), .12), (round(REL - beat(57), 3), b10_P0, round(beat(58) - REL, 3), .0)], ballspin=[(.50, 0), (.90, -.62)], fingers=F("G", "L", k=.15) + F("G", "R", k=[(0, .1), (.60, .05), (.70, .55)]), eyelight=dict(G=.6), glow=[dict(at=("G", "chest"), k=.15)],
       fx=[dict(k="embers2", at=(-.6, .9, .9), t=-.2, n=30, v=1.3, dur=1.6, spread=.8), dict(k="embers2", at=(-.05, -.42, 2.12), t=.60, n=14, v=.9, dur=.6)], focus="G", fstop=9.),
    sh(beat(58), "flight", "final", travel([b10_fly(j / 10) for j in range(-1, 12)], "we fly with the ball: the clock runs out below it, then the hoop lies deep under us and nothing can be changed any more", hand=0),
       dict(G=[(-1, "b10_follow", *SPOT)], R=[(-1, "r_sit", *RSIT)], B=[(-1, "b_lost", *BST), (.05, "r1e_up", *BST, .45), (.62, "r1e_help", *BST, .50)],
            P=[(-1, "p_still", *PS, 175), (.10, "r1e_sink", *PS, 175, .40), (.60, "r1e_rise", *PS, 175, .42), (1.08, "r1e_rise2", *PS, 175, .30)]), z=dict(G=[(0, .14), (.30, 0)]), eyes=dict(R=[(-1, (3., 0, 6.))], B=[(-1, (3., 0, 6.))], P=[(-1, (2., 0, 6.))], G=[(-1, RIM)]),
       ball=[(-1, b10_P0), (0, b10_P1, b10_D, b10_H)], ballspin=b10_spin, focus=[(0, 1.45), (.6, 1.65), (1.43, 2.1)], fstop=9., blur=.5, soft=.15,
       glow=[dict(at=(.6, -1.7, 5.6), k=.8, col="#e6edff"), dict(at=(3.2, -1.8, 7.8), k=.8, col="#e6edff")], fx=[dict(k="drift", at=(2., 0, 5.), box=(4.5, 3, 3.5), n=90)]),
    sh(bar(15), "swish", "final", travel([(0, (4.45, -2.30, 1.50), (5.15, 0, 4.55), 26), (.30, (4.60, -1.95, 1.65), (5.55, 0, 3.75), 29), (.54, (4.80, -1.55, 1.85), (5.93, 0, 2.90), 34), (1, (4.86, -1.46, 1.88), (5.95, 0, 2.82), 34)], "we come down with the ball: silence, then the net", hand=0),
       dict(), ball=[(-1, LET), (round(REL - bar(15), 3), (6., 0, 3.05), UP2, 4.6), (.716, (6.02, 0, 2.55), .10), (.816, (6.06, -.04, .125), .52)], ballspin=[(-.6, -1), (1.4, -4)], net=[(.72, 1.6)], cheer=[(.85, 0), (1.1, 1)],
       fx=[dict(k="drops", at=(6., 0, 2.72), t=.73, n=30, size=.5), MOTES], hit=[.72], hitk=.22, focus=(6, 0, 2.95), fstop=8.),
    sh(beat(62), "crowd", "final", travel([(0, (.42, -1.95, 1.42), (-.36, -.40, 1.52), 44), (.28, (.40, -1.87, 1.43), (-.38, -.40, 1.54), 44), (.76, (.50, -5.0, 1.02), (.54, .2, 1.84), 26), (1, (.50, -5.12, 1.00), (.54, .2, 1.86), 26)], "first his face as he understands it, then how big it is", hand=.1),
       dict(G=[(-1, "b11_up", *SPOT[:2], 4), (.02, "r2_sees", *SPOT[:2], -34, .24), (.54, "r2_joy", *SPOT[:2], -44, .22), (1.08, "r2_calm", *SPOT[:2], -20, .34)], R=b11_R, B=[(-1, "b_lost", *BST), (.5, "b11_lost", *BST, .5)]), eyes=dict(G=[(-1, RIM), (.34, (.9, -2.2, 1.6)), (1.10, (4.4, -.6, 1.6))]), mouth=dict(G=[(0, (0., .05)), (.22, (.2, .45)), (.42, (.9, .45)), (.62, (1., 1.)), (1.05, (1., .9)), (1.35, (.9, .1))]),
       fingers=F("G", on=None, k=[(0, .35), (.40, .2), (.62, .85), (1.1, .8), (1.3, .3)]), cheer=1., net=[(-.72, .8)],
       glow=[dict(at=(-2.4, 4.7, 2.9), k=[(.0, 12.), (.10, 12.), (.13, 24.), (.26, 12.), (.78, 12.), (.81, 24.), (.94, 12.)], col="#ffdca8"), dict(at=(2.4, 4.7, 2.9), k=[(.0, 12.), (.40, 12.), (.43, 24.), (.56, 12.), (1.10, 12.), (1.13, 24.), (1.26, 12.)], col="#ffdca8"), dict(at=(.35, -1.5, 2.0), k=.22, col="#ffe2b0")],
       focus="G", fstop=11., blur=.5, fx=[dict(k="motes", n=60, col="#e6edff"), MIST]),
    sh(bar(16), "walk", "final", travel([(0, (2.05, -4.45, 1.45), (.95, 0, 1.12), 31), (1, (4.00, -4.45, 1.45), (3.55, 0, 1.16), 31)], "against the celebration, only to one person"),
       dict(G=go("g_walk", *SPOT[:2], 3.25, -.25, 4, -.37, 1.68), P=[(-1, "p_band", *DOWN_P), (.18, "b11_tug", *DOWN_P, .26), (.52, "p_band", *DOWN_P, .26), (.84, "b11_tug", *DOWN_P, .24), (1.12, "b11_away", *DOWN_P, .4)], R=[(-1, "b11_sad", *RSIT)], B=[(-1, "b11_lost", *BST), (.55, "b_lost", *BST, .5)]),
       cheer=.8, eyes=dict(G=[(-1, (4.4, -1.6, 1.6))], P=[(-1, None), (1.10, (3.0, -1.0, 1.5))], R=[(-1, None), (.25, "G"), (1.0, None)], B=[(-1, None), (.35, "G"), (.85, (1.5, .4, 0))]),
       glow=[dict(at=(.2, 4.7, 2.9), k=9., col="#ffdca8"), dict(at=(4.6, 4.7, 2.9), k=9., col="#ffdca8")], mouth=dict(G=[(0, (.6, 0.)), (.50, (.4, 0.)), (.76, (0., 0.)), (.86, (0., .45)), (.98, (0., .1)), (1.16, (0., .5)), (1.30, (0., .15)), (1.43, (0., .3))]), focus="G", fstop=7., fx=[MIST]),
    sh(beat(66), "why", "final", hold((5.45, -2.45, 1.50), (3.89, -.2, 1.31), 32, "past Purple into Gold's face: the question is his"),
       dict(G=[(-1, "g_walk", 3.15, -.25, 4), (-.08, "b11_ask", 3.40, -.25, 0, .36), (.40, "b11_ask2", 3.40, -.25, 0, .30), (.94, "b11_whyme", 3.40, -.25, 0, .34)], P=[(-1, "b11_away", *DOWN_P)]), cheer=.35,
       eyes=dict(G=[(-1, (4.35, -1.15, 1.7))], P=[(-1, (3.4, -1.3, 1.5)), (1.02, (3.6, -.7, 1.0))]), fingers=[dict(who="G", hand="L", on=None, k=.15), dict(who="G", hand="R", on=None, k=[(.9, .15), (1.2, .5)])],
       mouth=dict(G=[(0, (0., .35)), (.10, (0., .5)), (.22, (0., .1)), (.32, (0., .5)), (.44, (0., .15)), (.52, (0., .55)), (.66, (0., .25)), (.80, (-.2, 0.))]), focus="G", fstop=6., fx=[MIST]),
    sh(beat(68), "down", "final", travel([(0, (3.55, -1.78, 1.42), (4.28, -.15, 1.36), 42), (.30, (3.60, -1.66, 1.40), (4.27, -.15, 1.33), 43), (.90, add(WR_D, (-.040, -.140, .028)), add(WR_D, (-.031, 0, .013)), 60), (1, add(WR_D, (-.039, -.134, .027)), add(WR_D, (-.031, 0, .013)), 60)], "his look leads us into the threads", hand=0),
       dict(P=[(-1, "p_still", *DOWN_P), (.10, "p_look", *DOWN_P, .42)]), eyes=dict(P=[(-1, (3.3, -.9, 1.5)), (.20, WR_D)]), fingers=[dict(who="P", hand="L", on=None, k=[(0, .3), (.2, .3), (.55, .75)])], bandglow=[(.4, 0), (1.4, .35)], focus=[(0, "P"), (.6, WR_D), (1.25, add(WR_D, (0, -.07, 0)))], fstop=6.),
    sh(beat(70), "alone", "memory", travel([(0, b12_C, b12_A, 44), (.05, b12_C, b12_A, 43), (.20, b12_C, b12_A, 32), (1, b12_C, b12_A, 32)], "out of the same threads, then one picture for alone and ignored, and one who walks towards him", hand=0),
       dict(p=[(-1, "c_shy", *p_[:2], -72), (.78, "b12_shy2", *p_[:2], -72, .45)], g=[(-1, "g_walk", -.98, -2.30, 88), (.06, "g_walk", -.84, -.66, 60, 1.55)]), cling=dict(g=[(-1, .16, "R", b12_HN)]),
       hold=dict(band=[(-1, (*b12_N, 78.5)), (.10, ("g", "R", Matrix.Translation((0, 0, -.02))), .20)]), size=dict(band=[(0, 1.), (.10, 1.), (.40, .75)]), fingers=F("g", "R", on=None, k=.55),
       eyes=dict(p=[(-1, (1.2, 1.2, .8)), (.80, (-.25, -.85, .0))], g=[(-1, "p")]), focus=[(0, .13), (.10, .16), (.42, "p")], fstop=9., fx=[MOTES]),
    sh(beat(72), "tie", "memory", push((-.70, -2.35, .86), (-.645, -.30, .80), 50, "both children, both faces and the two hands that tie: one gives, one gets", by=.08),
       dict(p=[(-1, "r2_give", *p_), (1.06, "r2_new", *p_, .30)], g=[(-1, "r2_on0", *g_), (.04, "r2_on1", *g_, .38), (.52, "r2_knot", *g_, .16), (.86, "r2_tug", *g_, .14), (1.04, "b12_off", *g_, .32)]), eyes=dict(g=[(-1, b12_W), (1.06, b13_eyep)], p=[(-1, b12_W), (1.10, b13_eyeg)]), mouth=dict(g=[(0, (.3, 0.)), (1.0, (.4, 0.)), (1.25, (.8, 0.))], p=(-.5, 0.)),
       hold=dict(band=[(-1, (*b12_S, b12_deg)), (.05, (*b12_W, b12_deg), .36), (.66, (0, 0, -9))]), size=dict(band=[(0, .85), (.44, .85), (.64, .64)]), newband=dict(p=[(.65, 0), (.67, 1)]),
       fingers=F("g", "L", on=None, k=[(0, .35), (.66, .4), (.82, .6), (1.0, .6), (1.2, .2)]) + F("g", "R", on=None, k=[(0, .85), (1.0, .85), (1.25, .35)]) + F("p", "L", on=None, k=[(0, .12), (.88, .15), (1.02, .45), (1.35, .15)]), focus=b12_W, fstop=5.6, fx=[MOTES]),
    sh(bar(18.5), "taps3", "memory", hold((-.50, -2.62, .86), (-.65, -.3, .78), 36, "child height and still: two taps and one head that comes up"),
       dict(p=[(-1, "r2_shy", *p_), (.40, "r2_peek", *p_, .26)], g=[(-1, "b13_up", *b13_g), (-.08, "b13_tap", *b13_g, .07), (.08, "b13_up", *b13_g, .14), (.27, "b13_tap", *b13_g, .08), (.45, "b13_up", *b13_g, .24)]),
       ball=[(-1, ("g", "onL"))], fingers=F("g") + F("p", on=None, k=.45), newband=dict(p=1), mouth=dict(p=(-.6, 0.), g=(.5, 0.)),
       eyes=dict(p=[(-1, (-.60, -.60, .25)), (.10, (-.75, -.60, .62)), (.42, b13_eyeg)], g=[(-1, (-.68, -.50, .55)), (.42, b13_eyep)]), focus="p", fstop=2.8, fx=[MOTES]),
    sh(beat(75), "team", "memory", travel([(0, (-.90, -2.30, .94), (-.62, -.3, .82), 36), (.40, (-.88, -2.22, .94), (-.61, -.3, .83), 36), (.88, *bandcam(b13_wp, .62, .80), 45), (1, *bandcam(b13_wp, .62, .80), 45)], "from both of them to the band, and there it rests for the match cut", hand=0),
       dict(p=[(-1, "r2_peek", *p_), (.10, "r2_sink", *p_, .20), (.34, "r2_tall", *p_, .32)], g=[(-1, "c_hold", *b13_g), (.18, "b13_offer", *b13_g, .24), (.66, "c_hold", *b13_g, .32)]), ball=[(-1, ("g", "both"))], fingers=F("g") + F("p", on=None, k=[(0, .45), (.4, .45), (.8, .7)]), newband=dict(p=1),
       mouth=dict(g=[(0, (.5, .1)), (.08, (.4, .6)), (.20, (.5, .2)), (.28, (.4, .5)), (.36, (.5, 0.)), (.44, (.4, .6)), (.56, (.6, .1)), (.68, (.8, .5)), (.92, (.9, 0.))], p=[(.30, (-.6, 0.)), (.70, (.9, 0.))]),
       eyes=dict(p=[(-1, b13_eyeg), (.74, add(b13_wp, (0, -.12, 0)))], g=[(-1, b13_eyep)]), focus=[(0, "p"), (.6, "p"), (1.1, b13_wp)], fstop=2.2, fx=[MOTES]),
    sh(beat(77), "worn", "court", travel([(0, *bandcam(b13_wP, 1.08, .80), 45), (.36, *bandcam(b13_wP, 1.08, .80), 45), (1, (.62, -2.50, 1.42), (.82, -.11, 1.42), 45)], "the same band today, then the one who wears it", hand=0),
       dict(P=[(-1, "r2_look", *P_O), (.24, "r2_show", *P_O, .34)]), jersey=("P",), fingers=F("P", "L", on=None, k=[(0, .7), (.18, 1.), (.40, .6)]), mouth=dict(P=[(.30, (-.35, 0.)), (.62, (1., 0.))]), eyes=dict(P=[(-1, add(b13_wP, (0, -.15, 0))), (.30, (0., -.55, 1.5))]),
       glow=b13_warm, focus=[(0, b13_wP), (.28, b13_wP), (.60, "P")], fstop=4., fx=[MIST]),
    sh(beat(78), "first", "court", push((-.10, -1.14, 1.56), (.84, -.11, 1.56), 39, "we stand beside Gold now: he says it to him and to us", by=.07),
       dict(P=[(-1, "p_show", *P_O), (.16, "b13_lift", *P_O, .30), (.74, "p_smile", *P_O, .50)]), jersey=("P",), fingers=F("P", "L", on=None, k=[(0, .6), (.7, .6), (1.2, .35)]),
       mouth=dict(P=[(0, (1., 0.)), (.10, (.7, .4)), (.24, (.8, .1)), (.34, (.8, .45)), (.50, (.9, 0.)), (.60, (1., .4)), (.76, (.9, .05)), (.88, (.8, .4)), (1.10, (1., .1)), (1.26, (1., 0.))]), eyes=dict(P=[(-1, (0., -.42, 1.5))]), glow=b13_warm, focus="P", fstop=4., fx=[MIST]),
    sh(bar(20), "know", "court", push((1.02, -1.80, 1.42), (.33, -.05, 1.34), 38, "the band and the face that understands it in one picture, then only him", to=((.90, -1.42, 1.47), (.24, -.06, 1.40), 40), t=(.25, 1.)),
       dict(G=[(-1, "b14_band", *G_O, -14), (.02, "b14_lean", *G_O, -14, .30), (.38, "b14_spark", *G_O, -16, .18), (.72, "b14_open", *G_O, -22, .42)], P=[(-1, "b14_arm", *b14_PK), (.40, "b14_arm2", *b14_PK, .50)]), jersey=("G", "P"),
       fingers=F("G", on=None, k=[(0, .4), (.7, .35), (1.1, .12)]) + F("P", "L", on=None, k=.35), mouth=dict(G=[(0, (-.1, 0.)), (.38, (.1, .0)), (.50, (.3, .45)), (.80, (.7, .25)), (1.15, (1., .1))], P=(1., 0.)),
       eyes=dict(G=[(-1, (.70, -.17, 1.06)),(.36, (.80, -.45, 1.72))], P=[(-1, (0., -.42, 1.5))]), glow=b13_warm, focus="G", fstop=5., fx=[MIST]),
    sh(beat(81.5), "knock", "court", hold(*CAM0, "the camera of the first picture, this time the ball comes back"),
       dict(G=[(-1, "b14_sees", *G_O, -90), (.50, "b14_ready", *G_O, -90, .26), (.92, "g_end", *G_O, -90, .30)],
            P=[(-1, "b14_hold", *b14_PP), (.0, "b14_dip", *b14_PP, .12), (.14, "b14_hold", *b14_PP, .14), (.34, "b14_dip", *b14_PP, .10), (.50, "r2_wind", *b14_PP, .24), (.74, "r2_push", *b14_PP, .20), (1.02, "r2_after", *b14_PP, .30)]), jersey=("G", "P"),
       ball=[(-1, ("P", "onL")), (.12, ("P", "onL"), .28, .11), (.94, (.26, -.68, 1.08), .20, .02), (1.14, r2_GIFT, .18, .01)], ballspin=[(.70, -1.0), (1.33, 0)], fingers=F("G", k=.15) + F("P", "L"),
       eyes=dict(G=[(-1, (.75, -.65, 1.55)), (.93, (.1, -1.2, 1.2))], P=[(-1, "G")]), mouth=dict(G=(.8, 0.), P=(1., 0.)), focus="G", fstop=11., fx=[MIST]),
]
import stick_body; stick_body.on(globals())
HP = globals().get("HP", {})
_poses_0 = poses
def poses():
    _poses_0()
    motion.relax(POSES_0_); PO.update(POSES_0_)
_poses_1 = poses
def poses():
    _poses_1()
    motion.relax(POSES_1_); PO.update(POSES_1_)
    motion.FAST |= set(FAST_1_)
_poses_2 = poses
def poses():
    _poses_2()
    motion.relax(POSES_2_); PO.update(POSES_2_)
_poses_3 = poses
def poses():
    _poses_3()
    motion.relax(POSES_3_); PO.update(POSES_3_)
_poses_4 = poses
def poses():
    _poses_4()
    motion.relax(POSES_4_); PO.update(POSES_4_)
_poses_5 = poses
def poses():
    _poses_5()
    motion.relax(POSES_5_); PO.update(POSES_5_)
_poses_6 = poses
def poses():
    _poses_6()
    motion.relax(POSES_6_); PO.update(POSES_6_)
_poses_7 = poses
def poses():
    _poses_7()
    motion.relax(POSES_7_); PO.update(POSES_7_)
_poses_8 = poses
def poses():
    _poses_8()
    motion.relax(POSES_8_); PO.update(POSES_8_)
_poses_9 = poses
def poses():
    _poses_9()
    motion.relax(POSES_9_); PO.update(POSES_9_)
_poses_10 = poses
def poses():
    _poses_10()
    motion.relax(POSES_10_); PO.update(POSES_10_)
_poses_11 = poses
def poses():
    _poses_11()
    motion.relax(POSES_11_); PO.update(POSES_11_)
_poses_12 = poses
def poses():
    _poses_12()
    motion.relax(POSES_12_); PO.update(POSES_12_)
_poses_13 = poses
def poses():
    _poses_13()
    motion.relax(POSES_13_); PO.update(POSES_13_)
_poses_14 = poses
def poses():
    _poses_14()
    motion.relax(POSES_14_); PO.update(POSES_14_)
_poses_15 = poses
def poses():
    _poses_15()
    motion.relax(POSES_15_); PO.update(POSES_15_)
_poses_16 = poses
def poses():
    _poses_16()
    motion.relax(POSES_16_); PO.update(POSES_16_)
