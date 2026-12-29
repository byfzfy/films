from storykit import P, PO, sym
from cinema import *
"""Shot list of "He Counted Your Falls. He Missed This." (19.80 s, one bar = 1.80 s, one beat = .45 s, drop 12.60 = bar(7)). Plan: src/films/auto1228/PLAN.md.
People: Y you (orange scarf), M the friend (Motivation). The slope: world.py. All poses on the ice are written in WORLD metres with W(), so a boot really stands on its ledge.
Everything above the scene list is shared: do not change a pose or a helper here, add your own with the prefix of your scene."""
import math
from cinema import hold, push, pull, travel, track, orbit, crane
from storykit import PO
from stick_beats import *
from stick_beats import _lines
import stick_acts as A
P, Q, sym, two = A.P, A.Q, A.sym, A.two
FINISH = "toon"
CAST = dict(Y=dict(trait="You", name="YOU", col="#4a9bf0"), M=dict(trait="Motivation", name="YOUR FRIEND"))
VOICE, EVENTS, SIZE = {}, [], {}
LENGTH = bar(11)
WANT = dict(s1=.10, s2=3.90, s3=9.70, s4=16.40); HEAD = WANT["s1"]; GAP = {}; _e = None   # set by hand: the silence after the drop belongs to the story
for _i, _d, _w in _lines(): GAP.update({_i: round(WANT[_i] - _e, 4)} if _e is not None else {}); _e = WANT[_i] + _d

# ------------------------------------------------------------------ the slope in numbers (the same as in world.py)
RISE, DEEP, TOP = .55, .42, 3.30
G = lambda x: max(0., min(TOP + .11, x))
def foot(n, side=1): return (RISE * n + .13, .10 * side, RISE * n + .03) if n < 6 else (TOP + .16, .10 * side, TOP + .11)   # the boot on ledge n; 6 = the plateau
def on(s, h, y=0.): return (s, y, h)   # s metres up the ice from the root, h metres off the ice. engine.py lays everybody whose hip is lower than .32 along the slope, so these poses are written as on flat ground
def W(rx, hip, feet, hands, **k):
    """a pose whose hip, feet and hands are given in the world, for somebody whose root stands at x = rx"""
    r = lambda q: (q[0] - rx, q[1], q[2] - G(rx)); return P(hip=r(hip), feet=[r(q) for q in feet], hands=[r(q) for q in hands], **k)
# ------------------------------------------------------------------ poses
def slide(a, b, c, d, **k): return P(hip=on(0, .15), lean=1.45, feet=two(on(-.80, .05, .13), on(-.74, .05, -.15)), toe=(1.3, 1.3), hands=two(on(a, .05, b), on(c, .05, d)), **k)
MINE = dict(
    sl_a=slide(1.02, .22, .92, -.30, nod=-.45), sl_b=slide(.90, .34, 1.04, -.20, nod=-.30, yaw=.3), sl_c=slide(1.00, .26, .84, -.40, nod=.05, yaw=-.3),
    cl_a=P(hip=on(0, .27), lean=1.36, feet=two(on(-.74, .05, .13), on(-.29, .05, -.17)), toe=(1.2, .9), hands=two(on(1.06, .05, .19), on(.61, .05, -.23)), nod=-.50, tw=.10, side=.03),
    cl_b=P(hip=on(0, .27), lean=1.36, feet=two(on(-.29, .05, .17), on(-.74, .05, -.13)), toe=(.9, 1.2), hands=two(on(.61, .05, .23), on(1.06, .05, -.19)), nod=-.50, tw=-.10, side=-.03),
    reach=P(hip=on(.06, .27), lean=1.34, feet=two(on(-.70, .05, .13), on(-.33, .05, -.16)), toe=(1.2, 1.), hands=two(on(.60, .05, .23), on(1.14, .10, -.12)), nod=-.55, tw=-.15),
    gone=P(hip=on(-.04, .18), lean=1.42, feet=two(on(-.82, .06, .14), on(-.62, .30, -.20)), toe=(1.3, 1.5), hands=two(on(.86, .05, .24), on(1.0, .05, -.16)), nod=.0),
    snowin=P(hip=(0, 0, .15), lean=1.42, feet=sym(-.80, .13, .05), toe=(1.4, 1.4), hands=two((.66, .30, .10), (.74, -.26, .10)), nod=.10, yaw=.2),
    lift=P(hip=(0, 0, .15), lean=1.22, curl=-.5, feet=sym(-.80, .13, .04), toe=(1.4, 1.4), hands=two((.46, .28, .06), (.52, -.28, .06)), nod=-.55, el=[(-.5, .8, .1)] * 2),
    touch=P(hip=(-.06, 0, .46), lean=.42, feet=two((-.44, .12, .03), (-.50, -.12, .03)), toe=(1.2, 1.2), hands=two((.16, .20, .52), (.50, -.10, .62)), nod=-.30),
    see=P(hip=(-.02, 0, .90), lean=.04, hands=two((.10, .20, .82), (.20, -.20, .92)), nod=-.40, feet=two((.06, .11, 0), (-.10, -.11, 0))),
    laugh1=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.36, .13, .70), (.62, -.10, 1.18)), lean=-.20, nod=-.25, curl=-.2), laugh2=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.32, .13, .70), (.58, -.12, 1.12)), lean=.22, nod=.25, curl=.8),
    slap1=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.30, .13, .70), (.24, -.24, 1.24)), lean=-.10, nod=-.20), slap2=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.30, .13, .70), (.42, -.12, .70)), lean=.34, nod=.30, curl=.8),
    comfy=P(hip=(.04, 0, .56), feet=two((.62, .10, .02), (.56, -.06, .06)), hands=sym(-.22, .24, .56), lean=-.34, nod=.22, curl=.4), sitwatch=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.30, .12, .70), (.24, -.02, 1.24)), lean=.30, nod=-.30))
def up(k, f, low):
    """going up the ledges: low = one boot on ledge k, the other already on k + 1. Not low = the weight is on k + 1, the other boot comes. f = +1: the left boot is the one in front"""
    a, b = foot(k, -f) if k else (-.08, -.10 * f, 0), foot(k + 1, f); rx = (a if low else b)[0] - .06
    if low: hip = (a[0] + .10, 0, a[2] + .78); F = (a, b); q = dict(lean=.34, nod=-.30, toe=(0, 0))
    else: hip = (b[0] + .02, 0, b[2] + .80); F = ((b[0] - .26, a[1], b[2] + .06), b); q = dict(lean=.20, nod=-.25, toe=(.9, 0) if f < 0 else (0, .9))
    s = Matrix_(hip, q["lean"]); H = [(s[0] + .26, .22, s[2] - .34), (s[0] - .10, -.24, s[2] - .52)] if f < 0 else [(s[0] - .10, .24, s[2] - .52), (s[0] + .26, -.22, s[2] - .34)]
    F = [F[1], F[0]] if f > 0 else [F[0], F[1]]; return rx, W(rx, hip, F, H, **q)
def Matrix_(h, le): return (h[0] + .5 * math.sin(le), 0, h[2] + .5 * math.cos(le))   # the shoulders
UP = {}
for _k in range(6):
    _f = 1 if _k % 2 else -1
    for _l in (True, False): UP[_k, _l] = up(_k, _f, _l); MINE[f"up{_k}{'a' if _l else 'b'}"] = UP[_k, _l][1]
PO_ = MINE; A.POSES.update(MINE); A.FREE |= {n for n in MINE if n[:2] in ("cl", "up")} | {"reach", "gone", "touch", "lift"}; A.AIRY |= {"sl_a", "sl_b", "sl_c", "snowin"}; A.LOW |= {"snowin", "lift", "touch"}
def poses(): PO.update(MINE)
A.CLIPS.update(laughing=A.swing_(MINE["laugh1"], MINE["laugh2"], .62), slapping=("loop", .9, [(0, MINE["slap1"], "s"), (.30, MINE["slap2"], "i"), (.45, MINE["slap2"], "l"), (.9, MINE["slap1"], "s")]))
def climb(t, x, n, dt=.42, first="a"):
    """n pulls up the smooth ice, one every dt seconds; hand and boot that hold stay where they are"""
    o, c = [], first
    for i in range(n): c = "b" if c == "a" else "a"; o.append((round(t + i * dt, 3), f"cl_{c}", round(x + (i + 1) * .318, 3), 0, 0, dt * .92))
    return o
def stairs(t, dt=.45, k0=0, k1=6):
    """one ledge every dt seconds"""
    o = []
    for k in range(k0, k1):
        o.append((round(t + (k - k0) * dt + dt * .06, 3), f"up{k}b", UP[k, False][0], 0, 0, dt * .50))
        if k + 1 < k1: o.append((round(t + (k - k0) * dt + dt * .58, 3), f"up{k + 1}a", UP[k + 1, True][0], 0, 0, dt * .42))
    return o
CH4, CH5 = (.30, -2.05, .02, 35), (.55, -2.10, .02, 70)   # where the broken pieces lie, in front of the slope
LX = -.95   # where he lies after every fall
SEAT = (-1.75, .72, 0); MX, MY = -1.72, .72   # his crate and he
CR = dict(seat=[(0, (SEAT[0], SEAT[1], 0, 12))]); SZ = dict(seat=.60); SZ5 = dict(SZ, chunk=.5)
def ledge(n): return (RISE * n, 0, 0)          # place of the chunk that fills ledge n (heights count from the ice)
AIR = dict(k="snow", n=150, at=(0, 3.0, 0), box=(9, 3.6, 8)); AIRS = dict(k="snow", n=120, at=(4.4, 3.0, 0), box=(5.6, 3.6, 8))   # behind the people, so that no flake hangs in front of the lens
ICE = "#cfe6ff"

# ------------------------------------------------------------------ scenes
# ---- b2
def b2_up(k, f, low):
    """like up() of the plan, but the hip is higher and further forward, so the knee of the raised leg comes up in front"""
    a, b = foot(k, -f) if k else (-.08, -.10 * f, 0), foot(k + 1, f); rx = (a if low else b)[0] - .06
    if low: hip = (a[0] + .17, 0, a[2] + .87); F = (a, b); q = dict(lean=.30, nod=-.25, toe=(.35, 0) if f < 0 else (0, .35))
    else: hip = (b[0] + .02, 0, b[2] + .86); F = ((b[0] - .20, a[1], b[2] + .10), b); q = dict(lean=.14, nod=-.20, toe=(0, .9) if f > 0 else (.9, 0))
    s = Matrix_(hip, q["lean"]); H = [(s[0] + .28, .22, s[2] - .30), (s[0] - .12, -.24, s[2] - .50)] if f < 0 else [(s[0] - .12, .24, s[2] - .50), (s[0] + .28, -.22, s[2] - .30)]
    if f > 0: F = (F[1], F[0]); q["toe"] = q["toe"][::-1] if not low else q["toe"]
    F = [(x, y, z - max(-.4, min(.4, G(x) - G(rx)))) for x, y, z in F]   # the engine lifts every foot by the height of the ice below it
    return rx, W(rx, hip, F, H, **q)
b2_U = {(k, l): b2_up(k, 1 if k % 2 else -1, l) for k in range(6) for l in (True, False)}
b2_known = A.POSES.update({f"b2_{k}{'a' if l else 'b'}": v[1] for (k, l), v in b2_U.items()})
b2_free = A.FREE.update({f"b2_{k}{c}" for k in range(6) for c in "ab"})
def b2_stairs(t, dt=.45):
    o = []
    for k in range(6):
        o.append((round(t + k * dt + dt * .04, 3), f"b2_{k}b", b2_U[k, False][0], 0, 0, dt * .50))
        if k < 5: o.append((round(t + k * dt + dt * .56, 3), f"b2_{k + 1}a", b2_U[k + 1, True][0], 0, 0, dt * .42))
    return o
b2_hand = A.POSES.update(b2_hand=P(hip=(-.02, 0, .88), lean=.20, hands=two((.10, .20, .80), (.52, -.10, .62)), nod=-.10, feet=two((.06, .11, 0), (-.12, -.11, 0))))
# ---- r1a
r1a_Y = -.86
r1a_flop = A.POSES.update(r1a_flop=P(hip=(0, 0, .11), lean=1.50, curl=-.1, feet=two((-.80, .16, .03), (-.78, -.20, .03)), toe=(1.4, 1.4), hands=two((.60, .40, .05), (.70, -.30, .05)), nod=.18, yaw=.25))
r1a_thumpa = A.POSES.update(r1a_thumpa=P(hip=(0, 0, .12), lean=1.42, curl=-.3, feet=two((-.80, .15, .03), (-.76, -.18, .03)), toe=(1.4, 1.4), hands=two((.58, .34, .05), (.52, -.32, .48)), nod=-.05, tw=-.12))
r1a_thumpb = A.POSES.update(r1a_thumpb=P(hip=(0, 0, .11), lean=1.48, curl=-.1, feet=two((-.80, .15, .03), (-.76, -.18, .03)), toe=(1.4, 1.4), hands=two((.60, .34, .05), (.66, -.30, .04)), nod=.22, tw=.05))
r1a_look = A.POSES.update(r1a_look=P(hip=(0, 0, .12), lean=1.38, curl=-.4, feet=two((-.80, .15, .03), (-.76, -.18, .03)), toe=(1.4, 1.4), hands=two((.50, .32, .05), (.56, -.28, .05)), nod=-.25, yaw=.9))
r1a_tug = A.POSES.update(r1a_tug=P(hip=on(-.02, .22), lean=1.38, feet=two(on(-.74, .05, .14), on(-.40, .05, -.18)), toe=(1.2, 1.), hands=two(on(.54, .05, .24), on(1.18, .05, -.10)), nod=-.40, tw=-.18))
r1a_low = A.LOW.update({"r1a_flop", "r1a_thumpa", "r1a_thumpb", "r1a_look"})
r1a_free = A.FREE.update({"r1a_tug"})
def r1a_climb(t, x, n, dt): return [(k[0], k[1], k[2], r1a_Y, *k[4:]) for k in climb(t, x, n, dt)]
# ---- r1b
r1b_fours = A.POSES.update(r1b_fours=P(hip=(-.12, 0, .40), lean=1.12, curl=.2, feet=two((-.66, .14, .04), (-.62, -.14, .04)), toe=(1.3, 1.3), hands=two((.31, .28, .05), (.36, -.28, .05)), nod=-.35))
r1b_half = A.POSES.update(r1b_half=P(hip=(-.02, 0, .50), lean=.40, feet=two((.34, .10, 0), (-.46, -.12, .03)), toe=(0, 1.2), hands=two((.30, .16, .56), (.52, -.12, .64)), nod=-.30))
r1b_rise = A.POSES.update(r1b_rise=P(hip=(.10, 0, .84), lean=.34, feet=two((.20, .10, 0), (-.16, -.12, .10)), toe=(0, .8), hands=two((.28, .20, .84), (.10, -.24, .74)), nod=-.35))
r1b_low = A.LOW.update({"r1b_fours", "r1b_half"})
def r1b_up(k, f, w):
    """one ledge up. w: "a" = the boot in front stands on ledge k + 1, "b" = the weight is on it, "m" = the other boot goes over the edge of the next ledge, not through it"""
    a, c = foot(k, -f) if k else (-.08, -.10 * f, 0), foot(k + 1, f); rx = (a if w == "a" else c)[0] - .06
    if w == "a": hip, F, q = (a[0] + .17, 0, a[2] + .87), (a, c), dict(lean=.30, nod=-.25)
    elif w == "b": hip, F, q = (c[0] + .02, 0, c[2] + .86), ((c[0] - .32, a[1], c[2] + .14), c), dict(lean=.16, nod=-.20)
    else: hip, F, q = (c[0] + .05, 0, c[2] + .88), ((c[0] + .16, a[1], c[2] + .66), c), dict(lean=.12, nod=-.22)
    s = Matrix_(hip, q["lean"]); lead = [(s[0] + .28, .22, s[2] - .30), (s[0] - .12, -.24, s[2] - .50)]; H = lead if (f < 0) == (w != "m") else [(x, -y, z) for x, y, z in lead[::-1]]
    t = (.35, 0) if w == "a" else (.7, 0) if w == "b" else (.1, 0); F, t = (F, t) if f < 0 else (F[::-1], t[::-1])
    F = [(x, y, z - max(-.4, min(.4, G(x) - G(rx)))) for x, y, z in F]; return rx, W(rx, hip, F, H, toe=t, **q)
r1b_U = {(k, w): r1b_up(k, 1 if k % 2 else -1, w) for k in range(6) for w in "abm"}
r1b_known = A.POSES.update({f"r1b_{k}{w}": v[1] for (k, w), v in r1b_U.items()})
r1b_free = A.FREE.update({f"r1b_{k}{w}" for k in range(6) for w in "abm"})
def r1b_stairs(t, dt=.45):
    o = []
    for k in range(6):
        o.append((round(t + k * dt + dt * .02, 3), f"r1b_{k}b", r1b_U[k, "b"][0], 0, 0, dt * .42))
        if k < 5: o += [(round(t + k * dt + dt * .46, 3), f"r1b_{k}m", r1b_U[k, "m"][0], 0, 0, dt * .24), (round(t + k * dt + dt * .72, 3), f"r1b_{k + 1}a", r1b_U[k + 1, "a"][0], 0, 0, dt * .26)]
    return o
# ---- r2a
r2a_X = LX - .14
r2a_poses = A.POSES.update(
    r2a_sa=P(hip=on(0, .20), lean=.92, yaw=.5, tw=.25, feet=two(on(-.74, .30, .22), on(-.52, .06, -.20)), toe=(.4, 1.1), hands=two(on(.86, .12, .42), on(.30, .34, -.46)), nod=-.35),
    r2a_sb=P(hip=on(0, .30), lean=1.12, yaw=-.6, tw=-.35, feet=two(on(-.46, .42, .24), on(-.82, .10, -.14)), toe=(.2, 1.2), hands=two(on(.34, .46, .40), on(.92, .16, -.30)), nod=.05),
    r2a_sc=P(hip=on(0, .22), lean=.80, yaw=.4, tw=.30, feet=two(on(-.80, .08, .16), on(-.50, .36, -.24)), toe=(1.2, .2), hands=two(on(.98, .20, .22), on(.52, .52, -.42)), nod=-.25),
    r2a_prop=P(hip=(0, 0, .20), lean=.62, curl=-.2, feet=two((-.72, .20, .10), (-.62, -.24, .03)), toe=(1.3, 1.2), hands=two((.34, .34, .30), (.30, -.36, .38)), nod=.25, tw=.2))
r2a_free = A.FREE.update({"r2a_sa", "r2a_sb", "r2a_sc", "r2a_prop"})
r2a_airy = A.AIRY.update({"r2a_sa", "r2a_sb", "r2a_sc", "r2a_prop"})
r2a_low = A.LOW.update({"r2a_prop"})
r2a_down = [(.0, "r1a_flop", r2a_X, 0, 0, .12), (.32, "r1a_thumpa", r2a_X, 0, 0, .28), (.70, "r1a_thumpb", r2a_X, 0, 0, .10)]
# ---- r2b
def r2b_up(k, f, w):
    """one ledge up, with weight: "a" the boot is set on the next ledge while the body is still low and behind it, "b" the bent leg takes the weight, "m" it has pushed the body up and the other boot is lifted high over the next edge"""
    a, c = foot(k, -f) if k else (-.08, -.10 * f, 0), foot(k + 1, f); rx = (a if w == "a" else c)[0] - .06
    if w == "a": hip, F, q = (a[0] + .20, 0, a[2] + .82), (a, c), dict(lean=.40, nod=-.30, tw=.18 * f)
    elif w == "b": hip, F, q = (c[0] - .02, 0, c[2] + .72), ((c[0] - .34, a[1], c[2] + .10), c), dict(lean=.42, nod=-.28, tw=.05 * f)
    else: hip, F, q = (c[0] + .02, 0, c[2] + .93), ((c[0] + .20, a[1] * 1.5, c[2] + .60), c), dict(lean=.14, nod=-.18, tw=-.18 * f)
    s = Matrix_(hip, q["lean"]); lead = [(s[0] + .30, .22, s[2] - .24), (s[0] - .20, -.24, s[2] - .46)]; H = lead if (f < 0) == (w != "m") else [(x, -y, z) for x, y, z in lead[::-1]]
    t = (.45, 0) if w == "a" else (.8, 0) if w == "b" else (.1, 0); F, t = (F, t) if f < 0 else (F[::-1], t[::-1])
    F = [(x, y, z - max(-.4, min(.4, G(x) - G(rx)))) for x, y, z in F]; return rx, W(rx, hip, F, H, toe=t, **q)
r2b_U = {(k, w): r2b_up(k, 1 if k % 2 else -1, w) for k in range(6) for w in "abm"}
r2b_known = A.POSES.update({f"r2b_{k}{w}": v[1] for (k, w), v in r2b_U.items()})
r2b_free = A.FREE.update({f"r2b_{k}{w}" for k in range(6) for w in "abm"})
def r2b_stairs(t, dt=.45):
    o = []
    for k in range(6):
        o.append((round(t + k * dt, 3), f"r2b_{k}b", r2b_U[k, "b"][0], 0, 0, dt * .44))
        if k < 5: o += [(round(t + k * dt + dt * .45, 3), f"r2b_{k}m", r2b_U[k, "m"][0], 0, 0, dt * .25), (round(t + k * dt + dt * .70, 3), f"r2b_{k + 1}a", r2b_U[k + 1, "a"][0], 0, 0, dt * .28)]
    return o
r2b_half = A.POSES.update(r2b_half=P(hip=(-.02, 0, .52), lean=.52, feet=two((.30, .10, 0), (-.46, -.12, .03)), toe=(0, 1.2), hands=two((.28, .16, .52), (.66, -.10, .82)), nod=-.40))
r2b_low = A.LOW.update({"r2b_half"})
r2b_C = (-.35, .95, .02, 70)
# ---- r4: after the independent review
r4_poses = A.POSES.update(
    r4_up=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.30, .20, .72), (.30, -.42, 1.30)), lean=-.14, nod=-.22, curl=-.2),   # the hand goes up beside the body, never across the head
    r4_hit=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.32, .16, .70), (.36, -.13, .72)), lean=.40, nod=.32, curl=.9),      # and lands on his own knee
    r4_point=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.30, .16, .70), (.66, -.34, .84)), lean=.16, nod=.12, curl=.2),     # he points down at you
    r4_wave=P(hip=(0, 0, .93), lean=-.02, nod=.20, side=.04, feet=two((.08, .14, 0), (-.06, -.13, 0)), hands=two((.16, .40, 1.66), (.00, -.24, .80))),   # stands upright and waves the one below up, the arm beside the head
    r4_wave2=P(hip=(0, 0, .92), lean=.10, nod=.26, side=-.03, feet=two((.08, .14, 0), (-.06, -.13, 0)), hands=two((.26, .62, 1.36), (.02, -.25, .82))),
    r4_see=P(hip=(0, 0, .93), lean=-.16, nod=-.50, feet=two((.10, .13, 0), (-.10, -.14, 0)), hands=two((.16, .52, 1.12), (.12, -.54, 1.10))),   # he sees the staircase: up straight, chest open, both arms fall open
    r4_watch=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.32, .15, .71), (.35, -.14, .71)), lean=.30, nod=-.34),   # leans forward, both hands on his knees, no hand at the face
    r4_la=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.22, .16, .92), (.24, -.18, .88)), lean=-.24, nod=-.30, curl=-.2),    # laughs with both hands on the belly
    r4_lb=P(hip=(0, 0, .56), feet=A.SEAT, hands=two((.26, .16, .86), (.28, -.18, .82)), lean=.24, nod=.28, curl=.9))
r4_slap = A.CLIPS.update(r4_slap=("once", 1.0, [(0, MINE["comfy"], "s"), (.30, A.POSES["r4_up"], "i"), (.44, A.POSES["r4_hit"], "o"), (.62, A.POSES["r4_hit"], "s"), (1.0, A.POSES["r4_point"], "l")]), r4_reach=A.swing_(A.POSES["r4_wave"], A.POSES["r4_wave2"], .9), r4_laugh=A.swing_(A.POSES["r4_la"], A.POSES["r4_lb"], .62))
def r4_step(k, w):
    """the friend's first step up, seen from the side: the arm next to us goes forward and bent, so the lifted knee stands free"""
    rx, q = r2b_U[k, w]; h = q["hip"]; s = (h[0] + .5 * math.sin(q["lean"]), h[2] + .5 * math.cos(q["lean"])); return rx, Q(q, hands=[(s[0] - .16, .26, s[1] - .46), (s[0] + .36, -.34, s[1] - .16)], tw=0)
r4_M = {w: r4_step(0, w) for w in "abm"}
r4_Y = {w: r4_step(0, w) for w in "ab"}   # his own first step: the near hand goes to the ice in front of him, so the lifted leg is free
r4_kn2 = A.POSES.update({f"r4_y{w}": v[1] for w, v in r4_Y.items()}); r4_fr2 = A.FREE.update({"r4_ya", "r4_yb"})
r4_Z = {"r2b_1m": r4_step(1, "m"), "r2b_2a": r4_step(2, "a")}; r4_kn3 = A.POSES.update({f"r4{n[3:]}": v[1] for n, v in r4_Z.items()}); r4_fr3 = A.FREE.update({f"r4{n[3:]}" for n in r4_Z})   # the same for the next lift of the near leg (14.2 s)
def r4_climb(): return [(x[0], f"r4{x[1][3:]}", *x[2:]) if x[1] in r4_Z else x for x in r2b_stairs(beat(2) - beat(0))[1:]]
r4_known = A.POSES.update({f"r4_{w}": v[1] for w, v in r4_M.items()}); r4_free = A.FREE.update({f"r4_{w}" for w in "abm"})
SHOTS = [
    dict(at=0., key="fall", set="ice4", look="iceblue", cam=travel([(0, (1.05, -4.2, 2.05), (1.42, -.6, 1.62), 37), (.12, (-.75, -4.5, 1.70), (.25, -.3, .95), 35), (.22, (-2.45, -4.6, 1.42), (-.80, .25, .86), 34), (1, (-2.35, -4.25, 1.30), (-.84, .25, .80), 34)], "close beside you down the ice, then it stops hard where your friend sits and comes a little nearer to him"),
         act=dict(Y=[(-.40, "r2a_sa", 2.55, r1a_Y, 0), (-.40, "r2a_sb", 1.95, r1a_Y, 0, .30), (-.10, "r2a_sa", 1.42, -.80, 0, .25), (.15, "r2a_sc", .86, -.72, 0, .25), (.40, "r2a_sb", .20, -.40, 0, .28), (.68, "r2a_prop", r2a_X, 0, 0, .16), *[(round(.86 + k[0], 3), *k[1:]) for k in r2a_down], (2.00, "r1a_look", r2a_X, 0, 0, .50), (2.85, "lift", r2a_X, 0, 0, .60)],
                  M=[(-.5, "r4_watch", MX, MY, 0), (.96, "r4_laugh", MX, MY, 0), (2.20, "comfy", MX, MY, 0, .45)]),
         hold=dict(CR, chunk=[(0, (1.30, -.95, .40)), (.02, CH4, .92, .35, 1.4)]), size=dict(SZ, chunk=.5), hit=[.90], hitk=.8, eyes=dict(M=[(0, "Y")]),
         fx=[AIR, dict(k="shards", t=.06, at=(2.2, 0, 2.3), n=9, k_=.6, col=ICE, v=(-1.6, -.5, 1.6)), dict(k="dust", t=.88, at=(-.1, 0, .05), n=12, col="#ffffff")]),
    dict(at=bar(2), key="climb", set="ice4", look="iceblue", cam=track("Y", "low beside the ice we feel how steep it is, and the lamp comes nearer", off=(-.75, -4.7, -.75), h=.95, lens=34, lag=.3),
         act=dict(Y=[(-.42, "cl_a", 1.05, r1a_Y, 0), *r1a_climb(-.10, 1.05, 4, .45)], M=[(-.5, "comfy", MX, MY, 0)]), hold=dict(CR), size=SZ, eyes=dict(Y=[(0, (3.6, .6, 4.7))]), fx=[AIR]),
    dict(at=bar(3), key="slip", set="ice5", look="iceblue", cam=travel([(0, (.95, -4.5, 3.35), (2.72, -.40, 3.00), 40), (.25, (1.15, -4.2, 3.30), (2.76, -.40, 2.98), 42), (.36, (.55, -4.3, 1.95), (.95, -.4, 1.30), 37), (.50, (-2.15, -3.7, .95), (-1.02, .20, .66), 34), (1, (-2.30, -3.1, .80), (-.98, .25, .68), 35)], "near your boot when it goes, then all the way down with you"),
         act=dict(Y=[(-.4, "cl_a", 2.33, r1a_Y, 0), (-.05, "reach", 2.42, r1a_Y, 0, .36), (.42, "r1a_tug", 2.47, r1a_Y, 0, .34), (.86, "gone", 2.30, r1a_Y, 0, .14), (1.00, "r2a_sa", 1.62, -.84, 0, .20), (1.20, "r2a_sc", .92, -.74, 0, .18), (1.38, "r2a_sb", .06, -.36, 0, .17), (1.55, "r2a_prop", r2a_X, 0, 0, .19), *[(round(1.75 + k[0], 3), *k[1:]) for k in r2a_down], (3.00, "snowin", LX, 0, 0, .55)],
                  M=[(-.5, "comfy", MX, MY, 0), (.30, "r4_watch", MX, MY, 0, .3), (1.10, "comfy", MX, MY, 0, .3), (2.10, "r4_slap", MX, MY, 0)]),
         hold=dict(CR, chunk=[(0, ledge(5)), (.86, (2.25, 0, .52), .16, .12), (1.02, (.35, .10, .42), .62, .15), (1.64, (-.35, .95, .02, 70), .30, .12, 1)]), size=dict(SZ, chunk=[(.86, 1.), (1.10, .62), (1.60, .5)]), hit=[.90, 1.80], hitk=.8, blur=1, eyes=dict(M=[(0, "Y")], Y=[(0, (3.6, .6, 4.7))]),
         fx=[AIR, dict(k="shards", t=.90, at=(2.75, 0, 2.85), n=12, col=ICE, v=(-1.6, -.6, 1.4)), dict(k="dust", t=1.78, at=(-.1, 0, .05), n=14, col="#ffffff")]),
    dict(at=bar(5), key="look", set="ice5", look="iceblue", cam=travel([(0, (.35, -3.05, .66), (-.72, .20, .72), 40), (.26, (.35, -3.05, .66), (-.72, .20, .72), 40), (.62, (-.75, -3.0, .92), (-.02, .05, .62), 40), (1, (-.70, -2.8, .92), (.06, .05, .64), 42)], "he laughs behind you, then only you and the edge are left"),
         act=dict(Y=[(-.5, "snowin", LX, 0, 0), (.85, "lift", LX, 0, 0, .50), (1.50, "r1b_fours", -.80, 0, 0, .50), (2.12, "r1b_half", -.50, 0, 0, .55), (2.95, "r2b_half", -.50, 0, 0, .60)], M=[(-.5, "r4_point", MX, MY, 0), (.55, "comfy", MX, MY, 0, .5)]),
         hold=dict(CR, chunk=[(0, r2b_C)]), size=SZ5, eyes=dict(Y=[(1.0, (.60, 0, .60))]), fx=[AIR]),
    dict(at=bestdrop(), key="steps", set="ice5", look="iceblue", cam=travel([(0, (-3.6, -2.5, 2.2), (.95, 0, 1.75), 33), (.20, (-4.1, -1.7, 3.1), (1.35, 0, 2.0), 33), (.55, (-1.3, -3.9, 3.9), (1.75, 0, 2.55), 33), (1, (.55, -4.3, 4.75), (2.95, .1, 3.75), 34)], "only from the front the broken pieces are a staircase, then we climb beside you"),
         act=dict(Y=[(-.5, "r2b_half", -.50, 0, 0), (.0, "r4_see", -.42, 0, 0, .30), (.50, "r4_ya", r4_Y["a"][0], 0, 0, .37), (round(beat(2) - beat(0), 3), "r4_yb", r4_Y["b"][0], 0, 0, .20), *r4_climb(), (3.40, "stand", TOP + .17, 0, 0, .19)], M=[(-.5, "comfy", MX, MY, 0), (1.60, "see", -.34, 0, 0, 1.75)]),
         hold=dict(CR, chunk=[(0, r2b_C)]), size=SZ5, eyes=dict(Y=[(0, (2.6, 0, 3.0)), (1.6, (3.6, .6, 4.7))], M=[(0, "Y")]), fx=[AIRS]),
    dict(at=bar(9), key="top", set="ice5", look="iceblue", cam=travel([(0, (-2.75, -2.15, 1.25), (-.10, .05, 1.35), 32), (.30, (-2.85, -2.15, 1.25), (-.05, .05, 1.45), 32), (.52, (-3.05, -3.45, 1.25), (1.00, .10, 2.50), 29), (1, (-2.95, -3.45, 1.30), (1.05, .10, 2.55), 30)], "first the one who counted, then the whole way you made and both of you in one picture"),
         act=dict(Y=[(-.5, "stand", TOP + .17, 0, 0), (-.05, "nodquiet", TOP + .20, 0, 180, .55), (1.35, "r4_reach", TOP + .16, 0, 180, .5)], M=[(-.5, "see", -.34, 0, 0), (.25, "lookup", -.34, 0, 0, .5), (1.20, "see", -.34, 0, 0, .4), (2.05, "r4_a", r4_M["a"][0], 0, 0, .42), (2.72, "r4_b", r4_M["b"][0], 0, 0, .34), (3.10, "r4_m", r4_M["m"][0], 0, 0, .46)]),
         hold=dict(CR, chunk=[(0, r2b_C)]), size=SZ5, hit=[2.47], hitk=.6, blur=1, eyes=dict(Y=[(0, "M")], M=[(0, "Y")]), fx=[AIR]),
]
HUD = [dict(k="count", label="FALLS", keys=[(0, 4), (("slip", 1.80), 5)], t0=0, t1=("steps", 0)), dict(k="count", label="STEPS", keys=[(("steps", 0), ""), (("steps", .10), 5)], t0=("steps", 0), t1=LENGTH)]
import stick_body; stick_body.on(globals())
