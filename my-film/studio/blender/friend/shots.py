from storykit import P, PO, sym
from cinema import *
"""Shot list of "Big Enough for Both of Us" (36.0 s, one beat .45 s, drop 21.6). The plan is in src/films/friend/PLAN.md, the fields um= wash= run= street= rain= splash= bead= are explained at the top of world.py.
P = Patience, blue, ALWAYS picture left, umbrella in his LEFT hand.   M = Motivation, yellow, ALWAYS picture right, later the umbrella in the RIGHT hand.
Everything above the scene list is shared: do not change it, add your own poses with your own prefix (PO.update and A.CLIPS.update in poses()).  Seconds inside a scene count from its start. Never change an `at`."""
import math, zlib
from mathutils import Vector
from cinema import hold, push, pull, travel, track, orbit, crane, rack, glide, mix, ss, _mv
from storykit import PO
from stick_beats import beat, bar, bestdrop, _lines
import stick_acts as A, stick_motion as SMO
P, Q, sym, two = A.P, A.Q, A.sym, A.two
FINISH = "toon"
CAST = dict(P=dict(trait="Patience", name="Patience", col="#3d9bff", mark="scarf", markc="#eef3fa", size=1.),
            M=dict(trait="Motivation", name="Motivation", col="#ffcf2e", mark="headband", markc="#d8382e", size=.94))
VOICE, HUD, EVENTS, SIZE = {}, [], [], {}
GROUND = dict(rainlane=lambda x, y: sum(.15 * ss((x - a + .05) / .10) for a in (1.15, 1.50, 1.85)) if abs(y) < .92 else 0.)   # the same steps as in world.py
LENGTH = 36.0; TAIL = .3
WANT = dict(s1=.10, s2=round(beat(15), 3), s3=12.7, s4=18.2, s5=round(beat(69), 3)); HEAD = WANT["s1"]; GAP = {}; _e = None
for _i, _d, _w in _lines(): GAP.update({_i: round(WANT[_i] - _e, 4)} if _e is not None else {}); _e = WANT[_i] + _d

# ------------------------------------------------------------------ places in the street
PX, MX, V = -.34, .36, 1.15                 # their two lines and their walking speed
DP, DM = (.05, 0.), (2.33, 0.)              # at the door: Patience at the foot of the steps, Motivation on the top step
HANDLE = (2.79, -.34, 1.45)                 # door handle
MIDP, MIDM, MIDG = (-.42, 0.), (.42, 0.), (0., -.17, 1.24)   # `middle` to `take`: the two and the point where the umbrella is held

# ------------------------------------------------------------------ helpers
TIMED = {}
def walk(x, y, dur, poses="p_walk", v=V):
    """keys of a walk toward us that already goes on before the cut and does not stop after it. y = where he is at second 0. poses: a name or [(second, name), ...]: the gestures of the upper body change inside ONE walk (two walks one after the other make the feet slide)"""
    nm = poses
    if not isinstance(poses, str): nm = f"w{zlib.crc32(repr((dur, poses)).encode()) % 10 ** 6}"; TIMED[nm] = (dur, poses)
    Y = lambda t: round(y - v * t, 4); return [(-.6, nm, x, Y(-.5), -90), (-.5, nm, x, Y(dur + .5), -90, dur + 1.)]
def timed(dur, L, fade=.34, step=1 / 15):
    """a movement that lasts 12 s and has the gestures at the right second of the scene (the engine counts a walk from its end)"""
    def at(t):
        p = A.pose(L[0][1], t + 5)
        for a, n in L[1:]: p = A.mixp(p, A.pose(n, t + 5), ss((t - a) / fade))
        return p
    o = 12 - dur - .4; return ("loop", 12., [(0, at(-.5), "l")] + [(round(o + t, 4), at(t), "l") for t in (-.6 + step * i for i in range(int((dur + .9) / step)))] + [(12., at(-.5), "l")])
def along(why, pos, at, lens, to=None, t=(0., 1.), ease=(.4, .5), hand=.25, who="P", _n="track"):
    """camera that walks with them. pos, at: x and z are real, y is counted from Patience (minus = in front of him). to=(pos, at[, lens]): where it ends"""
    q = to or (pos, at)
    def f(c, tr):
        y = c["where"](who, tr)[1]; e = glide((tr / c["dur"] - t[0]) / max(t[1] - t[0], 1e-3), *ease); o = Vector((0, y, 0)); return Vector(pos).lerp(Vector(q[0]), e) + o, Vector(at).lerp(Vector(q[1]), e) + o, mix(lens, q[2] if len(q) > 2 else lens, e), 0.
    return _mv(_n, why, f, hand=hand)
def umP(k, **o): return dict(by="P", hands={"P": ("L", 0.)}, k=k, **o)      # Patience carries it
def umM(k, **o): return dict(by="M", hands={"M": ("R", 0.)}, k=k, **o)      # Motivation carries it
UP = (.31, -.13, 1.25, .30, .03)            # normal: over Motivation
UM = (-.31, -.13, 1.25, -.32, .03)          # the last morning: over Patience
def st(blue=0., gut=0., **k): return dict(blue=blue, gut=gut, front="P", **k)
def sh(at, key, look, cam, act, **k): return dict(at=round(at, 4), key=key, set="rainlane", look=look, cam=cam, act=act, **k)

# ------------------------------------------------------------------ poses. The hand on the umbrella is placed by um=, only the other one counts
MINE = {}
_pose = A.pose
def _moving(nm, t=0.):
    """the engine counts a walk from its end and holds a loop still until then; our own loops go on during the walk"""
    b = A.base(nm); return _pose(nm, t + 40 * A.CLIPS[b][1] if t < 0 and b in MINE else t)
A.pose = _moving
def poses():
    HANG = (.05, -.20, .79)
    PO.update(
        p_stand=P(lean=.05, curl=.25, hands=two((.24, .20, 1.22), HANG)), p_reach=P(hip=(.02, .05, .90), lean=.10, side=.20, tilt=.10, hands=two((.20, .62, 1.40), (.02, -.42, .98)), feet=two((.06, .16, 0), (-.08, -.12, 0))),
        p_tip=P(lean=.10, curl=.2, side=.05, hands=two((.24, .22, 1.30), HANG)), p_give=P(hip=(.03, 0, .915), lean=.16, hands=two((.52, .14, 1.44), HANG), feet=two((.16, .10, 0), (-.18, -.10, 0)), toe=(0, .25)),
        p_low=P(lean=.10, curl=.7, nod=.50, hands=two((.24, .20, 1.22), HANG)), p_open=P(lean=.04, curl=.25, hands=two((.16, .26, .98), HANG)), p_free=P(lean=.03, curl=.15, hands=two((.05, .20, .79), HANG)), p_up=P(lean=.0, curl=.0, nod=-.42, yaw=.35, hands=two((.05, .20, .79), HANG)),
        m_wide=P(lean=-.04, curl=-.3, hands=two((.22, .56, 1.42), (.34, -.08, 1.06))), m_high=P(lean=-.08, curl=-.4, nod=-.12, hands=two((.16, .46, 1.72), (.36, -.04, 1.22))),   # his inner hand stays in front of his own chest: beside him is the handle
        m_in=P(lean=.0, hands=two((.20, .22, .98), HANG)), m_door=P(hip=(.02, 0, .915), lean=.10, hands=two((.08, .20, .80), (.42, -.30, 1.02)), feet=two((.10, .10, 0), (-.10, -.10, 0))), m_sink=P(hip=(0, 0, .90), lean=.10, curl=.9, nod=.30, hands=two((.10, .18, .78), (.36, -.28, .98)), feet=two((.10, .10, 0), (-.10, -.10, 0))),
        m_see=P(lean=.03, curl=.55, nod=.16, hands=sym(.05, .19, .78)), m_take=P(lean=.08, curl=.2, hands=two((.05, .19, .79), (.22, -.24, 1.30))), m_hold=P(lean=.02, hands=two((.05, .20, .79), (.24, -.20, 1.25))), m_nod=P(lean=.05, nod=.42, hands=two((.05, .20, .79), (.24, -.20, 1.25))),
        m_reach=P(hip=(.02, -.05, .90), lean=.10, side=-.20, tilt=-.10, hands=two((.02, .42, .98), (.20, -.62, 1.40)), feet=two((-.08, .12, 0), (.06, -.16, 0))))
    MINE.update(
        p_walk=A.swing_(P(lean=.06, curl=.3, hands=two((.24, .20, 1.22), (.13, -.19, .80))), P(lean=.06, curl=.3, hands=two((.24, .20, 1.22), (-.05, -.20, .80))), .96),
        p_off=A.swing_(P(lean=.03, curl=.15, hands=two((-.05, .20, .80), (.14, -.19, .80))), P(lean=.03, curl=.15, hands=two((.14, .19, .80), (-.05, -.20, .80))), .96),
        m_tell=("loop", 1.35, [(0, PO["m_wide"], "s"), (.40, PO["m_high"], "s"), (.62, PO["m_high"], "s"), (1.0, P(lean=.06, hands=two((.40, .20, 1.16), (.38, -.10, 1.12))), "s"), (1.35, PO["m_wide"], "s")]),
        m_laugh=A.swing_(P(hip=(-.02, 0, .925), lean=-.17, curl=-.25, nod=-.46, hands=two((.24, .26, 1.08), (.22, -.12, 1.10))), P(hip=(-.02, 0, .900), lean=-.09, curl=.25, nod=-.34, hands=two((.25, .22, 1.03), (.22, -.10, 1.05))), .30),
        m_carry=A.swing_(P(lean=.02, hands=two((.15, .19, .80), (.24, -.20, 1.25))), P(lean=.02, hands=two((-.07, .20, .80), (.24, -.20, 1.25))), .86))
    A.POSES.update(PO); A.CLIPS.update(MINE); MINE.update({n: timed(*q) for n, q in TIMED.items()}); A.CLIPS.update(MINE); SMO.BUSY.update(set(MINE) | {k for k in PO if k.startswith(("p_", "m_"))})
    for s in SHOTS: s["clips"] = {k[1]: MINE[k[1]] for K in s["act"].values() for k in K if k[1] in MINE}   # so a changed loop is drawn again

# ------------------------------------------------------------------ framings that are used twice: never change only one of a pair
FRONT = ((.06, -3.35, 1.20), (.06, 0., 1.28), 38)           # gust, again
WIDE_ = lambda why: hold((.03, 6.1, 1.35), (.03, 12.4, 1.16), 50, why)   # lean, nextday
def SIDE(why, m): return along(why, (m * 1.02, -1.50, 1.50), (m * .40, 0., 1.30), 40, to=((m * 1.02, -1.45, 1.28), (m * .42, 0., 1.12)), who="P" if m < 0 else "M")   # shoulder, myshoulder
# ---- b3
b3_SLOW, b3_QUICK = (-.75, 3.20), (-.50, 2.75)
def b3_way(nm, x, y, w, v=V): return [(w[0] - .1, nm, x, round(y - v * w[0], 4), -90), (w[0], nm, x, round(y - v * (w[0] + w[1]), 4), -90, w[1])]
def b3_path(nm, x, ys, D, w): return [(w[0] - .1, nm, x, ys, -90), (w[0], nm, x, round(ys - D, 4), -90, w[1])]
def b3_play(nm, w, f, dur=1.8):
    """f(second of the scene) -> pose, laid under the walk w so that second 0 is the first picture"""
    o = 12 - w[0] - w[1] + .1
    MINE[nm] = ("loop", 12., [(0, f(-.6), "l")] + [(round(o + i / 30, 4), f(i / 30), "l") for i in range(-18, int(dur * 30) + 8)] + [(12., f(-.6), "l")])
def b3_keys(K, t):
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b3_plus(p, hz=0., L=(0, 0, 0), R=(0, 0, 0), **k):
    q = dict(p, **{n: p[n] + v for n, v in k.items()}); q["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + hz); q["hands"] = [tuple(a + b for a, b in zip(h, d)) for h, d in zip(p["hands"], (L, R))]; return q
def b3_arm(t): return math.cos(2 * math.pi * (t - .115) / .993)
b3_G, b3_H = (.24, .20, 1.22), (.05, -.20, .79)
b3_tired = A.P(lean=.08, curl=.45, side=.03, hands=two(b3_G, (.04, -.21, .76)))
b3_listen = A.P(lean=.07, curl=.25, side=.07, tilt=.10, nod=-.06, hands=two(b3_G, (.04, -.21, .77)))
def b3_f_drip(t): return b3_plus(b3_keys([(.3, b3_tired, "s"), (.9, b3_listen, "s"), (1.7, b3_tired, "s")], t), R=(.10 * b3_arm(t), 0, .03 * abs(b3_arm(t))))
b3_up = A.P(hip=(0, 0, .930), lean=-.10, curl=-.4, nod=-.18, hands=two((.22, .36, 1.62), (.36, -.14, 1.32)))
b3_big = A.P(lean=-.04, curl=-.3, tilt=.08, side=.04, hands=two((.26, .46, 1.24), (.36, -.16, 1.10)))
b3_and = A.P(hip=(-.02, 0, .895), lean=.15, curl=.35, hands=two((.48, .22, 1.10), (.40, -.14, 1.04)))
def b3_f_tell(t):
    b = abs(math.sin(math.pi * (t - .25) / .45)); return b3_plus(b3_keys([(0, b3_and, "s"), (.40, b3_up, "b"), (.62, b3_up, "l"), (.95, b3_big, "s"), (1.08, b3_big, "l"), (1.38, b3_and, "i"), (1.50, b3_and, "l"), (1.85, b3_up, "s")], t), L=(0, 0, .03 * b), R=(0, 0, .025 * b), curl=-.15 * b)
b3_OVER, b3_IN = (-.33, 1.934), (-.55, 1.967)
b3_tale = A.P(lean=-.04, curl=-.25, nod=-.08, hands=two((.04, .40, 1.68), b3_H))
b3_tale2 = A.P(lean=.06, curl=.1, nod=.04, hands=two((.06, .44, 1.40), b3_H))
b3_stop = A.P(hip=(-.02, 0, .905), lean=.03, curl=.15, nod=.12, hands=two((.03, .42, 1.50), b3_H))
b3_ask = A.P(hip=(-.02, -.04, .905), lean=.12, side=-.14, tilt=-.18, tw=-.50, curl=.25, nod=.02, hands=two((.12, .21, .82), (.0, -.22, .80)))
def b3_f_ask(t): return b3_keys([(0, b3_tale, "s"), (.30, b3_tale2, "i"), (.52, b3_stop, "o"), (.72, b3_stop, "l"), (1.60, b3_ask, "s")], t)
def b3_f_guard(t): return b3_plus(b3_keys([(.45, b3_listen, "s"), (.80, b3_listen, "l"), (1.10, b3_tired, "o")], t), R=(.10 * b3_arm(t), 0, .03 * abs(b3_arm(t))))
def b3_look(x, y, K, dur=1.8):
    """where the eyes go while he walks. K = [(second, degrees away from straight ahead, + = to the picture left), ...]"""
    O = []
    for i in range(int(dur * 15) + 1): t = i / 15; a = math.radians(b3_num(K, t)); O.append((t, (round(x - 3 * math.sin(a), 3), round(y - V * t - 3 * math.cos(a), 3), 1.5)))
    return O
def b3_num(K, t):
    if t <= K[0][0]: return K[0][1]
    for a, b in zip(K, K[1:]):
        if t < b[0]: return mix(a[1], b[1], ss((t - a[0]) / (b[0] - a[0])))
    return K[-1][1]
b3_ready = [b3_play(*b3_q) for b3_q in (("b3_drip", b3_SLOW, b3_f_drip), ("b3_tell", b3_QUICK, b3_f_tell), ("b3_over", b3_OVER, b3_f_tell), ("b3_ask", b3_QUICK, b3_f_ask), ("b3_guard", b3_SLOW, b3_f_guard))]
# ---- b1
b1_SLOW, b1_QUICK = (-.75, 3.20), (-.50, 2.75)
def b1_way(nm, x, y, w): return [(w[0] - .1, nm, x, round(y - V * w[0], 4), -90), (w[0], nm, x, round(y - V * (w[0] + w[1]), 4), -90, w[1])]
def b1_play(nm, w, f, dur=1.8):
    """f(second of the scene) -> pose, laid under the walk w so that second 0 is the first picture"""
    o = 12 - w[0] - w[1] + .1
    MINE[nm] = ("loop", 12., [(0, f(-.6), "l")] + [(round(o + i / 30, 4), f(i / 30), "l") for i in range(-18, int(dur * 30) + 8)] + [(12., f(-.6), "l")])
def b1_keys(K, t):
    """K = [(second, pose, ease), ...]"""
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b1_plus(p, hz=0., L=(0, 0, 0), R=(0, 0, 0), **k):
    """small movement on top of a pose"""
    q = dict(p, **{n: p[n] + v for n, v in k.items()}); q["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + hz); q["hands"] = [tuple(a + b for a, b in zip(h, d)) for h, d in zip(p["hands"], (L, R))]; return q
def b1_arm(t): return math.cos(2 * math.pi * (t - .115) / .993)
b1_G = (.24, .20, 1.22)
b1_torn = A.P(hip=(.02, -.02, .895), lean=.12, side=.05, tilt=.14, nod=-.10, hands=two(b1_G, (-.06, -.25, .94)))
b1_far = A.P(hip=(.04, .02, .885), lean=.16, side=.19, tilt=.20, nod=-.14, hands=two(b1_G, (-.10, -.36, 1.14)))
b1_sink = A.P(hip=(-.03, -.03, .850), lean=.12, side=.02, curl=.4, hands=two(b1_G, (.06, -.27, .94)))
b1_haul = A.P(hip=(-.06, -.04, .865), lean=.02, side=-.13, tilt=-.10, curl=.2, hands=two(b1_G, (.28, -.23, 1.00)))
b1_there = A.P(hip=(.0, -.01, .880), lean=.14, side=-.03, curl=.6, hands=two(b1_G, (.16, -.22, .84)))
b1_going = A.P(lean=.07, curl=.3, hands=two(b1_G, (.04, -.20, .77)))
def b1_f_gust(t):
    p = b1_keys([(0, b1_torn, "s"), (.42, b1_far, "o"), (.62, b1_sink, "s"), (1.08, b1_haul, "s"), (1.36, b1_there, "i"), (1.75, b1_going, "s")], t); w = ss((t - 1.36) / .4); q = 1 - ss((t - .55) / .3)
    return b1_plus(p, R=(.10 * b1_arm(t) * w, 0, .03 * math.sin(t * 19) * q), side=.02 * math.sin(t * 17) * q)
b1_ho = A.P(hip=(-.04, .01, .905), lean=-.20, curl=-.35, nod=-.46, tilt=.10, side=.05, hands=two((.14, .40, 1.16), (.25, -.05, 1.03)))
b1_hee = A.P(hip=(-.06, 0, .875), lean=.26, curl=.9, nod=.12, hands=two((.24, .22, .92), (.26, -.04, .99)))
def b1_f_laugh(t):
    h = abs(math.sin(math.pi * t / .225)); return b1_plus(b1_keys([(0, b1_ho, "s"), (.62, b1_ho, "l"), (.98, b1_hee, "s"), (1.28, b1_hee, "l"), (1.70, b1_ho, "s")], t), hz=-.018 * h, L=(0, .02 * h, .06 * h), R=(0, 0, .04 * h), curl=.34 * h, lean=.05 * h, nod=.08 * h)
b1_down = A.P(lean=.06, curl=.3, side=.0, hands=two(b1_G, (.04, -.21, .75)))
b1_cold = A.P(hip=(0, .02, .900), lean=.12, curl=1.0, side=.07, tilt=.10, nod=.14, hands=two(b1_G, (.10, -.23, .82)))
b1_more = A.P(hip=(0, .02, .920), lean=.05, curl=.05, side=.09, tilt=.12, nod=-.08, hands=two(b1_G, (.03, -.22, .75)))
def b1_f_cold(t): return b1_plus(b1_keys([(.20, b1_down, "s"), (.45, b1_cold, "o"), (.72, b1_cold, "l"), (1.25, b1_more, "s")], t), R=(.07 * b1_arm(t), 0, .02 * abs(b1_arm(t))), side=.012 * math.sin(t * 40) * ss((t - .40) / .1) * (1 - ss((t - .70) / .15)))
b1_after = A.P(lean=.06, curl=.25, side=.07, tilt=.10, nod=-.10, hands=two(b1_G, (.03, -.20, .77)))
def b1_f_after(t): return b1_plus(b1_keys([(.35, b1_going, "s"), (.90, b1_after, "s"), (1.30, b1_after, "l"), (1.75, b1_going, "s")], t), R=(.11 * b1_arm(t), 0, .03 * abs(b1_arm(t))))
def b1_two(l, r): return dict(hands=two(l, r), el=[A.elbow(l), (-.30, .05, -.95)])
b1_wide = A.P(lean=-.05, curl=-.3, side=.05, tilt=.06, **b1_two((.24, .42, 1.34), (.36, -.12, 1.14)))
b1_huge = A.P(hip=(0, 0, .930), lean=-.13, curl=-.5, nod=-.22, side=.02, **b1_two((.30, .40, 1.60), (.37, -.08, 1.20)))
b1_then = A.P(hip=(-.02, 0, .890), lean=.17, curl=.4, nod=.05, tw=.15, **b1_two((.50, .22, 1.16), (.40, -.12, 1.02)))
b1_this = A.P(lean=.02, side=-.05, tilt=-.10, **b1_two((.32, .38, 1.06), (.40, -.10, 1.26)))
def b1_f_tell(t):
    b = abs(math.sin(math.pi * (t - .25) / .4216)); return b1_plus(b1_keys([(0, b1_wide, "s"), (.36, b1_huge, "b"), (.56, b1_huge, "l"), (.88, b1_then, "i"), (1.02, b1_then, "l"), (1.34, b1_this, "s"), (1.44, b1_this, "l"), (1.80, b1_wide, "s")], t), L=(0, 0, .03 * b), R=(0, 0, .025 * b), curl=-.15 * b)
b1_ready = [b1_play(*b1_q) for b1_q in (("b1_gust", b1_SLOW, b1_f_gust), ("b1_laugh", b1_QUICK, b1_f_laugh), ("b1_cold", b1_SLOW, b1_f_cold), ("b1_after", b1_SLOW, b1_f_after), ("b1_tell", b1_QUICK, b1_f_tell))]
# ---- b4
def b4_path(K, end, step=1 / 30):
    """umbrella keys [(second, five numbers)] as one flowing movement: no stop at the keys in the middle (the plain keys stop at every one)"""
    K = [(k[0], k[1:]) for k in K]; n = len(K) - 1; T = [tuple((K[min(i + 1, n)][1][c] - K[max(i - 1, 0)][1][c]) / (K[min(i + 1, n)][0] - K[max(i - 1, 0)][0]) if 0 < i < n else 0. for c in range(5)) for i in range(n + 1)]
    def at(t):
        t = clamp(t, K[0][0], K[-1][0]); i = max(j for j in range(n) if K[j][0] <= t + 1e-9); (a, p), (b, q) = K[i], K[i + 1]; h = b - a; u = (t - a) / h
        return tuple((2 * u ** 3 - 3 * u * u + 1) * p[c] + (u ** 3 - 2 * u * u + u) * h * T[i][c] + (3 * u * u - 2 * u ** 3) * q[c] + (u ** 3 - u * u) * h * T[i + 1][c] for c in range(5))
    return [(round(i * step, 4), *(round(x, 4) for x in at(i * step))) for i in range(int(end / step) + 2)]
def b4_still(p): return ("loop", 1., [(0, p, "s"), (1., p, "s")])
def b4_slide(a, b, t0, t1, n=9):
    """a hand on a point that slides softly from a to b"""
    return [(-1., 9., "R", a)] + [(round(mix(t0, t1, i / n), 3), 9., "R", tuple(round(mix(p, q, ss(i / n)), 4) for p, q in zip(a, b))) for i in range(1, n + 1)]
b4_moves = MINE.update(dict(
    # hide: head and shoulders still go round to his friend, then the cloth comes down before him and he goes back a little
    b4_peek=b4_still(P(lean=.03, side=-.10, tilt=-.14, tw=-.34, curl=.1, hands=two((.16, .20, .92), (.16, -.20, .92)))),
    b4_back=b4_still(P(lean=-.07, side=.09, tilt=.10, tw=-.10, nod=-.10, curl=-.2, hands=two((.24, .24, 1.06), (.26, -.12, 1.14)))),
    b4_on=("loop", .90, [(0, P(lean=.03, curl=-.1, hands=two((.30, .08, .94), (.34, -.08, 1.34))), "s"), (.45, P(lean=-.05, curl=-.3, nod=-.10, tilt=.06, hands=two((.32, .12, .98), (.40, -.06, 1.12))), "s"), (.90, P(lean=.03, curl=-.1, hands=two((.30, .08, .94), (.34, -.08, 1.34))), "s")]),   # tells on, with the inner hand
    # door: out of breath and still telling, both arms up, then down to the handle
    b4_tell=("once", .60, [(0, P(lean=.05, hands=two((.20, .24, 1.04), (.24, -.24, 1.04))), "s"), (.20, P(lean=-.10, curl=-.4, nod=-.16, hands=two((.20, .46, 1.62), (.30, -.34, 1.56))), "s"), (.34, P(lean=-.09, curl=-.4, nod=-.12, hands=two((.16, .50, 1.66), (.28, -.38, 1.60))), "s"), (.60, P(lean=.04, curl=.1, hands=two((.28, .28, 1.12), (.38, -.28, 1.22))), "s")])))
# ---- b7
def b7_keys(K, t):
    """K = [(second, pose, ease), ...]"""
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b7_plus(p, hz=0., L=(0, 0, 0), R=(0, 0, 0), **k):
    q = dict(p, **{n: p[n] + v for n, v in k.items()}); q["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + hz); q["hands"] = [tuple(a + b for a, b in zip(h, d)) for h, d in zip(p["hands"], (L, R))]; return q
def b7_still(nm, f, dur):
    """f(second) -> pose of somebody who stands: key (0, nm, x, y, degrees)"""
    MINE[nm] = ("loop", 12., [(i / 30, f(i / 30), "l") for i in range(int(dur * 30) + 8)] + [(11.4, f(-.6), "l"), (12., f(0.), "l")])
b7_SLOW, b7_QUICK = (-.75, 3.20), (-.50, 2.75)
def b7_way(nm, x, y, w): return [(w[0] - .1, nm, x, round(y - V * w[0], 4), -90), (w[0], nm, x, round(y - V * (w[0] + w[1]), 4), -90, w[1])]
def b7_play(nm, w, f, dur=1.8):
    """f(second of the scene) -> pose, laid under the walk w"""
    o = 12 - w[0] - w[1] + .1
    MINE[nm] = ("loop", 12., [(0, f(-.6), "l")] + [(round(o + i / 30, 4), f(i / 30), "l") for i in range(-18, int(dur * 30) + 8)] + [(12., f(-.6), "l")])
def b7_arm(t): return math.cos(2 * math.pi * (t - .115) / .993)
b7_G, b7_HANG = (.24, .20, 1.22), (.05, -.20, .77)
b7_E = [(-.95, .25, -.3), (0., -4., -3.)]
b7_AT = (.012, -.192, 1.325)
def b7_grip(dx=0., dz=0.): return (b7_AT[0] + dx, b7_AT[1], b7_AT[2] + dz)
b7_m = A.P(lean=.08, curl=.2, hands=two((.05, .19, .78), (.27, -.33, 1.44)), el=b7_E)
b7_m_sorry = A.P(hip=(0, -.02, .915), lean=.13, curl=.55, side=-.05, tilt=-.08, hands=two((.07, .18, .77), (.27, -.33, 1.44)), el=b7_E)
b7_m_firm = A.P(hip=(-.02, .0, .905), lean=.05, curl=.05, hands=two((.06, .20, .80), (.27, -.33, 1.44)), el=b7_E)
b7_m_push = A.P(hip=(.01, -.05, .905), lean=.10, side=-.10, tilt=-.08, curl=.15, hands=two((.02, .22, .80), (.27, -.33, 1.44)), el=b7_E)
b7_p_up = A.P(lean=.03, curl=.1, hands=two(b7_G, b7_HANG))
b7_p_in = A.P(hip=(0, 0, .930), lean=.0, curl=-.2, nod=-.08, hands=two(b7_G, (.04, -.21, .78)))
b7_p_low = A.P(hip=(-.05, 0, .895), lean=.34, curl=1.15, nod=.55, hands=two(b7_G, (.12, -.18, .74)))
def b7_f_low(t): return b7_plus(b7_keys([(0, b7_p_up, "s"), (.16, b7_p_in, "s"), (.62, b7_p_low, "s"), (.95, b7_plus(b7_p_low, hz=-.008, curl=.12), "s")], t))
def b7_f_sorry(t): return b7_keys([(.25, b7_m, "s"), (.85, b7_m_sorry, "s")], t)
b7_p_hold = A.P(hip=(-.02, 0, .910), lean=.14, curl=.6, nod=.10, hands=two(b7_G, b7_HANG))
b7_p_bowed = A.P(hip=(-.04, 0, .900), lean=.27, curl=1., nod=.40, hands=two(b7_G, b7_HANG))
b7_p_open = A.P(hip=(-.01, 0, .915), lean=.10, curl=.35, hands=two((.27, .17, 1.17), b7_HANG), el=[(-.5, -.15, -1.), (-.95, .25, -.3)])
b7_p_sink = A.P(hip=(0, .01, .920), lean=.04, curl=.10, hands=two((.14, .22, .88), b7_HANG), el=[(-1., .1, -1.), (-.95, .25, -.3)])
def b7_f_letgo(t): return b7_plus(b7_keys([(0, b7_p_bowed, "s"), (.44, b7_p_hold, "s"), (.55, b7_plus(b7_p_hold, hz=-.006, curl=.15), "o"), (1.05, b7_p_open, "s"), (1.25, b7_p_open, "l"), (1.85, b7_p_sink, "s")], t), curl=-.06 * math.sin(t * 2.7))
def b7_f_take(t): return b7_keys([(.18, b7_m, "s"), (.46, b7_m_firm, "o"), (.95, b7_m_firm, "l"), (1.10, b7_plus(b7_m_firm, side=.03), "s"), (1.85, b7_m_push, "s")], t)
b7_CL = [(-1., 3., "R", b7_grip(0., .050)), (.36, 3., "R", b7_grip())] + [(1.15 + .07 * i, 3., "R", b7_grip(-.045 * ss((i + 1) / 11), -.005 * i / 11)) for i in range(11)]
b7_bent = A.P(hip=(-.01, 0, .915), lean=.13, curl=.75, nod=.12, hands=two((.05, .19, .78), (.06, -.19, .78)))
b7_dry = A.P(hip=(0, 0, .925), lean=.02, curl=.05, nod=-.06, tilt=.08, hands=two((.05, .20, .79), (.24, -.45, 1.08)), el=[(-.95, .25, -.3), (-.3, .2, -1.)])
b7_free = A.P(lean=.02, curl=.1, hands=two((.05, .20, .79), (.06, -.20, .79)))
def b7_f_dry(t): w = 1 - ss((t - .55) / .3) * (1 - ss((t - 1.35) / .35)); return b7_plus(b7_keys([(.45, b7_bent, "s"), (.95, b7_dry, "s"), (1.22, b7_dry, "l"), (1.70, b7_free, "s")], t), L=(-.09 * b7_arm(t), 0, .02 * abs(b7_arm(t))), R=(.09 * b7_arm(t) * w, 0, .02 * abs(b7_arm(t)) * w))
b7_c_give = A.P(hip=(0, -.03, .910), lean=.05, side=-.10, tilt=-.08, curl=.1, hands=two((.05, .22, .80), (.24, -.20, 1.25)))
b7_c_ok = A.P(hip=(0, 0, .925), lean=.0, side=.0, curl=-.1, hands=two((.04, .20, .79), (.24, -.20, 1.25)))
b7_c_nod = A.P(hip=(0, 0, .915), lean=.05, curl=.15, nod=.24, hands=two((.05, .20, .79), (.24, -.20, 1.25)))
def b7_f_carry(t): a = math.cos(2 * math.pi * t / .8432); return b7_plus(b7_keys([(0, b7_c_give, "s"), (.50, b7_c_give, "l"), (.95, b7_c_ok, "s"), (1.20, b7_c_nod, "s"), (1.50, b7_c_ok, "s")], t), L=(.11 * a, 0, .03 * abs(a)))
b7_ready = [b7_still(*b7_q) for b7_q in (("b7_low", b7_f_low, .9), ("b7_sorry", b7_f_sorry, .9), ("b7_letgo", b7_f_letgo, 1.8), ("b7_take", b7_f_take, 1.8))] + [b7_play(*b7_q) for b7_q in (("b7_dry", b7_SLOW, b7_f_dry), ("b7_carry", b7_QUICK, b7_f_carry))]
# ---- b2
def b2_still(p): return ("loop", 1., [(0, p, "s"), (1., p, "s")])
def b2_two(p, q, d): return ("loop", d, [(0, p, "s"), (d / 2, q, "s"), (d, p, "s")])
b2_moves = MINE.update(dict(
    # story: "it was THIS wide ... I come nearer, small ... and then it jumped up!"   his inner hand stays in front of him, beside him is the handle
    b2_wide=b2_still(P(lean=-.05, curl=-.3, tilt=.06, hands=two((.24, .48, 1.40), (.30, -.18, 1.02)))),
    b2_small=b2_still(P(hip=(-.02, 0, .89), lean=.26, curl=.7, nod=-.05, hands=two((.42, .13, 1.16), (.42, -.08, 1.12)))),
    b2_burst=b2_two(P(lean=-.12, curl=-.5, nod=-.18, hands=two((.12, .42, 1.78), (.32, -.10, 1.20))), P(lean=-.07, curl=-.4, nod=-.10, tilt=.08, hands=two((.18, .48, 1.62), (.34, -.12, 1.08))), .45),
    # Patience lifts his grey hand a little and looks at it, nobody asks
    b2_palm=b2_still(P(lean=.07, curl=.5, hands=two((.24, .20, 1.22), (.33, -.24, 1.08)))),
    # laugh: bends over his own joke, then the head falls back and the shoulders jump
    b2_fold=b2_still(P(hip=(-.05, 0, .88), lean=.36, curl=.9, nod=.22, hands=two((.24, .12, 1.02), (.26, -.08, 1.06)))),
    b2_ha=b2_two(P(hip=(.03, 0, .925), lean=-.33, curl=-.5, nod=-.62, hands=two((.10, .36, 1.22), (.16, -.12, 1.08))), P(hip=(.01, 0, .885), lean=-.22, curl=.25, nod=-.46, hands=two((.16, .32, 1.08), (.18, -.10, .99))), .30),
    b2_tend=b2_still(P(lean=.02, side=.07, curl=0., nod=-.10, hands=two((.24, .20, 1.22), (.06, -.20, .80)))),
    # greyup: the wet arm hangs a little away from him, so that one sees all of it
    b2_arm=b2_two(P(lean=.06, curl=.3, hands=two((.24, .20, 1.22), (.10, -.27, .81))), P(lean=.06, curl=.3, hands=two((.24, .20, 1.22), (.0, -.28, .80))), .96)))
# ---- b8
b8_SLOW, b8_QUICK = (-.75, 3.20), (-.50, 2.75)
def b8_way(nm, x, y, w): return [(w[0] - .1, nm, x, round(y - V * w[0], 4), -90), (w[0], nm, x, round(y - V * (w[0] + w[1]), 4), -90, w[1])]
def b8_play(nm, w, f, dur):
    """f(second of the scene) -> pose, laid under the walk w so that second 0 is the first picture"""
    o = 12 - w[0] - w[1] + .1
    MINE[nm] = ("loop", 12., [(0, f(-.6), "l")] + [(round(o + i / 30, 4), f(i / 30), "l") for i in range(-18, int(dur * 30) + 8)] + [(12., f(-.6), "l")])
def b8_keys(K, t):
    """K = [(second, pose, ease), ...]"""
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b8_plus(p, hz=0., L=(0, 0, 0), R=(0, 0, 0), **k):
    """small movement on top of a pose"""
    q = dict(p, **{n: p[n] + v for n, v in k.items()}); q["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + hz); q["hands"] = [tuple(a + b for a, b in zip(h, d)) for h, d in zip(p["hands"], (L, R))]; return q
def b8_ap(t): return math.cos(2 * math.pi * (t - .115) / .993)
def b8_am(t): return -math.cos(2 * math.pi * (t - .25) / .843)
b8_G = (.24, -.20, 1.22)
b8_off = A.P(lean=.03, curl=.15, hands=two((.05, .19, .77), (.05, -.19, .77)))
b8_up = A.P(hip=(-.02, 0, .930), lean=-.13, curl=-.45, nod=-.40, hands=two((.02, .20, .78), (.20, -.20, 1.76)), el=[A.elbow((.02, .20, .78)), (.35, .25, -.85)])
b8_him = A.P(hip=(0, .02, .920), lean=.02, curl=.0, side=.08, tilt=.12, hands=two((.05, .20, .77), (.12, -.19, .84)))
b8_mid = A.P(hip=(-.01, 0, .925), lean=-.05, curl=-.15, nod=-.20, hands=two((.03, .20, .78), (.42, -.24, 1.22)))
b8_mid2 = A.P(hip=(-.01, .01, .925), lean=-.05, curl=-.2, nod=-.16, side=.04, tilt=.06, hands=two((.03, .20, .78), (.42, -.24, 1.26)))
def b8_f_look(t):
    a = b8_ap(t); free = 1 - ss(t / .3); return b8_plus(b8_keys([(.0, b8_off, "s"), (.20, b8_mid, "i"), (.44, b8_up, "o"), (.66, b8_up, "l"), (.86, b8_mid2, "i"), (1.14, b8_him, "o")], t), L=(-.10 * a, 0, .02 * abs(a)), R=(.10 * a * free, 0, .015 * math.sin(t * 6)))
b8_bear = A.P(lean=.03, curl=.1, hands=two((.05, .20, .76), b8_G))
b8_lift = A.P(lean=-.04, curl=-.2, nod=-.14, hands=two((.04, .21, .76), b8_G))
b8_yes = A.P(hip=(0, 0, .910), lean=.13, curl=.5, nod=.48, hands=two((.08, .20, .78), b8_G))
b8_proud = A.P(lean=-.03, curl=-.25, nod=-.04, hands=two((.04, .20, .76), b8_G))
def b8_f_nod(t): a = b8_am(t); return b8_plus(b8_keys([(.40, b8_bear, "s"), (.60, b8_lift, "s"), (.84, b8_yes, "s"), (.92, b8_yes, "l"), (1.22, b8_proud, "s")], t), L=(.12 * a, 0, .03 * abs(a)))
b8_down = A.P(lean=.06, curl=.3, hands=two((.04, .21, .75), b8_G))
b8_cold = A.P(hip=(0, -.02, .900), lean=.12, curl=1.0, side=-.07, tilt=-.10, nod=.14, hands=two((.10, .23, .82), b8_G))
b8_more = A.P(hip=(0, -.02, .920), lean=.04, curl=.05, side=-.09, tilt=-.12, nod=-.08, hands=two((.03, .22, .75), b8_G))
b8_wind = A.P(hip=(-.02, -.03, .900), lean=.08, curl=.3, side=-.04, tilt=-.12, nod=-.12, hands=two((.02, .25, .80), b8_G))
def b8_f_cold(t): a = b8_am(t); return b8_plus(b8_keys([(.12, b8_down, "s"), (.34, b8_cold, "o"), (.52, b8_cold, "l"), (.90, b8_more, "s"), (1.30, b8_wind, "s")], t), L=(.07 * a, 0, .02 * abs(a)), side=.012 * math.sin(t * 40) * ss((t - .28) / .1) * (1 - ss((t - .52) / .15)))
b8_brace = A.P(hip=(-.02, .01, .880), lean=.10, curl=.4, side=.03, hands=two((.06, .23, .82), b8_G))
b8_far = A.P(hip=(.04, -.02, .885), lean=.16, side=-.19, tilt=-.20, nod=-.14, hands=two((-.10, .36, 1.14), b8_G))
b8_torn = A.P(hip=(.02, .02, .895), lean=.12, side=-.05, tilt=-.14, nod=-.10, hands=two((-.06, .25, .94), b8_G))
def b8_f_again(t): w = ss((t - .3) / .15); return b8_plus(b8_keys([(0, b8_wind, "s"), (.17, b8_brace, "s"), (.45, b8_far, "i"), (.56, b8_far, "l"), (.90, b8_torn, "s")], t), L=(0, 0, .03 * math.sin(t * 19) * w), side=.02 * math.sin(t * 17) * w)
b8_ha = A.P(hip=(-.03, -.02, .895), lean=-.13, curl=-.2, nod=-.36, side=-.06, tilt=-.08, hands=two((.20, .10, 1.02), (.10, -.30, 1.04)))
def b8_f_ha(t):
    a, w = b8_ap(t), ss((t - .22) / .28); h = abs(math.sin(math.pi * t / .24)) * w; return b8_plus(A.mixp(b8_off, b8_ha, w), hz=-.014 * h, L=(-.10 * a * (1 - w), 0, .03 * h), R=(.10 * a * (1 - w), 0, .05 * h), curl=.28 * h, lean=.04 * h, nod=.06 * h)
def b8_f_off(t): a = b8_ap(t); return b8_plus(b8_off, L=(-.10 * a, 0, .02 * abs(a)), R=(.10 * a, 0, .02 * abs(a)))
b8_ready = [b8_play(*b8_q) for b8_q in (("b8_look", b8_SLOW, b8_f_look, 1.35), ("b8_nod", b8_QUICK, b8_f_nod, 1.35), ("b8_off_", b8_SLOW, b8_f_off, 1.35), ("b8_cold_", b8_QUICK, b8_f_cold, 1.35), ("b8_ha_", b8_SLOW, b8_f_ha, .9), ("b8_again", b8_QUICK, b8_f_again, .9))]
# ---- b5
def b5_keys(K, t):
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b5_still(nm, f, dur):
    """f(second after its key) -> pose of somebody who stands"""
    MINE[nm] = ("loop", 12., [(i / 30, f(i / 30), "l") for i in range(int(dur * 30) + 8)] + [(11.4, f(-.6), "l"), (12., f(0.), "l")])
def b5_round(why, frm, to, r, h, z, lens, t=(0., 1.), ease=(.3, .5), hand=.1):
    """a circle round Patience that also comes nearer: r, h, z = (start, end)"""
    def f(c, tr):
        e = glide((tr / c["dur"] - t[0]) / (t[1] - t[0]), *ease); a = math.radians(mix(frm, to, e)); p = Vector((DP[0], DP[1], mix(*h, e))); return p + Vector((math.sin(a), -math.cos(a), 0)) * mix(*r, e) + Vector((0, 0, mix(*z, e))), p, lens, 0.
    return _mv("orbit", why, f, hand=hand)
b5_FT = two((.10, .10, 0), (-.10, -.10, 0))
b5_sink = A.P(hip=(-.01, 0, .890), lean=.11, curl=1.15, nod=.36, hands=two((.10, .18, .76), (.34, -.27, .97)), feet=b5_FT)
b5_half = A.P(hip=(0, 0, .900), lean=.05, curl=.75, nod=.22, tw=-.22, hands=two((-.05, .22, .79), (-.02, -.25, .80)))
b5_seen = A.P(hip=(-.01, 0, .920), lean=.0, curl=.15, nod=.10, hands=two((-.02, .23, .79), (.0, -.24, .79)))
b5_heavy = A.P(hip=(-.01, 0, .908), lean=.05, curl=.55, nod=.18, hands=two((.05, .21, .77), (.05, -.21, .77)))
b5_from = A.P(hip=(0, 0, .900), lean=.10, curl=.9, nod=.30, hands=two((.10, .18, .78), (.36, -.28, .98)), feet=b5_FT)
def b5_f_out(t): return b5_keys([(0, b5_from, "s"), (.20, b5_sink, "s")], t)
def b5_f_half(t): return dict(b5_half)
def b5_f_see(t): return b5_keys([(0, b5_half, "s"), (.34, b5_seen, "s"), (.70, b5_heavy, "s")], t)
b5_G = (.52, .14, 1.44)
b5_give = A.P(hip=(.03, 0, .915), lean=.15, curl=.05, hands=two(b5_G, (.06, -.20, .79)), feet=two((.16, .10, 0), (-.18, -.10, 0)), toe=(0, .25))
b5_in = A.Q(b5_give, hip=(.03, 0, .921), lean=.12, curl=-.25, hands=two(b5_G, (.05, -.21, .81)))
b5_out = A.Q(b5_give, hip=(.02, 0, .903), lean=.17, curl=.60, nod=.05, hands=two(b5_G, (.08, -.19, .77)))
def b5_f_give(t): return b5_keys([(0, b5_give, "s"), (.62, b5_in, "s"), (1.35, b5_out, "s"), (1.85, b5_give, "s")], t)
b5_ready = [b5_still(*b5_q) for b5_q in (("b5_out", b5_f_out, .9), ("b5_turn", b5_f_half, .9), ("b5_see", b5_f_see, .9), ("b5_give", b5_f_give, 1.8))]
# ---- b6
def b6_keys(K, t):
    """K = [(second, pose, ease), ...]"""
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b6_still(nm, K, dur):
    """a movement of somebody who stands, seconds counted from its key"""
    MINE[nm] = ("loop", 12., [(i / 30, b6_keys(K, i / 30), "l") for i in range(int(dur * 30) + 8)] + [(11.4, b6_keys(K, 0.), "l"), (12., b6_keys(K, 0.), "l")])
b6_heavy = A.P(hip=(-.01, 0, .908), lean=.05, curl=.55, nod=.18, hands=two((.07, .19, .77), (.07, -.19, .77)))
b6_follow = A.P(hip=(.0, -.02, .915), lean=.07, tw=-.38, curl=.25, side=-.04, hands=two((.12, .19, .80), (.03, -.22, .80)))
b6_go = A.P(hip=(.01, 0, .905), lean=.12, curl=.2, hands=two((.08, .20, .79), (.08, -.20, .79)))
b6_G = (.52, .14, 1.44)
b6_FT = dict(feet=two((.16, .10, 0), (-.18, -.10, 0)), toe=(0, .25))
b6_give = A.P(hip=(.03, 0, .915), lean=.15, curl=.05, hands=two(b6_G, (.06, -.20, .79)), **b6_FT)
b6_low = A.P(hip=(.02, 0, .903), lean=.17, curl=.60, nod=.05, hands=two(b6_G, (.08, -.19, .77)), **b6_FT)
b6_lift = A.P(hip=(.04, 0, .922), lean=.10, curl=-.1, hands=two(b6_G, (.04, -.21, .80)), **b6_FT)
b6_HANG, b6_UPG = (.05, -.20, .77), (.24, .20, 1.22)
b6_E = [(-.95, .25, -.3), (0., -4., -3.)]
b6_free = A.P(lean=.05, hands=two((.05, .19, .79), (.12, -.22, .92)))
b6_rise = A.P(hip=(.01, -.02, .915), lean=.10, side=-.05, curl=.2, hands=two((.05, .20, .79), (.33, -.27, 1.26)), el=b6_E)
b6_grab = A.P(hip=(.01, -.03, .910), lean=.12, side=-.07, tilt=-.05, curl=.2, hands=two((.04, .21, .79), (.27, -.33, 1.44)), el=b6_E)
b6_pull = A.P(hip=(-.01, .03, .905), lean=.04, side=.05, curl=.0, hands=two((.05, .22, .80), (.27, -.33, 1.44)), el=b6_E)
b6_wet = A.P(hip=(0, .0, .900), lean=.09, curl=.65, tilt=.06, hands=two((.10, .18, .80), (.27, -.33, 1.44)), el=b6_E)
b6_m = A.P(lean=.08, curl=.2, hands=two((.05, .19, .78), (.27, -.33, 1.44)), el=b6_E)
b6_p_over = A.P(hip=(0, .04, .912), lean=.06, side=.09, curl=.35, hands=two(b6_UPG, b6_HANG))
b6_p_give = A.P(hip=(0, -.01, .905), lean=.02, side=-.02, curl=.25, hands=two(b6_UPG, b6_HANG))
b6_p_up = A.P(lean=.03, curl=.1, hands=two(b6_UPG, b6_HANG))
b6_ready = [b6_still(*b6_q) for b6_q in (
    ("b6_see", [(0, b6_heavy, "s"), (.55, b6_follow, "s"), (.80, b6_go, "s")], 1.8),
    ("b6_wait", [(0, b6_give, "s"), (.50, b6_low, "s"), (1.25, b6_lift, "s"), (1.9, b6_give, "s")], 1.9),
    ("b6_hold", [(0, b6_free, "s"), (.17, b6_rise, "s"), (.32, b6_grab, "s"), (.42, b6_grab, "l"), (.77, b6_pull, "s"), (.98, b6_wet, "s"), (1.22, b6_m, "s")], 1.4),
    ("b6_let", [(0, b6_p_over, "s"), (.92, b6_p_over, "l"), (1.33, b6_p_give, "s"), (1.7, b6_p_up, "s")], 1.9))]
# ---- r1e
r1e_RUN = .34
r1e_down = A.P(lean=.06, curl=.3, hands=two((.03, .24, .73), b8_G))
r1e_cold = A.P(hip=(0, -.02, .905), lean=.10, curl=1.0, side=-.07, tilt=-.10, nod=.14, hands=two((.06, .25, .74), b8_G))
r1e_more = A.P(hip=(0, -.02, .920), lean=.04, curl=.05, side=-.09, tilt=-.12, nod=-.08, hands=two((.02, .25, .73), b8_G))
r1e_wind = A.P(hip=(-.02, -.03, .900), lean=.08, curl=.3, side=-.04, tilt=-.12, nod=-.12, hands=two((.02, .27, .74), b8_G))
def r1e_f_cold(t): a = b8_am(t); return b8_plus(b8_keys([(.12, r1e_down, "s"), (.34, r1e_cold, "o"), (.52, r1e_cold, "l"), (.90, r1e_more, "s"), (1.30, r1e_wind, "s")], t), L=(.07 * a, 0, .01 * abs(a)), side=.012 * math.sin(t * 40) * ss((t - .28) / .1) * (1 - ss((t - .52) / .15)))
r1e_brace = A.P(hip=(-.02, .01, .880), lean=.10, curl=.4, side=.03, hands=two((.04, .26, .74), b8_G))
r1e_far = A.P(hip=(.04, -.02, .885), lean=.16, side=-.17, tilt=-.20, nod=-.14, hands=two((-.08, .42, .86), b8_G))
r1e_torn = A.P(hip=(.02, .02, .895), lean=.12, side=-.05, tilt=-.14, nod=-.10, hands=two((-.05, .33, .80), b8_G))
def r1e_f_again(t): w = ss((t - .3) / .15); return b8_plus(b8_keys([(0, r1e_wind, "s"), (.17, r1e_brace, "s"), (.45, r1e_far, "i"), (.56, r1e_far, "l"), (.90, r1e_torn, "s")], t), L=(0, 0, .015 * math.sin(t * 19) * w), side=.02 * math.sin(t * 17) * w)
r1e_ready = [b8_play(*r1e_q) for r1e_q in (("r1e_cold_", b8_QUICK, r1e_f_cold, 1.35), ("r1e_again", b8_QUICK, r1e_f_again, .9))]
# ---- r1d
r1d_palm = A.Q(b5_give, hip=(-.01, 0, .900), lean=.09, curl=.65, side=-.05, hands=two(b5_G, (.33, -.25, 1.10)))
r1d_sink = A.Q(b5_give, hip=(.01, .01, .893), lean=.17, curl=.95, side=.02, hands=two(b5_G, (.12, -.22, .82)))
def r1d_f_give(t):
    p = b5_keys([(.10, b5_give, "s"), (.62, r1d_palm, "s"), (.92, r1d_palm, "l"), (1.38, r1d_sink, "s"), (1.80, b5_give, "s")], t); w = ss((t - .55) / .15) * (1 - ss((t - 1.0) / .2)); h = p["hands"]
    return dict(p, hands=[h[0], (h[1][0], h[1][1], h[1][2] + .012 * math.sin(t * 38) * w)])
r1d_room = A.Q(b6_give, hip=(-.02, 0, .905), lean=.04, side=.05, curl=.25, hands=two(b6_G, (.14, -.24, .84)))
r1d_ready = [b5_still("r1d_give", r1d_f_give, 1.8), b6_still("r1d_wait", [(0, b6_give, "s"), (.36, b6_low, "s"), (.80, b6_lift, "s"), (1.9, b6_give, "s")], 1.9), b6_still("r1d_back", [(0, b6_lift, "s"), (.40, r1d_room, "s"), (.95, b6_give, "s")], 1.)]
# ---- r1c
r1c_GRIP, r1c_DOWN = (2.652, -.345, 1.482), (2.652, -.345, 1.462)
r1c_moves = MINE.update(dict(
    r1c_tell=("once", .60, [(0, P(lean=.05, hands=two((.18, .22, 1.02), (.20, -.22, 1.02))), "s"), (.20, P(lean=-.07, curl=-.3, nod=-.12, hands=two((.22, .34, 1.30), (.24, -.24, 1.16))), "s"), (.34, P(lean=-.06, curl=-.3, nod=-.08, hands=two((.20, .38, 1.34), (.26, -.26, 1.12))), "s"), (.60, P(lean=.04, curl=.1, hands=two((.18, .26, .98), (.32, -.28, 1.16))), "s")])))
r1c_RAIN = [dict(k="rain", n=430, at=(2.0, 3.7, 0.), box=(3.6, 2.4, 5.2), slant=.15, seed=3), dict(k="rain", n=80, at=(.45, -1.55, 0.), box=(.95, .60, 5.2), slant=.15, seed=8)]
# ---- r1a
r1a_G = (.24, .20, 1.22)
r1a_moves = MINE.update(dict(
    r1a_arm=b2_two(P(lean=.06, curl=.3, hands=two(r1a_G, (.08, -.32, .66))), P(lean=.06, curl=.3, hands=two(r1a_G, (.02, -.33, .66))), .96),   # just out of reach: with every step the hips sink a little, and a hand that is nearly at full reach would make the elbow twitch
    r1a_long=b2_two(P(lean=.06, curl=.3, hands=two(r1a_G, (.09, -.26, .65))), P(lean=.06, curl=.3, hands=two(r1a_G, (-.02, -.26, .65))), .96),
    r1a_burst=b2_two(P(lean=-.12, curl=-.5, nod=-.18, **b1_two((.30, .40, 1.62), (.34, -.10, 1.18))), P(lean=-.07, curl=-.4, nod=-.10, tilt=.08, **b1_two((.28, .44, 1.50), (.34, -.12, 1.08))), .45)))
# ---- r1b
def r1b_two(l, r): return dict(hands=two(l, r), el=[A.elbow(l), (-.45, .10, -.95)])
r1b_up = A.P(hip=(0, 0, .930), lean=-.10, curl=-.4, nod=-.18, **r1b_two((.22, .36, 1.62), (.30, -.05, 1.06)))
r1b_big = A.P(lean=-.04, curl=-.3, tilt=-.06, side=-.03, **r1b_two((.26, .46, 1.24), (.32, -.04, 1.00)))
r1b_and = A.P(hip=(-.02, 0, .895), lean=.15, curl=.35, **r1b_two((.48, .22, 1.10), (.36, -.03, 1.02)))
def r1b_f_tell(t):
    b = abs(math.sin(math.pi * (t - .25) / .45)); return b3_plus(b3_keys([(0, r1b_and, "s"), (.40, r1b_up, "b"), (.62, r1b_up, "l"), (.95, r1b_big, "s"), (1.08, r1b_big, "l"), (1.38, r1b_and, "i"), (1.50, r1b_and, "l"), (1.85, r1b_up, "s")], t), L=(0, 0, .03 * b), R=(0, 0, .02 * b), curl=-.15 * b)
r1b_EL = [(-.35, .55, -.90), (-.7, .7, -.3)]
r1b_tale = A.P(lean=-.04, curl=-.25, nod=-.08, hands=two((.24, .52, 1.40), b3_H), el=r1b_EL)
r1b_tale2 = A.P(lean=.06, curl=.1, nod=.04, hands=two((.30, .50, 1.20), b3_H), el=r1b_EL)
r1b_stop = A.P(hip=(-.02, 0, .905), lean=.03, curl=.15, nod=.12, hands=two((.27, .50, 1.27), b3_H), el=r1b_EL)
r1b_ask = A.P(hip=(-.02, -.04, .905), lean=.12, side=-.14, tilt=-.18, tw=-.50, curl=.25, nod=.02, hands=two((.12, .21, .82), (.0, -.22, .80)), el=r1b_EL)
def r1b_f_ask(t): return b3_keys([(0, r1b_tale, "s"), (.30, r1b_tale2, "i"), (.52, r1b_stop, "o"), (.72, r1b_stop, "l"), (1.60, r1b_ask, "s")], t)
r1b_ready = [b3_play(*r1b_q) for r1b_q in (("r1b_tell", b3_QUICK, r1b_f_tell), ("r1b_ask", b3_QUICK, r1b_f_ask))]
# ---- r2d
r2d_far = A.P(hip=(.03, .0, .885), lean=.13, side=-.05, tilt=-.04, nod=-.10, hands=two((-.05, .36, .82), b8_G))
r2d_torn = A.P(hip=(.02, .02, .895), lean=.11, side=.0, tilt=-.04, nod=-.08, hands=two((-.03, .30, .78), b8_G))
def r2d_f_again(t): w = ss((t - .3) / .2); return b8_plus(b8_keys([(0, r1e_wind, "s"), (.17, r1e_brace, "s"), (.47, r2d_far, "s"), (.90, r2d_torn, "s")], t), L=(0, 0, .012 * math.sin(t * 19) * w), side=.010 * math.sin(t * 17) * w)
r2d_ha = A.P(hip=(-.02, -.01, .905), lean=-.10, curl=-.1, nod=-.30, side=-.03, tilt=-.06, hands=two((.21, .05, .98), (.05, -.20, .78)))
def r2d_f_ha(t):
    a, w = b8_ap(t), ss((t - .16) / .46); h = abs(math.sin(math.pi * t / .24)) * w; return b8_plus(A.mixp(b8_off, r2d_ha, w), hz=-.012 * h, L=(-.10 * a * (1 - w), 0, .015 * h), R=(.10 * a, 0, .02 * abs(a)), curl=.24 * h, lean=.04 * h, nod=.06 * h)
r2d_ready = [b8_play(*r2d_q) for r2d_q in (("r2d_again", b8_QUICK, r2d_f_again, .9), ("r2d_ha_", b8_SLOW, r2d_f_ha, .9))]
# ---- r2c
def r2c_grip(dx=0., dy=0., dz=0.): return (round(b7_AT[0] + dx, 4), round(b7_AT[1] + dy, 4), round(b7_AT[2] + dz, 4))
r2c_CL = [(-1., 3., "R", r2c_grip(-.030, -.030, .060)), (.36, 3., "R", r2c_grip(-.030, -.030, .025))] + [(1.15 + .07 * i, 3., "R", r2c_grip(-.030 - .015 * ss((i + 1) / 11), -.030, .025 - .005 * i / 11)) for i in range(11)]
r2c_p_open = A.P(hip=(-.01, 0, .915), lean=.10, curl=.35, hands=two((.30, .10, 1.12), b7_HANG), el=[(-.6, .10, -1.), (-.95, .25, -.3)])
r2c_p_sink = A.P(hip=(0, .01, .920), lean=.04, curl=.10, hands=two((.10, .20, .84), b7_HANG), el=[(-1., .1, -1.), (-.95, .25, -.3)])
def r2c_f_stay(t): return b7_plus(b7_p_up, hz=.006 * math.sin(t * 3.), curl=.06 * math.sin(t * 3.), R=(.008 * math.sin(t * 2.6), 0, 0))
def r2c_f_held(t): return b7_plus(b7_m, hz=.006 * math.sin(t * 3.4 + 1), curl=.06 * math.sin(t * 3.4 + 1), L=(.008 * math.sin(t * 2.9), 0, 0))
def r2c_f_letgo(t): return b7_plus(b7_keys([(0, b7_p_bowed, "s"), (.44, b7_p_hold, "s"), (.55, b7_plus(b7_p_hold, hz=-.006, curl=.15), "o"), (1.05, r2c_p_open, "s"), (1.25, r2c_p_open, "l"), (1.85, r2c_p_sink, "s")], t), curl=-.06 * math.sin(t * 2.7))
r2c_up = A.P(hip=(-.02, 0, .930), lean=-.13, curl=-.45, nod=-.40, hands=two((.02, .20, .78), (.36, -.27, 1.42)), el=[A.elbow((.02, .20, .78)), (-.25, .35, -.95)])
def r2c_f_look(t):
    a = b8_ap(t); free = 1 - ss(t / .3); return b8_plus(b8_keys([(.0, b8_off, "s"), (.20, b8_mid, "i"), (.44, r2c_up, "o"), (.66, r2c_up, "l"), (.86, b8_mid2, "i"), (1.14, b8_him, "o")], t), L=(-.10 * a, 0, .02 * abs(a)), R=(.10 * a * free, 0, .015 * math.sin(t * 6)))
r2c_ready = [b7_still("r2c_stay", r2c_f_stay, .9), b7_still("r2c_held", r2c_f_held, .9), b7_still("r2c_letgo", r2c_f_letgo, 1.8), b8_play("r2c_look", b8_SLOW, r2c_f_look, 1.35)]
# ---- r2b
r2b_S, r2b_Z = .94, .6
def r2b_curve(K, t):
    """[(second, number), ...] as one flowing line"""
    if t <= K[0][0]: return K[0][1]
    if t >= K[-1][0]: return K[-1][1]
    n = len(K) - 1; m = lambda i: (K[i + 1][1] - K[i - 1][1]) / (K[i + 1][0] - K[i - 1][0]) if 0 < i < n else 0.
    i = max(j for j in range(n) if K[j][0] <= t); (a, p), (b, q) = K[i], K[i + 1]; h = b - a; u = (t - a) / h
    return (2 * u ** 3 - 3 * u * u + 1) * p + (u ** 3 - 2 * u * u + u) * h * m(i) + (3 * u * u - 2 * u ** 3) * q + (u ** 3 - u * u) * h * m(i + 1)
def r2b_foot(K, t):
    """K = [(x, height of the tread, second it leaves, second it lands), ...] -> x, z, toe"""
    for i, (x, z, go, _) in enumerate(K):
        if t <= go or i == len(K) - 1: return x, z, (.45 * ss((t - go + .10) / .10) if i < len(K) - 1 else 0.)
        x1, z1, _, on = K[i + 1]
        if t < on:
            u = (t - go) / (on - go); e = ss(u / .65) if z1 > z else ss((u - .35) / .65); far = min(1., abs(x1 - x) / .3)
            return mix(x, x1, mix(ss(u), u, .35)), mix(z, z1, e) + (.07 if z1 > z else .03) * far * math.sin(math.pi * u), .45 * (1 - ss(u / .6))
def r2b_way(names, keys, way, L, R, X, H, body, end):
    """keys: the two engine keys (second, x); names: a clip for each. X, H: hips in the world; body(t, v): upper body, v = how far the right foot is in front"""
    (t0, x0), (t1, x1, T) = keys
    def clip(at, kx):
        def f(t):
            a, b = r2b_foot(L, t), r2b_foot(R, t); v = clamp(way * (b[0] - a[0]) / .6, -1, 1); p = body(t, v); q = t + .045   # the hips of the engine come .045 s late
            ox = way * (r2b_curve(X, q) - mix(x0, x1, clamp((q - t1) / T))) / r2b_S; hz = (r2b_curve(H, q) + r2b_Z) / r2b_S; dx, dz = ox - p["hip"][0], hz - p["hip"][2]
            return dict(p, hip=(ox, p["hip"][1], hz), hands=[(h[0] + dx, h[1], h[2] + dz) for h in p["hands"]], feet=[(way * (c[0] - kx) / r2b_S, y, (c[1] + r2b_Z) / r2b_S) for c, y in ((a, .10), (b, -.10))], toe=(a[2], b[2]))
        return ("loop", 12., [(i / 30, f(at + i / 30), "l") for i in range(int((end - at) * 30) + 8)] + [(11.4, f(at - .6), "l"), (12., f(at), "l")])
    MINE[names[0]], MINE[names[1]] = clip(t0, x0), clip(t1, x1)
def r2b_arms(p, v, a, w=1.): h = p["hands"]; return dict(p, hands=[(h[0][0] + a * v * w, h[0][1], h[0][2] + .3 * a * v * w), (h[1][0] - a * v * w, h[1][1], h[1][2] - .3 * a * v * w)], tw=p.get("tw", 0) - .16 * v * w)
r2b_climb = A.P(lean=.17, curl=.2, nod=-.08, hands=two((.16, .21, .99), (.16, -.21, .99)))
r2b_dry = A.P(hip=(0, 0, .915), lean=.02, curl=-.05, hands=two((.24, .26, 1.10), (.26, -.24, 1.08)))
r2b_door = A.P(hip=(.02, 0, .915), lean=.10, hands=two((.08, .20, .80), (.36, -.24, 1.06)))
def r2b_f_up(t, v): return r2b_arms(b6_keys([(.70, r2b_climb, "s"), (1.10, r2b_dry, "s"), (1.22, r2b_dry, "l"), (1.60, r2b_door, "s")], t), v, .20, 1 - ss((t - .78) / .25))
def r2b_f_down(t, v): return r2b_arms(b6_keys([(0, b6_heavy, "s"), (.45, b6_follow, "s"), (.80, b6_go, "s")], t), v, .15, ss((t - .50) / .2))
r2b_ready = [
    r2b_way(("r2b_up0", "r2b_up1"), ((-.6, -.45), (-.55, DM[0], 1.65)), 1,
            [(.62, 0., .22, -1), (1.66, .30, .74, .46), (2.424, .45, 9, .98)], [(.15, 0., -.10, -1), (1.28, .15, .48, .20), (2.06, .45, 1.02, .72), (2.236, .45, 9, 1.18)],
            [(-.6, -.50), (-.06, .55), (.20, .98), (.46, 1.46), (.72, 1.87), (.98, 2.23), (1.20, 2.349), (1.9, 2.349)],
            [(-.6, .815), (.16, .815), (.42, .94), (.70, 1.11), (.96, 1.28), (1.15, 1.31), (1.9, 1.31)], r2b_f_up, 1.9),
    r2b_way(("r2b_down0", "r2b_down1"), ((0., DM[0]), (.42, .90, 1.40)), -1,
            [(2.33, .45, .72, -1), (1.70, .30, 1.28, 1.00), (1.00, 0., 9, 1.56)], [(2.33, .45, .42, -1), (1.98, .45, 1.00, .68), (1.35, .15, 1.56, 1.28), (.76, 0., 9, 1.82)],
            [(0, 2.33), (.42, 2.29), (.68, 2.13), (1.00, 1.84), (1.28, 1.53), (1.56, 1.18), (1.82, .92), (2.1, .88)],
            [(0, 1.303), (.68, 1.303), (.86, 1.285), (1.00, 1.165), (1.13, 1.145), (1.28, 1.015), (1.41, .998), (1.56, .865), (1.70, .858), (2.1, .858)], r2b_f_down, 1.9)]
r2b_air = [q.update({"r2b_up0", "r2b_up1", "r2b_down0", "r2b_down1"}) for q in (A.AIRY, A.FAST)]
r2b_ON, r2b_PRESS = (2.622, -.225, 1.522), (2.622, -.225, 1.506)
r2b_EL = [(-.7, .7, -.3), (-.45, .10, -.95)]
r2b_moves = MINE.update(dict(r2b_hold=b4_still(A.P(hip=(.02, 0, .915), lean=.10, hands=two((.08, .20, .80), (.36, -.24, 1.06)), el=r2b_EL, feet=two((.10, .10, 0), (-.10, -.10, 0)))), r2b_sink=b4_still(A.P(hip=(0, 0, .90), lean=.10, curl=.9, nod=.30, hands=two((.10, .18, .78), (.36, -.24, 1.06)), el=r2b_EL, feet=two((.10, .10, 0), (-.10, -.10, 0))))))
# ---- r3a
r3a_G = (.24, .20, 1.22)
r3a_E = [(-.35, .85, -.60), (-.55, .85, -.10)]
r3a_moves = MINE.update(dict(
    r3a_start=b4_still(P(hip=(-.02, .01, .915), lean=-.02, side=.03, curl=-.1, tw=-.12, hands=two(r3a_G, (.14, -.30, .96)), el=r3a_E)),
    r3a_back=b4_still(P(hip=(-.01, .02, .915), lean=-.02, side=.04, curl=-.15, tw=-.38, hands=two(r3a_G, (-.21, -.03, .99)), el=r3a_E))))
# ---- r3b
r3b_push = A.P(lean=.25, curl=.35, nod=-.14, hands=two((.18, .21, .97), (.18, -.21, .97)))
r3b_land = A.P(hip=(0, 0, .890), lean=.15, curl=.40, nod=.02, hands=two((.20, .23, 1.00), (.22, -.22, .98)))
def r3b_f_up(t, v): return r2b_arms(b6_keys([(.70, r3b_push, "s"), (1.22, r3b_land, "s"), (1.46, r2b_dry, "s"), (1.68, r2b_door, "s")], t), v, .22, 1 - ss((t - .95) / .25))
r3b_ready = [r2b_way(("r3b_up0", "r3b_up1"), ((-.6, -.45), (-.55, DM[0], 1.65)), 1,
    [(.62, 0., .22, -1), (1.66, .30, .74, .46), (2.424, .45, 9, .98)], [(.15, 0., -.10, -1), (1.28, .15, .48, .20), (2.06, .45, 1.04, .72), (2.236, .45, 9, 1.26)],
    [(-.6, -.50), (-.06, .55), (.20, .98), (.46, 1.44), (.72, 1.84), (.98, 2.17), (1.20, 2.32), (1.40, 2.352), (1.9, 2.349)],
    [(-.6, .815), (.10, .815), (.20, .785), (.27, .800), (.44, .950), (.53, .940), (.70, 1.105), (.79, 1.095), (.96, 1.250), (1.08, 1.205), (1.26, 1.215), (1.48, 1.312), (1.9, 1.31)], r3b_f_up, 1.9)]
r3b_air = [q.update({"r3b_up0", "r3b_up1"}) for q in (A.AIRY, A.FAST)]
def r3b_print(t, x, y, z):
    """a dark wet footprint that is there from the moment the foot lands: heel and ball. (A flat ring that opens so slowly that it is a small closed spot.) It shows on which step the foot stands"""
    return [dict(k="ring", t=t, at=(x + dx, y, z - .020 + i * .002), flat=True, size=w, dur=2000., col="#15121f") for i, (dx, w) in enumerate(((-.035, 1.75), (.075, 1.95)))]
r3b_STEP = [dict(k="ring", t=-.12, at=(.62, .09, 0.), flat=True, size=.34, dur=.75, col="#cfe0ff")] + [q for t, x, y, z in ((.17, 1.28, -.09, .15), (.43, 1.66, .09, .30), (.69, 2.06, -.09, .45), (.95, 2.424, .09, .462), (1.23, 2.236, -.09, .462)) for q in r3b_print(t, x, y, z)]
# ---- r3c
def r3c_f_cold(t): return b8_plus(r1e_f_cold(t), L=(.02, .075, .085))
r3c_joy = A.P(hip=(-.02, -.01, .910), lean=-.10, curl=-.1, nod=-.30, side=-.03, tilt=-.06, hands=two((.04, .20, .735), (.05, -.20, .75)))
def r3c_f_joy(t): a, w = b8_ap(t), ss((t - .16) / .46); h = abs(math.sin(math.pi * t / .24)) * w; return b8_plus(A.mixp(b8_off, r3c_joy, .5 + .5 * w), hz=-.014 * h, L=(-.10 * a, 0, .01 * abs(a)), R=(.10 * a, 0, .02 * abs(a) + .015 * h), curl=.24 * h, lean=.05 * h, nod=.07 * h)
r3c_ready = [b8_play(*r3c_q) for r3c_q in (("r3c_joy_", b8_SLOW, r3c_f_joy, .9), ("r3c_cold_", b8_QUICK, r3c_f_cold, 1.35))]
def r3c_sag(t): return -.085 * ss((t - .86) / .17) * (1 - ss((t - 1.10) / .42))
r3c_GRIPP = (-.045, -.235, 1.150)
r3c_CL = [(-1., 3., "R", r2c_grip(-.030, -.030, .060)), (.36, 3., "R", r2c_grip(-.030, -.030, .025))] + [(round(.84 + i / 30, 4), 3., "R", r2c_grip(-.030 - .015 * ss((i - 9) / 23), -.030, .025 + r3c_sag(.84 + i / 30))) for i in range(33)]
r3c_UM = b4_path([(0, *MIDG, 0., 0.), (.34, *MIDG, 0., 0.), (.46, *MIDG, .035, 0.), (.66, *MIDG, 0., 0.), (.86, *MIDG, 0., 0.), (1.04, *MIDG[:2], MIDG[2] - .085, .13, 0.), (1.50, *MIDG, -.03, 0.), (1.85, MIDG[0] - .03, *MIDG[1:], -.17, 0.)], 1.85)
SHOTS = [
    sh(0., "gust", "eve1", along("the first look is the fight for the umbrella, we walk with them", *FRONT, hand=.4), dict(P=b1_way("b1_gust", PX - .02, 17., b1_SLOW), M=b1_way("b1_laugh", MX - .02, 17.15, b1_QUICK)),
       um=umP([(0, .43, -.27, 1.50, .64, .12), (.36, .53, -.30, 1.58, .88, .15), (.62, .47, -.27, 1.50, .82, .13), (1.12, .33, -.16, 1.28, .27, .03), (1.35, .36, -.13, 1.23, .40, .03), (1.70, *UP)], gust=[(0, 1.), (.62, 1.), (1.12, .20), (1.38, 0.)]),
       wash=dict(P=.05), run=dict(P=1.6), street=st(.5), rain=dict(n=560, slant=[(0, .55), (.62, .55), (1.4, .16)]), eyes=dict(P=[(0, (.8, 15.6, 2.2)), (1.15, "M")]), hit=[1.35], hitk=.8),
    sh(bar(1), "shoulder", "eve1", SIDE("down his bare arm, there runs the price of this umbrella", -1), dict(P=b1_way("b1_cold", PX, 14.93, b1_SLOW), M=b1_way("b1_tell", MX, 14.95, b1_QUICK)),
       um=umP([(.75, .31, -.15, 1.20, .24, .0), (1.30, .37, -.15, 1.22, .40, .0)]), wash=dict(P=.05), run=dict(P=1.5), street=st(.5), eyes=dict(P=[(0, "M")])),
    sh(bar(2), "lean", "eve1", WIDE_("a still picture lets the viewer find the lean alone"), dict(P=b1_way("b1_after", PX, 12.86, b1_SLOW), M=b1_way("b1_tell", MX, 12.80, b1_QUICK)),
       um=umP([(.35, *UP), (1.0, .37, -.13, 1.26, .40, .03)]), wash=dict(P=.05), run=dict(P=1.), street=st(.6), eyes=dict(P=[(0, "M"), (.35, (.3, 9., 2.3)), (1.1, "M")])),
    sh(bar(3), "story", "eve2", along("first the new thing, his grey forearm, then back to the one who tells and tells and does not see it", (-1.00, -1.42, 1.06), (-.30, 0., 1.06), 33, to=((-1.32, -2.30, 1.24), (.12, 0., 1.22)), t=(.08, .72), _n="pull"), dict(P=walk(PX, 15., 1.8, [(0, "r1a_long"), (.45, "b2_palm"), (1.25, "p_walk")]), M=walk(MX, 14.95, 1.8, [(0, "b2_wide"), (.38, "b2_small"), (.80, "r1a_burst")])), um=umP(UP), wash=dict(P=.30), run=dict(P=.09), street=st(.7, .25), eyes=dict(P=[(0, "M"), (.48, (-.62, 13.75, .95)), (1.12, "M")]),
       later="another evening: it is darker and the grey has reached his forearm"),
    sh(bar(4), "laugh", "eve2", along("we are at the side of the one who has fun and see behind him what he misses", (1.72, -1.98, 1.44), (.13, 0., 1.46), 37), dict(P=walk(PX, 13.0, 1.8, [(0, "p_walk"), (.45, "b2_tend"), (1.35, "p_walk")]), M=walk(MX, 12.92, 1.8, [(0, "b2_fold"), (.16, "b2_ha")])), um=umP([(.62, *UP), (1.35, .37, -.13, 1.28, .47, .03)]), wash=dict(P=.30), run=dict(P=.4), street=st(.7, .3), eyes=dict(P=[(0, "M"), (.42, (.15, 11.2, 2.6)), (1.35, "M")])),
    sh(bar(5), "greyup", "eve2", along("we follow the grey up his arm and the blue down to his hand", (-1.22, -1.25, 1.24), (-.56, 0., 1.13), 54, to=((-1.22, -1.22, 1.04), (-.56, 0., .98)), t=(.35, 1.)), dict(P=walk(PX, 10.86, 1.8, "r1a_arm"), M=walk(MX, 10.8, 1.8, "m_tell")), um=umP(UP), wash=dict(P=[(.1, .30), (1.35, .49)]), run=dict(P=.099), wind=(1.0, .30), street=st(.8, .4), eyes=dict(P=[(0, "M")])),
    sh(bar(6), "stream", "eve2", push((-1.42, 3.75, .34), (-.33, 7.95, .32), 25, "low over the kerb: the water takes his colour and carries it away behind them", by=.06), dict(P=b3_way("b3_drip", PX, 9.05, b3_SLOW, .95), M=b3_way("r1b_tell", .38, 9.0, b3_QUICK, .95)),
       um=umP(UP), wash=dict(P=.49), run=dict(P=.45), street=dict(blue=.9, gut=[(0, .08), (1.5, .60)], pud=.6, front="P"), eyes=dict(P=[(0, "M")])),
    sh(bar(7), "step", "eve2", hold((.04, 4.75, .32), (.04, 6.05, .16), 34, "a still look from the ground: he steps over it and does not even slow down"), dict(P=b3_way("b3_drip", PX, 7.62, b3_SLOW), M=b3_path("b3_over", .09, 7.356, 2.4, b3_OVER)), gait=dict(M="march"),
       um=umP(UP), wash=dict(P=.47), run=dict(P=.6), street=dict(blue=.9, gut=.7, pud=.62, front="P"), splash=[(.02, (-.27, 6.98), "water", .20), (.15, (.02, 6.42), "water", .22), (.58, (-.41, 6.42), "water", .22), (.667, (.17, 5.70), "water", .30)], blur=.4),
    sh(beat(30), "splash", "eve2", push((-1.10, 5.22, .32), (-.02, 6.00, .27), 34, "from the other side and nearer: his own colour jumps up under his foot", by=.08), dict(P=b3_path("b3_drip", -.20, 7.252, 2.184, b3_IN), M=b3_way("b3_tell", .62, 5.72, b3_QUICK)),
       um=umP(UP), wash=dict(P=.47), run=dict(P=.6), street=dict(blue=.9, gut=.7, pud=.62, front="P"), splash=[(.225, (-.11, 6.00), "blue", 1.1), (.26, (-.05, 5.94), "blue", .6), (.67, (-.28, 5.46), "water", .35)], noblob=True),
    sh(bar(8), "heavy", ("eve2", "eve3", .1, 1.3), along("his head comes round and for a moment we hope", (1.46, -1.62, 1.50), (.10, 0., 1.42), 38, to=((1.12, -1.02, 1.50), (.13, -.04, 1.46)), t=(.25, 1.), _n="push"), dict(P=b3_way("b3_guard", PX, 5.32, b3_SLOW), M=b3_way("r1b_ask", .42, 5.00, b3_QUICK, 1.02)),
       um=umP(UP), wash=dict(P=.47), run=dict(P=.45),street=st(1., 1.), rain=dict(n=720, slant=.22),
       eyes=dict(M=b3_look(.42, 5.00, [(0, -8), (.40, -8), (.60, 6), (.76, 12), (1.45, 54), (1.80, 66)]), P=[(0, "M"), (.85, (0., -9., 1.6))])),
    sh(bar(9), "hide", "eve3", along("from the front, so that one sees what his friend does not see: the grey hand goes behind the back, on purpose", (.06, -4.10, 1.50), (.02, 0., 1.26), 45), dict(P=walk(-.42, 3.30, 1.8, [(0, "p_walk"), (.16, "r3a_start"), (.44, "r3a_back")]), M=walk(.44, 3.20, 1.8, [(0, "b4_peek"), (.62, "b4_back"), (.98, "m_in"), (1.25, "b4_on")])),
       um=umP([(.16, .34, -.13, 1.25, .30, .03), (.50, .38, -.13, 1.27, .40, .03), (1.10, .38, -.13, 1.26, .38, .03), (1.70, .35, -.13, 1.25, .32, .03)]),   # it stays over his friend, only a little closer
       wash=dict(P=.47), run=dict(P=.099), street=st(1., 1.), rain=dict(n=720, slant=.22), eyes=dict(M=[(0, (-1.6, 1.95, 1.2)), (.25, (-1.6, 2.25, 1.2)), (1.02, (.36, -9., 1.6))], P=[(0, "M"), (.55, (-.1, -9., 1.9)), (1.30, "M")])),
    sh(bar(10), "door", "porch", hold((1.55, -4.3, 1.45), (1.62, 0., 1.46), 35, "we stay outside with the umbrella while he runs into the dry"), dict(M=[(-.6, "r3b_up0", -.45, 0., 0), (-.55, "r3b_up1", *DM, 0, 1.65)], P=[(0, "p_give", *DP, 0)]), z=dict(M=-r2b_Z),
       um=umP(b4_path([(0, .47, .02, 1.45, .06, 0.), (.22, .50, .02, 1.46, .10, 0.), (.72, .61, .02, 1.48, .46, 0.), (1.02, .60, .02, 1.46, .39, 0.), (1.8, .60, .02, 1.47, .42, 0.)], 1.9)), wash=dict(P=1.1), street=dict(blue=1., gut=1., pool=.6, front=0.), rain=dict(n=0, slant=.15), fx=r1c_RAIN + r3b_STEP, wind=(.03, .05), blur=.6, noblob=True,
       later="they have walked on and are home: the house with the lamp over the door",
       eyes=dict(M=[(0, (3.6, 0., 2.0)), (1.22, (2.75, -.20, 1.45))]), cling=dict(M=[(1.62, 9., "R", r2b_ON)])),
    sh(bar(11), "handle", "porch", hold((1.98, -1.20, 1.78), (2.69, -.26, 1.48), 60, "everything stands still, only his hand decides"), dict(M=[(0, "r2b_hold", *DM, 0), (.36, "r2b_sink", *DM, 0, .55)]), wash=dict(P=1.1), cling=dict(M=b4_slide(r2b_ON, r2b_PRESS, .08, .30) + b4_slide(r2b_PRESS, r2b_ON, .46, .80)[1:]), street=dict(blue=1., gut=1., pool=.8, front=0.), rain=dict(n=300, slant=.10), fstop=8.),
    sh(beat(46), "around", "porch", push((.62, -.75, 1.22), (2.25, 0., 1.78), 34, "from the place of the one who waits: at last he turns around", by=.08), dict(M=[(0, "b5_out", *DM, 0), (.12, "b5_turn", *DM, -82, .38), (.50, "b5_see", *DM, -178, .46)]), wash=dict(P=1.1), street=dict(blue=1., gut=1., pool=.8, front=0.), rain=dict(n=560, slant=.10),
       cling=dict(M=[(-1., .27, "R", (2.640, -.25, 1.452))]), eyes=dict(M=[(0, (2.64, -.25, 1.35)), (.13, (3.0, -.9, 1.5)), (.30, (2.2, -1.5, 1.5)), (.48, (1.2, -1.4, 1.5)), (.62, (.05, 0., 1.5))])),
    sh(bestdrop(), "grey", "porch", without=("rail",), cam=b5_round("round him, from the friend he knew to the half he never looked at", 150, 36, (2.05, 1.80), (1.08, 1.02), (.22, .10), 26, t=(0., .94)), act=dict(P=[(0, "r1d_give", *DP, 0)]),
       um=umP([(0, .56, .14, 1.44, .34, 0.), (.65, .56, .14, 1.45, .33, 0.), (1.35, .56, .14, 1.415, .37, 0.), (1.8, .56, .14, 1.44, .34, 0.)]), wash=dict(P=1.1), run=dict(P=[(0, .7), (1.6, .4)]), street=dict(blue=1., gut=1., pool=1., front=0.), rain=dict(n=520, slant=.10), eyes=dict(P=[(0, (2.33, 0., 1.9)), (.34, (.38, -.27, 1.02)), (1.08, (2.33, 0., 1.9))])),
    sh(bar(13), "flood", "porch", crane((1.44, -2.98, 2.48), (.95, 3., .95), ((.75, -3.3, 4.9), (.15, 5.5, 0.)), 24, "up over the street: this is how long it has been going on"), dict(P=[(0, "r1d_wait", *DP, 0), (.86, "r1d_back", -.27, 0., -12, .55)], M=[(0, "r2b_down0", *DM, 180), (.42, "r2b_down1", .90, 0., 180, 1.40)]), z=dict(M=-r2b_Z),
       um=umP([(0, .56, .14, 1.44, .34, 0.), (.85, .56, .13, 1.43, .35, 0.), (1.50, .48, .10, 1.55, .20, 0.)]), wash=dict(P=1.1), run=dict(P=.4), street=dict(blue=1., gut=1., pool=1., pud=1., wide=1.5, front=0.), rain=dict(n=460, slant=.10),
       eyes=dict(M=[(0, (.05, 0., 1.5)), (.12, (.1, .6, .0)), (.30, (-.7, 5., .0)), (.80, "P")], P=[(0, (2.33, 0., 1.9)), (.95, "M")])),
    sh(bar(14), "middle", "porch", hold((0., -3.1, 1.28), (0., 0., 1.22), 38, "still like a scale: in the middle it covers neither of them"), dict(P=[(0, "b6_let", *MIDP, -72)], M=[(-.7, "stand", 1.35, .05, 180), (-.7, "stand", *MIDM, -108, 1.25), (.58, "b6_hold", *MIDM, -108, .22)]),
       um=dict(by=None, hands={"P": ("L", -.02), "M": ("R", .13, [(.80, 0.), (.95, .51)])}, k=[(0, MIDG[0] - .05, *MIDG[1:], .34, 0.), (.90, MIDG[0] - .05, *MIDG[1:], .27, 0.), (1.33, *MIDG, -.035, 0.), (1.58, *MIDG, 0., 0.)]), cling=dict(M=[(.90, 9., "R", (.012, -.192, 1.375))]),
       wash=dict(P=1.1, M=.03), run=dict(P=.5, M=[(1.2, 0.), (1.7, .5)]), street=dict(blue=1., gut=1., pud=1., front=.4, pool=[(.15, 1.), (1.65, 0.)], wide=[(0, 1.5), (1.65, 1.)]), rain=dict(n=620, slant=.0), eyes=dict(P=[(0, "M"), (.95, (0., -.4, 2.1)), (1.40, "M")], M=[(0, "P"), (.62, (0., -.3, 1.5)), (1.0, (.0, -.4, 2.2)), (1.42, "P")])),
    sh(bar(15), "drops", "porch", hold((0., -3.05, .50), (0., -.25, .62), 34, "from the ground, where the drops fall: one on each outer side"), dict(P=[(0, "r2c_stay", *MIDP, -72)], M=[(0, "r2c_held", *MIDM, -108)]),
       um=dict(by=None, hands={"P": ("L", -.02), "M": ("R", .13, .51)}, k=(*MIDG, 0., 0.)), cling=dict(M=[(-1., 3., "R", b7_grip(0., .050))]), wash=dict(P=1.1, M=.03), run=dict(P=.4, M=.4), street=dict(blue=1., gut=1., pud=1., front=.4, pool=[(0, .30), (.85, 0.)]), rain=dict(n=260, slant=.0),
       bead=[(-1.5, (-.52, -.42), "blue"), (-1.4, (-.36, -.34), "blue"), (-1.3, (-.40, -.56), "blue"), (.20, (-.52, -.46), "blue"), (.45, (.50, -.46), "yel")], splash=[(.20, (-.52, -.46), "blue", .55), (.45, (.50, -.46), "yel", .55)]),
    sh(beat(62), "knew", "porch", push((-.02, -2.05, 1.54), (-.12, 0., 1.42), 40, "a little closer: he knew it on every single walk", by=.08), dict(P=[(0, "b7_low", *MIDP, -72)], M=[(0, "b7_sorry", *MIDM, -108)]),
       um=dict(by=None, hands={"P": ("L", -.02), "M": ("R", .13, .51)}, k=(*MIDG, 0., 0.)), cling=dict(M=[(-1., 3., "R", b7_grip(0., .050))]), wash=dict(P=1.1, M=.03), run=dict(P=.5, M=.5), street=dict(blue=1., gut=1., front=.4), rain=dict(n=460, slant=.0),
       eyes=dict(P=[(0, (.15, -.42, 1.62)), (.18, (-.22, -.75, .0))], M=[(0, "P")])),
    sh(bar(16), "take", "porch", push((-.03, -1.42, 1.16), (-.03, -.10, 1.25), 44, "close on two hands: one closes, one may let go at last", by=.06), dict(P=[(0, "r2c_letgo", *MIDP, -72)], M=[(0, "b7_take", *MIDM, -108)]),
       um=dict(by=None, hands={"M": ("R", .155, .51)}, k=r3c_UM), cling=dict(P=[(-1., .80, "L", r3c_GRIPP)], M=r3c_CL), wash=dict(P=1.1, M=.03), run=dict(P=.4, M=.5), street=dict(blue=1., gut=1., front=.4), rain=dict(n=460, slant=.0),
       eyes=dict(P=[(0, (-.05, -.30, 1.05)), (1.20, "M")], M=[(0, (0., -.17, 1.30)), (.50, "P")])),
    sh(bar(17), "nextday", "morning", WIDE_("the same still picture as before, only the lean is different"), dict(P=b7_way("b7_dry", PX, 12.86, b7_SLOW), M=b7_way("b7_carry", MX, 12.80, b7_QUICK)),
       um=umM([(-.70, -.31, -.13, 1.25, 0., .03), (.70, -.33, -.13, 1.26, -.37, .03), (1.15, *UM)]), wash=dict(P=1.1, M=.05), run=dict(M=r1e_RUN), street=st(.12, .15, yel=.5), rain=dict(n=360, slant=-.10), eyes=dict(M=[(0, "P"), (.9, (.36, 0., 1.6))])),
    sh(bar(18), "look", "morning", along("closer: he cannot believe that it covers him", (-.03, -3.05, 1.42), (-.03, 0., 1.42), 37, to=((-.01, -2.65, 1.44), (-.01, 0., 1.44)), _n="push"), dict(P=b8_way("r2c_look", PX, 10.79, b8_SLOW), M=b8_way("b8_nod", MX - .02, 10.75, b8_QUICK)),
       um=umM(UM), wash=dict(P=1.1, M=.05), run=dict(M=1.), street=st(.12, .15, yel=.5), rain=dict(n=360, slant=-.10), eyes=dict(P=[(0, (-.2, 9.2, 2.6)), (.66, "M")])),
    sh(beat(75), "myshoulder", "morning", SIDE("the mirror of his picture: now the other shoulder pays", 1), dict(P=b8_way("b8_off_", PX, 9.24, b8_SLOW), M=b8_way("r3c_cold_", MX, 9.20, b8_QUICK)),
       um=umM([(.50, -.31, -.15, 1.20, -.24, .0), (.90, -.37, -.15, 1.22, -.40, .0), (1.35, -.35, -.16, 1.26, -.33, .0)], gust=[(.9, 0.), (1.35, .35)]), wash=dict(P=1.1, M=.05), street=st(.12, .15, yel=.6), rain=dict(n=400, slant=[(.9, -.12), (1.35, -.3)]), eyes=dict(P=[(0, "M")])),
    sh(beat(78), "again", "morning", along("the first picture of the film again with exchanged roles", *FRONT, hand=.4), dict(P=b8_way("r3c_joy_", PX - .03, 18.18, b8_SLOW), M=b8_way("r2d_again", MX + .02, 18.035, b8_QUICK)),
       um=umM(b4_path([(0, -.33, -.15, 1.26, -.30, .0), (.14, -.33, -.16, 1.26, -.28, .02), (.50, -.35, -.22, 1.32, -.34, .06), (.95, -.34, -.21, 1.31, -.32, .05)], .95), gust=[(0, .3), (.14, .3), (.50, .55)]), wash=dict(P=1.1, M=.05), street=st(.12, .15, yel=.5), rain=dict(n=520, slant=[(0, -.3), (.3, -.55)]),
       eyes=dict(P=[(0, "M")], M=[(0, (.3, 10., 1.6)), (.12, (-.8, 16., 2.2))]), hit=[.45], hitk=.4),
]
import stick_body; stick_body.on(globals())
