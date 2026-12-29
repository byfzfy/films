import math, motion
import math
import motion
from storykit import P, PO, sym
"""What If Your Body Adapted to Everything That Hurt You?   Read src/films/everything2/PLAN.md and storyboard.json first; places, things, effects and extra fields: top of world.py.
RULES FOR ANIMATORS: times (at), keys, order, CAST, and the poses and helpers that stand here, stay. Inside a scene everything may become better: acting, camera, effects. Seconds inside a scene count from its own start.
He looks to the RIGHT, his RIGHT hand (the scar hand) is on the camera side. Deep water, current and Juno are to the right. First and last picture of a scene are fixed by "in" and "out" of the storyboard.
In the hole of the lake: z = -.85 (constant INW), then the ice is at height .85 of the pose and the hands on the edge at .92. Under water everybody uses the poses u_... : they move evenly and the body lies; z= is the height."""
import json, math, os
from cinema import *
from storykit import PO
from mathutils import Matrix, Vector
import stick_acts as A, stick_motion as SMO
PI = math.pi; TR = Matrix.Translation; RX = lambda a: Matrix.Rotation(a, 4, "X"); RY = lambda a: Matrix.Rotation(a, 4, "Y"); RZ = lambda a: Matrix.Rotation(a, 4, "Z")
sym, two, P, Q = A.sym, A.two, A.P, A.Q
FINISH = "round"
CAST = dict(Y=dict(trait="You", name="YOU", col="#ffbf47", mark="scarf", markc="#f2551d", face=False), YK=dict(trait="You", name="YOU", col="#ffbf47", mark="scarf", markc="#f2551d", face=False, head=1.22, size=.66),
            J=dict(trait="Crowd", name="JUNO", col="#2fbfa0", face=False, size=.95), JK=dict(trait="Crowd", name="JUNO", col="#2fbfa0", face=False, head=1.22, size=.63), G=dict(trait="Crowd", name="GRANDPA", col="#6f86b8", face=False, size=.97),
            A=dict(trait="Crowd", name="A", col="#a3a5ab", face=False), B=dict(trait="Crowd", name="B", col="#8a8a5e", face=False, size=.96), C=dict(trait="Crowd", name="C", col="#7f9a86", face=False, size=.93), D=dict(trait="Crowd", name="D", col="#a889a0", face=False, size=.9))
# ------------------------------------------------------------------ time. sec(t): second t of the plan -> second of the film; it moves with the real voice. word("s3", "And", off, n): the moment the word begins (n=1: the second time it is said)
WANT = dict(s1=.3, s2=7, s3=15, s4=20.5, s5=27, s6=32.5, s7=37, s8=43.5, s9=50.5, s10=57.5, s11=66, s12=72, s13=79.5, s14=83, s15=92, s16=97.5, s17=104, s18=109, s19=116, s20=121, s21=128, s22=135.5, s23=142, s24=149.5, s25=157, s26=165, s27=171, s28=175, s29=181.5, s30=187, s31=192.5, s32=199, s33=206, s34=214, s35=219.5, s36=225, s37=230.5, s38=235, s39=241, s40=246.5, s41=250, s42=256, s43=262, s44=270, s45=273, s46=287, s47=318, s48=326, s49=333, s50=345, s51=350, s52=357, s53=367.5, s54=370.8)
_D = os.path.join(os.environ["STICK_FILM"], "../../../src/films/everything2"); _J = lambda n, d: json.load(open(f"{_D}/{n}", encoding="utf8")) if os.path.exists(f"{_D}/{n}") else d
_V = _J("voice.json", None); _L = []
for _g in _J("script.json", {}).get("segments", []):
    _t, _w = 0., []
    for _q in " ".join(_g["lines"]).split(): _w.append([_q, round(_t, 2)]); _t += .16 + .035 * len(_q) + (.35 if _q[-1] in ".!?" else 0)
    _L.append((_g["id"], _t, _V[_g["id"]]["dur"] if _V else _t, _V[_g["id"]]["words"] if _V else _w))
HEAD, TAIL = WANT["s1"], .3; GAP, SAY, WORDS = {}, {}, {}; _K = [(0., 0.)]; _e = 0.
for _n, (_i, _p, _d, _w) in enumerate(_L):
    _s = HEAD if not _n else max(_e + .30, WANT[_i]); _n and GAP.update({_i: round(_s - _e, 4)}); SAY[_i], WORDS[_i] = _s, _w; _K.append((WANT[_i], _s)); _e = _s + _d; _x = WANT[_L[_n + 1][0]] if _n + 1 < len(_L) else 999
    WANT[_i] + _p < _x - .1 and _K.append((WANT[_i] + _p, _e))
def sec(t):
    for (a, x), (b, y) in zip(_K, _K[1:]):
        if t <= b: return round(x + (t - a) / max(b - a, 1e-6) * (y - x), 3)
    return round(_K[-1][1] + t - _K[-1][0], 3)
def word(line, w=None, off=0., n=0):
    C = [(q.strip(".,!?'\""), s) for q, s in WORDS[line]]; return round(SAY[line] + (0. if not w else ([s for q, s in C if q == w] or [s for q, s in C if q.startswith(w)])[n]) + off, 3)
LENGTH = max(sec(374.5), round(_e + 1.2, 3)); _last = [-9.]
LIGHT = dict(lake="lakeeve", under="underdark", kitchen="kitwarm", attic="atticnight", garden="summer", gymhall="hallday", fire="burning", school="schoolstorm", city="citysun", shopwin="shopnight", clinic="clinicblue", medals="medalroom", yard="yardgrey", porch="porchnight", birch="birchdusk")
AWAY = (0, 0, -50)
def sh(at, key, set_, cam, act, **k):
    k.setdefault("look", LIGHT[set_]); at = max(at, _last[0] + .5); _last[0] = at; key in ("church", "birch") or k.setdefault("mocap", 0); set_ in ("lake", "under") and k.setdefault("noblob", 1)
    k["hold"] = {**{q: [(0, AWAY)] for q in k.get("lay", {})}, **k.get("hold", {})}; return dict(at=round(at, 3), key=key, set=set_, cam=cam, act=act, **k)
# ------------------------------------------------------------------ helpers
INW = -.85                                                             # height of somebody who stands in the water of a hole
def st(pose, x, y, deg=0): return (-1, pose, x, y, deg)               # stands there from the start
def snow(n=90, **k): return dict(k="snow", n=n, **k)
def breath(who, every=1.4, **k): return dict(k="breath", who=who, t=0, every=every, **k)
def drift(**k): return dict(k="drift", t=0, **k)
def bub(at, n=20, **k): return dict(k="bubbles", t=k.pop("t", 0), at=at, n=n, **k)
NB = TR((.07, 0, .02)) @ RY(-.75)                                      # open notebook in both hands, read by the one who holds it
NBF = TR((.02, 0, .02)) @ RY(-.12)                                     # nearly flat: for the pictures of a page from above
NBC = RY(-PI / 2 + .25)                                                # closed, upright at the chest
PENCIL = TR((.02, 0, .03)) @ RY(-.5)
CUP = TR((0, 0, .0)) @ RZ(PI)                                          # cup in both hands, handle to the holder
KID = .72                                                              # size of a notebook in a child's hands
SEATL, SEATR = (-2.62, .55, 0), (-.88, .55, 180); STOOL = (-.15, .35); ATSTOVE = (.93, .45, 0); FLOOR = (.10, -.45, 0)   # kitchen: chairs, stool, at the stove, on the floor before it
ZKL, ZKJ, ZST = .13, .15, .11                                          # heights of the children on the chairs and on the stool
STEPY, STEPJ = (-.78, 0, 0), (.45, 0, 180); ONSTEP = [(0, .18)]        # porch
def rider(t0, T, p0, p1, off, deg, pose):
    """somebody who is carried by a walker that goes from p0 to p1 between t0 and t0 + T. off = place beside the walker"""
    a = min(.22, T * .3); return [(-1, pose, p0[0] + off[0], p0[1] + off[1], deg), (t0 + a / 2, pose, p1[0] + off[0], p1[1] + off[1], deg, T - a)]
GRIPCAM = lambda p: ((p[0], p[1] - 1.02, p[2] + .34), (p[0], p[1], p[2] + .03), 50)      # THE GRIP. The same picture three times: edge, grip, again. p = where the hands meet
EDGE = (1.16, -.12, .07); DEEP = (12.0, 0, 1.2)                        # where the hands meet on the ice, and under water
# ------------------------------------------------------------------ poses
_HO = dict(feet=A.APART); _FL = dict(hip=(-.05, 0, .15), feet=two((.52, .14, 0), (.42, -.14, 0))); _SW = dict(hip=(0, 0, .92)); _BK = dict(hip=(0, 0, .13), lean=-1.50); _SK = dict(hip=(0, 0, .56), feet=A.SEAT)
POSES = dict(
    # ---- in the hole
    h_up=P(**_HO, lean=-.10, nod=.10, hands=sym(.14, .17, 1.90)), h_down=P(hip=(-.10, 0, .80), lean=.78, curl=.4, nod=-.10, hands=sym(.74, .12, .90), feet=A.APART), h_fist=P(**_HO, lean=.04, nod=.15, hands=two((.50, .22, .93), (.12, -.26, 1.90))), h_mid=P(**_HO, lean=.36, nod=.15, hands=two((.50, .22, .93), (.64, -.14, 1.34))),
    h_pull=P(**_HO, lean=-.08, nod=.30, hands=two((.31, .03, 1.16), (.27, -.05, 1.24))), h_edge=P(hip=(-.05, 0, .89), lean=.30, curl=.5, nod=.34, hands=sym(.60, .17, .93), feet=A.APART), h_stand=P(**_HO, lean=.02, nod=.02, hands=sym(.22, .30, .96)), h_right=P(**_HO, yaw=-.9, tw=-.2, hands=sym(.22, .30, .96)), h_left=P(**_HO, yaw=1.15, tw=.3, hands=sym(.20, .30, .98)), h_gone=P(**_HO, lean=.12, curl=1.0, nod=.55, hands=sym(.12, .22, .86)),
    h_twitch=P(**_HO, lean=.06, curl=.4, nod=.38, hands=two((.10, .24, .90), (.42, -.12, 1.20))), h_tip=P(**_HO, lean=.05, curl=.3, nod=.34, hands=two((.53, -.08, 1.28), (.38, -.12, 1.22))), h_bare=P(**_HO, lean=.05, curl=.3, nod=.30, hands=two((.22, .38, 1.00), (.44, -.12, 1.26))), h_feelL=P(hip=(-.02, 0, .85), lean=.55, curl=.4, nod=.25, yaw=.4, hands=two((.50, .30, .93), (.42, .02, .64)), feet=A.APART), h_feelR=P(hip=(-.02, 0, .84), lean=.62, curl=.4, nod=.20, yaw=-.35, hands=two((.50, .30, .93), (.52, -.32, .62)), feet=A.APART),
    h_air=P(**_HO, lean=-.16, curl=-.6, nod=-.30, hands=two((.22, .32, .98), (.40, -.16, 1.05))), h_plunge=P(hip=(.25, 0, .62), lean=1.75, nod=.2, hands=two((.62, .16, .10), (.70, -.10, .02)), feet=sym(-.35, .10, .85), toe=(1.2, 1.2)), h_push=P(hip=(-.05, 0, .86), lean=.40, nod=-.2, hands=sym(.60, .14, 1.06), feet=A.APART), h_cling=P(hip=(-.05, 0, .86), lean=.25, curl=.6, nod=.20, hands=sym(.60, .17, .93), feet=A.APART), h_deep=P(hip=(0, 0, .90), lean=-.05, nod=-.40, hands=two((.10, .24, 1.40), (.40, -.12, 1.68)), feet=A.APART),
    # ---- on the ice
    i_kneelup=Q("kneel", lean=-.05, hands=sym(.12, .15, 1.44), nod=.15), i_kneeldown=Q("kneel", hip=(.02, 0, .46), lean=.86, nod=-.05, hands=sym(.78, .10, .10)), i_arms=Q("kneel", hip=(.05, 0, .40), lean=1.10, nod=.05, hands=sym(.78, .16, -.12)), i_empty=Q("kneel", hip=(-.03, 0, .48), lean=.40, curl=.8, nod=.40, hands=sym(.45, .20, .36)), i_flat=P(hip=(0, 0, .13), lean=1.50, feet=sym(-.80, .13, .03), toe=(1.4, 1.4), hands=sym(1.02, .07, .10), nod=-.40), i_drag=Q("knees", hip=(-.22, 0, .44), lean=.25, nod=.10, hands=sym(.42, .07, .34)), i_hang=P(hip=(0, 0, .22), lean=1.35, feet=sym(-.62, .10, -.25), toe=(1.2, 1.2), hands=two((.95, .10, .12), (1.05, -.06, .13)), nod=-.35),
    i_half=P(hip=(-.05, 0, .62), lean=.45, nod=-.25, hands=sym(.28, .20, .50), feet=A.APART), i_sit=Q("sitfloor", lean=.16, nod=.35, hands=two((.36, .12, .50), (.34, -.10, .52))), i_situp=Q("sitfloor", lean=.04, nod=-.18, hands=two((.36, .12, .50), (.30, -.12, .52))), i_handup=P(lean=-.02, nod=-.04, hands=two((.06, .20, .80), (.16, -.34, 1.72))), i_handhalf=P(lean=.04, nod=.0, hands=two((.06, .20, .80), (.24, -.30, 1.40))), i_back=P(**_BK, feet=sym(.80, .12, .02), hands=two((-.10, .34, .06), (-.16, -.32, .08)), el=[(0, 1, .1)] * 2), i_backup=P(**_BK, feet=two((.62, .12, .02), (.80, -.12, .02)), nod=.35, hands=two((-.10, .34, .06), (-.30, -.14, .72)), el=[(0, 1, .1), (0, -1, .1)]), i_cough=P(hip=(0, 0, .15), lean=1.30, curl=1.0, feet=two((-.86, .12, .05), (-.80, -.12, .05)), toe=(1.4, 1.4), hands=sym(.62, .20, .05), nod=.35),
    # ---- under water: the body lies in the water and moves evenly
    u_hand=P(hip=(0, 0, .11), lean=1.50, feet=sym(-.88, .10, -.04), toe=(1.4, 1.4), hands=two((.80, .26, .24), (1.02, -.15, .32)), el=[(-.5, .5, -.6)] * 2, nod=.05), u_glide=P(**_SW, lean=1.38, nod=-.75, hands=two((.62, .34, .92), (1.02, -.08, 1.00)), feet=two((-.80, .10, 1.06), (-.78, -.10, .86)), toe=(1.3, 1.3)), u_reach=P(**_SW, lean=1.30, nod=-.85, hands=two((.10, .32, .86), (1.00, -.10, 1.08)), feet=two((-.74, .10, 1.10), (-.76, -.10, .78)), toe=(1.3, 1.3)), u_slow=P(**_SW, lean=.85, curl=.5, nod=-.45, hands=two((.30, .12, 1.30), (.80, -.18, 1.24)), feet=two((-.60, .10, .40), (-.50, -.10, .22)), toe=(1.1, 1.1)),
    u_fold=P(**_SW, lean=1.10, curl=1.5, nod=.55, hands=two((.34, .02, .92), (.30, -.05, .98)), feet=two((-.10, .10, .36), (-.02, -.10, .30)), toe=(.9, .9)), u_limp=P(**_SW, lean=-.30, curl=.4, nod=.35, tilt=.15, hands=two((.10, .34, 1.10), (.36, -.12, 1.36)), feet=two((.12, .10, .14), (.20, -.10, .22)), toe=(.9, .9)), u_given=P(**_SW, lean=.10, curl=.3, nod=.45, hands=two((.30, .20, .98), (.62, -.06, 1.24)), feet=two((-.12, .10, .12), (-.22, -.10, .20)), toe=(.9, .9)), u_float=P(**_SW, lean=.16, nod=.05, hands=two((.10, .34, 1.02), (.60, -.06, 1.24)), feet=two((-.24, .10, .20), (-.10, -.10, .12)), toe=(.9, .9)),
    u_hug=P(**_SW, lean=.04, curl=.3, nod=.22, hands=two((.48, .14, 1.06), (.50, -.16, 1.24)), feet=two((-.20, .10, .18), (-.08, -.10, .12)), toe=(.9, .9)), u_held=P(**_SW, lean=.05, curl=.3, nod=.45, hands=two((.10, .24, .82), (.12, -.24, .84)), feet=two((-.16, .10, .14), (-.24, -.10, .20)), toe=(.9, .9)), u_gasp=P(**_SW, lean=-.14, curl=-.4, nod=-.35, hands=two((.32, .10, 1.10), (.36, -.16, 1.24)), feet=two((-.10, .10, .16), (.04, -.10, .12)), toe=(.9, .9)), u_weak=P(**_SW, lean=-.04, curl=.5, nod=.35, hands=two((.30, .10, 1.04), (.16, -.24, .84)), feet=two((-.12, .10, .24), (.0, -.10, .20)), toe=(.9, .9)),
    u_knock0=P(**_SW, lean=.0, nod=-.40, hands=two((.32, .10, 1.10), (.20, -.24, 1.36)), feet=two((-.10, .10, .16), (.04, -.10, .12)), toe=(.9, .9)), u_knock1=P(**_SW, lean=-.06, nod=-.45, hands=two((.32, .10, 1.10), (.12, -.22, 1.95)), feet=two((-.14, .10, .10), (.0, -.10, .06)), toe=(.9, .9)), u_lookdown=P(**_SW, lean=.40, nod=.55, hands=two((.30, .34, 1.20), (.26, -.30, 1.10)), feet=two((-.24, .10, .10), (-.10, -.10, .06)), toe=(.9, .9)), u_arm=P(hip=(0, 0, .92), lean=1.50, nod=.0, hands=two((.70, .40, 1.00), (.52, -.12, .36)), feet=sym(-.80, .10, .95), toe=(1.2, 1.2)),
    # ---- at the stove, children and Grandpa
    s_over=P(lean=.16, nod=.25, hands=two((.10, .20, .90), (.52, -.10, 1.27)), feet=A.APART), s_touch=P(lean=.20, nod=.25, hands=two((.10, .20, .90), (.60, -.08, 1.15)), feet=A.APART), s_jerk=P(hip=(-.10, 0, .82), lean=.42, curl=1.2, nod=.45, hands=two((.22, .04, 1.00), (.24, -.05, 1.04)), feet=A.APART), s_lean=P(hip=(.02, -.03, .90), lean=.10, side=.08, nod=-.05, yaw=.2, hands=two((.02, .18, .98), (.58, -.10, 1.15)), el=[(-.35, 1, 0), (-.3, -.4, -.8)], feet=two((.16, -.03, 0), (.0, -.10, 0))), s_leanb=P(hip=(.02, -.03, .90), lean=.10, side=.08, nod=-.05, yaw=1.15, tw=.25, hands=two((.02, .18, .98), (.58, -.10, 1.15)), el=[(-.35, 1, 0), (-.3, -.4, -.8)], feet=two((.16, -.03, 0), (.0, -.10, 0))),
    s_hang=P(**_SW, lean=.20, curl=.7, nod=.40, hands=two((.10, .30, .88), (.36, -.10, 1.20)), feet=two((.05, .09, .10), (-.12, -.09, .18)), toe=(.8, .8)), s_grab=P(hip=(-.08, 0, .86), lean=-.05, nod=.18, hands=two((.10, .22, .84), (.52, -.04, 1.30)), feet=A.STEP), s_bucket=P(**{**_FL, "feet": two((.52, .32, 0), (.46, .10, 0))}, lean=.26, curl=.9, nod=.40, hands=two((.22, .16, .40), (.44, -.34, .42))), s_kneel=Q("kneel", lean=.30, curl=.4, nod=.20, hands=two((.18, .16, .56), (.56, -.02, .72))), s_kneelhand=Q("kneel", lean=.34, curl=.4, nod=.22, hands=two((.18, .16, .56), (.62, -.02, .64))),
    s_winhand=P(**_BK, feet=sym(.80, .12, .02), yaw=-.5, nod=.2, hands=two((-.10, .25, .12), (-.60, -.52, .46)), el=[(0, 1, .5), (0, -1, .1)]), s_doze=P(**_SK, lean=.12, curl=1.1, nod=.75, hands=sym(.30, .13, .70)), s_book0=P(**_SK, lean=.12, curl=.4, nod=.35, hands=sym(.38, .14, .90)), s_book=P(**_SK, lean=.12, curl=.5, nod=.42, hands=sym(.42, .34, .86)), s_write=P(**_SK, lean=.16, curl=.6, nod=.45, hands=two((.40, .30, .86), (.46, -.12, .96))), s_writeup=P(**_SK, lean=.08, curl=.3, nod=-.02, yaw=.2, hands=two((.40, .30, .86), (.44, -.14, .94))),
    s_open=P(lean=-.08, nod=-.05, hands=sym(.16, .52, 1.25), feet=A.APART), s_chestout=P(lean=-.12, curl=-.6, nod=-.05, hands=sym(-.05, .26, .84), feet=A.APART), s_spoonup=P(lean=.05, hands=two((.10, .20, .86), (.36, -.16, 1.36)), feet=A.APART), s_poke=P(lean=.16, hands=two((.10, .20, .86), (.56, -.10, 1.45)), feet=A.STEP), s_laugh0=P(hip=(-.06, 0, .84), lean=.52, curl=.9, nod=.20, hands=sym(.22, .12, .95), feet=A.APART), s_laugh1=P(hip=(-.06, 0, .87), lean=.40, curl=.6, nod=.0, hands=sym(.22, .12, 1.00), feet=A.APART),
    k_eat=P(lean=.0, nod=.05, hands=two((.05, .20, .80), (.22, -.10, 1.44)), feet=A.APART), k_stroke=P(lean=.0, nod=.15, hands=two((.18, .14, 1.40), (.28, -.16, 1.10)), feet=A.APART), k_bike=P(hip=(-.10, 0, .84), lean=.36, nod=-.20, hands=sym(.42, .24, 1.08), feet=two((.16, .13, .42), (-.02, -.13, .22))), k_flex=P(lean=-.04, nod=.10, yaw=-.35, hands=two((.05, .19, .80), (.36, -.34, 1.46)), feet=A.APART), k_pinch=P(lean=.14, nod=.15, hands=two((.22, .20, 1.00), (.56, .02, 1.26)), feet=A.APART), k_note=P(lean=.06, curl=.4, nod=.42, hands=two((.32, .14, 1.02), (.36, -.06, 1.10)), feet=A.APART), k_fridge=P(lean=-.02, nod=-.05, hands=sym(.04, .24, 1.90), feet=A.APART), k_fridgefoot=P(hip=(0, .05, .92), lean=-.02, nod=.05, hands=sym(.04, .24, 1.90), feet=two((.02, .12, 0), (.20, -.17, .24))),
    k_palm=P(lean=.06, nod=.35, hands=two((.05, .19, .82), (.44, -.08, 1.06)), feet=A.APART), k_finger=P(lean=.16, nod=.35, hands=two((.22, .20, 1.00), (.50, .02, 1.10)), feet=A.APART), k_hide=P(lean=-.02, nod=.0, hands=two((.05, .19, .80), (-.22, -.06, .92)), el=[(-.95, .25, -.3), (-.4, -.9, 0)], feet=A.APART), k_lookhand=P(lean=.04, curl=.6, nod=.45, hands=two((.05, .19, .80), (.30, -.06, 1.12)), feet=A.APART),
    k_stamp=P(hip=(0, 0, .90), lean=.12, curl=.8, nod=.10, hands=sym(.20, .05, 1.42), feet=two((.05, .10, .16), (.0, -.10, 0))), k_stamp2=P(hip=(0, 0, .90), lean=.12, curl=.8, nod=.10, hands=sym(.20, .05, 1.42), feet=two((.0, .10, 0), (.05, -.10, .16))), k_wide=P(**_BK, feet=sym(.74, .30, .02), hands=sym(-.36, .60, .06), el=[(0, 1, .1)] * 2), k_curl=P(hip=(0, 0, .15), lean=-1.30, side=.0, curl=1.6, nod=.7, feet=two((.24, .10, .06), (.20, -.10, .06)), hands=sym(-.05, .10, .36)), k_throw0=P(hip=(-.06, 0, .88), lean=-.12, tw=-.4, hands=two((.40, .16, 1.30), (-.26, -.30, 1.66)), feet=A.STEP), k_throw1=P(hip=(.06, 0, .86), lean=.34, tw=.4, hands=two((.0, .30, 1.00), (.62, -.04, 1.36)), feet=A.STEP), k_ballhand=P(lean=.02, nod=.10, hands=two((.24, .16, 1.00), (.05, -.19, .79))),
    g_stir=P(lean=.16, curl=.5, nod=.30, hands=two((.05, .20, .84), (.52, -.06, 1.18)), feet=A.APART), g_give=P(hip=(-.08, 0, .84), lean=.42, curl=.5, nod=.20, hands=sym(.54, .07, 1.00), feet=A.STEP), g_gave=P(hip=(-.05, 0, .88), lean=.26, curl=.5, nod=.15, hands=sym(.46, .17, 1.00), feet=A.STEP), g_cup=P(**_SK, lean=.10, curl=.6, nod=.25, hands=sym(.36, .07, .98)), g_sigh=P(hip=(0, 0, .56), feet=A.SEAT, lean=-.02, curl=.4, nod=.10, hands=sym(.32, .07, 1.02)), g_back=P(hip=(.02, 0, .56), feet=A.SEAT, lean=-.16, curl=.1, nod=.0, hands=sym(.28, .07, .98)), g_sweep0=P(lean=.22, curl=.6, nod=.25, hands=two((.30, .16, 1.20), (.40, -.06, .92)), feet=A.STEP), g_sweep1=P(lean=.26, curl=.6, nod=.25, hands=two((.40, .06, 1.20), (.52, -.10, .92)), feet=A.STEP), g_alone=P(**_SK, lean=.14, curl=.8, nod=.18, hands=two((.32, .16, .84), (.34, -.14, .84))), g_draw=P(**_SK, lean=.18, curl=.9, nod=.35, hands=two((.32, .16, .84), (.42, -.10, .90))),
    k_cupreach=P(**_SK, lean=.18, nod=.05, hands=sym(.54, .08, 1.08)), k_cup=P(**_SK, lean=.06, curl=.3, nod=.25, hands=sym(.42, .07, 1.06)), k_cupcheek=P(**_SK, lean=.04, curl=.3, nod=.05, tilt=-.15, hands=sym(.24, .07, 1.22)), k_sip=P(**_SK, lean=.0, nod=-.12, hands=sym(.25, .07, 1.22)), k_nod=P(**_SK, lean=.08, curl=.3, nod=.42, hands=sym(.42, .07, 1.06)),
    # ---- the hero years
    f_load=P(lean=.10, curl=.2, nod=.0, hands=two((.10, .32, .92), (.40, -.32, 1.26)), feet=A.APART), f_over=P(**_SW, lean=1.50, curl=1.2, nod=.6, hands=two((.62, .20, .52), (.60, -.20, .50)), feet=two((-.44, .10, .30), (-.42, -.10, .28)), toe=(1., 1.)), f_back=P(**_SW, lean=.22, nod=.1, hands=sym(.40, .18, 1.36), feet=two((.24, .30, .58), (.24, -.30, .58)), toe=(.4, .4)), f_under=P(**_SW, lean=1.50, curl=.6, nod=-.3, hands=two((.86, .24, .74), (.84, -.22, .72)), feet=two((-.76, .10, .84), (-.70, -.10, .70)), toe=(1., 1.)),
    r_hold=P(lean=-.02, nod=-.15, hands=sym(.10, .42, 1.84), feet=A.APART), r_dust0=P(lean=.02, nod=.15, hands=two((.34, .06, 1.12), (.34, -.06, 1.18)), feet=A.APART), r_dust1=P(lean=.02, nod=.15, hands=two((.34, .06, 1.18), (.34, -.06, 1.12)), feet=A.APART), c_wait=P(lean=-.02, nod=-.15, hands=two((.06, .20, .82), (.34, -.12, 1.10)), feet=A.APART), c_catch=P(lean=-.03, nod=-.15, hands=two((.0, .16, 1.93), (.34, -.12, 1.10)), feet=A.APART, el=[(-.2, .9, -.2), (-.4, -.5, -.8)]), c_bite=P(lean=-.02, nod=.12, hands=two((.0, .16, 1.93), (.26, -.05, 1.42)), feet=A.APART, el=[(-.2, .9, -.2), (-.4, -.5, -.8)]),
    x_look=P(lean=.12, curl=.4, nod=-.05, hands=two((.05, .19, .79), (.20, -.08, 1.40)), feet=A.APART), x_point=P(lean=.10, hands=two((.05, .19, .79), (.52, -.12, 1.46)), feet=A.APART), x_sheet=P(lean=.06, nod=.10, hands=two((.05, .19, .79), (.52, -.04, 1.30)), feet=A.APART), x_sit=P(**_SK, lean=.12, curl=.5, nod=.20, hands=sym(.30, .13, .70)), x_away=P(**_SK, lean=.14, curl=.8, nod=.30, yaw=1.0, hands=two((.10, -.06, 1.02), (.22, .10, .98))),
    m_sit=P(**_SK, lean=.12, curl=.6, nod=.32, hands=sym(.30, .14, .70)), m_over=P(**_SK, lean=.50, curl=.4, nod=.20, hands=two((.68, .0, .82), (.26, -.14, .66))), m_turn=P(**_SK, lean=.44, curl=.4, nod=.20, hands=two((.70, -.06, .74), (.26, -.14, .66))), m_take=P(lean=.40, curl=.4, nod=.25, hip=(-.10, 0, .86), hands=two((.62, -.08, .80), (.06, -.19, .80)), feet=A.APART), m_ear=P(lean=.03, nod=.12, yaw=.05, hands=two((.10, .20, 1.56), (.06, -.19, .79)), feet=A.APART),
    # ---- grief, churchyard, porch
    w_fold=P(**{**_FL, "feet": two((.40, .14, 0), (.34, -.14, 0))}, lean=.62, curl=1.4, nod=.60, hands=sym(.36, .12, .56)), w_fold1=P(**{**_FL, "feet": two((.40, .14, 0), (.34, -.14, 0))}, lean=.70, curl=1.5, nod=.64, hands=sym(.36, .12, .54)), w_head=P(**{**_FL, "feet": two((.40, .14, 0), (.34, -.14, 0))}, lean=.52, curl=1.3, nod=.50, hands=sym(.30, .13, .96)), w_head1=P(**{**_FL, "feet": two((.40, .14, 0), (.34, -.14, 0))}, lean=.60, curl=1.4, nod=.56, hands=sym(.32, .13, .92)), w_up=P(**{**_FL, "feet": two((.40, .14, 0), (.34, -.14, 0))}, lean=.14, curl=.2, nod=-.05, hands=sym(.34, .16, .50)),
    e_fork0=P(**_SK, lean=.18, curl=.3, nod=.25, hands=two((.40, .18, .84), (.46, -.12, .92))), e_fork1=P(**_SK, lean=.14, curl=.2, nod=.05, hands=two((.40, .18, .84), (.24, -.08, 1.36))), e_wipe=P(**_SK, lean=.22, curl=.3, nod=.30, hands=two((.40, .18, .84), (.52, -.10, .86))),
    y_bow=P(lean=.04, curl=.8, nod=.55, hands=two((.18, .06, .92), (.18, -.06, .94))), y_bowu=P(lean=.04, curl=.8, nod=.50, hands=two((.06, .19, .80), (.26, -.12, 1.16))), y_watch=P(lean=.04, curl=.8, nod=.55, hands=two((.32, .02, 1.20), (.08, -.19, .82))), y_down=P(lean=.04, curl=.5, nod=.42, hands=two((.10, .19, .84), (.07, -.19, .80))), y_turn=P(lean=.02, curl=.5, nod=.40, yaw=1.15, tw=.25, hands=two((.18, .06, .92), (.18, -.06, .94))), y_ache=P(lean=.06, curl=.5, nod=.35, hands=two((.10, .19, .84), (.12, -.22, .90))), y_holdit=P(lean=.10, curl=.8, nod=.45, hands=two((.24, -.06, 1.00), (.24, -.12, .94))), y_hide=P(lean=.02, curl=.4, nod=.05, yaw=.9, hands=two((.08, .19, .82), (.17, .02, 1.26))),
    p_read=P(lean=.06, curl=.5, nod=.42, hands=sym(.42, .28, 1.10)), p_read2=P(lean=.0, curl=.3, nod=.34, hands=sym(.48, .28, 1.02)), p_lookup=P(lean=.04, curl=.3, nod=-.02, hands=sym(.40, .28, 1.06)), p_give=P(lean=.14, curl=.3, nod=.15, hands=sym(.52, .16, 1.10), feet=A.STEP), p_shrug=P(lean=.0, tilt=.12, hands=two((.50, .06, 1.10), (.16, -.42, 1.10)), feet=A.APART), p_take=P(lean=.10, curl=.4, nod=.20, hands=sym(.46, .16, 1.12), feet=A.APART), p_nod=P(lean=.04, nod=.10, hands=two((.08, .20, .84), (.06, -.20, .82)), feet=A.APART), p_close=P(lean=.04, curl=.8, nod=.45, hands=sym(.24, .06, 1.16)), p_chest=P(lean=.12, curl=.8, nod=.35, hands=two((.20, .04, 1.18), (.20, -.04, 1.14))),
    p_step=P(hip=(-.40, 0, .27), feet=sym(.08, .13, 0), lean=.62, curl=1.4, nod=.55, hands=two((.02, .06, .62), (.02, -.06, .58))), p_step1=P(hip=(-.40, 0, .27), feet=sym(.08, .13, 0), lean=.70, curl=1.5, nod=.60, hands=two((.03, .06, .60), (.03, -.06, .56))), p_stepup=P(hip=(-.40, 0, .27), feet=sym(.08, .13, 0), lean=.16, curl=.3, nod=.0, hands=sym(.0, .18, .52)), p_stretch=P(lean=-.10, curl=-.5, nod=-.20, hands=sym(.0, .46, 1.72), feet=A.APART),
    # ---- the last kitchen
    z_cry=P(**{**_FL, "feet": two((.44, .14, 0), (.36, -.14, 0))}, lean=.50, curl=1.2, nod=.52, hands=two((.32, .10, .60), (.26, -.08, .66))), z_cry1=P(**{**_FL, "feet": two((.44, .14, 0), (.36, -.14, 0))}, lean=.56, curl=1.3, nod=.56, hands=two((.32, .10, .58), (.26, -.08, .64))), z_side=P(**{**_FL, "feet": two((.44, .14, 0), (.36, -.14, 0))}, lean=.30, side=.18, tilt=.25, curl=.8, nod=.35, hands=two((.32, .10, .56), (.28, -.10, .58))), z_quiet=P(**_FL, lean=.12, curl=.4, nod=.10, hands=two((.32, .10, .50), (.28, -.12, .50))), z_hand=P(**_FL, lean=.14, curl=.5, nod=.20, yaw=-.5, hands=two((.22, .14, .46), (.36, -.44, .62))), z_cup=P(**_FL, lean=.16, curl=.6, nod=.25, hands=sym(.34, .07, .62)), z_sip=P(**_FL, lean=.06, curl=.4, nod=-.02, hands=sym(.25, .07, .84)), z_burnt=P(**_FL, lean=-.14, curl=.2, nod=-.20, hands=sym(.42, .07, .72)), z_look=P(**_FL, lean=.10, curl=.4, nod=.35, hands=sym(.36, .07, .64)), z_warm=P(**_FL, lean=.12, curl=.6, nod=.05, hands=sym(.26, .10, .46)), z_turn=P(**_FL, lean=.12, curl=.5, nod=.05, yaw=-1.0, tw=-.2, hands=sym(.26, .10, .46)), z_take=P(**_FL, lean=.16, curl=.4, nod=.10, yaw=-.8, tw=-.35, hands=two((.34, -.14, .66), (.36, -.34, .66))), z_free=P(**_FL, lean=.10, curl=.5, nod=.05, yaw=.6, hands=sym(.28, .14, .50)))
A.AIRY.update(k for k in POSES if k.startswith("u_") or k in ("s_hang", "f_over", "f_back", "f_under", "h_plunge", "k_bike", "i_hang")); A.LOW.update({"s_bucket", "s_kneel", "s_kneelhand", "s_winhand", "k_wide", "k_curl", "p_step", "p_step1", "p_stepup"} | {k for k in POSES if k[:2] in ("i_", "w_", "z_") and k not in ("i_handup", "i_handhalf", "i_half", "i_hang")}); SMO.BUSY.update(k for k in POSES if k not in ("p_nod", "h_stand", "i_handhalf", "y_down"))
_shk = lambda a, b, d: ("loop", d, [(0, a, "s"), (d / 2, b, "s"), (d, a, "s")]); _p = POSES
def _off(p, dx=0., dy=0., dz=0., i=1): h = list(p["hands"]); h[i] = tuple(a + b for a, b in zip(h[i], (dx, dy, dz))); return dict(p, hands=h)
_st0, _st1 = _p["u_glide"], P(**_SW, lean=1.32, nod=-.80, hands=two((.10, .52, .86), (.10, -.52, .86)), feet=two((-.74, .20, .98), (-.74, -.20, .90)), toe=(1.0, 1.0))
CLIPS = dict(   # loops of the whole film
    u_swim=("loop", 1.5, [(0, dict(_st0, hands=sym(1.0, .08, 1.0)), "s"), (.55, _st1, "s"), (.85, dict(_st1, hands=sym(.46, .12, .94)), "s"), (1.5, dict(_st0, hands=sym(1.0, .08, 1.0)), "o")]),                 # calm strokes with both arms
    u_seek=("loop", 1.4, [(0, dict(_p["u_reach"], hands=two((.86, .24, .98), (1.0, -.10, 1.06))), "s"), (.7, dict(_p["u_reach"], hands=two((.0, .40, .84), (1.0, -.10, 1.10)), feet=two((-.76, .10, .78), (-.74, -.10, 1.10))), "s"), (1.4, dict(_p["u_reach"], hands=two((.86, .24, .98), (1.0, -.10, 1.06))), "s")]),   # the bare right hand leads, the left arm pulls
    u_tremble=("loop", .16, [(0, _p["u_reach"], "s"), (.08, _off(_p["u_reach"], 0, .02, .03), "s"), (.16, _p["u_reach"], "s")]),
    h_shake=("loop", .14, [(0, _p["h_feelR"], "s"), (.07, _off(_p["h_feelR"], .015, .02, .02), "s"), (.14, _p["h_feelR"], "s")]),
    w_sob=_shk(_p["w_fold"], _p["w_fold1"], .62), w_beg=_shk(_p["w_head"], _p["w_head1"], .42), p_sob=_shk(_p["p_step"], _p["p_step1"], .56), z_sob=_shk(_p["z_cry"], _p["z_cry1"], .70), s_giggle=_shk(_p["s_laugh0"], _p["s_laugh1"], .28), k_stamps=_shk(_p["k_stamp"], _p["k_stamp2"], .44), k_shiver=_shk(_p["k_curl"], dict(_p["k_curl"], curl=1.5), .14), g_cook=("loop", 2.6, [(0, _p["g_stir"], "s"), (.65, _off(_p["g_stir"], .05, .05), "s"), (1.3, _off(_p["g_stir"], .0, .10), "s"), (1.95, _off(_p["g_stir"], -.05, .05), "s"), (2.6, _p["g_stir"], "s")]), g_sweep=_shk(_p["g_sweep0"], _p["g_sweep1"], .9), r_dust=_shk(_p["r_dust0"], _p["r_dust1"], .24),
    i_backshake=_shk(_p["i_back"], dict(_p["i_back"], hip=(0, .012, .135), curl=.12), .13), i_backupshake=_shk(_p["i_backup"], _off(_p["i_backup"], .02, .03, .015), .13), y_jerk=("once", .5, [(0, _p["y_down"], "s"), (.10, _p["y_ache"], "o"), (.22, _p["y_down"], "s"), (.32, _p["y_ache"], "o"), (.5, _p["y_down"], "s")]))
A.CLIPS.update(CLIPS); A.AIRY.update({"u_swim", "u_seek", "u_tremble"}); A.LOW.update({"w_sob", "w_beg", "p_sob", "z_sob", "k_shiver", "i_backshake", "i_backupshake"}); SMO.BUSY.update(CLIPS)
def poses(): PO.update(POSES); PO.update({k: dict(A.BASE, sig=str(v)) for k, v in CLIPS.items()})       # sig: a changed loop draws its scenes again
# ------------------------------------------------------------------ pictures that come back: never change one of them alone
C_STOVE = ((.62, -1.75, 1.12), (1.10, .42, .80), 45); C_SNOW = ((-2.0, -.35, 3.1), (-2.0, .18, .05), 40); C_TABLE = ((-1.75, -2.75, 1.30), (-1.75, .55, .88), 38); C_CRY = ((.90, -3.30, .95), (.48, -.45, .74), 60); C_PORCH = ((-2.0, -1.90, 1.75), (1.35, .28, 1.05), 46); C_STEP = ((.75, -3.10, 1.05), (-.95, .05, .85), 42); C_LAST = ((1.55, -2.95, .92), (.12, -.20, .60), 45)
# ------------------------------------------------------------------ parts of the animators are joined in above this line
# ---- b1
def b1_feet(w): return [(0, w, 0), (0, -w, 0)]
POSES_0_ = dict(
    b1_hand=P(hip=(0, 0, .11), lean=1.50, nod=.30, feet=sym(-.88, .10, -.10), toe=(1.4, 1.4), hands=two((.50, .24, -.42), (.645, -.13, .515)), el=[(-.5, .5, -.3), (-.78, 0, .47)]),      # Juno under the ice: body deep, forearm and open palm flat against the ice from below
    b1_high=P(**_HO, lean=-.20, nod=.05, hands=sym(.02, .16, 1.93)),                                                              # both fists as far back as they go, before the blow
    b1_feel=P(hip=(-.02, 0, .84), lean=.60, curl=.5, nod=.28, hands=two((.42, .30, .95), (.74, -.14, .96)), feet=b1_feet(.12)),        # flat hand on the ice, head bent: is there anything?
    b1_feel2=P(hip=(-.01, 0, .83), lean=.70, curl=.6, nod=.40, hands=two((.42, .30, .95), (.76, -.10, .96)), feet=b1_feet(.07)),
    b1_seek=P(hip=(.02, 0, .90), lean=.24, nod=.06, hands=two((.28, .40, 1.02), (.32, -.40, 1.06)), feet=b1_feet(.05)),                # searching: chest forward, arms away from the body
    b1_lost=P(hip=(0, 0, .91), feet=b1_feet(.05), lean=-.02, curl=.2, nod=.04, hands=two((.12, .44, 1.00), (.14, -.44, 1.02))),
    b1_fist=P(hip=(0, 0, .91), feet=b1_feet(.05), lean=.04, nod=.15, hands=two((.50, .22, .93), (.12, -.26, 1.90))),
    b1_look=P(hip=(-.05, 0, .89), lean=.34, curl=.6, nod=.46, hands=two((.34, .36, .72), (.46, -.26, .76)), feet=A.APART),        # bent over the water
    b1_touch=P(hip=(-.05, 0, .88), lean=.42, curl=.7, nod=.52, hands=two((.34, .36, .72), (.56, -.24, .66)), feet=A.APART),       # the gloved fingers go into the water
    b1_sunk=P(hip=(-.05, 0, .89), lean=.30, curl=1.0, nod=.62, hands=two((.30, .36, .74), (.36, -.30, .78)), feet=A.APART))
b1_fire, b1_catch = word("s2", "fire") - word("s2", None, -.1), word("s2", "catch") - word("s2", None, -.1)
def b1_seen(p, a, b, lie, off=0.):
    """a thing in the mirror: it comes up through the black water at second a and sinks back at b. Between them it trembles like every picture on water"""
    x, y, z, rx, ry, rz = p; low = (x, y, z - .75, rx, ry, rz); K = [(0, low), (a, low)]; t = a + .28; i = 0
    while t < b: K.append((round(t, 3), (x + .008 * math.sin(i * 2.1 + off), y + .006 * math.sin(i * 1.7 + off), z, rx, ry + 2.2 * math.sin(i * 1.9 + off), rz + 1.6 * math.sin(i * 2.6 + off)))); t += .26; i += 1
    return [*K, (b, K[-1][1]), (b + .30, low), (b + .34, AWAY + (0, 0, 0))]
b1_B = Matrix.Translation((.88, -.12, -.14)) @ RZ(math.radians(14)) @ RY(math.radians(-106))
def b1_on(o): v = b1_B @ Vector(o); return (v.x, v.y, v.z, 0, -106, 14)
# ---- b26
b26_F = dict(hip=(-.05, 0, .15), feet=[(.52, .14, 0), (.42, -.14, 0)])
b26_OUT = [(0, 1, -.35)] * 2
b26_DN = [(-.2, .9, -.6)] * 2
b26_HUG = [(.42, .06, .50), (.40, -.06, .49)]
POSES_1_ = dict(
    # he cries into his hands: folded, heaving, a breath in between
    b26_cry0=P(**b26_F, lean=.52, curl=1.2, nod=.55, hands=sym(.50, .075, .55), el=b26_OUT),
    b26_cry1=P(**b26_F, lean=.64, curl=1.7, nod=.64, hands=sym(.55, .075, .48), el=b26_OUT),
    b26_cry2=P(**b26_F, lean=.38, curl=.6, nod=.40, hands=sym(.45, .080, .66), el=b26_OUT),
    # he leans against her, one hand still over his eyes
    b26_side=P(**b26_F, lean=.26, side=.26, tilt=-.20, curl=.8, nod=.42, tw=.15, hands=[(.27, .13, .58), (.385, .10, .69)], el=b26_DN),
    b26_side1=P(**b26_F, lean=.35, side=.27, tilt=-.20, curl=1.3, nod=.52, tw=.15, hands=[(.27, .13, .57), (.45, .10, .62)], el=b26_DN),
    b26_up=P(**b26_F, lean=-.08, curl=-.4, nod=-.22, side=.04, hands=b26_HUG, el=b26_OUT),
    b26_quiet=P(**b26_F, lean=.08, curl=.3, nod=.02, side=.07, hands=b26_HUG, el=b26_OUT),
    # her hand on his back: up and down, then resting
    b26_back0=P(**b26_F, lean=.14, side=-.10, curl=.5, nod=.18, yaw=-.5, tw=-.25, hands=[(.27, .12, .58), (.39, -.287, .67)]),
    b26_back1=P(**b26_F, lean=.17, side=-.12, curl=.6, nod=.22, yaw=-.5, tw=-.25, hands=[(.27, .12, .58), (.33, -.287, .53)]),
    b26_backs=P(**b26_F, lean=.14, side=-.18, tilt=.15, curl=.5, nod=.20, yaw=-.4, tw=-.25, hands=[(.27, .12, .58), (.33, -.24, .63)]),
    b26_backs1=P(**b26_F, lean=.17, side=-.19, tilt=.15, curl=.6, nod=.24, yaw=-.4, tw=-.25, hands=[(.27, .12, .58), (.31, -.24, .54)]),
    b26_backq=P(**b26_F, lean=.08, side=-.09, curl=.3, nod=.05, yaw=-.4, tw=-.2, hands=[(.27, .12, .58), (.22, -.32, .56)]),
    # the cup
    b26_hold=P(**b26_F, lean=.18, curl=.6, nod=.30, hands=sym(.36, .105, .60), el=b26_DN),
    b26_smell=P(**b26_F, lean=.20, curl=.6, nod=.26, hands=sym(.37, .105, .65), el=b26_DN),
    b26_sip=P(**b26_F, lean=.02, curl=.3, nod=-.22, hands=sym(.205, .105, .78), el=b26_OUT),
    b26_burnt=P(hip=(-.07, 0, .15), feet=[(.52, .14, 0), (.42, -.14, 0)], lean=-.28, curl=-.4, nod=-.42, hands=[(.42, .13, .58), (-.02, -.02, .82)], el=b26_OUT),
    b26_fan0=P(**b26_F, lean=-.14, curl=.1, nod=-.12, hands=[(.42, .13, .57), (.13, -.03, .80)], el=b26_OUT),
    b26_fan1=P(**b26_F, lean=-.12, curl=.1, nod=-.08, hands=[(.42, .13, .57), (.21, -.20, .78)], el=b26_OUT),
    b26_look=P(**b26_F, lean=.14, curl=.6, nod=.42, hands=sym(.36, .105, .62), el=b26_DN),
    b26_tell=P(**b26_F, lean=-.04, side=.10, tw=.25, yaw=.8, curl=.2, nod=-.04, hands=sym(.37, .105, .60), el=b26_DN),
    # she sits beside him, turns, takes it, drinks
    b26_warm=P(**b26_F, lean=.14, curl=.6, nod=.08, hands=b26_HUG, el=b26_OUT),
    b26_jstart=P(**b26_F, lean=-.16, side=-.05, tw=-.20, yaw=-.6, curl=-.2, nod=-.10, hands=b26_HUG, el=b26_OUT),
    b26_jturn=P(**b26_F, lean=-.06, side=-.15, tw=-.45, yaw=-.9, curl=.2, nod=.12, hands=b26_HUG, el=b26_OUT),
    b26_lift=P(**b26_F, lean=.04, side=-.12, tw=-.40, yaw=-.3, curl=.2, nod=.05, hands=[(.27, -.24, .86), (.12, -.38, .86)], el=b26_DN),
    b26_reach=P(**b26_F, lean=.12, side=-.17, tw=-.55, yaw=-.5, curl=.3, nod=.25, hands=[(.11, -.50, .70), (-.11, -.50, .70)], el=[(0, .3, -1)] * 2),
    b26_bring=P(**b26_F, lean=.12, side=-.08, tw=-.20, curl=.4, nod=.25, hands=[(.34, .04, .68), (.29, -.17, .68)], el=b26_DN),
    b26_low=P(**b26_F, lean=.12, side=-.17, tilt=.12, curl=.5, nod=.12, hands=sym(.35, .105, .60), el=b26_DN),
    # his hands are empty, he looks at them, at her, and leans over
    b26_empty=P(**b26_F, lean=.12, curl=.4, nod=.34, hands=sym(.40, .17, .60), el=b26_DN),
    b26_turn=P(**b26_F, lean=.04, side=.10, tw=.35, yaw=.9, nod=-.02, hands=sym(.38, .17, .57), el=b26_DN),
    b26_lean=P(**b26_F, lean=.12, side=.25, tilt=-.15, tw=.08, curl=.5, nod=.08, hands=b26_HUG, el=b26_OUT))
BUSY_1_ = {"b26_cry0", "b26_cry1", "b26_cry2", "b26_side", "b26_side1", "b26_up", "b26_quiet", "b26_back0", "b26_back1", "b26_backs", "b26_backs1", "b26_backq", "b26_hold", "b26_smell", "b26_sip", "b26_burnt", "b26_fan0", "b26_fan1", "b26_look", "b26_tell", "b26_warm", "b26_jstart", "b26_jturn", "b26_lift", "b26_reach", "b26_bring", "b26_low", "b26_empty", "b26_turn", "b26_lean"}
def b26_on(x, y, deg, first, *K):
    """somebody who stays on one place: (second, pose, how long)"""
    return [(-1, first, x, y, deg)] + [(t, p, x, y, deg, d) for t, p, d in K]
def b26_during(a, b):
    """start time of an effect that also ends (snow and rain at the window have no end of their own)"""
    return type("b26_During", (float,), {"__rsub__": lambda s, o: -1. if o >= b else o - a})(a)
def b26_fall(kind, a, b, n): return dict(k="panefall", kind=kind, t=b26_during(a, b), dur=round(b - a, 2), n=n)
b26_CUP = TR((.035, 0, .045)) @ RZ(PI)
b26_CUPT = TR((.035, 0, .045)) @ RY(-.50) @ RZ(PI)
b26_CUPL = TR((.035, -.105, .045)) @ RZ(PI)
b26_CUPJ = TR((0, -.03, 0)) @ RZ(PI)
b26_Y, b26_J = (.22, -.40, 0), (-.14, -.02, -12)
b26_YB, b26_JB = (-.10, -.36, -6), (.30, .10, 0)
b26_CAM = ((-.95, -3.1, .95), (.0, -.25, .67), 42)
b26_END = ((1.50, -2.95, .96), (.15, -.18, .67), 46)
b26_KIT = dict(show=("drying", "caphook"), wrap=dict(Y=1, J=1), glove=dict(Y=0), hatoff=dict(J=1), size=dict(cup=1.4))
# ---- b25
b25_up = [(-.3, .35, 1.)] * 2
def b25_way(hand, keys, end=99, step=.066):
    """a hand travels through points of the WORLD: keys = [(second, (x, y, z)), ...]. Many short holds that melt into each other, so it moves evenly and really stays on what it holds"""
    o, t = [(-1 if keys[0][0] <= 0 else keys[0][0], end, hand, keys[0][1])], keys[0][0] + step
    while t < keys[-1][0] + step:
        i = max(j for j, k in enumerate(keys) if k[0] <= t); a, b = keys[i], keys[min(i + 1, len(keys) - 1)]; u = 0 if a is b else ss((t - a[0]) / (b[0] - a[0])); o.append((round(t, 3), end, hand, tuple(round(p + (q - p) * u, 4) for p, q in zip(a[1], b[1])))); t += step
    return o
def b25_pair(keys, w, **k): return b25_way("L", [(t, (x, w, z)) for t, x, z in keys], **k) + b25_way("R", [(t, (x, -w, z)) for t, x, z in keys], **k)
def b25_shiver(hand, p, d, t0, t1, per=.20):
    """the hand trembles around the point p, d = how far"""
    o, t, s = [], t0, 1
    while t < t1: o.append((round(t, 3), round(t, 3), hand, tuple(round(a + b * s, 4) for a, b in zip(p, d)))); t += per / 2 * (1 + .12 * s); s = -s
    return o
def b25_quake(t0, t1, z=0., h=.012): return [(round(t0 + .0667 * j, 3), z + h * (j % 2)) for j in range(int((t1 - t0) / .0667))]
def b25_ft(x): return [(.30 - x, .14, .10), (.30 - x, -.14, .12)]
b25_side = P(hip=(0, 0, .14), lean=1.46, curl=.8, nod=.30, yaw=1.0, feet=two((-.94, .09, .04), (-.90, .19, .07)), toe=(1.2, 1.2), hands=two((.44, .36, .06), (.38, .30, .16)), el=[(-.4, 1., .2), (-.4, -1., .3)])
b25_side1 = dict(b25_side, lean=1.30, curl=1.8, nod=.80, feet=two((-.88, .14, .04), (-.84, .25, .07)), hands=two((.36, .30, .08), (.32, .24, .18)))
b25_wat = dict(hip=(-.05, 0, .82), el=b25_up)
b25_hold = P(hip=(0, 0, .13), lean=1.42, nod=-.85, feet=sym(-.92, .12, .03), toe=(1.4, 1.4), hands=sym(.95, .10, .10), el=[(-.1, 1., -.05), (-.3, .7, .5)])
b25_push = P(hip=(-.05, 0, .82), lean=.40, curl=.3, nod=-.15, hands=sym(.56, .14, 1.16))
POSES_2_ = dict(
    # ---- Juno comes out of the hole, lies on her side and coughs
    b25_j0=P(hip=(0, 0, -.17), lean=.95, nod=-.45, hands=sym(.86, .18, .06), feet=sym(-.263, .10, -.90), el=b25_up), b25_j1=P(hip=(0, 0, .11), lean=1.30, nod=-.50, hands=sym(.60, .20, .06), feet=sym(-.684, .10, -.66), el=b25_up),
    b25_j2=P(hip=(0, 0, .12), lean=1.42, nod=-.40, hands=sym(.86, .18, .06), feet=sym(-.916, .11, .07), toe=(1.2, 1.2), el=b25_up), b25_side=b25_side, b25_side1=b25_side1,
    # ---- he
    b25_ya=dict(b25_push, feet=b25_ft(.06)), b25_yb=dict(b25_push, feet=b25_ft(.42)), b25_yc=dict(b25_push, feet=b25_ft(.00)), b25_yd=dict(b25_push, lean=.62, curl=.5, nod=.10, hands=sym(.57, .13, 1.06), feet=b25_ft(.55), el=[(-.25, 1., -.70)] * 2),      # elbows low and outwards: from here they can rise evenly, outside the body
    b25_yhang=P(**b25_wat, lean=.25, curl=.6, nod=.10, hands=sym(.55, .17, 1.45), feet=b25_ft(.60)), b25_yslip=P(**b25_wat, lean=.12, side=-.12, tilt=.20, nod=-.20, hands=two((.25, .22, .80), (.55, -.17, 1.60)), feet=b25_ft(.57)), b25_ysink=P(**b25_wat, lean=-.05, nod=-.50, hands=two((.15, .24, 1.0), (.36, -.14, 1.75)), feet=b25_ft(.50)),
    b25_ycome=P(**b25_wat, lean=.10, nod=.35, hands=two((.12, .24, .90), (.40, -.10, 1.70)), feet=b25_ft(.56)), b25_ygasp=P(**b25_wat, lean=.0, curl=-.4, nod=-.50, hands=two((.12, .24, .90), (.55, -.10, 1.50)), feet=b25_ft(.54)), b25_yweak=P(**b25_wat, lean=.20, curl=.6, nod=.12, tilt=.12, hands=two((.45, .24, 1.40), (.55, -.10, 1.40)), feet=b25_ft(.52)),
    # ---- Juno at the edge: one arm hangs over the rim into the water, then she draws back
    b25_reach=P(hip=(0, 0, .13), lean=1.40, nod=-.30, feet=sym(-.92, .14, .03), toe=(1.4, 1.4), hands=two((.77, .23, -.22), (.44, -.22, .07)), el=[(1., .25, .6), (-.3, .8, .5)]), b25_pull=dict(b25_hold, hip=(0, 0, .16), lean=1.30, nod=-.75, feet=two((-.86, .16, .03), (-.92, -.12, .03))), b25_hold=b25_hold, b25_bow=dict(b25_hold, nod=-.62, tilt=.10),
    # ---- on her back she lifts her head and turns it to him
    b25_look=P(hip=(0, 0, .13), lean=-1.10, side=-.24, curl=.6, nod=.40, tilt=.35, yaw=-.7, feet=sym(.80, .12, .02), hands=two((-.34, .44, .06), (-.10, -.36, .08)), el=[(-.6, .8, .1), (0, 1, .1)]))
BUSY_2_ = {"b25_j0", "b25_j1", "b25_j2", "b25_side", "b25_side1", "b25_ya", "b25_yb", "b25_yc", "b25_yd", "b25_yhang", "b25_yslip", "b25_ysink", "b25_ycome", "b25_ygasp", "b25_yweak", "b25_reach", "b25_pull", "b25_hold", "b25_bow", "b25_look"}
b25_JL = [(1.10, (.93, -.28, -.27)), (1.45, (.94, -.27, -.08)), (1.80, (.94, -.23, .12)), (2.20, (1.02, -.21, .15)), (2.60, (1.07, -.20, .11))]
b25_YR = [(.07, .07, -.05)] * 3 + [(.09, .08, -.05), (.09, .08, -.04)]
b25_JR = (1.20, -.09, .185)
b25_D = (.007, .003, .006)
b25_SNOW = [((1.93, -.10, .235), .35, (1.70, -.05, .03)), ((2.00, -.34, .235), .75, (2.20, -.62, .03)), ((1.86, -.72, .205), .20, (1.66, -.70, .03)), ((2.05, -.95, .190), .95, (2.24, -1.02, .03)), ((2.86, -.12, .225), .55, (3.10, -.06, .03)), ((2.92, -.36, .225), .15, (3.14, -.44, .03)), ((2.79, -.75, .195), .85, (2.58, -.80, .03)), ((2.98, -.92, .185), .45, (3.18, -.98, .03)),
            ((1.98, -.20, .235), .60, (1.74, -.22, .03)), ((1.91, -.42, .230), .10, (1.70, -.40, .03)), ((1.84, -.90, .195), .70, (1.68, -.98, .03)), ((2.04, -.70, .200), .30, (2.20, -.80, .03)), ((2.91, -.24, .225), .80, (3.10, -.26, .03)), ((2.84, -.44, .220), .40, (2.66, -.58, .03)), ((2.96, -.68, .195), .25, (3.16, -.70, .03)), ((2.80, -1.00, .180), .65, (2.62, -1.06, .03))]
def b25_lie(end=False): return {f"snowball{i + 1}": [(0, (*c, 150, 90, 40 * i))] if end else [(0, (*a, 0, 0, 40 * i))] + [(max(.01, t - .24) + .06 * j, (a[0] + .02 * (-1) ** j, a[1] + .01 * (-1) ** j, a[2] + .012 * (j % 2), 0, 0, 40 * i)) for j in range(4)] + [(t + .10, ((a[0] + c[0] * 2) / 3, (a[1] + c[1]) / 2, a[2] - .02, 60, 40, 40 * i)), (t + .22, (*c, 150, 90, 40 * i))] for i, (a, t, c) in enumerate(b25_SNOW)}
b25_size = {f"snowball{i + 1}": (.85, .60, .75, .50, .68)[i % 5] for i in range(16)}
b25_JOIN = (2.415, -.47, .08)
b25_SKY = (1.83, -.02, .74)
def b25_joined(t1): return dict(Y=[(-1, 99, "L", b25_JOIN)] + b25_shiver("L", b25_JOIN, (.012, .016, .010), 0, t1), J=[(-1, 99, "R", b25_JOIN)] + b25_shiver("R", b25_JOIN, (.012, .016, .010), 0, t1))
# ---- b9
b9_load = P(lean=.04, nod=.0, hands=two((.12, .50, .92), (.20, -.44, 1.46)), el=[(-.6, .8, -.3), (-.1, .5, -1.)], wr=(None, (.2, -.3, -1.1)), feet=A.APART)
b9_over = P(**_SW, lean=1.90, curl=1.0, nod=.25, hands=two((.60, .02, .30), (.50, -.16, .26)), feet=two((-.36, .09, .34), (-.30, -.09, .28)), toe=(1., 1.))
b9_over1 = P(**_SW, lean=1.90, curl=.9, nod=.18, hands=two((.64, .03, .32), (.46, -.15, .25)), feet=two((-.38, .09, .38), (-.28, -.09, .25)), toe=(1., 1.))
b9_overup = P(**_SW, lean=1.84, curl=.5, nod=-.30, hands=two((.62, .05, .46), (.54, -.15, .44)), feet=two((-.38, .09, .36), (-.32, -.09, .30)), toe=(1., 1.))
b9_back = P(**_SW, lean=.22, nod=.08, hands=sym(.53, .10, 1.00), feet=two((.24, .31, .50), (.24, -.31, .50)), toe=(.4, .4))
b9_under = P(**_SW, lean=1.50, curl=.5, nod=-.55, hands=two((.54, .15, .44), (.50, -.13, .42)), feet=two((-.72, .09, .74), (-.62, -.09, .52)), toe=(1., 1.))
b9_under1 = P(**_SW, lean=1.50, curl=.6, nod=-.48, hands=two((.48, .15, .43), (.56, -.13, .44)), feet=two((-.62, .09, .52), (-.72, -.09, .74)), toe=(1., 1.))
b9_shield = P(hip=(-.02, 0, .90), lean=.04, nod=-.32, hands=two((.27, .10, 1.62), (.08, -.22, .82)), feet=A.APART)
b9_lid0 = P(hip=(0, 0, .945), lean=-.02, nod=-.35, hands=sym(.20, .24, 1.89), feet=A.APART, toe=(.25, .25))
b9_lid1 = P(lean=.04, nod=-.12, hands=sym(.38, .24, 1.71), feet=A.APART)
b9_dust0 = P(lean=.04, nod=.24, hands=two((.33, .05, 1.10), (.33, -.05, 1.22)), feet=A.APART)
b9_dust1 = P(lean=.04, nod=.24, hands=two((.33, .05, 1.21), (.33, -.05, 1.10)), feet=A.APART)
b9_seetile = P(lean=.08, curl=.4, nod=.50, hands=two((.24, .16, .96), (.24, -.16, .96)), feet=A.APART)
b9_CLIPS = dict(b9_hang=_shk(b9_over, b9_over1, 1.05), b9_kick=_shk(b9_under, b9_under1, .84), b9_dust=_shk(b9_dust0, b9_dust1, .42))
b9_POSES = dict(b9_load=b9_load, b9_overup=b9_overup, b9_back=b9_back, b9_shield=b9_shield, b9_lid0=b9_lid0, b9_lid1=b9_lid1, b9_seetile=b9_seetile)
b9_PEOPLE = dict(b9_C=dict(trait="Crowd", name="C", col="#3f6470", face=False, size=.93), b9_D=dict(trait="Crowd", name="D", col="#96609c", face=False, size=.9))
b9_reg = [CAST.update(b9_PEOPLE), A.POSES.update(b9_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b9_CLIPS.items()}), A.CLIPS.update(b9_CLIPS), A.AIRY.update({"b9_overup", "b9_back", "b9_hang", "b9_kick"}), SMO.BUSY.update({*b9_POSES, *b9_CLIPS})]
b9_HOT = ("burning", "shopnight", -100, 100)
b9_DOORCAM = ((.62, -2.35, .70), (.02, 2.2, 1.22), 37)
def b9_burn(*more): return [dict(k="flames", t=0, at=(-2.2, 2.3, 1.1), n=9, w=.45, size=1.), dict(k="flames", t=0, at=(2.2, 2.3, 1.1), n=9, w=.45, size=1.), *more]
b9_T0, b9_T, b9_P0, b9_P1 = -.5, 4.1, (-.04, 3.42), (.35, -1.60)
def b9_ride(off, pose, then=None):
    """goes with him, and does something of his own when they stand"""
    return rider(b9_T0, b9_T, b9_P0, b9_P1, off, -90, pose) + ([(then[0], then[1], b9_P1[0] + off[0], b9_P1[1] + off[1], -90, .5)] if then else [])
def b9_bob(z, k=.84, h=.016):
    """whoever is carried goes up and down with every step of the one who carries"""
    D = math.dist(b9_P0, b9_P1); L = D / max(1, round(D / (min(.84, max(.46, D / b9_T / k * .497)) * k))); v = D / (b9_T - .22); return [(round(b9_T0 + .11 + (.13 + j / 2) * L / v, 3), z + h * (1 - 2 * (j % 2))) for j in range(int(2 * D / L))] + [(b9_T0 + b9_T + .15, z)]
b9_BOWL = lambda a: ("Y", "hangR", TR((.01, -.04, .065)) @ RZ(math.radians(a)))
b9_lift = lambda a, dy=0, dz=0: (4.4 * (1 - math.cos(math.radians(a))), 1.62 + dy, 2.58 + 4.4 * math.sin(math.radians(a)) + dz, 0, a, 0)
b9_X = 1.75
b9_EDGE = lambda y, z: ((b9_X - .22, y, z), (b9_X + .22, y, z))
# ---- b16
POSES_3_ = dict(
    b16_wait=P(lean=.04, curl=.3, nod=.30, hands=two((.07, .19, .80), (.08, -.20, .80)), feet=A.APART),                                       # looks down at the phone
    b16_take=P(hip=(-.12, 0, .80), lean=.76, curl=.5, nod=.12, hands=two((.12, .24, .74), (.58, -.09, .69)), feet=A.APART),                   # bends to the low table
    b16_ear=P(lean=.02, curl=.2, nod=.10, tilt=.10, hands=two((.07, .19, .80), (.10, -.29, 1.41)), feet=A.APART, el=[(-.95, .25, -.3), (-.1, .7, -.8)]),
    b16_still=P(lean=.05, curl=.5, nod=.24, tilt=.12, hands=two((.06, .19, .80), (.11, -.29, 1.40)), feet=A.APART, el=[(-.95, .25, -.3), (-.1, .7, -.8)]),
    b16_see=P(lean=.13, curl=.2, nod=-.04, hands=two((.12, .19, .82), (.14, -.20, .84)), feet=A.APART),                                      # leans forward: is that her?
    b16_w0=Q("sitfloor", lean=.18, nod=.42, hands=two((.36, .12, .50), (.35, -.09, .53))),
    b16_w1=Q("sitfloor", lean=.19, nod=.45, hands=two((.36, .12, .50), (.32, -.14, .51))),
    b16_up=Q("sitfloor", lean=.03, nod=-.20, hands=two((.36, .12, .50), (.34, -.12, .52))),                                                  # the head comes up: it is him
    b16_rise=P(hip=(-.05, 0, .62), lean=.48, nod=-.30, hands=sym(.36, .14, .56), feet=A.APART),                                              # half standing, the notebook in both hands
    b16_hear=P(hip=(-.06, 0, .60), lean=.52, curl=.4, nod=.38, hands=sym(.36, .14, .55), feet=A.APART),                                      # something under her feet: she looks down and does not dare to move
    b16_drop=P(hip=(-.04, 0, .56), lean=.30, nod=-.15, hands=sym(.34, .42, 1.18), feet=A.APART),                                             # nothing under her any more, both arms fly out
    b16_hello=P(lean=.0, nod=-.02, hands=two((.06, .20, .80), (.30, -.50, 1.58))),
    b16_held=P(lean=.02, nod=-.02, hands=two((.06, .20, .80), (.52, -.20, 1.44))),                                                          # the same lifted hand, seen from the side
    b16_reach=P(hip=(.04, 0, .90), lean=.26, nod=-.05, hands=two((.14, .24, .92), (.60, -.22, 1.34)), feet=A.STEP))
BUSY_3_ = {"b16_ear", "b16_still", "b16_hello", "b16_held", "b16_reach"}
FAST_3_ = {"b16_drop"}
b16_ring = [(round(.045 * i, 3), (.46 + (.004 if i % 2 else -.004), .36, .605, 3. * (-1) ** i)) for i in range(14)] + [(.63, (.46, .36, .605))]
b16_atear = TR((.02, .03, .13)) @ RX(-PI / 2) @ RZ(-PI / 2)
# ---- b14
def b14_R(a, rx=0.): return RY(a) @ RX(rx)
def b14_on(C, R, q): return Vector(C) + R.to_3x3() @ Vector(q)
def b14_grip(C, R, l=(-.04, .30, .01), r=(-.187, -.07, .01), dl=(.8, .3, -.3), dr=(.6, .5, -.3)): return [tuple(b14_on(C, R, q) - Vector(d).normalized() * .045) for q, d in ((l, dl), (r, dr))]
def b14_M(H, C, R): return TR(Vector(C) - (Vector(H[0]) + Vector(H[1])) / 2 - Vector((.025, 0, -.01))) @ R
def b14_ML(H, C, R, d=(.8, .3, -.3)): return TR(Vector(C) - Vector(H[0]) - Vector(d).normalized() * .035) @ R
def b14_move(H, x, y, z): return [(a + x, b + y, c + z) for a, b, c in H]
def b14_P(**k): return P(**{"hip": (0, 0, .885), "feet": [(.02, .15, 0), (-.02, -.15, 0)], **k})
b14_RJ = RZ(PI) @ b14_R(-.35, .32)
b14_CJ = (.758, 0, 1.263)
b14_HJ = b14_grip(b14_CJ, b14_RJ, (.17, -.20, 0), (.17, .20, 0), (1, 0, 0), (1, 0, 0))
b14_RT = b14_R(-.35, .32)
b14_CT = (.51, 0, 1.02)
b14_HT = b14_grip(b14_CT, b14_RT, (-.08, .30, 0), (-.08, -.30, 0), dr=(.8, -.3, -.3))
b14_RR = b14_R(-.75, .20)
b14_CR = (.50, 0, 1.13)
b14_HR = b14_grip(b14_CR, b14_RR)
b14_RL = b14_R(-.65, -.18)
b14_CL = (.49, .03, 1.18)
b14_HL = b14_grip(b14_CL, b14_RL, r=(-.190, -.075, .0))
b14_RF = b14_R(-.75, .35)
b14_CF = (.50, 0, 1.13)
b14_HF = b14_grip(b14_CF, b14_RF)
b14_HF1, b14_HF2, b14_HF3 = [b14_grip(b14_CF, b14_RF, r=q) for q in ((-.05, .0, .27), (-.03, -.29, .02), (-.03, .20, .05))]
b14_ATP = (-.84, -.10, 0)
b14_ZP = -.10
b14_RP = RY(math.radians(-5))
b14_CP = (.67, .10, 1.32)
b14_DP = dict(dl=(.8, .5, 0), dr=(.7, .7, 0))
b14_HP = b14_grip(b14_CP, b14_RP, (-.10, .30, .03), (-.171, -.085, .11), **b14_DP)
b14_HO = b14_grip(b14_CP, b14_RP, (-.10, .30, .03), (-.155, -.36, .11), **b14_DP)
b14_ELP = [(-.2, 1, -.1), (-.2, 1, -.1)]
b14_PAGE = (-.17, 0, 1.22, 0, -5, 0)
b14_RG0 = b14_R(-.6, .2)
b14_CG0 = (.48, .04, 1.12)
b14_HG0 = b14_grip(b14_CG0, b14_RG0, (-.15, .29, 0), (-.05, -.29, 0), dr=(.8, -.3, -.3))
b14_RG1 = RZ(PI) @ b14_R(-.6)
b14_CG1 = (.66, 0, .94)
b14_HG1 = b14_grip(b14_CG1, b14_RG1, (.15, -.29, 0), (.15, .29, 0))
b14_RG2 = b14_R(-.6)
b14_CG2 = (.60, 0, 1.179)
b14_HG2 = b14_grip(b14_CG2, b14_RG2, (-.05, .30, 0), (-.05, -.30, 0), dr=(.8, -.3, -.3))
POSES_4_ = dict(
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
BUSY_4_ = {"b14_hid", "b14_take", "b14_read", "b14_light", "b14_close", "b14_up", "b14_right", "b14_left", "b14_deep", "b14_lookher", "b14_page", "b14_pageoff", "b14_offer0", "b14_offer", "b14_wait", "b14_waitdown", "b14_back0", "b14_back1", "b14_shrug", "b14_give", "b14_jtake"}
def b14_seen(v, a, b=99.):
    """lies at v only between second a and second b"""
    return [(-1, (*v[:2], -50, *v[3:]))] * (a > 0) + ([(a - .002, (*v[:2], -50, *v[3:]))] if a > 0 else []) + [(max(a, 0), v)] + ([(b, v), (b + .002, (*v[:2], -50, *v[3:]))] if b < 90 else [])
b14_W = lambda C: (C[0] - .78, C[1], C[2] + .18)
b14_BOOK = (*b14_W(b14_CF), 20, -43, 0)
b14_SP = tuple(Vector(b14_W(b14_CF)) + b14_RF.to_3x3() @ Vector((0, 0, .022)))
b14_LEAF = lambda f: (*b14_SP, 20 + f, -43, 0)
def b14_flake(x, y, z, t, T=1.1): return [(t, (x + .05, y - .36, z + .10)), (t + T, (x, y, z))]
b14_ROWS = [(0, -.165, -.03, 45, -.28), (.35, -.165, -.03, 46, -.28), (1.45, -.080, -.115, 84, -.19), (1.90, -.080, -.115, 84, -.19), (2.24, -.112, -.115, 84, -.21), (2.68, -.112, -.115, 84, -.21), (3.02, -.150, -.115, 83, -.25), (3.48, -.150, -.115, 83, -.25), (3.80, -.188, -.112, 81, -.27), (4.02, -.188, -.112, 81, -.27), (4.42, -.246, -.105, 77, -.285), (4.92, -.249, -.104, 78, -.287)]
b14_FL = (("snowball1", -.318, -.105, 1.421), ("snowball2", -.298, -.072, 1.415), ("snowball3", -.337, -.142, 1.413), ("snowball5", -.330, -.074, 1.418))
b14_SIZE = dict(snowball1=.10, snowball2=.07, snowball3=.08, snowball4=.05, snowball5=.07)
# ---- b22
b22_SW = dict(hip=(0, 0, .92), toe=(1.3, 1.3))
b22_UP, b22_DN = two((-.74, .10, 1.08), (-.76, -.10, .80)), two((-.76, .10, .80), (-.74, -.10, 1.08))
b22_out = P(**b22_SW, lean=1.30, nod=-.85, hands=two((.10, .32, .86), (1.04, -.10, 1.08)), feet=b22_UP)
b22_out2 = P(**b22_SW, lean=1.30, nod=-.82, hands=two((.12, .32, .85), (1.04, -.08, 1.10)), feet=b22_UP)
b22_POSES = dict(
    b22_a=P(**b22_SW, lean=1.28, nod=-.85, hands=two((.86, .26, 1.14), (1.00, -.10, 1.07)), feet=b22_UP),                  # the left arm reaches forward
    b22_b=P(**b22_SW, lean=1.34, nod=-.88, hands=two((.02, .40, .84), (1.04, -.10, 1.10)), feet=b22_DN),                   # and has pulled him along
    b22_jerk=P(hip=(0, 0, .92), lean=.95, curl=-.2, nod=-.60, hands=two((.50, .24, 1.12), (.60, -.14, 1.22)), feet=two((-.60, .10, .72), (-.50, -.10, .56)), toe=(1.1, 1.1)),            # the hand snaps back
    b22_fold=P(hip=(0, 0, .92), lean=1.08, curl=1.5, nod=.55, hands=two((.38, -.02, .90), (.36, -.12, 1.00)), feet=two((-.10, .10, .38), (-.02, -.10, .32)), toe=(.9, .9)),             # bent double, the left hand round the right wrist
    b22_fold2=P(hip=(0, 0, .92), lean=1.13, curl=1.5, nod=.62, hands=two((.35, -.02, .92), (.33, -.12, 1.02)), feet=two((-.06, .10, .41), (.02, -.10, .35)), toe=(.9, .9)),
    b22_half=P(hip=(0, 0, .92), lean=1.12, curl=.5, nod=-.45, hands=two((.56, -.02, 1.02), (.70, -.13, 1.08)), feet=two((-.50, .10, .62), (-.44, -.10, .48)), toe=(1.1, 1.1)),          # the head comes up, the left hand pushes the right one forward
    b22_out=b22_out, b22_out2=b22_out2,
    b22_back=P(**b22_SW, lean=1.28, nod=-.82, hands=two((.12, .32, .86), (.98, -.10, 1.10)), feet=b22_DN),                 # takes a breath before the last bit
    b22_given=P(hip=(0, 0, .92), lean=.10, curl=.3, nod=.45, hands=two((.30, .20, .98), (.62, -.06, 1.24)), feet=two((-.12, .10, .12), (-.22, -.10, .20)), toe=(.9, .9)),              # she hangs in the water, the hand in front of her
    b22_given2=P(hip=(0, 0, .92), lean=.12, curl=.3, nod=.49, hands=two((.29, .21, .96), (.60, -.05, 1.20)), feet=two((-.16, .10, .14), (-.18, -.10, .18)), toe=(.9, .9)))
b22_reg = [A.POSES.update(b22_POSES), A.AIRY.update(b22_POSES), SMO.BUSY.update(b22_POSES)]
def b22_shake(p, q, t0, t1, x0, x1, per=.10):
    """small quick shaking between two poses while the body drifts from x0 to x1"""
    n = int(round((t1 - t0) / per)); return [(round(t0 + per * i, 3), (q, p)[i % 2], round(x0 + (x1 - x0) * (i + 1) / n, 3), 0, 0, per) for i in range(n)]
# ---- b5
def b5_keys(f, t0, t1): return [(round(t0 + j / 30, 4), tuple(round(q, 4) for q in f(t0 + j / 30))) for j in range(int(round((t1 - t0) * 30)) + 1)]
def b5_line(K, t):
    """straight from key to key"""
    if t <= K[0][0]: return K[0][1]
    for a, b in zip(K, K[1:]):
        if t <= b[0]: u = (t - a[0]) / (b[0] - a[0]); return tuple(p + (q - p) * u for p, q in zip(a[1], b[1]))
    return K[-1][1]
def b5_bee(i):
    a0, w, r, z, h = 2.4 * i, (3.1, -3.8, 2.6, -2.9, 4.2)[i % 5], .29 + .05 * (i % 4), .90 + .075 * (i % 7), .05 + .02 * (i % 3)
    def f(t): a = a0 + w * t + .5 * math.sin(3.3 * t + i); q = r + .05 * math.sin(7 * t + 2 * i); return (q * math.cos(a), .5 + q * math.sin(a), z + h * math.sin(5.1 * t + i) + .014 * math.sin(23 * t + i), 0, 20 * math.sin(9 * t), math.degrees(a) + 90)
    return b5_keys(f, 0, 2.0)
b5_V, b5_HIT, b5_BX = 2.75, .56, 2.46
def b5_bx(t): return b5_BX + b5_V * (t - b5_HIT)
def b5_bike(t):
    if t <= b5_HIT: return (b5_bx(t), b5_RY, 0, 0, 0, 0)
    u = t - b5_HIT; px = b5_BX + .336 + .17 * (1 - math.exp(-u * 16)); d = 34 * math.sin(math.pi * u / .50) if u < .50 else 7 * math.sin(math.pi * (u - .50) / .20) if u < .70 else 0; a = math.radians(d); s = ss((u - .72) / .42) + (.10 * math.exp(-(u - 1.14) * 9) * math.sin((u - 1.14) * 24) if u > 1.14 else 0); return (px - .336 * math.cos(a), b5_RY + .04 * s, .336 * math.sin(a), -20 * s, d, 5 * s)
def b5_bars(): return [(round(j / 15 - .2, 3), round(j / 15 - .2 + (.11 if j < 9 else .05), 3), h, (b5_bx(j / 15 - .2 + .02) + .216, b5_RY + y, .635)) for j in range(10) for h, y in (("L", .148), ("R", -.148))]
b5_RY = .64
b5_TOP = [dict(k="shards", t=.70, at=(x, .02 + .062 * i, 1.24 + .03 * (i % 2)), n=9, size=1.15, col=("#3d6c2e", "#335e27", "#457636")[i % 3], v=(0, 0, .02), floor=1.225 + .03 * (i % 2)) for i in range(7) for x in (3.06, 3.16, 3.28)]
b5_REST = (.30, 0, .15)
def b5_hitball(t):
    if t < .30: u = t / .30; return (-1.20 + 1.65 * u, 0, 1.16 + .10 * math.sin(math.pi * u) - .02 * u, 0, 700 * u, 0)
    if t < .66: u = t - .30; return (.45 + .012 * math.exp(-u * 9) * math.sin(u * 60), 0, 1.14 - .10 * (u / .36) ** 3, 0, 700 + 25 * (u / .36) ** 3, 0)      # it sticks to his forehead, then it slides
    u = t - .66; T = .425
    if u < T: return (.45 - .10 * u / T, 0, 1.04 - 4.9 * u * u, 0, 725 + 60 * u, 0)
    u -= T; B = .30
    if u < B: return (.35 - .04 * u / B, 0, .15 + 4.9 * u * (B - u), 0, 750 - 30 * u, 0)
    u -= B; return (.31 - .01 * min(1, u / .15), 0, .15 + max(0, 4.9 * u * (.12 - u)), 0, 741, 0)
def b5_way(t):
    """how far the ball has rolled"""
    return .5 * 2.3 * t * t if t < .65 else .486 + 1.495 * (t - .65)
def b5_at(d):
    """round his feet and then straight to the door"""
    x = b5_REST[0] + d; return x, -.40 * ss((x - .30) / .42) + .50 * ss((x - 1.0) / 3.0)
def b5_roll(t):
    d = b5_way(t); x, y = b5_at(d); x1, y1 = b5_at(d + .02); return (x, y, .15, 0, 741 + math.degrees(d / .15), math.degrees(math.atan2(y1 - y, x1 - x)))
def b5_look(z=.15): return [(round(.25 * j, 2), (*b5_at(b5_way(.25 * j)), z)) for j in range(18)]
b5_AP, b5_ST = [(.02, .19, 0), (-.02, -.19, 0)], [(.27, .10, 0), (-.27, -.10, 0)]
b5_EL = [(-.05, .12, -1.), (-.25, -.55, -.8)]
b5_TOE = [(-.16, .12, 0), (.515, .087, .02)]
POSES_5_ = dict(
    # ---- the apple and the bees
    b5_bite=P(lean=-.02, nod=.14, hands=[(.06, .20, .80), (.35, -.08, 1.46)], feet=b5_AP), b5_chew=P(lean=-.05, nod=-.08, hands=[(.10, .20, .86), (.37, -.20, 1.16)], feet=b5_AP),
    b5_str0=P(lean=.0, nod=.28, tilt=-.10, hands=[(.19, .04, 1.40), (.34, -.27, 1.06)], el=b5_EL, feet=b5_AP), b5_str1=P(lean=.02, nod=.36, tilt=-.04, hands=[(.21, -.10, 1.27), (.34, -.27, 1.06)], el=b5_EL, feet=b5_AP),
    b5_note0=P(lean=.06, curl=.4, nod=.42, hands=[(.32, .14, 1.02), (.36, -.02, 1.10)], feet=b5_AP), b5_note1=P(lean=.06, curl=.4, nod=.36, hands=[(.32, .14, 1.02), (.36, -.13, 1.12)], feet=b5_AP),
    # ---- the toe
    b5_stub=P(hip=(.10, 0, .88), lean=.08, hands=[(.26, .20, .88), (-.12, -.20, .84)], feet=b5_TOE), b5_down=P(hip=(.08, 0, .88), lean=.12, curl=.4, nod=.50, hands=[(.14, .25, .86), (.10, -.25, .86)], feet=b5_TOE),
    b5_flinch=P(hip=(-.04, 0, .88), lean=-.14, nod=-.05, hands=sym(.26, .32, 1.16), feet=[(-.14, .12, 0), (.16, -.12, 0)]), b5_see=P(lean=.10, curl=.3, nod=.28, tilt=.12, hands=sym(.12, .28, .90), feet=[(-.14, .12, 0), (.16, -.12, 0)]), b5_shrug=P(lean=-.03, tilt=-.16, nod=.12, hands=sym(.18, .44, 1.12), feet=[(-.14, .12, 0), (.16, -.12, 0)]),
    # ---- behind the hedge
    b5_peek=P(lean=.10, nod=.10, hands=sym(.39, .22, 1.20)), b5_peek1=P(lean=.14, nod=.34, yaw=.35, hands=sym(.39, .22, 1.20)), b5_peek2=P(lean=.06, nod=.16, yaw=.95, tilt=.12, hands=sym(.39, .22, 1.20)),
    # ---- the hall
    b5_still=P(hands=sym(.05, .19, .79)), b5_stilldown=P(nod=.34, hands=sym(.05, .19, .79)), b5_stare=P(hip=(.03, 0, .87), lean=.28, nod=-.12, hands=sym(.20, .27, .92), feet=b5_ST), b5_wait=P(lean=.04, hands=sym(.10, .22, .86), feet=b5_AP), b5_brr=P(hip=(-.08, 0, .82), lean=-.12, curl=.6, nod=.10, hands=sym(.24, .14, 1.42), feet=b5_AP), b5_hair=P(lean=-.04, nod=.0, hands=sym(.06, .30, 1.66), el=[(.1, 1., .1)] * 2, feet=b5_AP))
BUSY_5_ = {"b5_bite", "b5_chew", "b5_str0", "b5_str1", "b5_note0", "b5_note1", "b5_flinch", "b5_shrug", "b5_peek", "b5_peek1", "b5_peek2", "b5_stare", "b5_brr", "b5_hair"}
# ---- b21
b21_STROKE = [(0, (.96, .17, 1.13)), (.14, (.97, .17, 1.13)), (.28, (.86, .26, .84)), (.41, (.46, .31, .60)), (.53, (.02, .29, .70)), (.63, (-.10, .26, .84)), (.76, (.18, .26, .84)), (.88, (.62, .24, .93)), (1, (.96, .17, 1.13))]
def b21_line(K, x):
    for (a, p), (b, q) in zip(K, K[1:]):
        if x <= b: u = clamp((x - a) / (b - a)); return tuple(mix(m, n, u) for m, n in zip(p, q)) if isinstance(p, tuple) else mix(p, q, ss(u))
    return K[-1][1]
def b21_pull(ph):
    """left hand at the phase ph of a stroke, corners rounded"""
    Q_ = [b21_line(b21_STROKE, (ph + d) % 1) for d in (-.07, -.045, -.02, 0, .02, .045, .07)]; return tuple(sum(q[i] for q in Q_) / 7 for i in range(3))
def b21_leg(sy, down, D, toe, hip, lean):
    """foot of a stretched leg: down = degrees under the horizontal, D = hip to ankle"""
    a = math.radians(down); h = .75 * lean; x, z = hip[0] - .03 * math.sin(h) - D * math.cos(a), hip[2] - .03 * math.cos(h) - D * math.sin(a); c, s = math.cos(toe), math.sin(toe); return (x - .10 + .10 * c - .088 * s, sy * .085, z - .012 - .10 * s - .088 * c)
def b21_shake(t, k):
    """the hand trembles: two quick beats that never fall together"""
    return (.35 * k * math.sin(t * 31), k * math.sin(t * 43 + 1), k * (.75 * math.sin(t * 37) + .35 * math.sin(t * 23 + 2)))
def b21_swim(t, stroke, lean=1.15, reach=(.98, -.13, 1.14), k=.0, kick=1., yaw=0., nod=-.72, w=2.):
    """one moment: stroke = how many arm pulls so far, k = how much the right arm trembles (metres)"""
    ph = stroke % 1; f = 2 * PI * w * stroke; go = .06 * math.sin(2 * PI * (ph - .47)); q = b21_shake(t, k); hip = (go, 0, .92 + .012 * math.sin(f * 1.)); L = b21_pull(ph); m = 94 - math.degrees(lean); feet, toe = [], []
    for sy, o in ((1, 0.), (-1, PI)): g = f + o; tt = 2.05 + .22 * math.sin(g); toe.append(tt); feet.append(b21_leg(sy, m + 11 * kick * math.cos(g), .808 - .045 * kick * max(0., math.cos(g - 1.25 * PI)) ** 2, tt, hip, lean))
    return P(hip=hip, lean=lean + .025 * math.sin(f + .6), nod=nod - .05 * math.sin(2 * PI * ph), yaw=yaw, tw=.16 * math.sin(2 * PI * (ph + .30)) + .9 * q[2], curl=.12, feet=feet, toe=tuple(toe), hands=[(L[0] + go, L[1], L[2]), (reach[0] + go * .6 + q[0], reach[1] + q[1], reach[2] + q[2])], el=[(-.05, 1, .12), (-.15, .55 + 5 * q[2], -.8 + 5 * q[1])])
def b21_clip(fn, end=6.): return ("once", end + 1, [(i / 30, fn(i / 30 - 1), "l") for i in range(int(end * 30) + 31)])
def b21_f1(t): return b21_swim(t, .30 + t / 1.45, k=.008, reach=(.98, -.12, 1.15))
b21_AIM = [(0, .02), (.90, .03), (1.30, -.24), (1.60, -.17), (9, -.17)]
b21_K2 = [(0, .012), (.85, .012), (1.25, .040), (1.95, .034), (2.7, .052), (9, .052)]
def b21_f2(t): y = b21_line(b21_AIM, max(0, t)); return b21_swim(t, .15 + t / 1.5, k=b21_line(b21_K2, max(0, t)), reach=(.98 - .1 * abs(y), y, 1.14 + .03 * math.sin(t * 1.7)), yaw=1.3 * y, kick=1.05)
def b21_f3(t): return b21_swim(t, .05 + t / 1.6 - .012 * max(0, t) ** 2, k=b21_line([(0, .030), (2.2, .014), (3.4, .030), (9, .030)], max(0, t)), reach=(.98, -.12, 1.14), yaw=.35 * math.sin(max(0, t) * 1.5) * ss((t - .3) / 1.) * (1 - ss((t - 3.2) / .8)), kick=.95)
def b21_f4(t):
    """he hangs in the water and looks back; the light goes; the hand pulls him round and forward"""
    e, o = ss((t - 1.50) / .80), ss((t - 1.20) / .30) * (1 - ss((t - 1.6) / .4)); w = ss((t - .10) / .60) * (1 - ss((t - 1.18) / .32)); s = math.sin(t * 4.2); q = b21_shake(t, mix(.006, .026, e)); lean = mix(.06, .85, e) + .10 * o + .10 * w; g = lambda a, b: tuple(mix(m, n, e) for m, n in zip(a, b))      # w: he reaches back for the light, too late
    L, R = g((.04, .43 + .03 * s, .92 + .05 * s), (.16, .34, .92)), g((.36 + .12 * w, -.32 - .08 * w, 1.14 + .46 * w - .10 * o), (.90, -.10, 1.20))
    return P(hip=(0, 0, .92 + .015 * s), lean=lean, curl=.2 + .5 * o, nod=mix(-.16, -.30, e) + .28 * o, yaw=0., hands=[L, tuple(a + b for a, b in zip(R, q))], el=[(-.9, .4, -.2), (-.2, .6, -.8)], feet=[g((-.12 + .15 * s, .10, .17), (-.72 + .06 * s, .10, .36)), g((-.10 - .15 * s, -.10, .14), (-.62 - .06 * s, -.10, .22))], toe=(1., 1.))
b21_CLIPS = dict(b21_col=b21_clip(b21_f1), b21_shk=b21_clip(b21_f2), b21_drk=b21_clip(b21_f3), b21_cls=b21_clip(b21_f4))
b21_reg = [A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b21_CLIPS.items()}), A.CLIPS.update(b21_CLIPS), A.AIRY.update(b21_CLIPS), SMO.BUSY.update(b21_CLIPS)]
def b21_way(clip, *K):
    """the same movement goes on through all keys, only the way changes: (second, x, y, degrees, seconds). Cut into pieces of a tenth of a second: on a long piece the engine lets the feet stay behind the body"""
    o, a = [(K[0][0], clip, *K[0][1:4])], K[0][1:4]
    for t, x, y, d, T in K[1:]:
        n = max(1, round(T / .1))
        for i in range(n): u = (i + 1) / n; q = round(t + T * i / n, 4); o.append((q, f"{clip}@1+{q - K[0][0]:.4f}", mix(a[0], x, u), mix(a[1], y, u), mix(a[2], d, ss(u)), T / n))
        a = (x, y, d)
    return o
def b21_nearer(cam, by, shift, t0, t1):
    """a camera that goes along and comes closer to a point beside its target between the seconds t0 and t1"""
    def f(c, tr): p, a, l, r = cam["fn"](c, tr); e = glide((tr - t0) / (t1 - t0), .4, .5); b = a + V3(shift); return p.lerp(b, by * e) , a.lerp(b, e), l, r
    return dict(cam, fn=f)
def b21_round(why, a0, a1, r0, r1, h, lens, up):
    """once round him; up = how much higher the camera is while it passes in front of the hand"""
    def f(c, tr): e = glide(tr / c["dur"], .25, .35); d = mix(a0, a1, e); a = math.radians(d); p = point(c, "Y", tr, h); r = mix(r0, r1, e); return p + V3((math.sin(a) * r, -math.cos(a) * r, .05 + up * math.exp(-((d - 95) / 55) ** 2))), p, lens, 0.
    return dict(orbit("Y", why, a0, a1), fn=f)
# ---- b13
def b13_way(hand, keys, end, step=.0334):
    """a hand travels through points of the WORLD: keys = [(second, (x, y, z)), ...]; every hold is short and melts into the next one"""
    o, t = [], keys[0][0]
    while t <= keys[-1][0]:
        i = max(j for j, k in enumerate(keys) if k[0] <= t + 1e-6); a, b = keys[i], keys[min(i + 1, len(keys) - 1)]; u = 0 if a is b else ss((t - a[0]) / (b[0] - a[0])); o.append((round(t, 3), round(min(end, t + .12), 3), hand, tuple(round(p + (q - p) * u, 4) for p, q in zip(a[1], b[1])))); t += step
    return o
def b13_shiver(hand, p, d, t0, t1):
    o, t, s = [], t0, 1
    while t < t1: o.append((round(t, 3), round(t + .12, 3), hand, tuple(round(a + b * s, 4) for a, b in zip(p, d)))); t += .085 + .015 * s; s = -s
    return o
b13_X = 1.2
b13_h = lambda x, y, z: (b13_X + x, y, z)
b13_HANG = b13_h(.09, -.21, .80)
b13_JERK = [(0, b13_HANG), (.32, b13_HANG), (.39, b13_h(.21, -.26, .94)), (.48, b13_h(.10, -.23, .84)), (.55, b13_h(.18, -.26, .91)), (.70, b13_HANG), (.94, b13_HANG), (1.01, b13_h(.29, -.25, 1.05)), (1.10, b13_h(.12, -.25, .88)), (1.17, b13_h(.24, -.25, 1.00)), (1.27, b13_h(.13, -.24, .88)), (1.36, b13_h(.18, -.20, .92))]
b13_RH, b13_LH = (.23, -.26, .97), (.29, -.09, 1.04)                      # the glove stays on its side with the elbow behind the back, the bare hand comes to it from behind
b13_EL = [(-.1, .8, -.6), (-.95, .25, -.3)]                               # y plus = outwards for both arms
b13_row = lambda: dict(A=[st("y_bowu", -.10, 1.2, 0)], B=[st("y_bowu", 1.78, 1.60, 0)])
b13_umb = lambda: dict(umbrella1=[(0, ("A", "hangR"))], umbrella2=[(0, ("B", "hangR"))])
POSES_6_ = dict(
    b13_walk=P(lean=.02, nod=.12), b13_down=P(lean=.04, curl=.4, nod=.40, hands=[(.08, .19, .80), (.09, -.21, .80)]),
    b13_sleeve=P(lean=.0, nod=.22, hands=[(.40, .10, 1.36), (.09, -.21, .80)], el=[(-.1, .9, -.4), (-.9, -.3, -.3)]), b13_watch=P(lean=.05, curl=.4, nod=.52, yaw=-.12, tw=-.12, hands=[(.34, -.12, 1.25), (.09, -.21, .80)], el=[(-.1, .9, -.4), (-.9, -.3, -.3)]),
    b13_bow=P(lean=.04, curl=.8, nod=.55, hands=[(.18, .06, .92), (.18, -.06, .94)]), b13_turn=P(lean=.02, curl=.3, nod=.24, yaw=-.45, tw=-.15, hands=[(.18, .06, .92), (.18, -.06, .94)]), b13_turn1=P(lean=.15, curl=.3, nod=.36, yaw=-.45, tw=-.15, hands=[(.18, .06, .96), (.18, -.06, .98)]),
    b13_hold=P(lean=.07, curl=.6, nod=.45, tw=-.10, hands=[b13_LH, b13_RH], el=b13_EL), b13_hold1=P(hip=(-.02, 0, .91), lean=.11, curl=.8, nod=.52, tw=-.10, hands=[b13_LH, b13_RH], el=b13_EL),
    b13_push=P(lean=.06, curl=.7, nod=.38, hands=[(.24, .06, 1.36), (.22, -.08, 1.22)], el=[(.0, .8, -.6), (-.2, -.7, -.7)]), b13_hide=P(lean=.0, curl=.5, nod=.10, hands=[(.21, .05, 1.30), (.17, -.03, 1.29)], el=[(.0, .8, -.6), (-.2, -.7, -.7)]),
    b13_peer=P(lean=-.03, curl=.4, nod=.04, yaw=-1.05, tw=-.35, hands=[(.21, .03, 1.30), (.17, -.03, 1.29)], el=[(.0, .8, -.6), (-.2, -.7, -.7)]), b13_calm=P(lean=.02, curl=.4, nod=.16, yaw=-.55, tw=-.15, hands=[(.09, .19, .81), (.17, -.03, 1.28)], el=[(-.9, .3, -.3), (-.2, -.7, -.7)]))
BUSY_6_ = {"b13_sleeve", "b13_watch", "b13_bow", "b13_turn", "b13_turn1", "b13_hold", "b13_hold1", "b13_push", "b13_hide", "b13_peer", "b13_calm"}
# ---- b17
b17_K = dict(feet=sym(-.46, .11, .03), toe=(1.2, 1.2))
b17_E = [(-.3, .9, .2)] * 2
b17_POSES = dict(
    # one breath, then the weight goes back and down before he runs
    b17_gasp=P(lean=-.07, curl=-.5, nod=-.12, hands=[(.02, .24, .90), (.20, -.27, 1.24)]),
    b17_load=P(hip=(-.05, 0, .84), lean=.17, curl=.2, nod=-.08, hands=[(.16, .22, .92), (-.10, -.25, .88)]),
    # one fist
    b17_fist=P(**b17_K, hip=(-.10, 0, .47), lean=-.12, curl=-.3, nod=.25, tw=-.35, hands=[(.28, .24, .62), (-.02, -.24, 1.50)]),
    b17_in=P(**b17_K, hip=(-.08, 0, .42), lean=1.24, curl=.3, nod=-.25, tw=.20, hands=[(.10, .30, .07), (.68, -.10, -.03)], el=b17_E),
    b17_in1=P(**b17_K, hip=(-.08, 0, .41), lean=1.28, curl=.5, nod=-.05, tw=.20, hands=[(.10, .30, .07), (.62, -.32, -.07)], el=b17_E),
    b17_in2=P(**b17_K, hip=(-.07, 0, .41), lean=1.30, curl=.5, nod=-.10, tw=.25, hands=[(.10, .30, .07), (.68, .10, -.08)], el=b17_E),
    # both fists, harder
    b17_both=P(**b17_K, hip=(-.10, 0, .48), lean=-.18, curl=-.5, nod=.25, hands=sym(-.02, .13, 1.52)),
    b17_down=P(**b17_K, hip=(-.07, 0, .41), lean=1.28, curl=.3, nod=-.25, hands=sym(.68, .11, -.04), el=b17_E),
    b17_wide=P(**b17_K, hip=(-.07, 0, .39), lean=1.34, curl=.5, nod=-.05, hands=sym(.60, .32, -.08), el=b17_E),
    # to the shoulders in the water, then up with nothing in the hands
    b17_deep=P(**b17_K, hip=(-.06, 0, .33), lean=1.46, curl=.3, nod=-.30, hands=[(.70, .10, -.16), (.72, -.22, -.16)], el=b17_E),
    b17_deep1=P(**b17_K, hip=(-.06, 0, .33), lean=1.48, curl=.4, nod=-.25, hands=[(.58, .38, -.14), (.60, -.36, -.14)], el=b17_E),
    b17_empty=P(**b17_K, hip=(-.12, 0, .46), lean=.34, curl=.6, nod=.36, hands=[(.48, .31, .54), (.50, -.29, .56)], el=[(-.2, .8, -.6)] * 2))
b17_reg = [A.POSES.update(b17_POSES), A.LOW.update(k for k in b17_POSES if k not in ("b17_gasp", "b17_load")), SMO.BUSY.update(k for k in b17_POSES if k != "b17_load"), A.FAST.update(("b17_in", "b17_down"))]
def b17_on(x, y, deg, first, *K):
    """somebody who stays on one place: (second, pose, how long)"""
    return [(-1, first, x, y, deg)] + [(t, p, x, y, deg, d) for t, p, d in K]
def b17_break(t, at, k, n=16):
    """the ice gives way: pieces fly up, water after them"""
    return [dict(k="shards", t=t, at=(at[0], at[1], .04), n=n, size=1.35 * k, col="#cfeaf8", v=(.5, 0, 3.1)), dict(k="splash", t=t + .03, at=(at[0], at[1], -.08), size=.85 * k)]
# ---- b7
b7_DN = [(-.15, .30, -1.)] * 2
b7_BACK = (-.7, .7, .1)
def b7_ring(a, lean=.17): return P(lean=lean + .025 * math.cos(a), curl=.7, nod=.34, hands=two((-.14, .10, .97), (.575 + .065 * math.cos(a), -.03 + .065 * math.sin(a), 1.11)), el=[b7_BACK, (-.5, .5, -.8)], feet=A.APART)
b7_reach = dict(b7_ring(0), lean=.24, nod=.40, hands=two((.30, .145, .84), (.64, -.03, 1.11)), el=[(-.5, .6, -.6), (-.5, .5, -.8)])
b7_smell = dict(b7_ring(0), lean=.08, nod=.30, hands=two((.40, .06, 1.34), (.60, -.05, 1.10)), el=[(-.1, .5, -1.), (-.5, .5, -.8)])
b7_ft = lambda a, b: [(.36 + a, .10, .10), (.36 + b, -.10, .10)]
b7_wait0 = P(hip=(0, 0, .56), feet=b7_ft(.10, -.10), lean=.22, curl=.5, nod=.10, hands=sym(.52, .09, 1.01), el=b7_DN)
b7_wait1 = P(hip=(0, 0, .56), feet=b7_ft(-.10, .10), lean=.25, curl=.6, nod=.12, hands=sym(.52, .09, 1.01), el=b7_DN)
b7_bored = P(hip=(0, 0, .56), feet=b7_ft(.02, -.02), lean=.40, curl=1.1, nod=.30, side=-.08, tilt=-.22, hands=two((.62, .07, 1.0), (.58, -.10, 1.01)), el=b7_DN)
b7_there = P(hip=(0, 0, .56), feet=b7_ft(.0, .04), lean=.04, curl=.0, nod=-.05, hands=sym(.46, .15, 1.01), el=b7_DN)
b7_hold_out = P(hip=(-.08, 0, .84), lean=.42, curl=.6, nod=.30, hands=sym(.54, .075, .93), el=b7_DN, feet=A.STEP)
b7_letgo = P(hip=(-.06, 0, .86), lean=.34, curl=.6, nod=.28, hands=sym(.44, .20, .94), el=b7_DN, feet=A.STEP)
b7_empty = P(hip=(-.04, 0, .89), lean=.14, curl=.6, nod=.26, hands=sym(.20, .27, .97), el=b7_DN, feet=A.STEP)
b7_want = P(**_SK, lean=.02, curl=.2, nod=-.08, hands=sym(.36, .14, 1.02), el=b7_DN)
b7_take = P(**_SK, lean=.14, tw=.15, nod=-.02, hands=two((.42, .26, 1.17), (.48, .12, 1.17)), el=b7_DN)
b7_mine = P(**_SK, lean=.05, curl=.4, nod=.28, hands=sym(.50, .07, 1.02), el=b7_DN)
b7_cup0 = P(**_SK, lean=.06, curl=.4, nod=.26, hands=sym(.50, .07, 1.02), el=b7_DN)
b7_cup1 = P(**_SK, lean=.13, curl=.7, nod=.42, hands=sym(.48, .065, 1.02), el=b7_DN)
b7_cheek = P(**_SK, lean=.04, curl=.3, nod=.10, tilt=-.20, hands=two((.31, -.08, 1.10), (.30, -.22, 1.09)), el=b7_DN)
b7_cheek1 = P(**_SK, lean=.05, curl=.5, nod=.24, tilt=-.34, side=-.05, hands=two((.30, -.09, 1.12), (.29, -.23, 1.11)), el=b7_DN)
b7_peek = P(**_SK, lean=.10, side=-.24, tw=-.22, curl=.1, nod=-.04, yaw=-.2, hands=sym(.49, .07, 1.02), el=b7_DN)
b7_gcup = P(**_SK, lean=.12, curl=.7, nod=.30, hands=sym(.37, .07, .92), el=b7_DN)
b7_gin = P(**_SK, lean=-.03, curl=-.1, nod=.02, hands=sym(.34, .07, 1.00), el=b7_DN)
b7_gsink = P(**_SK, lean=.17, curl=1.2, nod=.34, tilt=.08, hands=sym(.35, .065, .90), el=b7_DN)
b7_gback = P(hip=(.02, 0, .56), feet=A.SEAT, lean=-.17, curl=.0, nod=-.06, hands=sym(.27, .07, .94), el=b7_DN)
b7_nod0 = P(**_SK, lean=-.05, curl=.0, nod=-.15, hands=sym(.53, .07, 1.02), el=b7_DN)
b7_nod1 = P(**_SK, lean=.25, curl=.9, nod=.60, hands=sym(.56, .07, 1.02), el=b7_DN)
b7_sip = P(**_SK, lean=-.04, curl=.0, nod=-.16, hands=sym(.33, .07, 1.14), el=b7_DN)
b7_sip1 = P(**_SK, lean=-.08, curl=.0, nod=-.26, hands=sym(.31, .07, 1.17), el=b7_DN)
b7_turn0 = P(**_SK, lean=.10, curl=.5, nod=.38, hands=sym(.40, .17, .98), el=b7_DN)
b7_turn1 = P(**_SK, lean=.12, curl=.5, nod=.42, hands=two((.42, .10, 1.06), (.38, -.20, .92)), el=b7_DN)
b7_write0 = P(**_SK, lean=.17, curl=.7, nod=.46, hands=two((.40, .22, .90), (.42, -.10, 1.00)), el=b7_DN)
b7_write1 = P(**_SK, lean=.17, curl=.7, nod=.46, hands=two((.40, .22, .90), (.45, -.02, 1.01)), el=b7_DN)
b7_up = P(**_SK, lean=.05, curl=.2, nod=-.12, hands=two((.40, .22, .90), (.40, -.12, 1.02)), el=b7_DN)
b7_wash0 = P(lean=.24, curl=.7, nod=.40, hands=two((.40, .12, 1.02), (.46, -.10, 1.04)), feet=A.APART)
b7_wash1 = P(lean=.24, curl=.7, nod=.40, hands=two((.44, .08, 1.04), (.38, -.06, 1.02)), feet=A.APART)
b7_CLIPS = dict(b7_stir=("loop", 1.8, [(1.8 * i / 8, b7_ring(-PI * i / 4), "l") for i in range(9)]), b7_wait=_shk(b7_wait0, b7_wait1, 1.1), b7_write=_shk(b7_write0, b7_write1, .30), b7_nodding=_shk(b7_nod0, b7_nod1, .40), b7_wash=_shk(b7_wash0, b7_wash1, .8))
b7_POSES = dict(b7_reach=b7_reach, b7_smell=b7_smell, b7_bored=b7_bored, b7_there=b7_there, b7_hold_out=b7_hold_out, b7_letgo=b7_letgo, b7_empty=b7_empty, b7_want=b7_want, b7_take=b7_take, b7_mine=b7_mine, b7_cup0=b7_cup0, b7_cup1=b7_cup1, b7_cheek=b7_cheek, b7_cheek1=b7_cheek1, b7_peek=b7_peek, b7_gcup=b7_gcup, b7_gin=b7_gin, b7_gsink=b7_gsink, b7_gback=b7_gback, b7_nod0=b7_nod0, b7_nod1=b7_nod1, b7_sip=b7_sip, b7_sip1=b7_sip1, b7_turn0=b7_turn0, b7_turn1=b7_turn1, b7_up=b7_up)
b7_reg = [A.POSES.update(b7_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b7_CLIPS.items()}), A.CLIPS.update(b7_CLIPS), SMO.BUSY.update({*b7_POSES, *b7_CLIPS})]
b7_CUP = TR((0, 0, .045))
b7_GRIP = dict(YK="grip")
b7_CHAIR = (-2.0, 1.12, 222.6)
# ---- b3
def b3_P(**k): return P(**{"hip": (0, 0, .885), "feet": [(.02, .15, 0), (-.02, -.15, 0)], **k})
b3_BED = (0, 2.02, 180)
b3_CHAIR = (1.42, 1.35, 180)
b3_TABLE = (-1.0, 1.15, 215)
b3_BREAD = (-1.42, .87, .782, 0, 0, 30)
b3_KNEEL = (.98, -.10, 180)
def b3_win(x, z): return (-x / .66, -(2.315 - 2.02) / .66, (z - .50) / .66)
b3_LIE = dict(hip=(0, 0, .13), lean=-1.50, el=[(0, 1, .5), (.2, -.6, -.5)])
b3_LEG = dict(hip=(.02, -.03, .86), feet=[(.16, -.03, 0), (.0, -.10, 0)], el=[(-.35, 1, 0), (-.3, -.4, -.8)])
b3_PLATE = (.58, -.10, 1.15)
b3_SIT = dict(hip=(-.05, 0, .15), feet=[(.34, .24, 0), (.30, .06, 0)])
b3_KN = dict(hip=(-.05, 0, .48), feet=[(.27, .11, 0), (-.42, -.11, .02)], toe=(0, .9))
POSES_7_ = dict(
    # ---- the stove hurts
    b3_high=b3_P(lean=.08, nod=.16, hands=[(.10, .20, .92), (.44, -.12, 1.44)]),
    b3_near=b3_P(lean=.17, nod=.24, hands=[(.10, .20, .92), (.58, -.09, 1.235)]),
    b3_peek=b3_P(lean=.24, curl=.3, nod=.30, hands=[(.14, .20, .96), (.61, -.08, 1.215)]),
    b3_snap=b3_P(hip=(-.10, 0, .82), lean=-.16, nod=-.22, hands=[(.26, .28, 1.24), (.24, -.22, 1.56)]),
    b3_clutch=b3_P(hip=(-.12, 0, .76), lean=.52, curl=1.3, nod=.50, hands=[(.25, .04, .98), (.26, -.05, 1.03)]),
    b3_rock=b3_P(hip=(-.12, 0, .80), lean=.36, curl=1.0, nod=.28, tilt=.10, hands=[(.22, .04, 1.05), (.23, -.05, 1.10)]),
    b3_stamp=b3_P(hip=(-.08, .04, .82), lean=.46, curl=1.2, nod=.44, tilt=-.10, feet=[(.02, .15, 0), (.06, -.13, .16)], hands=[(.24, .04, 1.00), (.25, -.05, 1.05)]),
    # ---- the bucket
    b3_dip=b3_P(**b3_SIT, lean=.24, curl=.9, nod=.42, hands=[(.18, .20, .40), (.44, -.36, .31)]),
    b3_dip2=b3_P(**b3_SIT, lean=.32, curl=1.1, nod=.52, hands=[(.20, .18, .42), (.46, -.34, .29)]),
    b3_dipup=b3_P(**b3_SIT, lean=.16, curl=.6, nod=-.06, tilt=.14, hands=[(.18, .20, .40), (.44, -.37, .31)]),
    b3_gkneel=b3_P(**b3_KN, lean=.34, curl=.5, nod=.24, hands=[(.25, .17, .60), (.22, -.14, .60)]),
    b3_ghand=b3_P(**b3_KN, lean=.60, curl=.5, nod=.14, el=[(-.4, 1, .1), (-.4, -1, -.2)], hands=[(.57, .235, .44), (.24, -.14, .58)]),
    b3_gpat=b3_P(**b3_KN, lean=.56, curl=.5, nod=.20, el=[(-.4, 1, .1), (-.4, -1, -.2)], hands=[(.56, .245, .50), (.24, -.14, .58)]),
    # ---- the night
    b3_night=b3_P(**b3_LIE, feet=[(.78, .12, .02), (.62, -.10, .02)], yaw=-.75, nod=.10, hands=[(-.22, .10, .30), b3_win(.20, .90)]),
    b3_night2=b3_P(**b3_LIE, feet=[(.74, .13, .02), (.66, -.10, .02)], yaw=-.55, nod=.16, hands=[(-.21, .09, .32), b3_win(.20, .895)]),
    b3_slide=b3_P(**b3_LIE, feet=[(.76, .12, .02), (.64, -.10, .02)], yaw=-.85, nod=.14, hands=[(-.22, .10, .30), b3_win(.205, .785)]),
    b3_doze=P(hip=(0, 0, .56), feet=[(.40, .11, 0), (.40, -.11, 0)], lean=.10, curl=.9, nod=.58, hands=[(.31, .17, .71), (.43, -.28, .885)]),
    b3_doze2=P(hip=(0, 0, .56), feet=[(.40, .11, 0), (.40, -.11, 0)], lean=.16, curl=1.2, nod=.80, tilt=.12, hands=[(.31, .17, .71), (.43, -.28, .885)]),
    # ---- the morning
    b3_lean=b3_P(**b3_LEG, lean=.12, side=.08, nod=.06, yaw=.15, hands=[(.03, .17, .98), b3_PLATE]),
    b3_leanlow=b3_P(**b3_LEG, lean=.19, side=.08, nod=.12, yaw=.10, hands=[(.03, .17, .98), b3_PLATE]),
    b3_leanlook=b3_P(**b3_LEG, lean=.10, side=.08, nod=-.06, yaw=1.15, tw=.25, hands=[(.03, .17, .98), b3_PLATE]),
    b3_ask=b3_P(**{**b3_LEG, "el": [(-.3, .8, -.5), (-.3, -.4, -.8)]}, lean=.06, side=.08, nod=-.12, yaw=1.15, tw=.30, hands=[(.10, .46, 1.22), b3_PLATE]),
    b3_slice0=b3_P(lean=.16, curl=.5, nod=.36, hands=[(.42, .11, .88), (.40, -.08, 1.02)]),
    b3_slice1=b3_P(lean=.20, curl=.6, nod=.40, hands=[(.42, .11, .88), (.47, -.06, .90)]),
    b3_gturn=b3_P(lean=.03, curl=.3, nod=.05, hands=[(.18, .20, .98), (.22, -.18, 1.02)]),
    b3_gshock=b3_P(hip=(-.08, 0, .84), lean=-.18, nod=-.05, hands=[(.26, .32, 1.34), (.28, -.32, 1.38)]),
    b3_greach=b3_P(hip=(0, 0, .85), lean=.36, nod=.10, hands=[(.30, .24, 1.08), (.56, -.04, 1.12)], feet=[(.24, .10, 0), (-.24, -.10, 0)]),
    b3_ggrab=b3_P(hip=(.02, 0, .84), lean=.42, nod=.16, hands=[(.60, .16, .97), (.60, -.16, .97)], feet=[(.24, .10, 0), (-.24, -.10, 0)]),
    b3_glift=b3_P(hip=(-.08, 0, .85), lean=-.12, nod=.06, hands=[(.40, .17, 1.24), (.40, -.17, 1.24)], feet=[(.22, .14, 0), (-.18, -.14, 0)]),
    b3_gsee=b3_P(hip=(-.07, 0, .85), lean=-.10, curl=.2, nod=.22, tilt=.12, hands=[(.40, .17, 1.23), (.40, -.17, 1.23)], feet=[(.22, .14, 0), (-.18, -.14, 0)]),
    b3_kick=b3_P(hip=(0, 0, .88), lean=.10, curl=.5, nod=-.10, hands=[(.16, .44, 1.20), (.34, -.34, 1.30)], feet=[(.26, .09, .26), (-.16, -.09, .10)], toe=(.6, .8)),
    b3_dangle=b3_P(hip=(0, 0, .88), lean=.20, curl=.7, nod=.36, hands=[(.08, .30, .92), (.40, -.10, 1.24)], feet=[(-.06, .09, .12), (.10, -.09, .16)], toe=(.8, .8)))
BUSY_7_ = {"b3_high", "b3_near", "b3_peek", "b3_snap", "b3_clutch", "b3_rock", "b3_stamp", "b3_dip", "b3_dip2", "b3_dipup", "b3_gkneel", "b3_ghand", "b3_gpat", "b3_night", "b3_night2", "b3_slide", "b3_doze", "b3_doze2", "b3_lean", "b3_leanlow", "b3_leanlook", "b3_ask", "b3_slice0", "b3_slice1", "b3_gturn", "b3_gshock", "b3_greach", "b3_ggrab", "b3_glift", "b3_gsee", "b3_kick", "b3_dangle"}
# ---- b18
b18_sw = dict(hip=(0, 0, .92))
POSES_8_ = dict(
    b18_dip=P(hip=(-.04, 0, .86), lean=.80, curl=.5, nod=.30, hands=two((.42, .30, .98), (.54, -.16, .66)), feet=A.APART),          # bent over the water, the gloved arm hangs in it
    b18_dip2=P(hip=(-.03, 0, .85), lean=.84, curl=.5, nod=.36, hands=two((.42, .30, .97), (.59, -.17, .67)), feet=A.APART),         # the water carries the slack arm a little along
    b18_peer=P(**b18_sw, lean=.26, nod=.10, hands=two((.40, .26, 1.02), (.30, -.14, 1.56)), feet=two((-.16, .10, .10), (.06, -.10, .20)), toe=(.9, .9)),   # hand over the eyes, looks into the dark
    b18_peer2=P(**b18_sw, lean=.18, nod=.02, hands=two((.34, .32, 1.10), (.30, -.14, 1.55)), feet=two((.04, .10, .20), (-.14, -.10, .10)), toe=(.9, .9)),
    b18_low=P(hip=(-.02, 0, .875), lean=.19, curl=1.0, nod=.72, hands=sym(.13, .21, .81), feet=A.APART),                            # the breath goes out of him
)
BUSY_8_ = {"b18_dip", "b18_dip2", "b18_peer", "b18_peer2", "b18_low"}
# ---- b19
b19_up = [(-.3, .35, 1.)] * 2
b19_out = [(-.2, 1., .15)] * 2
b19_H = dict(hip=(-.02, 0, .90), feet=A.APART)
b19_W = dict(hip=(-.05, 0, .88), feet=A.APART, el=b19_up)
b19_G, b19_JL, b19_JR, b19_YL = (1.16, -.12, .09), (1.21, -.19, .13), (1.22, -.05, .13), (1.14, .13, .06)
b19_POSES = dict(
    # the fist answers by itself, the rest of him comes after it
    b19_jolt=P(**b19_H, lean=.12, curl=.95, nod=.50, hands=[(.12, .22, .86), (.19, -.25, .95)]),
    b19_jolt1=P(**b19_H, lean=.08, curl=.7, nod=.38, tw=.12, yaw=-.15, hands=[(.10, .24, .87), (.29, -.27, 1.05)]),
    b19_see=P(**b19_H, lean=.10, curl=.75, nod=.48, yaw=-.40, hands=[(.10, .24, .87), (.20, -.26, .93)]),
    b19_lift=P(**b19_H, lean=.06, curl=.45, nod=.36, yaw=-.10, hands=[(.12, .25, .90), (.36, -.15, 1.18)]),
    b19_lift1=P(**b19_H, lean=.03, curl=.40, nod=.33, yaw=-.10, hands=[(.13, .25, .91), (.40, -.13, 1.23)]),
    # six years old, in the water
    b19_gasp=P(**b19_W, lean=.16, curl=-.3, nod=-.40),
    b19_push=P(**b19_W, lean=.46, curl=.4, nod=-.15),
    b19_slip=P(**b19_W, lean=.10, side=-.10, tilt=.18, nod=-.45),
    b19_low=P(**b19_W, lean=.24, curl=.3, nod=-.12),
    b19_tug=P(**b19_W, lean=.36, curl=.2, nod=-.28),
    # she comes, stops, sees, goes down
    b19_stop=P(hip=(-.12, 0, .82), lean=-.14, nod=.22, hands=[(.26, .46, 1.10), (.20, -.46, 1.16)], feet=[(.20, .11, 0), (-.10, -.11, 0)]),
    b19_stare=P(hip=(-.06, 0, .85), lean=.34, curl=.5, nod=.12, hands=[(.20, .30, .84), (.24, -.30, .88)], feet=[(.20, .11, 0), (-.10, -.11, 0)]),
    b19_knee=P(hip=(-.12, 0, .44), lean=.62, curl=.2, nod=-.25, feet=sym(-.46, .12, .03), toe=(1.2, 1.2), hands=[(.52, .20, .16), (.56, -.18, .12)]),
    # flat on the ice: one side pulls, the other leg pushes
    b19_cr0=P(hip=(0, 0, .13), lean=1.44, nod=-.62, feet=sym(-.90, .13, .03), toe=(1.4, 1.4), hands=sym(1.0, .12, .08), el=b19_out),
    b19_cr1=P(hip=(0, .02, .14), lean=1.42, nod=-.60, tw=.10, feet=[(-.90, .13, .03), (-.68, -.25, .04)], toe=(1.4, 1.4), hands=sym(1.0, .12, .08), el=b19_out),
    b19_cr2=P(hip=(0, -.02, .14), lean=1.42, nod=-.60, tw=-.10, feet=[(-.68, .25, .04), (-.90, -.13, .03)], toe=(1.4, 1.4), hands=sym(1.0, .12, .08), el=b19_out),
    b19_have=P(hip=(0, 0, .14), lean=1.36, nod=-.70, feet=sym(-.88, .17, .03), toe=(1.4, 1.4), hands=sym(1.0, .10, .12), el=b19_out),
    b19_brace=P(hip=(0, 0, .14), lean=1.40, curl=-.1, nod=-.55, feet=sym(-.84, .20, .03), toe=(1.4, 1.4), hands=sym(1.0, .10, .12), el=b19_out))
b19_reg = [A.POSES.update(b19_POSES), A.LOW.update({"b19_knee", "b19_cr0", "b19_cr1", "b19_cr2", "b19_have", "b19_brace"}), SMO.BUSY.update(b19_POSES)]
def b19_on(x, y, deg, first, *K):
    """somebody who stays on one place: (second, pose, how long)"""
    return [(-1, first, x, y, deg)] + [(t, p, x, y, deg, d) for t, p, d in K]
def b19_way(hand, *keys):
    """a hand goes through points of the world: (second, (x, y, z)). A chain of short holds that melt into each other"""
    o, t = [(-1, 9, hand, keys[0][1])], .066
    while t < keys[-1][0] + .1:
        i = max([j for j, k in enumerate(keys) if k[0] <= t] or [0]); a, b = keys[i], keys[min(i + 1, len(keys) - 1)]; u = 0 if a is b or t < a[0] else ss((t - a[0]) / (b[0] - a[0])); o.append((round(t, 3), 9, hand, tuple(round(mix(p, q, u), 4) for p, q in zip(a[1], b[1])))); t += .066
    return o
b19_add = lambda p, *d: tuple(a + b for a, b in zip(p, d))
b19_s0, b19_f0, b19_e0 = word("s45", None, -.2), word("s45", "Juno", -.1), word("s45", "The", -.1, 1)
b19_broke, b19_took, b19_got = word("s45", "broke") - b19_s0, word("s45", "took") - b19_s0, word("s45", "got") - b19_f0
b19_cut = word("s45", "cut") - b19_e0
b19_f = lambda t: round(t * (b19_got + .10) / 1.50, 3)
def b19_grip(o, t0=.066, t1=9):
    """the three hands of the grip in edge: he slips towards the hole, she holds, brings him back, and it trembles all the time"""
    K = [(0, 0, 0), (b19_cut, 0, 0), (b19_cut + .14, -.050, -.025), (b19_cut + .42, -.045, -.020), (b19_cut + .80, .012, .006), (1.55, .0, .0), (2.2, 0, 0)]; R = [(-1, 9, b19_add(o, 0, 0, 0))]; t = .066; s = 1
    while t < 1.9:
        i = max(j for j, k in enumerate(K) if k[0] <= t); a, b = K[i], K[min(i + 1, len(K) - 1)]; u = 0 if a is b else ss((t - a[0]) / (b[0] - a[0])); q = .005 * s * (t > b19_cut) * (t < 1.75); R.append((round(t, 3), 9, b19_add(o, mix(a[1], b[1], u) + q, q * .4, mix(a[2], b[2], u) + q * .7))); t += .066; s = -s
    return R
b19_h = lambda hand, o: [(a, b, hand, p) for a, b, p in b19_grip(o)]
# ---- b10
b10_Y, b10_HX, b10_HY, b10_REST = .65, .22, .31, 11.0
def b10_hand(a):
    """his left wrist right under the beam, when the crane has this angle"""
    r = math.radians(a); d = (12.5 - b10_HX - .3775 * math.sin(r)) / math.cos(r); return (b10_HX, b10_HY, d * math.sin(r) - .3775 * math.cos(r) - .150)
b10_T = 1.95
def b10_drop(t): return 62 - (62 - b10_REST) * ((t + .45) / (b10_T + .45)) ** 2.3 if t < b10_T else b10_REST - 1.1 * math.exp(-6 * (t - b10_T)) * math.sin(15 * (t - b10_T))
def b10_sag(t): return b10_REST + .09 * math.sin(2.3 * t) - .75 * ss((t - 2.75) / .16) * (1 - ss((t - 3.05) / .40))
def b10_crane(f, end): return [(round(i / 30, 4), (12.5, b10_Y, 0, 0, round(f(i / 30), 3), 0)) for i in range(int(end * 30) + 2)]
def b10_under(f, t0, end): return [(round(t0 + .05 * i + .03, 3), 99, "L", b10_hand(f(t0 + .05 * i))) for i in range(int((end - t0) / .05) + 1)]
b10_LE = (-.1, 1., -.1)
b10_look = P(lean=.03, curl=.3, nod=.30, hands=two((.06, .20, .80), (.36, -.12, 1.14)), el=[(-.8, .4, -.3), (-.3, .4, -1.)], feet=A.APART)
b10_see = P(lean=-.05, curl=-.1, nod=-.25, hands=two((.08, .22, .84), (.34, -.14, 1.10)), el=[(-.7, .6, -.3), (-.3, .4, -1.)], feet=A.APART)
b10_up = P(lean=-.03, side=-.05, nod=-.20, hands=two((.22, .32, 1.80), (.34, -.14, 1.08)), el=[b10_LE, (-.3, .4, -1.)], feet=A.APART)
b10_got = P(lean=.00, side=-.05, nod=-.10, hands=two((.22, .31, 1.85), (.36, -.13, 1.12)), el=[b10_LE, (-.3, .4, -1.)], feet=A.APART)
b10_first = P(lean=.02, side=-.05, curl=.2, nod=.25, hands=two((.22, .31, 1.85), (.38, -.10, 1.20)), el=[b10_LE, (-.2, .4, -1.)], feet=A.APART)
b10_bite = P(lean=.07, side=-.05, curl=.3, nod=.24, hands=two((.22, .31, 1.85), (.29, -.07, 1.34)), el=[b10_LE, (-.1, .5, -1.)], feet=A.APART)
b10_tear = P(lean=-.05, side=-.05, curl=.0, nod=-.05, hands=two((.22, .31, 1.85), (.38, -.10, 1.27)), el=[b10_LE, (-.1, .5, -1.)], feet=A.APART)
b10_ch0 = P(lean=.0, side=-.05, nod=.10, hands=two((.22, .31, 1.85), (.36, -.13, 1.12)), el=[b10_LE, (-.3, .4, -1.)], feet=A.APART)
b10_ch1 = P(lean=.02, side=-.05, curl=.2, nod=.26, tilt=.05, hands=two((.22, .31, 1.85), (.36, -.13, 1.10)), el=[b10_LE, (-.3, .4, -1.)], feet=A.APART)
b10_own = P(lean=.05, curl=.5, nod=.42, hands=two((.06, .20, .80), (.34, -.10, 1.16)), el=[(-.8, .4, -.3), (-.2, .5, -1.)], feet=A.APART)
b10_kid0 = P(hip=(0, 0, .895), lean=-.03, nod=-.16, hands=two((.06, .20, .82), (.14, -.27, 1.74)), el=[(-.8, .4, -.3), (-.1, 1., -.2)], feet=A.APART)
b10_kid1 = P(hip=(0, 0, .945), lean=-.06, nod=-.24, hands=two((.04, .24, .88), (.10, -.27, 1.90)), el=[(-.8, .4, -.3), (-.1, 1., -.2)], feet=A.APART, toe=(.25, .25))
b10_hide = P(lean=-.02, curl=.2, nod=.06, hands=two((.05, .20, .80), (-.24, -.04, .96)), el=[(-.95, .25, -.3), (-.4, .9, .0)], feet=A.APART)
b10_proud = P(lean=-.07, curl=-.4, nod=-.12, tilt=.06, hands=two((.05, .20, .80), (-.24, -.04, .96)), el=[(-.95, .25, -.3), (-.4, .9, .0)], feet=A.APART)
b10_CLIPS = dict(b10_chew=_shk(b10_ch0, b10_ch1, .42), b10_cheer=_shk(b10_kid0, b10_kid1, .52))
b10_POSES = dict(b10_look=b10_look, b10_see=b10_see, b10_up=b10_up, b10_got=b10_got, b10_first=b10_first, b10_bite=b10_bite, b10_tear=b10_tear, b10_own=b10_own, b10_hide=b10_hide, b10_proud=b10_proud)
b10_PEOPLE = dict(b10_C=dict(trait="Crowd", name="C", col="#d8d0c0", face=False, size=.93))
b10_reg = [CAST.update(b10_PEOPLE), A.POSES.update(b10_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b10_CLIPS.items()}), A.CLIPS.update(b10_CLIPS), SMO.BUSY.update({*b10_POSES, *b10_CLIPS})]
b10_SW = ("Y", "R", TR((0, 0, .12)) @ RY(PI / 2))
b10_XY = 1.2
b10_WALK = (-4.1,-.8, 4.55)
b10_pass = lambda x: round(b10_WALK[1] + (x - b10_WALK[0]) / (b10_XY - b10_WALK[0]) * b10_WALK[2], 2)
# ---- b6
b6_SIT = dict(hip=(0, 0, .56), feet=A.SEAT)
b6_HANG = [(-.95, .25, -.3), (-.2, .8, -1.)]
b6_POSES = dict(
    # nerves: she reads, he lifts
    b6_r0=P(**b6_SIT, lean=.14, curl=.5, nod=.34, hands=two((.50, .33, 1.02), (.50, -.33, 1.02))),
    b6_r1=P(**b6_SIT, lean=.20, curl=.6, nod=.46, hands=two((.50, .33, 1.02), (.50, -.33, 1.02))),
    b6_hug=P(hip=(-.16, 0, .66), lean=.80, curl=.3, nod=-.15, hands=sym(.42, .22, .62), feet=A.APART),
    b6_hug2=P(hip=(-.18, 0, .58), lean=.88, curl=.5, nod=-.10, hands=sym(.42, .22, .54), feet=A.APART),
    b6_heave=P(hip=(-.08, 0, .84), lean=.12, nod=-.20, hands=sym(.40, .23, 1.22), feet=A.APART),
    b6_dip=P(hip=(-.03, 0, .84), lean=.02, nod=.05, hands=sym(.04, .24, 1.84), feet=A.APART),
    # fridge
    b6_f0=P(lean=-.02, nod=-.05, hands=sym(.04, .24, 1.90), feet=A.APART),
    b6_f1=P(hip=(0, .025, .91), lean=.0, side=.03, nod=.02, hands=two((.06, .26, 1.89), (.06, -.22, 1.89)), feet=A.APART),
    b6_flook=P(hip=(0, 0, .92), lean=.02, nod=.38, hands=sym(.05, .24, 1.89), feet=A.APART),              # who is knocking at my foot?
    b6_ffoot=P(hip=(0, .06, .92), lean=-.02, side=.05, nod=.30, hands=two((.05, .27, 1.89), (.05, -.21, 1.89)), feet=two((.02, .13, 0), (.10, -.19, .30))),
    b6_sw0=P(lean=.20, curl=.6, nod=.26, hands=two((.30, .12, 1.20), (.40, -.06, .92)), feet=A.STEP),
    b6_sw1=P(lean=.26, curl=.6, nod=.28, hands=two((.41, .10, 1.19), (.51, -.08, .91)), feet=A.STEP),
    b6_tap=P(lean=.30, curl=.5, nod=.24, hands=two((.50, .10, 1.19), (.60, -.08, .91)), feet=A.STEP),
    b6_under=P(hip=(.04, 0, .89), lean=.34, curl=.6, nod=.30, hands=two((.60, .10, 1.18), (.70, -.08, .90)), feet=A.STEP),
    # late
    b6_flex=P(lean=-.06, curl=-.3, nod=.05, hands=two((.05, .19, .80), (.44, -.17, 1.46)), el=[(-.95, .25, -.3), (.5, .2, -.9)], feet=A.APART),
    b6_flex2=P(lean=-.10, curl=-.5, nod=.0, hands=two((.05, .19, .80), (.40, -.17, 1.50)), el=[(-.95, .25, -.3), (.5, .2, -.9)], feet=A.APART),
    b6_seearm=P(lean=.06, curl=.5, nod=.42, yaw=-.45, hands=two((.05, .19, .80), (.44, -.16, 1.26)), el=[(-.95, .25, -.3), (.4, .2, -.9)], feet=A.APART),
    b6_seearm2=P(lean=.08, curl=.6, nod=.48, yaw=-.45, hands=two((.22, .0, 1.16), (.43, -.17, 1.23)), el=[(-.6, .6, -.4), (.4, .2, -.9)], feet=A.APART),
    b6_pinch=P(al=(1.22, 1), lean=.12, curl=.2, nod=.24, hands=two((.58, .20, 1.36), (.20, -.20, .98)), feet=A.APART),
    b6_no0=P(lean=.02, nod=.12, yaw=.38, hands=two((.33, .12, 1.03), (.35, -.08, 1.08)), feet=A.APART),
    b6_no1=P(lean=.02, nod=.12, yaw=-.38, hands=two((.33, .12, 1.03), (.35, -.08, 1.08)), feet=A.APART),
    b6_n0=P(lean=.06, curl=.4, nod=.42, hands=two((.33, .12, 1.03), (.36, -.05, 1.10)), feet=A.APART),
    b6_n1=P(lean=.07, curl=.4, nod=.45, hands=two((.33, .12, 1.03), (.33, -.11, 1.08)), feet=A.APART),
    # mark, hides
    b6_palm=P(lean=.03, curl=.2, nod=.34, yaw=.85, tw=-.25, hands=two((-.02, .24, .80), (.21, .24, 1.04)), el=[(-.95, .25, -.3), (-.2, .8, -1.)], feet=A.APART),
    b6_palm2=P(lean=.04, curl=.2, nod=.37, yaw=.85, tw=-.25, hands=two((-.02, .24, .80), (.20, .22, 1.065)), el=[(-.95, .25, -.3), (-.2, .8, -1.)], feet=A.APART),
    b6_trace=P(wr=(None, (0, 0, -.9)), lean=.18, curl=.4, nod=.42, hands=two((.12, .22, .86), (.56, .04, 1.22)), feet=A.APART),
    b6_pull=P(hip=(-.03, 0, .90), lean=-.04, nod=.05, yaw=.35, hands=two((.08, .20, .84), (.18, -.14, 1.06)), el=b6_HANG, feet=A.APART),
    b6_hide=P(lean=-.03, nod=.0, yaw=.45, hands=two((.05, .19, .80), (-.22, -.08, .94)), el=[(-.95, .25, -.3), (-.5, .9, 0)], feet=A.APART),
    b6_hidey=P(lean=-.01, nod=.14, yaw=.45, tilt=.10, hands=two((.24, .30, 1.00), (-.22, -.06, .95)), el=[(-.95, .25, -.3), (-.5, .9, 0)], feet=A.APART),          # it is nothing: the left hand waves it away
    b6_ask=P(lean=.04, nod=-.05, hands=two((.12, .22, .86), (.30, -.10, 1.06)), feet=A.APART),
    b6_alone=P(lean=.05, curl=.5, nod=.46, yaw=.15, tw=-.25, hands=two((-.02, .22, .80), (.27, .17, 1.08)), el=b6_HANG, feet=A.APART),
    b6_alone2=P(lean=.08, curl=.6, nod=.52, yaw=.15, tw=-.25, hands=two((-.02, .22, .81), (.26, .16, 1.13)), el=b6_HANG, feet=A.APART),
    b6_check=P(lean=.02, curl=.3, nod=.10, yaw=.95, tw=-.15, hands=two((.02, .22, .82), (.20, .12, 1.02)), el=b6_HANG, feet=A.APART),                     # is she looking?
    b6_hold=P(lean=.09, curl=.7, nod=.54, yaw=.15, tw=-.25, hands=two((.24, .24, 1.00), (.27, .15, 1.11)), el=b6_HANG, feet=A.APART))
b6_two = lambda a, b, d: ("loop", d, [(0, b6_POSES[a], "s"), (d / 2, b6_POSES[b], "s"), (d, b6_POSES[a], "s")])
b6_CLIPS = dict(b6_read=b6_two("b6_r0", "b6_r1", 1.5), b6_note=b6_two("b6_n0", "b6_n1", .46), b6_no=b6_two("b6_no0", "b6_no1", .48), b6_shiver=b6_two("b6_palm", "b6_palm2", .20), b6_strong=b6_two("b6_flex", "b6_flex2", .66), b6_sweep=b6_two("b6_sw0", "b6_sw1", .90), b6_below=b6_two("b6_sw1", "b6_under", .76), b6_watch=b6_two("b6_alone", "b6_alone2", 1.6),
    b6_taps=("once", .72, [(0, b6_POSES["b6_sw0"], "s"), (.14, b6_POSES["b6_tap"], "s"), (.32, b6_POSES["b6_sw1"], "s"), (.48, b6_POSES["b6_tap"], "s"), (.72, b6_POSES["b6_sw1"], "s")]))
b6_reg = [A.POSES.update(b6_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b6_CLIPS.items()}), A.CLIPS.update(b6_CLIPS), SMO.BUSY.update({*b6_POSES, *b6_CLIPS})]
b6_BOOK = TR((.10, 0, .10)) @ RY(-.62)
b6_BROOM = TR((.04, 0, -.27)) @ RY(-.35)
b6_YK, b6_JK = (-.36, .10, -95), (.24, .08, 180)
b6_LINE = [(-.062, -.008, .802), (-.074, -.002, .803), (-.086, .005, .804), (-.098, .012, .805), (-.110, .020, .806)]
# ---- b24
def b24_clip(fn, end=5.): return ("once", end + 1, [(i / 30, fn(i / 30 - 1), "l") for i in range(int(end * 30) + 31)])
def b24_way(clip, *K):
    """one clip all the time, only the way changes: (second, x, y, degrees, seconds), in pieces of a tenth of a second"""
    o, a = [(K[0][0], clip, *K[0][1:4])], K[0][1:4]
    for t, x, y, d, T in K[1:]:
        n = max(1, round(T / .1))
        for i in range(n): u = (i + 1) / n; q = round(t + T * i / n, 4); o.append((q, f"{clip}@1+{q - K[0][0]:.4f}", mix(a[0], x, u), mix(a[1], y, u), mix(a[2], d, u), T / n))
        a = (x, y, d)
    return o
def b24_play(K, kick, shiver, ph=0.):
    """poses (second, pose, seconds) that melt into each other, and over them the water: legs that drift (kick = keys), a body that shivers (shiver = keys)"""
    def f(t):
        p = K[0][1]
        for a, q, d in K[1:]: p = A.mixp(p, q, ss(clamp((t - a) / d)))
        k, v, s, c = b24_line(kick, t), b24_line(shiver, t), math.sin(t * 3.4 + ph), math.cos(t * 2.3 + ph); j = v * math.sin(t * 39 + ph); H, F = p["hands"], p["feet"]
        return dict(p, lean=p["lean"] + .02 * c, curl=p["curl"] + j * 3, nod=p["nod"] + .03 * s + j * 2, hands=[(H[0][0], H[0][1], H[0][2] + .008 * s), (H[1][0] + .012 * c + j, H[1][1] - .008 * s, H[1][2] + .010 * s + j)], feet=[(F[0][0] + k * s, F[0][1], F[0][2] + .3 * k * c), (F[1][0] - k * s, F[1][1], F[1][2] - .3 * k * c)])
    return f
def b24_line(K, x):
    for (a, p), (b, q) in zip(K, K[1:]):
        if x <= b: u = clamp((x - a) / (b - a)); return tuple(mix(m, n, u) for m, n in zip(p, q)) if isinstance(p, tuple) else mix(p, q, ss(u))
    return K[-1][1]
b24_AIR = dict(hip=(0, 0, .92), toe=(.9, .9))
b24_w0 = P(**b24_AIR, lean=-.12, curl=-.3, nod=-.32, hands=[(.52, .17, 1.08), (.50, -.13, 1.22)], feet=[(-.10, .10, .16), (.04, -.10, .12)])
b24_w1 = P(**b24_AIR, lean=.20, curl=.9, nod=.42, hands=[(.54, .18, 1.04), (.52, -.13, 1.12)], feet=[(.06, .10, .22), (.16, -.10, .30)])
b24_w2 = P(**b24_AIR, lean=.14, curl=.8, nod=.46, side=.05, hands=[(.52, .17, .98), (.12, -.24, .77)], feet=[(-.06, .10, .11), (.06, -.10, .09)])
b24_w3 = P(**b24_AIR, lean=-.12, curl=.0, nod=-.55, hands=[(.53, .17, 1.02), (.26, -.24, .96)], feet=[(-.14, .10, .13), (-.02, -.10, .10)])
b24_j0 = P(**b24_AIR, lean=.05, curl=.3, nod=.36, hands=[(.10, .24, .80), (.12, -.24, .82)], feet=[(-.16, .10, .14), (-.24, -.10, .20)])
b24_j1 = P(**b24_AIR, lean=-.04, curl=.2, nod=-.05, tilt=.16, hands=[(.02, .24, .77), (.04, -.24, .78)], feet=[(-.08, .10, .10), (-.16, -.10, .14)])
b24_j2 = P(**b24_AIR, lean=-.08, curl=.1, nod=-.18, tilt=.22, hands=[(-.02, .26, .80), (.00, -.26, .82)], feet=[(-.04, .10, .09), (-.10, -.10, .12)])
b24_k0 = P(**b24_AIR, lean=.03, nod=-.34, hands=[(.52, .17, 1.08), (.20, -.30, 1.42)], el=[(-.25, .8, -.5), (-.3, -.6, -.9)], feet=[(-.06, .10, .20), (.08, -.10, .24)])
b24_k1 = P(**b24_AIR, lean=-.04, nod=-.45, hands=[(.52, .17, 1.08), (.09, -.20, 1.955)], el=[(-.25, .8, -.5), (.2, -.9, -.2)], feet=[(-.14, .10, .11), (-.02, -.10, .07)])
b24_k2 = P(**b24_AIR, lean=.05, curl=.4, nod=-.02, hands=[(.52, .17, 1.08), (.08, -.20, 1.950)], el=[(-.25, .8, -.5), (.2, -.9, -.2)], feet=[(-.08, .10, .12), (.04, -.10, .10)])
b24_k3 = P(**b24_AIR, lean=-.22, side=-.03, nod=-.12, yaw=1.15, tw=.30, hands=[(.44, .17, 1.10), (.02, -.20, 1.940)], el=[(-.25, .8, -.5), (.2, -.9, -.2)], feet=[(-.02, .10, .14), (.10, -.10, .16)])
b24_STROKE = [(0, (.94, .17, 1.16)), (.14, (.95, .17, 1.15)), (.30, (.84, .28, .88)), (.43, (.46, .33, .66)), (.55, (.04, .30, .74)), (.65, (-.06, .27, .86)), (.78, (.20, .27, .88)), (.90, (.62, .25, .98)), (1, (.94, .17, 1.16))]
def b24_pull(ph): Q_ = [b24_line(b24_STROKE, (ph + d) % 1) for d in (-.07, -.045, -.02, 0, .02, .045, .07)]; return tuple(sum(q[i] for q in Q_) / 7 for i in range(3))
def b24_leg(sy, down, D, toe, hip, lean):
    """foot of a stretched leg: down = degrees under the horizontal, D = hip to ankle"""
    a = math.radians(down); h = .75 * lean; x, z = hip[0] - .03 * math.sin(h) - D * math.cos(a), hip[2] - .03 * math.cos(h) - D * math.sin(a); c, s = math.cos(toe), math.sin(toe); return (x - .10 + .10 * c - .088 * s, sy * .085, z - .012 - .10 * s - .088 * c)
def b24_go(t): return .05 * math.sin(2 * PI * (.12 + t / 1.25 - .47))
def b24_carry(t):
    n = .12 + t / 1.25; f = 4 * PI * n; go, lean, R, feet, toe = b24_go(t), 1.08 + .03 * math.sin(f + .6), b24_pull(n % 1), [], []; hip = (go, 0, .92 + .012 * math.sin(f))
    for sy, o in ((1, 0.), (-1, PI)): g = f + o; tt = 2.0 + .22 * math.sin(g); toe.append(tt); feet.append(b24_leg(sy, 36 + 11 * math.cos(g), .80 - .045 * max(0., math.cos(g - 1.25 * PI)) ** 2, tt, hip, lean))
    return P(hip=hip, lean=lean, curl=.15, nod=-.62 - .06 * math.sin(2 * PI * n), tw=-.14 * math.sin(2 * PI * (n + .30)), hands=[(.27 + go, .49, .84), (R[0] + go, -R[1], R[2])], el=[(-.3, 1, .25), (-.05, -1, .12)], feet=feet, toe=tuple(toe))
def b24_borne(t):
    s, c = math.sin(t * 5.03), math.cos(t * 5.03 + .5); return P(hip=(b24_go(t) / .95, 0, .92), lean=.98, curl=.45, nod=.10 + .05 * s, tilt=.10, hands=[(-.04 + .04 * s, .16, .76 + .02 * c), (.10 + .05 * c, -.20, .68 + .02 * s)], el=[(-.95, .25, -.3), (-.95, -.25, -.3)], feet=[(-.66, .10, .47 + .04 * s), (-.62, -.10, .38 + .04 * c)], toe=(1.3, 1.3))
b24_CLIPS = dict(
    b24_weak=b24_clip(b24_play([(0, b24_w0, 1), (.30, b24_w1, .85), (1.30, b24_w2, .80), (2.45, b24_w3, .85)], [(0, .07), (1.2, .05), (2.0, .02), (3.5, .03)], [(0, .012), (1.2, .009), (2.2, .003), (4, .004)])),
    b24_limp=b24_clip(b24_play([(0, b24_j0, 1), (.55, b24_j1, 1.1), (1.8, b24_j2, 1.4)], [(0, .02), (3, .03)], [(0, 0.), (3, 0.)], 1.1)),
    b24_knock=b24_clip(b24_play([(0, b24_k0, 1), (0, b24_k1, .15), (.32, b24_k0, .36), (.82, b24_k1, .14), (1.15, b24_k2, .45), (1.72, b24_k3, .50)], [(0, .05), (1.0, .05), (1.6, .025), (3, .04)], [(0, .003), (1.2, .003), (1.5, .007), (3, .007)])),
    b24_held=b24_clip(b24_play([(0, b24_j1, 1)], [(0, .03), (3, .03)], [(0, 0.), (3, 0.)], .4)),
    b24_swim=b24_clip(b24_carry), b24_towed=b24_clip(b24_borne))
b24_FL = dict(hip=(-.05, 0, .15), feet=[(.40, .14, 0), (.34, -.14, 0)], el=[(0, 1, -.35), (0, -1, -.35)])
POSES_9_ = dict(
    b24_c0=P(**b24_FL, lean=.60, curl=1.35, nod=.58, hands=sym(.47, .08, .50)),
    b24_c1=P(**b24_FL, lean=.70, curl=1.75, nod=.66, hands=sym(.50, .08, .44)),
    b24_c2=P(**b24_FL, lean=.55, curl=1.15, nod=.54, hands=sym(.42, .08, .45)))
BUSY_9_ = {"b24_c0", "b24_c1", "b24_c2"}
b24_reg = [A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b24_CLIPS.items()}), A.CLIPS.update(b24_CLIPS), A.AIRY.update(b24_CLIPS), SMO.BUSY.update(b24_CLIPS), A.LOW.update({"b24_c0", "b24_c1", "b24_c2"})]
# ---- b15
b15_F = dict(feet=sym(.08, .13, 0))
b15_H = dict(hip=(.04, 0, .895), **b15_F)
POSES_10_ = dict(
    b15_look=P(lean=.05, curl=.3, nod=-.10, hands=sym(.44, .16, 1.09), feet=A.APART),                                             # over the book into his face
    b15_shut=P(lean=.10, curl=.7, nod=.36, hands=two((.40, .045, 1.24), (.40, -.045, 1.24)), feet=A.APART),                         # the palms bring the two halves together
    b15_hug=P(lean=.12, curl=.8, nod=.36, hands=two((.235, .06, 1.20), (.235, -.05, 1.12)), feet=A.APART),
    b15_hug1=P(lean=.15, curl=1.0, nod=.52, hands=two((.235, .06, 1.18), (.235, -.05, 1.10)), feet=A.APART),
    b15_go=P(lean=.12, curl=.8, nod=.30, hands=two((.235, .06, 1.20), (.235, -.05, 1.12))),
    b15_half=P(lean=.02, curl=.4, nod=.04, yaw=-1.05, tw=-.30, hands=two((.235, .06, 1.20), (.235, -.05, 1.12))),                   # stops, the head comes round half way
    b15_still=P(**b15_H, lean=.04, nod=.08, hands=two((.10, .20, .84), (.08, -.20, .82))),
    b15_after=P(**b15_H, lean=.12, nod=-.04, hands=two((.14, .21, .86), (.13, -.21, .85))),                                         # leans after her, nothing more
    b15_hand=P(**b15_H, lean=.12, curl=.6, nod=.32, hands=two((.12, .20, .84), (.19, .00, 1.20))),
    b15_press=P(hip=(-.02, 0, .82), **b15_F, lean=.36, curl=1.1, nod=.45, hands=two((.24, .05, 1.02), (.25, -.04, 1.07))),
    b15_drop=P(hip=(-.24, 0, .52), **b15_F, lean=.62, curl=1.1, nod=.30, hands=two((.12, .06, .82), (.12, -.05, .87))),
    b15_rise=P(hip=(-.14, 0, .60), **b15_F, lean=.72, curl=.5, nod=-.05, hands=sym(.26, .17, .60)),                                 # hands push on the knees
    b15_up=P(**b15_H, lean=.03, nod=.0, hands=two((.10, .20, .84), (.12, -.24, .95))),
    b15_brush=P(**b15_H, lean=.08, nod=.22, hands=two((.10, .20, .84), (.20, -.17, 1.80))),
    b15_brush1=P(**b15_H, lean=.12, nod=.34, hands=two((.12, .22, .86), (.02, -.24, 1.78))),
    b15_stretch=P(**b15_H, lean=-.10, curl=-.5, nod=-.20, hands=sym(.0, .27, 1.88)),
    b15_stretch1=P(**b15_H, lean=-.14, curl=-.6, nod=-.28, hands=sym(-.05, .34, 1.86)),
)
BUSY_10_ = {"b15_look", "b15_shut", "b15_hug", "b15_hug1", "b15_go", "b15_half", "b15_still", "b15_after", "b15_hand", "b15_press", "b15_drop", "b15_rise", "b15_up", "b15_brush", "b15_brush1", "b15_stretch", "b15_stretch1"}
b15_reg = [SMO.BUSY.update({"b15_go", "b15_half", "b15_hug", "b15_hug1"})]
b15_PI = 3.14159265
b15_NBC = TR((-.045, 0, .0)) @ NBC
def b15_leaf(side, a, d): return TR((.07 - d * -.68, 0, .02 - d * .73)) @ RY(-.75) @ RX(side * a) @ TR((0, side * .11, 0)) @ RX(b15_PI if side > 0 else 0)
def b15_fold(t, side, last): return [(0, AWAY), (t, ("J", "both", b15_leaf(side, 0, 0))), (t + .001, ("J", "both", b15_leaf(side, b15_PI / 2 - .05, .11)), .30), last]
def b15_prints(when): return [dict(k="ring", t=t, at=(.75 + .42 * i + o, .02 + .11 * (1 if i % 2 else -1), -.02), size=1.25, dur=1e6, flat=1, col="#6c80b0") for i, t in enumerate(when) for o in (-.045, .045)]
b15_ON = dict(snowball1=("Y", "head", TR((-.05, 0, .060))), snowball2=("Y", "back", TR((-.045, .03, .06))), snowball3=("Y", "back", TR((-.035, -.05, .10))))
b15_CAM = ((.30, -2.05, .95), (-.90, 0, .74), 42)
# ---- b11
b11_S = dict(hip=(0, 0, .56), feet=A.SEAT)
b11_DN = [(-.4, .9, -.4)] * 2
b11_POSES = dict(
    # doctors, seen from behind
    b11_chin=P(lean=.12, curl=.3, nod=-.12, hands=[(.16, .02, 1.05), (.22, -.06, 1.36)], feet=A.APART),
    b11_near=P(hip=(-.02, 0, .90), lean=.34, curl=.2, nod=-.22, hands=[(.16, .06, 1.02), (.30, -.08, 1.24)], feet=A.APART),
    b11_tell=P(lean=.12, curl=.2, nod=.02, yaw=.75, tw=.12, hands=[(.16, .02, 1.05), (.36, -.26, 1.22)], feet=A.APART),
    b11_show=P(lean=.16, nod=-.12, hands=[(.52, .14, 1.60), (.06, -.20, .80)], feet=A.APART),
    b11_show1=P(lean=.10, nod=.08, yaw=.35, hands=[(.52, .14, 1.50), (.06, -.20, .80)], feet=A.APART),
    b11_crane=P(lean=.24, curl=.3, nod=-.20, tilt=-.14, hands=[(-.10, .10, .98), (-.10, -.10, .98)], feet=A.APART),
    b11_crane1=P(lean=.16, curl=.2, nod=.10, hands=[(-.10, .10, .98), (-.10, -.10, .98)], feet=A.APART),
    # the sheet
    b11_sheet=P(lean=.10, curl=.2, nod=.22, hands=[(.40, .14, 1.26), (.46, -.12, 1.26)], feet=A.APART),
    b11_hang=P(lean=.22, curl=.1, nod=-.02, hands=[(.50, .14, 1.28), (.56, -.10, 1.28)], feet=A.STEP),
    b11_done=P(lean=.0, curl=.1, nod=.06, yaw=.2, hands=[(.18, .08, 1.02), (.20, -.08, 1.04)], feet=A.APART),
    b11_done1=P(lean=.02, curl=.2, nod=.16, yaw=.9, tw=.1, hands=[(.20, .05, 1.04), (.22, -.05, 1.00)], feet=A.APART),
    # he on the bench: looks at them, then he puts the hand away and looks to the other side
    b11_bench=P(**b11_S, lean=.14, curl=.6, nod=.38, hands=sym(.30, .10, .68)),
    b11_bench1=P(**b11_S, lean=.08, curl=.3, nod=-.06, yaw=.35, hands=sym(.30, .10, .68)),
    b11_bench2=P(**b11_S, lean=.18, curl=.5, nod=.42, yaw=-.15, hands=[(.30, .12, .68), (.34, -.08, .82)]),
    b11_arm=P(**b11_S, lean=.16, curl=.7, nod=.22, yaw=-.85, tw=.10, hands=[(.27, -.12, .84), (.17, .11, .86)], el=[(.2, 1, -.4), (.1, -1, -.4)]),
    b11_arm1=P(**b11_S, lean=.20, curl=.9, nod=.34, yaw=-1.0, tw=.10, hands=[(.27, -.12, .82), (.17, .11, .84)], el=[(.2, 1, -.4), (.1, -1, -.4)]),
    # in the room of medals
    b11_idle=P(**b11_S, lean=.14, curl=.6, nod=.36, hands=[(.32, .12, .68), (.30, -.13, .68)]),
    b11_rings=P(**b11_S, lean=.06, curl=.1, nod=.16, hands=[(.28, .15, .72), (.30, -.13, .68)]),
    b11_over=P(**b11_S, lean=.52, curl=.4, nod=.16, hands=[(.72, .02, .84), (.28, -.14, .67)], el=b11_DN),
    b11_flip=P(**b11_S, lean=.58, curl=.5, nod=.22, hands=[(.76, .0, .76), (.28, -.14, .67)], el=b11_DN),
    b11_back=P(**b11_S, lean=.24, curl=.7, nod=.30, hands=[(.36, .13, .68), (.28, -.14, .67)]),
    # Grandpa: looks at the empty chair, breathes out, reaches over, pulls it to himself
    b11_wait=P(**b11_S, lean=.10, curl=.6, nod=.02, hands=[(.34, .18, .84), (.32, -.16, .84)]),
    b11_sigh=P(**b11_S, lean=.18, curl=1.0, nod=.30, hands=[(.34, .18, .84), (.32, -.16, .84)]),
    b11_reach=P(**{**b11_S, "hip": (.05, 0, .56)}, lean=.86, curl=.4, nod=-.12, hands=[(.40, .18, .84), (.86, -.04, .86)], el=b11_DN),
    b11_pull=P(**b11_S, lean=.24, curl=1.0, nod=.42, hands=[(.40, .18, .84), (.40, -.04, .86)], el=b11_DN))
b11_reg = [A.POSES.update(b11_POSES), SMO.BUSY.update(b11_POSES), CAST.update(b11_C=dict(trait="Crowd", name="C", col="#a0645a", face=False, size=.93))]
def b11_on(x, y, deg, first, *K):
    """somebody who stays on one place: (second, pose, how long)"""
    return [(-1, first, x, y, deg)] + [(t, p, x, y, deg, d) for t, p, d in K]
def b11_at(keys, t):
    i = max([j for j, k in enumerate(keys) if k[0] <= t] or [0]); a, b = keys[i], keys[min(i + 1, len(keys) - 1)]; u = 0 if a is b or t < a[0] else ss((t - a[0]) / (b[0] - a[0])); return tuple(round(mix(p, q, u), 4) for p, q in zip(a[1], b[1]))
def b11_way(hand, keys, t0=-1, t1=9):
    """a hand goes through points of the world: keys = [(second, (x, y, z))]. Holds from t0 to t1"""
    o, t = [(t0, t1, hand, b11_at(keys, max(0, t0)))], max(0, t0) + .066
    while t < min(t1, keys[-1][0] + .1): o.append((round(t, 3), t1, hand, b11_at(keys, t))); t += .066
    return o
def b11_off(keys, *d): return [(t, tuple(a + b for a, b in zip(p, d))) for t, p in keys]
b11_win = lambda a, b: type("b11_Win", (float,), {"__rsub__": lambda s, o: o + .01 if a <= o < b else -1.})(a)
b11_PAPER = [(0, (-.36, 2.02, 1.27)), (.45, (-.36, 2.02, 1.27)), (.95, (-.30, 2.03, 1.31)), (1.55, (.0, 2.15, 1.34)), (1.80, (.0, 2.172, 1.30)), (4.4, (.0, 2.172, 1.30))]
b11_PH, b11_AX, b11_R = (.42, .38, .605), math.radians(78), .066
def b11_phone(t, a):
    r = math.radians(a); d = b11_R * (1 - math.cos(r)); return (t, (b11_PH[0] + d * math.sin(b11_AX), b11_PH[1] - d * math.cos(b11_AX), b11_PH[2] + b11_R * math.sin(r) + .021 * (a / 180), a, 0, 78))
b11_buzz = lambda t0, n: [(round(t0 + .04 * j, 3), (b11_PH[0] + .004 * (-1) ** j, b11_PH[1], b11_PH[2] + .002 * (j % 2), 0, 0, 78 + 2.2 * (-1) ** j)) for j in range(n)] + [(round(t0 + .04 * n, 3), (*b11_PH, 0, 0, 78))]
b11_edge = lambda t, a: (t, (lambda q, r: (q[0] - math.cos(r) * (b11_R + .01) * math.sin(b11_AX) - .01, q[1] + math.cos(r) * (b11_R + .01) * math.cos(b11_AX), q[2] + math.sin(r) * (b11_R + .01) + .045))(b11_phone(t, a)[1], math.radians(a)))
b11_TABLE = ((-1.55, -1.80, 1.12), (-1.62, .55, 1.06), 36)
b11_CUP = [(0, (-1.80, .50, .832)), (1.05, (-1.80, .50, .832)), (2.12, (-1.38, .52, .832))]
b11_OWN = (-1.36, .30, .832, 0, 0, 180)
# ---- b4
b4_SIT = dict(hip=(0, 0, .56), feet=A.SEAT)
b4_POSES = dict(
    # juno
    b4_hug=P(**b4_SIT, lean=.02, curl=.4, nod=.10, hands=sym(.24, .09, 1.04)),                                                   # the new notebook at her chest
    b4_lay=P(**b4_SIT, lean=.12, curl=.5, nod=.36, hands=sym(.42, .13, .84)),                                                    # down on her knees
    b4_open=P(**b4_SIT, lean=.10, curl=.4, nod=.34, hands=sym(.42, .36, .88)),
    b4_ear=P(**b4_SIT, lean=.06, curl=.3, nod=.12, tilt=-.06, hands=two((.42, .34, .88), (.10, -.36, 1.33))),                    # the pencil is behind her ear
    b4_wr0=P(**b4_SIT, lean=.16, curl=.6, nod=.42, hands=two((.42, .34, .87), (.42, -.12, .97))),
    b4_wr1=P(**b4_SIT, lean=.17, curl=.6, nod=.45, hands=two((.42, .34, .87), (.43, -.20, .96))),
    b4_wait=P(lean=.0, nod=.14, hands=sym(-.02, .22, .80), feet=A.APART),
    b4_peek=P(hip=(-.12, 0, .84), lean=.52, curl=.4, nod=.05, hands=sym(.16, .19, .56), feet=A.APART),                           # hands on his knees: what is she writing?
    b4_peek2=P(hip=(-.12, 0, .83), lean=.60, curl=.5, nod=.02, tilt=.10, hands=sym(.17, .19, .54), feet=A.APART),
    # page1
    b4_page=P(**b4_SIT, lean=-.04, curl=.2, nod=.30, hands=sym(.50, .50, .94)),
    b4_page2=P(**b4_SIT, lean=-.01, curl=.3, nod=.34, hands=sym(.50, .50, .94)),
    b4_byside=P(lean=.12, nod=.30, hands=two((.05, .20, .82), (.12, -.20, 1.02)), feet=two((-.30, .14, 0), (-.34, -.14, 0))),
    b4_tapup=P(wr=(None, (0, 0, -.35)), lean=.34, curl=.4, nod=.30, hands=two((.10, .22, .84), (.50, -.04, 1.16)), feet=two((-.30, .14, 0), (-.34, -.14, 0))),
    # dance
    b4_groove0=P(hip=(0, .06, .89), side=-.12, tilt=.12, nod=-.08, hands=two((.14, .46, 1.46), (.16, -.40, 1.22)), feet=A.APART),
    b4_groove1=P(hip=(0, -.06, .89), side=.12, tilt=-.12, nod=-.08, hands=two((.16, .40, 1.22), (.14, -.46, 1.46)), feet=A.APART),
    b4_grab=P(hip=(-.02, -.05, .88), lean=.02, side=.10, yaw=-.9, nod=.20, tw=-.25, hands=two((.12, .30, 1.06), (-.12, -.50, 1.24)), feet=A.APART),    # behind her the spoon stands in a cup on the stove
    b4_aim=P(hip=(-.02, 0, .90), lean=-.04, nod=.02, hands=two((.10, .26, .96), (.32, -.20, 1.30)), feet=A.STEP),
    b4_wide=P(lean=-.10, curl=-.4, nod=-.06, hands=sym(.16, .52, 1.22), feet=A.APART),
    # spoon
    b4_chest=P(lean=-.12, curl=-.6, nod=-.05, hands=sym(-.05, .26, .84), feet=A.APART),
    b4_chest2=P(hip=(.03, 0, .92), lean=-.02, curl=-.4, nod=.10, hands=sym(-.08, .26, .86), feet=A.APART),                      # again! and he holds his forehead out
    b4_poke=P(hip=(.10, 0, .86), lean=.35, nod=.02, hands=two((.04, .28, .98), (.58, -.10, 1.50)), feet=A.STEP),
    b4_ylaugh0=P(hip=(-.08, 0, .84), lean=.46, curl=.9, nod=.18, hands=sym(.24, .10, .96), feet=A.APART),
    b4_ylaugh1=P(hip=(-.08, 0, .87), lean=.36, curl=.6, nod=.02, hands=sym(.23, .10, 1.00), feet=A.APART),
    b4_jlaugh0=P(hip=(-.18, 0, .82), lean=.44, curl=.9, nod=.16, hands=two((.14, .06, .94), (.46, -.02, 1.44)), feet=A.STEP),
    b4_jlaugh1=P(hip=(-.18, 0, .85), lean=.34, curl=.6, nod=.0, hands=two((.13, .06, .98), (.46, -.02, 1.46)), feet=A.STEP))
b4_two = lambda a, b, d: ("loop", d, [(0, b4_POSES[a], "s"), (d / 2, b4_POSES[b], "s"), (d, b4_POSES[a], "s")])
b4_CLIPS = dict(b4_write=b4_two("b4_wr0", "b4_wr1", .50), b4_hold=b4_two("b4_page", "b4_page2", 2.2), b4_groove=b4_two("b4_groove0", "b4_groove1", .62), b4_ylaugh=b4_two("b4_ylaugh0", "b4_ylaugh1", .30), b4_jlaugh=b4_two("b4_jlaugh0", "b4_jlaugh1", .34))
b4_reg = [A.POSES.update(b4_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b4_CLIPS.items()}), A.CLIPS.update(b4_CLIPS), SMO.BUSY.update({*b4_POSES, *b4_CLIPS})]
def b4_way(hand, keys, end=99, step=.066):
    """a hand goes through points of the world: [(second, (x, y, z)), ...], evenly"""
    o, t = [(-1 if keys[0][0] <= 0 else keys[0][0], end, hand, keys[0][1])], keys[0][0] + step
    while t < keys[-1][0] + step:
        i = max(j for j, k in enumerate(keys) if k[0] <= t); a, b = keys[i], keys[min(i + 1, len(keys) - 1)]; u = 0 if a is b else ss((t - a[0]) / (b[0] - a[0])); o.append((round(t, 3), end, hand, tuple(round(p + (q - p) * u, 4) for p, q in zip(a[1], b[1])))); t += step
    return o
b4_EAR = TR((.02, -.27, .05)) @ RY(PI / 2 - .25)
b4_SP, b4_SPUP = RY(PI / 2 - .22), RY(PI / 2 - .50)
b4_Y, b4_J = (.15, -.20, 0), (1.00, -.20, 180)
# ---- b2
b2_X = .30
b2_ft = A.APART
b2_high = P(hip=(0, 0, .91), lean=.04, nod=.15, hands=two((.50, .22, .93), (.12, -.26, 1.90)), feet=b2_ft)
b2_wind = P(hip=(-.05, 0, .92), lean=-.14, tw=-.18, nod=.16, hands=two((.44, .24, .97), (-.02, -.28, 1.92)), feet=b2_ft)
b2_stop = P(hip=(-.05, 0, .885), lean=.35, curl=.4, nod=.26, hands=two((.54, .24, .93), (.65, -.12, 1.05)), feet=b2_ft)
b2_back = P(hip=(-.04, 0, .87), lean=.24, curl=.5, nod=.38, hands=two((.50, .24, .95), (.52, -.14, 1.19)), feet=b2_ft)
b2_catch = P(hip=(-.03, 0, .88), lean=.16, curl=.6, nod=.42, hands=two((.43, -.02, 1.17), (.44, -.12, 1.24)), feet=b2_ft)
b2_hold = P(hip=(-.02, 0, .90), lean=-.06, curl=.4, nod=.30, hands=two((.31, .03, 1.15), (.27, -.05, 1.24)), feet=b2_ft)
b2_stare = P(hip=(-.03, 0, .88), lean=.12, curl=.9, nod=.42, hands=two((.33, .02, 1.12), (.30, -.05, 1.20)), feet=b2_ft)
b2_edge0 = P(hip=(-.05, 0, .89), lean=.30, curl=.5, nod=.34, hands=sym(.60, .17, .93), feet=b2_ft)
b2_edge1 = P(hip=(-.05, 0, .885), lean=.35, curl=.8, nod=.42, hands=sym(.60, .17, .93), feet=b2_ft)
b2_lift = P(hip=(-.03, 0, .895), lean=.14, curl=.6, nod=.42, hands=two((.42, .13, 1.12), (.43, -.13, 1.13)), feet=b2_ft)
b2_turn = P(hip=(-.02, 0, .90), lean=.07, curl=.6, nod=.40, tilt=.10, hands=two((.40, .16, 1.06), (.39, -.09, 1.24)), feet=b2_ft)
b2_turn2 = P(hip=(-.02, 0, .90), lean=.09, curl=.7, nod=.42, tilt=-.10, hands=two((.39, .08, 1.24), (.41, -.17, 1.06)), feet=b2_ft)
b2_cock = P(hip=(-.04, 0, .90), lean=.02, tw=-.14, nod=.26, hands=two((.46, .20, .98), (-.02, -.40, 1.30)), feet=b2_ft)
b2_swing = P(hip=(-.05, 0, .91), lean=.12, curl=.2, nod=.10, hands=two((.50, .25, .94), (.62, -.24, 1.62)), feet=b2_ft)
b2_strike = P(hip=(-.06, 0, .895), lean=.34, curl=.4, nod=.14, hands=two((.54, .26, .93), (.64, -.14, 1.04)), feet=b2_ft)
b2_POSES = dict(b2_high=b2_high, b2_wind=b2_wind, b2_stop=b2_stop, b2_back=b2_back, b2_catch=b2_catch, b2_hold=b2_hold, b2_stare=b2_stare, b2_edge0=b2_edge0, b2_edge1=b2_edge1, b2_lift=b2_lift, b2_turn=b2_turn, b2_turn2=b2_turn2, b2_cock=b2_cock, b2_swing=b2_swing, b2_strike=b2_strike)
b2_reg = [A.POSES.update(b2_POSES), A.FAST.update({"b2_stop"}), SMO.BUSY.update({*b2_POSES})]
def b2_sink(t): return clamp((t - .10) / 1.55, 0, 1.2) ** 1.8
def b2_slab(t): f = b2_sink(t); q = ss(t / .9); return (.05 - .45 * f, -.05 - 1.75 * f, 2.98 - 4.9 * f, round(6 * q + 62 * f, 2), round(10 * q + 30 * f, 2), round(35 * f, 2))
b2_FL = [(.25, .93, -.15, .170, .30), (.55, .87, .18, .172, .26), (.80, .98, -.19, .155, .24), (1.05, .90, -.20, .165, .32), (1.25, .95, .15, .168, .28), (1.50, .84, -.16, .165, .24), (1.70, .96, -.14, .160, .26)]
def b2_flake(t, x, y, z): return [(0, (x + .10, y + .05, z + .62 + t * .35, 0, 0, 0)), (max(.01, t - .9), (x + .10, y + .05, z + .62, 0, 0, 0)), (t - .45 if t > .5 else t * .5, (x - .03, y + .01, z + .30, 40, 0, 0)), (t, (x, y, z, 90, 0, 0))]
# ---- b12
b12_FL = dict(hip=(-.05, 0, .15), feet=two((.40, .14, 0), (.34, -.14, 0)))
b12_EL = [(.6, .7, .1)] * 2
b12_beg0 = P(**b12_FL, lean=.60, curl=1.3, nod=.55, hands=sym(.40, .12, .89), el=b12_EL)
b12_beg1 = P(**b12_FL, lean=.70, curl=1.5, nod=.62, hands=sym(.455, .12, .83), el=b12_EL)
b12_SIT = dict(hip=(0, 0, .56), feet=A.SEAT)
b12_L = (.40, .20, .86)
b12_POSES = dict(b12_beg0=b12_beg0, b12_beg1=b12_beg1,
    b12_stop=P(**b12_FL, lean=.62, curl=1.3, nod=.54, hands=sym(.41, .12, .88), el=b12_EL),                 # it stops: the body only sinks a finger's width
    b12_lift=P(**b12_FL, lean=.36, curl=.8, nod=.16, hands=sym(.33, .19, .80), el=[(.3, .8, -.2)] * 2),      # the head comes up out of the hands
    b12_calm=P(**b12_FL, lean=.16, curl=.3, nod=-.04, hands=sym(.34, .16, .52)),
    b12_calm1=P(**b12_FL, lean=.13, curl=.2, nod=-.08, tilt=.14, hands=sym(.34, .16, .51)),
    b12_fork=P(**b12_SIT, lean=.20, curl=.3, nod=.32, hands=[b12_L, (.35, -.10, 1.01)]),                      # looks at the plate, the fork goes in
    b12_dig=P(**b12_SIT, lean=.24, curl=.3, nod=.36, hands=[b12_L, (.38, -.09, .985)]),
    b12_bite=P(**b12_SIT, lean=.24, curl=.2, nod=.10, hands=[b12_L, (.54, -.08, 1.06)]),                      # the head comes to meet the fork
    b12_chew=P(**b12_SIT, lean=.12, curl=.2, nod=.20, hands=[b12_L, (.50, -.14, 1.00)]),
    b12_wipe0=P(**b12_SIT, lean=.24, curl=.3, nod=.34, hands=[(.46, .07, .925), (.36, -.30, .90)]),
    b12_wipe1=P(**b12_SIT, lean=.27, curl=.3, nod=.36, hands=[(.54, -.01, .925), (.36, -.30, .90)]),
    b12_wipe2=P(**b12_SIT, lean=.22, curl=.3, nod=.42, hands=[(.46, -.02, .925), (.36, -.30, .90)]))
b12_CLIPS = dict(b12_shk=_shk(b12_beg0, b12_beg1, .42))
b12_reg = [A.POSES.update(b12_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b12_CLIPS.items()}), A.CLIPS.update(b12_CLIPS), SMO.BUSY.update({*b12_POSES, *b12_CLIPS})]
def b12_tool(a, far=.06): return ("Y", "hangR", TR((math.sin(a) * far, 0, math.cos(a) * far)) @ RY(a))
def b12_piece(t0, t1, d, t2): return [(0, AWAY), (t0, b12_tool(2.28, .235)), (t1, b12_tool(-.80, .235), d), (t2, AWAY)]
# ---- b8
def b8_P(**k): return P(**{"feet": [(.02, .13, 0), (-.02, -.13, 0)], "hip": (0, 0, .885), **k})
b8_TIP = [(-1, (.250, .325, .0)), (.12, (.250, .325, .0)), (.75, (.248, .205, .0)), (.92, (.235, .190, .030)), (1.45, (.120, .150, .035)), (1.75, (.118, .150, .010)), (1.95, (.120, .150, .035)), (9, (.120, .150, .035))]
def b8_line(K, x):
    for (a, p), (b, q) in zip(K, K[1:]):
        if x <= b: u = ss(clamp((x - a) / (b - a))); return tuple(mix(m, n, u) for m, n in zip(p, q))
    return K[-1][1]
def b8_tip(t): x, y, h = b8_line(b8_TIP, t); return x, y, .641 + (x - .17) * .123 + h
def b8_pen(t): x, y, z = b8_tip(t); return x - .064, y - .010, z + .025
def b8_wrist(t): x, y, z = b8_tip(t); return (x - .125 + .30) / .63, (y - .030 - .35) / .63, (z + .052 - .02) / .63
def b8_writer(t): w = b8_wrist(t); far = clamp((w[0] - .45) / .22); return P(hip=(0, 0, .56), feet=A.SEAT, lean=mix(.13, .27, far), tw=.12 * far, curl=.4, nod=mix(.44, .24, far) + .02 * math.sin(t * 3), hands=[(.42, .34, .86), w], el=[(-.5, .8, -.5), (-.3, -.7, -.6)])
b8_PENCIL = [(0, (*b8_pen(0), 0, 111, 9))] + [(round(.05 * i, 3), (*b8_pen(.05 * i), 0, 111, 9)) for i in range(1, 60)]
b8_LIE = dict(hip=(0, 0, .13), lean=-1.50)
b8_wide = P(**b8_LIE, feet=sym(.74, .30, .02), hands=sym(-.36, .60, .06), el=[(0, 1, .1), (0, -1, .1)])
b8_up = P(**b8_LIE, feet=sym(.78, .20, .02), nod=.04, hands=sym(-.72, .54, .06), el=[(.3, 1, .1), (.3, -1, .1)])
b8_down = P(**b8_LIE, feet=sym(.72, .36, .02), nod=-.03, hands=sym(-.06, .52, .06), el=[(-.3, 1, .1), (-.3, -1, .1)])
b8_cosy = P(**b8_LIE, feet=[(.44, .13, .02), (.78, -.10, .02)], nod=.22, hands=sym(-.70, .13, .10), el=[(0, 1, .05), (0, -1, .05)])
b8_cosy1 = P(**{**b8_LIE, "hip": (0, 0, .135)}, feet=[(.44, .13, .02), (.78, -.10, .02)], toe=(0, .25), nod=.27, tilt=.06, hands=sym(-.70, .13, .10), el=[(0, 1, .05), (0, -1, .05)])
b8_CO = dict(el=[(-.2, .7, -.9), (-.2, -.7, -.9)])
b8_st0 = P(**b8_CO, hip=(0, .02, .90), lean=.18, curl=.9, nod=.12, hands=sym(.22, .05, 1.42), feet=[(.02, .10, 0), (.05, -.10, .17)])
b8_st1 = P(**b8_CO, hip=(0, -.02, .90), lean=.15, curl=.8, nod=.08, hands=sym(.22, .05, 1.43), feet=[(.05, .10, .17), (.02, -.10, 0)])
b8_wr0 = P(lean=.12, curl=.7, nod=.44, hands=[(.34, .15, 1.02), (.37, -.09, 1.08)], el=b8_CO["el"], feet=[(.02, .09, 0), (-.02, -.09, 0)])
b8_wr1 = P(lean=.13, curl=.75, nod=.45, hands=[(.34, .15, 1.02), (.39, -.03, 1.09)], el=b8_CO["el"], feet=[(.02, .09, 0), (-.02, -.09, 0)])
b8_CLIPS = dict(b8_page=("once", 8, [(i / 30, b8_writer(i / 30 - 1), "l") for i in range(181)]),
    b8_angel=("loop", 1.9, [(0, b8_wide, "s"), (.45, b8_up, "s"), (1.40, b8_down, "s"), (1.9, b8_wide, "s")]),
    b8_rest=_shk(b8_cosy, b8_cosy1, .7), b8_stamp=_shk(b8_st0, b8_st1, .46), b8_write=_shk(b8_wr0, b8_wr1, .28))
b8_reg = [A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b8_CLIPS.items()}), A.CLIPS.update(b8_CLIPS), SMO.BUSY.update(b8_CLIPS), A.LOW.update({"b8_angel", "b8_rest", "b8_wide", "b8_cosy"})]
b8_JK = (-.60, .15, 180)
b8_ARM = (-.644, .046, .655, 90, 8, 0)
b8_YK, b8_JT, b8_SW = (-1.5, .2, 36), (1.5, 2.35, 216), (5.90, .66, 6)
POSES_11_ = dict(b8_wide=b8_wide, b8_cosy=b8_cosy, b8_wr0=b8_wr0,
    b8_hug=b8_P(lean=.14, curl=.9, nod=.20, hands=[(.20, .04, 1.12), (.17, .06, 1.24)], el=[(-.3, .8, -.5), (-.3, -.8, -.5)]),
    b8_calm=b8_P(lean=.0, nod=-.02, hands=[(.05, .20, .80), (.12, -.21, .82)], feet=A.STEP),
    b8_jolt=b8_P(hip=(-.05, 0, .88), lean=-.14, nod=.10, hands=[(.10, .24, .84), (.16, -.25, .86)], feet=A.STEP),
    b8_after=b8_P(lean=.04, nod=-.12, hands=[(.05, .20, .82), (.14, -.19, .86)], feet=A.STEP),
    b8_glad=b8_P(lean=-.04, nod=-.05, hands=[(.14, .30, 1.36), (.16, -.30, 1.40)], feet=A.STEP),
    b8_above=b8_P(lean=-.10, nod=-.50, hands=[(.14, .26, 1.06), (.16, -.26, 1.10)], feet=A.STEP),
    b8_offer=b8_P(lean=.06, nod=.02, hands=[(.40, .12, 1.12), (.05, -.19, .80)]),
    b8_offer1=b8_P(hip=(.03, .02, .885), lean=.12, nod=-.04, hands=[(.50, .11, 1.19), (.02, -.20, .81)]),
    b8_behind=b8_P(hip=(0, -.02, .885), lean=.02, nod=-.02, yaw=1.15, tw=.32, hands=[(.34, .16, 1.06), (.06, -.19, .80)]),
    b8_lower=b8_P(lean=.05, curl=.5, nod=.24, hands=[(.18, .19, .84), (.05, -.19, .79)]),
    b8_sunk=b8_P(hip=(-.02, 0, .875), lean=.09, curl=1.1, nod=.50, hands=[(.09, .18, .77), (.07, -.18, .77)]))
BUSY_11_ = {"b8_wide", "b8_cosy", "b8_wr0", "b8_hug", "b8_calm", "b8_jolt", "b8_after", "b8_glad", "b8_above", "b8_offer", "b8_offer1", "b8_behind", "b8_lower", "b8_sunk"}
b8_burst = lambda t, at, k: [dict(k="dust", t=t, at=at, size=k, col="#f6f9ff", n=12), dict(k="shards", t=t, at=at, size=.8 * k, col="#eef4ff", n=12, v=(-.3, -.3, 1.4))]
# ---- b23
b23_W = dict(hip=(0, 0, .92), toe=(.9, .9))
b23_FA, b23_FB = [(-.24, .10, .20), (-.10, -.10, .12)], [(-.12, .10, .11), (-.22, -.10, .21)]
b23_GA, b23_GB = [(-.12, .10, .12), (-.24, -.10, .20)], [(-.20, .10, .18), (-.14, -.10, .12)]
b23_DN = [(-.3, .9, -.4)] * 2
b23_HUG = dict(el=[(-.2, 1, -.2), (-.25, -1, -.2)])
b23_LIE = dict(hip=(0, 0, .13), lean=-1.50, el=[(0, 1, .1), (0, -1, .1)])
b23_POSES = dict(
    # both hang in the water, one hand in the other
    b23_y0=P(**b23_W, lean=.18, nod=.02, hands=[(.10, .36, 1.00), (.60, -.06, 1.20)], feet=b23_FA),
    b23_y1=P(**b23_W, lean=.12, nod=.12, hands=[(.16, .34, 1.06), (.60, -.06, 1.20)], feet=b23_FB),
    b23_j0=P(**b23_W, lean=.10, curl=.3, nod=.45, hands=[(.26, .22, .94), (.62, -.06, 1.24)], feet=b23_GA),
    b23_j1=P(**b23_W, lean=.05, curl=.2, nod=.38, tilt=.10, hands=[(.18, .25, .90), (.60, -.05, 1.22)], feet=b23_GB),
    # he reaches a little, draws her in, both arms go round her, he holds her tighter
    b23_lean=P(**b23_W, lean=.30, nod=.0, hands=[(.34, .30, 1.16), (.60, -.06, 1.20)], feet=b23_FA),
    b23_draw=P(**b23_W, lean=-.10, curl=.1, nod=.12, hands=[(.44, .34, 1.20), (.26, -.10, 1.18)], feet=b23_FB),
    b23_hug=P(**b23_W, **b23_HUG, lean=.02, curl=.2, nod=.08, tilt=-.10, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=b23_FA),
    b23_tight=P(**b23_W, **b23_HUG, lean=.06, curl=.4, nod=.20, tilt=-.16, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=b23_FB),
    b23_tight1=P(**b23_W, **b23_HUG, lean=.02, curl=.3, nod=.16, tilt=-.14, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=b23_FA),
    b23_come=P(**b23_W, lean=.16, curl=.4, nod=.36, hands=[(.04, .26, .86), (.40, -.10, 1.18)], feet=[(-.30, .10, .26), (-.36, -.10, .34)]),
    b23_rest=P(**b23_W, lean=.03, curl=.2, nod=.26, tilt=.14, hands=[(-.04, .25, .80), (.02, -.25, .80)], feet=b23_GA),
    b23_rest1=P(**b23_W, lean=.05, curl=.25, nod=.30, tilt=.16, hands=[(-.02, .25, .80), (.04, -.25, .81)], feet=b23_GB),
    # the cold: first it is only in the hand, then everywhere
    b23_feel=P(**b23_W, **b23_HUG, lean=.04, curl=.3, nod=.30, yaw=-.30, tilt=-.04, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=b23_FA),
    b23_gasp=P(**b23_W, **b23_HUG, lean=-.12, curl=-.5, nod=-.40, tilt=-.04, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=[(-.06, .10, .24), (.06, -.10, .20)]),
    b23_gasp1=P(**b23_W, **b23_HUG, lean=-.09, curl=-.3, nod=-.34, tilt=-.07, hands=[(.46, .30, 1.04), (.42, .10, 1.24)], feet=[(-.04, .10, .26), (.08, -.10, .22)]),
    # the stove
    b23_snap=P(hip=(-.10, 0, .83), lean=-.18, nod=-.24, hands=[(.26, .28, 1.22), (.20, -.22, 1.54)], feet=A.APART),
    b23_clutch=P(hip=(-.12, 0, .77), lean=.50, curl=1.3, nod=.48, hands=[(.25, .04, .98), (.26, -.05, 1.03)], feet=A.APART),
    # the snow
    b23_wide=P(**b23_LIE, feet=sym(.74, .30, .02), hands=sym(-.36, .60, .06)),
    b23_curl=P(hip=(0, 0, .14), lean=-1.42, side=-.42, curl=1.5, nod=.62, tilt=-.25, feet=[(.20, -.36, .10), (.12, -.44, .05)], hands=[(-.24, -.26, .26), (-.18, -.32, .20)], el=[(.4, .5, .6), (.6, -.6, .2)]),
    b23_curl1=P(hip=(.012, -.012, .14), lean=-1.38, side=-.46, curl=1.75, nod=.72, tilt=-.25, feet=[(.17, -.38, .10), (.09, -.46, .05)], hands=[(-.22, -.28, .26), (-.16, -.34, .20)], el=[(.4, .5, .6), (.6, -.6, .2)]))
b23_reg = [A.POSES.update(b23_POSES), SMO.BUSY.update(b23_POSES), A.LOW.update({"b23_wide", "b23_curl", "b23_curl1"}), A.FAST.update({"b23_snap", "b23_curl"}), A.AIRY.update(k for k in b23_POSES if k not in ("b23_snap", "b23_clutch", "b23_wide", "b23_curl", "b23_curl1"))]
def b23_at(K, t):
    i = max([j for j, k in enumerate(K) if k[0] <= t] or [0]); a, b = K[i], K[min(i + 1, len(K) - 1)]; u = 0 if a is b or t < a[0] else ss((t - a[0]) / (b[0] - a[0])); return tuple(round(mix(p, q, u), 4) for p, q in zip(a[1], b[1]))
def b23_way(hand, K, t0=-1, t1=9):
    """a hand goes through points of the world: K = [(second, (x, y, z))], held from t0 to t1"""
    o, t = [(t0, t1, hand, b23_at(K, max(0, t0)))], max(0, t0) + .066
    while t < min(t1, K[-1][0] + .1): o.append((round(t, 3), t1, hand, b23_at(K, t))); t += .066
    return o
b23_off = lambda K, *d: [(t, tuple(a + b for a, b in zip(p, d))) for t, p in K]
def b23_float(T, z, h, per, ph=0.): return [(round(.2 * i, 2), round(z + h * math.sin(2 * PI * (.2 * i / per + ph)), 4)) for i in range(int(T / .2) + 2)]
def b23_shake(p, q, t0, t1, *at, per=.066):
    """trembling between two poses on one place"""
    return [(round(t0 + per * i, 3), (q, p)[i % 2], *at, per) for i in range(int((t1 - t0) / per))]
b23_JOIN = (11.97, -.03, 1.22)
b23_PULL = [(0, b23_JOIN), (.55, b23_JOIN), (.85, (12.0, -.03, 1.22)), (1.95, (11.93, -.04, 1.30)), (2.15, (11.93, -.04, 1.30))]
b23_KEEP = (11.93, -.15, 1.35)                                              # where the two hands end up: between the two chests, seen from the camera
b23_HELD = b23_PULL[:3] + [(1.95, (11.95, -.08, 1.30)), (2.7, b23_KEEP), (3.7, (11.93, -.15, 1.365)), (4.7, b23_KEEP), (5.6, (11.93, -.15, 1.36))]
b23_R, b23_L = (12.18, -.05, 1.38), (12.18, .29, 1.25)
b23_KIT = dict(glove=dict(Y=0), hatoff=dict(J=1), soft=2.3)
# ---- b20
b20_H = dict(hip=(0, 0, .885), feet=A.APART)
b20_K = dict(feet=sym(-.46, .11, .03), toe=(1.2, 1.2))
b20_L = dict(hip=(0, 0, .13), feet=sym(-.80, .13, .03), toe=(1.4, 1.4), hands=sym(1.04, .07, .12))
b20_EL = [(-.7, .4, .1), (0, 1, -.15)]
b20_GR = [(.4, 1., .05), (-.6, .4, -.6)]
def b20_stay(deg):
    """the feet stay where they stood at 0 degrees while the body turns"""
    c, n = math.cos(math.radians(deg)), math.sin(math.radians(deg)); return [(c * x + n * y, c * y - n * x, z) for x, y, z in A.APART]
POSES_12_ = dict(
    # Juno on her knees: low over his hand, then the whole body goes back
    b20_low=P(**b20_K, hip=(-.20, 0, .36), lean=.95, curl=.4, nod=-.45, hands=sym(.48, .08, .20)),
    b20_heave=P(**b20_K, hip=(-.28, 0, .31), lean=.30, curl=-.3, nod=-.20, hands=sym(.48, .08, .38)),
    b20_puff=P(**b20_L, lean=1.46, curl=-.5, nod=-.75),
    b20_sunk=P(**b20_L, lean=1.50, curl=.1, nod=-.45),
    # the glove: fingertips, two tugs, off
    # the left forearm comes from the far side, so the bare fist closes round the TIP of the glove and does not lie behind it
    b20_tip=P(**b20_H, lean=.06, curl=.4, nod=.34, hands=[(.45, -.10, 1.21), (.23, -.17, 1.17)], el=b20_GR),
    b20_tug=P(**b20_H, lean=-.04, curl=.2, nod=.26, hands=[(.49, -.09, 1.25), (.25, -.16, 1.17)], el=b20_GR),
    b20_off=P(**b20_H, lean=-.12, curl=.0, nod=.18, tw=.10, hands=[(.53, -.04, 1.33), (.18, -.20, 1.13)], el=b20_GR),
    b20_toss=P(**b20_H, lean=.02, curl=.2, nod=.20, tw=.45, hands=[(-.12, .56, 1.18), (.34, -.24, 1.22)]),
    b20_bare=P(**b20_H, lean=.10, curl=.5, nod=.34, hands=[(.14, .28, .96), (.48, -.26, 1.26)], el=b20_EL),
    # the bare hand asks the water
    b20_left=P(hip=(-.04, 0, .785), lean=.62, curl=.4, nod=.20, tw=.15, hands=[(-.30, .20, .95), (.62, .02, .64)], el=b20_EL, feet=b20_stay(78)),
    b20_left1=P(hip=(-.04, 0, .775), lean=.74, curl=.5, nod=.30, tw=.15, hands=[(-.32, .20, .97), (.70, .08, .61)], el=b20_EL, feet=b20_stay(78)),
    b20_over=P(hip=(-.02, 0, .84), lean=.46, curl=.3, nod=.10, yaw=-.1, hands=[(.04, .32, .90), (.50, -.06, .92)], el=b20_EL, feet=b20_stay(10)),
    b20_right=P(hip=(-.04, 0, .80), lean=.62, curl=.4, nod=.20, hands=[(.02, .34, .88), (.60, -.18, .64)], el=b20_EL, feet=b20_stay(-45)),
    b20_yank=P(hip=(.05, 0, .76), lean=.95, curl=.0, nod=-.15, tw=.15, hands=[(-.14, .42, .98), (.76, -.18, .70)], el=b20_EL, feet=b20_stay(-45)),
    b20_yank1=P(hip=(.05, 0, .765), lean=.91, curl=.1, nod=-.10, tw=.11, hands=[(-.12, .42, .96), (.72, -.16, .71)], el=b20_EL, feet=b20_stay(-45)),
    # the breath, the spring, over and in
    b20_air=P(hip=(-.02, 0, .925), lean=-.28, curl=-.9, nod=-.45, hands=[(-.20, .40, 1.06), (-.16, -.44, 1.10)], feet=A.APART),
    b20_coil=P(hip=(-.08, 0, .70), lean=.62, curl=.6, nod=-.05, hands=[(-.22, .28, .86), (-.18, -.30, .88)], feet=A.APART),
    b20_down=P(hip=(.25, 0, 1.02), lean=2.60, curl=.1, nod=.25, hands=[(.74, .10, .14), (.80, -.08, .08)], feet=[(-.04, .10, 1.80), (-.16, -.10, 1.72)], toe=(1.4, 1.4)))
def b20_on(x, y, deg, first, *K):
    """somebody who stays on one place: (second, pose, how long)"""
    return [(-1, first, x, y, deg)] + [(t, p, x, y, deg, d) for t, p, d in K]
b20_WAY = [(0, (1.16, -.12, .09)), (.20, (1.16, -.12, .09)), (.58, (1.32, -.12, .22)), (.66, (1.32, -.12, .22)), (.86, (1.26, -.12, .13)), (.98, (1.26, -.12, .13)), (1.46, (1.68, -.12, .25)), (1.56, (1.68, -.12, .24)), (1.70, (1.66, -.12, .15)), (1.78, (1.66, -.12, .15)), (2.30, (2.10, -.14, .22)), (2.42, (2.10, -.14, .22)), (2.80, (2.16, -.22, .09)), (3.15, (2.16, -.22, .09)), (3.35, (2.19, -.22, .11)), (3.65, (2.16, -.22, .09))]
def b20_at(t):
    for (a, p), (b, q) in zip(b20_WAY, b20_WAY[1:]):
        if t < b: return tuple(mix(x, y, ss((t - a) / (b - a))) for x, y in zip(p, q))
    return b20_WAY[-1][1]
def b20_grip(hand, *off):
    """hands that stay on the way: a chain of short holds, each one goes over softly into the next"""
    T = [-1] + [round(i / 15, 3) for i in range(1, 58)]; O = [tuple(tuple(a + b for a, b in zip(b20_at(max(0, t + .03)), o)) for o in off) for t in T]
    return [(t, 9, hand, o if len(off) > 1 else o[0]) for t, o in zip(T, O)]
b20_ONHAND = TR((0, -.02, 0)) @ RX(-PI / 2)
b20_LIES = (-.55, .95, .08, 0, 80, 40)
# ---- r1a
POSES_13_ = dict(
    r1a_reach=P(hip=(-.03, 0, .88), lean=.48, curl=.6, nod=.40, hands=two((.34, .36, .74), (.70, -.20, .80)), feet=A.APART),       # his hand goes out to the burning house in the water
    r1a_back=P(hip=(-.06, 0, .90), lean=.20, curl=.5, nod=.40, hands=two((.28, .36, .80), (.36, -.32, .92)), feet=A.APART))
# ---- r1j
r1j_POSES = dict(r1j_nearly=P(**b15_H, lean=.17, curl=.2, nod=-.02, hands=two((.15, .21, .87), (.36, -.20, 1.02))))
r1j_reg = [A.POSES.update(r1j_POSES), SMO.BUSY.update(r1j_POSES)]
r1j_WIND = (-.95, .10)
# ---- r1k
r1k_sw = dict(hip=(0, 0, .92))
POSES_14_ = dict(
    # the LEFT hand (camera side) shades the eyes: seen from the side nothing hides behind the head
    r1k_peer=P(**r1k_sw, lean=.26, nod=.10, hands=two((.33, .15, 1.56), (.02, -.24, .84)), feet=two((-.16, .10, .10), (.06, -.10, .20)), toe=(.9, .9)),
    r1k_peer2=P(**r1k_sw, lean=.18, nod=.02, hands=two((.33, .15, 1.55), (-.04, -.24, .85)), feet=two((.04, .10, .20), (-.14, -.10, .10)), toe=(.9, .9)),
    # he swims up: arms reach, arms press down, the legs change
    r1k_up0=P(**r1k_sw, lean=.12, nod=-.40, hands=two((.30, .20, 1.72), (.26, -.20, 1.78)), feet=two((.16, .10, .32), (-.20, -.10, .06)), toe=(.7, 1.1)),
    r1k_up1=P(**r1k_sw, lean=.04, nod=-.45, hands=two((.06, .42, .92), (.04, -.42, .94)), feet=two((-.20, .10, .06), (.12, -.10, .22)), toe=(1.1, .7)),
    r1k_low=P(hip=(-.05, 0, .85), lean=.36, curl=1.1, nod=.80, hands=sym(.24, .21, .74), feet=A.APART),      # he sinks into himself, slowly, the whole stillness long
)
BUSY_14_ = {"r1k_peer", "r1k_peer2", "r1k_up0", "r1k_up1", "r1k_low"}
# ---- r1q
r1q_DN = [(-.4, .6, -.7)] * 2
POSES_15_ = dict(
    r1q_ycome=dict(POSES_2_["b25_ycome"], el=r1q_DN), r1q_ygasp=dict(POSES_2_["b25_ygasp"], el=r1q_DN), r1q_yweak=dict(POSES_2_["b25_yweak"], el=r1q_DN),
    r1q_pat=P(**b26_F, lean=.15, side=-.15, tilt=.16, curl=.5, nod=.18, yaw=-.4, tw=-.22, hands=[(.27, .12, .58), (.32, -.27, .68)]),                    # rain: her hand goes up his back once more
    r1q_rub=P(**b26_F, lean=.21, curl=.7, nod=.18, hands=[(.50, .08, .54), (.36, -.08, .46)], el=b26_OUT),                                             # drying: she warms her hands
    r1q_glance=P(**b26_F, lean=.08, side=-.08, tw=-.15, yaw=-.55, curl=.4, nod=.10, hands=[(.40, .07, .48), (.45, -.07, .52)], el=b26_OUT),              # and looks over to him
    r1q_deep=P(**b26_F, lean=.09, curl=.3, nod=.16, hands=sym(.34, .105, .66), el=b26_DN),                                                               # a breath in over the cup
    r1q_jlean=P(**b26_F, lean=.06, side=-.24, tw=-.45, tilt=.12, yaw=-.9, curl=.4, nod=.26, hands=[(.45, .06, .54), (.38, -.06, .45)], el=b26_OUT),      # sip: she leans over to see it
    r1q_rest=P(**b26_F, lean=.18, side=-.21, tilt=.20, curl=.7, nod=.24, hands=sym(.33, .105, .67), el=b26_DN))
BUSY_15_ = {"r1q_ycome", "r1q_ygasp", "r1q_yweak","r1q_pat", "r1q_rub", "r1q_glance", "r1q_deep", "r1q_jlean", "r1q_rest"}
r1q_T = 3.0
r1q_YR = [(.05, .08, -.02), (.05, .08, .0)] + [(.06, .08, .015)] * 3
r1q_HAND = (1.13, -.12, .125)
r1q_ICE =[(.74, -.20, .02, .50), (.80, -.24, .05, .62), (.85, -.19, .09, .52), (.89, -.25, .03, .58), (.94, -.22, .09, .64), (.98, -.26, .04, .50), (1.02, -.23, .02, .44), (.78, -.18, .08, .44), (.91, -.26, .07, .40), (.83, -.26, .01, .46), (.96, -.20, .11, .42), (.71, -.23, .06, .48)]
def r1q_chip(i, x, y, z):
    """a piece of frost: nowhere, then on the arm, then it falls into the water. The first three come loose a little earlier"""
    t = r1q_T - (.36, .24, .12)[i] if i < 3 else r1q_T; vx, vy, vz = .30 * math.sin(i * 2.3), -.10 - .12 * (i % 3), .45 + .12 * (i % 4)
    return [(0, AWAY + (0, 0, 0)), (t - .002, AWAY + (0, 0, 0))] + [(round(t + .05 * j, 3), (x + vx * .05 * j, y + vy * .05 * j, z + vz * .05 * j - 4.9 * (.05 * j) ** 2, 40 * i + 25 * j, 30 * j, 50 * i)) for j in range(10)] + [(t + .55, AWAY + (0, 0, 0))]
# ---- r1h
POSES_16_ = dict(
    # the mourners: small, slow, each in an own rhythm. The umbrella hand stays where it is, so the umbrella only sways
    r1h_sob=P(hip=(-.02, .02, .90), lean=.12, curl=1.0, nod=.66, hands=two((.08, .19, .84), (.44, -.17, 1.14))),       # sinks a little
    r1h_tear=P(hip=(.0, -.02, .92), lean=.03, curl=.6, nod=.38, hands=two((.27, .02, 1.42), (.43, -.17, 1.17)), el=[(-.1, .8, -.6), (-.4, -.5, -.8)]),   # wipes a tear with the free hand
    r1h_sigh=P(hip=(.0, .03, .92), lean=-.02, curl=.3, nod=.34, hands=two((.05, .20, .81), (.42, -.17, 1.18))),        # breathes in, head up a little
    r1h_bow1=P(hip=(-.02, .0, .90), lean=.11, curl=1.0, nod=.66, hands=two((.21, .05, 1.02), (.21, -.05, 1.04))),      # Juno presses her hands together and bends deeper
    r1h_watch1=P(lean=.12, curl=.6, nod=.60, yaw=-.12, tw=-.12, hands=[(.31, -.13, 1.33), (.09, -.21, .80)], el=[(-.1, .9, -.4), (-.9, -.3, -.3)]))
BUSY_16_ = {"r1h_sob", "r1h_tear", "r1h_sigh", "r1h_bow1", "r1h_watch1"}
def r1h_row(a, b): return dict(A=[st("r1g_umb", -.10, 1.2, 0)] + [(t, p, -.10, 1.2, 0, d) for t, p, d in a], B=[st("r1g_umb", 1.78, 1.60, 0)] + [(t, p, 1.78, 1.60, 0, d) for t, p, d in b])
# ---- r1d
r1d_PM = dict(tw=-.25, el=[(-.95, .25, -.3), (-.2, .8, -1.)], feet=A.APART, wr=(None, (.62, -1.04, -.11)))
r1d_palm = P(**r1d_PM, lean=.03, curl=.2, nod=.34, yaw=.85, hands=two((-.02, .24, .80), (.21, .24, 1.04)))
r1d_YK = (-.36, .10, -92)
r1d_LINE = [(x - .012, y - .018, z) for x, y, z in b6_LINE]
r1d_SHAKE = [(t, t + .01, "R", (-.2066, -.040, .686 + d)) for t, d in ((2.90, .022), (3.07, .018), (3.24, .014))]
r1d_WRIST = [(.90, 2.62, "L", (-.205, .065, .555)), (1.03, 2.47, "L", (-.212, .020, .585)), (1.16, 2.32, "L", (-.219, -.017, .612))]
r1d_cheek = P(**_SK, lean=.04, curl=.3, nod=.10, tilt=-.20, hands=two((.365, .150, 1.165), (.375, .010, 1.155)), el=b7_DN)
r1d_cheek1 = P(**_SK, lean=.05, curl=.5, nod=.22, tilt=-.34, side=.02, hands=two((.400, .165, 1.170), (.410, .025, 1.160)), el=b7_DN)
r1d_ylean = P(**_SK, lean=.17, curl=.5, nod=.12, hands=sym(.53, .07, 1.01), el=b7_DN)
r1d_yback = P(**_SK, lean=.02, curl=.3, nod=.20, tilt=-.10, hands=sym(.46, .07, 1.05), el=b7_DN)
r1d_peek2 = P(**_SK, lean=.05, side=-.17, tw=-.16, curl=.2, nod=.06, yaw=-.2, hands=sym(.45, .07, 1.05), el=b7_DN)
r1d_grub = P(**_SK, lean=.12, curl=.9, nod=.24, tilt=-.10, hands=two((.40, .065, .95), (.33, -.065, .95)), el=b7_DN)
r1d_gdeep = P(**_SK, lean=.04, curl=.3, nod=.10, tilt=.04, hands=two((.33, .065, .98), (.39, -.065, .98)), el=b7_DN)
r1d_read = P(**_SK, lean=.17, curl=.8, nod=.50, hands=sym(.42, .17, 1.05), el=b7_DN)
r1d_sway = P(**_SK, lean=.06, curl=.3, nod=.28, tilt=.14, side=.05, hands=sym(.38, .17, .95), el=b7_DN)
r1d_up2 = P(**_SK, lean=.12, curl=.3, nod=.02, tilt=-.14, hands=two((.42, .21, .96), (.42, -.13, 1.07)), el=b7_DN)
r1d_POSES = dict(r1d_palm=r1d_palm, r1d_cheek=r1d_cheek, r1d_cheek1=r1d_cheek1, r1d_ylean=r1d_ylean, r1d_yback=r1d_yback, r1d_peek2=r1d_peek2, r1d_grub=r1d_grub, r1d_gdeep=r1d_gdeep, r1d_read=r1d_read, r1d_sway=r1d_sway, r1d_up2=r1d_up2)
r1d_reg = [A.POSES.update(r1d_POSES), SMO.BUSY.update(r1d_POSES)]
# ---- r1p
def r1p_go(t): return .10 * math.sin(2 * math.pi * (.12 + t / 1.25 - .47))
def r1p_carry(t):
    n = .12 + t / 1.25; f = 4 * math.pi * n; go, lean, R, feet, toe = r1p_go(t), 1.08 + .07 * math.sin(f / 2 + .6), b24_pull(n % 1), [], []; hip = (go, 0, .92 + .025 * math.sin(f / 2))
    for sy, o in ((1, 0.), (-1, math.pi)): q = f + o; tt = 2.0 + .30 * math.sin(q); toe.append(tt); feet.append(b24_leg(sy, 34 + 23 * math.cos(q), .80 - .10 * max(0., math.cos(q - 1.25 * math.pi)) ** 2, tt, hip, lean))
    return P(hip=hip, lean=lean, curl=.15, nod=-.60 - .12 * math.sin(2 * math.pi * n), tw=.20 * math.sin(2 * math.pi * (n + .30)), hands=[(R[0] + go, R[1], R[2]), (.27 + go, -.49, .84)], el=[(-.05, 1, .12), (-.3, -1, .25)], feet=feet, toe=tuple(toe))
def r1p_borne(t):
    w = 2 * math.pi * t / 1.25; s, c = math.sin(w - .9), math.cos(w - .4); return P(hip=(r1p_go(t) / .95, 0, .92), lean=.98 + .07 * s, curl=.45 + .15 * c, nod=.12 + .12 * s, tilt=-.10, hands=[(-.02 + .12 * s, .18, .74 + .05 * c), (.08 + .10 * c, -.20, .68 + .04 * s)], el=[(-.95, .25, -.3), (-.95, -.25, -.3)], feet=[(-.66, .10, .46 + .12 * s), (-.61, -.10, .38 + .11 * c)], toe=(1.3, 1.3))
r1p_CLIPS = dict(r1p_swim=b24_clip(r1p_carry), r1p_towed=b24_clip(r1p_borne))
r1p_reg = [A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in r1p_CLIPS.items()}), A.CLIPS.update(r1p_CLIPS), A.AIRY.update(r1p_CLIPS), SMO.BUSY.update(r1p_CLIPS)]
# ---- r1e
r1e_ARM = dict(hands=two((-.17, .57, 1.02), (.20, -.44, 1.46)), el=[(-.2, .6, .9), (-.1, .5, -1.)], wr=(None, (.2, -.3, -1.1)), feet=A.APART)
r1e_load = P(**r1e_ARM, lean=.04, nod=.0)
r1e_fish = P(**{**r1e_ARM, "hands": two((-.17, .57, 1.02), (.25, -.42, 1.49))}, lean=.04, nod=.10, yaw=-.55, tilt=.06)
r1e_fish1 = P(**{**r1e_ARM, "hands": two((-.17, .57, 1.02), (.27, -.41, 1.53))}, lean=.03, nod=-.06, yaw=-.35, tilt=-.14)
r1e_un0 = P(**_SW, lean=1.50, curl=.5, nod=-.55, hands=two((.54, .15, .44), (.50, -.13, .42)), feet=two((-.60, .09, .56), (-.46, -.09, .36)), toe=(1., 1.))
r1e_un1 = P(**_SW, lean=1.50, curl=.6, nod=-.48, hands=two((.48, .15, .43), (.56, -.13, .44)), feet=two((-.46, .09, .36), (-.60, -.09, .56)), toe=(1., 1.))
r1e_CLIPS = dict(r1e_kick=_shk(r1e_un0, r1e_un1, .84))
r1e_cower = P(hip=(-.08, 0, .60), lean=.42, curl=1.2, nod=.40, hands=sym(.16, .15, 1.42), feet=sym(0, .10, 0), el=[(.45, .6, -.6)] * 2)
r1e_POSES = dict(r1e_cower=r1e_cower,r1e_load=r1e_load, r1e_fish=r1e_fish, r1e_fish1=r1e_fish1)
r1e_reg = [A.POSES.update(r1e_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in r1e_CLIPS.items()}), A.CLIPS.update(r1e_CLIPS), A.AIRY.update({"r1e_kick"}), SMO.BUSY.update({*r1e_POSES, *r1e_CLIPS})]
# ---- r1i
r1i_EL = [(-.9, .3, -.3), (-.55, .9, -.05)]
r1i_HIP = (.07, -.150, .90)
r1i_POSES = dict(
    r1i_push=P(lean=.10, curl=.7, nod=.46, tw=-.10, hands=[(.13, .19, .84), (.19, -.19, 1.04)], el=r1i_EL),
    r1i_hide=P(lean=.03, curl=.5, nod=.22, side=-.04, hands=[(.09, .20, .81), r1i_HIP], el=r1i_EL),
    r1i_peer=P(lean=-.03, curl=.3, nod=.04, yaw=-1.05, tw=-.20, hands=[(.08, .20, .81), r1i_HIP], el=r1i_EL),
    r1i_calm=P(lean=.04, curl=.5, nod=.18, yaw=-.55, tw=-.08, side=-.03, hands=[(.10, .19, .82), (.07, -.150, .88)], el=r1i_EL),
    r1i_jsee=P(lean=.10, curl=.2, nod=.12, yaw=-.35, tw=-.10, tilt=.12, hands=[(.21, .06, 1.03), (.19, -.05, 1.06)]),
    # ---- column, longer: Juno waits in the cold, rubs her hands and shifts her weight. He bends over the lines
    r1i_w1=b14_P(hip=(0, .025, .88), lean=.05, curl=.6, nod=.04, tilt=.10, side=.03, hands=[(.24, .045, 1.07), (.20, -.045, .97)]),
    r1i_w2=b14_P(hip=(0, -.02, .885), lean=.06, curl=.4, nod=.12, tilt=-.06, side=-.02, hands=[(.20, .045, .98), (.24, -.045, 1.06)]),
    r1i_w3=b14_P(hip=(0, .015, .885), lean=.11, curl=.7, nod=.36, tilt=.08, hands=[(.23, .045, 1.07), (.20, -.045, .99)]),
    r1i_bend=b14_P(lean=.13, curl=.7, nod=.52, tw=.10, hands=b14_move(b14_HL, .015, 0, .025)),
    r1i_near=b14_P(lean=.19, curl=.9, nod=.56, tw=.10, hands=b14_move(b14_HL, -.03, 0, .035)))
def r1i_low(H): return b14_P(hip=(0, 0, .885 + b14_ZP), lean=.20, curl=.4, nod=.34, hands=b14_move(H, 0, 0, b14_ZP), el=b14_ELP)
r1i_reg = [r1i_POSES.update(r1i_page=r1i_low(b14_HP), r1i_pageoff=r1i_low(b14_HO)),A.POSES.update(r1i_POSES), SMO.BUSY.update(r1i_POSES)]
# ---- r1o
r1o_FA, r1o_FB = [(-.20, .10, .06), (-.08, -.10, .03)], [(-.12, .10, .03), (-.18, -.10, .06)]
r1o_GA, r1o_GB = [(-.16, .10, .04), (-.26, -.10, .09)], [(-.22, .10, .08), (-.18, -.10, .04)]
r1o_POSES = dict(
    r1o_tug=P(hip=(0, 0, .92), lean=.22, curl=.2, nod=.26, tilt=.10, hands=two((.16, .24, .90), (.62, -.06, 1.24)), feet=two((-.26, .10, .20), (-.32, -.10, .28)), toe=(.9, .9)),      # the grip goes through her: the body follows her hand, the head lags behind
    r1o_y1=P(**b23_W, lean=.04, nod=.18, hands=[(.26, .36, 1.14), (.60, -.06, 1.20)], feet=b23_FB),
    r1o_draw=P(**b23_W, lean=-.10, curl=.1, nod=.08, hands=[(.44, .34, 1.20), (.26, -.10, 1.18)], feet=r1o_FB),
    r1o_hug=P(**b23_W, **b23_HUG, lean=.0, curl=.1, nod=.04, tilt=-.10, hands=[(.48, .34, 1.04), (.50, .06, 1.24)], feet=r1o_FA),
    r1o_tight=P(**b23_W, **b23_HUG, lean=.03, curl=.2, nod=.12, tilt=-.16, hands=[(.48, .34, 1.04), (.50, .06, 1.24)], feet=r1o_FB),
    r1o_tight1=P(**b23_W, **b23_HUG, lean=.0, curl=.15, nod=.07, tilt=-.13, hands=[(.48, .34, 1.04), (.50, .06, 1.24)], feet=r1o_FA),
    r1o_come=P(**b23_W, lean=.10, curl=.2, nod=.24, hands=[(.04, .26, .86), (.40, -.10, 1.18)], feet=[(-.34, .10, .14), (-.42, -.10, .20)]),
    r1o_rest=P(**b23_W, lean=.0, curl=.1, nod=.12, tilt=.14, hands=[(-.04, .25, .80), (.02, -.25, .80)], feet=r1o_GA),
    r1o_rest1=P(**b23_W, lean=.02, curl=.15, nod=.17, tilt=.17, hands=[(-.02, .25, .80), (.04, -.25, .81)], feet=r1o_GB))
r1o_reg = [A.POSES.update(r1o_POSES), A.AIRY.update(r1o_POSES), SMO.BUSY.update(r1o_POSES)]
r1o_R, r1o_L = (12.24, .0, 1.38), (12.22, .38, 1.25)
r1o_R1 = (12.22, .01, 1.39)
r1o_SHINE = dict(k="halo", t=-2, dz=0, r=2.5, a=.165, col="#ffb45e", dur=.1)
# ---- r1c
r1c_SPDN = RY(PI / 2 + .60)
r1c_POSES = dict(r1c_knock=P(lean=-.05, nod=-.26, hands=sym(.05, .19, .79)), r1c_back=P(lean=.0, nod=.05, tilt=.05, hands=sym(.05, .19, .79)),
                 r1c_ffoot=P(hip=(0, .06, .92), lean=-.02, side=.05, nod=.30, hands=two((.08, .25, 1.87), (.05, -.21, 1.89)), feet=two((.02, .13, 0), (.10, -.19, .30))))
r1c_reg = [A.POSES.update(r1c_POSES), SMO.BUSY.update(r1c_POSES)]
# ---- r1n
POSES_17_ = dict(
    r1n_plunge=P(hip=(.25, 0, .62), lean=1.75, nod=.2, hands=two((.62, .16, .10), (.70, -.10, .02)), feet=two((-.636, .10, 1.092), (-.755, -.10, .799)), toe=(2.6, 2.3)),       # head first, the legs stretched out behind him
    r1n_down=P(hip=(.25, 0, 1.02), lean=2.60, curl=.1, nod=.25, hands=[(.74, .10, .14), (.80, -.08, .08)], feet=[(-.248, .10, 1.82), (-.474, -.10, 1.673)], toe=(2.9, 2.7)))
BUSY_17_ = {"r1n_plunge", "r1n_down"}
r1n_reg = [A.AIRY.update({"r1n_plunge", "r1n_down"})]
# ---- r1f
r1f_shield1 = P(hip=(-.07, 0, .885), lean=-.09, nod=-.36, tilt=.06, hands=two((.22, .13, 1.70), (-.02, -.27, .90)), feet=A.APART)
r1f_shield2 = P(hip=(.01, 0, .875), lean=.15, curl=.3, nod=-.34, hands=two((.31, .07, 1.61), (.14, -.22, .84)), feet=A.APART)
r1f_SY = (-.12, .05, 0)
r1f_bite = P(lean=.07, side=-.05, curl=.3, nod=.20, hands=two((.34, .26, 1.85), (.41, -.05, 1.37)), el=[b10_LE, (-.1, .5, -1.)], feet=A.APART)
r1f_tear = P(lean=-.05, side=-.05, curl=.0, nod=-.05, hands=two((.34, .26, 1.85), (.46, -.10, 1.28)), el=[b10_LE, (-.1, .5, -1.)], feet=A.APART)
r1f_hide1 = P(hip=(0, .03, .905), lean=.04, side=.03, curl=.4, nod=.20, tilt=.10, hands=two((.12, .21, .86), (-.24, -.02, 1.00)), el=[(-.95, .25, -.3), (-.4, .9, .0)], feet=A.APART)
r1f_hide2 = P(hip=(0, -.02, .905), lean=-.05, curl=.1, nod=.0, tilt=-.06, hands=two((.03, .22, .81), (-.24, -.05, .93)), el=[(-.95, .25, -.3), (-.4, .9, .0)], feet=A.APART)
r1f_bench3 = P(**b11_S, lean=.24, curl=.7, nod=.46, yaw=.10, hands=[(.37, .02, .80), (.31, -.10, .74)])
r1f_bench4 = P(**b11_S, lean=.02, curl=.2, nod=-.02, yaw=.55, hands=[(.26, .12, .70), (.33, -.09, .75)])
r1f_POSES = dict(r1f_shield1=r1f_shield1, r1f_shield2=r1f_shield2, r1f_bite=r1f_bite, r1f_tear=r1f_tear, r1f_hide1=r1f_hide1, r1f_hide2=r1f_hide2, r1f_bench3=r1f_bench3, r1f_bench4=r1f_bench4)
r1f_reg = [A.POSES.update(r1f_POSES), SMO.BUSY.update(r1f_POSES)]
# ---- r1b
r1b_COUNTER = (.60, 1.95, 0)
r1b_BREAD = (1.04, 1.93, .912, 0, 0, 90)
r1b_POSES = dict(r1b_slice0=b3_P(lean=.12, curl=.5, nod=.34, hands=[(.42, .11, 1.01), (.40, -.08, 1.15)]), r1b_slice1=b3_P(lean=.16, curl=.6, nod=.38, hands=[(.42, .11, 1.01), (.47, -.06, 1.03)]))
r1b_reg = [A.POSES.update(r1b_POSES), SMO.BUSY.update(r1b_POSES)]
# ---- r1m
r1m_L = dict(hip=(0, 0, .13), feet=sym(-.92, .12, .03), toe=(1.4, 1.4), hands=sym(1.04, .07, .12))
POSES_18_ = dict(
    r1m_hang=P(hip=(0, 0, .24), lean=1.32, feet=sym(-.84, .10, -.12), toe=(1.3, 1.3), hands=two((.95, .10, .12), (1.05, -.06, .13)), nod=-.45),      # the belly on the edge, the legs stretched behind him over the water
    r1m_flat=P(**r1m_L, lean=1.48, nod=-.55), r1m_puff=P(**r1m_L, lean=1.42, curl=-.5, nod=-.75), r1m_sunk=P(**r1m_L, lean=1.48, curl=.1, nod=-.45),
    r1m_drop=P(hip=(-.12, 0, .22), lean=1.00, curl=.1, nod=-.40, feet=sym(-.76, .11, .03), toe=(1.3, 1.3), hands=sym(.75, .08, .20)))
r1m_reg = [A.AIRY.add("r1m_hang"), A.LOW.update({"r1m_flat", "r1m_puff", "r1m_sunk", "r1m_drop"})]
BUSY_18_ = {"r1m_hang", "r1m_flat", "r1m_puff", "r1m_sunk", "r1m_drop"}
r1m_WAY = [(0, (1.16, -.12, .09)), (.20, (1.16, -.12, .09)), (.58, (1.34, -.12, .19)), (.66, (1.34, -.12, .19)), (.86, (1.32, -.13, .13)), (.98, (1.32, -.13, .13)), (1.42, (1.76, -.15, .15)), (1.56, (1.78, -.15, .14)), (1.78, (1.78, -.16, .11)), (2.24, (2.13, -.18, .14)), (2.42, (2.14, -.18, .13)), (2.80, (2.16, -.22, .09)), (3.15, (2.16, -.22, .09)), (3.35, (2.18, -.22, .11)), (3.65, (2.16, -.22, .09))]
def r1m_at(t):
    for (a, p), (b, q) in zip(r1m_WAY, r1m_WAY[1:]):
        if t < b: return tuple(mix(x, y, ss((t - a) / (b - a))) for x, y in zip(p, q))
    return r1m_WAY[-1][1]
def r1m_grip(hand, *off):
    T = [-1] + [round(i / 15, 3) for i in range(1, 58)]; O = [tuple(tuple(a + b for a, b in zip(r1m_at(max(0, t + .03)), o)) for o in off) for t in T]
    return [(t, 9, hand, o if len(off) > 1 else o[0]) for t, o in zip(T, O)]
# ---- r1l
r1l_POSES = dict(
    r1l_knee=P(hip=(-.10, 0, .43), lean=1.02, curl=.25, nod=-.55, feet=sym(-.46, .12, .03), toe=(1.2, 1.2), hands=[(.50, .19, .05), (.54, -.17, .05)]),
    r1l_cr0=P(hip=(0, 0, .085), lean=1.46, nod=-.64, feet=sym(-.90, .13, .02), toe=(1.4, 1.4), hands=sym(1.0, .12, .06), el=b19_out),
    r1l_cr1=P(hip=(0, .02, .09), lean=1.44, nod=-.62, tw=.10, feet=[(-.90, .13, .02), (-.68, -.25, .03)], toe=(1.4, 1.4), hands=sym(1.0, .12, .06), el=b19_out),
    r1l_cr2=P(hip=(0, -.02, .09), lean=1.44, nod=-.62, tw=-.10, feet=[(-.68, .25, .03), (-.90, -.13, .02)], toe=(1.4, 1.4), hands=sym(1.0, .12, .06), el=b19_out),
    r1l_have=P(hip=(0, 0, .09), lean=1.40, nod=-.72, feet=sym(-.88, .17, .02), toe=(1.4, 1.4), hands=sym(1.0, .10, .12), el=b19_out),
    r1l_brace=P(hip=(0, 0, .10), lean=1.42, curl=-.1, nod=-.57, feet=sym(-.84, .20, .02), toe=(1.4, 1.4), hands=sym(1.0, .10, .12), el=b19_out))
r1l_reg = [A.POSES.update(r1l_POSES), A.LOW.update(r1l_POSES), SMO.BUSY.update(r1l_POSES)]
# ---- r1g
r1g_L = (.40, .20, .86)
r1g_POSES = dict(
    r1g_fork=P(**b12_SIT, lean=.20, curl=.3, nod=.32, hands=[r1g_L, (.32, -.07, 1.04)]),
    r1g_dig=P(**b12_SIT, lean=.24, curl=.3, nod=.36, hands=[r1g_L, (.344, -.06, 1.025)]),        # the nearer egg
    r1g_dig2=P(**b12_SIT, lean=.27, curl=.3, nod=.36, hands=[r1g_L, (.454, -.06, 1.025)]),        # the farther one
    r1g_bite=P(**b12_SIT, lean=.26, curl=.2, nod=.08, hands=[r1g_L, (.62, -.09, 1.06)]),        # the head comes to meet the fork, the glove stays in front of the face
    r1g_chew=P(**b12_SIT, lean=.12, curl=.2, nod=.20, hands=[r1g_L, (.60, -.16, .99)]),
    # ---- church: the mourners live, their right hands hold still because the umbrellas hang on them
    r1g_umb=P(lean=.04, curl=.8, nod=.50, hands=two((.06, .19, .80), (.43, -.17, 1.16))),       # like y_bowu, but the stick of the umbrella stands in front of the head and not in it
    r1g_glance=P(lean=.02, curl=.4, nod=.12, yaw=-.95, tw=-.20, hands=two((.06, .19, .80), (.43, -.17, 1.16))),
    r1g_cold=P(hip=(-.02, .02, .89), lean=.06, curl=1.0, nod=.56, hands=two((.22, .02, 1.10), (.45, -.17, 1.16))),
    r1g_sigh=P(hip=(.0, -.02, .90), lean=.0, curl=.4, nod=.28, hands=two((.08, .20, .82), (.43, -.17, 1.17))),
    r1g_tear=P(lean=.06, curl=.8, nod=.48, hands=[(.18, .06, .94), (.26, -.10, 1.40)]),
    r1g_tear1=P(lean=.08, curl=.9, nod=.52, hands=[(.18, .06, .95), (.25, -.04, 1.42)]),
    r1g_sob=P(lean=.10, curl=1.05, nod=.62, hands=[(.18, .06, .98), (.18, -.06, 1.00)]))
r1g_reg = [A.POSES.update(r1g_POSES), SMO.BUSY.update(r1g_POSES)]
def r1g_tool(a, far=.10): return ("Y", "hangR", TR((math.sin(a) * far, 0, math.cos(a) * far)) @ RY(a))
def r1g_on(a): return ("Y", "hangR", TR((math.sin(a) * .265, 0, math.cos(a) * .265)) @ RY(a))
def r1g_eaten(x, t0, t1, d, t2): return [(0, (x, .50, .820)), (t0, r1g_on(2.28), .07), (t1, r1g_on(-.80), d), (t2, AWAY)]
# ---- r2b
POSES_19_ = dict(
    r2b_leap=P(hip=(.25, 0, .90), lean=1.80, nod=.15, hands=two((1.13, .12, .40), (1.13, -.12, .36)), feet=two((-.605, .10, 1.30), (-.75, -.10, .80)), toe=(2.6, 2.1)),       # pushes off: arms ahead, both legs stretched, one higher than the other
    r2b_coil=P(hip=(-.08, 0, .70), lean=.62, curl=.6, nod=-.05, hands=[(.24, .27, .82), (.28, -.29, .82)], feet=A.APART),      # crouches, the arms already swing forward
    r2b_down=P(hip=(.25, 0, .90), lean=2.85, curl=.1, nod=.2, hands=two((.60, .09, -.10), (.62, -.09, -.12)), feet=two((-.056, .10, 1.745), (-.363, -.10, 1.592)), toe=(3.0, 2.7)))
BUSY_19_ = {"r2b_coil", "r2b_leap", "r2b_down"}
r2b_reg = [A.AIRY.update({"r2b_leap", "r2b_down"})]
def r2b_z(t):
    """height of the dive: one curve up and down without a stop, taken off the height of the hips in the pose"""
    u = t - .947; h = -.15 + 2.4 * u - 4.9 * u * u if t < 1.192 else .144 - 7.5 * (t - 1.192) ** 2; return round(h - mix(.70, .90, ss(clamp(u / .18))), 4)
# ---- r2a
r2a_ARM = dict(el=[(-.1, 1, -.5), (-.1, .5, -1.)], wr=(None, (.2, -.3, -1.1)), feet=A.APART)
r2a_HOLD = (.31, .33, 1.06)
r2a_SIT = dict(hip=(0, 0, .92), feet=two((.42, .15, .44), (.42, -.15, .44)), toe=(.6, .6))
r2a_D0, r2a_D1 = (.0, 4.12), (1.22, -1.36)
r2a_EL = [(-.9, .3, -.3), (-.85, .5, -.05)]
r2a_BACK = (-.17, -.09, .93)
POSES_20_ = dict(
    r2a_load=P(**r2a_ARM, lean=.04, nod=.0, hands=two(r2a_HOLD, (.20, -.50, 1.46))),
    r2a_fish=P(**r2a_ARM, lean=.04, nod=.10, yaw=-.55, tilt=.06, hands=two(r2a_HOLD, (.25, -.48, 1.49))),
    r2a_fish1=P(**r2a_ARM, lean=.03, nod=-.06, yaw=-.35, tilt=-.14, hands=two(r2a_HOLD, (.27, -.47, 1.53))),
    r2a_sit=P(**r2a_SIT, lean=.06, nod=.10, hands=sym(.17, .22, 1.10)),
    r2a_wave=P(**r2a_SIT, lean=-.04, nod=-.05, tilt=.10, hands=two((.10, .42, 1.86), (.17, -.22, 1.10))),
    r2a_wave1=P(**r2a_SIT, lean=-.02, nod=-.02, tilt=-.06, hands=two((.10, .58, 1.74), (.17, -.22, 1.10))),
    r2a_cough=P(lean=.16, curl=.7, nod=.34, hands=two((.22, .02, 1.40), (.12, -.17, 1.02))),
    r2a_cough1=P(hip=(-.02, 0, .89), lean=.30, curl=1.0, nod=.46, hands=two((.32, .02, 1.30), (.16, -.14, .98))),
    r2a_look=P(lean=.02, nod=-.08, yaw=-.60, hands=two((.10, .20, .84), (.12, -.15, 1.06))),
    r2a_push=P(lean=.10, curl=.7, nod=.46, tw=-.10, hands=[(.31, .11, 1.02), (.09, -.27, .92)], el=r2a_EL),
    r2a_hide=P(lean=.03, curl=.5, nod=.22, side=-.04, hands=[(.09, .20, .81), r2a_BACK], el=r2a_EL),
    r2a_peer=P(lean=-.03, curl=.3, nod=.04, yaw=-1.05, tw=-.20, hands=[(.08, .20, .81), r2a_BACK], el=r2a_EL),
    r2a_calm=P(lean=.04, curl=.5, nod=.18, yaw=-.55, tw=-.08, side=-.03, hands=[(.10, .19, .82), r2a_BACK], el=r2a_EL))
BUSY_20_ = {"r2a_load", "r2a_fish", "r2a_fish1", "r2a_sit", "r2a_wave", "r2a_wave1", "r2a_cough", "r2a_cough1", "r2a_look", "r2a_push", "r2a_hide", "r2a_peer", "r2a_calm"}
r2a_reg = [A.AIRY.update({"r2a_sit", "r2a_wave", "r2a_wave1"}), SMO.BUSY.update({"r2a_load", "r2a_fish", "r2a_fish1", "r2a_sit", "r2a_wave", "r2a_wave1", "r2a_cough", "r2a_cough1", "r2a_look", "r2a_push", "r2a_hide", "r2a_peer", "r2a_calm"})]
# ---- r3a
r3a_L = (.06, .34, .10)
def r3a_lie(knee, **k): return b3_P(**b3_LIE, feet=[(.76, .13, .02), (.62 - knee, -.10, .02)], **k)
def r3a_sit(**k): return P(**{"hip": (0, 0, .56), "feet": [(.40, .11, 0), (.40, -.11, 0)], "hands": [(.31, .17, .71), (.43, -.28, .885)], **k})
r3a_ARM = dict(el=[(-.1, 1, -.5), (-.1, -.8, -.8)], feet=A.APART)
r3a_HOLD = (.31, .36, 1.06)
r3a_UP = dict(hip=(0, 0, .92), feet=two((.52, .19, .44), (.52, -.19, .44)), toe=(.6, .6))
r3a_B0, r3a_B1, r3a_D0, r3a_D1 = (-.20, 2.95), (-.72, -1.30), (.0, 4.12), (1.20, -1.30)
POSES_21_ = dict(
    r3a_win=r3a_lie(0, yaw=-.75, nod=.10, hands=[r3a_L, b3_win(.20, .90)]),
    r3a_hurt=r3a_lie(.16, yaw=-.30, nod=.42, hands=[(-.10, .20, .34), (-.26, -.06, .50)]),
    r3a_hurt1=r3a_lie(.20, yaw=-.20, nod=.50, hands=[(-.12, .18, .36), (-.24, -.02, .46)]),
    r3a_win1=r3a_lie(.05, yaw=-.85, nod=.14, hands=[r3a_L, b3_win(.205, .84)]),
    r3a_nod=r3a_sit(lean=.24, curl=1.3, nod=.86, tilt=.12),
    r3a_wake=r3a_sit(lean=-.02, curl=.3, nod=.16, yaw=-.35, tilt=-.04, hands=[(.27, .20, .74), (.43, -.28, .885)]),
    r3a_near=r3a_sit(lean=.30, curl=.6, nod=.30, yaw=-.40, tilt=.05, hands=[(.36, .14, .72), (.43, -.28, .885)]),
    r3a_load=P(**r3a_ARM, lean=.04, nod=.0, hands=two(r3a_HOLD, (.34, -.44, 1.50))),
    r3a_fish=P(**r3a_ARM, lean=.04, nod=.10, yaw=-.55, tilt=.06, hands=two(r3a_HOLD, (.35, -.43, 1.52))),
    r3a_fish1=P(**r3a_ARM, lean=.03, nod=-.06, yaw=-.35, tilt=-.14, hands=two(r3a_HOLD, (.35, -.43, 1.55))),
    r3a_up=P(**r3a_UP, lean=.06, nod=.10, hands=sym(.20, .26, 1.02)),
    r3a_wave=P(**r3a_UP, lean=-.04, nod=-.05, tilt=.10, hands=two((.10, .42, 1.86), (.20, -.26, 1.02))),
    r3a_wave1=P(**r3a_UP, lean=-.02, nod=-.02, tilt=-.06, hands=two((.10, .58, 1.74), (.20, -.26, 1.02))),
    r3a_knees=P(hip=(-.10, 0, .84), lean=.70, curl=.5, nod=-.10, hands=sym(.20, .15, .60), feet=A.APART),
    r3a_knees1=P(hip=(-.09, 0, .86), lean=.60, curl=.3, nod=-.22, hands=sym(.20, .15, .61), feet=A.APART))
BUSY_21_ = {"r3a_win", "r3a_hurt", "r3a_hurt1", "r3a_win1", "r3a_nod", "r3a_wake", "r3a_near", "r3a_load", "r3a_fish", "r3a_fish1", "r3a_up", "r3a_wave", "r3a_wave1", "r3a_knees", "r3a_knees1"}
r3a_reg = [A.AIRY.update({"r3a_up", "r3a_wave", "r3a_wave1"}), SMO.BUSY.update({"r3a_win", "r3a_hurt", "r3a_hurt1", "r3a_win1", "r3a_nod", "r3a_wake", "r3a_near", "r3a_load", "r3a_fish", "r3a_fish1", "r3a_up", "r3a_wave", "r3a_wave1", "r3a_knees", "r3a_knees1"})]
# ---- r4: repairs after the review
r4_CR = [(-1., .75, .15), (-1., -.75, .15)]                                 # lying: the elbows low, beside the ribs, pointing to the feet
def r4_flat(**k): return P(**{"hip": (0, 0, .13), "lean": 1.46, "nod": -.35, "feet": [(-.93, .11, .04), (-.93, -.11, .04)], "toe": (1.3, 1.3), "hands": sym(.66, .33, .05), "el": r4_CR, **k})
def r4_beside(who, why, cam, at, lens, hand=.3):
    """goes along with somebody who is already running when the scene starts: no spring, so no jerk in the first pictures. cam and at are counted from their place on the ground"""
    path = travel([(0, cam, at, lens)], why, hand=hand)
    def fn(c, tr): x, y, *_ = c["where"](who, tr); o = Vector((x, y, 0)); p, a, n, roll = path["fn"](c, tr); return p + o, a + o, n, roll
    return dict(path, move="track", fn=fn)
r4_POSES = dict(
    # Juno comes out of the hole: hands flat beside her head, one leg pushes, then she sinks on them
    r4_out=P(hip=(0, 0, .10), lean=1.26, nod=-.45, hands=sym(.62, .32, .05), feet=sym(-.70, .10, -.60), el=r4_CR),
    r4_in=r4_flat(lean=1.38, nod=-.50, feet=[(-.70, .24, .05), (-.93, -.11, .04)]),
    r4_on=r4_flat(lean=1.38, nod=-.50, feet=[(-.93, .11, .04), (-.70, -.24, .05)]),
    r4_flat=r4_flat(nod=.05), r4_cough=r4_flat(lean=1.36, curl=.5, nod=-.18),
    r4_over=P(hip=(-.08, 0, .43), lean=1.06, curl=.3, nod=-.10, feet=sym(-.46, .12, .03), toe=(1.2, 1.2), hands=[(.52, .19, .05), (.56, -.17, .05)]),      # on her hands and knees, she looks down into the hole
    # hides: the hand goes round the OUTSIDE of the hip, then behind it
    # el: y PLUS is outwards for BOTH arms (the rig mirrors it). A minus there pulls the elbow into the belly
    r4_side=P(hip=(-.03, 0, .90), lean=-.02, nod=.05, yaw=.40, hands=two((.07, .20, .82), (.10, -.29, .93)), el=[(-.95, .25, -.3), (-.6, .8, -.1)], feet=A.APART),
    r4_past=P(hip=(-.02, 0, .90), lean=-.02, nod=.05, yaw=.42, hands=two((.06, .20, .81), (-.08, -.29, .91)), el=[(-.95, .25, -.3), (-.6, .85, 0)], feet=A.APART))
r4_reg = [A.POSES.update(r4_POSES), A.LOW.update({"r4_over", "r4_out", "r4_in", "r4_on", "r4_flat", "r4_cough"}), SMO.BUSY.update(r4_POSES)]
SHOTS = [
    sh(0, "hand", "lake", push((.0, -4.25, .95), (.0, -2.25, -.13), 26, "her hand is so near that we could touch it, and he, far behind, has his back to it: only we see it. The camera goes along with her because the water does", to=((.92, -4.25, .95), (.84, -2.25, -.13), 26), ease=(.12, .15), hand=.12),
       dict(Y=[st("h_up", 0, .30, 90), (.04, "b1_high", 0, .30, 90, .30), (.38, "h_down", 0, .30, 90, .15), (.98, "h_up", 0, .30, 90, .50), (1.55, "b1_high", 0, .30, 90, .32), (1.90, "h_down", 0, .30, 90, .15)],
            J=[(-1, "b1_hand", -2.177, -3.40, 12), (-.5, "u_hand", 26.323, -3.40, 12, 30.)]),        # the current carries her evenly (.95 m/s), without steps; twice her palm holds on to the ice and is torn off
       z=dict(Y=INW, J=-1.072), scale=dict(J=1.90), jump=dict(J=[(-1., 1000., 0.)]), cling=dict(J=[(.56, .64, "R", (.11, -3.38, -.145)), (1.34, 1.42, "R", (.85, -3.37, -.145))]), fingers=dict(J="open"), hatoff=dict(J=1), hit=[.52, 2.04], hitk=.22,
       fx=[snow(60), dict(k="splash", t=.52, at=(0, 1.0, 0), size=.7), dict(k="shards", t=.52, at=(0, 1.05, .05), n=12, size=1.3, col="#d4ecf8", v=(0, .3, 3.0)), dict(k="splash", t=2.04, at=(0, 1.0, 0), size=.8), dict(k="shards", t=2.04, at=(0, 1.05, .05), n=14, size=1.4, col="#d4ecf8", v=(0, .3, 3.2))], focus=1.25, fstop=9),
    sh(word("s1", "And", -.1), "wrong", "lake", push((1.9, -3.2, .72), (.48, 0, .30), 52, "he feels the ice and looks everywhere, and we already know that she is behind his back", by=.12),
       dict(Y=[st("h_down", .30, 0, 14), (.22, "b1_feel", .30, 0, 0, .38), (.95, "b1_feel2", .30, 0, 0, .55), (1.75, "b1_seek", .28, 0, -30, .42), (2.95, "b1_seek", .28, 0, 54, .50), (3.75, "b1_lost", .28, 0, 70, .60)]),
       z=dict(Y=INW), fx=[snow(80), dict(k="splash", t=0, at=(1.0, -.05, -.10), size=.34, n=16), breath("Y")]),
    sh(word("s2", None, -.1), "mirror", "lake", hold((-1.25, -.95, 1.60), (.50, -.46, -.16), 65, "in the black water he sees everything he can do, and none of it helps"),
       dict(Y=[st("b1_look", -.55, .05, 0), (.08, "b1_touch", -.55, .05, 0, .30), (.55, "b1_look", -.55, .05, 0, .45), (1.15, "r1a_reach", -.55, .05, 0, .50), (1.90, "r1a_back", -.55, .05, 0, .45), (2.75, "b1_sunk", -.55, .05, 0, .50)]), z=dict(Y=INW), fstop=9,
       lay=dict(crate=b1_seen(b1_on((0, 0, 0)), b1_fire - .45, b1_catch - .35, 0), roof=b1_seen(b1_on((-.32, -.286, .44)), b1_fire - .45, b1_catch - .35, 0),
                crane=b1_seen((.28, .28, -.12, -90, 0, 110), b1_catch - .10, 2.88, 0, 1.), glove=b1_seen((.54, -.20, -.11, 0, -90, 14), b1_catch - .16, 2.88, 0, 2.), pencil=b1_seen((.92, -.105, -.12, 0, -90, 14), b1_catch - .16, 2.88, 0, 2.)),
       size=dict(crate=.55, roof=.13, crane=.075, glove=.85, pencil=4.0),
       fx=[dict(k="ring", flat=1, t=.30, at=(.01, -.19, -.17), size=.40, dur=1.5, col="#35587a"), dict(k="flames", t=b1_fire - .25, at=(.44, -.23, .13), n=11, w=.24, size=-.34, dur=b1_catch - .30 - b1_fire + .25), dict(k="ring", flat=1, t=b1_catch - .25, at=(.45, -.25, -.17), size=.42, dur=1.2, col="#35587a"), dict(k="ring", flat=1, t=2.86, at=(.45, -.25, -.17), size=.5, dur=1.4, col="#35587a")]),
    sh(word("s2", "None"), "where", "lake", push((0, -4.2, 7.6), (0, .75, 0), 48, "from above there is only white and one small person", to=((0, -3.8, 10.6), (0, 1.9, 0), 46)),
       dict(Y=[st("b1_seek", -.12, 0, 0), (.10, "b1_seek", -.12, 0, 100, .85), (1.05, "b1_lost", -.12, 0, 190, .80), (1.95, "b1_seek", -.12, 0, 290, .70), (2.75, "b1_fist", -.12, 0, 0, .60)]), z=dict(Y=INW), fx=[snow(90)]),
    sh(word("s3", None, -1.0), "slab", "under", hold((-.95, -2.35, -1.15), (.02, .05, 2.05), 27, "from her side the help looks like a falling weight"), dict(), look="underlight",
       lay=dict(slab=[(round(i / 30, 4), b2_slab(i / 30)) for i in range(57)], hat=[(0, (-1.9, -1.15, .95, 30, 25, 0)), (1.9, (1.15, -.95, 1.30, 75, -20, 80))]), size=dict(slab=1.55, hat=1.3), lit=dict(hat=.16),
       fx=[drift(n=190), bub((.1, 0, 2.3), 34), bub((-.3, -.7, .6), 26, t=.75)], fstop=8.0),
    sh(word("s3", "and", -.1), "pullback", "lake", push((1.95, -2.45, .42), (.50, 0, .62), 46, "he understands what his strength would do", by=.20, t=(.12, .85)),
       dict(Y=[st("b2_high", b2_X, 0, 0), (.04, "b2_wind", b2_X, 0, 0, .34), (.44, "b2_stop", b2_X, 0, 0, .18), (.98, "b2_back", b2_X, 0, 0, .50), (1.50, "b2_catch", b2_X, 0, 0, .34), (1.95, "b2_hold", b2_X, 0, 0, .55), (2.90, "b2_stare", b2_X, 0, 0, .90)]),
       z=dict(Y=INW), focus="Y", fstop=5.6, fx=[snow(90), breath("Y", .9), dict(k="ring", flat=1, t=.62, at=(.35, -.05, -.17), size=.45, dur=1.4, col="#7f9cba")]),
    sh(word("s4", None, -.1), "steady", "lake", hold((1.72, -1.12, .46), (.80, 0, .17), 52, "two hands that should shake and do not"),
       dict(Y=[st("b2_edge0", b2_X, 0, 0), (.25, "b2_edge1", b2_X, 0, 0, 1.5)]), z=dict(Y=INW), cling=dict(Y=[(-1, 99, "both", ((b2_X + .60, .17, .08), (b2_X + .60, -.17, .08)))]),
       lay={f"snowball{i + 1}": b2_flake(*q[:4]) for i, q in enumerate(b2_FL)}, size={f"snowball{i + 1}": q[4] for i, q in enumerate(b2_FL)},
       fx=[snow(130), breath("Y", 1.2, size=.8)], fstop=3.2, focus=(.92, -.14, .10)),
    sh(word("s4", "You", -.1), "notcold", "lake", push((1.90, -2.35, .72), (.52, 0, .50), 50, "the thing that should save him is the thing that is wrong", by=.14),
       dict(Y=[st("b2_edge1", b2_X, 0, 0), (.15, "b2_lift", b2_X, 0, 0, .55), (.95, "b2_turn", b2_X, 0, 0, .50), (1.75, "b2_turn2", b2_X, 0, 0, .55), (2.62, "b2_cock", b2_X, 0, 0, .42), (3.04, "b2_wind", b2_X, 0, 0, .75), (3.94, "b2_swing", b2_X, 0, 0, .30), (4.20, "b2_strike", b2_X, 0, 0, .46)]),
       z=dict(Y=INW), focus="Y", fstop=5.6, fx=[snow(90), breath("Y", 1.4)]),
    sh(sec(27), "stove", "kitchen", hold(*C_STOVE, "the same hand and the same movement, ten years earlier"),
       dict(YK=[st("b3_high", *ATSTOVE), (-.12, "b3_near", *ATSTOVE, .42), (.80, "b3_peek", *ATSTOVE, .45), (1.46, "s_touch", *ATSTOVE, .14), (1.84, "b3_snap", .84, .45, 0, .15), (2.06, "b3_clutch", .80, .45, 0, .24), (2.50, "b3_stamp", .80, .45, 0, .24), (2.80, "b3_clutch", .80, .45, 0, .24), (3.20, "b3_rock", .80, .45, 0, .34), (3.70, "b3_clutch", .80, .45, 0, .40)]), look="kitwarm", fire=.75),
    sh(word("s6", None, -1.2), "bucket", "kitchen", push((.52, -2.55, 1.02), (.68, -.05, .60), 47, "somebody stays with him while it hurts", by=.10),
       dict(YK=[st("b3_dip", .32, -.18, 0), (.15, "b3_dip2", .32, -.18, 0, .4), (.80, "b3_dip", .32, -.18, 0, .35), (1.25, "b3_dipup", .32, -.18, 0, .45)], G=[st("b3_gkneel", *b3_KNEEL), (.40, "b3_ghand", *b3_KNEEL, .5), (1.20, "b3_gpat", *b3_KNEEL, .25), (1.48, "b3_ghand", *b3_KNEEL, .28)]), look="kitwarm", fire=.75, lay=dict(bucket=[(0, (.63, -.42, 0))]), size=dict(bucket=.85)),
    sh(word("s6", "and", -.1), "allnight", "attic", hold((.05, -.45, 1.55), (.52, 1.80, .80), 43, "the whole night in one still picture: one is awake, one stays"),
       dict(YK=[st("r3a_win", *b3_BED), (.25, "r3a_hurt", *b3_BED, .55), (.90, "r3a_hurt1", *b3_BED, .35), (1.30, "r3a_hurt", *b3_BED, .30), (1.75, "r3a_win1", *b3_BED, .75), (2.60, "r3a_win", *b3_BED, .60)],
            G=[st("b3_doze", *b3_CHAIR), (.05, "r3a_nod", *b3_CHAIR, .75), (.95, "r3a_wake", *b3_CHAIR, .28), (1.50, "r3a_near", *b3_CHAIR, .60), (2.35, "b3_doze2", *b3_CHAIR, .80)]), z=dict(YK=.50, G=-.03)),
    sh(word("s7", None, -.1), "leans", "kitchen", hold((-.40, -2.60, 1.10), (.62, .50, .90), 46, "he leans on fire as if it were a table"),
       dict(YK=[st("b3_lean", *ATSTOVE), (.10, "b3_leanlow", *ATSTOVE, .45), (.85, "b3_leanlook", *ATSTOVE, .45)], G=[st("r1b_slice0", *r1b_COUNTER)] + [(round(.05 + .35 * i, 2), f"r1b_slice{(i + 1) % 2}", *r1b_COUNTER, .28) for i in range(5)]), look="kitmorn", fire=.5,
       lay=dict(bread=[(0, r1b_BREAD)]), fx=[dict(k="smoke", t=.7, at=("YK", "R"), size=.55, n=5, col="#c4c0c8")]),
    sh(word("s7", "and", -.1), "smoke", "kitchen", travel([(0, (1.72, -1.75, 1.22), (.62, .55, .92), 40), (.30, (1.70, -1.80, 1.22), (.60, .55, .92), 40), (.62, (1.35, -2.25, 1.25), (.40, .47, .96), 41), (1, (1.30, -2.15, 1.25), (.42, .47, .98), 42)], "we stand at the hot stove and see Grandpa come for him", hand=.1),
       dict(YK=[st("b3_leanlook", *ATSTOVE), (.30, "b3_ask", *ATSTOVE, .35), (1.45, "b3_leanlook", *ATSTOVE, .35), (2.62, "b3_kick", .55, .47, 0, .55), (3.25, "s_hang", .55, .47, 0, .45), (3.90, "b3_dangle", .55, .47, 0, .45)],
            G=[st("r1b_slice1", *r1b_COUNTER), (.02, "stand", *r1b_COUNTER, .22), (.20, "stand", -.25, 1.50, -40, .92),(1.15, "b3_gshock", -.25, 1.50, -40, .24), (1.58, "b3_greach", .22, .47, 0, .78), (2.36, "b3_ggrab", .24, .47, 0, .22), (2.62, "b3_glift", .12, .47, 0, .55), (3.45, "b3_gsee", .12, .47, 0, .5)]),
       z=dict(YK=[(0, 0), (2.62, 0), (3.17, .30), (3.6, .28)]), ride=dict(YK=dict(t=2.62)), look="kitmorn", fire=.5, lay=dict(bread=[(0, r1b_BREAD)]), fx=[dict(k="smoke", t=-3, at=("YK", "R"), size=.75, n=7, col="#c4c0c8")]),
    sh(word("s8", None, -.1), "juno", "kitchen", push((-.10, -2.35, 1.05), (.24, .35, .72), 66, "a new friend and a new notebook", by=.08),
       dict(JK=[st("b4_hug", *STOOL, 0), (.22, "b4_lay", *STOOL, 0, .42), (.78, "b4_open", *STOOL, 0, .28), (1.16, "b4_ear", *STOOL, 0, .32), (1.58, "b4_write", *STOOL, 0, .36)],
            YK=[st("b4_wait", .76, .30, 180), (.62, "b4_peek", .76, .30, 180, .50), (1.45, "b4_peek2", .76, .30, 180, .50)]),
       look="kitmorn", show=("stool",), z=dict(JK=ZST), hold=dict(nbclosed=[(0, ("JK", "both", NBC)), (.22, ("JK", "both", NB), .42), (.86, AWAY)], nbblank=[(0, AWAY), (.86, ("JK", "both", NB)), (1.16, ("JK", "both", TR((.16, .01, -.225)) @ NB), .32), (1.58, ("JK", "both", TR((0, -.09, -.04)) @ NB), .36)], pencil=[(0, ("JK", "head", b4_EAR)), (1.46, ("JK", "R", PENCIL), .10)]), size=dict(nbclosed=KID, nbblank=KID)),
    sh(word("s8", "Things", -.1), "page1", "kitchen", push((.12, .28, 1.36), (.205, .28, .62), 54, "the rule gets its first line", by=.13),
       dict(JK=[st("b4_hold", -.25, .35, 0)], YK=[st("b4_byside", .12, -.34, 90), (1.95, "b4_tapup", .12, -.34, 90, .40)]),
       look="kitmorn", show=("stool",), z=dict(JK=.02), lay=dict(nbfront=[(0, (.17, .35, .62, 0, -7, 0))]), fingers=dict(YK="open", JK="open"), ache=.12,
       cling=dict(JK=[(-1, 99, "L", (.06, .675, .635))] + b4_way("R", [(0, (.165, .20, .675)), (1.05, (.160, .02, .675)), (1.45, (.165, .02, .69)), (1.80, (.06, .022, .650))]),
                  YK=b4_way("R", [(2.15, (.235, -.04, .82)), (2.42, (.248, .066, .722)), (2.60, (.245, .058, .780)), (2.76, (.248, .066, .722)), (3.05, (.246, .060, .745)), (3.30, (.248, .066, .722)), (3.70, (.246, .052, .724))])), fstop=5.6),      # the finger lies ON the page, it does not go into the paper
    sh(word("s9", None, -.1), "dance", "kitchen", orbit((.60, -.20, .78), "the happiest moment, the room turns with them", -30, 24, r=2.75, h=.80, z=(.28, .28), lens=56),
       dict(YK=[st("b4_groove", *b4_Y), (1.62, "b4_wide", *b4_Y, .35)], JK=[st("b4_groove1", *b4_J), (.1, "b4_groove", *b4_J, .2), (1.42, "b4_grab", *b4_J, .26), (1.86, "b4_aim", *b4_J, .34)]),
       later="the same evening: the lamp is on and they dance", blur=.5, look="kitwarm", jump=dict(YK=[(-.18, .40, .17), (.80, .38, .15)], JK=[(-.14, .40, .15), (.74, .38, .17)]),
       cling=dict(JK=[(1.62, 1.82, "R", (1.23, .135, .84))]), hold=dict(cup=[(0, (1.25, .22, .785, 90))], spoon=[(0, ("cup", TR((0, 0, .07)) @ RX(.18))), (1.74, ("JK", "hangR", b4_SP), .24)])),
    sh(word("s9", "It's", -.1), "spoon", "kitchen", push((.42, -2.70, 1.02), (.64, -.20, .80), 64, "the best rule in the world and the best friend for it", by=.14),
       dict(YK=[st("b4_wide", *b4_Y), (.02, "b4_chest", *b4_Y, .30), (1.12, "b4_chest2", *b4_Y, .30), (2.15, "b4_ylaugh", *b4_Y, .30)],
            JK=[st("b4_aim", *b4_J), (.42, "b4_poke", *b4_J, .15), (.72, "b4_aim", *b4_J, .26), (1.45, "b4_poke", *b4_J, .15), (2.25, "b4_jlaugh", *b4_J, .32)]),
       look="kitwarm", cling=dict(JK=[(.55, .64, "R", (.64, -.20, 1.08)), (1.58, 1.95, "R", (.69, -.20, 1.05)), (2.30, 9, "R", (.72, -.16, .70))]), hold=dict(cup=[(0, (1.25, .22, .785, 90))], spoon=[(0, ("JK", "hangR", b4_SP)), (1.95, ("JK", "hangR", r1c_SPDN), .28)])),
    sh(word("s10", None, -.1), "bees", "garden", hold((.66, -1.28, 1.16), (-.10, .5, 1.12), 40, "near enough to see that his second scarf is alive, and he eats an apple"), dict(
        YK=[st("b5_bite", 0, .5, -18), (.22, "b5_chew", 0, .5, -18, .34), (.80, "b5_str0", 0, .5, -18, .32), (1.16, "b5_str1", 0, .5, -18, .26), (1.46, "b5_str0", 0, .5, -18, .26)],
        JK=[st("b5_note0", -1.9, 2.35, -60), (.2, "b5_note1", -1.9, 2.35, -60, .3), (.6, "b5_note0", -1.9, 2.35, -60, .3), (1.0, "b5_note1", -1.9, 2.35, -60, .3), (1.4, "b5_note0", -1.9, 2.35, -60, .3)]),
        bees=dict(YK=1), lay={f"bread{i + 1}": b5_bee(i) for i in range(12)}, hold=dict(apple=[(0, ("YK", "R", TR((0, 0, .03))))], nbblank=[(0, ("JK", "both", NB))]), size=dict(nbblank=KID, **{f"bread{i + 1}": .30 for i in range(12)})),
    sh(word("s10", "Number", -.1, 1), "toe", "attic", push((-1.00, -.95, .95), (-.52, 1.55, .56), 36, "the bed loses against a toe: he stands left, the bed has the whole right side to fall down", by=.07), dict(
        YK=[st("stand", -2.20, 1.30, 0), (-.60, "b5_stub", -1.42, 1.30, 20, .95), (.46, "b5_down", -1.42, 1.30, 20, .22), (.78, "b5_flinch", -1.47, 1.30, 20, .16), (1.12, "b5_see", -1.47, 1.30, 20, .30), (1.52, "b5_shrug", -1.47, 1.30, 20, .28)]), look="atticday", swap=[(.76, "bed", "bedbroken")], hit=[.37, .77], hitk=.6,
        fx=[dict(k="star", t=.36, at=(-1.02, 1.46, .10), size=.32), dict(k="dust", t=.75, at=(-.75, 1.55, .06), n=16, size=1.3), dict(k="dust", t=.76, at=(.55, 1.55, .06), n=16, size=1.3), dict(k="shards", t=.76, at=(-.6, 1.6, .35), n=12, size=.9, col="#7a5238", v=(0, -.5, 2.2)), dict(k="shards", t=.77, at=(.6, 1.6, .35), n=8, size=.8, col="#7a5238", v=(.3, -.4, 2.0))]),
    sh(word("s10", "Number", -.1, 2), "bike", "garden", push((.20, -2.05, 1.22), (2.45, .28, .72), 32, "we ride behind him to the hedge and then have time to read his shape in it", to=((.52, -.06, .98), (3.2, .60, .92), 36), t=(.05, .36), ease=(.3, .5)), dict(
        YK=[st("k_bike", b5_bx(-.50), b5_RY, 0), (-.50, "k_bike!", b5_bx(-.24), b5_RY, 0, .26), (-.24, "k_bike", b5_bx(.02), b5_RY, 0, .26), (.02, "k_bike!", b5_bx(.28), b5_RY, 0, .26), (.28, "k_bike", b5_bx(.54), b5_RY, 0, .26), (.54, "fall", 3.20, .2, 0, .20), (.74, "fall", 4.30, .2, 0, .28), (1.05, "stand", 3.66, 1.02, 180, .62), (1.74, "b5_peek", 3.66, 1.02, 180, .22), (2.62, "b5_peek1", 3.66, 1.02, 180, .34), (3.40, "b5_peek2", 3.66, 1.02, 180, .40)]),
        z=dict(YK=[(0, .02), (.54, .02), (.72, .10), (1.0, .0), (1.72, 0), (1.96, .56), (2.12, .52), (2.24, .34), (2.36, .36), (2.60, .60), (2.80, .56), (3.4, .56), (3.7, .60), (4.2, .57)]),
        cling=dict(YK=b5_bars() + [(1.92, 99, "L", (3.40, .87, 1.33)), (1.92, 99, "R", (3.40, 1.17, 1.33))]), lay=dict(bike=b5_keys(b5_bike, 0, 2.4)), size=dict(bike=.80), without=("frame", "swingseat"), swap=[(.70, "hedge", "hedgehole")], hit=[.60], hitk=.7,
        fx=b5_TOP + [dict(k="dust", t=.62, at=(3.0, .2, .70), n=20, size=1.2, col="#5d9444"), dict(k="shards", t=.64, at=(3.0, .2, .8), n=24, size=.55, col="#5d9444", v=(-.35, .1, 2.4)), dict(k="shards", t=.80, at=(2.95, .2, 1.1), n=12, size=.5, col="#3f6f30", v=(-.2, .1, 2.6)), dict(k="shards", t=1.84, at=(3.05, 1.0, 1.32), n=9, size=.5, col="#5d9444", v=(-.8, 0, 1.4)), dict(k="shards", t=2.50, at=(3.05, 1.0, 1.32), n=6, size=.5, col="#5d9444", v=(-.7, 0, 1.0))]),
    sh(word("s11", None, -.1), "ball", "gymhall", hold((-.05, -2.85, 1.02), (-.28, .1, .82), 38, "the hall holds its breath, he does not even blink"), dict(
        YK=[st("b5_still", .75, 0, 180), (.29, "r1c_knock", .75, 0, 180, .08), (.40, "r1c_back", .75, 0, 180, .42), (1.12, "b5_stilldown", .75, 0, 180, .4)], A=[(-1, "k_throw0", -1.85, 0, 0), (-.16, "k_throw1", -1.85, 0, 0, .18), (.42, "b5_stare", -1.85, 0, 0, .35)], B=[st("b5_wait", 1.75, 1.1, 180), (.24, "b5_brr", 1.75, 1.1, 180, .16), (1.0, "b5_wait", 1.75, 1.1, 180, .4)]), scale=dict(A=.68, B=.68),
        lay=dict(dodgeball=b5_keys(b5_hitball, 0, 1.7)), hit=[.30], hitk=.45, fx=[dict(k="star", t=.29, at=(.56, -.05, 1.15), size=.55), dict(k="dust", t=1.08, at=(.35, 0, .02), n=6, size=.45)]),
    sh(word("s11", "The", -.1), "roll", "gymhall", push((-1.35, -3.15, 1.20), (.95, .15, .66), 34, "even the ball wants to leave, and the camera leans after it like the three of them", to=((-.85, -2.85, 1.10), (2.05, .12, .68), 35), t=(.05, .80)), dict(
        YK=[st("b5_stilldown", .75, 0, 180), (.30, "b5_still", .75, 0, -110, .45), (.95, "b5_still", .75, 0, -12, .45)], A=[st("b5_stare", -1.45, .45, 0), (.35, "b5_wait", -.25, .80, 0, 1.25), (2.35, "b5_hair", -.25, .80, 0, .45)], B=[st("b5_wait", 1.95, 1.2, 180), (.70, "b5_wait", 2.20, 1.15, -95, .45), (1.35, "b5_wait", 2.35, 1.15, -15, .45)]), scale=dict(A=.68, B=.68),
        lay=dict(dodgeball=b5_keys(b5_roll, 0, 4.4)), eyes=dict(YK=b5_look(), A=b5_look(), B=b5_look())),
    sh(word("s12", None, -.1), "nerves", "kitchen", rack((-.55, -.90, 1.18), (-2.55, .76, 1.05), 60, "in front she reads how it works, behind her it happens", 2.5, 3.45, 2.45, .45),
       dict(JK=[st("b6_read", *SEATL)],
            YK=[st("stand", -2.80, 1.72, 180), (.45, "b6_hug", -2.80, 1.72, 180, .50), (1.10, "b6_hug2", -2.80, 1.72, 180, .28), (1.42, "b6_heave", -2.80, 1.72, 180, .42), (1.88, "k_fridge", -2.80, 1.72, 180, .42), (2.38, "b6_dip", -2.80, 1.72, 180, .18), (2.62, "b6_f0", -2.80, 1.72, 180, .35), (3.1, "b6_f1", -2.80, 1.72, 180, .5)]),
       look="kitmorn", z=dict(JK=ZKJ), without=("fridge",), hold=dict(book=[(0, ("JK", "both", b6_BOOK))]),
       lay=dict(fridge=[(0, (-3.45, 1.80, 0)), (1.42, (-3.45, 1.80, 0)), (1.86, (-3.46, 1.77, .62)), (2.02, (-3.46, 1.76, .84)), (2.14, (-3.40, 1.75, 1.10)), (2.24, (-3.20, 1.74, 1.30)), (2.40, (-2.83, 1.72, 1.31)), (2.54, (-2.83, 1.72, 1.255)), (2.92, (-2.83, 1.72, 1.29)), (3.6, (-2.84, 1.72, 1.285))]), fstop=1.4),
    sh(word("s12", "The", -.1), "fridge", "kitchen", push((-.02, -4.2, 1.20), (.22, -.35, 1.40), 44, "the smallest arms in the house and the heaviest thing", by=.11),
       dict(YK=[st("b6_f0", -.15, -.35, 0), (.05, "b6_f1", -.15, -.35, 0, .75), (.85, "b6_f0", -.15, -.35, 0, .70), (1.80, "b6_flook", -.15, -.35, 0, .28), (2.32, "r1c_ffoot", -.15, -.35, 0, .32)],
            G=[st("b6_sweep", 1.0, -.45, 180), (1.52, "b6_taps", 1.0, -.45, 180, .15), (2.45, "b6_below", 1.0, -.45, 180, .20)]),
       later="a little later: he has carried it into the middle of the room, and Grandpa sweeps", look="kitmorn", without=("fridge",), hold=dict(fridge=[(0, ("YK", "both", TR((0, 0, .06))))], broom=[(0, ("G", "both", b6_BROOM))])),
    sh(word("s13", None, -.1), "late", "kitchen", hold((.02, -2.30, 1.06), (-.04, -.34, .93), 66, "she looks for a muscle and finds none"),
       dict(YK=[st("b6_strong", -.40, -.30, -12), (1.35, "b6_seearm", -.40, -.30, -12, .45), (2.15, "b6_seearm2", -.40, -.30, -12, .45), (2.85, "b6_seearm", -.40, -.30, -12, .5)],
            JK=[st("b6_pinch", .25, -.30, 180), (1.10, "b6_n0", .40, -.30, 180, .42), (1.55, "b6_no", .40, -.30, 180, .20), (2.30, "b6_note", .40, -.30, 180, .28)]),
       look="kitmorn", cling=dict(JK=[(-1, .30, "L", (-.27, -.45, .85)), (.42, 1.02, "L", (-.285, -.44, .865))]),
       hold=dict(nbclosed=[(0, ("JK", "hangR", RX(.3))), (1.34, AWAY)], nbblank=[(0, AWAY), (1.34, ("JK", "both", NB))], pencil=[(0, AWAY), (1.34, ("JK", "R", PENCIL))]), size=dict(nbclosed=KID, nbblank=KID)),
    sh(word("s14", None, -.1), "mark", "kitchen", push((-.05, -.95, 1.56), (-.12, .04, .80), 58, "the one mark that stays", to=((-.03, -.36, 1.50), (-.14, -.03, .76), 74), t=(.0, .50)),
       dict(YK=[st("r1d_palm", *r1d_YK)], JK=[st("b6_trace", *b6_JK)]),
       eyes=dict(YK=[(0, (-.095, -.324, .985)), (.40, (-.110, -.290, .935)), (1.45, (.10, -.10, 1.20)), (2.10, (-.095, -.324, .985))], JK=[(0, (-.26, .08, .914)), (.85, (-.26, .00, .96)), (1.70, (-.36, .05, 1.15)), (2.45, (-.26, .08, .914))]),
       look=("kitmorn", "kitthin", .0, 1.6), cling=dict(YK=r1d_WRIST + r1d_SHAKE, JK=[(-1, .80, "R", r1d_LINE[0]), (1.05, 1.35, "R", r1d_LINE[1]), (1.55, 1.85, "R", r1d_LINE[2]), (2.05, 2.35, "R", r1d_LINE[3]), (2.55, 9, "R", r1d_LINE[4])]),
       ache=[(0, .22), (2.7, .25), (3.05, .75), (3.5, .4)], fingers=dict(YK="open", JK="open"), hold=dict(nbclosed=[(0, ("JK", "hangL", RX(.3)))]), size=dict(nbclosed=KID)),
    sh(word("s14", "You", -.1), "hides", "kitchen", push((-.02, -2.30, 1.30), (0, .08, .80), 60, "he hides it from her and shows it to us", to=((-.08, -1.28, 1.66), (-.06, .05, .84), 60), t=(.30, .75)),
       dict(YK=[st("b6_palm", *b6_YK), (.18, "b6_pull", *b6_YK, .20), (.38, "r4_side", *b6_YK, .13), (.51, "r4_past", *b6_YK, .13), (.64, "b6_hide", *b6_YK, .18), (.86, "b6_hidey", *b6_YK, .28), (1.28, "b6_hide", *b6_YK, .28), (1.72, "r4_past", *b6_YK, .16), (1.88, "r4_side", *b6_YK, .13), (2.01, "b6_watch", *b6_YK, .38), (3.45, "b6_check", *b6_YK, .32), (4.05, "b6_hold", *b6_YK, .45), (4.85, "b6_alone2", *b6_YK, .6)],
            JK=[st("b6_trace", *b6_JK), (.25, "b6_ask", *b6_JK, .30), (1.05, "b6_note", .42, .10, 15, .60)]),
       look="kitthin", pane="cold", cling=dict(JK=[(-1, .22, "R", b6_LINE[4])]), ache=[(0, .2), (.3, .05), (1.8, .1), (2.4, .7), (2.9, .35), (3.3, .75), (4.0, .4), (4.8, .7)], fingers=dict(YK=[(0, "open"), (.28, "grip"), (1.98, "open")], JK=[(0, "open"), (1.3, "grip")]),
       hold=dict(nbclosed=[(0, ("JK", "hangL", RX(.3))), (1.34, AWAY)], nbblank=[(0, AWAY), (1.34, ("JK", "both", NB))], pencil=[(0, AWAY), (1.34, ("JK", "R", PENCIL))]), size=dict(nbclosed=KID, nbblank=KID)),
    sh(sec(92), "cocoa", "kitchen", hold((-.62, -3.6, 1.30), (-.62, .5, 1.08), 52, "one hour of love in one still picture"),
       dict(G=[st("b7_stir", .90, .58, 0), (3.45, "b7_reach", .90, .58, 0, .55), (4.12, "b7_smell", .90, .58, 0, .65)], YK=[st("b7_wait", *SEATL), (1.7, "b7_bored", *SEATL, .9), (4.15, "b7_there", *SEATL, .35)]),
       later="another afternoon: he sits at the table and waits, the pot is already on the stove", look=("kitwarm", "kitthin", .8, 4.6), z=dict(YK=ZKL), clock=[(0, 4), (4.9, 5)], fire=[(0, 1), (5, .7)], show=("pot",), pane="spring", swap=[(1.5, "pane_spring", "pane_day"), (2.8, "pane_day", "pane_winter"), (3.9, "pane_winter", "pane_dusk")],
       lay=dict(apple=[(0, (-2.3, 1.95, 1.15)), (4.6, (.9, 1.95, 1.9))]), size=dict(apple=.01), lit=dict(apple=[(0, .55), (2.6, .5), (4.4, 0)]),
       hold=dict(spoon=[(0, ("G", "hangR", RX(PI)))], cup=[(0, (1.21, .72, .78)), (4.05, ("G", "hangL", TR((.06, 0, .02))), .15)]), eyes=dict(YK=[(0, "G"), (.9, (-1.1, 2.36, 1.95)), (1.9, "G"), (3.0, (-1.1, 2.36, 1.95)), (4.1, "G")]),
       fx=[dict(k="steam", t=0, at=(1.46, .55, .95), size=1.3), dict(k="steam", t=4.0, at=("G", "L"), size=.8)]),
    sh(word("s16", None, -.1), "cup", "kitchen", push((-1.35, -1.25, 1.28), (-2.27, .80, 1.13), 53,"the best thing in this house goes from old hands to young ones", by=.12),
       dict(YK=[st("b7_want", -2.62, .55, 20), (.08, "b7_take", -2.62, .55, 20, .42), (.90, "b7_mine", -2.62, .55, 0, .5)], G=[st("b7_hold_out", *b7_CHAIR), (.72, "b7_letgo", *b7_CHAIR, .26), (1.05, "b7_empty", *b7_CHAIR, .5)]),
       later="the cup is full and Grandpa has carried it from the stove to the table", look="kitthin", z=dict(YK=ZKL), fingers=b7_GRIP, hold=dict(cup=[(0, ("G", "both", b7_CUP)), (.62, ("YK", "both", b7_CUP), .2)]), eyes=dict(YK=[(0, "G"), (.9, (-2.30, .65, .80))]), fx=[dict(k="steam", t=0, at=(-2.36, .72, .97), size=.6)]),
    sh(word("s16", "It", -.35), "notwarm", "kitchen", hold((-1.86, -.13, 1.02), (-2.42, .49, .90), 50, "nothing happens, and that is the terrible thing"),
       dict(YK=[st("b7_cup0", *SEATL), (.35, "b7_cup1", *SEATL, .6), (1.45, "r1d_cheek", *SEATL, .75), (2.75, "r1d_cheek1", *SEATL, .6)]),
       look="kitthin", z=dict(YK=ZKL), ache=.15, fingers=b7_GRIP, hold=dict(cup=[(0, ("YK", "both", b7_CUP))]), fx=[dict(k="steam", t=0, at=("YK", "L"), size=.55)], focus=[(0, (-2.29, .50, .81)), (1.45, (-2.29, .50, .81)), (2.1, (-2.38, .55, .92))], fstop=4.0),
    sh(word("s17", None, -.1), "burn", "kitchen", hold((-3.0, -1.5, 1.18), (-1.43, .44, .95), 47, "the old hands get warm and the young ones do not"),
       dict(YK=[st("b7_cup0", *SEATL), (.20, "r1d_ylean", *SEATL, .80), (1.10, "r1d_yback", *SEATL, .75), (1.9, "b7_cup1", *SEATL, .6), (3.0, "b7_peek", *SEATL, .8), (3.95, "r1d_peek2", *SEATL, .8)],
            G=[st("b7_gcup", *SEATR), (.35, "b7_gin", *SEATR, .8), (1.4, "b7_gsink", *SEATR, .9), (2.32, "r1d_grub", *SEATR, .6), (2.95, "r1d_gdeep", *SEATR, .65), (3.65, "b7_gcup", *SEATR, .9)],
            JK=[st("b7_turn0", *STOOL, 215), (.30, "r1d_read", *STOOL, 215, .75), (1.15, "r1d_sway", *STOOL, 215, .70), (1.90, "b7_turn0", *STOOL, 215, .6), (2.6, "b7_up", *STOOL, 215, .5), (3.35, "r1d_up2", *STOOL, 215, .7), (4.20, "b7_up", *STOOL, 215, .6)]),        # Juno sits behind them from here on: in turnbook she is no surprise from nowhere
       look="kitthin", show=("stool",), z=dict(YK=ZKL, G=-.03, JK=ZST), fire=.8, fingers=b7_GRIP, hold=dict(cup1=[(0, ("YK", "both", b7_CUP))], cup2=[(0, ("G", "both", b7_CUP))], nbclosed=[(0, ("JK", "both", NBC))]), size=dict(nbclosed=KID), eyes=dict(YK=[(0, "G"), (1.9, (-2.29, .55, .95)), (2.9, (1.2, -.9, .5))], JK=[(0, (-.6, .0, .4)), (2.6, "YK")]), fx=[dict(k="steam", t=0, at=("G", "L"), size=.7), dict(k="steam", t=0, at=("YK", "L"), size=.6)], fstop=4.0),
    sh(word("s18", None, -.1), "nods", "kitchen", hold((-1.62, -1.0, 1.14), (-2.44, .52, 1.00), 54, "near on the boy alone: he nods too often, and only we notice"),
       dict(YK=[st("b7_nod0", *SEATL), (.10, "b7_nodding", *SEATL, .1), (2.02, "b7_sip", *SEATL, .4), (2.5, "b7_sip1", *SEATL, .35)], G=[st("b7_gcup", *SEATR), (.75, "b7_gback", *SEATR, .8)]),
       look="kitthin", z=dict(YK=ZKL, G=-.03), fire=.8, fingers=b7_GRIP, hold=dict(cup1=[(0, ("YK", "both", b7_CUP))], cup2=[(0, ("G", "both", b7_CUP))]), fx=[dict(k="steam", t=0, at=("G", "L"), size=.7), dict(k="steam", t=0, at=("YK", "L"), size=.6)], fstop=4.0),
    sh(sec(112), "turnbook", "kitchen", rack((-3.90, -.10, 1.20), (-.60, .72, .92), 82, "somebody did notice, and starts a second list", 1.40, 3.75, .10, .4),
       dict(YK=[st("b7_sip1", *SEATL), (.9, "b7_cup0", *SEATL, .6)], JK=[st("b7_turn0", *STOOL, 215), (.05, "b7_turn1", *STOOL, 215, .3), (.4, "b7_turn0", *STOOL, 215, .2), (.66, "b7_write", *STOOL, 215, .18), (1.38, "b7_up", *STOOL, 215, .25)], G=[st("b7_wash", 1.9, 1.40, 90)]),
       look="kitthin", show=("stool",), z=dict(YK=ZKL, JK=ZST), fire=.8, fingers=b7_GRIP, eyes=dict(JK=[(0, (-.6, .0, .4)), (1.38, (-2.62, .55, 1.0))]),
       hold=dict(cup=[(0, ("YK", "both", b7_CUP))], nbclosed=[(0, ("JK", "both", NBC)), (.08, ("JK", "both", NBC @ RX(PI)), .42), (.62, AWAY)], nbblank=[(0, AWAY), (.62, ("JK", "both", NB))], pencil=[(0, ("JK", "R", PENCIL))]), size=dict(nbclosed=KID, nbblank=KID), fx=[dict(k="steam", t=0, at=("YK", "R"), size=.7)], fstop=2.0),
    sh(sec(113.8), "page2", "kitchen", push((.02, .34, 1.32), (.17, .35, .63), 36, "the same page as before, with the opposite title", by=.12), dict(JK=[st("b8_page", -.30, .35, 0)]), look="kitthin", show=("stool",), z=dict(JK=.02), lay=dict(nbback=[(0, (.17, .35, .62, 0, -7, 0))], pencil=b8_PENCIL), size=dict(pencil=KID), fstop=5.6),
    sh(word("s19", None, -.1), "snow", "garden", push(*C_SNOW, "comfortable where nobody should be comfortable", to=((-1.75, -.55, 4.0), (-1.75, .18, .05), 40)),
       dict(YK=[st("b8_angel", -2.0, .0, -90)], JK=[st("stand", 1.35, .15, 180), (.20, "stand", *b8_JK, 1.75), (1.98, "b8_hug", *b8_JK, .30)]), look="white", hold=dict(nbclosed=[(0, ("JK", "hangL", RX(.3)))]), size=dict(nbclosed=KID), fx=[snow(70), breath("JK", .8)]),
    sh(word("s19", "It's", -.1), "white", "garden", hold((-3.95, -2.25, 1.05), (-1.42, .14, .62), 54, "one feels the winter, the other only sees it"),
       dict(YK=[st("b8_wide", -2.0, .0, -90), (.25, "b8_cosy", -2.0, .0, -90, .85), (1.15, "b8_rest", -2.0, .0, -90, .1)], JK=[st("b8_stamp", *b8_JK), (1.16, "b8_wr0", *b8_JK, .30), (1.50, "b8_write", *b8_JK, .1)]), look="white",
       eyes=dict(JK=[(0, (-2.0, .3, .2)), (1.2, (-1.1, .15, .55))]), lay=dict(nbclosed=[(0, b8_ARM), (1.14, b8_ARM), (1.34, (-.84, .14, .68, 0, 30, 180)), (1.342, (-.84, .14, -50, 0, 30, 180))]),
       hold=dict(nbback=[(0, AWAY), (1.34, ("JK", "both", NB))], pencil=[(0, AWAY), (1.34, ("JK", "R", PENCIL))]), size=dict(nbclosed=KID, nbback=KID, pencil=KID), fx=[snow(70), breath("JK", .6)]),
    sh(word("s20", None, -.1), "throw", "garden", hold((-.90, -2.75, 1.0), (-.30, 1.66, 1.33), 37, "he wins, and she is the one who gets the snow"),
       dict(YK=[st("b8_calm", *b8_YK), (.11, "b8_jolt", *b8_YK, .09), (.21, "b8_calm", *b8_YK, .14), (.36, "k_throw0", *b8_YK, .30), (.71, "k_throw1", *b8_YK, .12), (1.02, "b8_after", *b8_YK, .45)],
            JK=[st("k_throw1", *b8_JT), (.08, "k_throw0", *b8_JT, .20), (.30, "k_throw1", *b8_JT, .10), (.58, "b8_glad", *b8_JT, .22), (.98, "b8_above", *b8_JT, .14), (1.20, "r1e_cower", *b8_JT, .18)]), look="white", show=("treesnow",),
       hold=dict(snowball1=[(-.2, (1.2, 2.1, 1.0)), (-.16, (-1.40, .24, .80), .27, .1), (.11, AWAY)], snowball2=[(0, AWAY), (.12, ("JK", "hangR", TR((0, 0, .08)))), (.37, (-1.48, .24, 1.14), .19, .10), (.56, AWAY)],
                 snowball=[(0, ("YK", "hangR", TR((.02, 0, -.08)))), (.40, ("YK", "hangR", TR((-.02, 0, .09))), .2), (.78, (1.35, 2.65, 2.85), .20, .12), (.98, AWAY)], snowball3=[(0, AWAY), (1.62, ("JK", "head", TR((0, 0, .24))))]),
       size=dict(snowball=.8, snowball1=.75, snowball2=.75, snowball3=1.5), swap=[(.98, "treesnow", "nothing")], hit=[1.45], hitk=.8,
       fx=[*b8_burst(.10, (-1.38, .22, .80), .45), *b8_burst(.56, (-1.48, .20, 1.14), .5), dict(k="dust", t=.97, at=(1.35, 2.65, 2.9), size=1.3, col="#f6f9ff", n=16), dict(k="heap", t=.98, at=(1.5, 2.55, 2.2)), dict(k="heap", t=1.04, at=(1.4, 2.35, 2.0), size=.8), dict(k="dust", t=1.55, at=(1.5, 2.1, .7), size=1.4, col="#f6f9ff", n=16), snow(50)]),
    sh(word("s20", "You", -.1, 1), "swing", "garden", push((4.50, -2.10, 1.05), (6.62, .85, .92), 40, "nobody asks him any more, and the picture gets empty", to=((4.40, -4.70, 1.60), (6.45, .80, .85), 41), t=(.12, 1.), _n="pull"),
       dict(YK=[st("b8_offer", *b8_SW), (.35, "b8_offer1", *b8_SW, .7), (1.45, "b8_behind", *b8_SW, .55), (2.35, "b8_offer", *b8_SW, .5), (3.0, "b8_lower", *b8_SW, .7), (3.75, "b8_sunk", *b8_SW, .8)]), look="white", show=("prints",), swing=[(0, 1), (4.6, .03)],
       hold=dict(snowball=[(0, ("YK", "hangL", TR((.05, 0, .09)))), (3.05, ("YK", "hangL", TR((.03, 0, -.09))), .5), (3.72, (6.02, .79, .05), .26)]), size=dict(snowball=.8), fx=[snow(60), breath("YK", 1.5), dict(k="dust", t=3.97, at=(6.02, .79, .02), size=.3, col="#f6f9ff", n=8)]),
    sh(word("s21", None, -.1), "fire", "fire", push((1.10, -2.45, .48), (.10, 2.0, 1.08), 37, "low behind a child who walks into the fire as if it were a shop", to=b9_DOORCAM), dict(Y=[st("stand", 0.12, .0, 90), (-.45, "stand", 0, 3.42, 90, 2.14)]), look=b9_HOT, focus="Y", scale=dict(Y=.84),
       fx=b9_burn(dict(k="embers", t=0, n=70), dict(k="sparks", t=.75, at=(.1, 2.2, 2.35), n=26, size=.8), dict(k="sparks", t=.95, at=(-.3, 2.2, 2.3), n=14, size=.6))),
    sh(word("s21", "and", -.1), "fourout", "fire", travel([(0, *b9_DOORCAM), (.52, (1.05, -4.85, .92), (.62, -.5, 1.12), 40), (.68, (1.05, -4.85, .92), (.62, -.5, 1.12), 40), (1, (.42, -3.95, 1.12), (.20, -1.6, 1.20), 42)], "the camera backs away before him, waits for the roof, then comes near: he only looks after the fish", hand=.2),
       dict(Y=[st("r3a_load", *b9_P0, -90), (b9_T0, "r3a_load", *b9_P1, -90, b9_T), (3.90, "r3a_fish", *b9_P1, -90, .5), (4.85, "r3a_fish1", *b9_P1, -90, .5)], A=b9_ride((.31, .08), "b9_hang", (4.25, "b9_overup")),
            B=[st("stand", *r3a_B0, -97), (b9_T0, "stand", *r3a_B1, -97, b9_T), (3.70, "r3a_knees", *r3a_B1, -80, .45), (4.25, "r3a_knees1", *r3a_B1, -72, .40), (4.75, "r3a_knees", *r3a_B1, -72, .40)],
            b9_C=b9_ride((0, .27), "r3a_up", (4.0, "r3a_wave")) + [(4.55, "r3a_wave1", b9_P1[0], b9_P1[1] + .27, -90, .35), (4.95, "r3a_wave", b9_P1[0], b9_P1[1] + .27, -90, .35)],
            b9_D=[st("stand", *r3a_D0, -78), (b9_T0, "stand", *r3a_D1, -78, b9_T), (3.70, "r2a_cough1", *r3a_D1, -88, .35), (4.10, "r2a_cough", *r3a_D1, -92, .30), (4.55, "r2a_look", *r3a_D1, -100, .5)]),
       gait=dict(b9_D="walk", B="walk"), look=b9_HOT, focus="Y", scale=dict(Y=.84, A=.74, B=.78, b9_C=.76, b9_D=.82), z=dict(A=b9_bob(.62), b9_C=b9_bob(.62)), ride={n: dict(t=0) for n in ("A", "b9_C")}, noblob=1, eyes=dict(Y=[(0, "camera"), (3.75, (-.02, -1.8, 1.42))], b9_C=[(0, "camera"), (3.15, (2.5, 2.4, 2.0)), (4.7, "camera")]),
       # it sags, then it drops in six pictures behind smoke; once it lies inside it is taken away, or its edge would cut through the front wall and the windows
       roofdown=[(0, 0), (2.75, 0), (2.90, .10), (3.10, .12), (3.31, 1)], swap=[(3.30, "roof", "nothing")], hit=[3.32], hitk=.8,
       hold=dict(bowl=[(0, b9_BOWL(0)), (1.1, b9_BOWL(90), .4), (2.3, b9_BOWL(180), .4), (4.05, b9_BOWL(270), .35), (4.75, b9_BOWL(360), .35)]),
       size=dict(bowl=1.3), fx=b9_burn(dict(k="halo", at=("Y", "R"), t=.8, dur=1.2, dz=.17, r=.34, a=.55, col="#a8e4ff"), dict(k="embers", t=0, n=80), dict(k="sparks", t=3.3, at=(-1.5, 2.6, 3.0), n=40, size=1.6), dict(k="sparks", t=3.3, at=(1.8, 2.6, 3.0), n=40, size=1.6), *[dict(k="dust", t=t, at=(x, y, z), n=18, size=k, col="#4a3438") for t, x, y, z, k in ((3.12, -2.6, 1.9, 2.9, 1.7), (3.14, -.9, 1.9, 3.0, 1.6), (3.12, .9, 1.9, 2.9, 1.7), (3.14, 2.6, 1.9, 3.0, 1.6), (3.3, -2., 2.6, 3.1, 3.), (3.3, 2., 2.6, 3.1, 3.))], *[dict(k="flames", t=3.36 + .05 * i, at=(x, 3.0, 3.12), n=13, w=.55, size=1.25 + .35 * (i % 2)) for i, x in enumerate((-2.6, -1.3, .0, 1.3, 2.6))])),
    sh(word("s22", None, -.1), "roof", "school", push((-3.4, -5.7, .60), (-.5, 1.6, 2.25), 30, "low behind him: the storm is stronger than a school", to=((-2.5, -5.7, .60), (2.0, 1.8, 3.0), 30)),
       dict(Y=[st("b9_shield", -2.3, -1.2, 50), (.08, "r1f_shield1", -2.3, -1.2, 50, .40), (.58, "r1f_shield2", -2.3, -1.2, 50, .45), (1.15, "ready", -2.3, -1.2, 5, .25), (1.45, "stand", 1.9, -1.0, 0, 1.5)]), scale=dict(Y=.92), eyes=dict(Y=[(0, (0, 2.2, 3.8)), (1.4, (6, 3.4, 4.2))]),
       lay=dict(roof=[(0, b9_lift(2)), (.16, b9_lift(5)), (.32, b9_lift(2)), (.56, b9_lift(9)), (.70, b9_lift(6)), (1.0, b9_lift(15)), (3.3, (10.5, 5.5, 7.8, 24, 52, 28))]),
       fx=[dict(k="storm", n=260, box=(9, 5, 7)), dict(k="rain", n=170, slant=.8), dict(k="shards", t=.45, at=(-3.6, 1.7, 2.7), n=8, col="#a8503a", v=(4.5, -.4, 2.6), size=1.5), dict(k="shards", t=.95, at=(-1.5, 1.7, 2.9), n=14, col="#a8503a", v=(5.5, -.4, 3.0), size=1.7)]),
    sh(word("s22", "You", -.1), "putback", "school", hold((4.5, -3.1, 1.70), (1.50, 1.5, 2.08), 45, "the camera stands still, because for him this is as easy as closing a lunch box"),
       dict(Y=[st("b9_lid0", b9_X, 1.24, 90), (.86, "b9_lid1", b9_X, 1.24, 90, .24), (1.42, "b9_dust", b9_X, 1.18, -40, .5), (2.85, "b9_seetile", b9_X, 1.18, -40, .3)]), scale=dict(Y=.92), z=dict(Y=.80), cling=dict(Y=[(-1, .84, "both", b9_EDGE(1.42, 2.54)), (1.10, 1.30, "both", b9_EDGE(1.58, 2.36))]), eyes=dict(Y=[(0, (b9_X, 2.2, 3.4)), (1.45, (b9_X + .3, .4, 1.9)), (2.72, (b9_X + .55, 1.1, .8)), (3.35, (b9_X + .5, 2.0, 3.2))]),
       later="he has caught the roof and carried it back, now he stands on the wall with it",
       lay=dict(roof=[(0, (0, 1.46, 2.76, 12, 0, 0)), (.40, (0, 1.46, 2.76, 15, 0, 0)), (.84, (0, 1.46, 2.76, -2.3, 0, 0)), (1.06, (0, 1.62, 2.58, 0, 0, 0))]),
       hold=dict(tile_=[(0, (b9_X + .55, 2.6, 1.2)), (1.90, (b9_X + .55, 1.90, 2.92)), (1.92, (b9_X + .55, 1.50, 2.70), .26), (2.18, (b9_X + .55, 1.14, .825), .60, .47, 1), (2.78, (b9_X + .60, 1.10, .825, 25), .20, .07)]), hit=[.84, 1.04], hitk=.5,
       fx=[dict(k="storm", n=150, box=(9, 5, 7)), dict(k="rain", n=120, slant=.6), dict(k="dust", t=.84, at=(3.9, 3.6, 2.6), n=10, size=1.6), dict(k="dust", t=1.04, at=(1.0, 1.6, 2.5), n=8), dict(k="dust", t=1.04, at=(2.6, 1.6, 2.5), n=8), dict(k="dust", t=2.78, at=(b9_X + .55, 1.1, .82), n=6, size=.6)]),
    sh(word("s23", None, -.1), "crane", "city", push((-.9, -5.3, .55), (2.7, .3, 3.0), 24, "low beside a boy with lunch in his hand, the heaviest thing in the city comes down on us", to=((1.35, -3.9, .80), (.62, .3, 1.32), 50), t=(.34, .86)),
       dict(Y=[st("b10_look", 0, 0, 0), (.45, "b10_see", 0, 0, 0, .4), (1.30, "b10_up", 0, 0, 0, .45), (b10_T, "b10_got", 0, 0, 0, .3)], A=[st("stand", 3.6, 2.0, 180), (-.3, "stand", -8, 2.2, 180, 2.7)], B=[st("stand", -.5, -1.3, 180), (-.3, "stand", -9, -1.5, 180, 2.3)]),
       lay=dict(crane=b10_crane(b10_drop, 2.9)), cling=dict(Y=b10_under(b10_drop, b10_T, 2.85)), hold=dict(sandwich=[(0, b10_SW)]), size=dict(sandwich=1.35), focus="Y", fstop=8.0,
       eyes=dict(Y=[(0, (.6, -.1, 1.1)), (.5, (6, .7, 8)), (1.5, (3, .7, 4)), (2.45, (.8, -.1, 1.2))]), hit=[b10_T], hitk=1.6,
       fx=[dict(k="dust", t=b10_T + .02, at=(0, 0, 0), n=18, size=1.7), dict(k="dust", t=b10_T + .08, at=(.2, .3, 0), n=10, size=2.4), dict(k="shards", t=b10_T, at=(.1, .5, 2.2), n=9, col="#c98a28", v=(-.3, -.5, 1.2), size=.8), dict(k="sparks", t=b10_T, at=(.22, .31, 2.02), n=16, size=.7)]),
    sh(word("s23", "The", -.1), "sandwich", "city", hold((1.08, -2.55, 1.43), (.18, 0, 1.56), 48, "the joke is how calm he is"),
       dict(Y=[st("b10_got", *r1f_SY), (.25, "b10_first", *r1f_SY, .45), (1.05, "r1f_bite", *r1f_SY, .40), (1.62, "r1f_tear", *r1f_SY, .28), (2.0, "b10_chew", *r1f_SY, .35)]),
       lay=dict(crane=b10_crane(b10_sag, 4.7)), cling=dict(Y=b10_under(b10_sag, -.1, 4.65)), hold=dict(sandwich=[(0, b10_SW)]), size=dict(sandwich=[(0, 1.35), (1.55, 1.35), (1.62, 1.0)]), focus="Y", fstop=5.6,
       eyes=dict(Y=[(0, (.8, -.1, 1.2)), (.95, (.9, -.05, 1.5)), (1.9, (4, -1.5, 1.5)), (2.95, (1.0, .7, 3.0))]),
       fx=[dict(k="shards", t=1.62, at=(.22, -.05, 1.52), n=7, col="#d8a860", v=(.3, -.2, .6), size=.35), dict(k="dust", t=2.80, at=(.1, .5, 2.0), n=6, size=.5)]),
    sh(word("s24", None, -.1), "screens", "shopwin", track("Y", "he passes himself on every screen and does not look", off=(.75, -3.3, .06), h=1.08, lens=36),
       dict(Y=[st("stand", b10_WALK[0], 0, 0), (b10_WALK[1], "stand", b10_XY, 0, 0, b10_WALK[2])],
            B=[st("b10_cheer", 2.02, -.10, 160)], b10_C=[st("b10_cheer@1.1+.2", 2.50, .15, 165)], D=[st("b10_cheer@.9+.33", 2.95, -.12, 160)]),        # the three children already wait there and come into the picture with his last steps
       scale=dict(B=.64, b10_C=.68, D=.66), glove=dict(B=1, D=1), hold=dict(glove=[(0, ("b10_C", "R"))]), size=dict(glove=.92), soft=3.4, eyes=dict(Y=[(0, (9, 0, 1.4))], B=[(0, "Y")], b10_C=[(0, "Y")], D=[(0, "Y")]),
       fx=[snow(110), breath("Y", 1.3), *[dict(k="halo", at=(x, 1.42, z), t=max(.01, b10_pass(x) - .25 + .07 * j), dur=.22, dz=0, r=.62, a=.42, col="#a8dcff") for x in (-2.25, -.95, .35) for j, z in enumerate((.95, 1.79, 2.63))]]),
    sh(word("s24", "Nobody", -.1), "oneglove", "shopwin", hold((2.05, -3.3, 1.12), (2.0, 0, 1.0), 50, "they copy the glove, not one of them asks"),
       dict(Y=[st("stand", b10_XY, 0, 8), (.35, "b10_own", b10_XY, 0, 8, .45), (1.25, "b10_hide", b10_XY, 0, 8, .5), (1.90, "r1f_hide1", b10_XY, 0, 8, .55), (2.55, "r1f_hide2", b10_XY, 0, 8, .55), (3.20, "b10_hide", b10_XY, 0, 8, .5)],
            B=[st("b10_cheer", 2.02, -.10, 160), (1.95, "b10_hide", 2.02, -.10, 160, .4), (2.7, "b10_proud", 2.02, -.10, 160, .4)], b10_C=[st("b10_cheer@1.1+.2", 2.50, .15, 165), (2.2, "b10_hide", 2.50, .15, 165, .4), (2.95, "b10_proud", 2.50, .15, 165, .4)], D=[st("b10_cheer@.9+.33", 2.95, -.12, 160), (2.45, "b10_hide", 2.95, -.12, 160, .4)]),
       scale=dict(B=.64, b10_C=.68, D=.66), glove=dict(B=1, D=1), hold=dict(glove=[(0, ("b10_C", "R"))]), size=dict(glove=.92), soft=2.2, eyes=dict(Y=[(0, (2.4, 0, .9)), (.4, (1.75, 0, 1.0)), (1.2, (2.4, 0, .9))], B=[(0, "Y")], b10_C=[(0, "Y")], D=[(0, "Y")]), focus="Y", fstop=5.6,
       fx=[snow(110), breath("Y", 1.5), breath("B", 1.2, size=.6)]),
    sh(word("s25", None, -.1), "xray", "clinic", push((.10, -2.75, 1.50), (-.62, 1.60, 1.30), 30, "the whole room admires the strong half of the picture", to=((.02, -.70, 1.62), (.02, 2.2, 1.60), 33), t=(.12, .95)),
       dict(A=b11_on(-.50, 1.38, 88, "b11_chin", (.25, "b11_near", .45), (1.25, "b11_tell", .35), (2.05, "b11_near", .40), (3.0, "b11_chin", .40)),
            B=b11_on(.52, 1.72, 95, "b11_show", (.9, "b11_show1", .35), (1.6, "b11_show", .35), (2.6, "b11_show1", .40)),
            b11_C=[st("stand", -1.38, .96, 60), (.10, "b11_crane", -1.04, 1.44, 74, .80), (1.55, "b11_crane1", -1.04, 1.44, 74, .30), (2.15, "b11_crane", -1.04, 1.44, 74, .35), (2.95, "b11_crane1", -1.04, 1.44, 74, .30)],
            Y=b11_on(-2.3, .9, 0, "b11_bench", (.35, "b11_bench1", .35), (1.5, "b11_bench2", .35), (2.0, "r1f_bench3", .50), (2.65, "r1f_bench4", .50), (3.30, "b11_bench2", .45))),
       cling=dict(B=b11_way("L", [(0, (.17, 2.17, 1.72)), (.5, (.17, 2.17, 1.72)), (1.2, (.17, 2.17, 1.42)), (1.6, (.17, 2.17, 1.45)), (2.1, (.17, 2.17, 1.72)), (2.9, (.17, 2.17, 1.46))])), z=dict(Y=-.02), fx=[dict(k="motes", n=40, col="#cfeaff")]),
    sh(word("s25", "Where"), "paper", "clinic", push((.30, .35, 1.24), (-.03, 2.2, 1.10), 40, "the weak place gets covered, and then we look where the hand is that belongs to it", to=((.55, -1.95, 1.45), (-1.35, 1.95, 1.02), 41), t=(.47, .74)),
       dict(A=[st("b11_sheet", -.60, 1.72, 32), (.55, "b11_hang", -.35, 1.84, 42, .75), (2.10, "b11_done", -.62, 1.62, 60, .45), (3.05, "b11_done1", -.62, 1.62, 60, .40)],
            Y=b11_on(-2.3, .9, 0, "b11_bench1", (.15, "r1f_bench4", .55), (.85, "r1f_bench3", .55), (1.55, "b11_bench1", .55), (2.30, "b11_bench2", .35), (2.85, "b11_arm", .45), (3.65, "b11_arm1", .50))),
       show=("xline",), blur=.3, z=dict(Y=-.02), lay=dict(paper=[(t, (*p, 0, r, 0)) for (t, p), r in zip(b11_PAPER, (-7, -7, -5, 3, 0, 0))]),
       cling=dict(A=b11_way("L", b11_off(b11_PAPER, -.15, -.045, -.04), -1, 2.0) + b11_way("R", b11_off([k for k in b11_PAPER if k[0] < 1.7], .09, -.045, -.04) + [(1.80, (.09, 2.127, 1.26)), (2.05, (.07, 2.127, 1.10))], -1, 2.08)), fx=[dict(k="motes", n=40, col="#cfeaff")]),
    sh(word("s26", None, -.1), "medals", "medals", push((.98, -1.55, 1.22), (.02, .55, 1.02), 33, "a room full of prizes and one person who calls", to=((.86, -1.02, 1.16), (.15, .47, .92), 32), t=(.12, .80)),
       dict(Y=b11_on(-.35, .45, 0, "b11_idle", (.38, "b11_rings", .16), (.85, "b11_over", .55))), z=dict(Y=-.03), lay=dict(phone=[(0, (*b11_PH, 0, 0, 78))] + b11_buzz(.32, 9) + b11_buzz(1.05, 9)), size=dict(phone=1.5), screen=[(0, 0), (.28, 0), (.32, 1)],
       cling=dict(Y=[(1.25, 9, "L", (.29, .47, .775))])),
    sh(word("s26", "You", -.1), "later", "medals", push((.56, -.22, 1.24), (.38, .36, .65), 50, "the name first, then one small movement, and Sunday is over", to=((.70, -.50, 1.10), (.40, .36, .66), 44), t=(.18, .55)),
       dict(Y=b11_on(-.35, .45, 0, "b11_over", (.38, "b11_flip", .25), (1.28, "b11_back", .55))), z=dict(Y=-.03), wind=(-1.2, .10),
       lay=dict(phone=[(0, (*b11_PH, 0, 0, 78))] + b11_buzz(.02, 8) + [b11_phone(t, a) for t, a in ((.60, 0), (.70, 35), (.80, 85), (.88, 140), (.95, 180))]), size=dict(phone=1.5), screen=[(0, 1), (.84, 1), (.94, 0)], hit=[.95], hitk=.2,
       cling=dict(Y=b11_way("L", [(0, (.29, .47, .775)), (.28, (.29, .47, .775)),(.52, b11_edge(0, 0)[1])] + [b11_edge(t, a) for t, a in ((.60, 0), (.70, 35), (.80, 85), (.88, 120))] + [(.97, (.53, .34, .69)), (1.22, (.53, .34, .69))], -1, 1.30))),
    sh(sec(168.8), "twocups", "kitchen", hold(*b11_TABLE, "two cups and one person: he still makes it for two"),
       dict(G=b11_on(*SEATR, "b11_wait", (.22, "b11_sigh", .35), (.62, "b11_reach", .38), (1.08, "b11_pull", 1.05))), look="kitthin", z=dict(G=-.03), clock=[(0, 8.70), (2.3, 8.71)],
       lay=dict(cup=[(t, (*p, 0, 0, 0)) for t, p in b11_CUP], cup1=[(0, b11_OWN)]), size=dict(cup=1.3, cup1=1.3),
       cling=dict(G=b11_way("R", [(.95, (-1.79, .592, .845))] + b11_off(b11_CUP[1:], .01, .092, .013), .95) + [(-1, 9, "L", (-1.27, .33, .80))]),
       fx=[dict(k="steam", t=b11_win(-1, 1.05), at=(-1.80, .50, .90), size=1.1)] + [dict(k="steam", t=b11_win(1.05 + j / 15, 1.05 + (j + 1) / 15 + (9 if j == 16 else 0)), at=(*b11_at(b11_CUP, 1.08 + j / 15)[:2], .90), size=1.1) for j in range(17)] + [dict(k="motes", n=30)]),
    sh(word("s27", None, -.1), "onecup", "kitchen", push(*b11_TABLE, "first the same picture without him, then we go to the chair where he always sat", to=((-1.36, -.95, 1.10), (-1.24, .55, .92), 36), t=(.02, 1.06), hand=0), dict(), look="kitcold", later="another winter: Grandpa is gone", show=("caphook",), pane="winter", clock=[(0, 8.62), (4.0, 8.92)], lay=dict(cup1=[(0, (*b11_OWN[:5], -14))]), size=dict(cup1=1.3), fx=[dict(k="motes", n=90, col="#ffffff"), dict(k="panefall", kind="snow", t=0, n=60)]),
    sh(word("s28", None, -.1), "cry", "kitchen", hold(*C_CRY, "the hours run over him and he does not move from the spot, nobody can help"),
       dict(Y=[st("w_sob", *FLOOR), (1.12, "b12_shk", *FLOOR, .45)]), look="kitnight", later="the night after", show=("caphook",), clock=[(0, 1.4), (1.05, 4.0)]),
    sh(word("s28", "You", -.1, 1), "beg", "kitchen", push((-1.30, -1.80, .92), (.12, -.45, .60), 48, "near on his back: in one moment it stops, and that is worse", by=.16, t=(0., .62)),
       dict(Y=[st("b12_shk", *FLOOR), (2.02, "b12_stop", *FLOOR, .14), (2.75, "b12_lift", *FLOOR, .70), (3.40, "b12_calm", *FLOOR, .65), (4.12, "b12_calm1", *FLOOR, .55)]), look="kitnight", show=("caphook",), clock=4, wind=(-3., .10)),
    sh(word("s29", None, -.35), "eggs", "kitchen", hold((-1.55, -1.60, 1.62), (-2.20, .50, 1.11), 60, "good appetite is the most frightening thing in this kitchen"),
       dict(Y=[st("r1g_fork", *SEATL), (.10, "r1g_dig", *SEATL, .28), (.45, "r1g_bite", *SEATL, .40), (.88, "r1g_chew", *SEATL, .24), (1.15, "r1g_dig2", *SEATL, .36), (1.55, "r1g_bite", *SEATL, .36), (1.94, "r1g_chew", *SEATL, .22), (2.18, "b12_wipe0", *SEATL, .34), (2.54, "b12_wipe1", *SEATL, .22), (2.78, "b12_wipe2", *SEATL, .24), (3.04, "b12_wipe0", *SEATL, .2)]),
       look="kitmorn", later="the next morning", fire=0, pane="day", show=("caphook", "plate0"), clock=7, z=dict(Y=-.03),
       hold=dict(fork=[(0, r1g_tool(2.28)), (.45, r1g_tool(-.80), .40), (1.15, r1g_tool(2.28), .36), (1.55, r1g_tool(-.80), .36), (2.18, r1g_tool(1.75), .34)], bread=[(0, ("Y", "hangL", TR((.045, -.01, -.04)) @ RY(2.3)))],
                 snowball1=r1g_eaten(-2.075, .37, .45, .40, .92), snowball2=r1g_eaten(-1.965,1.47, 1.55, .36, 1.98)),
       size=dict(fork=1.5, snowball1=[(0, .58), (.80, .58), (.92, .15)], snowball2=[(0, .58), (1.86, .58), (1.98, .15)]), fx=[dict(k="motes", n=24)]),
    sh(word("s30", None, -2.4), "church", "yard", track("Y", "he walks to his grandfather's grave like to a bus stop", off=(.75, -3.85, .20), h=1.10, lens=36), dict(
        Y=[st("b13_walk", -2.5, 0, 0), (-.7, "b13_walk", b13_X, 0, 0, 3.25), (2.62, "b13_down", b13_X, 0, 0, .45)],
        J=[st("b13_bow", 2.0, .35, 0), (.15, "r1g_tear", 2.0, .35, 0, .50), (.70, "r1g_tear1", 2.0, .35, 0, .30), (1.02, "r1g_tear", 2.0, .35, 0, .30), (1.40, "b13_bow", 2.0, .35, 0, .50), (2.00, "r1g_sob", 2.0, .35, 0, .28), (2.32, "b13_bow", 2.0, .35, 0, .50)],
        A=[st("r1g_umb", -.10, 1.2, 0), (.30, "r1g_glance", -.10, 1.2, 0, .45), (1.45, "r1g_umb", -.10, 1.2, 0, .55), (2.10, "r1g_sigh", -.10, 1.2, 0, .45), (2.60, "r1g_umb", -.10, 1.2, 0, .45)],
        B=[st("r1g_umb", 1.78, 1.60, 0), (.05, "r1g_cold", 1.78, 1.60, 0, .55), (.75, "r1g_sigh", 1.78, 1.60, 0, .60), (1.50, "r1g_cold", 1.78, 1.60, 0, .55), (2.25, "r1g_umb", 1.78, 1.60, 0, .60)]), hold=b13_umb(), fx=[snow(80), breath("Y")]),
    sh(word("s30", "you", -.1), "watch", "yard", push((2.25, -2.60, 1.46), (1.42, .30, 1.24), 50, "everybody looks down for the same reason, only he does not: we lean to his wrist with him", to=((2.12, -2.20, 1.44), (1.40, .20, 1.27), 50)), dict(Y=[st("b13_down", b13_X, 0, 0), (.12, "b13_sleeve", b13_X, 0, -14, .28), (.44, "b13_watch", b13_X, 0, -28, .30)], J=[st("b13_bow", 2.0, .35, 0), (.25, "r1h_bow1", 2.0, .35, 0, .60), (1.05, "b13_bow", 2.0, .35, 0, .55)], **r1h_row([(.10, "r1h_tear", .60), (1.00, "r1g_umb", .60)], [(.35, "r1h_sob", .65), (1.15, "r1g_umb", .50)])), hold=b13_umb(), fx=[snow(80), breath("J")]),
    sh(word("s30", "Juno", .15), "sees", "yard", push((3.42, -1.02, 1.46), (1.72, .18, 1.27), 48, "she is the only one who sees it, and we are nearer to her than to him", by=.10), dict(Y=[st("b13_watch", b13_X, 0, -28), (.40, "r1h_watch1", b13_X, 0, -28, .45), (1.15, "b13_watch", b13_X, 0, -28, .45), (1.85, "b13_down", b13_X, 0, 0, .65)], J=[st("b13_bow", 2.0, .35, 0), (.35, "b13_turn", 2.0, .35, -100, .60), (1.25, "b13_turn1", 2.0, .35, -108, .50), (2.40, "b13_turn", 2.0, .35, -108, .60)], **r1h_row([(.30, "r1h_sob", .70), (1.30, "r1h_sigh", .70), (2.20, "r1g_umb", .60)], [(.05, "r1h_sigh", .70), (.95, "r1h_tear", .60), (1.80, "r1h_sob", .70), (2.60, "r1g_umb", .55)])), hold=b13_umb(), fx=[snow(70), breath("J")], focus="J", fstop=1.8),
    sh(word("s31", None, -.1), "ache", "yard", hold((1.36, -1.66, 1.04), (.98, -.05, .99), 60, "one part of him still knows what day it is"), dict(Y=[st("b13_down", b13_X, 0, 0), (1.34, "b13_hold", b13_X, 0, 0, .26), (1.72, "b13_hold1", b13_X, 0, 0, .35)], J=[st("b13_turn", 2.0, .35, -108), (.20, "b13_bow", 2.0, .35, 0, .80)], **r1h_row([(.15, "r1h_sigh", .70), (1.05, "r1h_sob", .70), (1.85, "r1g_umb", .50)], [(.35, "r1h_sob", .65), (1.20, "r1h_sigh", .70), (1.95, "r1g_umb", .50)])), cling=dict(Y=b13_way("R", b13_JERK, 1.36)), hold=b13_umb(), fx=[snow(60)], fstop=5),
    sh(word("s31", "You", -.1), "pocket", "yard", hold((1.90, -2.55, 1.39), (1.58, .12, 1.22), 43, "he hides the only thing that is still alive, and looks the wrong way"),
       dict(Y=[st("b13_hold1", b13_X, 0, 0), (.35, "r2a_push", b13_X, 0, 0, .40), (.85, "r2a_hide", b13_X, 0, 0, .36), (1.40, "r2a_peer", b13_X, 0, -78, .50), (3.05, "r2a_calm", b13_X, 0, -88, .60)],
            J=[st("b13_bow", 2.0, .35, 0), (-.05, "r1h_bow1", 2.0, .35, 0, .50), (.55, "b13_bow", 2.0, .35, 0, .50), (1.15, "b13_turn", 2.0, .35, -100, .55), (2.35, "b13_turn1", 2.0, .35, -135, .60), (3.25, "r1i_jsee", 2.0, .35, -135, .70)],
            **r1h_row([(.20, "r1h_tear", .60), (1.05, "r1h_sigh", .70), (2.00, "r1h_sob", .70), (2.95, "r1h_sigh", .70), (3.80, "r1g_umb", .50)], [(.45, "r1h_sigh", .70), (1.40, "r1h_sob", .65), (2.25, "r1h_tear", .60), (3.10, "r1h_sigh", .70), (3.90, "r1g_umb", .50)])),
       hold=b13_umb(), fx=[snow(70), breath("Y")]),
    sh(word("s32", None, -.1), "porch", "porch", push((.0, -3.60, 1.55), (-.17, .1, 1.22), 39, "she brings him the truth with both hands", by=.25),
       dict(Y=[st("b14_hid", *STEPY), (.95, "b14_take", *STEPY, .45), (1.95, "b14_read", *STEPY, .5)], J=[st("b14_offer0", *STEPJ), (.40, "b14_offer", *STEPJ, .45), (1.60, "b14_wait", *STEPJ, .5)]), z=dict(Y=.18),
       hold=dict(nbfull=[(0, ("J", "both", b14_M(b14_HJ, b14_CJ, b14_RJ))), (1.42, ("Y", "both", b14_M(b14_HT, b14_CT, b14_RT)), .12), (1.95, ("Y", "both", b14_M(b14_HR, b14_CR, b14_RR)), .42)]), fx=[snow(80), breath("J")]),
    sh(word("s32", "There's", -.1), "column", "porch", push((-1.22, -.80, 2.02), (-.28, -.06, 1.30), 42, "we read over his shoulder: there is a second list", to=((-.62, -.46, 1.88), (-.25, -.12, 1.35), 40), t=(0., .8)),
       dict(Y=[st("b14_read", *STEPY), (.55, "b14_light", *STEPY, .6), (1.25, "r1i_bend", *STEPY, .55), (2.3, "b14_close", *STEPY, .8), (3.15, "r1i_near", *STEPY, .6)],
            J=[st("b14_wait", *STEPJ), (.10, "r1i_w1", *STEPJ, .60), (.80, "r1i_w2", *STEPJ, .60), (1.45, "b14_wait", *STEPJ, .50), (2.0, "b14_waitdown", *STEPJ, .7), (2.80, "r1i_w3", *STEPJ, .60)]), z=dict(Y=.18),
       hold=dict(nbfull=[(0, ("Y", "both", b14_M(b14_HR, b14_CR, b14_RR))), (.55, ("Y", "both", b14_M(b14_HL, b14_CL, b14_RL)), .5)]), fx=[snow(40)], fstop=5.0),
    sh(word("s33", None, -.1), "list", "porch", travel([(t / 4.92, (c, y, 1.72), (x, y, 1.22), l) for t, x, y, l, c in b14_ROWS], "word by word, and the last one is a person", hand=.05),
       dict(Y=[st("r1i_page", *b14_ATP)]), lay=dict(nbfull=[(0, b14_PAGE)], snowball4=b14_flake(-.115, -.235, 1.242, .5), **{k: b14_flake(x, y, z, t) for (k, x, y, z), t in zip(b14_FL, (.2, 1.6, 2.5, 3.5))}), size=b14_SIZE, soft=.6, fstop=11.),
    sh(word("s33", "It's", -.1), "longer", "porch", hold((-.78, -1.90, 2.02), (-.17, 0, 1.44), 57, "the camera waits while he compares: one line, then six"),
       dict(Y=[st("b14_up", *STEPY), (0, "b14_right", *STEPY, .32), (1.05, "b14_up", *STEPY, .28), (1.33, "b14_left", *STEPY, .26), (1.62, "b14_deep", *STEPY, .32), (2.10, "b14_lookher", *STEPY, .45)],
            J=[st("b14_wait", *STEPJ), (.10, "r1i_w1", *STEPJ, .55), (.75, "r1i_w2", *STEPJ, .55), (1.35, "b14_waitdown", *STEPJ, .5), (2.0, "r1i_w3", *STEPJ, .55)]), z=dict(Y=.18),
       lay=dict(nbfront=b14_seen(b14_BOOK, 0, 1.31), nbfull=b14_seen(b14_BOOK, 1.312), paper=[(-.28, b14_LEAF(-270)), (.28, b14_LEAF(-90)), (.282, (*b14_SP[:2], -50, -70, -43, 0)), (1.07, (*b14_SP[:2], -50, -70, -43, 0)), (1.072, b14_LEAF(-90)), (1.56, b14_LEAF(-270)), (1.562, (*b14_SP[:2], -50, -250, -43, 0))]), size=dict(paper=.6), fx=[snow(60), breath("J")], soft=1.35, fstop=5.0),
    sh(word("s34", None, -.1), "name", "porch", push((-.285, -.10, 1.66), (-.254, -.10, 1.215), 84, "his thumb goes away, and we come close to the one name he did not want to see", to=((-.292, -.066, 1.45), (-.274, -.066, 1.212), 150), t=(.12, 1.), hand=0),
       dict(Y=[st("r1i_page", *b14_ATP), (.38, "r1i_pageoff", *b14_ATP, .6)]),
       lay=dict(nbfull=[(0, b14_PAGE)], **{k: [(.38, (x, y, z)), (.89, (x + .009, y - .275, z))] for k, x, y, z in b14_FL}, snowball4=b14_flake(-.285, -.104, 1.231, 2.3, 1.1)), size=b14_SIZE, soft=.6, fstop=11.),
    sh(word("s35", None, -1.0), "fine", "porch", hold((-.15, -2.85, 1.45), (-.18, .05, 1.30), 42, "he gives it back as if it were a menu, nothing in the picture is moved by it"),
       dict(Y=[st("b14_back0", *STEPY), (.12, "b14_back1", *STEPY, .4), (.55, "b14_shrug", *STEPY[:2], -32, .42), (1.22, "b14_give", *STEPY, .42), (1.82, "b14_nod", *STEPY, .32), (2.14, "p_nod", *STEPY, .3)], J=[st("b14_waitdown", *STEPJ), (.30, "b14_wait", *STEPJ, .4), (1.32, "b14_jtake", *STEPJ, .38), (1.92, "p_take", *STEPJ, .42)]), z=dict(Y=.18),
       hold=dict(nbfull=[(0, ("Y", "hangL", b14_ML(b14_HG0, b14_CG0, b14_RG0))), (1.22, ("Y", "hangL", b14_ML(b14_HG1, b14_CG1, b14_RG1)), .38), (1.70, ("J", "both", b14_M(b14_HG2, b14_CG2, b14_RG2)), .12), (1.92, ("J", "both", NB), .38)]), fx=[snow(70), breath("J")]),
    sh(word("s35", "That's", -.1), "mean", "porch", push((-.20, -2.05, 1.42), (.50, 0, 1.30), 52, "she looks at him once more, then she closes the book, and something else with it", by=.14),
       dict(J=[st("p_take", *STEPJ), (.10, "b15_look", *STEPJ, .35), (1.05, "b15_shut", *STEPJ, .30), (1.50, "b15_hug", *STEPJ, .42), (1.95, "b15_hug1", *STEPJ, .45)]),
       hold=dict(nbfull=[(0, ("J", "both", NB)), (1.05, AWAY)], nbclosed1=b15_fold(1.05, 1, (1.50, ("J", "both", b15_NBC), .42)), nbclosed2=b15_fold(1.05, -1, (1.42, AWAY))), fx=[snow(60), breath("J")]),
    sh(word("s36", None, -1.6), "leaves", "porch", hold(*C_PORCH, "she stops once and gives him a last chance, and he does nothing"),
       dict(Y=[st("b15_still", *STEPY), (.75, "b15_after", *STEPY, .6), (1.36, "r1j_nearly", *STEPY, .50), (2.00, "b15_after", *STEPY, .50), (2.60, "b15_hand", *STEPY, .45)],
            J=[st("b15_go", .45, 0, 105), (0, "b15_go", .45, 0, 20, .34), (.30, "b15_go", 1.95, .02, 4, .95), (1.27, "b15_half", 1.95, .02, 4, .30), (1.80, "b15_go", 1.95, .02, 4, .25), (2.05, "b15_go", 6.0, .05, 2, 2.70)]),
       z=dict(Y=.18), wind=r1j_WIND, hold=dict(nbclosed=[(0, ("J", "both", b15_NBC))]), fx=[snow(80), *b15_prints((.60, .88, 1.14, 2.25, 2.52, 2.80, 3.08, 3.35))]),
    sh(word("s36", "And", 1.1), "begs", "porch", push((.55, -2.65, 1.05), (-.82, 0, 1.00), 42, "the pain comes, and he already knows how to get rid of it: we go down to him", to=b15_CAM, t=(.12, .85)),
       dict(Y=[st("b15_hand", *STEPY), (.12, "b15_press", *STEPY, .42), (.66, "b15_drop", *STEPY, .30), (.96, "p_step", *STEPY, .28), (1.40, "p_sob", *STEPY, .3)]), z=dict(Y=.18), show=("prints",),
       hold={k: [(0, w)] for k, w in b15_ON.items()}, size=dict(snowball1=[(0, 1.55), (3.1, 2.15)], snowball2=[(0, 1.0), (3.1, 1.75)], snowball3=[(0, .9), (3.1, 1.6)]), fx=[snow(110), breath("Y", .8)]),
    sh(word("s37", None, -.3), "gone", "porch", push(*b15_CAM, "the same place: only the light and the pain have changed; we get up with him", to=((.62, -2.80, 1.14), (-.85, 0, 1.12), 42), t=(.26, .62)),
       dict(Y=[st("p_step", *STEPY), (.25, "p_step1", *STEPY, 1.1), (1.55, "p_stepup", *STEPY, .50), (2.10, "b15_rise", *STEPY, .35), (2.45, "b15_up", *STEPY, .42), (2.90, "b15_brush", *STEPY, .26), (3.17, "b15_brush1", *STEPY, .24), (3.55, "b15_stretch", *STEPY, .50), (4.10, "b15_stretch1", *STEPY, .5)]),
       look=("porchnight", "porchmorn", .15, 1.5), z=dict(Y=.18), later="the night passes in one picture", show=("prints",), swap=[(.75, "prints", "b15_none")],
       hold=dict(snowball1=[(0, b15_ON["snowball1"]), (3.18, (-1.22, -.36, .41), .46, .36)], snowball2=[(0, b15_ON["snowball2"]), (2.42, (-1.16, .10, .40), .34, .03)], snowball3=[(0, b15_ON["snowball3"]), (2.36, (-1.14, -.22, .40), .34, .03)]),
       size=dict(snowball1=[(0, 2.15), (1.2, 2.40), (3.18, 2.40), (3.32, 1.25)], snowball2=[(0, 1.75), (1.2, 2.0), (2.42, 2.0), (2.56, 1.0)], snowball3=[(0, 1.6), (1.2, 1.9), (2.36, 1.9), (2.5, .85)]),
       fx=[snow(40), dict(k="dust", t=3.20, at=(-.72, -.12, 1.94), n=9, size=.55, col="#f4f8ff"), dict(k="dust", t=3.62, at=(-1.22, -.36, .37), n=7, size=.4, col="#f4f8ff"), dict(k="dust", t=2.40, at=(-1.0, -.05, 1.25), n=7, size=.4, col="#f4f8ff")]),
    sh(word("s38", None, -.35), "call", "medals", hold((1.37, -1.62, 1.21), (.16, .42, 1.08), 43, "the light of the phone is the only thing that wants something from him, and he takes his time"),
       dict(Y=[st("b16_wait", -.12, .45, 0), (.42, "b16_take", -.12, .45, 0, .52), (1.04, "b16_ear", -.12, .45, 0, .55), (1.68, "b16_still", -.12, .45, 0, .45)]),
       cling=dict(Y=[(.90, 1.02, "R", (.44, .36, .665))]), hold=dict(phone2=[*b16_ring, (.96, ("Y", "hangR", b16_atear), .24)]), size=dict(phone2=1.35), screen=[(0, 1), (1.25, 1), (1.45, 0)]),
    sh(word("s38", "There's", .2), "birch", "birch", travel([(0, (4.7, -4.5, 1.25), (4.35, 0, 1.08), 36), (.5, (6.35, -4.4, 1.25), (6.9, .3, 1.08), 35), (1, (7.6, -4.3, 1.30), (9.7, .8, 1.05), 34)], "somebody is in danger and he walks as if he had time; the camera sees the lake before he does"),
       dict(Y=[st("stand", 3.2, 0, 0), (-.7, "stand", 9.4, 0, 0, 5.2)]), fx=[snow(70), breath("Y", 1.6)]),
    sh(word("s39", None, -.1), "far", "lake", push((-14.9, -3.3, 1.75), (-8.3, .1, .75), 36, "one red dot in all this white, and we go toward it with him", by=.10),
       dict(Y=[st("stand", -14.4, -.5, 0), (-.25, "stand", -11.4, -.2, 0, 2.25), (2.05, "b16_see", -11.4, -.2, 0, .60)],
            J=[st("b16_w0", -5.6, .2, 180)] + [(.35 * i, f"b16_w{(i + 1) % 2}", -5.6, .2, 180, .32) for i in range(9)]), ice="whole", noblob=0, hold=dict(nbblank=[(0, ("J", "both", NB))], pencil=[(0, ("J", "R", PENCIL))]), size=dict(nbblank=.8), fx=[snow(80), breath("Y", 1.6)]),
    sh(word("s39", "She", -.1), "looksup", "lake", hold((-4.05, -2.15, .85), (-6.05, -.29, .74), 45, "for one second everything could still be good"),
       dict(Y=[st("b16_see", -11.4, -.2, 0), (.55, "b16_hello", -11.4, -.2, 0, .50)], J=[st("b16_w0", -5.6, .2, 180), (-.1, "b16_w1", -5.6, .2, 180, .28), (.24, "b16_up", -5.6, .2, 180, .34), (1.20, "b16_rise", -5.6, .2, 180, .72)]),
       ice="whole", noblob=0, hold=dict(nbblank=[(0, ("J", "both", NB))], pencil=[(0, ("J", "R", PENCIL))]), size=dict(nbblank=.8), fx=[snow(70), breath("J")], focus="J", fstop=3.2),
    sh(word("s40", None, -.4), "crack", "lake", hold((-8.45, -5.7, 1.55), (-8.45, .1, .62), 43, "the line on the ice is faster than he is"),
       dict(Y=[st("b16_held", -11.4, -.2, 0), (.62, "b16_reach", -11.4, -.2, 0, .40), (1.55, "i_handhalf", -11.4, -.2, 0, .45)], J=[st("b16_rise", -5.6, .2, 180), (.22, "b16_hear", -5.6, .2, 180, .22)]),
       ice="whole", crack=[(0, 0), (.20, 0), (1.0, .9), (2., .9)], noblob=0, hold=dict(nbblank=[(0, ("J", "both", NB))]), size=dict(nbblank=.8), fx=[snow(48)]),
    sh(word("s40", None, .62), "drops", "lake", hold((-4.05, -2.75, 1.02), (-5.88, .25, .40), 42, "the line reaches her feet, and we are near enough to be frightened with her: she is gone, the notebook stays"),
       dict(J=[st("b16_hear", -5.6, .2, 180), (.30, "b16_drop", -5.6, .2, 180, .14)]),
       ice=[(0, "whole"), (.34, "O")], crack=[(0, .82), (.24, 1), (2., 1)], fall=dict(J=[(.34, -2.8)]), noblob=0,
       hold=dict(nbblank=[(0, ("J", "both", NB)), (.34, (-6.65, .75, .02, 150), .40, .36, 1)]), size=dict(nbblank=.8), hit=[.34],
       fx=[snow(40), dict(k="shards", t=.34, at=(-5.6, .2, .05), n=16, size=1.0, col="#d4ecf8", v=(0, 0, 2.4)), dict(k="splash", t=.54, at=(-5.6, .2, -.1), size=1.0)]),
    sh(sec(248.6), "runs", "lake", r4_beside("Y", "he is already running, we have to run too, and he passes the place where she sat", (.97, -3.55, .88), (.70, 0, 1.0), 36),
       dict(Y=[(-1.5, "stand", -16.9, .28, -10), (-1.45, "stand", -4.1, -1.90, -10, 3.2)]), ice="O", noblob=0, lay=dict(nbblank=[(0, (-6.65, .75, .02, 0, 0, 150))]), size=dict(nbblank=.8),
       fx=[snow(70), breath("Y", .35), dict(k="dust", t=.10, at=(-10.7, -.80, 0), n=9, size=.8, col="#eef3fa"), dict(k="dust", t=.55, at=(-8.9, -1.10, 0), n=7, size=.6, col="#eef3fa"), dict(k="dust", t=1.0, at=(-7.1, -1.40, 0), n=7, size=.6, col="#eef3fa")]),
    sh(word("s41", None, -.1), "here1", "lake", hold((-2.35, -.75, .50), (-3.85, 1.65, .52), 42, "the first wrong place"),
       dict(Y=b17_on(-4.42, 1.7, 0, "b17_fist", (-.05, "b17_in", .26), (.28, "b17_in1", .20), (.48, "b17_in2", .24))), ice=[(0, "O"), (.13, "B")], noblob=0, hit=[.13], hitk=1.2, fx=[snow(50), *b17_break(.13, (-3.72, 1.62), 1.)]),
    sh(word("s41", "Then", -.1), "here2", "lake", hold((-3.95, -3.75, .62), (-2.40, -1.45, .50), 42, "the second wrong place, from the other side"),
       dict(Y=b17_on(-2.96, -1.5, 0, "b17_both", (-.05, "b17_down", .26), (.29, "b17_wide", .22), (.54, "b17_down", .24))), ice=[(0, "B"), (.13, "C")], noblob=0, hit=[.13], hitk=1.5, fx=[snow(50), *b17_break(.13, (-2.25, -1.5), 1.15, 20)]),
    sh(word("s41", "Then", -.1, 1), "here3", "lake", push((-1.46, 2.18, 5.2), (-1.46, 2.6, 0), 88, "from above: his arms are in the water and find nothing", by=.08),
       dict(Y=b17_on(-1.98, 2.6, 0, "b17_deep", (-.05, "b17_deep1", .32), (.36, "b17_empty", .36))), ice="D", noblob=0, fx=[snow(40), dict(k="splash", t=.44, at=(-1.32, 2.6, -.08), size=.45, n=18)]),
    sh(word("s41", "Every", -.1), "black", "lake", hold((.05, -4.30, 1.00), (.05, -2.30, -.10), 26, "again only we see where she is: her hand passes right in front of us while he looks into the wrong water"),
       dict(Y=[st("b1_look", 0, .30, 90), (.35, "h_feelR", 0, .30, 90, .45), (1.25, "h_feelL", 0, .30, 90, .50), (2.35, "h_gone", 0, .30, 90, .85)],
            J=[(-1, "b1_hand", -2.465, -3.40, 12), (-.5, "u_hand", 26.035, -3.40, 12, 30.)]),
       z=dict(Y=INW, J=-1.072), scale=dict(J=1.90), jump=dict(J=[(-1., 1000., 0.)]), cling=dict(J=[(.80, .88, "R", (.05, -3.38, -.145))]), fingers=dict(J="open"), hatoff=dict(J=1), look="lakelow", later="he has gone on to the last hole", fx=[snow(60)]),
    sh(word("s42", None, -.1), "current", "under", hold((.44, -1.80, 2.34), (.25, -.76, 2.585), 45, "the water shows the way, his glove feels nothing"),      # he stands .60 nearer than the light shaft: behind its cards his body looked like milk
       dict(Y=[st("b18_dip", -.34, -.60, 0), (.45, "b18_dip2", -.34, -.60, 0, .6)]), look="underlight", z=dict(Y=1.90),
       lay=dict(pencil=[(0, (.10, -.92, 2.16, 0, 40, 10)), (.45, (.17, -.92, 2.30, 0, 55, 4)), (.80, (.30, -.92, 2.37, 0, 75, -10)), (1.4, (.68, -.92, 2.50, 0, 105, -25))]), size=dict(pencil=1.35),
       fx=[drift(v=.9, n=170, d=1.6, box=(1.6, .9, .9)), bub((.02, -.8, 2.15), 9)]),
    sh(word("s42", "Anybody", -.1), "pull", "under", push((1.35, -3.05, 1.60), (.30, -.60, 1.80), 38, "his scarf knows it, he does not", to=((1.30, -3.05, 1.75), (.32, -.60, 2.42), 38)),
       dict(Y=[st("u_lookdown", .15, -.60, 0), (.05, "u_lookdown", .15, -.60, 179, .75), (.85, "r1k_peer", .15, -.60, 180, .50), (1.75, "r1k_peer2", .15, -.60, 222, .60), (2.85, "r1k_up0", .15, -.60, 180, .42), (3.30, "r1k_up1", .15, -.60, 180, .42), (3.75, "r1k_up0", .15, -.60, 180, .42), (4.20, "r1k_up1", .15, -.60, 180, .42)]), look="underlight",
       z=dict(Y=[(0, .75), (.8, .70), (2.6, .78), (2.95, .70), (4.5, 1.50)]), wind=(3., 0), fx=[drift(v=.9, n=200), bub((-.1, -.6, 2.1), 18)]),
    sh(word("s43", None, -.1), "tiny", "lake", push((0, -4.2, 6.4), (-.1, .3, 0), 32, "all the holes he made, and nobody in them", to=((0, -5.4, 11.0), (-.9, .5, 0), 32)),
       dict(Y=[st("h_stand", 0, 0, 0), (.20, "h_left", 0, 0, 0, .55), (1.0, "h_right", 0, 0, 0, .65), (1.95, "h_gone", 0, 0, 0, .85)]), look="lakelow", z=dict(Y=INW), fx=[snow(80)]),
    sh(sec(266), "silence", "lake", hold((2.0, -2.45, .78), (.10, 0, .44), 48, "nothing is left to do, so nothing moves"),
       dict(Y=[st("h_gone", 0, 0, 0), (.3, "r1k_low", 0, 0, 0, 2.6), (2.95, "h_gone", 0, 0, 0, 1.2)]), look="lakelow", z=dict(Y=INW),
       fx=[drift(v=.5, still=1.1, n=170, d=3.2, box=(3., 2.6, 1.6)), snow(8), breath("Y", 1.8)]),
    sh(word("s44", None, -.2), "twitch", "lake", push((.66, -1.22, .30), (.15, -.18, .08), 54, "the hand he hid is the first thing that answers, and he follows it up", to=((.96, -1.96, .64), (.16, -.03, .44), 47), t=(.36, .74)),
       dict(Y=b19_on(0, 0, 0, "h_gone", (.36, "b19_jolt", .08), (.46, "h_gone", .16), (.80, "b19_jolt1", .09), (.92, "b19_see", .22), (1.26, "b19_jolt1", .09), (1.38, "b19_see", .20), (1.68, "b19_lift", .55), (2.38, "b19_lift1", .08), (2.48, "b19_lift", .18))),
       look="lakelow", blur=.5, z=dict(Y=INW), fx=[snow(40), breath("Y", 1.2)]),
    sh(word("s45", None, -.2), "six", "lake", push((1.62, -3.05, .74), (1.60, 0, .34), 40, "the same hole, but he is small and somebody comes", to=((1.44, -2.45, .60), (1.42, 0, .26), 45), t=(.35, 1.)),
       dict(YK=b19_on(.72, -.02, 0, "b19_gasp", (.35, "b19_push", .40), (b19_broke, "b19_slip", .16), (b19_broke + .40, "b19_push", .34), (b19_took, "b19_slip", .22), (b19_took + .42, "b19_low", .30)),
            JK=[st("stand", 4.10, .12, 180), (0, "stand", 2.32, .06, 180, .82), (.82, "b19_stop", 2.18, .06, 180, .22), (1.20, "b19_stare", 2.18, .06, 180, .35), (b19_took - .15, "r1l_knee", 2.32, .06, 180, .42)]),
       later="many years earlier: he is six and it is a bright day", look="lakesix", scale=dict(YK=.94), ice="six", z=dict(YK=[(0, -.84), (.26, -.66), (.60, -.68), (1.0, -.60), (b19_broke, -.60), (b19_broke + .20, -.76), (b19_broke + .70, -.66), (b19_took, -.66), (b19_took + .28, -.90), (b19_took + .62, -.80)]),
       cling=dict(YK=[(-1, 9, "R", EDGE)] + b19_way("L", (0, (.62, .32, .24)), (.16, (.78, .34, .40)), (.36, (1.14, .17, .07)), (b19_broke, (1.14, .17, .07)), (b19_broke + .16, (.96, .20, -.06)), (b19_broke + .36, (.84, .30, .32)), (b19_broke + .56, (1.12, .18, .07)), (b19_took, (1.12, .18, .07)), (b19_took + .26, (.92, .20, -.04)), (b19_took + .50, (.80, .20, -.28)))),
       fx=[dict(k="splash", t=0, at=(.62, 0, -.08), size=.55), dict(k="shards", t=b19_broke, at=(1.08, .17, .04), n=9, size=.55, col="#cfeaf8", v=(-.2, 0, 1.8)), dict(k="splash", t=b19_broke + .08, at=(.86, .10, -.08), size=.45), dict(k="splash", t=b19_took + .10, at=(.74, 0, -.08), size=.6), dict(k="dust", t=.86, at=(2.04, .06, 0), n=9, size=.55, col="#eef3fa"), breath("JK", .7), breath("YK", .9)]),
    sh(word("s45", "Juno", -.1), "flat", "lake", push((1.95, -2.35, .52), (1.72, 0, .16), 42, "she makes herself flat and does not think about it, and we slide with her", to=((1.42, -1.72, .42), (1.34, 0, .13), 42), t=(.05, .62)),
       dict(YK=b19_on(.72, -.02, 0, "b19_low", (b19_f(1.62), "b19_tug", .20), (b19_f(1.62) + .55, "b19_low", .40)),
            JK=[st("r1l_cr0", 2.72, 0, 180), (b19_f(.10), "r1l_cr1", 2.38, 0, 180, b19_f(.42)), (b19_f(.56), "r1l_cr2", 2.10, .01, 180, b19_f(.42)), (b19_f(1.02), "r1l_cr1", 1.88, .02, 180, b19_f(.42)), (b19_f(1.62), "r1l_have", 1.87, .02, 180, .30), (b19_f(1.62) + .55, "r1l_brace", 1.90, .02, 180, .35)]),
       look="lakesix", scale=dict(YK=.94), ice="six", z=dict(YK=[(0, -.80), (b19_f(1.0), -.82), (b19_f(1.45), -.87), (b19_f(1.62), -.87), (b19_f(1.62) + .24, -.78), (b19_f(1.62) + .6, -.80)]),
       cling=dict(YK=b19_way("R", (0, EDGE), (b19_f(.95), EDGE), (b19_f(1.45), (1.11, -.12, .06)), (b19_f(1.62), (1.11, -.12, .06)), (b19_f(1.62) + .24, b19_G)) + b19_way("L", (0, (.80, .20, -.28)), (b19_f(1.62) + .30, (.80, .20, -.28)), (b19_f(1.62) + .52, (.88, .24, .20)), (b19_f(1.62) + .74, b19_YL)),
                  JK=b19_way("L", (0, (2.06, -.14, .05)), (b19_f(.08), (2.06, -.14, .05)), (b19_f(.22), (1.96, -.17, .14)), (b19_f(.38), (1.86, -.16, .05)), (b19_f(.92), (1.86, -.16, .05)), (b19_f(1.08), (1.66, -.19, .15)), (b19_f(1.24), (1.46, -.18, .05)), (b19_f(1.66), (1.46, -.18, .05)), (b19_f(1.78), (1.32, -.22, .19)), (b19_f(1.92), b19_JL))
                  + b19_way("R", (0, (2.06, .14, .05)), (b19_f(.46), (2.06, .14, .05)), (b19_f(.62), (1.86, .18, .15)), (b19_f(.78), (1.68, .15, .05)), (b19_f(1.26), (1.68, .15, .05)), (b19_f(1.40), (1.44, .10, .18)), (b19_f(1.52), (1.17, -.05, .10)), (b19_f(1.62), (1.17, -.05, .10)), (b19_f(1.62) + .24, b19_JR))),
       fingers=dict(YK=[(0, "open"), (b19_f(1.56), "grip")]), hit=[b19_f(1.55)], hitk=.35,
       fx=[dict(k="dust", t=b19_f(q), at=(x, -.05, 0), n=6, size=.35, col="#eef3fa") for q, x in ((.15, 2.5), (.60, 2.2), (1.05, 1.95))] + [dict(k="ring", t=b19_f(1.62) + .12, at=(.74, 0, -.15), size=.5, flat=1, col="#d8ecfa", dur=1.2), breath("JK", .7), breath("YK", .9)]),
    sh(word("s45", "The", -.1, 1), "edge", "lake", hold(*GRIPCAM(EDGE), "this is the picture the whole film comes back to"),
       dict(YK=b19_on(.70, -.02, 0, "b19_low", (b19_cut, "b19_slip", .16), (b19_cut + .42, "b19_tug", .40), (1.45, "b19_low", .40)),
            JK=[st("b19_brace", 1.90, .06, 180), (b19_cut + .02, "b19_have", 1.86, .06, 180, .16), (b19_cut + .42, "b19_brace", 1.91, .06, 180, .42)]),
       look="lakesix", scale=dict(YK=.94), ice="six", z=dict(YK=[(0, -.80), (b19_cut, -.80), (b19_cut + .16, -.87), (b19_cut + .42, -.87), (b19_cut + .82, -.79), (1.8, -.80)]),
       cling=dict(YK=b19_h("R", b19_G) + [(-1, 9, "L", b19_YL)], JK=b19_h("L", b19_JL) + b19_h("R", b19_JR)), fingers=dict(YK="grip"), ache=[(0, 0), (b19_cut, 0), (b19_cut + .14, .16), (1.9, .06)], hit=[b19_cut + .04], hitk=.25,
       fx=[dict(k="ring", t=b19_cut + .10, at=(.74, -.02, -.15), size=.4, flat=1, col="#d8ecfa", dur=1.2), breath("JK", .7), breath("YK", .8)]),
    sh(sec(283.5), "pullout", "lake", push((1.45, -2.45, .72), (1.38, 0, .20), 48, "one hand was enough, and we go with it", to=((2.20, -2.25, .95), (2.14, -.05, .12), 48), t=(.15, .72)),
       dict(YK=[st("h_edge", .72, -.02, 0), (.20, "u_slow", .84, -.02, 0, .45), (.98, "r1m_hang", 1.12, -.02, 0, .55), (1.78, "r1m_flat", 1.49, -.02, 0, .60), (2.55, "r1m_sunk", 1.49, -.02, 0, .35), (3.05, "r1m_puff", 1.49, -.02, 0, .30), (3.45, "r1m_sunk", 1.49, -.02, 0, .45)],
            JK=[st("b20_low", 1.50, -.06, 180), (.20, "b20_heave", 1.72, -.06, 180, .42), (.66, "b20_low", 1.70, -.06, 180, .24), (.98, "b20_heave", 2.08, -.06, 180, .52), (1.56, "b20_low", 2.06, -.06, 180, .20), (1.78, "b20_heave", 2.50, -.06, 180, .56), (2.38, "r1m_drop", 2.70, -.06, 180, .22), (2.60, "r1m_sunk", 2.87, -.06, 180, .24), (3.25, "r1m_puff", 2.87, -.06, 180, .30), (3.65, "r1m_sunk", 2.87, -.06, 180, .40)]),
       look="lakesix", scale=dict(YK=.94), z=dict(YK=[(0, -.80), (.20, -.80), (.58, -.62), (.98, -.62), (1.45, -.06), (1.78, -.06), (2.28, 0)]), ice="six",
       cling=dict(YK=[(-1, 1.45, "L", (1.14, .13, .06))] + r1m_grip("R", (0, 0, 0)), JK=r1m_grip("both",(.05, -.07, .04), (.06, .07, .04))), fingers=dict(YK="grip"), hit=[2.72], hitk=.4,
       fx=[dict(k="splash", t=.30, at=(.86, 0, -.10), size=.35), dict(k="splash", t=1.05, at=(.92, 0, -.08), size=.5), breath("JK", .8), breath("YK", .9)]),
    sh(word("s46", None, -1.0), "gloveoff", "lake", hold((.22, -1.72, .68), (.12, -.04, .44), 46, "he takes off the thing that kept him strong"), later="the memory is over, we are back with the man in the hole", act=
       dict(Y=b20_on(0, 0, 0, "b20_tip", (.12, "b20_tug", .16), (.32, "b20_tip", .16), (.55, "b20_tug", .16), (.75, "b20_tip", .18), (1.00, "b20_off", .24), (1.34, "b20_toss", .32), (1.72, "b20_bare", .38))),
       look="lakelow", z=dict(Y=INW), glove=dict(Y=[(0, 1), (1.02, 1), (1.03, 0)]),
       lay=dict(glove1=[(0, AWAY), (1.98, AWAY), (1.99, b20_LIES)]), hold=dict(glove=[(0, AWAY), (1.03, ("Y", "R", b20_ONHAND)), (1.05, ("Y", "hangL", TR((-.05, -.10, -.02)) @ RY(1.2)), .12), (1.18, ("Y", "hangL", TR((0, -.10, -.09)) @ RY(.1)), .16), (1.62, (*b20_LIES[:3], 40), .36, .16, .222), (1.99, AWAY)]),
       ache=[(0, 0), (1.05, 0), (1.35, .35), (1.8, .4), (2.2, .95)], fingers=dict(Y="open"), fx=[snow(60), breath("Y")]),
    sh(word("s46", "And", -.1), "feel", "lake", hold((-1.60, -.85, 1.72), (.42, -.02, -.02), 48, "over his shoulder: left is silent, right hurts, so it is right"),
       dict(Y=b20_on(0, 0, 0, "b20_bare") + b20_on(0, 0, 78, "b20_bare", (.02, "b20_left", .42), (.55, "b20_left1", .35))[1:] + [(.94, "b20_over", 0, 0, 10, .22)] + b20_on(0, 0, -45, "b20_right", (1.16, "b20_right", .24), (1.48, "b20_yank", .10))[1:]), cling=dict(Y=[(round(1.68 + .09 * i, 2), 9, "R", (.38 + .05 * (-1) ** i, -.60 + .04 * (-1) ** i, -.14 + .03 * (-1) ** i)) for i in range(9)]),      # the hand shakes; few keys, because every key makes the feet three times as slow to work out
       look="lakelow", z=dict(Y=INW), glove=dict(Y=0), lay=dict(glove1=[(0, b20_LIES)]), ache=[(0, .95), (.40, .10), (1.42, .10), (1.54, 1.3), (2.3, 1.)], fingers=dict(Y="open"),
       fx=[snow(60), dict(k="ring", t=.38, at=(.12, .62, -.15), size=.28, flat=1, col="#d8ecfa", dur=1.0), dict(k="ring", t=1.36, at=(.30, -.55, -.15), size=.22, flat=1, col="#d8ecfa", dur=.8), dict(k="ring", t=1.55, at=(.40, -.62, -.15), size=.40, flat=1, col="#ffe6c0", dur=1.0), breath("Y", .9)]),
    sh(sec(292), "dive", "lake", push((2.20, -1.70, .84), (.18, .10, .28), 42, "he goes where it hurts, and we stay behind with his glove", to=((1.95, -1.65, 1.25), (.05, .28, -.02), 42), t=(.55, 1.)),
       dict(Y=[(-1, "b20_yank1", 0, 0, -45)] + b20_on(0, 0, 0, "b20_air", (.05, "b20_air", .46), (.66, "r2b_coil", .27))[1:] + [(.947, "r2b_leap", -.28, 0, 0, .18), (1.127, "r2b_down", -.10, 0, 0, .33)]),
       look="lakelow", blur=.5, z=dict(Y=[(0, INW), (.947, INW)] + [(round(.967 + i / 60, 4), r2b_z(.967 + i / 60)) for i in range(50)]), glove=dict(Y=0), lay=dict(glove1=[(0, b20_LIES)]), ache=.8, fingers=dict(Y="open"),
       fx=[snow(60), dict(k="splash", t=1.20, at=(.62, 0, -.10), size=.8), dict(k="splash", t=1.50, at=(.15, 0, -.10), size=.6), dict(k="ring", t=1.85, at=(.12, 0, -.15), size=.7, flat=1, col="#d8ecfa", dur=1.5), breath("Y", .8, dur=.9)]),
    sh(sec(294.5), "columns", "under", travel([(0, (-2.6, -3.5, .65), (-.3, -1.05, 1.72), 34), (.5, (.55, -2.95, .60), (1.4, -.35, 1.72), 34), (1, (2.3, -2.4, .70), (2.95, .2, 1.62), 36)], "we go with him past the pillars of light, the ice far above"),      # he swims in FRONT of the light, never inside its cards
       dict(Y=b21_way("b21_col", (-1, -2.05, -1.50, 18), (-.9, 5.15, .90, 18, 6))), look="underlight", z=dict(Y=[(0, .42), (2, .50), (4.2, .42)]), glove=dict(Y=0), ache=[(0, .35), (4, .5)], fingers=dict(Y="open"),
       fx=[drift(), bub((-.5, -1.1, 1.6), 26), bub((1.6, -.3, 1.6), 16, t=1.3)]),
    sh(sec(297.4), "adrift", "under", push((5.75, -3.85, 1.42), (5.10, 0, 1.30), 34, "she is near us and he is small behind her, and the water carries her away from him: now we know how far it is", to=((6.15, -3.80, 1.42), (5.60, 0, 1.30), 34), t=(.05, 1.)),
       dict(J=b24_way("b24_limp", (-1, 5.10, -1.05, 180), (-.9, 6.95, -1.05, 200, 3.9)), Y=b21_way("b21_col", (-1, 2.10, 1.10, 8), (-.9, 4.70, 1.25, 8, 4.))), look="underlight", later="further on in the same water, Juno",
       z=dict(J=[(0, .34), (2.6, .26)], Y=.42), hatoff=dict(J=1), glove=dict(Y=0), ache=.9, fingers=dict(Y="open"), fx=[drift(v=.6), bub((5.75, -1.1, 1.75), 9, t=.2)]),
    sh(sec(299.8), "shaking", "under", b21_nearer(track("Y", "brighter means nearer: the hand leads and he follows", off=(.55, -2.35, .05), h=1.10, lens=42, lead=.1), .30, (.42, 0, .06), .85, 2.4),
       dict(Y=b21_way("b21_shk", (-1, 2.97, .98, 10), (-.9, 4.45, 1.18, 10, 1.95), (1.05, 5.05, 1.06, -16, 1.), (2.05, 6.70, .56, -16, 3))), look="underlight", z=dict(Y=.42), glove=dict(Y=0), ache=[(0, .3), (.90, .3), (1.25, 1.1), (1.75, .85), (2.6, 1.3)], fingers=dict(Y="open"),
       fx=[drift(), bub((3.6, .7, 1.7), 12), bub((5.0, .6, 1.7), 14, t=1.15)]),
    sh(sec(302.2), "gap", "under", push((8.05, -4.9, 1.25), (8.05, 0, 1.25), 33, "both in one picture: his light on one side, she on the other, and the water between them is less than before", by=.10),
       dict(Y=b21_way("b21_drk", (-1, 4.75, .95, -6), (-.9, 6.80, .74, -6, 2.8)), J=b24_way("b24_limp", (-1, 9.80, .04, 180), (-.9, 10.25, .04, 188, 2.8))), look="underlight",
       z=dict(Y=.40, J=.16), hatoff=dict(J=1), glove=dict(Y=0), ache=[(0, 1.0), (1.6, 1.4)], fingers=dict(Y="open"), fx=[drift(v=.5), bub((9.95, .1, 1.6), 7, t=.2)]),
    sh(sec(303.9), "dark", "under", b21_round("the last light stays behind him, we let him pass, and then there is nothing in front of him any more", 48, -30, 2.5, 2.15, 1.12, 38, .0),
       dict(Y=b21_way("b21_drk", (-1, 5.75, 1.02, -14), (-.9, 10.15, -.08, -14, 6.5))), look=("underlight", "underdark", .4, 2.1), z=dict(Y=[(0, .40), (4.5, .32)]), glove=dict(Y=0), ache=[(0, .8), (1.3, .55), (2.4, 1.0)], fingers=dict(Y="open"),
       fx=[drift(), bub((5.6, .8, 1.7), 12)]),
    sh(sec(306.5), "closed", "under", hold((7.0, -1.9, .55), (.98, -2.05, 1.88), 52, "the way back closes, and there is only forward"),
       dict(Y=b21_way("b21_cls", (-1, 3.95, -2.50, 176), (1.50, 4.05, -2.42, 52, .85))), look=("underlight", "underdark", -1.2, 1.3), lay=dict(slab1=[(0, (-3.5, 1.7, 2.86))]), size=dict(slab1=1.8), z=dict(Y=[(0, .10), (2.5, .16)]), glove=dict(Y=0), lid=[(0, .06), (.15, .06), (1.30, 1)], soft=.12, without=(None, "lightB", "lightE"), hit=[1.28], hitk=1., ache=[(0, .25), (1.3, .25), (2.1, 1.0)], fingers=dict(Y="open"),
       fx=[drift(), bub((3.8, -2.4, 1.75), 9)]),
    sh(sec(309), "hatby", "under", travel([(0, (9.10, -2.6, 1.62), (9.10, 0, 1.62), 60), (.45, (9.20, -2.6, 1.64), (9.20, 0, 1.64), 60), (1, (10.25, -2.6, 1.48), (10.25, 0, 1.48), 60)], "a piece of her comes by, and he does not stop"),
       dict(Y=[st("u_reach", 8.0, 0, 0), (0, "b22_a", 8.25, 0, 0, .55), (.55, "b22_b", 8.55, 0, 0, .50), (1.05, "b22_a", 8.85, 0, 0, .45), (1.50, "b22_b", 9.45, 0, 0, .40), (1.90, "b22_a", 9.93, 0, 0, .32), (2.22, "b22_b", 10.45, 0, 0, .34)]),
       look=("underlight", "underdark", -2.6, 3.4), later="he has swum a long way on in the dark",
       z=dict(Y=[(0, .45), (1.2, .40), (2.5, .28)]), glove=dict(Y=0), ache=[(0, .8), (.6, 1.5), (1.4, .9), (2.5, .9)], fingers=dict(Y="open"),
       lay=dict(hat=[(0, (10.15, .02, 1.78, 15, 25, 0)), (.75, (9.37, .02, 1.88, 25, 5, 25)), (1.05, (9.16, .02, 2.13, 30, -15, 40)), (1.5, (8.80, .0, 2.09, 40, -30, 60)), (2.6, (7.9, -.05, 1.90, 60, -50, 100))]), fx=[drift()]),
    sh(sec(311.5), "pain", "under", push((12.15, -2.05, 1.02), (10.78, 0, 1.20), 60, "it hurts so much that he stops, and goes on anyway: from in front, so that the hand comes toward us", to=((12.30, -1.75, 1.06), (11.02, 0, 1.24), 60)),
       dict(Y=[st("b22_b", 10.30, 0, 0), (-.05, "b22_a", 10.44, 0, 0, .30), (.25, "b22_jerk", 10.48, 0, 0, .14), (.39, "b22_fold", 10.52, 0, 0, .30)] + b22_shake("b22_fold", "b22_fold2", .70, 1.30, 10.52, 10.55) + [(1.30, "b22_half", 10.60, 0, 0, .38), (1.68, "b22_out", 10.72, 0, 0, .42)] + b22_shake("b22_out", "b22_out2", 2.10, 2.70, 10.72, 10.75)),
       z=dict(Y=[(0, .28), (.4, .30), (1.3, .24), (2.5, .26)]), glove=dict(Y=0), without=("bumps",), ache=[(0, .9), (.22, .9), (.32, 1.7), (.7, 1.1), (1.0, 1.3), (1.3, 1.0), (2.2, 1.7)], fingers=dict(Y="open"), fx=[drift(), bub((11.05, .55, 1.40), 18, t=.35)]),
    sh(sec(314), "sleeve", "under", hold((11.98, -1.12, 1.00), (11.50, 0, 1.22), 50, "at the edge of his light there is a hand"),
       dict(Y=[st("b22_out", 10.34, 0, 0), (0, "b22_out", 10.50, 0, 0, .8)] + b22_shake("b22_out", "b22_out2", .80, 2.40, 10.50, 10.62, .16), J=[st("b22_given", 12.62, .04, 180), (-.3, "b22_given2", 12.63, .04, 180, 1.1), (.8, "b22_given", 12.62, .04, 180, 1.1)]),
       look=("underdark", "undergrip", .05, .8), z=dict(Y=[(0, .20), (.8, .12)], J=.02), glove=dict(Y=0), without=("bumps",), hatoff=dict(J=1), ache=1.1, fingers=dict(Y="open", J="open"), fx=[drift()]),
    sh(sec(316), "grip", "under", hold(*GRIPCAM(DEEP), "the same picture as when they were six"),
       dict(Y=[st("b22_out", 10.62, 0, 0), (0, "b22_back", 10.61, 0, 0, .36), (.36, "b22_out", 10.90, 0, 0, .22), (.70, "b22_back", 10.94, 0, 0, .50)], J=[st("b22_given", 12.62, .04, 180), (.78, "r1o_tug", 12.60, .04, 180, .34), (1.14, "b22_given", 12.59, .04, 180, .80)]),
       look="undergrip", z=dict(Y=.12, J=.02), cling=dict(Y=[(.60, 9, "R", (11.97, -.03, 1.22))], J=[(.60, .66, "R", (12.08, .05, 1.23)), (.78, 9, "R", (12.05, .05, 1.22))]), blur=.4,
       glove=dict(Y=0), without=("bumps",), hatoff=dict(J=1), ache=[(0, 1.1), (.6, 1.3), (1.0, 1.0)], fingers=dict(Y=[(0, "open"), (.62, "grip")], J="open"), fx=[drift(still=.65), bub((12, 0, .9), 10, still=.65)]),
    sh(word("s47", None, -.1), "kept", "under", push((12.0, -4.1, 1.22), (12.0, 0, 1.14), 40, "two people and one light in all this black", to=((12.0, -2.75, 1.26), (12.0, 0, 1.20), 40), t=(.05, 1.)),
       dict(Y=[st("b23_y0", 11.42, 0, 0), (-.1, "r1o_y1", 11.44, 0, 0, 1.1), (1.1, "b23_y0", 11.42, 0, 0, 1.3)], J=[st("b23_j0", 12.58, .04, 180), (-.3, "b23_j1", 12.57, .04, 180, 1.5), (1.2, "b23_j0", 12.58, .04, 180, 1.4)]),
       look="undergrip", z=dict(Y=b23_float(2.6, .02, .025, 2.6), J=b23_float(2.6, .02, .025, 2.6, -.12)), cling=dict(Y=[(-1, 9, "R", b23_JOIN)], J=[(-1, 9, "R", (12.05, .05, 1.22))]), ache=[(0, 1.), (1.2, 1.25), (2.4, 1.05)], fingers=dict(Y="grip", J="open"), **b23_KIT,
       fx=[drift(v=.25), dict(r1o_SHINE, at=(12.0, .45, 1.22))]),
    sh(word("s47", "It", -.1), "letgo", "under", push((12.0, -2.60, 1.30), (12.0, 0, 1.24), 42, "he holds on, that is all he ever did right", to=((12.02, -1.75, 1.44), (11.90, .04, 1.40), 42), t=(.12, .92)),
       dict(Y=[st("b23_y0", 11.42, 0, 0), (.05, "b23_lean", 11.45, 0, 0, .55), (.70, "r1o_draw", 11.64, -.03, 0, 1.15), (1.95, "r1o_hug", 11.68, -.04, 0, .65), (2.75, "r1o_tight", 11.69, -.04, 0, .80), (3.65, "r1o_tight1", 11.68, -.04, 0, .95), (4.65, "r1o_tight", 11.69, -.04, 0, .95)],
            J=[st("b23_j0", 12.58, .04, 180), (.72, "r1o_come", 12.32, .20, 180, 1.20), (2.0, "r1o_rest", 12.25, .22, 180, .75), (2.85, "r1o_rest1", 12.23, .22, 180, .95), (3.85, "r1o_rest", 12.24, .22, 180, 1.0), (4.9, "r1o_rest1", 12.23, .22, 180, .8)]),      # her head beside his, not behind it
       look="undergrip", z=dict(Y=[(0, .02), (.7, .03), (1.9, .12), (2.8, .16), (4.2, .13), (5.7, .16)], J=[(0, .02), (.7, .02), (1.9, .12), (2.8, .17), (4.2, .14), (5.7, .17)]),
       cling=dict(Y=b23_way("R", b23_HELD) + b23_way("L", [(1.15, (11.86, .46, 1.34)), (1.65, (12.13, .50, 1.26)), (2.25, (12.30, .36, 1.25))], 1.15), J=b23_way("R", b23_off(b23_HELD, .08, .08, 0))),      # the glowing hand never leaves hers: his OTHER arm goes round her
       ache=[(0, 1.05), (1.8, .95), (3.0, .85), (5.6, .7)], fingers=dict(Y="grip", J="open"), **b23_KIT,
       fx=[drift(v=.25), dict(r1o_SHINE, at=(11.95, .45, 1.36)), bub((11.95, .1, 1.5), 7, t=2.7, dur=.6)]),
    sh(word("s48", None, -.1), "cold", "under", hold((12.02, -1.42, 1.50), (11.90, .02, 1.56), 40, "everything he gave away comes back at once"),
       dict(Y=[st("b23_tight1", 11.70, -.02, 0), (.0, "b23_feel", 11.70, -.02, 0, .24), (.42, "b23_gasp", 11.69, -.02, 0, .16)] + b23_shake("b23_gasp", "b23_gasp1", .60, 1.15, 11.69, -.02, 0),
            J=[st("r1o_rest1", 12.23, .22, 180), (.42, "r1o_rest", 12.24, .22, 180, .3)]),
       look=("undergrip", "underdark", .25, .95), z=dict(Y=.16, J=.17), cling=dict(Y=[(-1, 9, "R", b23_KEEP), (-1, 9, "L", (12.30, .36, 1.25))], J=[(-1, 9, "R", (12.01, -.07, 1.35))]), grey=dict(Y=[(0, 0), (.45, 0), (.85, .5)]), ache=[(0, .7), (.12, .4), (.4, .03), (1., .0)],
       frost=[(0, 0), (.06, .02), (.70, 1)], fingers=dict(Y="grip", J="open"), hit=[.44], hitk=.35, fx=[drift(v=.45), bub((11.90, -.16, 1.70), 110, t=.42)], **b23_KIT),
    sh(sec(327.2), "f1", "kitchen", hold(*C_STOVE, "the first pain comes back"),
       dict(YK=[st("s_touch", *ATSTOVE), (.07, "b23_snap", .84, .45, 0, .12), (.23, "b23_clutch", .80, .45, 0, .18)]), look="kitwarm", fire=.75, hit=[.09], hitk=.5, fx=[dict(k="steam", t=0, at=(1.30, .42, .76), size=.7)]),
    sh(sec(327.7), "f2", "garden", hold(*C_SNOW, "the cold he did not feel comes back"),
       dict(YK=[st("b23_wide", -2.0, .0, -90), (.05, "b23_curl", -2.0, .06, -90, .17)] + b23_shake("b23_curl", "b23_curl1", .22, .62, -2.0, .06, -90)), look="white", fx=[snow(70), breath("YK", .4)]),
    sh(sec(328.2), "f3", "kitchen", hold(*C_CRY, "the grief he sent away comes back"),
       dict(Y=[st("b24_c0", *FLOOR), (-.04, "b24_c1", *FLOOR, .11), (.08, "b24_c0", *FLOOR, .09), (.17, "b24_c1", *FLOOR, .09), (.26, "b24_c2", *FLOOR, .10), (.36, "b24_c1", *FLOOR, .10), (.46, "b24_c0", *FLOOR, .10)]), look="kitnight", show=("caphook",), clock=4),
    sh(sec(328.7), "f4", "porch", hold(*C_PORCH, "the goodbye he forgot comes back"),
       dict(J=[st("p_chest", 5.3, .22, 4), (-.9, "p_chest", 8.1, .42, 4, 2.5)]), scale=dict(J=[(0, 1), (.24, 1), (.242, .001)]), show=("prints",), fx=[snow(80)]),
    sh(word("s48", "And", -.1), "weak", "under", hold((12.0, -3.05, 1.00), (11.95, 0, .88), 38, "now he is only a boy in cold water"),
       dict(Y=b24_way("b24_weak", (-1, 11.69, -.02, 0)), J=b24_way("b24_limp", (-1, 12.22, .09, 180))), soft=1.5,
       z=dict(Y=[(0, .16), (.7, .16), (3.4, -.45)], J=[(0, .18), (.7, .18), (3.4, -.43)]), glove=dict(Y=0), hatoff=dict(J=1), ache=[(0, .4), (1.5, .4), (2.4, .12)], frost=1, fingers=dict(Y="open"),
       fx=[drift(v=.4), dict(k="halo", t=-2, at=(11.95, .45, 1.05), dz=0, r=3.2, a=.18, col="#4a98c4", dur=.1), bub((11.88, -.1, 1.85), 16), bub((11.72, -.1, 1.45), 9, t=2.75)]),
    sh(word("s49", None, -.1), "knock", "under", hold((11.45, -2.45, 1.72), (9.78, .05, 2.42), 43, "the same fist that broke everything breaks nothing"),
       dict(Y=b24_way("b24_knock", (-1, 9.9, 0, 0)), J=b24_way("b24_held", (-1, 10.46, .11, 180))), soft=1.5, later="he has brought her up to the ice",
       z=dict(Y=[(0, .90), (.15, .95), (.42, .88), (.82, .89), (.96, .95), (1.25, .93), (1.6, .95)], J=[(0, .92), (.18, .96), (.48, .89), (.85, .90), (1.0, .96), (1.3, .94), (1.65, .96)]), hit=[.14, .95], hitk=.45, lay=dict(slab1=[(0, (9.95, .25, 3.195, 0, 0, 20))], slab2=[(0, (8.1, 1.0, 3.11, 0, 0, 100))], slab3=[(0, (11.6, 1.3, 3.12, 0, 0, 200))]), size=dict(slab1=2.5, slab2=1.8, slab3=1.9), glove=dict(Y=0), hatoff=dict(J=1), frost=1, ache=.3, fingers=dict(Y="grip"),
       fx=[drift(v=.5), dict(k="ring", t=.14, at=(9.98, -.20, 2.92), size=.35, flat=1, col="#9fd0e8", dur=.6), dict(k="ring", t=.95, at=(9.98, -.20, 2.92), size=.28, flat=1, col="#9fd0e8", dur=.6), bub((9.98, -.22, 2.75), 8, t=.14), bub((9.98, -.22, 2.75), 7, t=.95), bub((10.05, -.1, 2.5), 8, t=1.45)]),
    sh(sec(335.5), "farlight", "under", hold((5.55, -4.6, 1.10), (5.30, .6, 1.72), 40, "the only light is far, and he has two people to carry"), later="he gives up on the ice and swims back toward the light",
       act=dict(Y=b24_way("r1p_swim", (-1, 8.55, .02, 165), (-.9, 4.10, 1.21, 165, 3.7)), J=b24_way("r1p_towed", (-1, 8.56, .287, 165), (-.9, 4.11, 1.477, 165, 3.7))), look=("underdark", "underlight", .9, 2.8), soft=1.4,
       z=dict(Y=[(0, .62), (2.7, 1.0)], J=[(0, .38), (2.7, .76)]), glove=dict(Y=0), hatoff=dict(J=1), frost=1, ache=.3, fx=[drift(v=.5), bub((6.9, .4, 1.9), 10, t=.3), bub((5.3, .8, 2.1), 10, t=1.5)]),
    sh(sec(338), "pushup", "lake", push((1.95, -2.55, .72), (1.25, 0, .14), 40, "she comes out first, that was the whole point: we go along with her", to=((2.20, -2.30, .66), (1.74, .02, .12), 39), t=(.1, .85)), dict(
        Y=[st("b25_ya", .06, 0, 0), (.12, "b25_yb", .42, 0, 0, .50), (.68, "b25_yc", .00, 0, 0, .42), (1.25, "b25_yd", .55, 0, 0, .50), (1.80, "b25_yhang", .60, 0, 0, .95)],      # slowly: the elbow rises while the shoulder sinks
        J=[st("b25_j0", .66, 0, 0), (.12, "r4_out", 1.06, 0, 0, .50), (.72, "r4_in", 1.28, 0, 0, .42), (1.22, "r4_on", 1.78, 0, 0, .46), (1.72, "r4_in", 2.30, .05, 4, .46), (2.18, "r4_flat", 2.30, .05, 4, .22), (2.44, "r4_cough", 2.30, .05, 4, .12), (2.58, "r4_flat", 2.30, .05, 4, .24)]), look="lakelow",
        z=dict(Y=[(0, -1.20), (.12, -1.20), (.62, -1.0), (1.15, -1.05), (1.25, -1.05), (1.62, -.95), (2.83, -1.42), (3.0, -1.42)], J=0),      # one even way down: a stop in between squashes him, and his skin comes through the frost
        cling=dict(Y=b25_pair([(0, .60, -.02), (.12, .60, -.02), (.62, 1.0, .14), (.80, .92, .16), (1.12, .40, .11), (1.25, .40, .11), (1.70, 1.12, .09), (1.92, 1.14, .06)], .15),
                   J=[q for h, y, d in (("L", .30, 0), ("R", -.30, .10)) for q in b25_way(h, [(0, (1.50, y * .6, .06)), (.46 + d, (1.56, y * .8, .06)), (.60 + d, (1.84, y, .15)), (.74 + d, (2.08, y, .05)), (1.32 + d, (2.08, y, .05)), (1.46 + d, (2.42, y, .15)), (1.60 + d, (2.88, y + .05, .05))])]),      # her hands go ahead of her head, one after the other, and never stay behind the shoulders
        glove=dict(Y=0), hatoff=dict(J=1), frost=1, fx=[snow(70), dict(k="splash", t=0, at=(.55, 0, -.12), size=.7), dict(k="splash", t=1.22, at=(.70, 0, -.12), size=.5, n=14), dict(k="ring", t=1.9, at=(.60, 0, -.15), size=.5, flat=1, col="#d8ecfa", dur=1.2)]),
    sh(sec(340.75), "slip", "lake", hold((2.02, -.92, .36), (.98, -.02, .04), 45, "one hand lets go, then the other, and we cannot reach them"), dict(
        Y=[st("b25_yhang", .60, 0, 0), (.70, "b25_yslip", .57, 0, 0, .40), (1.30, "b25_ysink", .50, 0, 0, .45)], J=[st("r4_flat", 2.30, .05, 4), (.25, "r4_cough", 2.30, .05, 4, .14), (.42, "r4_flat", 2.30, .05, 4, .3)]), look="lakelow", z=dict(Y=[(0, -1.42), (.55, -1.44), (.85, -1.55), (1.25, -1.62), (1.50, -1.82), (1.72, -2.15), (1.95, -2.8)]),
        cling=dict(Y=b25_way("L", [(0, (1.14, .15, .06)), (.22, (1.14, .15, .06)), (.32, (1.11, .15, .06)), (.44, (1.10, .15, .06)), (.60, (1.02, .16, .05)), (.72, (.90, .18, -.10)), (.86, (.80, .20, -.45))]) + b25_way("R", [(0, (1.14, -.15, .06)), (.72, (1.14, -.15, .06)), (.84, (1.10, -.15, .06)), (1.10, (1.09, -.15, .06)), (1.22, (1.05, -.16, .06)), (1.36, (1.04, -.16, .05)), (1.54, (.94, -.17, .0)), (1.72, (.84, -.17, -.24)), (1.86, (.78, -.16, -.6))])),
        glove=dict(Y=0), hatoff=dict(J=1), frost=1, fingers=dict(Y="open"), fx=[snow(60), dict(k="ring", t=.78, at=(.82, .18, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.0), dict(k="ring", t=1.70, at=(.82, -.16, -.15), size=.45, flat=1, col="#d8ecfa", dur=1.2), dict(k="ring", t=1.45, at=(.62, 0, -.15), size=.5, flat=1, col="#d8ecfa", dur=1.2)]),
    sh(sec(342.7), "turn", "lake", hold((-.10, -2.35, .98), (1.45, .05, .24), 44, "she lifts her head, looks for him and turns round: between her and us there is only the empty hole"),
       dict(J=[st("r4_flat", 2.30, .05, 4), (.10, "r1l_knee", 2.14, .05, 4, .30), (.44, "r1l_knee", 2.10, .02, 172, .46), (.92, "r4_over", 2.02, .0, 180, .30)]),
       look="lakelow", hatoff=dict(J=1), frost=1, fx=[snow(70)] + [dict(k="ring", t=t, at=(.76, -.10, -.15), size=z, flat=1, col="#d8ecfa", dur=1.3) for t, z in ((-.3, .5), (.1, .42))]),
    sh(sec(344.05), "empty", "lake", hold((1.55, -2.0, .98), (.05, .08, -.10), 50, "nothing happens for as long as we can bear it"), dict(), look="lakelow", fx=[snow(80)] + [dict(k="ring", t=t, at=(.76, -.10, -.15), size=z, flat=1, col="#d8ecfa", dur=1.3) for t, z in ((-.5, .42), (-.05, .30), (.35, .2))]),
    sh(word("s50", None, -.1), "again", "lake", hold(*GRIPCAM(EDGE), "the third time it is her who does not let go"), dict(
        J=[st("b25_reach", 1.66, -.06, 180), (1.15, "b25_pull", 1.86, -.06, 180, .62), (1.92, "b25_hold", 2.05, -.06, 180, .62), (3.4, "b25_bow", 2.05,-.06, 180, .9)],
        Y=[st("r1q_ycome", .56, -.02, 0), (2.45, "r1q_ygasp", .54, -.02, 0, .5), (3.5, "r1q_yweak", .52, -.02, 0, .7)]), look="lakelow", z=dict(Y=[(0, -2.0), (1.1, -2.0), (1.8, -1.72), (2.5, -1.58), (3.3, -1.42), (4.4, -1.32)]),
        cling=dict(J=b25_way("L", [(0, (.93, -.28, -.24)), (.35, (.84, -.33, -.24)), (.70, (.99, -.26, -.23)), (.95, (.93, -.28, -.27))] + b25_JL) + b25_way("R", [(0, (1.24, .16, .07)), (2.20, (1.24, .16, .07)), (2.38, (1.23, .07, .18)), (2.58, b25_JR)]) + b25_shiver("L", b25_JL[-1][1], b25_D, 2.9, 5) + b25_shiver("R", b25_JR, b25_D, 2.9, 5),
                   Y=b25_way("R", [(t, tuple(a + b for a, b in zip(p, q))) for (t, p), q in zip(b25_JL, r1q_YR)]) + b25_way("L", [(3.5, (.88, .26, -.05)), (3.8, (1.02, .25, .14)), (4.0, (1.12, .25, .06))]) + b25_shiver("R", r1q_HAND, b25_D, 2.9, 5)),
        glove=dict(Y=0), hatoff=dict(J=1), frost=[(0, 1), (r1q_T - .002, 1), (r1q_T, 0)], lay={f"snowball{i + 1}": r1q_chip(i, *q[:3]) for i, q in enumerate(r1q_ICE)}, size={f"snowball{i + 1}": q[3] for i, q in enumerate(r1q_ICE)}, fingers=dict(Y="grip"), ache=[(0, 0), (1.3, 0), (2.4, .22)], fx=[snow(60), dict(k="dust", t=r1q_T, at=(.90, -.22, .06), n=9, size=.30, col="#eef6fd"), dict(k="ring", t=r1q_T + .36, at=(.86, -.28, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.),dict(k="ring", t=.05, at=(.90, -.30, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.), dict(k="ring", t=.65, at=(.95, -.28, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.), dict(k="ring", t=1.75, at=(.66, .0, -.17), size=.32, flat=1, col="#d8ecfa", dur=.8)]),      # no breath here: so near it was a grey patch with a cut edge
    sh(word("s51", None, -.1), "backs", "lake", push((2.41, -.54, 2.85), (2.41, -.38, 0), 38, "they shake, and shaking means alive", by=.12), dict(Y=[st("i_backshake", 1.95, -.45, -90)], J=[st("i_backshake@.93+.05", 2.88, -.45, -90)]), look="lakedusk", later="she has pulled him out, the day has gone", noblob=0, glove=dict(Y=0), hatoff=dict(J=1), lay=b25_lie(), size=b25_size, z=dict(Y=b25_quake(0, 2), J=b25_quake(.03, 2)), cling={n: q + r for (n, q), r in zip(b25_joined(2).items(), ([(-1, 99, "R", (1.50, -.48, .08))] + b25_shiver("R", (1.50, -.48, .08), (.026, .020, .014), 0, 2, .19), [(-1, 99, "L", (3.29, -.46, .08))] + b25_shiver("L", (3.29, -.46, .08), (.026, .020, .014), .04, 2, .21)))}, fx=[snow(60), breath("Y", .8), breath("J", .9)]),
    sh(word("s51", "You'd", -.1), "shakes", "lake", hold((.12, -1.08, .46), (1.95, -.16, .50), 38, "he looks at a shaking hand as if it were a present"), dict(Y=[st("i_backshake", 1.95, -.45, -90), (.35, "i_backup", 1.95, -.45, -90, 1.0), (1.4, "i_backupshake", 1.95, -.45, -90, .1)], J=[st("i_backshake@.93+.05", 2.88, -.45, -90), (2.5, "b25_look", 2.88, -.45, -90, .8)]), look="lakedusk", noblob=0, glove=dict(Y=0), hatoff=dict(J=1), ache=.25, fingers=dict(Y="open"), lay=b25_lie(True), size=b25_size, z=dict(Y=b25_quake(0, 4.6), J=b25_quake(.03, 4.6)),
        cling=dict(Y=b25_joined(5)["Y"] + [(1.1, 99, "R", b25_SKY)] + b25_shiver("R", b25_SKY, (.014, .042, .016), 1.2, 5, .19) + [(-1, .45, "R", (1.50, -.48, .08))], J=b25_joined(5)["J"] + [(-1, 2.6, "L", (3.29, -.46, .08))]), fx=[snow(40), breath("Y", .8), breath("J", .95), dict(k="halo", t=-2, at=(30, 14.4, 12.6), dz=0, r=1.6, dur=.1), dict(k="halo", t=-2, at=(30, 14.4, 12.6), dz=0, r=.45, dur=.1)]),
    sh(word("s52", None, -1.2), "winter", "kitchen", hold(*b26_CAM, "he cries and does not ask it to stop"),
       dict(Y=b26_on(*b26_Y, "b26_cry0", (0, "b26_cry1", .16), (.22, "b26_cry0", .16), (.42, "b26_cry1", .16), (.64, "b26_cry2", .42), (1.10, "b26_cry1", .22), (1.38, "b26_cry0", .14), (1.54, "b26_side", .55), (2.18, "b26_side1", .20)),
            J=b26_on(*b26_J, "b26_back0", (0, "b26_back1", .50), (.60, "b26_back0", .50), (1.15, "b26_back1", .35), (1.55, "b26_backs", .55))),
       look="kitwinter", show=("caphook",), clock=16.6, pane="winter", glove=dict(Y=0), hatoff=dict(J=1), fx=[dict(k="panefall", t=0, kind="snow")]),
    sh(word("s52", "This", -.1), "rain", "kitchen", hold(*b26_CAM, "a whole winter goes by in one place"),
       dict(Y=b26_on(*b26_Y, "b26_side1", (.05, "b26_side", .22), (.36, "b26_side1", .18), (.62, "b26_side", .32), (1.08, "b26_side1", .28), (1.45, "b26_side", .55), (2.45, "b26_up", .95), (3.65, "b26_quiet", .75)),
            J=b26_on(*b26_J, "b26_backs", (.40, "b26_backs1", .60), (1.15, "b26_backs", .70), (2.50, "b26_backq", .95), (3.40, "r1q_pat", .75), (4.15, "b26_backq", .80))),
       look=("kitwinter", "kitspring", 1.2, 3.8), later="snow, rain, sun: the whole winter", show=("caphook",), clock=[(0, 16.6), (.7, 16.6), (4.2, 28.6)], pane="winter", swap=[(2.7, "pane_winter", "pane_day"), (3.4, "pane_day", "pane_spring")], fire=[(0, .9), (1.2, .9), (3.8, .5)], glove=dict(Y=0), hatoff=dict(J=1),
       fx=[b26_fall("snow", 0, 1.35, 20), b26_fall("snow", 0, 1.05, 20), b26_fall("snow", 0, .75, 20), b26_fall("rain", .95, 3.0, 30), b26_fall("rain", 1.3, 2.7, 40)]),
    sh(sec(363.8), "drying", "kitchen", travel([(0, (1.555, .24, 1.517), (1.555, .50, 1.518), 45), (.32, (1.552, .20, 1.516), (1.552, .50, 1.517), 45), (1, *b26_END)], "the question mark has run away, and below it they sit"),
       dict(Y=b26_on(*b26_YB, "b26_hold", (0, "r1q_deep", .65), (.65, "b26_hold", .65), (1.3, "b26_smell", .7)), J=b26_on(*b26_JB, "b26_warm", (0, "r1q_rub", .45), (.45, "b26_warm", .45), (.90, "r1q_rub", .45), (1.35, "r1q_glance", .60), (2.05, "b26_warm", .55))), look="kitwarm", later="an evening in spring", blur=.5, hold=dict(cup=[(0, ("Y", "both", b26_CUP))]), fx=[dict(k="steam", t=0, at=("Y", "L"), size=.75, n=6)], **b26_KIT),
    sh(word("s53", None, -1.5), "sip", "kitchen", hold((1.22, -2.55, .86), (.08, -.16, .60), 60, "the first hot thing in ten years that burns him"),
       dict(Y=b26_on(*b26_YB, "b26_smell", (.10, "b26_sip", .50), (.84, "b26_burnt", .13), (1.16, "b26_fan0", .20), (1.38, "b26_fan1", .14), (1.54, "b26_fan0", .14), (1.72, "b26_look", .45), (2.38, "b26_tell", .45), (3.05, "b26_look", .50)),
            J=b26_on(*b26_JB, "b26_warm", (.94, "b26_jstart", .20), (1.40, "b26_jturn", .50), (1.95, "r1q_jlean", .70), (2.75, "b26_jturn", .75))), look="kitwarm",
       hold=dict(cup=[(0, ("Y", "both", b26_CUP)), (.35, ("Y", "both", b26_CUPT), .25), (.84, ("Y", "hangL", b26_CUPL), .12), (2.08, ("Y", "both", b26_CUP), .15)]), fx=[dict(k="steam", t=0, at=("Y", "L"), size=.75, n=6)], **b26_KIT),
    sh(word("s54", None, -1.0), "good", "kitchen", hold((1.55, -2.85, .95), (.22, -.18, .68), 50, "one word, one cup, and nobody has to say more"),
       dict(Y=b26_on(*b26_YB, "b26_look", (.52, "b26_empty", .25), (1.05, "b26_turn", .40), (2.55, "b26_lean", .80)),
            J=b26_on(*b26_JB, "b26_jturn", (.12, "b26_reach", .36), (.60, "b26_lift", .24), (.90, "b26_bring", .38), (1.45, "b26_sip", .45), (2.30, "b26_low", .60), (2.95, "r1q_rest", .75), (3.75, "b26_low", .80))), look="kitwarm",
       hold=dict(cup=[(0, ("Y", "both", b26_CUP)), (.50, ("J", "both", b26_CUPJ), .10), (.90, ("J", "both", b26_CUP), .30), (1.65, ("J", "both", b26_CUPT), .25), (2.25, ("J", "both", b26_CUP), .30)]), fx=[dict(k="steam", t=.8, at=("J", "L"), size=.75, n=6)], **b26_KIT),
]
# ------------------------------------------------------------------ the two calm walks use recorded walking (stick_mocap), all other scenes do not. The LAST line must stay the last line
import stick_body, stick_mocap; _on = stick_body.on
def _both(g): _on(g); stick_mocap.on(g)
stick_body.on = _both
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
    motion.BUSY |= set(BUSY_2_)
_poses_3 = poses
def poses():
    _poses_3()
    motion.relax(POSES_3_); PO.update(POSES_3_)
    motion.BUSY |= set(BUSY_3_)
    motion.FAST |= set(FAST_3_)
_poses_4 = poses
def poses():
    _poses_4()
    motion.relax(POSES_4_); PO.update(POSES_4_)
    motion.BUSY |= set(BUSY_4_)
_poses_5 = poses
def poses():
    _poses_5()
    motion.relax(POSES_5_); PO.update(POSES_5_)
    motion.BUSY |= set(BUSY_5_)
_poses_6 = poses
def poses():
    _poses_6()
    motion.relax(POSES_6_); PO.update(POSES_6_)
    motion.BUSY |= set(BUSY_6_)
_poses_7 = poses
def poses():
    _poses_7()
    motion.relax(POSES_7_); PO.update(POSES_7_)
    motion.BUSY |= set(BUSY_7_)
_poses_8 = poses
def poses():
    _poses_8()
    motion.relax(POSES_8_); PO.update(POSES_8_)
    motion.BUSY |= set(BUSY_8_)
_poses_9 = poses
def poses():
    _poses_9()
    motion.relax(POSES_9_); PO.update(POSES_9_)
    motion.BUSY |= set(BUSY_9_)
_poses_10 = poses
def poses():
    _poses_10()
    motion.relax(POSES_10_); PO.update(POSES_10_)
    motion.BUSY |= set(BUSY_10_)
_poses_11 = poses
def poses():
    _poses_11()
    motion.relax(POSES_11_); PO.update(POSES_11_)
    motion.BUSY |= set(BUSY_11_)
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
    motion.BUSY |= set(BUSY_15_)
_poses_16 = poses
def poses():
    _poses_16()
    motion.relax(POSES_16_); PO.update(POSES_16_)
    motion.BUSY |= set(BUSY_16_)
_poses_17 = poses
def poses():
    _poses_17()
    motion.relax(POSES_17_); PO.update(POSES_17_)
    motion.BUSY |= set(BUSY_17_)
_poses_18 = poses
def poses():
    _poses_18()
    motion.relax(POSES_18_); PO.update(POSES_18_)
    motion.BUSY |= set(BUSY_18_)
_poses_19 = poses
def poses():
    _poses_19()
    motion.relax(POSES_19_); PO.update(POSES_19_)
    motion.BUSY |= set(BUSY_19_)
_poses_20 = poses
def poses():
    _poses_20()
    motion.relax(POSES_20_); PO.update(POSES_20_)
    motion.BUSY |= set(BUSY_20_)
_poses_21 = poses
def poses():
    _poses_21()
    motion.relax(POSES_21_); PO.update(POSES_21_)
    motion.BUSY |= set(BUSY_21_)
