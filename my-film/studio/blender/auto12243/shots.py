from mathutils import Vector
import motion
from storykit import P, PO, sym
from cinema import *
"""Shot list of "Everyone Left Him Behind... Except His Rival." (36.0 s, 160 beats a minute, drop 15.00 = beat(40)). The plan is in src/films/auto12243/PLAN.md.
People: G Gold, B Blue, R Red, P Purple.   Scenes begin at beat(n) of the song. The seconds INSIDE a scene are the ones it was animated in; FIT (below) lays them on the beats, everything of the scene together. Everything above the scene list is shared: do not change a helper or a pose here, add your own with your own prefix.
HOW TWO HANDS HOLD EACH OTHER: one point w = wrist of Gold's right arm.  root of Gold = under(w).  cling=grip("B", w) puts both hands there.  A moving grip: grip("P", [(second, w), ...]) and the same keys through rootz() for Gold's height.
fingers=[WRAP("B", "L", "G", "R"), WRAP("G", "R", "B", "L")] draws the fingers round the wrists (k = 1 closed, 0 open)."""
import math
from cinema import hold, push, pull, travel, track, orbit, crane, rack
from mathutils import Matrix, Vector
from storykit import PO
from stick_beats import beat, bar, _lines
import stick_acts as A, stick_motion as SMO
P, Q, sym, two = A.P, A.Q, A.sym, A.two
FINISH = "round"
CAST = dict(G=dict(trait="You", name="GOLD", col="#ffb71c", mark="scarf", markc="#d8452e", face=True, size=1.),
            B=dict(trait="You", name="BLUE", col="#2f8cf0", mark="cap", markc="#123a78", face=True, build=.88, size=.98),
            R=dict(trait="You", name="RED", col="#e2362e", mark="belt", markc="#3a0f14", face=True, build=1.24, size=1.04),
            P=dict(trait="You", name="PURPLE", col="#7d45d8", mark="headband", markc="#e9ddff", face=True, build=.96, size=1.06, aura="#a65cff"))
VOICE, HUD, EVENTS, GROUND, SIZE = {}, [], [], {}, {}
LENGTH = 36.0
WANT = dict(s1=.10, s2=round(beat(72) + .45, 3), s3=beat(81)); HEAD = WANT["s1"]; GAP = {}; _e = None
for _i, _d, _w in _lines(): GAP.update({_i: round(WANT[_i] - _e, 4)} if _e is not None else {}); _e = WANT[_i] + _d
# ONE light for every scene in the canyon. It is "canyon" of world.py with softer lamps: near the golden gate its lamp stood right in Purple's face (violet became pink, Blue became cyan)
import stick_looks
stick_looks.LOOKS["evening"] =stick_looks.mood("sunset", low="#ffa45e", high="#5c4a94", sky=.80, stars=0., sun=2.5, suncol="#ffd2a4", dir=(.92, .13, -.33), key=60, keycol="#c0b0e0", rimc="#ffd09a", rimk=70, fog="#b06a86", fogat=16., foglen=95., fogk=.80, mist=.0, lamps=.14, flat=.62, tint="#fff6ea", exp=.02)
# ONE beat = .375 s. scene: [(second in the scene as it was animated, second in the scene on the song), ...], the last pair is its end. Poses, grips, fingers, strut, camera, dust and blows move together, so no hand comes loose. No entry = as animated. Where a hand holds the strut while it snaps (drop, tear) the pace after the blow must stay 1: squeezed, the pipe is faster than the hand and the fingers flip open
FIT = dict(open=[(.45, .375), (3.6, 3.75)], trust=[(.9, .75)], loosen=[(.9, .75)], drop=[(.53, .755), (.90, 1.125), (1.275, 1.5)], over=[(.675, .75), (1.333, 1.5)], mem2=[(.933, 1.125)], stop=[(.45, .375), (.867, .75)], back=[(.933, .75)], slip=[(.22, .375), (.433, .75)], price=[(.9, 1.125)],
           turn=[(.9, .75)], tear=[(.075, 0.), (.45, .375), (.825, .75)], leap=[(.092, 0.), (.467, .375)], fall=[(.28, .375), (.467, .75)], reach=[(.433, .375)], catch=[(.45, .375), (.9, .75)], slide=[(.42, .375), (.9, .75)], pull=[(.45, .375), (.98, .75), (1.35, 1.125), (1.8, 1.5)], up=[(.45, .375), (.9, 1.125)],
           both=[(1.8, 1.875)], gold=[(1.8, 1.5)], looks=[(1.8, 1.5)], answer=[(0., .375), (.95, 1.325), (1.22, 1.75), (1.8, 3.0)],   # answer: the song changes its passage on the cut, one beat of silence, then he speaks at the pace of his gestures
 offer=[(.77, .75), (1.52, 1.5)], lock=[(1.8, 1.5)], **{"pass": [(1.8, 1.875)]})
def lay(K, t):
    """second as animated -> second on the song; before the first and after the last pair it goes on at the same pace. A first pair (x, 0) = the scene begins x seconds later in its movement, at full pace"""
    K = K if 0. in K[0] else [(0., 0.), *K]; i = next((i for i in range(1, len(K)) if t <= K[i][0]), len(K) - 1); (a, x), (b, y) = K[i - 1], K[i]; return round(x + (t - a) * (y - x) / (b - a), 4)
def onsong(s):
    F = FIT.get(s["key"])
    if not F: return s
    W, B = (lambda t: lay(F, t)), [(y, x) for x, y in F]; num = lambda x: isinstance(x, (int, float))
    keys = lambda K: [(W(q[0]), *q[1:]) for q in K] if isinstance(K, (list, tuple)) and K and isinstance(K[0], (list, tuple)) else K
    def fing(f): f = dict(f); k = f["k"]; f["k"] = k if num(k) else [keys(q) for q in k] if isinstance(k[0][0], (list, tuple)) else keys(k); f.update({"free": keys(f["free"])} if "free" in f else {}); return f
    s["act"] = {n: [(W(q[0]), *q[1:5], *([round(W(q[0] + q[5]) - W(q[0]), 4)] if len(q) > 5 else [])) for q in K] for n, K in s["act"].items()}
    if "cling" in s: s["cling"] = {n: [(W(a), W(b), *q) for a, b, *q in K] for n, K in s["cling"].items()}
    for f in ("z", "eyes", "eyelight"):
        if f in s: s[f] = {n: keys(K) for n, K in s[f].items()}
    for f in ("strut", "focus"):
        if isinstance(s.get(f), list): s[f] = keys(s[f])
    if "strutgone" in s: s["strutgone"] = W(s["strutgone"])
    if "fingers" in s: s["fingers"] = [fing(f) for f in s["fingers"]]
    if "hit" in s: s["hit"] = [W(t) for t in s["hit"]]
    if "slow" in s: s["slow"] = [(W(a), W(b), k) for a, b, k in s["slow"]]
    if "fx" in s: s["fx"] = [dict(e, t=W(e["t"])) if "t" in e else e for e in s["fx"]]
    fn = s["cam"]["fn"]; s["cam"] = dict(s["cam"], fn=lambda c, t: fn({**c, "dur": F[-1][0] - .5 / 30, "where": lambda n, q: c["where"](n, W(q))}, lay(B, t))); return s
def sh(at, key, set_, cam, act, **k):
    [e.setdefault("col", "#d99a72") for e in k.get("fx", ()) if e["k"] == "dust"]   # dust of the canyon, never grey
    return onsong(dict(at=at, key=key, set=set_, cam=cam, act=act, **{"look": dict(canyon="evening", track="memory")[set_], **k}))   # the engine does not know the moods of world.py by itself
# WHO LIES OR HANGS HEAD DOWN gets no eyes=: the engine counts the look for people who stand. Use nod in the pose (-1.2 = along the body, forward)

# ------------------------------------------------------------------ shared geometry
GA = -160                                   # Gold hangs with his face to the gap and a little to the camera
W0 = (-.45, .02, -.46)                      # Gold's right wrist while Blue holds him
W1 = (-.45, -.32, -1.16)                    # Gold's right wrist when Purple catches him
BLIE, PLIE = (.234, .17, 180), (.25, -.17, 180)   # Blue and Purple lying on plate B, head over the edge
POVER = (-.14, -.17, 180)                   # Purple hanging over the edge, his hips at the edge
def add(a, *b): return tuple(a[i] + sum(q[i] for q in b) for i in range(3))
def turn(q, deg): a = math.radians(deg); return (math.cos(a) * q[0] - math.sin(a) * q[1], math.sin(a) * q[0] + math.cos(a) * q[1], q[2])
def under(w, hand="R", deg=GA, h=1.98): o = turn((.03, -.16 if hand == "R" else .16, h), deg); return (round(w[0] - o[0], 4), round(w[1] - o[1], 4), round(w[2] - o[2], 4))   # root of the one who hangs on wrist w
def ease(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def at_(K, t):
    v = K[0][1]
    for a, b in zip(K, K[1:]):
        if t >= b[0]: v = b[1]
        elif t > a[0]: e = ease((t - a[0]) / (b[0] - a[0])); return tuple(p + (q - p) * e for p, q in zip(a[1], b[1])) if isinstance(a[1], tuple) else a[1] + (b[1] - a[1]) * e
    return v
def held(hand, path, t0=-1., t1=9., off=(0, 0, 0), step=.066):
    """cling that follows a moving point"""
    if isinstance(path[0], (int, float)): return [(t0, t1, hand, add(path, off))]
    a, b = path[0][0], path[-1][0]; n = max(1, math.ceil((b - a) / step)); return [(t0, t1, hand, add(path[0][1], off))] + [(a + (b - a) * i / n, t1, hand, add(at_(path, a + (b - a) * i / n), off)) for i in range(1, n + 1)]
TOPOFF = (.05, -.02, .10)                   # the wrist of the one above lies here from Gold's wrist
def grip(top, w, t0=-1., t1=9., g0=None, g1=None): return {top: held("L", w, t0, t1, TOPOFF), "G": held("R", w, t0 if g0 is None else g0, t1 if g1 is None else g1)}
def rootz(w, h=1.98): return [(w[2] - h + 0., )] if isinstance(w[0], (int, float)) else [(t, round(p[2] - h, 4)) for t, p in w]
def WRAP(who, hand, on, onhand=None, k=((0, 1.), (1, 1.))): return dict(who=who, hand=hand, on=(on, onhand) if onhand else on, k=k)
LOCK = lambda top, k=((0, 1.), (1, 1.)), kg=((0, 1.), (1, 1.)): [WRAP(top, "L", "G", "R", k), WRAP("G", "R", top, "L", kg)]
STRUTD = 1.66                               # Gold's left hand is so far from the hinge
def strutw(deg): a = math.radians(deg); return (round(1.30 - STRUTD * math.cos(a), 4), -.62, round(-.97 - STRUTD * math.sin(a) - .09, 4))   # his left wrist on the strut
def strutpath(K): return [(t, strutw(d)) for t, d in K]
S0 = strutw(4)
ONSTRUT = [WRAP("G", "L", "strut")]
NEAR = ((-.98, -.44, .04), (.07, -.07, -.17), 35)   # camera, target (both counted from Gold's wrist) and lens of the FIRST picture. The last picture uses the same numbers
def near(w, k=1., dz=0.): return (add(w, tuple(q * k for q in NEAR[0]), (0, 0, dz)), add(w, NEAR[1]), NEAR[2])
FALLBITS = lambda t=0., n=9, at=(-.1, -.2, .0), **k: dict(k="bits", t=t, at=at, n=n, **k)
DRIFT = dict(k="drift", n=46)
RUN = dict(brow=-.5)

# ------------------------------------------------------------------ poses
FEAR = dict(brow=1.3, wide=1.35)
_OH = A.POSES["onehand"]
def poses():
    PO.update(
        # Gold hangs on his right hand (Blue, Purple)
        dangle=Q(_OH, nod=-.42, yaw=-.25, **FEAR), danglekick=Q(_OH, side=.04, hands=two((.24, .40, 1.12), (.03, -.16, 1.98)), feet=two((.26, .10, .16), (-.20, -.10, .10)), nod=-.36, yaw=-.1, toe=(.3, .8), **FEAR),
        dangleup=Q(_OH, hands=two((.06, .02, 1.88), (.03, -.16, 1.98)), side=-.02, nod=-.42, brow=.6, wide=1.1),
        # Gold hangs on his left hand (strut)
        strut1=Q(A.mirror(_OH), nod=-.45, yaw=.2, **FEAR), strut2=Q(A.mirror(_OH), side=-.06, hands=two((.03, .16, 1.98), (.22, -.40, 1.05)), feet=two((-.24, .10, .10), (.24, -.10, .18)), nod=-.2, toe=(.8, .3), **FEAR), strutreach=Q(A.mirror(_OH), hip=(0, 0, .955), hands=two((.03, .16, 1.62), (.05, -.16, 1.94)), side=0., feet=two((-.18, .08, .30), (.10, -.10, .16)), nod=-.5, el=[(.1, .9, -.6), (-.2, -.2, -.8)], **FEAR),
        lostgrip=Q(A.mirror(_OH), hands=two((.16, .34, 1.72), (.05, -.16, 1.96)), side=0., feet=two((-.30, .12, .24), (.24, -.12, .10)), nod=-.5, toe=(.8, .4), **FEAR),
        # the one above
        lieover=P(hip=(0, 0, .13), lean=1.54, feet=sym(-.80, .11, .03), toe=(1.4, 1.4), hands=two((.68, .15, -.30), (.34, -.38, .06)), nod=-.25, brow=.9, wide=1.1), lielook=P(hip=(0, 0, .13), lean=1.46, curl=-.4, feet=sym(-.80, .11, .03), toe=(1.4, 1.4), hands=two((.68, .15, -.30), (.34, -.36, .06)), nod=-1.15, yaw=.5, brow=.2),
        hangover=P(hip=(.02, 0, .03), lean=2.72, curl=-.3, feet=two((-.80, .12, .12), (-.74, -.12, .10)), toe=(1.3, 1.3), hands=two((.30, .15, -1.0), (.08, -.30, -.18)), al=(1.08, 1.), nod=-1.05, brow=-.7, wide=1.1), halfover=P(hip=(0, 0, .10), lean=2.10, curl=-.1, feet=sym(-.78, .12, .06), toe=(1.35, 1.35), hands=two((.45, .15, -.70), (.10, -.34, .02)), nod=-.75, brow=-.9, wide=.8),
        dive=P(hip=(0, 0, .55), lean=1.52, curl=-.5, hands=two((.98, .16, .50), (.92, -.18, .58)), feet=two((-.74, .10, .60), (-.70, -.12, .46)), toe=(1.3, 1.3), nod=-.95, brow=-.9, wide=1.2),
        # up over the edge
        climbup=P(hip=(0, 0, .925), lean=.38, hands=two((.62, .24, 1.27), (.62, -.15, 1.50)), feet=two((.02, .10, .10), (-.12, -.10, .16)), toe=(.6, .8), nod=-.3, brow=.4, el=[(-.2, .9, .4), (-.5, .5, -.6)]), kneeup=P(hip=(-.06, 0, .46), lean=.72, hands=two((.42, .22, .04), (.44, -.15, .46)), feet=two((.10, .20, .02), (-.46, -.11, .03)), toe=(0, 1.1), nod=-.2, brow=.4), allfours=P(hip=(-.14, 0, .40), lean=1.05, curl=.6, hands=two((.42, .20, .04), (.46, -.17, .06)), feet=sym(-.50, .11, .03), toe=(1.2, 1.2), nod=-.05, brow=.7),
        haul=P(hip=(-.02, 0, .50), lean=.45, hands=two((.50, .15, .40), (.34, -.20, .50)), feet=two((-.42, .11, .03), (.30, -.13, 0)), toe=(.9, 0), nod=0., brow=-.8), haulback=P(hip=(-.24, 0, .34), lean=-.30, hands=two((.32, .15, .60), (-.10, -.34, .30)), feet=two((.22, .12, 0), (.30, -.14, 0)), nod=.1, brow=-.6),
        # talk
        kneelG=P(hip=(-.10, 0, .47), lean=.26, curl=.7, nod=.06, hands=sym(.16, .15, .50), feet=sym(-.46, .11, .03), toe=(1.2, 1.2), brow=.7), kneelG2=P(hip=(-.10, 0, .47), lean=.18, curl=.6, nod=-.05, hands=sym(.18, .15, .52), feet=sym(-.46, .11, .03), toe=(1.2, 1.2), brow=.9, wide=1.15), kneelP=P(hip=(-.05, 0, .50), lean=.12, hands=two((.02, .24, .56), (.30, -.14, .60)), feet=two((-.42, .11, .02), (.27, -.12, 0)), toe=(.9, 0), nod=.02, brow=-.1), kneelP2=P(hip=(-.05, 0, .505), lean=.05, hands=two((.02, .24, .57), (.30, -.14, .60)), feet=two((-.42, .11, .02), (.27, -.12, 0)), toe=(.9, 0), nod=.0, brow=.15),
        giveL=P(hip=(-.02, 0, .89), lean=.40, hands=two((.52, .15, 1.0), (.0, -.22, .80)), feet=two((.12, .12, 0), (-.20, -.13, 0)), nod=.12, brow=.2), sitG=P(hip=(-.05, 0, .15), feet=two((.52, .16, 0), (.36, -.14, 0)), hands=two((-.16, .30, .05), (.24, -.16, .42)), lean=-.12, curl=.6, nod=-.25, brow=.7), sitGup=P(hip=(-.05, 0, .15), feet=two((.52, .16, 0), (.36, -.14, 0)), hands=two((-.16, .30, .05), (.50, -.16, .95)), lean=.05, curl=.4, nod=-.25, brow=.5),
        lockG=P(hip=(-.02, 0, .15), feet=two((.50, .18, 0), (.34, -.16, 0)), hands=two((-.14, .30, .05), (.03, -.16, 1.175)), lean=.02, side=-.08, tilt=.14, nod=-.42, yaw=-.25, brow=.25, wide=1.05), lockP=P(hip=(-.04, 0, .90), lean=.20, curl=.2,hands=two((.56, .15, 1.16), (.10, -.24, .80)), feet=two((.16, .12, 0), (-.26, -.13, 0)), nod=.20, brow=.15),
        # memory
        beg=P(hip=(0, 0, .14), lean=1.24, curl=-.3, feet=sym(-.80, .12, .03), toe=(1.4, 1.4), hands=two((.46, .30, .05), (.95, -.10, .54)), nod=-1.05, yaw=-.15, brow=1.2), begdown=P(hip=(0, 0, .13), lean=1.38, curl=0., feet=sym(-.80, .12, .03), toe=(1.4, 1.4), hands=two((.46, .30, .05), (.92, -.30, .28)), nod=-.80, yaw=-.1, brow=1.2),
        # Purple at the line
        calmP=P(lean=-.03, curl=-.25, hands=sym(.02, .20, .80), feet=APART_, brow=-.15), inhale=P(hip=(0, 0, .93), lean=-.08, curl=-.6, nod=-.08, hands=sym(-.02, .22, .83), feet=APART_, brow=.0, wide=.55), coil=P(hip=(-.06, 0, .72), lean=.66, curl=.2, hands=two((.42, .24, .86), (-.30, -.36, .98)), feet=two((.22, .12, 0), (-.34, -.12, 0)), toe=(0, .6), nod=-.45, brow=-1., wide=1.15))
    A.FREE.update({"dangle", "danglekick", "dangleup", "strut1", "strut2", "strutreach", "lostgrip", "climbup"}); A.AIRY.add("dive")
    A.LOW.update({"lieover", "lielook", "hangover", "halfover", "kneeup", "allfours", "haul", "haulback", "kneelG", "kneelG2", "kneelP", "kneelP2", "sitG", "sitGup", "lockG", "beg", "begdown"}); SMO.BUSY.update({"beg", "begdown", "lockG", "sitGup"})
APART_ = A.APART

# ------------------------------------------------------------------ values that several scenes use
G0 = under(W0); GS = under(S0, "L"); G1 = under(W1)
XP, LINE = 28.20, 28.60                     # Purple's place before the line
CATCH = [(0, W1), (.42, W1), (.56, add(W1, (0, 0, -.07))), (.80, add(W1, (0, 0, -.05)))]
SLIDE = [(0, add(W1, (.08, 0, -.05))), (.42, add(W1, (0, 0, -.07)))]
PULL = [(0, add(W1, (0, 0, -.06))), (.45, add(W1, (0, 0, -.06))), (.82,add(W1, (0, 0, .28))), (1.35, add(W1, (0, 0, .25))), (1.75, (-.45, -.32, -.42))]
TEAR = [(0, 6), (.40, 6), (.52, 15), (.64, 13.5), (.9, 14)]
UPW = [(0, (.27, .30, .30)), (.15, (.27, .30, .30)), (.70, (.72, .30, .46))]
GK, PK = (1.50, -.35), (3.0, -.75)          # where the two kneel and talk
OW = (2.02, -.16, .98)                      # wrist of Gold when he takes the hand
LG = (1.50, 0.); LW = add((LG[0], LG[1], 0), turn((.03, -.16, 1.175), GA))   # last scene: Gold's place and his wrist
GRIPB, GRIPP = grip("B", W0), grip("P", W1)

# ---- b5
b5_Y = -.46   # clear of the shine of the gate, a flat card that stands at y 0 and cut his far arm
b5_X = 26.30
b5_K = .084
b5_VT = 6.3
b5_VL = 6.6
POSES_0_ = dict(
    b5_look=P(hip=(0, 0, .885), lean=.03, curl=.15, hands=sym(.04, .20, .79), feet=APART_, brow=.35, wide=1.05),
    b5_in=P(hip=(0, 0, .895), lean=-.09, curl=-.75, nod=-.10, hands=sym(-.03, .23, .84), feet=APART_, brow=.45, wide=.95),
    b5_shut=P(hip=(0, 0, .895), lean=-.10, curl=-.80, nod=.10, hands=sym(-.03, .23, .845), feet=APART_, brow=.1, wide=.12),
    b5_pivot=P(hip=(.02, 0, .79), lean=.20, curl=.1, tw=-.30, nod=.0, hands=two((.12, .34, .98), (-.10, -.30, .94)), feet=two((.05, .19, 0), (.03, -.21, 0)), brow=-.75, wide=1.02),
    b5_set=P(hip=(-.05, 0, .60), lean=.84, curl=.1, nod=-.58, hands=two((.44, .22, .66), (-.30, -.30, .86)), feet=two((.24, .13, 0), (-.38, -.13, 0)), toe=(0, .75), brow=-.9, wide=1.05),
    b5_drive=P(hip=(.10, 0, .78), lean=.36, nod=-.26, hands=two((-.16, .24, .98), (.36, -.16, 1.18)), feet=two((.24, .13, 0), (-.38, -.13, 0)), toe=(0, .9), brow=-.9, wide=1.2))
def b5_foot(t): return (b5_X - b5_VL * t + .25, -.20 + b5_K * b5_VL * t, 0)
# ---- b4
b4_Y = -.46   # the same place as b5_Y
b4_prop = dict(feet=sym(-.72, .13, .03), toe=(1.4, 1.4))
b4_L = (.10, .23, 2.04)
def b4_wrist(deg, out):
    """his wrist on the strut, `out` metres farther to its loose end than usual, and a little lower: the palm stays under the strut, so the fingers never change sides"""
    a = math.radians(deg); w = strutw(deg); return (round(w[0] - out * math.cos(a), 4), w[1], round(w[2] - .035 - out * math.sin(a), 4))
b4_SINK = [(0, 4), (.10, 4), (.24, 6.6), (.35, 5.7), (.45, 6)]
b4_PATH = [(0, b4_wrist(4, 0)), (.10, b4_wrist(4, .008)), (.24, b4_wrist(6.6, .035)), (.35, b4_wrist(5.7, .045)), (.45, b4_wrist(6, .05))]
b4_o = turn(b4_L, GA)
b4_R = (S0[0] - .02 - b4_o[0], S0[1] - b4_o[1])
POSES_1_ = dict(
    b4_reach0=P(hip=(0, 0, .19), lean=.84, curl=-.2, hands=two((.40, .30, .05), (.72, -.17, .52)), nod=-.56, yaw=-.26, brow=1.5, wide=1.1, **b4_prop),
    b4_reach=P(hip=(.02, 0, .20), lean=.66, curl=-.4, tw=.22, hands=two((.40, .30, .05), (.92, -.14, .80)), nod=-.56, yaw=-.34, brow=1.7, wide=1.25, **b4_prop),
    b4_sink=P(hip=(0, 0, .17), lean=.94, curl=.3, tw=.08, hands=two((.40, .30, .05), (.84, -.17, .44)), nod=-.55, yaw=-.46, tilt=.10, brow=1.6, wide=1., **b4_prop),
    b4_look=P(hip=(-.01, 0, .885), lean=-.03, curl=-.2, tw=-.70, yaw=-2.25, nod=.06, hands=two((.17, .15, .82), (-.15, -.22, .82)), feet=APART_, brow=.25, wide=1.15),
    b4_look2=P(hip=(-.03, 0, .880), lean=-.01, curl=-.1, tw=-.76, yaw=-2.36, nod=.13, hands=two((.18, .14, .82), (-.17, -.22, .83)), feet=APART_, brow=.80, wide=1.3),
    b4_slip=Q(A.mirror(_OH), hands=two(b4_L, (.24, -.36, 1.10)), side=-.05, tilt=.34, nod=-.42, yaw=.22, brow=1.1, wide=1.25),
    b4_slip2=Q(A.mirror(_OH), hands=two(b4_L, (.20, -.24, 1.42)), side=-.08, tilt=.40, nod=-.50, yaw=.30, brow=1.4, wide=1.35))
BUSY_1_ = {"b4_reach0", "b4_reach", "b4_sink", "b4_look", "b4_look2"}
# ---- b1
b1_free = A.FREE.update({"b1_fear", "b1_fear2", "b1_slip", "b1_pain", "b1_up", "b1_miss", "b1_trust", "b1_nod", "b1_end", "b1_end2"})
b1_low = A.LOW.update({"b1_strain", "b1_haul", "b1_glance", "b1_hold", "b1_seered", "b1_seegold"})
def b1_hang(left, fl, fr, **k): return Q(_OH, **{**dict(hip=(-.02, -.02, .915), hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.5, .7), tilt=.06, lz=1.2, brow=1.45, wide=1.35), **k})
def b1_lie(right=(.34, -.38, .06), **k): return P(**{**dict(hip=(0, 0, .13), lean=1.54, feet=sym(-.80, .11, .03), toe=(1.4, 1.4), hands=two((.68, .15, -.30), right), nod=-.25, brow=.9, wide=1.1), **k})
POSES_2_ = dict(
    # his left hand stays inside y .30: the strut lies next to him at that side and he must not touch it yet
    b1_fear=b1_hang((.24, .28, 1.16), (.26, .10, .18), (-.20, -.10, .10), nod=-.42, yaw=-.08, side=.02),
    b1_fear2=b1_hang((.14, .33, 1.30), (-.16, .10, .12), (.24, -.10, .24), nod=-.36, yaw=.06, side=-.07),
    b1_slip=b1_hang((.40, .22, 1.62), (.36, .12, .36), (-.12, -.11, .26), nod=-.58, yaw=0., side=-.02, curl=.4, brow=1.7),
    b1_pain=b1_hang((.28, .22, 1.36), (-.10, .10, .22), (.16, -.10, .30), nod=-.16, yaw=.05, side=-.06, curl=.5, brow=1.1, wide=.55),
    b1_up=b1_hang((.02, .27, 1.93), (.10, .10, .34), (-.24, -.10, .14), nod=-.66, yaw=-.05, side=-.03, brow=1.3),
    b1_miss=b1_hang((.40, .09, 1.44), (-.20, .11, .14), (.22, -.10, .22), nod=-.50, yaw=-.12, side=.05, brow=1.6),
    b1_end=b1_hang((.30, .15, 1.08), (.22, .10, .16), (-.18, -.10, .08), nod=-.44, yaw=-.08, side=.02),
    b1_end2=b1_hang((.32, .14, 1.26), (-.16, .10, .12), (.24, -.10, .24), nod=-.36, yaw=.06, side=-.05),
    b1_trust=b1_hang((.28, .16, 1.06), (.08, .08, .10), (-.08, -.09, .06), nod=-.86, yaw=.10, side=.13, tilt=-.10, brow=.55, wide=1.15, lz=.5),
    b1_nod=b1_hang((.28, .16, 1.09), (.02, .08, .07), (.02, -.09, .08), nod=-.64, yaw=.10, side=.13, tilt=-.10, brow=.35, wide=1., lz=.7),
    b1_hold=b1_lie(),
    b1_strain=b1_lie((.44, -.40, .05), lean=1.58, nod=-.12, brow=1.4, wide=1.3),
    b1_haul=b1_lie((.30, -.40, .05), lean=1.45, curl=-.3, nod=-.30, brow=-.7, wide=.9),
    b1_glance=b1_lie((.32, -.40, .06), lean=1.42, curl=-.5, nod=.18, yaw=1.60, tilt=-1.1, brow=.5, wide=1.2),   # chin up, over his left shoulder to the finish
    b1_seegold=b1_lie((.34, -.40, .06), lean=1.55, nod=-.05, yaw=.10, brow=.8),
    b1_seered=b1_lie((.30, -.40, .05), lean=1.40, curl=-.6, nod=-1.15, yaw=0., brow=.7, wide=1.3))
b1_dn = lambda K: [(t, add(W0, (0, 0, d))) for t, d in K]
b1_SG = [(0, 0.), (.43, 0.), (.52, -.045), (1.33, -.055), (1.62, 0.)]
b1_SB = [(0, 0.), (.43, 0.), (.52, -.034), (1.33, -.042), (1.62, 0.)]
b1_ZG = [(t, round(G0[2] + d, 4)) for t, d in b1_SG]
b1_G = lambda K: [(t, n, *G0[:2], GA, *d) for t, n, *d in K]
b1_B = lambda K: [(t, n, *BLIE, *d) for t, n, *d in K]
# ---- b8
b8_ZA = -.865
b8_ZC = -.965
b8_ZE = -1.10
b8_WA = (W1[0], W1[1], b8_ZA)
b8_EDGE = (.055, .20, .055)
b8_FOOT = (-1.005, .10, .205)
b8_EL = [(-.1, .95, .25), (.5, .8, .3)]
def b8_lin(K, t):
    v = K[0][1]
    for a, b in zip(K, K[1:]):
        if t >= b[0]: v = b[1]
        elif t > a[0]: return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0])
    return v
def b8_path(z, dur, x=0., y=0.):
    """the wrist, a point for every tick; z, x, y: numbers or keys [(second, metres)]"""
    f = lambda k, t: k if isinstance(k, (int, float)) else b8_lin(k, t)
    return [(i / 30, (W1[0] + f(x, i / 30), W1[1] + f(y, i / 30), f(z, i / 30))) for i in range(round(dur * 30) + 1)]
def b8_root(z, h, dur): return [(i / 30, round(b8_lin(z, i / 30) - b8_lin(h, i / 30), 4)) for i in range(round(dur * 30) + 1)]
b8_RG = [(0, b8_ZA - .13), (.27, b8_ZA - .085), (.45, b8_ZA)]
b8_RP = [(0, b8_ZA + .50), (.18, b8_ZA + .465), (.32, b8_ZA + .36), (.45, b8_ZA + .12)]
b8_CZ = [(0, b8_ZA), (.16, b8_ZA), (.24, b8_ZA - .012), (.32, b8_ZA - .045), (.40, b8_ZA - .09), (.45, b8_ZA - .122), (.50, b8_ZA - .114), (.58, b8_ZA - .092), (.70, b8_ZA - .104), (.9, b8_ZC)]
b8_CH = [(0, 1.945), (.08, 1.945), (.16, 1.955),(.24, 1.975),(.30, 1.995), (.50, 1.995), (.58, 1.982), (.70, 1.993), (.9, 1.99)]
b8_SZ = [(0, b8_ZC), (.40, b8_ZE), (.45, b8_ZE - .022), (.56, b8_ZE + .018), (.70, b8_ZE - .004), (.9, b8_ZE + .004)]
b8_SH = [(0, 1.99), (.45, 1.995), (.56, 1.98), (.70, 1.99), (.9, 1.985)]
POSES_3_ = dict(
    # Purple
    b8_lunge=P(hip=(0, 0, .115), lean=1.90, curl=-.3, feet=two(b8_FOOT, (-1.0, -.16, .03)), toe=(1.55, 1.35), hands=two((.30, .15, -.40), (.0, -.35, .05)), nod=-.80, yaw=.5, brow=-.7, wide=1.15, el=b8_EL),
    b8_grab=P(hip=(0, 0, .115), lean=2.20, curl=-.3, feet=two(b8_FOOT, (-1.0, -.16, .03)), toe=(1.55, 1.35), hands=two((.40, .15, -.80), (.0, -.35, .05)), nod=-.90, yaw=.8, brow=-.8, wide=1.2, el=b8_EL),
    b8_yank=P(hip=(0, 0, .105), lean=2.40, curl=-.2, feet=two(b8_FOOT, (-.985, -.18, .14)), toe=(1.55, 1.2), hands=two((.40, .15, -.95), (.0, -.35, .05)), nod=-.80, yaw=.85, brow=-1., wide=1.3, el=b8_EL),
    b8_slid=P(hip=(0, 0, .070), lean=2.80, curl=-.2, feet=two((-.998, .10, .193), (-.90, -.22, .33)), toe=(1.55, 1.2), hands=two((.30, .15, -1.05), (-.14, -.35, .05)), nod=-.75, yaw=.85, brow=-1., wide=1.3, el=b8_EL),
    b8_holds=P(hip=(0, 0, .075), lean=2.74, curl=-.35, feet=two((-.998, .10, .193), (-.995, -.18, .05)), toe=(1.55, 1.35), hands=two((.30, .15, -1.05), (-.14, -.35, .05)), nod=-.85, yaw=.7, brow=-.9, wide=.8, el=b8_EL),
    # Gold on his right arm
    b8_float=P(hip=(-.02, -.02, .955), side=-.06, hands=two((-.08, .44, 1.62), (.05, -.16, 1.90)), feet=two((.24, .12, .30), (.02, -.10, .20)), toe=(.5, .8), nod=-.48, yaw=.10, brow=1.3, wide=1.35),
    b8_taut=P(hip=(-.02, -.02, .955), side=-.10, hands=two((-.16, .42, 1.40), (.03, -.16, 1.98)), feet=two((-.03, .07, .03), (.05, -.08, .0)), toe=(.9, .9), nod=-.40, yaw=.30, brow=1.3, wide=1.35),
    b8_kick=P(hip=(.02, -.02, .96), side=-.10, lean=-.04, hands=two((-.18, .38, 1.04), (.03, -.16, 1.98)), feet=two((.32, .10, .26), (-.27, -.09, .16)), toe=(.4, 1.0), nod=-.44, yaw=.35, brow=1.3, wide=1.3),
    b8_back=P(hip=(-.16, -.02, .97), side=-.08, lean=.17, hands=two((-.26, .40, 1.10), (.03, -.16, 1.98)), feet=two((-.42, .07, .16), (-.28, -.08, .08)), toe=(1., 1.), nod=-.55, yaw=.30, brow=1.3, wide=1.35),
    b8_forth=P(hip=(.10, -.02, .965), side=-.06, lean=-.10, hands=two((-.06, .56, 1.42), (.03, -.16, 1.98)), feet=two((.28, .07, .14), (.12, -.08, .05)), toe=(.4, .7), nod=-.40, yaw=.25, brow=1.1, wide=1.2),
    b8_both=P(hip=(-.01, -.01, .96), side=-.03, lean=.0, hands=two((.086, -.05, 1.90), (.03, -.16, 1.98)), feet=two((-.08, .06, .08), (.05, -.08, .03)), toe=(.8, .8), nod=-.42, yaw=.15, brow=.6, wide=1.1))
b8_free = A.FREE.update({"b8_lunge", "b8_grab", "b8_yank", "b8_holds", "b8_float", "b8_taut", "b8_kick", "b8_back", "b8_forth", "b8_both"})
b8_air = A.AIRY.add("b8_slid")
b8_low = A.LOW.update({"b8_lunge", "b8_grab", "b8_yank", "b8_holds", "b8_slid"})
b8_BRACE = [(-1, 9, "R", b8_EDGE)]
# ---- b6
def b6_with(who, why, keys, hand=.2):
    """goes along with a runner exactly (no lag), and swings around him on the way: keys = [(progress, camera, target, lens)], both counted from his place on the ground"""
    path = travel(keys, why, hand=hand)
    def fn(c, tr):
        x, y, *_ = c["where"](who, tr); o = Vector((x, y, 0)); p, a, lens, roll = path["fn"](c, tr); return p + o, a + o, lens, roll
    return dict(path, move="track", fn=fn)
b6_OH, b6_H = dict(A.mirror(_OH), hip=(-.02, .02, .915)), (0, 0, .885)
POSES_4_ = dict(
    # Purple: the head stays low and still, the eyes are wide open, just under the headband
    b6_focus=P(hip=b6_H, nod=.10, brow=-.1, wide=1.23, lz=-1.6),
    # Gold on the strut. The left hand is always the one that holds
    b6_hang=Q(b6_OH, side=-.10, hands=two((.03, .16, 1.97), (.26, -.34, 1.02)), feet=two((-.12, .09, .06), (.16, -.10, .12)), toe=(.7, .4), nod=-.50, yaw=.10, tilt=-.10, **FEAR),
    b6_kick=Q(b6_OH, side=-.28, hands=two((.03, .16, 1.97), (.32, -.44, 1.20)), feet=two((.24, .10, .20), (-.22, -.10, .10)), toe=(.3, .9), nod=-.28, yaw=.62, tilt=-.10, **FEAR),   # he hears the bolt and looks along the strut
    b6_yank=Q(b6_OH, lean=-.06, side=-.42, hands=two((.03, .16, 1.97), (.30, -.56, 1.50)), feet=two((.34, .14, .36), (.12, -.16, .46)), toe=(.3, .5), nod=-.05, yaw=.1, tilt=-.16, brow=1.3, wide=1.35),
    b6_swing=Q(b6_OH, lean=-.10, side=-.18, hands=two((.03, .16, 1.97), (.34, -.40, 1.42)), feet=two((-.26, .10, .10), (-.12, -.12, .05)), toe=(1., .9), nod=-.40, yaw=.05, tilt=-.14, **FEAR),
    b6_up=Q(b6_OH, side=-.22, hands=two((.03, .16, 1.92), (.17, -.38, 1.96)), feet=two((-.16, .09, .22), (.16, -.10, .10)), toe=(.8, .4), nod=-.62, yaw=-.10, tilt=-.12, el=[(.1, .9, -.6), (-.1, .6, -.7)], **FEAR))
b6_RED = [(0, P(brow=-.7, wide=.9), "s"), (1.02, P(hip=(0, -.05, .925), side=-.07, yaw=.25, brow=-.8, wide=.85), "s"), (1.24, P(hip=(0, .10, .925), side=.26, tilt=-.10, yaw=.40, brow=-1., wide=.8), "s"), (1.42, P(hip=(0, .05, .925), side=.12, yaw=.2, brow=-.9, wide=.85), "s"), (1.66, P(hip=(0, -.09, .925), side=-.20, tilt=.10, yaw=.35, brow=.2, wide=1.1), "s"), (2.05, P(yaw=.3, brow=.4, wide=1.2), "s"), (2.60, P(lean=.10, brow=-.9, wide=.85), "s")]
b6_BLUE = [(0, P(brow=-.2, wide=1.), "s"), (1.10, P(brow=-.2, wide=1.), "s"), (1.30, P(hip=(0, .10, .925), side=.24, tilt=.16, yaw=-.4, brow=.7, wide=1.25), "s"), (1.44, P(hip=(0, .06, .925), side=.10, yaw=-.4, brow=-.5, wide=1.), "s"), (1.62, P(hip=(0, -.09, .925), side=-.20, tilt=-.08, yaw=-.2, brow=-.8, wide=.9), "s"), (1.90, P(tw=.20, yaw=.5, brow=.7, wide=1.3), "s"), (2.8, P(tw=.30, yaw=.8, brow=1.1, wide=1.35), "s")]
b6_clips = A.CLIPS.update(b6_red=("once", 2.60, b6_RED), b6_blue=("once", 2.8, b6_BLUE))
b6_free = A.FREE.update({"b6_hang", "b6_kick", "b6_yank", "b6_swing", "b6_up"})
b6_TEAR = [(0, 6), (.09, 7.4), (.19, 6.4), (.29, 8.6), (.42, 7.6), (.54, 17.), (.66, 12.6), (.77, 14.7), (.88, 14)]
def b6_deg(t): return at_(b6_TEAR, t)
def b6_z(t, h): return (t, under(strutw(b6_deg(t)), "L", h=h)[2])
b6_Z = [b6_z(t, h) for t, h in ((0, 1.97), (.09, 1.97), (.19, 1.97), (.29, 1.97), (.42, 1.97), (.48, 1.94), (.54, 1.97), (.60, 1.985), (.66, 1.975), (.77, 1.95), (.88, 1.92))]
b6_GX = under(strutw(6), "L")
# ---- b2
b2_free = A.FREE.update({"b2_trust", "b2_see", "b2_hand", "b2_know", "b2_plead", "b2_fall", "b2_grab", "b2_jerk", "b2_sway"})
b2_low = A.LOW.update({"b2_glance", "b2_push"})
def b2_hang(left, fl, fr, **k): return Q(_OH, **{**dict(hip=(-.02, -.02, .915), hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.5, .7), tilt=.06, lz=1., brow=1.45, wide=1.3), **k})
def b2_strut(right, fl, fr, **k): return Q(A.mirror(_OH), **{**dict(hands=two((.03, .16, 1.98), right), feet=two(fl, fr), toe=(.6, .6), brow=1.5, wide=1.35), **k})
POSES_5_ = dict(
    b2_trust=b2_hang((.28, .16, 1.06), (.08, .08, .10), (-.08, -.09, .06), nod=-.86, yaw=.10, side=.13, tilt=-.10, brow=.55, wide=1.15, lz=.5),      # exactly how "redcome" leaves him
    b2_see=b2_hang((.30, .18, 1.14), (.14, .08, .16), (-.12, -.09, .10), nod=-.72, yaw=.04, side=.08, tilt=-.04, brow=1.5, wide=1.35),
    b2_hand=b2_hang((.30, .18, 1.14), (.14, .08, .16), (-.12, -.09, .10), nod=-.60, yaw=-.10, side=.06, brow=1.5, wide=1.35),
    b2_know=b2_hang((.26, .20, 1.24), (.02, .09, .12), (.04, -.09, .16), nod=-.34, yaw=.06, side=.04, brow=1.65, wide=1.2),
    b2_plead=b2_hang((.36, .20, 1.22), (.20, .10, .24), (-.10, -.10, .18), nod=-.42, yaw=-.12, side=0., brow=1.75, wide=1.35),
    b2_fall=Q(_OH, hip=(-.04, 0, .92), lean=-.10, side=0., tilt=0., hands=two((.40, .24, 1.62), (.12, -.16, 1.92)), el=[(.6, .15, -.8), (-.25, .55, -.8)], feet=two((.30, .13, .34), (-.16, -.13, .20)), nod=-.40, yaw=0., toe=(.4, .8), brow=1.7, wide=1.35),
    b2_grab=b2_strut((.26, -.30, 1.66), (.22, .12, .36), (-.22, -.12, .26), hip=(-.02, -.02, .935), side=-.10, nod=-.30, el=[(.6, .15, -.8), (-.25, .55, -.8)]),
    b2_jerk=b2_strut((.20, -.34, 1.20), (.02, .10, .02), (-.04, -.10, .0), hip=(-.01, .02, .955), side=.10, nod=-.08, brow=1.2, wide=.7),
    b2_sway=b2_strut((.10, -.42, 1.00), (.34, .10, .16), (.20, -.10, .08), hip=(.02, .02, .955), side=.12, nod=-.32),
    b2_glance=P(hip=(0, 0, .13), lean=1.42, curl=-.5, feet=sym(-.80, .11, .03), toe=(1.4, 1.4), hands=two((.68, .15, -.30), (.32, -.40, .06)), nod=.18, yaw=1.60, tilt=-1.1, brow=.5, wide=1.2),   # chin up, over his left shoulder to the finish
    b2_push=P(hip=(-.28, 0, .42), lean=1.02, curl=.4, feet=sym(-.72, .12, .02), toe=(1.2, 1.2), hands=two((.26, .20, .05), (.28, -.24, .05)), nod=-.10, brow=.2))
b2_S = [(0, 0.), (.12, 0.), (.24, -.007), (.40, -.007), (.54, -.018), (.64, -.018), (.80, -.032), (.90, -.035)]
b2_open = [[(.10, 1), (.24, .04)], [(.38, 1), (.52, .07)], [(.63, 1), (.77, .10)], [(0, 1), (.70, 1), (.9, .85)]]
b2_T0, b2_T1 = .53, .90
b2_D = [(.88, 0.), (.96, 6.2), (1.08, 3.0), (1.21, 4.5), (1.33, 4.)]
b2_zf = lambda t: max(GS[2], G0[2] - .05 - 4.9 * (t - b2_T0) ** 2)
b2_Z = [(0, G0[2] - .035), (.40, G0[2] - .038), (b2_T0, G0[2] - .05)] + [(round(b2_T0 + .037 * i, 3), round(b2_zf(b2_T0 + .037 * i), 4)) for i in range(1, 10)] + [(t, round(under(strutw(d), "L")[2], 4)) for t, d in ((b2_T1, 0.), *b2_D[1:])]
# ---- b9
b9_free = A.FREE.update({"b9_over", "b9_flat", "b9_flat2", "b9_kneel", "b9_grip", "b9_tense", "b9_kick", "b9_rest", "b9_edge", "b9_climb", "b9_knee", "b9_swing"})
b9_low = A.LOW.update({"b9_over", "b9_flat", "b9_flat2", "b9_kneel", "b9_knee", "b9_swing", "b9_all", "b9_spent", "b9_haul", "b9_throw", "b9_sat", "b9_breath"})
b9_ELG = [(.5, 1., .1), (-.2, .9, -.4)]
b9_ELP = [(-.1, 1., .2), (.4, .9, .5)]
def b9_hang(left, fl, fr, **k): return Q(_OH, **{**dict(hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.6, .7), side=-.02, tilt=.04, nod=-.42, brow=.7, wide=1.15, el=b9_ELG), **k})
def b9_lie(**k): return P(**{**dict(hip=(0, 0, .13), lean=1.54, feet=sym(-.88, .12, .08), toe=(2.4, 2.4), hands=two((.68, .15, -.30), (.32, -.30, .02)), nod=-.70, yaw=.30, brow=-.8, wide=.85, el=b9_ELP), **k})
POSES_6_ = dict(
    # Gold on Purple's hand
    b9_grip=b9_hang((.12, .30, 1.88), (.02, .10, .10), (-.12, -.10, .10), nod=-.42, brow=.6, wide=1.1),
    b9_tense=b9_hang((.14, .34, 1.74), (.20, .10, .34), (.02, -.10, .28), nod=-.52, curl=.3, brow=1.0, wide=1.25),
    b9_kick=b9_hang((.18, .36, 1.84), (-.30, .10, .24), (.26, -.10, .20), nod=-.46, side=.05, brow=.3, wide=.8),
    b9_rest=b9_hang((.26, .34, 1.66), (.14, .10, .30), (-.14, -.10, .18), nod=-.36, side=.06, tilt=-.06, curl=.3, brow=.9, wide=1.2),
    b9_edge=b9_hang((.33, .06, 1.68), (.04, .12, .20), (-.28, -.10, .30), nod=-.34, lean=.10, tilt=-.05, side=.05, brow=.1, wide=.95, el=[(-.2, .9, -.5), (-.1, .9, -.5)]),
    # Purple above him
    b9_over=b9_lie(hip=(.04, 0, .02), lean=2.85, curl=-.3, feet=two((-.80, .12, .12), (-.74, -.12, .10)), toe=(1.4, 1.4), nod=-.95, yaw=.25, brow=-.6, wide=1.1),
    b9_flat=b9_lie(),
    b9_flat2=b9_lie(lean=1.66, hip=(.03, 0, .13), nod=-.60, brow=-.3, wide=.6, curl=.3),
    b9_kneel=b9_lie(hip=(-.10, 0, .49), lean=1.25, curl=.2, feet=sym(-.55, .12, .07), toe=(2.5, 2.5), nod=-.25, yaw=.35, brow=-1., wide=.7),
    # Gold over the edge
    b9_climb=P(hip=(0, 0, .925), lean=.38, hands=two((.44, .20, 1.18), (.62, -.15, 1.50)), feet=two((-.08, .10, .06), (-.02, -.10, .18)), toe=(.7, .6), nod=-.25, yaw=-.15, brow=.1, wide=.9, el=[(-.6, .7, .4), (-.4, .7, -.6)]),
    b9_knee=P(hip=(0, 0, .42), lean=.75, hands=two((.22, .20, .12), (.44, -.15, .50)), feet=two((-.12, .12, -.56), (-.30, -.11, 0)), toe=(.8, 1.2), nod=-.30, yaw=-.25, brow=-.2, wide=.75, el=[(-.6, .7, .4), (-.4, .7, -.6)]),
    b9_swing=P(hip=(-.02, 0, .44), lean=.88, hands=two((.30, .20, .20), (.46, -.15, .46)), feet=two((-.62, .12, .10), (-.42, -.11, .02)), toe=(1.3, 1.2), nod=-.30, yaw=-.30, brow=.2, el=[(-.6, .7, .4), (-.4, .7, -.6)]),
    b9_all=P(hip=(-.14, 0, .41), lean=1.05, curl=.6, hands=two((.42, .20, .11), (.44, -.18, .11)), feet=sym(-.50, .11, .03), toe=(1.2, 1.2), nod=-.42, yaw=-.60, brow=1.3, wide=.8, el=[(-.6, .7, .2)] * 2),
    b9_spent=P(hip=(-.17, 0, .40), lean=1.0, curl=1.1, hands=two((.42, .20, .11), (.44, -.18, .11)), feet=sym(-.50, .11, .03), toe=(1.2, 1.2), nod=-.40, yaw=-.80, brow=1.5, wide=.8, el=[(-.6, .7, .2)] * 2),
    # Purple throws himself back
    b9_haul=P(hip=(-.02, 0, .50), lean=.62, hands=two((.50, .15, .40), (.30, -.18, .52)), feet=two((-.42, .11, .03), (.30, -.13, 0)), toe=(.9, 0), nod=.10, brow=-.9, wide=.75),
    b9_throw=P(hip=(-.20, 0, .42), lean=-.42, curl=.3, hands=two((.40, .15, .60), (.04, -.46, .62)), feet=two((.20, .17, 0), (.34, -.18, 0)), nod=.20, brow=-1., wide=.6),
    b9_sat=P(hip=(-.06, 0, .14), lean=-.40, curl=.5, hands=two((.34, .15, .50), (-.34, -.30, .13)), feet=two((.38, .30, 0), (.32, -.30, 0)), nod=.20, brow=-.5, wide=.9),
    b9_breath=P(hip=(-.06, 0, .14), lean=-.26, curl=.9, hands=two((.22, .24, .48), (-.34, -.30, .13)), feet=two((.38, .30, 0), (.32, -.30, 0)), nod=.16, brow=.1, wide=.8))
b9_E = (-.18, -.36, .02)
b9_W = [(0, add(W1, (0, 0, -.03))), (.41, add(W1, (0, 0, -.05))), (.90, (-.43, -.32, -.55)), (1.02, (-.43, -.32, -.555)), (1.24, (-.43, -.32, -.585)), (1.74, b9_E)]
b9_Z = [(0, -3.17), (.41, -3.19), (.90, -2.56), (1.02, -2.565), (1.24, -2.57),(1.79, -1.68)]
b9_GE = (-.40, -.06)
b9_PH = held("R", [(0, (-.07, .15, 0.)), (1.24, (-.07, .15, 0.)), (1.44, (.10, .16, .11))])
b9_U = [(0, (.08, .01, .40)), (.05, (.08, .01, .40)), (.34, (.84, -.03, .56)), (.50, (1.02, -.08, .47)), (.62, (1.02, -.08, .43))]
# ---- b7
def b7_h(t): return 1.10 - 6.5 * t * t
b7_JZ = [(0, 0), (.17, 0)] + [(round(.20 + i / 30, 3), round(b7_h(.20 + i / 30 - .36) - .90, 4)) for i in range(10)]
b7_FZ = [(round(i / 30, 3), round(max(b7_h(i / 30 + .09) - .115, 0), 4)) for i in range(9)] + [(.30, .03), (.36, 0.), (.45, 0.)]
b7_EL = [(-.1, .95, .25), (.5, .8, .3)]
b7_G = under(strutw(6), "L")[:2]
b7_GZ = [(0, under(strutw(14), "L", h=1.92)[2]), (.28, -2.86), (.45, -2.935)]
POSES_7_ = dict(
    # hips of who stands are lifted by .04 when they are loaded
    b7_plant=P(hip=(-.02, 0, .87), lean=.42, nod=-.05, brow=-.9, wide=1.2),
    b7_spring=P(hip=(0, 0, .86), lean=.92, curl=-.5, el=b7_EL, hands=two((.86, .26, 1.08), (.76, -.28, .98)), feet=two((-.70, .10, .24), (.10, -.10, .46)), toe=(1.2, .3), nod=-.60, brow=-.9, wide=1.2),
    b7_dive=P(hip=(0, 0, .86), lean=1.38, curl=-.6, el=b7_EL, hands=two((1.17, .24, .86), (1.13, -.27, .90)), feet=two((-.93, .10, 1.04), (-.90, -.13, .84)), toe=(1.4, 1.4), nod=-.85, brow=-.9, wide=1.2),
    b7_fly=P(hip=(0, 0, .115), lean=1.38, curl=-.6, hands=two((1.17, .24, .075), (1.13, -.27, .115)), feet=two((-.93, .10, .26), (-.90, -.13, .06)), toe=(1.4, 1.4), nod=-.85, brow=-.9, wide=1.2, el=b7_EL),
    b7_land=P(hip=(0, 0, .115), lean=1.60, curl=-.5, hands=two((.92, .16, -.16), (.62, -.30, .10)), feet=two((-.93, .10, .44), (-.94, -.15, .30)), toe=(1.5, 1.4), nod=-.80, yaw=.2, brow=-1., wide=1.2, el=b7_EL),
    b7_skid=P(hip=(0, 0, .115), lean=1.78, curl=-.35, hands=two((.60, .16, -.36), (.12, -.35, .05)), feet=two((-.985, .10, .28), (-.98, -.16, .10)), toe=(1.55, 1.35), nod=-.78, yaw=.35, brow=-.8, wide=1.2, el=b7_EL),
    b7_lunge=P(hip=(0, 0, .115), lean=1.90, curl=-.3, feet=two((-1.005, .10, .205), (-1.0, -.16, .03)), toe=(1.55, 1.35), hands=two((.30, .15, -.40), (.0, -.35, .05)), nod=-.80, yaw=.5, brow=-.7, wide=1.15, el=b7_EL),
    # Gold: the last pull, the hand off the strut, the air
    b7_up=Q(A.mirror(_OH), hip=(-.02, .02, .915), side=-.22, hands=two((.03, .16, 1.92), (.17, -.38, 1.96)), feet=two((-.16, .09, .22), (.16, -.10, .10)), toe=(.8, .4), nod=-.62, yaw=-.10, tilt=-.12, el=[(.1, .9, -.6), (-.1, .6, -.7)], **FEAR),
    b7_pull=P(hip=(.02, -.05, .915), side=-.36, lean=.05, hands=two((.03, .16, 1.52), (.12, -.42, 1.94)), feet=two((.26, .12, .46), (.02, -.10, .34)), toe=(.4, .8), nod=-.60, yaw=0., tilt=-.10, el=[(.1, .9, -.6), (-.1, .6, -.7)], brow=.9, wide=1.2),
    b7_loose=P(hip=(-.02, -.03, .915), side=-.16, lean=-.04, hands=two((.16, .52, 1.50), (.06, -.22, 1.93)), feet=two((.34, .14, .30), (-.20, -.12, .28)), toe=(.3, .9), nod=-.52, yaw=.05, brow=1.6, wide=1.35),
    b7_float=P(hip=(-.02, -.02, .955), side=-.06, hands=two((-.08, .44, 1.62), (.05, -.16, 1.90)), feet=two((.24, .12, .30), (.02, -.10, .20)), toe=(.5, .8), nod=-.48, yaw=.10, brow=1.3, wide=1.35))
b7_air = A.AIRY.update({"b7_spring", "b7_dive", "b7_fly", "b7_land", "b7_skid", "b7_lunge"})
b7_free = A.FREE.update({"b7_up", "b7_pull", "b7_loose", "b7_float"})
b7_low = A.LOW.update({"b7_fly", "b7_land", "b7_skid", "b7_lunge"})
# ---- b3
b3_free = A.FREE.update({"b3_after", "b3_please", "b3_alone", "b3_alone2"})
b3_L = (.08, .22, 2.03)
b3_W = add(S0, (0, 0, -.035))
b3_o = turn(b3_L, GA)
b3_R = (round(b3_W[0] - b3_o[0], 4), round(b3_W[1] - b3_o[1], 4))
def b3_hang(right, fl, fr, **k): return Q(A.mirror(_OH), **{**dict(hands=two(b3_L, right), feet=two(fl, fr), toe=(.6, .6), side=-.04, tilt=.28, brow=1.4, wide=1.3), **k})
b3_air = A.AIRY.update({"b3_leap1", "b3_leap2"})
b3_arc = [(round(-.105 + .06 * i, 3), round(4 * .60 * (i / 13) * (1 - i / 13), 4)) for i in range(14)]
POSES_8_ = dict(
    b3_leap1=P(hip=(.02, 0, .93), lean=.20, tw=-.20, nod=-.12, hands=two((.34, .27, 1.30), (-.26, -.34, 1.00)), feet=two((-.50, .10, .36), (.46, -.10, .34)), toe=(1.1, -.1), brow=-.7, wide=.8),
    b3_leap2=P(hip=(0, 0, .92), lean=.12, nod=-.05, hands=two((.16, .40, 1.12), (.10, -.42, 1.16)), feet=two((-.16, .10, .30), (.36, -.10, .08)), toe=(.6, -.1), brow=-.7, wide=.8),
    b3_after=b3_hang((.12, -.40, 1.02), (.26, .10, .16), (.12, -.10, .08), lean=.06, nod=-.22, yaw=.22),                              # still swinging, looks after Blue
    b3_please=b3_hang((.20, -.26, 1.90), (-.12, .11, .26), (.22, -.11, .10), lean=-.06, nod=-.36, yaw=-.10, brow=1.7, wide=1.35),     # the free hand goes up to Red
    b3_alone=b3_hang((.16, -.34, 1.18), (.06, .09, .06), (-.10, -.10, .12), lean=.03, nod=-.26, yaw=.16, brow=1.6, wide=1.15),        # nobody took it
    b3_alone2=b3_hang((.08, -.32, .92), (-.04, .09, .05), (.03, -.10, .02), lean=.0, nod=-.16, yaw=.26, brow=1.6, wide=1.))
# ---- b11
b11_low = A.LOW.update({"b11_sit", "b11_reach", "b11_take", "b11_up", "b11_lockA", "b11_lockB", "b11_lockC"})
b11_SF = two((.54, .16, 0), (.38, -.14, 0))
def b11_sitting(right, **k): return P(**{**dict(hip=(-.05, 0, .15), feet=b11_SF, hands=two((-.16, .30, .05), right), lean=-.10, curl=.6, nod=0., brow=.7), **k})
def b11_locking(**k): return P(**{**dict(hip=(-.02, 0, .15), feet=two((.74, .22, 0), (.68, -.20, 0)), hands=two((-.14, .30, .05), (.03, -.16, 1.175)), lean=.02, side=-.08, tilt=.14, nod=-.42, yaw=-.25, brow=.5, wide=1.05), **k})
def b11_giving(**k): return P(**{**dict(hip=(-.02, 0, .86), lean=.40, hands=two((.55, .15, .90), (.0, -.22, .80)), feet=two((.16, .13, 0), (-.20, -.13, 0)), nod=.05, brow=.2), **k})
POSES_9_ = dict(
    b11_sit=b11_sitting((.22, -.20, .38)),
    b11_reach=b11_sitting((.30, -.20, .66), lean=.0, curl=.4, brow=1.),              # half way: he is not sure
    b11_take=b11_sitting((.46, -.16, .86), lean=.14, curl=.2, brow=.55),
    b11_up=b11_sitting((.50, -.16, .90), hip=(.0, 0, .17), lean=.30, curl=.1, brow=.3),
    b11_give=b11_giving(),
    b11_haul=b11_giving(hip=(-.12, 0, .83), lean=.26, hands=two((.55, .15, .95), (-.12, -.26, .84)), brow=.1),        # his weight goes back, he begins to pull
    b11_lockA=b11_locking(nod=-.34, brow=.75, wide=1.1),
    b11_lockB=b11_locking(nod=-.38, lean=.05, tilt=.20, yaw=-.30, brow=.35, wide=.95),
    b11_lockC=b11_locking(),
    b11_hold=P(hip=(-.02, 0, .86), lean=.24, hands=two((.62, .14, 1.20), (.05, -.24, .80)), feet=two((.18, .12, 0), (-.24, -.13, 0)), nod=.20, brow=.15),
    b11_hold2=P(hip=(-.07, 0, .85), lean=.18, hands=two((.62, .14, 1.20), (.02, -.25, .82)), feet=two((.18, .12, 0), (-.24, -.13, 0)), nod=.16, brow=.1))
b11_G, b11_P = (1.50, .30, -40), (2.367, -.429, 140)
b11_W = (1.749, -.118, .86)
b11_O = (.069, -.058, .05)
b11_WK = [(.77, b11_W), (.86, add(b11_W, (0, 0, -.025))), (1.12, add(b11_W, (0, 0, -.02))), (1.45, add(b11_W, (.035, -.03, .045))), (1.8, add(b11_W, (.045, -.038, .055)))]
b11_L = [(0, add(LW, (0, 0, -.012))), (.35, add(LW, (0, 0, -.018))), (.85, add(LW, (0, 0, .008))), (1.30, LW)]
# ---- b10
b10_G, b10_P = (1.05, .30, -10), (2.25, -.62, 190)
b10_GO, b10_PO = (b10_G[0], b10_G[1], 1.15), (b10_P[0], b10_P[1], 1.38)
b10_BACK = (.95, -5.4, 1.7)
b10_EL = [(-.95, .22, -.25)] * 2
b10_DUST = dict(k="drift", n=46, at=(5., 0, 1.3), box=(5, 3, 2))
def b10_four(**k): return P(**{**dict(hip=(-.14, 0, .41), lean=1.02, curl=.6, hands=two((.42, .20, .11), (.44, -.18, .11)), feet=sym(-.50, .11, .03), toe=(1.2, 1.2), nod=.10, brow=1.1, wide=.8, el=[(-.6, .7, .2)] * 2), **k})
def b10_kg(**k): return P(**{**dict(hip=(-.10, 0, .47), lean=.20, curl=.6, nod=.0, hands=sym(.24, .13, .55), feet=sym(-.46, .11, .03), toe=(1.2, 1.2), brow=.8, wide=1.05, el=b10_EL), **k})
def b10_kp(**k): return P(**{**dict(hip=(-.05, 0, .50), lean=.12, curl=.2, hands=two((.10, .15, .56), (.32, -.13, .62)), feet=two((-.42, .11, .02), (.27, -.12, 0)), toe=(.9, 0), nod=.02, brow=-.05, wide=1., el=b10_EL), **k})
POSES_10_ = dict(
    b10_four1=b10_four(), b10_four2=b10_four(hip=(-.16, 0, .43), lean=.93, curl=.0, nod=-.15),
    b10_kg1=b10_kg(lean=.30, curl=1.0), b10_kg2=b10_kg(lean=.12, curl=.1, nod=-.08, hip=(-.10, 0, .478)),
    b10_ask=b10_kg(lean=.16, curl=.2, tw=.22, tilt=.08, hands=two((.24, .13, .55), (.42, -.32, .88)), brow=1.2, wide=1.2, el=[(-.95, .22, -.25), (-.7, .4, -.6)]),
    b10_ask2=b10_kg(lean=.27, curl=.4, tw=.12, tilt=.12, nod=.14, hands=two((.24, .13, .55), (.40, -.34, .80)), brow=1.3, wide=1.2, el=[(-.95, .22, -.25), (-.7, .4, -.6)]),
    b10_lost=b10_kg(lean=.14, curl=.5, tilt=.20, nod=-.05, brow=1.35, wide=1.3),
    b10_sit1=P(hip=(-.06, 0, .14), lean=-.26, curl=.9, hands=two((.26, .24, .46), (-.34, -.30, .13)), feet=two((.38, .26, 0), (.34, -.24, 0)), nod=.16, brow=-.05, wide=.8),
    b10_sit2=P(hip=(-.06, 0, .145), lean=-.33, curl=.2, hands=two((.26, .24, .48), (-.34, -.30, .13)), feet=two((.38, .26, 0), (.34, -.24, 0)), nod=.0, brow=-.05, wide=.85),
    b10_tuck=P(hip=(.02, 0, .27), lean=.30, curl=.6, hands=two((.26, .23, .44), (.10, -.28, .30)), feet=two((.04, .24, .07), (.32, -.19, 0)), toe=(.5, 0), nod=.0, brow=-.2, wide=.8),   # the left foot goes back under him first, so the knee does not flip
    b10_rise=P(hip=(.02, 0, .34), lean=.58, curl=.4, hands=two((.24, .22, .42), (.34, -.16, .52)), feet=two((-.30, .15, .02), (.30, -.14, 0)), toe=(.9, 0), nod=-.2, brow=-.3, wide=.8),
    b10_kp1=b10_kp(lean=.17, curl=.6), b10_kp2=b10_kp(lean=.08, curl=.0, hip=(-.05, 0, .507)),
    b10_over=b10_kp(lean=.05, curl=.0, tw=.38, yaw=.4, hands=two((.0, .19, .58), (.32, -.12, .62)), wide=1.1),
    b10_let=b10_kp(lean=.16, curl=.7, nod=.12, wide=.85),
    b10_say=b10_kp(lean=.10, curl=.1, nod=.0, tilt=-.05, wide=1.),
    b10_say2=b10_kp(lean=.17, curl=.3, nod=.16, tilt=-.12, wide=.82),
    b10_push=b10_kp(hip=(.0, 0, .57), lean=.36, curl=.3, nod=-.12, hands=two((.14, .20, .64), (.32, -.13, .64)), feet=two((-.36, .11, .03), (.27, -.12, 0)), toe=(1., 0), brow=-.2),
    b10_up=P(lean=.02, curl=.0, hands=two((.05, .21, .80), (.04, -.20, .80)), feet=two((.02, .13, 0), (.10, -.13, 0)), nod=.10, brow=-.05))
b10_low = A.LOW.update({"b10_four1", "b10_four2", "b10_kg1", "b10_kg2", "b10_ask", "b10_ask2", "b10_lost", "b10_sit1", "b10_sit2", "b10_tuck", "b10_rise", "b10_kp1", "b10_kp2", "b10_over", "b10_let", "b10_say", "b10_say2", "b10_push"})
b10_WIN = (29.22, -.38, 0)
# ---- r1a
r1a_free = A.FREE.update({"r1a_plead", "r1a_fall", "r1a_grab"})
r1a_EL = [(.05, .95, -.35), (-.25, .55, -.8)]
POSES_11_ = dict(
    r1a_plead=b2_hang((.22, .36, 1.16), (.20, .10, .24), (-.10, -.10, .18), nod=-.42, yaw=-.12, side=0., brow=1.75, wide=1.35, el=r1a_EL),
    r1a_fall=Q(_OH, hip=(-.04, 0, .92), lean=-.10, side=0., tilt=0., hands=two((.10, .54, 1.52), (.12, -.16, 1.92)), el=r1a_EL, feet=two((.30, .13, .34), (-.16, -.13, .20)), nod=-.40, yaw=0., toe=(.4, .8), brow=1.7, wide=1.35),
    r1a_grab=b2_strut((.16, -.38, 1.60), (.22, .12, .36), (-.22, -.12, .26), hip=(-.02, -.02, .935), side=-.10, nod=-.30, el=r1a_EL))
r1a_open = [[(.10, 1), (.24, .08)], [(.38, 1), (.52, .13)], [(.63, 1), (.77, .19)], [(0, 1), (.70, 1), (.9, .85)]]
r1a_blue = [[(-.06, .08), (.12, .28), (1, .45)], [(-.06, .13), (.12, .34), (1, .50)], [(-.06, .19), (.12, .40), (1, .55)], [(0, .85), (.38, .62), (.50, .30), (1, .40)]]
r1a_gold = [[(0, 1), (.42, .85), (.54, .34), (1, .42)]] * 3 + [[(0, 1.5), (.42, 1.), (.54, .34), (1, .42)]]
# ---- r1d
r1d_G, r1d_P = (.65, .50, -10), (1.55, -.27, 190)
r1d_GO = (r1d_G[0], r1d_G[1], 1.2)
def r1d_by(q): return (q[0] + r1d_P[0] - b10_P[0], q[1] + r1d_P[1] - b10_P[1], q[2])
r1d_R = (.27, -.115, 0)
r1d_EL = [(-.6, .7, -.4), (-.9, .5, -.1)]
r1d_HB = (-.05, .29, .055)
r1d_EG = [(-.25, 1., .15), (-.35, .55, -.8)]
def r1d_sitting(right, **k): return b11_sitting(right, **{**dict(hands=two(r1d_HB, right), el=r1d_EG), **k})
r1d_WAIT = add(b11_W, (.27, -.02, .25))
r1d_PW = [(.34, r1d_WAIT), (.66, add(r1d_WAIT, (-.01, 0, -.012))), (.84, add(b11_W, b11_O)), (.92, add(b11_W, b11_O, (0, 0, -.025))), (1.12, add(b11_W, b11_O, (0, 0, -.02))), (1.45, add(b11_W, b11_O, (.035, -.03, .045))), (1.8, add(b11_W, b11_O, (.045, -.038, .055)))]
r1d_GW = [(.77, b11_W), (.84, b11_W), (.92, add(b11_W, (0, 0, -.025))), *b11_WK[2:]]
r1d_low = A.LOW.update({"r1d_sit1", "r1d_sit2", "r1d_tuck", "r1d_rise", "r1d_kp1", "r1d_kp2", "r1d_gsit", "r1d_reach", "r1d_take", "r1d_up"})
POSES_12_ = dict(
    r1d_sit1=P(hip=(-.07, 0, .14), lean=-.24, curl=.9, hands=two((.20, .13, .55), (-.36, -.28, .13)), feet=two((.40, .11, 0), r1d_R), nod=.16, brow=-.05, wide=.8, el=r1d_EL),
    r1d_sit2=P(hip=(-.07, 0, .145), lean=-.31, curl=.2, hands=two((.20, .13, .56), (-.36, -.28, .13)), feet=two((.40, .11, 0), r1d_R), nod=.0, brow=-.05, wide=.85, el=r1d_EL),
    r1d_tuck=P(hip=(.0, 0, .29), lean=.38, curl=.6, hands=two((.28, .13, .58), (-.08, -.30, .20)), feet=two((.10, .10, 0), r1d_R), toe=(.4, 0), nod=.0, brow=-.2, wide=.8, el=r1d_EL),
    r1d_rise=P(hip=(.01, 0, .43), lean=.46, curl=.4, hands=two((.24, .17, .54), (.36, -.14, .60)), feet=two((-.28, .11, .02), r1d_R), toe=(.9, 0), nod=-.15, brow=-.3, wide=.8, el=b10_EL),
    r1d_kp1=b10_kp(lean=.17, curl=.6, feet=two((-.42, .11, .02), r1d_R)), r1d_kp2=b10_kp(lean=.08, curl=.0, hip=(-.05, 0, .507), feet=two((-.42, .11, .02), r1d_R)),
    r1d_gsit=r1d_sitting((.22, -.20, .38), lean=.10, curl=.4),
    r1d_reach=r1d_sitting((.30, -.20, .66), lean=.13, curl=.4, brow=1.),
    r1d_take=r1d_sitting((.46, -.16, .86), lean=.18, curl=.2, brow=.55),
    r1d_up=r1d_sitting((.50, -.16, .90), hip=(-.02, 0, .165), lean=.22, curl=.1, brow=.3))
# ---- r1c
r1c_free = A.FREE.update({"r1c_out", "r1c_over", "r1c_both", "r1c_slid", "r1c_holds", "r1c_grip", "r1c_tense", "r1c_kick", "r1c_rest", "r1c_flat", "r1c_flat2"})
r1c_low = A.LOW.update({"r1c_slid", "r1c_holds", "r1c_flat", "r1c_flat2"})
r1c_DN = (0, 0, -.035)
r1c_ZE = -1.04
r1c_SZ = [(0, b8_ZC), (.40, r1c_ZE), (.45, r1c_ZE - .018), (.56, r1c_ZE + .014), (.70, r1c_ZE - .004), (.9, r1c_ZE)]
r1c_SH = [(0, 1.99), (.45, 1.995), (.56, 1.985), (.66, 1.975), (.88, 1.92), (.9, 1.92)]
r1c_LO = (.066, -.054, 0.)
r1c_EL = [(-.2, 1., -.2), (-.2, .9, -.4)]
r1c_D = -140
r1c_o = turn((0., -.03, 0.), r1c_D)
r1c_G = (round(W1[0] - r1c_o[0], 4), round(W1[1] - r1c_o[1], 4))
r1c_W = [(0, (*W1[:2], r1c_ZE)), (.41, (*W1[:2], r1c_ZE - .03)), *b9_W[2:]]
r1c_Z = [(0, r1c_ZE - 1.92), (.41, r1c_ZE - 1.96), (.90, -2.47), (1.06, -2.485), (1.28, -2.565), (1.79, -1.68)]
def r1c_hang(fl, fr, **k): return P(**{**dict(hip=(-.02, -.01, .925), hands=two((-.04, .07, 1.92), (.0, -.03, 1.92)), feet=two(fl, fr), toe=(.6, .7), brow=.7, wide=1.15, el=r1c_EL), **k})
POSES_13_ = dict(
    r1c_out=P(hip=(.08, -.02, .965), side=-.05, lean=-.08, hands=two((.12, .50, 1.40), (.03, -.16, 1.98)), feet=two((.26, .07, .14), (.12, -.08, .05)), toe=(.4, .7), nod=-.42, yaw=.10, brow=1.1, wide=1.2, el=r1c_EL),
    r1c_over=P(hip=(.03, -.02, .955), side=-.04, lean=-.04, hands=two((-.02, .34, 1.84), (.02, -.12, 1.97)), feet=two((.08, .06, .10), (.08, -.08, .04)), toe=(.6, .8), nod=-.42, yaw=.05, brow=.8, wide=1.15, el=r1c_EL),
    r1c_both=r1c_hang((-.08, .08, .10), (.05, -.09, .05), nod=-.36, brow=.6, wide=1.1),
    r1c_slid=P(hip=(0, 0, .070), lean=2.46, curl=.1, feet=two((-.998, .10, .193), (-.90, -.22, .33)), toe=(1.55, 1.2), hands=two((.30, .15, -1.05), (-.14, -.35, .05)), nod=-.95, yaw=.35, brow=-1., wide=1.3, el=b8_EL),
    r1c_holds=P(hip=(0, 0, .075), lean=2.44, curl=.0, feet=two((-.998, .10, .193), (-.995, -.18, .05)), toe=(1.55, 1.35), hands=two((.30, .15, -1.05), (-.14, -.35, .05)), nod=-1.0, yaw=.30, brow=-.9, wide=.8, el=b8_EL),
    r1c_flat=b9_lie(feet=sym(-1.03, .12, .08)),
    r1c_flat2=b9_lie(lean=1.66, hip=(.03, 0, .13), feet=sym(-1.03, .12, .08), nod=-.60, brow=-.3, wide=.6, curl=.3),
    r1c_grip=r1c_hang((-.08, .08, .10), (.05, -.09, .05), nod=-.36, brow=.6, wide=1.1),
    r1c_tense=r1c_hang((.20, .10, .34), (.02, -.10, .28), nod=-.44, curl=.3, brow=1.0, wide=1.25),
    r1c_kick=r1c_hang((-.26, .10, .22), (.24, -.10, .18), nod=-.40, side=.03, brow=.3, wide=.8),
    r1c_rest=r1c_hang((.12, .10, .28), (-.12, -.10, .18), nod=-.34, curl=.3, brow=.9, wide=1.2))
# ---- r1b
r1b_prop = dict(feet=two((-.80, .15, .03), (-.76, -.13, .03)), toe=(1.4, 1.4), el=[(-.7, .35, -.5), (-.2, -.4, -.8)])
r1b_L = (.74, .27, .05)
POSES_14_ = dict(
    r1b_reach0=P(hip=(0, 0, .15), lean=1.10, curl=-.35, hands=two(r1b_L, (.84, -.17, .50)), nod=-.80, yaw=-.26, brow=1.5, wide=1.1, **r1b_prop),
    r1b_reach=P(hip=(.02, 0, .16), lean=1.00, curl=-.45, tw=.16, hands=two(r1b_L, (.93, -.15, .76)), nod=-.82, yaw=-.34, brow=1.7, wide=1.25, **r1b_prop),
    r1b_sink=P(hip=(0, 0, .14), lean=1.20, curl=-.1, tw=.06, hands=two(r1b_L, (.92, -.18, .38)), nod=-.80, yaw=-.42, tilt=.08, brow=1.6, wide=1., **r1b_prop))
r1b_low = A.LOW.update({"r1b_reach0", "r1b_reach", "r1b_sink"})
BUSY_14_ = {"r1b_reach0", "r1b_reach", "r1b_sink"}
# ---- r2c
r2c_low = A.LOW.update({"r2c_in", "r2c_over", "r2c_over2", "r2c_let", "r2c_say", "r2c_shrug", "r2c_race", "r2c_lift0", "r2c_lift"})
r2c_BLUE = [(-.5, "cheerjump", *b10_WIN)]
r2c_RED = [(-1, "tired", 24.6, 1.0, 0), (-.95, "tired", 27.1, 1.0, 0, 3.0)]
r2c_UP = [(1.12, (0, 0, -.02)), (1.45, (.055, -.035, .09)), (1.8, (.09, -.05, .17))]
r2c_PW = [*r1d_PW[:4], *[(t, add(b11_W, b11_O, d)) for t, d in r2c_UP]]
r2c_GW = [*r1d_GW[:3], *[(t, add(b11_W, d)) for t, d in r2c_UP]]
POSES_15_ = dict(
    # looks: the chest goes with the head, the left arm swings back with it, he still breathes hard
    r2c_in=b10_kp(hip=(-.05, 0, .515), lean=.03, curl=-.5),
    r2c_over=b10_kp(hip=(-.04, -.01, .50), lean=.06, side=-.04,curl=.1, tw=.62, yaw=.4, hands=two((-.10, .30, .62), (.32, -.10, .62)), wide=1.1, el=[(-.8, .6, .1), (-.95, .22, -.25)]),
    r2c_over2=b10_kp(hip=(-.04, -.02, .485), lean=.14, side=-.06,curl=.7, tw=.66, yaw=.4, hands=two((-.08, .30, .58), (.32, -.10, .60)), wide=.9, el=[(-.8, .6, .1), (-.95, .22, -.25)]),
    r2c_let=b10_kp(lean=.16, curl=.7, nod=.12, wide=.85),
    # answer: breath in, a small shrug with an open hand on "just", breath out on "race"
    r2c_say=b10_kp(lean=.05, curl=-.4, hip=(-.05, 0, .515), tilt=-.04, wide=1.),
    r2c_shrug=b10_kp(lean=.03, curl=-.5, hip=(-.05, 0, .52), side=-.01, tw=-.04, tilt=.15, nod=-.04, hands=two((.36, .17, .98), (.32, -.13, .62)), brow=-.05, wide=1.05, el=[(-.5, .5, -.8), (-.95, .22, -.25)]),
    r2c_race=b10_kp(lean=.22, curl=.8, hip=(-.05, 0, .485), side=-.02, nod=.14, tilt=-.08, hands=two((.20, .19, .62), (.32, -.13, .60)), wide=.50),
    # offer: heels in, weight back, and Gold leaves the ground
    r2c_haul=b11_giving(hip=(-.10, 0, .81), lean=.17, hands=two((.55, .15, .98), (-.16, -.28, .88)), feet=two((.20, .14, 0), (-.18, -.14, 0)), brow=-.3, wide=.85),
    r2c_lift0=r1d_sitting((.50, -.16, .90), hip=(-.02, 0, .165), lean=.26, curl=.1, brow=.3),
    r2c_lift=r1d_sitting((.52, -.17, 1.0), hip=(.03, 0, .34), lean=.34, curl=.0, brow=.1, hands=two((.02, .32, .24), (.52, -.17, 1.0))))
# ---- r2a
r2a_low = A.LOW.update({"r2a_turn", "r2a_try", "r2a_up", "r2a_far", "r2a_down"})
r2a_G = dict(feet=two((-.80, .15, .03), (-.76, -.13, .03)), toe=(1.4, 1.4))
r2a_el = [(-.7, .35, -.5), (-.1, -.8, -.5)]
POSES_16_ = dict(
    # Blue does not pop up: he turns low over his feet and is in a start position at the end
    r2a_turn=P(hip=(-.06, 0, .50), lean=.95, curl=.4, hands=two((.40, .24, .12), (.34, -.26, .30)), feet=two((.14, .14, 0), (-.30, -.14, .02)), toe=(.1, .9), nod=-.35, brow=.2),
    # Gold on the ground: pushes himself up, stretches, grasps at nothing, sinks
    r2a_try=P(hip=(0, 0, .14), lean=1.22, curl=-.2, hands=two((.70, .30, .05), (.62, -.40, .24)), nod=-.95, yaw=-.05, brow=1.4, wide=1.1, el=r2a_el, **r2a_G),
    r2a_up=P(hip=(.02, 0, .17), lean=.92, curl=-.45, tw=-.12, hands=two((.66, .30, .05), (.70, -.46, .90)), nod=-.76, yaw=-.15, brow=1.8, wide=1.35, el=r2a_el, **r2a_G),
    r2a_far=P(hip=(.03, 0, .17), lean=1.00, curl=-.35, tw=-.25, hands=two((.68, .30, .05), (.84, -.44, .74)), nod=-.80, yaw=-.35, brow=1.7, wide=1.3, el=r2a_el, **r2a_G),
    r2a_down=P(hip=(0, 0, .13), lean=1.32, curl=.1, hands=two((.70, .30, .05), (.72, -.52, .10)), nod=-.62, yaw=-.20, tilt=-.10, brow=1.5, wide=.8, el=r2a_el, **r2a_G),
    # his free right hand stays well away from his face
    r2a_grab=b2_strut((.20, -.52, 1.46), (.22, .12, .36), (-.22, -.12, .26), hip=(-.02, -.02, .935), side=-.10, nod=-.30, el=[(.05, .95, -.35), (-.25, .75, -.7)]))
r2a_free = A.FREE.update({"r2a_grab"})
BUSY_16_ = {"r2a_try", "r2a_up", "r2a_far", "r2a_down"}
# ---- r2b
r2b_ELG = [(-.3, .9, -.5), (-.3, .7, -.5)]
r2b_ELO = [(-.7, .5, -.5), (-.7, .5, -.5)]
def r2b_hang(left, fl, fr, **k): return P(**{**dict(hip=(-.02, 0, .925), side=.10, tilt=-.42, hands=two(left, (-.06, -.24, 1.90)), feet=two(fl, fr), toe=(.6, .7), nod=-.30, brow=.8, wide=1.15, el=r2b_ELG), **k})
r2b_PEND = (.52, -.12)
r2b_Z = [(0, -2.94), (.41, -2.97), (.90, -2.45), (1.06, -2.465), (1.28, -2.49), (1.79, -1.68)]
r2b_U = [(0, (.06, .10, .40)), (.05, (.06, .10, .40)), (.36, (.86, .14, .56)), (.52, (1.06, .16, .47)), (.62, (1.06, .16, .43))]
POSES_17_ = dict(
    r2b_grip=r2b_hang((.16, .26, 1.74), (.06, .08, .10), (-.10, -.09, .05), brow=.7),
    r2b_tense=r2b_hang((.22, .34, 1.16), (.22, .10, .34), (.0, -.10, .26), nod=-.38, brow=1.1, wide=1.3),
    r2b_kick=r2b_hang((.16, .36, 1.05), (-.28, .10, .24), (.26, -.10, .18), nod=-.34, brow=.4, wide=.85),
    r2b_rest=r2b_hang((.26, .28, 1.24), (.14, .10, .28), (-.14, -.10, .18), nod=-.30, brow=.9, wide=1.2),
    r2b_edge=r2b_hang((.40, .06, 1.70), (.06, .12, .22), (-.28, -.10, .30), side=.04, tilt=-.10, nod=-.30, lean=.08, brow=.1, wide=.95),
    r2b_climb=P(hip=(0, 0, .925), lean=.38, hands=two((.44, .20, 1.30), (.42, -.18, 1.60)), feet=two((-.08, .10, .06), (-.02, -.10, .18)), toe=(.7, .6), nod=-.25, brow=.1, wide=.9, el=r2b_ELG),
    r2b_throw=P(hip=(-.14, 0, .30), lean=-.26, curl=.3, hands=two((.40, .13, .62), (-.44, -.27, .14)), feet=two((.30, .13, 0), (.22, -.15, 0)), nod=.14, brow=-1., wide=.6),
    r2b_sat=P(hip=(-.06, 0, .14), lean=-.34, curl=.5, hands=two((.34, .15, .50), (-.36, -.29, .13)), feet=two((.40, .13, 0), (.30, -.15, 0)), nod=.18, brow=-.5, wide=.9, el=r1d_EL),
    r2b_breath=P(hip=(-.06, 0, .14), lean=-.24, curl=.9, hands=two((.20, .13, .55), (-.36, -.29, .13)), feet=two((.40, .13, 0), (.30, -.15, 0)), nod=.16, brow=.1, wide=.8, el=r1d_EL),
    # gold: the open hand stays low beside the body, never in front of chest and scarf
    r2b_ask=b10_kg(lean=.16, curl=.2, tw=.10, tilt=.08, hands=two((.30, .20, .56), (.35, -.25, .76)), brow=1.2, wide=1.2, el=r2b_ELO),
    r2b_ask2=b10_kg(lean=.25, curl=.4, tw=.06, tilt=.12, nod=.10, hands=two((.32, .20, .58), (.37, -.26, .70)), brow=1.3, wide=1.2, el=r2b_ELO))
r2b_free = A.FREE.update({"r2b_grip", "r2b_tense", "r2b_kick", "r2b_rest", "r2b_edge", "r2b_climb"})
r2b_low = A.LOW.update({"r2b_throw", "r2b_sat", "r2b_breath", "r2b_ask", "r2b_ask2"})
# ---- r3a
r3a_free = A.FREE.update({"r3a_float", "r3a_taut", "r3a_kick", "r3a_back", "r3a_out", "r3a_still"})
r3a_OFF = (-.06, -.24, 0.)
def r3a_at(deg): o = turn(r3a_OFF, deg); return (round(W1[0] - o[0], 4), round(W1[1] - o[1], 4), deg)
def r3a_hang(left, fl, fr, **k): return r2b_hang(left, fl, fr, **{**dict(side=.15, al=(1., 1.07), hands=two(left, (-.06, -.24, 1.97)), brow=1.3, wide=1.3), **k})
POSES_18_ = dict(
    r3a_float=r3a_hang((.06, .46, 1.60), (.24, .12, .30), (.02, -.10, .20), toe=(.5, .8), nod=-.40, wide=1.35),
    r3a_taut=r3a_hang((.10, .46, 1.34), (.02, .07, .03), (-.02, -.08, .0), toe=(.9, .9)),
    r3a_kick=r3a_hang((.16, .40, 1.08), (.28, .10, .26), (-.22, -.09, .16), toe=(.4, 1.)),
    r3a_back=r3a_hang((.10, .46, 1.24), (-.30, .08, .18), (-.16, -.09, .08), hip=(-.08, 0, .925), lean=.08, toe=(1., 1.)),
    r3a_out=r3a_hang((.20, .44, 1.40), (.26, .09, .22), (.10, -.09, .08), hip=(.04, 0, .925), lean=-.06, brow=1.1),
    r3a_still=r3a_hang((.24, .44, 1.42), (.06, .08, .10), (-.10, -.09, .05), side=.12, al=(1., 1.02), brow=.7, wide=1.15))
r3a_SH = [(0, 1.97), (.45, 1.975), (.56, 1.965), (.72, 1.94), (.9, 1.90)]
r3a_CH = [(0, 1.955), (.12, 1.955), (.30, 1.97), (.9, 1.97)]
# ---- r3c
r3c_H = two((.18, .14, .53), (.18, -.14, .53))
r3c_EL = [(-.8, .45, -.4)] * 2
def r3c_g(**k): return b10_kg(**{**dict(hands=r3c_H, el=r3c_EL), **k})
r3c_EP = [(-.75, .50, -.45)] * 2
def r3c_p(**k): return b10_kp(**{**dict(hands=two((.14, .19, .56), (.32, -.15, .62)), el=r3c_EP), **k})
r3c_W = add(b11_W, (0, 0, .10))
r3c_WAIT = add(r3c_W, (.24, -.02, .22))
r3c_UP = [(1.08, (0, 0, -.02)), (1.30, (.05, -.04, .07)), (1.55, (.145, -.122, .19)), (1.8, (.19, -.158, .235))]
r3c_PW = [(.34, r3c_WAIT), (.66, add(r3c_WAIT, (-.01, 0, -.012))), (.84, add(r3c_W, b11_O)), (.92, add(r3c_W, b11_O, (0, 0, -.025)))] + [(t, add(r3c_W, b11_O, d)) for t, d in r3c_UP]
r3c_GW = [(.77, r3c_W), (.84, r3c_W), (.92, add(r3c_W, (0, 0, -.025)))] + [(t, add(r3c_W, d)) for t, d in r3c_UP]
r3c_EO = [(-.6, .6, -.4), (-.35, .55, -.8)]
def r3c_k(right, **k): return b10_kg(**{**dict(hands=two((.18, .15, .53), right), el=r3c_EO, nod=-.10), **k})
POSES_19_ = dict(
    r3c_g1=r3c_g(lean=.24, curl=.9), r3c_g0=r3c_g(lean=.12, curl=.1, nod=-.08, hip=(-.10, 0, .478)),
    r3c_ask=r3c_g(lean=.17, curl=-.1, tilt=.08, tw=.06, brow=1.2, wide=1.2),
    r3c_ask2=r3c_g(lean=.29, curl=.5, tilt=.15, nod=.06, brow=1.35, wide=1.2),
    r3c_lost=r3c_g(lean=.15, curl=.7, tilt=.20, nod=-.05, brow=1.35, wide=1.3),
    r3c_kp1=r3c_p(lean=.17, curl=.6),
    r3c_in=r3c_p(hip=(-.05, 0, .515), lean=.03, curl=-.4),
    r3c_over=r3c_p(hip=(-.04, -.01, .505), lean=.05, tw=.20, yaw=.45, wide=1.1),
    r3c_over2=r3c_p(hip=(-.04, -.01, .495), lean=.11, curl=.5, tw=.22, yaw=.45, tilt=.05, wide=.9),
    r3c_let=r3c_p(lean=.16, curl=.7, nod=.12, wide=.85),
    r3c_kneel=r3c_k((.20, -.16, .54), lean=.14, curl=.4, brow=1.),
    r3c_reach=r3c_k((.32, -.18, .78), lean=.18, curl=.3, brow=1.),
    r3c_take=r3c_k((.46, -.16, .96), lean=.27, curl=.1, brow=.5),
    r3c_step=r3c_k((.48, -.16, .98), hip=(-.04, 0, .47), lean=.36, curl=.2, feet=two((.24, .13, 0), (-.44, -.11, .03)), toe=(0, 1.2), hands=two((.26, .16, .52), (.48, -.16, .98)), brow=.3),
    r3c_rise=r3c_k((.57, -.15, 1.27), hip=(.02, 0, .50), lean=.24, curl=-.2, feet=two((.24, .13, 0), (-.40, -.11, .03)), toe=(0, 1.2), hands=two((.28, .16, .55), (.57, -.15, 1.27)), brow=.1),
    r3c_haul=b11_giving(hip=(-.19, 0, .77), lean=-.19, curl=.2, hands=two((.34, .16, 1.25), (-.30, -.30, .88)), nod=.22, brow=-.4, wide=.85))
r3c_low = A.LOW.update({"r3c_g0", "r3c_g1", "r3c_ask", "r3c_ask2", "r3c_lost", "r3c_kp1", "r3c_in", "r3c_over", "r3c_over2", "r3c_let", "r3c_kneel", "r3c_reach", "r3c_take", "r3c_step", "r3c_rise"})
# ---- r3b
r3b_free = A.FREE.update({"r3b_over", "r3b_flat", "r3b_prop", "r3b_kneel"})
r3b_low = A.LOW.update({"r3b_over", "r3b_flat", "r3b_prop", "r3b_kneel", "r3b_haul", "r3b_throw", "r3b_sat", "r3b_breath"})
r3b_W = [(0, (*W1[:2], -.98)), (.41, (*W1[:2], -1.0)), (.86, (-.43, -.32, -.55)), (.94, (-.43, -.32, -.55)), (1.22, (-.42, -.32, -.29)), (1.32, (-.42, -.32, -.30)), (1.74, (-.32, -.34, .02))]
r3b_G1 = (round(-.32 - r1c_o[0], 4), round(-.34 - r1c_o[1], 4))
r3b_Z = [(0, -2.90), (.41, -2.95), (.86, -2.46), (.94, -2.46), (1.22, -2.21), (1.32, -2.22), (1.76, -1.89)]
r3b_U = [(0, (.06, .10, .40)), (.05, (.06, .10, .40)), (.36, (.88, .14, .58)), (.52, (1.12, .17, .50)), (.62, (1.13, .17, .47))]
r3b_EL = [(-.6, .7, -.4), (-.6, .7, -.4)]
def r3b_sitting(**k): return P(**{**dict(hip=(-.06, 0, .14), lean=-.20, curl=.5, hands=two((.20, .14, .55), (.13, -.16, .55)), feet=two((.40, .13, 0), (.32, -.15, 0)), nod=.16, brow=-.3, wide=.85, el=r3b_EL), **k})
POSES_20_ = dict(
    r3b_over=P(hip=(0, 0, .10), lean=2.24, curl=1.3, feet=two((-.998, .10, .193), (-.995, -.18, .05)), toe=(1.55, 1.35), hands=two((.30, .15, -1.05), (-.14, -.35, .05)), nod=-.85, yaw=.30, brow=-.9, wide=.8, el=b8_EL),
    r3b_flat=b9_lie(lean=1.62, curl=.6, hip=(.0, 0, .15), feet=sym(-1.03, .12, .08)),
    r3b_prop=b9_lie(lean=1.42, curl=.5, hip=(-.02, 0, .27),feet=two((-.90, .12, .08), (-.84, -.12, .08)), nod=-.45, brow=-1., wide=.65),
    r3b_kneel=b9_lie(hip=(-.10, 0, .47), lean=1.38, curl=.5, feet=sym(-.55, .12, .07), toe=(2.5, 2.5), nod=-.25, yaw=.35, brow=-1., wide=.7),
    r3b_haul=P(hip=(-.02, 0, .50), lean=.62, hands=two((.50, .15, .40), (.50, -.12, .42)), feet=two((-.42, .11, .03), (.30, -.13, 0)), toe=(.9, 0), nod=.10, brow=-.9, wide=.75, el=r3b_EL),
    r3b_throw=r3b_sitting(hip=(-.12, 0, .30), lean=-.22, curl=.2, hands=two((.42, .13, .62), (.42, -.10, .62)), feet=two((.32, .13, 0), (.24, -.15, 0)), nod=.14, brow=-1., wide=.6),
    r3b_sat=r3b_sitting(hands=two((.42, .13, .50), (.42, -.10, .50))),
    r3b_breath=r3b_sitting(lean=-.02, curl=1.1, nod=.12, brow=.1, wide=.8))
# ---- r4 (review of the whole preview, 2026-12-24)
r4_free = A.FREE.update({"r4_chin", "r4_burst", "r4_stream", "r4_float", "r4_hang", "r4_kick", "r4_drop", "r4_heave", "r4_edge"})
# fall: Gold has pulled himself up on the pipe, it tears out, and he really drops: .7 m in a third of a second. The camera does not sink with him
def r4_fz(t): return -2.80 if t < .09 else -2.80 - 5.5 * (t - .09) ** 2
r4_FZ = [(round(i / 30, 4), round(r4_fz(i / 30), 4)) for i in range(15)]
r4_SNAP = [(0, 0.), (.40, 0.), (.47, -.10), (.50, -.19), (.54, -.19), (.62, 0.), (.9, 0.)]   # the pipe snaps down faster than the hand follows: without this the palm ends above the pipe and the fingers flip open
r4_ZA = -.93                               # height of Gold's wrist when the hand closes
r4_WA = (W1[0], W1[1], r4_ZA)
r4_RG = [(0, r4_ZA - .20), (.20, r4_ZA - .09), (.30, r4_ZA), (.45, r4_ZA)]
r4_RP = [(0, -.365), (.10, r4_ZA + .40), (.24, r4_ZA + .12), (.30, r4_ZA + .10), (.45, r4_ZA + .10)]
r4_CZ = [(0, r4_ZA), (.16, r4_ZA), (.24, r4_ZA - .010), (.32, r4_ZA - .030), (.40, r4_ZA - .058), (.45, r4_ZA - .072), (.50, r4_ZA - .066), (.58, r4_ZA - .030), (.70, r4_ZA - .042), (.9, b8_ZC)]
# pull: up, a slip back down, up again. One arm only, so the sky stands between arm and head
r4_PW = [(0, (*W1[:2], -1.02)), (.40, (*W1[:2], -1.05)), (.80, (-.43, -.32, -.60)), (.92, (-.43, -.32, -.59)), (1.03, (-.43, -.32, -.76)), (1.16, (-.43, -.32, -.75)), (1.50, (-.40, -.32, -.28)), (1.78, (-.32, -.34, .0))]
r4_PH = [(0, 1.92), (.40, 1.965), (.80, 1.93), (.92, 1.92), (1.03, 1.97), (1.16, 1.96), (1.50, 1.90), (1.78, 1.88)]
r4_PZ = [(round(i / 30, 4), round(at_([(t, w[2]) for t, w in r4_PW], i / 30) - at_(r4_PH, i / 30), 4)) for i in range(56)]
def r4_at(deg, w=W1): o = turn(r3a_OFF, deg); return (round(w[0] - o[0], 4), round(w[1] - o[1], 4), deg)
# offer: Purple's hand waits open with the palm up, Gold lays his hand into it from above
r4_P = (2.45, -.50, 140)
r4_W = (1.811, -.17, 1.0)
r4_O = (.065, -.054, -.085)
r4_OUP = [(1.08, (0, 0, -.02)), (1.30, (.03, -.025, .06)), (1.55, (.08, -.066, .17)), (1.8, (.11, -.09, .21))]
r4_OP = [(.24, add(r4_W, r4_O)), (.84, add(r4_W, r4_O)), (.92, add(r4_W, r4_O, (0, 0, -.025)))] + [(t, add(r4_W, r4_O, d)) for t, d in r4_OUP]
r4_OG = [(.76, r4_W), (.84, r4_W), (.92, add(r4_W, (0, 0, -.025)))] + [(t, add(r4_W, d)) for t, d in r4_OUP]
r4_EG = [(-.6, .6, -.4), (-.25, -.45, -.9)]
# lock: Purple's arm comes from above, like Blue's in the first picture; Gold's head leans away from his own arm
r4_LZ = -.36                                # Gold sits lower than the plate here; the picture ends above the plate
r4_LW = add((LG[0], LG[1], r4_LZ), turn((.03, -.19, 1.15), GA))
r4_SEE = add(r4_LW, (.012, -.03, 0))       # what the camera takes for the wrist: his whole face stays in the picture
r4_L = [(0, add(r4_LW, (0, 0, -.012))), (.35, add(r4_LW, (0, 0, -.018))), (.85, add(r4_LW, (0, 0, .008))), (1.30, r4_LW)]
def r4_locking(**k): return b11_locking(**{**dict(side=.10, tilt=-.22, yaw=-.12, hands=two((-.14, .30, .05), (.03, -.19, 1.15))), **k})
POSES_21_ = dict(
    r4_chin=Q(A.mirror(_OH), hip=(-.02, .02, .915), side=-.20, hands=two((.05, .24, 1.34), (.14, -.34, 1.92)), feet=two((.22, .12, .40), (-.10, -.10, .30)), toe=(.4, .9), nod=-.60, yaw=0., tilt=-.10, el=[(.2, .9, -.8), (-.1, .6, -.7)], brow=1.0, wide=1.2),
    r4_burst=P(hip=(-.02, -.01, .925), side=-.12, hands=two((.10, .48, 1.62), (.08, -.26, 1.92)), feet=two((.34, .16, .44), (-.26, -.14, .40)), toe=(.4, 1.0), nod=-.50, yaw=.05, el=[(.05, .95, -.35), (-.1, .6, -.7)], brow=1.7, wide=1.35),
    r4_stream=P(hip=(-.02, -.01, .925), side=-.06, hands=two((.02, .46, 1.74), (.05, -.20, 1.95)), feet=two((.42, .20, .74), (-.42, -.16, .66)), toe=(.6, 1.3), nod=-.52, yaw=.10, el=[(.05, .95, -.35), (-.1, .6, -.7)], brow=1.7, wide=1.35),
    r4_grab=P(hip=(0, 0, .115), lean=2.40, curl=-.3, feet=two(b8_FOOT, (-1.0, -.16, .03)), toe=(1.55, 1.35), hands=two((.40, .15, -.90), (.0, -.35, .05)), nod=-.85, yaw=.8, brow=-.8, wide=1.2, el=b8_EL),
    r4_hang=r3a_hang((.24, .44, 1.40), (.06, .08, .10), (-.10, -.09, .05), side=.12, al=(1., 1.02), brow=.7, wide=1.15),
    r4_kick=r3a_hang((.26, .42, 1.16), (.30, .11, .34), (-.24, -.10, .20), side=.12, al=(1., 1.03), toe=(.4, 1.), brow=.9, wide=1.2),
    r4_drop=r3a_hang((.10, .52, 1.56), (.10, .10, .06), (-.06, -.10, .02), side=.15, toe=(.8, .9), brow=1.6, wide=1.35),
    r4_heave=r3a_hang((.30, .40, 1.30), (-.26, .10, .30), (.28, -.10, .26), side=.10, al=(1., 1.02), nod=-.40, brow=.3, wide=.85),
    r4_edge=r3a_hang((.36, .30, 1.66), (.08, .12, .28), (-.24, -.10, .32), side=.08, al=(1., 1.), nod=-.34, brow=.3, wide=1.),
    r4_slip=P(hip=(0, 0, .11), lean=2.06, curl=.4, feet=sym(-1.0, .12, .10), toe=(1.5, 1.5), hands=two((.45, .15, -.75), (.0, -.35, .05)), nod=-.75, yaw=.3, brow=-1., wide=1.3, el=b8_EL),
    r4_give=b11_giving(lean=.36, hands=two((.60, .15, .87), (-.22, -.29, .86))),   # the far hand stays beside the hip: in front of it only a lump showed past the body
    r4_unsure=r3c_k((.20, -.13, .92), lean=.10, curl=.5, brow=1., el=r4_EG),       # his hand is still at his chest: he does not trust it yet
    r4_reach=r3c_k((.36, -.17, 1.08), lean=.18, curl=.2, brow=1., el=r4_EG),
    r4_lay=r3c_k((.54, -.16, 1.0), lean=.30, curl=.1, brow=.5, el=r4_EG),
    r4_lockA=r4_locking(nod=-.34, brow=.6, wide=1.1), r4_lockB=r4_locking(nod=-.38, tilt=-.26, brow=.25, wide=.95), r4_lockC=r4_locking(brow=.4),
    r4_hold=P(hip=(.0, 0, .87), lean=.46, hands=two((.62, .14, .92), (-.10, -.30, .80)), feet=two((.05, .13, 0), (-.20, -.14, 0)), nod=.10, brow=.15),
    r4_hold2=P(hip=(-.03, 0, .86), lean=.41, hands=two((.62, .14, .92), (-.13, -.30, .82)), feet=two((.05, .13, 0), (-.20, -.14, 0)), nod=.08, brow=.1),
    # looks: the breath goes out, the shoulders sink, the lids come down
    r4_sink=r3c_p(hip=(-.05, -.01, .475), lean=.20, curl=1.1, tw=.22, yaw=.45, nod=.10, tilt=.06, wide=.45),
    r4_let=r3c_p(hip=(-.05, 0, .49), lean=.17, curl=.8, nod=.12, wide=.80))
r4_low = A.LOW.update({"r4_grab", "r4_slip", "r4_unsure", "r4_reach", "r4_lay", "r4_lockA", "r4_lockB", "r4_lockC", "r4_sink", "r4_let"})
r4_BLUE = [(-.5, "cheerjump", *b10_WIN), (.55, "calmP", *b10_WIN, .35)]     # he cheers once, then nobody is there
r4_ALONE = [(-1, "calmP", *b10_WIN)]
SHOTS = [
    sh(0.0, "open", "canyon", travel([(0, *near(W0)), (.24, *near(W0, .94)), (.50, (-2.25, -.80, .15), (-.25, -.12, -.58), 31), (.76, (-3.25, -1.12, 1.12), (.30, -.33, -.32), 26), (1, (-3.36, -1.17, 1.22), (.32, -.34, -.30), 26)], "first only fear and a slipping hand, then the drop and the finish he could lose", hand=.5),
       dict(G=b1_G([(-1, "b1_fear2"), (-.15, "b1_fear", .4), (.43, "b1_slip", .16), (.80, "b1_fear2", .45), (1.33, "b1_pain", .22), (1.62, "b1_up", .42), (2.25, "b1_miss", .22), (2.62, "b1_end2", .5), (3.05, "b1_end", .5)]),
            B=b1_B([(-1, "b1_hold"), (.43, "b1_strain", .14), (1.33, "b1_haul", .30), (2.60, "b1_glance", .42)]), P=[(-1, "run", 4.5, 0, 0), (-.95, "run", 17.5, 0, 0, 4.95)]),
       gait=dict(P="run"), z=dict(G=b1_ZG), cling=dict(B=held("L", b1_dn(b1_SB), off=TOPOFF), G=held("R", b1_dn(b1_SG))), fingers=LOCK("B", [(0, 1), (.38, .93), (.52, .80), (1.30, .84), (1.50, 1)], [(0, 1), (.40, 1), (.54, .72), (1.30, .78), (1.50, 1)]), hit=[.45], hitk=.35,
       fx=[FALLBITS(-.5, 26, (-.20, -.36, .30), spread=.75, size=1.3, v=(-.1, 0, .2)), FALLBITS(-.35, 9, (-.05, .30, -.05), spread=.6, size=1.2), FALLBITS(.45, 12, (-.05, -.55, -.05), spread=.5, size=1.3), FALLBITS(1.5, 12, (-.08, -.75, -.15), spread=1.4, size=1.7), dict(k="dust", t=.45, at=(-.05, -.5, -.1), n=6, size=.5), dict(k="sweat", who="G", t=-.2, dur=2.2), dict(k="halo", t=-1., at=(29.2, 0, 2.5), dz=0, r=4.2, a=.95, col="#ffc02e"), DRIFT], focus=[(0, "G"), (2.2, "G"), (3.2, (6, 0, .5))], fstop=4., life=1.3),
    sh(beat(10), "trust", "canyon", push((-1.02, -.72, .60), (-.33, -.10, -.60), 31, "we look down with Blue at a face that trusts him", by=.12),
       dict(G=b1_G([(-.5, "b1_end"), (.02, "b1_trust", .40), (.45, "b1_nod", .20), (.66, "b1_trust", .24)]), B=b1_B([(-.5, "b1_glance"), (.04, "b1_seegold", .34)])), z=dict(G=[(0, G0[2])]), cling=GRIPB, fingers=LOCK("B"), focus="G", fstop=4., fx=[FALLBITS(-.2, 6, (.0, -.5, -.1), spread=.8, size=1.1), DRIFT]),
    sh(beat(12), "redcome", "canyon", rack((1.95, -.35, .75), (-2.0, .28, .47), 52, "Blue sees that another one will be faster", "B", "R", .10),
       dict(G=b1_G([(0, "b1_trust")]), B=b1_B([(-.5, "b1_seegold"), (.0, "b1_seered", .26), (.45, "b1_glance", .34)]), R=[(-1, "run", -16.0, .75, 0), (-.95, "run", -4.5, .75, 0, 2.3)]), gait=dict(R="sprint"), z=dict(G=[(0, G0[2])]), cling=GRIPB, fingers=LOCK("B"),
       fx=[dict(k="dust", t=.05, at=(-11.2, .75, 0), n=8), dict(k="dust", t=.45, at=(-8.9, .75, 0), n=8), dict(DRIFT, at=(-6., .5, 1.2))], focus=[(0, "B"), (.08, "B"), (.26, "R"), (.52, "R"), (.76, "B")], fstop=3.2),
    sh(beat(14), "loosen", "canyon", push(add(W0, (-.10, -1.02, .06)), add(W0, (-.015, 0, .005)), 52, "the friendship ends finger by finger", by=.18),
       dict(G=[(0, "b2_trust", *G0[:2], GA), (.42, "b2_see", *G0[:2], GA, .22)], B=[(0, "b2_glance", *BLIE)]), z=dict(G=[(t, round(G0[2] + d, 4)) for t, d in b2_S]),
       cling=dict(B=held("L", W0, off=TOPOFF), G=held("R", [(t, add(W0, (0, 0, d))) for t, d in b2_S])),
       fingers=[WRAP("B", "L", "G", "R", r1a_open), WRAP("G", "R", "B", "L", [[(0, 1)], [(0, 1)], [(0, 1)], [(0, 1.9)]])], focus=add(W0, (0, -.06, .03)), fstop=3.2, fx=[DRIFT]),
    sh(beat(16), "drop", "canyon", travel([(0, (-1.55, -.94, -.50), (-.36, -.12, -.38), 30), (.36, (-1.46, -.88, -.52), (-.36, -.12, -.38), 30), (.70, (-2.35, -1.85, -1.28), (-.26, -.36, -1.20), 28), (1, (-2.62, -2.10, -1.30), (-.12, -.32, -.98), 27)], "we fall with him and stop as hard as he does", hand=.25),
       dict(G=[(0, "b2_hand", *G0[:2], GA), (.10, "b2_know", *G0[:2], GA, .20), (.33, "r1a_plead", *G0[:2], GA, .17), (.52, "r1a_fall", *G0[:2], GA, .14), (.66, "r2a_grab", GS[0], -.28, GA, .17), (.835, "b2_jerk", *GS[:2], GA, .11), (1.0, "b2_sway", *GS[:2], GA, .18), (1.18, "strut2", *GS[:2], GA, .20)],
            B=[(0, "b2_glance", *BLIE), (.80, "b2_push", *BLIE, .26), (1.02, "r2a_turn", .60, .17, -90, .22), (1.20, "coil", .80, .17, 0, .24)]),
       z=dict(G=b2_Z), cling=dict(B=held("L", W0, -1, .84, TOPOFF), G=held("R", add(W0, (0, 0, -.038)), -1, .49) + [(.80, 9., "L", strutw(0))] + [(t, 9., "L", strutw(d)) for t, d in ((.90 + .03 * i, at_(b2_D, .90 + .03 * i)) for i in range(15))]),
       # exactly the hand "loosen" ends with: one finger still holds. It opens, the open hand stays in the air over Gold for a third of a second, only then he pulls it back
       strut=b2_D, fingers=[WRAP("B", "L", "G", "R", [[(0, .08), (.46, .10), (.84, .16), (1.02, .9)], [(0, .13), (.46, .12), (.84, .18), (1.02, 1)], [(0, .19), (.46, .14), (.84, .20), (1.02, 1)], [(0, .85), (.28, .82), (.44, .58), (.84, .60), (1.02, 1)]]), WRAP("G", "R", "B", "L", [[(0, 1), (1, 1)]] * 3 + [[(0, 1.5), (.45, 1.1), (1, 1.1)]]), WRAP("G", "L", "strut", None, [(.74, .75), (.88, 1)])],
       hit=[b2_T1], fx=[FALLBITS(b2_T1, 14, (-.4, -.6, -1.0), size=1.3), dict(k="dust", t=b2_T1, at=(-.36, -.62, -.95), n=7, size=.6), DRIFT], focus="G", fstop=3.6, blur=.6),
    sh(beat(20), "over", "canyon", hold((-2.32, -2.60, -2.38), (-.65, .06, -.52), 25, "from down here even the last helper is only a shadow that jumps away"),
       dict(G=[(-.4, "b3_after", *b3_R, GA), (.05, "b3_please", *b3_R, GA, .34), (.60, "b3_alone", *b3_R, GA, .34), (.92, "b3_alone2", *b3_R, GA, .45)], B=[(-.2, "run", .95, .17, 0), (-.15, "run", 9, .17, 0, 2.2)], R=[(-1.25, "run", -8.6, .75, 0), (-1.175, "run", -3.95, .75, 0, 1.07), (-.105, "b3_leap1", -1.80, .75, 0, .39), (.285, "b3_leap2", .35, .75, 0, .39), (.675, "run", 9.5, .75, 0, 1.8)]), gait=dict(R="run", B="run"),
       z=dict(G=[(0, round(b3_W[2] - b3_L[2], 4))], R=b3_arc), cling=dict(G=held("L", b3_W)), strut=[(0, 4)], fingers=ONSTRUT, focus="G", fstop=5., hit=[.675], hitk=.40, fx=[FALLBITS(.675, 10, (.1, .5, -.3)), DRIFT]),
    sh(beat(24), "lead", "canyon", b6_with("P", "calm and alone at the front, the finish is already his", [(0, (-2.10, -2.35, .80), (.60, 0, 1.12), 27), (1, (-1.85, -2.10, .84), (.75, 0, 1.12), 27)], hand=.35), dict(P=[(-1, "run", 16.5, b4_Y, 0), (-.95, "run", 33, b4_Y, 0, 3.3)]), gait=dict(P="run"), fx=[DRIFT], focus="P", fstop=5., blur=.6),
    sh(beat(27), "mem1", "track", b6_with("P", "once they ran side by side", [(0, (3.40, -2.14, 1.05), (-.11, .05, 1.10), 38), (1, (3.25, -2.04, 1.05), (-.11, .05, 1.10), 38)], hand=.35), dict(P=[(-1, "run", -7.6, -.25, 0), (-.95, "run", 9, -.25, 0, 2.6)], G=[(-1.1, "run", -8.71, .65, 0), (-1.04, "run", 8.49, .65, 0, 2.68)]), gait=dict(P="sprint", G="sprint"), eyes=dict(G=[(0, "P")]), fx=[dict(k="motes", n=60, col="#fff0d0")], focus="P", fstop=5., blur=.6),
    sh(beat(28), "mem2", "track", push((3.50, .60, 1.05), (-.10, -.60, .76), 27, "from the front we see both faces and the empty space between them: once he ran past this same hand", by=.05),
       dict(G=[(-.5, "r2a_try", 0, 0, 0), (-.10, "r2a_up", 0, 0, 0, .34), (.26, "r2a_far", 0, 0, 0, .26), (.56, "r2a_down", 0, 0, 0, .34)], P=[(-1, "run", -3.95, -1.14, 0), (-.95, "run", 4.0, -1.14, 0, 2.9)]), later="further on in the same old race: Gold has fallen, Purple runs past",
       gait=dict(P="run"), eyes=dict(P=[(0, (.9, 0, .5)), (.42, (12, -.8, 1.5))]),
       fingers=[dict(who="G", hand="R", on=("P", "L"), k=[(0, .55), (.24, .38), (.46, .42), (.60, 1), (.9, .8)], free=1)], fx=[dict(k="motes", n=60, col="#fff0d0")], focus="G", fstop=5.),
    sh(beat(31), "stop", "canyon", push((28.05, -2.55, .34), (28.02, -.42, .46), 28, "a few centimetres are missing and he does not take them", to=((28.44, -1.62, .17), (28.30, -.48, .17), 34), t=(.05, .80), hand=0),
       dict(P=[(-1, "run", 24.13, b4_Y, 0), (-.95, "calmP", XP - .07, b4_Y, 0, 1.35)]), gait=dict(P="run"), hit=[.45], hitk=.22, fx=[DRIFT], focus=(28.30, -.62, .06), fstop=3.2),
    sh(beat(33), "back", "canyon", orbit("P", "something behind him is stronger than the line in front", 2, -7, r=1.75, h=1.60, z=(-.04, .02), lens=48), dict(P=[(-.6, "calmP", XP, b4_Y, 0), (.08, "b4_look", XP, b4_Y, 0, .52), (.58, "b4_look2", XP, b4_Y, 0, .34)]), fx=[DRIFT], focus="P", fstop=2.8),
    sh(beat(35), "slip", "canyon", hold(add(S0, (-1.085, -.82, -.03)), add(S0, (-.070, .070, -.14)), 48, "his time is running out"), dict(G=[(-.4, "b4_slip", *b4_R, GA), (.08, "b4_slip2", *b4_R, GA, .34)]),
       z=dict(G=[(t, round(w[2] - b4_L[2], 4)) for t, w in b4_PATH]), cling=dict(G=held("L", [(t + .03, w) for t, w in b4_PATH], step=.04)), strut=b4_SINK,
       fingers=[WRAP("G", "L", "strut", None, [[(.02, 1), (.16, .14)], [(.12, 1), (.32, .88)], [(0, 1), (1, 1)], [(0, 1), (1, 1)]])], hit=[.22], hitk=.18, focus=add(S0, (0, 0, .02)), fstop=4., fx=[FALLBITS(.12, 8, (.0, -.6, -1.0), size=.7), DRIFT]),
    sh(beat(37), "price", "canyon", push((29.22, -1.02, 1.58), (XP + .005, b5_Y + .06, 1.66), 40, "we see in his eyes what it costs", to=((29.06, -.925, 1.593), (XP - .075, b5_Y + .005, 1.67)), hand=.1),
       dict(P=[(0, "b5_look", XP, b5_Y, 0), (.12, "b5_in", XP, b5_Y, 0, .34), (.42, "b5_shut", XP, b5_Y, 0, .20)]),
       eyes=dict(P=[(0, (29.8, -.45, 1.35)), (.12, (40, -.36, 2.0))]), slow=[(.25, .9, .60)], focus="P", fstop=2.4, fx=[DRIFT]),
    sh(beat(40), "turn", "canyon", travel([(0, (28.50, -1.30, 1.22), (28.20, b5_Y, 1.42), 23), (.26, (27.72, -1.36, 1.14), (28.12, b5_Y, 1.42), 24), (.50, (26.05, -1.16, .50), (27.95, -.50, .80), 25), (1, (24.20, -1.10, .36), (26.15, -.46, .92), 25)], "with him the whole race turns round", hand=.2),
       dict(P=[(0, "b5_shut", XP, b5_Y, 0), (.01, "b5_pivot", XP, b5_Y, -90, .15), (.17, "b5_set", XP, b5_Y, -180, .14), (.33, "b5_drive", XP, b5_Y, -180, .06), (.36, "b5_drive", XP - 1.08 * b5_VT, b5_Y + 1.08 * b5_VT * b5_K, 180, 1.4)]),
       gait=dict(P="sprint"), eyes=dict(P=[(0, None), (.22, (18, -1.9, 1.0))]), slow=[(.27, .45, .5)], eyelight=dict(P=[(0, 0), (.09, 0), (.20, 1)]),
       fx=[dict(k="dust", t=.45, at=(XP + .60, b5_Y + .10, 0), n=50, size=2.1), dict(k="dust", t=.64, at=(XP - .35, b5_Y + .10, 0), n=9, size=.7), dict(k="ring", t=.45, at=(XP + .25, b5_Y, .02), flat=1, col="#d9b8ff", size=1.1), dict(k="trail", who="P", t=.45, a=.85, col="#b98cff")],
       hit=[.45], hitk=.6, focus="P", fstop=4., blur=.6),
    sh(beat(42), "launch", "canyon", b6_with("P", "low at the ground we feel how fast he gives the win away", [(0, (-.60, -2.30, .40), (-.02, 0, 1.0), 27), (1, (-1.10, -2.10, .36), (-.18, 0, 1.0), 27)], hand=.35),
       dict(P=[(-1, "b5_drive", b5_X + .8 * b5_VL, -.20 - .8 * b5_VL * b5_K, 180), (-.95, "b5_drive", b5_X - 1.48 * b5_VL, -.20 + 1.48 * b5_VL * b5_K, 180, 2.6)]),
       gait=dict(P="sprint"), eyelight=dict(P=1), fx=[dict(k="trail", who="P", t=-1, a=.85, col="#b98cff"), *[dict(k="dust", t=q, at=b5_foot(q), n=6, size=.55, seed=i) for i, q in enumerate((.0, .2, .4, .6, .8))], DRIFT], hit=[.375], hitk=.25, focus="P", fstop=4., blur=.8),
    sh(beat(44), "pass", "canyon", b6_with("P", "the others run to the prize and he runs to a person", [(0, (-4.5, .45, 1.50), (.9, .62, 1.05), 26), (.30, (-3.7, .42, 1.50), (.9, .52, 1.05), 25), (.65, (-2.7, .05, 1.45), (1.0, .05, 1.08), 26), (1, (-2.35, -.45, 1.42), (.9, -.02, 1.12), 27)]),   # always in front of him and between the ropes: they come past us, meet him on the WIDE plate with a metre of air between, and go away behind him to the gate
       dict(P=[(-1, "b6_focus", 25.94, -.87, 180), (-.95, "b6_focus", 2.70, .30, 180, 3.678)],
            B=[(-1, "b6_blue", 12.95, .41, 0), (-.95, "b6_blue", 22.13, 1.24, 0, 3.717)],
            R=[(-1, "b6_red", 14.10, .50, 0), (-.95, "b6_red", 23.97, .50, 0, 3.85)]), own_clips=[b6_RED, b6_BLUE],
       gait=dict(P="sprint", B="run", R="run"), eyelight=dict(P=1.4), eyes=dict(R=[(0, "P"), (.75, (40, -.5, 1.5))], B=[(.10, "P")]), strut=[(0, 6)], fx=[dict(k="trail", who="P", t=-1), DRIFT], focus="P", fstop=5.6, blur=.7),
    sh(beat(49), "eyes", "canyon", b6_with("P", "nothing but Gold exists for him now", [(0, (-2.10, -.70, 1.52), (-.325, .025, 1.52), 52), (1, (-1.36, -.44, 1.54), (-.335, -.025, 1.56), 52)], hand=.3),
       dict(P=[(-1, "b6_focus", 13.9, 0, 180), (-.95, "b6_focus", 1.0, 0, 180, 2.0)]), gait=dict(P="sprint"), eyelight=dict(P=[(0, 1.2), (.35, 2.4)]), strut=[(0, 6)], fx=[dict(k="trail", who="P", t=-1), DRIFT], focus="P", fstop=2.4, blur=.4),
    sh(beat(50), "tear", "canyon", travel([(0, (-1.80, -1.50, -1.05), (-.36, -.52, -1.22), 36), (.52, (-1.72, -1.42, -1.03), (-.36, -.52, -1.20), 36), (.80, (-2.75, -2.05, -1.10), (-.10, -.50, -1.50), 30), (1, (-2.85, -2.12, -1.05), (-.10, -.50, -1.48), 30)], "the last thing that carries him breaks and we drop with him", hand=.4),
       dict(G=[(0, "b6_hang", *b6_GX[:2], GA), (.04, "b6_kick", *b6_GX[:2], GA, .36), (.45, "b6_yank", *b6_GX[:2], GA, .11), (.56, "b6_swing", *b6_GX[:2], GA, .11), (.64, "b6_up", *b6_GX[:2], GA, .16)]),
       z=dict(G=[(t, z - .03) for t, z in b6_Z]), cling=dict(G=held("L", [(t, add(strutw(b6_deg(max(0, t - .022))), (0, 0, at_(r4_SNAP, t)))) for t in (i * .03 for i in range(31))], off=r1c_DN, step=.034)), strut=b6_TEAR,
       fingers=ONSTRUT, hit=[.45], fx=[dict(k="sparks", t=.45, at=(1.25, -.62, -.97), n=30, size=1.3), dict(k="dust", t=.45, at=(1.20, -.62, -1.02), n=9, size=.7), FALLBITS(.45, 16, (.7, -.6, -1.0)), DRIFT], focus="G", fstop=4., blur=.6),
    sh(beat(52), "leap", "canyon", hold((-1.55, -1.45, .16), (1.15, -.15, .80), 27, "he does not slow down where every other one would"),
       dict(P=[(-1, "b7_plant", 7.39, -.17, 180), (-.95, "b7_plant", 3.15, -.17, 180, .95), (0, "b7_plant", 2.10, -.17, 180, .20), (.20, "b7_spring", 1.68, -.17, 180, .10), (.30, "b7_dive", 1.05, -.17, 180, .13)]),
       gait=dict(P="sprint"), z=dict(P=b7_JZ), eyelight=dict(P=1), strut=[(0, 14)], fx=[dict(k="trail", who="P", t=-1), dict(k="dust", t=.20, at=(2.2, -.17, 0), n=16, size=1.2), DRIFT], focus="P", fstop=4., blur=.8),
    sh(beat(53), "fall", "canyon", push((-2.85, -2.65, -.95), (-.08, -.25, -.86), 26.5, "both must be in one picture or nobody believes it", to=((-2.65, -2.45, -.95), (-.12, -.25, -.98), 27.5), t=(.0, 1.)),
       dict(G=[(0, "r4_chin", *b7_G, GA), (.07, "r4_burst", *G1[:2], GA, .12), (.19, "r4_stream", *G1[:2], GA, .18)],
            P=[(0, "b7_fly", 1.05, -.17, 180), (.01, "b7_land", .20, -.17, 180, .27), (.28, "b7_skid", .09, -.17, 180, .08), (.36, "b7_lunge", .04, -.17, 180, .09)]),
       z=dict(G=r4_FZ, P=b7_FZ), cling=dict(P=[(.38, 9, "L", (W1[0] + .11, W1[1] - .07, -.365)), (.36, 9, "R", (.055, .20, .055))], G=[(-1, .07, "L", strutw(14))]),   # he falls away from the edge faster than the hand comes
       strut=[(0, 14)], strutgone=.09, eyelight=dict(P=1), fingers=[WRAP("G", "L", "strut", None, [(.05, 1), (.15, .1)]), dict(WRAP("P", "L", "G", "R", .02), free=1), dict(WRAP("G", "R", "P", "L", .02), free=1)],
       hit=[.28], hitk=.4, fx=[dict(k="trail", who="P", t=-1), dict(k="sparks", t=.12, at=(1.25, -.62, -.97), n=22, size=1.2), FALLBITS(.12, 16, (.3, -.6, -1.1), size=1.2), dict(k="dust", t=.28, at=(.15, -.30, 0), n=12), DRIFT], focus="G", fstop=5.),
    sh(beat(55), "reach", "canyon", push(add(r4_WA, (-1.28, -.84, -.02)), add(r4_WA, (.07, -.07, .05)), 42, "for one breath nobody knows if it is enough, then the fingers close", by=.10, hand=.1),
       dict(G=[(0, "r3a_float", *r3a_at(GA))], P=[(0, "b8_lunge", .04, -.17, 180), (.01, "r4_grab", .0, -.17, 180, .24)]),
       z=dict(G=b8_root(r4_RG, [(0, 1.95), (.45, 1.955)], .45)),
       cling=dict(P=held("L", b8_path(r4_RP, .45, x=[(0, .11), (.26, .05)], y=[(0, -.07), (.14, -.12), (.22, -.12), (.30, -.02)])) + b8_BRACE, G=held("R", b8_path(r4_RG, .45, x=[(0, -.02), (.30, 0)]))),
       strut=[(0, 14)], strutgone=-.33, eyelight=dict(P=1), fingers=[dict(WRAP("P", "L", "G", "R", [(0, .05), (.23, .10), (.36, 1)]), free=[(0, 1), (.22, 1), (.30, 0)]), dict(WRAP("G", "R", "P", "L", [(0, .05), (.25, .10), (.38, .9)]), free=[(0, 1), (.23, 1), (.31, 0)])], fx=[DRIFT], focus=add(r4_WA, (0, 0, .08)), fstop=4.),
    sh(beat(56), "catch", "canyon", travel([(0, add(r4_WA, (-2.05, -.54, -.12)), add(r4_WA, (.05, -.05, .06)), 33), (.12, add(r4_WA, (-2.05, -.54, -.12)), add(r4_WA, (.05, -.05, .06)), 33), (.58, add(b8_WA, (-2.60, -.78, -.40)), add(b8_WA, (.05, -.12, -.36)), 36), (1, add(b8_WA, (-2.66, -.80, -.42)), add(b8_WA, (.05, -.12, -.38)), 36)], "the hand closes and then the weight comes: we give way with the weight"),
       dict(G=[(0, "r3a_float", *r3a_at(GA)), (.10, "r3a_taut", *r3a_at(GA), .32), (.47, "r3a_kick", *r3a_at(GA), .34)], P=[(0, "r4_grab", .0, -.17, 180), (.20, "b8_yank", -.02, -.17, 180, .26)]),
       z=dict(G=b8_root(r4_CZ, r3a_CH, .9)),
       cling=dict(P=held("L", b8_path([(t, z + .10) for t, z in r4_CZ], .9, x=.05, y=-.02)) + b8_BRACE, G=held("R", b8_path(r4_CZ, .9))),
       strut=[(0, 14)], strutgone=-9, eyelight=dict(P=[(0, 1), (.10, 1), (.42, 0)]),
       fingers=LOCK("P", [(0, 1), (1, 1)], [(0, .9), (.10, 1)]),   # they closed inside "reach"
       hit=[.45], fx=[FALLBITS(.45, 14, (.0, -.35, -.25), size=1.1), DRIFT], focus="G", fstop=4., blur=.6),
    sh(beat(58), "slide", "canyon", crane((-2.15, -2.45, .50), (-.12, -.26, -.62), ((-2.25, -2.55, .32), (-.14, -.28, -.80)), 31, "he could go down with him, one foot at the bar decides"),
       dict(G=[(0, "r3a_kick", *r3a_at(GA)), (.02, "r3a_back", *r3a_at(-146), .36), (.38, "r3a_out", *r3a_at(-112), .26), (.64, "r3a_still", *r3a_at(-88), .25)], P=[(0, "b8_yank", -.02, -.17, 180), (.01, "r1c_slid", -.105, -.17, 180, .41), (.44, "r1c_holds", -.105, -.17, 180, .26)]),
       z=dict(G=b8_root(r1c_SZ, r3a_SH, .9)),
       cling=dict(P=held("L", b8_path([(t, z + .10) for t, z in r1c_SZ], .9, x=.05, y=-.02)) + b8_BRACE, G=held("R", b8_path(r1c_SZ, .9))),
       strut=[(0, 14)], strutgone=-9, fingers=LOCK("P"),
       hit=[.42], hitk=.7, fx=[FALLBITS(.05, 7, (.02, -.35, -.05), size=.8), FALLBITS(.42, 12, (.0, -.35, -.25), size=1.1), DRIFT], focus="G", fstop=5.),
    sh(beat(60), "pull", "canyon", travel([(0, (-2.45, -2.35, -1.15), (-.22, -.24, -.96), 30), (.21, (-2.45, -2.35, -1.15), (-.22, -.24, -.96), 30), (.53, (-2.35, -2.25, -.80), (-.20, -.22, -.68), 30), (.68, (-2.35, -2.25, -.80), (-.20, -.22, -.68), 30), (1, (-2.25, -2.15, -.12), (-.12, -.20, -.16), 30)], "we rise with every pull, it costs all he has", hand=.3),
       dict(G=[(0, "r4_hang", *r4_at(-88)), (.05, "r4_kick", *r4_at(-96), .34), (.44, "r4_heave", *r4_at(-112), .40), (.90, "r4_drop", *r4_at(-116), .14), (1.14, "r4_heave", *r4_at(-130), .28), (1.44, "r4_edge", *r4_at(-140, r4_PW[-1][1]), .32)],
            P=[(0, "r3b_over", -.105, -.17, 180), (.36, "r3b_flat", .16, -.17, 180, .46), (.88, "r4_slip", .02, -.17, 180, .17), (1.14, "r3b_prop", .24, -.17, 180, .30), (1.44, "r3b_kneel", .30, -.20, 180, .34)]),
       z=dict(G=r4_PZ), cling=dict(P=held("L", r4_PW, off=TOPOFF) + b9_PH, G=held("R", r4_PW)), wind=(4., 2.), strut=[(0, 14)], strutgone=-9, fingers=LOCK("P"), hit=[.45, .98, 1.35], hitk=.35,
       fx=[FALLBITS(.48, 7, (0, -.2, -.05), size=.7), FALLBITS(1.38, 9, (0, -.1, -.05), size=.7), dict(k="sweat", who="P", t=.4, dur=1.4), DRIFT], focus="G", fstop=4.),
    sh(beat(64), "up", "canyon", push((1.95, -3.05, 1.80), (.46, .22, .40), 32, "now we see his face: one knee on the metal and he is back", to=((2.05, -3.0, 1.85), (1.04, .28, .40), 32), t=(.0, .62)),
       dict(G=[(0, "r2b_climb", -.34, .30, 0), (.01, "b9_knee", -.08, .34, 0, .29), (.30, "b9_swing", .14, .36, 0, .13), (.43, "b9_all", .34, .38, 0, .17), (.64, "b9_spent", .34, .38, 0, .24)],
            P=[(0, "r3b_haul", .80, .20, 180), (.03, "r3b_throw", 1.34, .20, 180, .33), (.36, "r3b_sat", 1.66, .20, 180, .16), (.62, "r3b_breath", 1.66, .20, 180, .28)]),
       z=dict(G=[(0, -1.24), (.28, 0)]), cling=dict(P=held("L", r3b_U, off=(.09, 0, .05), t1=.62) + held("R", r3b_U, off=(.05, .08, .07), t1=.60), G=held("R", r3b_U, t1=.58) + held("L", (.10, .52, .10), -1, .34)), strut=[(0, 14)], strutgone=-9,
       wind=(-.35, .05), fingers=[dict(f, free=[(0, 0), (.60, 0), (.63, 1)]) for f in LOCK("P", [(0, 1), (.60, 1), (.63, .6)], [(0, 1), (.60, 1), (.63, .5)])], hit=[.45], hitk=.5,
       fx=[FALLBITS(.22, 8, (-.02, .25, -.05), size=.7), dict(k="dust", t=.26, at=(.10, .28, 0), n=4, size=.4, col="#a86a5c"), dict(k="dust", t=.46, at=(1.70, .16, 0), n=8, size=.6, col="#a86a5c"), DRIFT], focus="G", fstop=5.),
    sh(beat(67), "both", "canyon", hold((-5.0, .22, 1.62), (1.0, .10, 1.13), 70, "the winner is small and alone, the two here are not"),
       dict(G=[(-.3, "b10_four2", *r1d_G), (0, "b10_four1", *r1d_G, .36), (.36, "b10_four2", *r1d_G, .34), (.70, "b10_kg1", *r1d_G, .50), (1.22, "b10_kg2", *r1d_G, .40)],
            P=[(-.2, "r1d_sit2", *r1d_P), (.05, "r1d_sit1", *r1d_P, .28), (.32, "r1d_tuck", *r1d_P, .30), (.60, "r1d_rise", *r1d_P, .30), (.88, "r1d_kp1", *r1d_P, .34), (1.30, "r1d_kp2", *r1d_P, .42)],
            B=[(-1, "run", 21.2, -.38, 0), (-.95, "run", *b10_WIN, 1.86), (1.0, "cheerjump", *b10_WIN)], R=[(-1, "run", 17.6, 1.0, 0), (-.95, "tired", 25.4, 1.0, 0, 2.5)]),
       gait=dict(B="run", R="run"), eyes=dict(G=[(.75, "B")], P=[(.95, r1d_GO), (1.15, r1d_by((1.2, -2., 1.4))), (1.28, r1d_by((2.6, -3., 1.4))), (1.42, r1d_by(b10_BACK))]), strut=[(0, 14)], strutgone=-9, fx=[b10_DUST], focus="G", fstop=14.),
    sh(beat(72), "gold", "canyon", push((2.35, -1.30, 1.24), (b10_G[0] + .03, b10_G[1] + .02, 1.17), 58, "he does not understand why anybody would do this", by=.14, t=(.15, 1.)),
       dict(G=[(-.3, "r3c_g0", *b10_G), (0, "r3c_g1", *b10_G, .34), (.34, "r3c_ask", *b10_G, .34), (.82, "r3c_ask2", *b10_G, .30), (1.22, "r3c_lost", *b10_G, .42)]), wind=(-.35, .05),   # the ends of the scarf stay on his back, as in "both"
       eyes=dict(G=[(0, (28, 0, 1.6)), (.26, (4, -.8, 1.3)), (.36, b10_PO)]), strut=[(0, 14)], strutgone=-9, focus="G", fstop=3.2, fx=[DRIFT]),
    sh(bar(19), "looks", "canyon", push((.35, -1.08, 1.18), (2.24, -.725, 1.20), 45, "one look at the gold behind him, and we come closer while he lets it go", by=.14, t=(.25, 1.)),
       dict(P=[(-.3, "r3c_kp1", *b10_P), (0, "r3c_in", *b10_P, .28), (.28, "r3c_over", *b10_P, .34), (.66, "r4_sink", *b10_P, .44), (1.16, "r4_let", *b10_P, .40)], B=r4_BLUE, R=r2c_RED),
       eyes=dict(P=[(0, b10_GO), (.30, (1.0, -.85, 1.25)), (.40, (1.4, -1.9, 1.3)), (.52, b10_BACK), (1.12, (1.4, -1.9, 1.3)), (1.22, (1.0, -.85, 1.2)), (1.32, b10_GO)]), wind=(6.0, 1.2), strut=[(0, 14)], strutgone=-9, focus="P", fstop=5., fx=[DRIFT]),
    sh(bar(20), "answer", "canyon", push((1.02, -.10, 1.14), (b10_P[0], b10_P[1] - .01, 1.20), 37, "he says it as if it was nothing", to=((.92, -.06, 1.06), (b10_P[0], b10_P[1] - .06, 1.58), 35), t=(.52, .98), ease=(.5, .4)),
       dict(P=[(-.3, "r2c_let", *b10_P), (0, "r2c_say", *b10_P, .20), (.18, "r2c_shrug", *b10_P, .26), (.54, "r2c_race", *b10_P, .28), (.95, "b10_push", *b10_P, .28), (1.22, "b10_up", *b10_P, .46)]),
       eyes=dict(P=[(-1, b10_GO)]), wind=(2.0, -.4), strut=[(0, 14)], strutgone=-9, focus="P", fstop=3.5, fx=[DRIFT]),
    sh(bar(22), "offer", "canyon", push((-2.25, -.86, .74), (1.95, -.10, 1.0), 47, "the hand from the memory comes back, this time from above", by=.17, t=(.25, 1.)),
       dict(G=[(0, "r4_unsure", *b11_G), (.38, "r4_reach", *b11_G, .22), (.58, "r4_lay", *b11_G, .20), (1.0, "r3c_step", *b11_G, .30), (1.30, "r3c_rise", 1.58, .22, -40, .44)],
            P=[(-.2, "calmP", *r4_P), (.0, "r4_give", *r4_P, .24), (1.04, "r3c_haul", *r4_P, .56)], B=r4_ALONE, R=[(-1, "tired", *r2c_RED[1][2:5])]),
       cling=dict(P=held("L", r4_OP, .24, 9), G=held("R", r4_OG, .76)),
       fingers=[dict(WRAP("P", "L", "G", "R", [(0, .08), (.78, .10), (.92, 1)]), free=[(0, 1), (.78, 1), (.88, 0)]), dict(WRAP("G", "R", "P", "L", [(0, .95), (.34, .90), (.58, .15), (.78, .10), (.94, 1)]), free=[(0, 1), (.78, 1), (.90, 0)])],
       eyes=dict(G=[(0, "P"), (.20, add(r4_W, r4_O)), (1.0, "P")], P=[(0, (1.50, .30, 1.1))]), wind=(-.50, .42), strut=[(0, 14)], strutgone=-9, focus=r4_W, fstop=5., fx=[DRIFT]),
    sh(beat(92), "lock", "canyon", travel([(0, add(r4_LW, (-.60, -.28, .09)), add(r4_LW, (.03, -.03, .06)), 35), (.20, add(r4_LW, (-.62, -.29, .09)), add(r4_LW, (.03, -.03, .06)), 35), (1, *near(r4_SEE))], "first only two hands that hold, then his face: the first picture again, but this grip does not open", hand=0),
       dict(G=[(0, "r4_lockA", *LG, GA), (.40, "r4_lockB", *LG, GA, .50), (1.15, "r4_lockC", *LG, GA, .45)], P=[(0, "r4_hold", 1.84, -.20, 137), (.35, "r4_hold2", 1.84, -.20, 137, .55), (1.05, "r4_hold", 1.84, -.20, 137, .5)]),
       z=dict(G=[(0, r4_LZ)]), cling=grip("P", r4_L), fingers=LOCK("P", [(0, .95), (.35, .95), (.60, 1)], [(0, .95), (.45, .95), (.70, 1)]), eyes=dict(P=[(0, (LG[0], LG[1], .55))]), strut=[(0, 14)], strutgone=-9, focus="G", fstop=4., fx=[DRIFT]),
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
    motion.BUSY |= set(BUSY_1_)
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
    motion.BUSY |= set(BUSY_14_)
_poses_15 = poses
def poses():
    _poses_15()
    motion.relax(POSES_15_); PO.update(POSES_15_)
_poses_16 = poses
def poses():
    _poses_16()
    motion.relax(POSES_16_); PO.update(POSES_16_)
    motion.BUSY |= set(BUSY_16_)
_poses_17 = poses
def poses():
    _poses_17()
    motion.relax(POSES_17_); PO.update(POSES_17_)
_poses_18 = poses
def poses():
    _poses_18()
    motion.relax(POSES_18_); PO.update(POSES_18_)
_poses_19 = poses
def poses():
    _poses_19()
    motion.relax(POSES_19_); PO.update(POSES_19_)
_poses_20 = poses
def poses():
    _poses_20()
    motion.relax(POSES_20_); PO.update(POSES_20_)
_poses_21 = poses
def poses():
    _poses_21()
    motion.relax(POSES_21_); PO.update(POSES_21_)
