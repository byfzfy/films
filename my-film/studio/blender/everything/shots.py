"""I LOST MY 100-DAY STREAK. DID I LOSE EVERYTHING?   Read src/films/everything/PLAN.md and storyboard.json first; places, things, effects and extra fields: top of world.py.
RULES FOR ANIMATORS: times (at), keys, order, CAST, poses and helpers that stand here, LAMPCAM and world.py stay. Inside a scene everything may become better: acting, camera, effects. Seconds inside a scene count from its own start.
He runs to the RIGHT. Shoes are carried in the RIGHT hand, the phone lies in the LEFT hand. First and last picture of a scene are fixed by "in" and "out" of the storyboard."""
import json, math, os
import motion
from storykit import P, PO, sym
from cinema import *
from mathutils import Matrix, Vector
import stick_acts as A, stick_motion as SMO
PI = math.pi; TR = Matrix.Translation; RX = lambda a: Matrix.Rotation(a, 4, "X"); RY = lambda a: Matrix.Rotation(a, 4, "Y"); RZ = lambda a: Matrix.Rotation(a, 4, "Z")
sym, two, P_, Q = A.sym, A.two, A.P, A.Q
# ------------------------------------------------------------------ ground
HILLSLOPE = .36
def HILL(x, y): return HILLSLOPE * x + .03 * math.sin(x * .9) if isinstance(x, (int, float)) else HILLSLOPE * x + .03 * __import__("numpy").sin(x * .9)
def STAIRS(x, y):
    u = min(13.99, max(0., (.2 - x) / .28)); n = int(u); f = min(1., (u - n) / .22); return .17 * (n + f * f * (3 - 2 * f)) if u > 0 else 0.
GROUND = {"hill": HILL, "stairs": STAIRS}
def up(x, y, z=0.): return (x, y, HILL(x, y) + z)          # a point over the hill road, for cameras and effects
FINISH = "round"
CAST = dict(Y=dict(trait="You", name="YOU", col="#ffae1c", face=True), P=dict(trait="You", name="DAY 1", col="#ffe9b8", face=True), S=dict(trait="Shadow", name="DOUBT", col="#2a2148", markc="#1d1733", face=True, size=1.), R=dict(trait="Crowd", name="RUNNER", col="#0f8088", mark="braid", face=True, size=.95),
            F1=dict(trait="Crowd", name="FRIEND", col="#5fb7e0", mark="cap", markc="#22406a", face=True), F2=dict(trait="Crowd", name="FRIEND", col="#e8685a", mark="headband", markc="#fff2d8", face=True), F3=dict(trait="Crowd", name="FRIEND", col="#6ecf86", mark="headphones", markc="#23303c", face=True))
# ------------------------------------------------------------------ time. sec(t): second t of the plan -> second of the film; it moves with the real voice. word("s3", "And"): the moment a word begins
WANT = dict(s1=.4, s2=13, s3=19, s4=30, s5=37, s6=47, s7=56, s8=61, s9=77, s10=87, s11=96, s12=102.8, s13=114.5, s14=123, s15=129, s16=138.5, s17=148, s18=168, s19=181, s20=189.5, s21=195, s22=205, s23=213.5, s24=219.5, s25=225.5, s26=231, s27=243, s28=254, s29=261, s30=271, s31=277, s32=282.5, s33=290, s34=301, s35=308, s36=314.5, s37=328, s38=337, s39=354, s40=366, s41=371.5, s42=378, s43=392, s44=396.5, s45=405, s46=417, s47=429, s48=433.5, s49=447.5, s50=510.5, s51=538, s52=541.6)
WANT.update(s8b=68.0, s18b=172.9, s38b=348.3, s49b=461.6, s49c=467.6, s49d=479.7, s49e=488.7, s49f=500.3, s50b=519.9, s50c=525.1); _EXTRA = set("s8b s18b s38b s49b s49c s49d s49e s49f s50b s50c".split())   # short lines inside the silences (2026-12-24). They move no scene
_D = os.path.join(os.environ["STICK_FILM"], "../../../src/films/everything"); _J = lambda n, d: json.load(open(f"{_D}/{n}", encoding="utf8")) if os.path.exists(f"{_D}/{n}") else d
_V = _J("voice.json", None); _L = []
for _g in _J("script.json", {}).get("segments", []):
    _t, _w = 0., []
    for _q in " ".join(_g["lines"]).split(): _w.append([_q, round(_t, 2)]); _t += .16 + .035 * len(_q) + (.35 if _q[-1] in ".!?" else 0)
    _L.append((_g["id"], _t, _V[_g["id"]]["dur"] if _V else _t, _V[_g["id"]]["words"] if _V else _w))
HEAD, TAIL = WANT["s1"], .3; GAP, SAY, WORDS = {}, {}, {}; _K = [(0., 0.)]; _e = 0.
for _n, (_i, _p, _d, _w) in enumerate(_L):
    _s = HEAD if not _n else max(_e + .30, WANT[_i]); _n and GAP.update({_i: round(_s - _e, 4)}); SAY[_i], WORDS[_i] = _s, _w; _i in _EXTRA or _K.append((WANT[_i], _s)); _e = _s + _d; _x = next((WANT[_q[0]] for _q in _L[_n + 1:] if _q[0] not in _EXTRA), 999); _i not in _EXTRA and WANT[_i] + _p < _x - .1 and _K.append((WANT[_i] + _p, _e))
def sec(t):
    for (a, x), (b, y) in zip(_K, _K[1:]):
        if t <= b: return round(x + (t - a) / max(b - a, 1e-6) * (y - x), 3)
    return round(_K[-1][1] + t - _K[-1][0], 3)
def word(line, w=None, off=0.):
    C = [(q.strip(".,!?'\""), s) for q, s in WORDS[line]]; return round(SAY[line] + (0. if not w else next((s for q, s in C if q == w), None) or next(s for q, s in C if q.startswith(w))) + off, 3)
LENGTH = sec(550); _last = [-9.]
LIGHT = dict(room="roomcold", kitchen="kitchnight", busstop="busrain", road="roadrain", hill="hillrain", stairs="stairsdim", canal="canalfrost", den="denwarm", depot="depotcold", tunnel="tunnelcold", summit="sunrise")
def sh(at, key, set_, cam, act, **k):
    k.setdefault("look", LIGHT[set_]); pads = {q: 1.6 for q in k.get("hold", {}) if q.startswith("pad")}; k = dict(k, size={**pads, **k.get("size", {})}) if pads else k      # a scene without look would be drawn as night
    at = max(at, _last[0] + .5) if at >= _last[0] - 6 else at; _last[0] = at; return dict(at=round(at, 3), key=key, set=set_, cam=cam, act=act, **k)
# ------------------------------------------------------------------ places in the places
BINAT = (-1.30, .28, 180); BESIDE = (1.80, .72, 180); LIE = (2.28, 1.25, -90); NR = (-.62, 1.02, 0)      # him at the bin, sitting on the bed, lying in it (z .44); foot of the number that fills the room
BIG100 = dict(at=(-.25, 1.35, 3.25), size=1.95)                     # the breaking 100 DAY STREAK of the first picture
FALL = (-.95, 0, 0); ONBACK = (-.40, 0, 180)                         # hill: where he falls, and where he lies on his back (head uphill)
LAMPCAM = ((-1.7, -5.3, .60), (-.10, 0, 1.40), 37)                   # THE picture of the lamp. Never change it: it comes back again and again
SEATS = dict(shadow=(-.45, -1.25, 90), him=(.45, -1.25, 90)); DOOR = (2.25, -.25, 0); RUGS = (0, 0, -55); CHAIR = (-.42, .55, 0); SOFA = (0, 1.74, -90)
BR, BL = (-1.70, -.78, 90), (-2.45, -.78, 90); EDGE = (0, .95, 90)   # bench right / left seat, edge of the summit
# ------------------------------------------------------------------ hands
GRIP = TR((.03, 0, -.235)); HELD = TR((.030, -.030, -.212)); PHB = TR((0, 0, .06)) @ RY(.25); PHL = TR((.03, 0, .02)) @ RY(.30); LACE = TR((0, 0, -.03))
SHOES = dict(wpair=[(0, ("Y", "hangR", GRIP))]); INL = dict(sphone=[(0, ("Y", "hangL", PHL))]); INB = dict(sphone=[(0, ("Y", "both", PHB))])
PADS = dict(pad1=[(0, ("F1", "both"))], pad2=[(0, ("F2", "both"))], pad3=[(0, ("F3", "both"))])
NEW, USED, WORN = dict(Y=("new", "new")), dict(Y=("used", "used")), dict(Y=("worn", "worn")); NOBELT = dict(Y=0)
HOT = dict(eyelight=dict(Y=.8), shine=dict(Y=1.1), feet=WORN)        # the comeback: his own light
# ------------------------------------------------------------------ runs and cameras that go along
FREER = dict(Y=(1, 1)); SKYV = 1; HAZE = ("hillhaze", "city")                                        # cameras that look down the hill: sea and sky glow go all the way round (base_world.py, _round_horizon). Raise SKYV after a change there
SKYN = dict(horizon=[(0, (0, 0, 0, 1e-4 * SKYV))]); SKYD = dict(horizonday=[(0, (0, 0, 0, 1e-4 * SKYV))])
def go(dur, x0, v, y=0., nm="run", back=.8, deg=0):
    """keys of somebody who already runs when the scene opens: at second 0 he is at x0 and goes v metres a second to the right"""
    L = v * (dur + back + 1.); return [(-back - .05, nm, x0 - v * back, y, deg), (-back, nm, x0 - v * back + L, y, deg, L / v)]
def ride(who, pos, at, lens, why, to=None, hand=.3, move="travel"):
    """camera that is tied to somebody or to the bus: pos and at count from the ground under them. to=(pos, at): drifts there during the scene"""
    a, b = (Vector(pos), Vector(at)), (Vector(to[0]), Vector(to[1])) if to else (Vector(pos), Vector(at))
    def f(c, t): x, y, z, k = c["where"](who, t); o = Vector((x, y, z)); e = ss(t / c["dur"]); return o + a[0].lerp(b[0], e), o + a[1].lerp(b[1], e), lens, 0.
    return dict(move=move, why=why, fn=f, hand=hand)
def rain(n=240, who=None, **k): return dict(k="storm", n=n, box=(8, 4.5, 6.5), **({"who": who} if who else {}), **k)
def hillrain(n=260, **k): return dict(k="storm", n=n, box=(8, 4.5, 7), slope=HILLSLOPE, **k)
def breath(who="Y", every=.9, size=.5, **k): return dict(k="breath", who=who, t=0, every=every, size=size, **k)
MOTES = dict(k="motes", n=45); GREYM = dict(k="motes", n=30, col="#c8d4ff")
F_ = dict(F1=[(-1, "b2_playl", -.95, 1.74, -90)], F2=[(-1, "b2_playr", -1.62, 1.72, -80)], F3=[(-1, "b2_playl", .95, 1.74, -90)]); FZ = dict(F2=.20)      # the friends: F1 and F3 on the sofa, F2 on its left arm, the middle seat is free
def play(n, o=0.): return [(-1 + o + .55 * i, ("b2_playl", "b2_playr")[i % 2], *n, .40) for i in range(16)]
FP = dict(F1=play((-.95, 1.74, -90)), F2=play((-1.62, 1.72, -80), .2), F3=play((.95, 1.74, -90), .1))
# ------------------------------------------------------------------ poses of the whole film
A.LOW.update({"sleeping", "b1_dive", "b1_smash", "b1_down", "b1_pull", "b1_spent", "b4_sleep", "b4_sleepup", "b4_sleepoff", "e_back", "e_backend", "e_finger", "e_tapeoffer", "e_windtape", "e_thumb", "e_tieknee", "e_floor", "e_kneelup", "e_laugh", "e_side", "e_sider", "e_pillow", "e_phonebed"})
SMO.BUSY.update({"b4_slump", "e_runphone", "e_runtoast", "e_handup", "e_arm", "e_phonewalk", "b5_over", "e_cup"})      # these keep their hands while walking and running; every other pose swings its arms
_F = two((-.03, .10, 0), (.07, -.10, 0)); _OV = dict(hip=(-.03, 0, .845), lean=.17, curl=1.1, nod=.44, yaw=.10, brow=.9, wide=.8, feet=_F); _EL = [(-.7, .7, -.3), (-.1, .3, -1.)]
_BED = dict(hip=(0, 0, .604), feet=sym(.28, .11, 0)); _SEAT = dict(hip=(0, 0, .604), feet=A.SEAT); _LIE = dict(hip=(0, 0, .14), lean=-1.48, curl=.1, feet=sym(.80, .09, .02), el=[(0, 1, .1), (.6, .8, -.3)], wide=.3, brow=.3)
_KNE = dict(hip=(-.05, 0, .50), feet=two((.27, .11, 0), (-.42, -.11, .02)), toe=(0, .9)); _BK = dict(hip=(0, 0, .13), lean=-1.50, feet=two((.62, .15, .02), (.80, -.12, .02))); _HO = dict(brow=1.3, wide=1.2); _SA = dict(brow=1.4, wide=.9); _FT = dict(feet=[(-.20, .11, .03), (-.20, -.11, .03)], toe=(1.4, 1.4)); _GR = (1.60, -.27, .05)
POSES = dict(
    # ---- at the bin
    b5_over=P_(**{**_OV, "hands": two((-.04, .20, .80), (.55, -.05, 1.12))}), b5_sag=P_(**{**_OV, "nod": .54, "lean": .20, "hands": two((-.03, .20, .79), (.55, -.05, 1.075))}),
    b5_loose=P_(hip=(0, 0, .885), lean=.08, curl=.8, nod=.50, hands=two((-.03, .20, .80), (.52, -.10, 1.10)), feet=_F, el=_EL), b5_tight=P_(hip=(0, 0, .885), lean=.02, curl=.3, nod=.42, hands=two((-.03, .20, .80), (.46, -.10, 1.16)), feet=_F, el=_EL),
    b5_low=P_(hip=(-.03, 0, .845), lean=.20, curl=1.25, nod=.60, brow=1., wide=.35, hands=two((.08, .18, .78), (.13, -.25, .80)), feet=A.APART), b5_fill=P_(hip=(.01, 0, .895), lean=-.11, curl=-1.0, nod=-.12, brow=.1, wide=1.2, hands=two((-.02, .27, .84), (.06, -.295, .845)), feet=A.APART), b5_calm=P_(hip=(0, 0, .890), lean=-.05, curl=-.7, nod=.02, brow=-.12, wide=1.05, hands=two((.0, .25, .82), (.08, -.28, .83)), feet=A.APART),
    e_flinch=P_(**{**_OV, "hip": (-.05, 0, .80), "lean": .26, "nod": .70, "brow": 1.3, "hands": two((.10, .18, .92), (.53, -.05, 1.08))}), e_hug=P_(hip=(0, 0, .89), lean=.06, curl=.7, nod=.40, brow=.8, hands=two((.27, .07, 1.12), (.27, -.07, 1.16)), feet=_F), b4_slump=P_(hip=(-.03, 0, .845), lean=.26, curl=1.3, nod=.34, brow=1., hands=two((.04, .19, .76), (.38, -.20, .86))), e_pick=P_(hip=(-.18, 0, .60), lean=1.0, curl=.6, nod=.10, hands=two((.16, .20, .52), (.42, -.10, .26)), feet=A.APART, brow=1.),
    # ---- shoes and laces on the edge of the bed
    b5_tie=Q("sit", hip=(0, 0, .605), lean=.88, curl=.8, nod=.10, yaw=.25, hands=two((.52, .15, .26), (.52, .05, .26))), b5_dip=Q("sit", hip=(0, 0, .605), lean=.95, curl=.9, nod=.14, yaw=.25, hands=two((.52, .13, .23), (.52, .07, .23))), b5_pull=Q("sit", hip=(0, 0, .605), lean=.66, curl=.3, nod=.10, yaw=.30, hands=two((.62, .30, .46), (.62, -.10, .46))), b5_up=Q("sit", hip=(0, 0, .605), lean=.62, curl=.1, nod=-.34, yaw=.34, hands=two((.61, .29, .45), (.61, -.09, .45))),
    # ---- bed
    sleeping=P_(hip=(0, 0, .14), lean=-1.48, curl=.1, yaw=.35, feet=sym(.80, .09, .02), hands=sym(.02, .17, .12), el=[(0, 1, .1)] * 2), b4_sleep=P_(**_LIE, yaw=-.95, nod=.25, hands=two((.02, .17, .12), (-.46, -.64, .12))), b4_sleepup=P_(**_LIE, yaw=-1.05, nod=.30, hands=two((.02, .17, .12), (-.40, -.54, .46))), b4_sleepoff=P_(**_LIE, yaw=.55, nod=.10, hands=two((.02, .17, .12), (-.46, -.65, .09))),
    e_awake=P_(**{**_LIE, "wide": 1.3, "brow": .9}, yaw=.05, nod=.30, hands=sym(-.02, .19, .14)), e_side=P_(**{**_LIE, "wide": 1.1}, yaw=.95, nod=.10, side=.10, hands=two((-.24, .20, .18), (-.30, .02, .20))), e_sider=P_(**{**_LIE, "wide": 1.1}, yaw=-.95, nod=.10, side=-.10, hands=two((-.30, -.02, .20), (-.24, -.20, .18))), e_pillow=P_(**{**_LIE, "wide": .5}, yaw=.85, nod=.35, hands=two((-.62, .14, .42), (-.60, -.10, .44))), e_phonebed=P_(**{**_LIE, "wide": 1.2}, yaw=.05, nod=.42, hands=two((-.42, .04, .62), (-.02, -.19, .14))), e_headup=P_(**{**_LIE, "lean": -1.12, "wide": 1.4, "brow": 1.2}, yaw=-.60, nod=.40, hands=sym(-.18, .24, .10)),
    e_bedsit=P_(**_BED, lean=.12, curl=.6, nod=.12, hands=two((.24, .15, .72), (.24, -.15, .72))), e_beddrop=P_(hip=(.10, 0, .80), lean=.30, curl=.4, nod=.15, hands=sym(.24, .20, .80)),
    b2_hover=P_(**_BED, lean=.22, curl=.5, tw=-.35, yaw=-.10, nod=.16, brow=.5, wide=.7, hands=two((.24, .15, .72), (.42, -.52, .99))), b2_press=P_(**_BED, lean=.30, curl=.5, tw=-.38, yaw=-.12, nod=.22, brow=.2, wide=.8, hands=two((.24, .15, .72), (.47, -.58, .87))),
    b4_phone=P_(**_SEAT, lean=.14, curl=.7, nod=.28, brow=.2, hands=sym(.46, .045, .91)), b4_phonehit=P_(**_SEAT, lean=.10, curl=.5, nod=.22, brow=1., wide=1.3, hands=sym(.47, .045, .89)), b4_phonesink=P_(**_SEAT, lean=.27, curl=1.2, nod=.44, brow=1., hands=sym(.45, .045, .80)), e_phoneL=P_(**_SEAT, lean=.14, curl=.7, nod=.26, hands=two((.44, .10, .92), (.28, -.13, .72))), e_followone=P_(**_SEAT, lean=.06, curl=.3, nod=-.02, yaw=-.65, brow=.5, hands=two((.36, .13, .78), (.28, -.13, .72))),
    # ---- the shadow
    b1_smug=P_(lean=.17, curl=.2, nod=.02, tilt=.20, side=-.05, hands=two((.10, .22, .81), (.12, -.22, .81))), b4_loom=P_(hip=(-.02, 0, .86), lean=.24, curl=.9, nod=.30, hands=sym(.12, .26, .90), feet=A.APART), b4_bend0=P_(hip=(-.18, 0, .74), lean=.66, curl=.5, nod=-.05, hands=two((.34, .30, .66), (.22, -.24, .60)), feet=A.STEP), b4_ear=P_(hip=(-.10, 0, .66), lean=.92, curl=.6, nod=-.12, hands=two((.38, .32, .56), (.30, -.24, .52)), feet=A.STEP), b4_ear2=P_(hip=(-.06, 0, .60), lean=1.04, curl=.7, nod=-.16, hands=two((.38, .32, .50), (.30, -.24, .48)), feet=A.STEP), b5_uneasy=P_(hip=(-.05, 0, .86), lean=-.14, curl=.7, nod=.02, hands=two((.20, .20, 1.00), (.16, -.20, .94)), feet=A.APART),
    e_ceiling=P_(hip=(-.04, 0, .89), lean=.30, curl=1.5, nod=.75, hands=sym(.10, .27, .84), feet=A.APART), e_pat0=Q("sit", yaw=-.55, hands=two((.28, .14, .70), (.10, -.52, .74))), e_pat1=Q("sit", yaw=-.55, nod=.08, hands=two((.28, .14, .70), (.10, -.54, .60))), e_heels=Q("sit", hip=(0, 0, .604), feet=two((.46, .12, .17), (.52, -.06, .19)), toe=(-.5, -.5), lean=-.10, hands=sym(-.12, .26, .66), nod=.05), e_blanketarm=P_(lean=-.02, hands=two((.10, .20, .84), (.40, -.12, 1.10)), tilt=.10, feet=A.APART), e_holdquilt=P_(**{**_LIE, "wide": 1.2}, yaw=.8, nod=.25, hands=two((-.18, .52, .44), (-.02, -.18, .14))),
    e_umbrella=P_(hip=(-.04, 0, .87), lean=.24, curl=.5, nod=.35, hands=two((.10, .22, .84), (.56, .02, 1.22)), feet=A.STEP), e_rub0=P_(lean=.10, curl=.3, nod=.05, hands=two((.10, .24, .86), (.42, -.22, 1.34)), feet=A.APART), e_rub1=P_(lean=.12, curl=.3, nod=.05, side=.05, hands=two((.10, .24, .86), (.42, .14, 1.28)), feet=A.APART), e_turnit=P_(lean=.18, curl=.4, nod=.10, hands=sym(.46, .24, 1.15), feet=A.STEP), e_giveph=P_(hip=(.02, 0, .86), lean=.34, curl=.6, nod=.10, hands=sym(.52, .05, 1.02), feet=A.STEP), e_fold=P_(lean=.02, curl=.6, nod=.20, hands=sym(.18, .03, .86)), e_wallrest=P_(hip=(-.14, 0, .84), lean=.42, curl=1.0, nod=.15, hands=two((.12, .16, .62), (-.02, -.16, .98)), feet=A.APART), e_kneesit=P_(hip=(-.05, 0, .15), feet=two((.40, .12, 0), (.34, -.13, 0)), hands=two((.30, .10, .44), (.30, -.08, .44)), lean=.16, curl=.9, nod=-.10),
    # ---- den
    gamepad=Q("sit", lean=.16, curl=.5, nod=.02, hands=sym(.34, .07, .80)), b2_playl=P_(**_SEAT, lean=.18, curl=.6, side=.09, tilt=.10, nod=.06, hands=two((.36, .12, .86), (.34, -.02, .78))), b2_playr=P_(**_SEAT, lean=.10, curl=.4, side=-.09, tilt=-.10, nod=.0, hands=two((.34, .02, .78), (.36, -.12, .86))), e_wavesit=P_(**_SEAT, lean=.02, nod=-.08, hands=two((.28, .13, .72), (.22, -.34, 1.52))), e_wavesit2=P_(**_SEAT, lean=.02, nod=-.08, tilt=.06, hands=two((.28, .13, .72), (.22, -.50, 1.46))), e_offerpad=P_(hip=(.05, 0, .84), lean=.34, curl=.6, nod=.02, hands=two((.02, .24, .84), (.54, -.10, 1.00)), feet=A.STEP), e_take=P_(lean=.08, curl=.3, nod=.25, hands=two((.05, .20, .80), (.44, -.14, 1.00))),
    e_laugh=P_(hip=(-.05, 0, .15), feet=two((.52, .18, .10), (.44, -.14, 0)), hands=sym(.16, .10, .42), lean=-.30, curl=.5, nod=-.45), e_toppled=Q("sit", hip=(.22, .03, .46), lean=-.42, nod=-.40, hands=two((.10, .34, 1.02), (.12, -.30, .92)), feet=two((.52, .16, .10), (.46, -.14, .02))), e_cup=P_(lean=.0, nod=-.02, hands=two((.05, .19, .79), (.44, -.10, 1.38)), feet=A.APART), e_glass=P_(lean=.10, nod=-.02, hands=two((.05, .20, .80), (.44, -.12, 1.42)), feet=A.APART), e_glass2=P_(lean=.06, nod=-.02, hands=two((.05, .20, .80), (.34, -.14, 1.48)), feet=A.APART),
    # ---- kitchen
    e_hangup=P_(lean=.10, nod=-.05, hands=two((.05, .20, .80), (.50, -.14, 1.32)), feet=A.STEP), e_eat=Q("sit", lean=.22, curl=.6, nod=.32, hands=two((.40, .16, .82), (.42, -.12, .84))), e_reach=Q("sit", lean=.52, curl=.4, nod=.10, hands=two((.42, .24, .84), (.66, -.06, .88))), e_headdown=Q("sit", lean=.16, curl=.8, nod=.46, hands=two((.40, .08, .96), (.40, -.18, .82))),
    # ---- roads and hill
    e_backrail=P_(hip=(-.03, 0, .87), lean=.16, curl=.4, nod=.25, hands=two((.24, -.06, 1.00), (.30, -.30, 1.08)), feet=two((.02, .10, 0), (.0, -.10, 0)), brow=1.1), e_backrail2=P_(hip=(-.06, 0, .80), lean=.22, curl=.5, nod=.32, side=.05, hands=two((.24, -.06, 1.00), (.30, -.30, 1.08)), feet=two((.05, .10, 0), (-.06, -.10, 0)), brow=1.3), e_scarfup=P_(lean=-.02, nod=.12, hands=two((.16, .08, 1.36), (.16, -.08, 1.36))), e_arm=P_(lean=.14, nod=-.10, hands=two((.10, .22, .90), (.26, -.30, 1.84))),
    e_tieknee=P_(**_KNE, lean=.66, curl=.8, nod=.10, hands=two((.32, .16, .24), (.34, .05, .24))), e_kneellook=P_(**_KNE, lean=.30, curl=.8, nod=.30, yaw=.10, brow=1., hands=two((.26, .20, .56), (.20, -.16, .50))), e_kneelup=P_(**_KNE, lean=.06, curl=.1, nod=-.45, yaw=1.05, wide=1.3, brow=.7, hands=two((.26, .20, .58), (.20, -.16, .52))), e_taketape=P_(**_KNE, lean=.04, nod=-.32, yaw=.80, brow=.6, hands=two((.24, .22, .60), (.12, .34, 1.02))), e_windtape=P_(**_KNE, lean=.70, curl=.8, nod=.12, hands=two((.40, .24, .16), (.40, -.02, .22))), e_windtape2=P_(**_KNE, lean=.70, curl=.8, nod=.12, hands=two((.44, .22, .24), (.42, .02, .06))), e_thumb=P_(**_KNE, lean=.72, curl=.8, nod=.10, hands=two((.34, .24, .16), (.42, .10, .18))),
    e_givetape=P_(hip=(-.04, 0, .84), lean=.36, curl=.4, nod=.20, hands=two((.05, .20, .80), (.54, -.04, .94)), feet=A.STEP), e_polelean=P_(lean=.16, curl=.5, nod=-.20, hands=two((.10, .54, 1.22), (.12, -.20, .78)), feet=A.APART), e_hipslook=P_(lean=-.04, yaw=.9, nod=-.06, hands=sym(.02, .16, .98), el=[(-.35, 1., 0)] * 2, feet=A.APART), e_hipslook2=P_(lean=-.02, yaw=-.7, nod=.04, hands=sym(.02, .16, .98), el=[(-.35, 1., 0)] * 2, feet=A.APART), e_phonewalk=P_(lean=.06, curl=.6, nod=.44, hands=two((.36, .08, 1.18), (.10, -.20, .84))), e_runphone=P_(lean=.14, curl=.2, nod=.02, hands=two((.30, .14, 1.06), (-.06, -.22, .98))), e_runtoast=P_(lean=.06, curl=-.1, nod=-.04, hands=two((-.06, .22, .98), (.30, -.10, 1.30))),
    # e_runphone: phone in the left hand in front of him, right arm free
    e_railstretch=P_(hip=(-.06, 0, .89), lean=.10, nod=.05, hands=sym(.26, .16, 1.10), feet=two((.60, .10, .93), (-.10, -.10, 0)), toe=(-.5, 0)), e_railstretch2=P_(hip=(-.10, 0, .87), lean=.62, curl=.5, nod=.05, hands=sym(.52, .12, 1.02), feet=two((.60, .10, .93), (-.12, -.10, 0)), toe=(-.5, 0)),
    b1_worn=P_(hip=(-.07, .02, .83), lean=.46, curl=.9, side=.05, nod=.02, hands=sym(.16, .20, .76), **_HO), b1_stagger=P_(hip=(-.10, .03, .79), lean=.62, curl=1.0, nod=.14, side=.10, tilt=.12, hands=two((.22, .26, .56), (.14, -.30, .62)), **_SA), b1_catch=P_(hip=(.10, 0, .86), lean=.80, nod=-.25, hands=two((.50, .30, 1.10), (.46, -.32, 1.34)), feet=two((-.10, .10, .10), (-.40, -.10, .22)), toe=(.5, 1.0), **_HO), b1_dive=P_(hip=(.42, 0, .46), lean=1.32, nod=-.35, hands=two((1.00, .26, .22), (1.34, -.28, .36)), feet=two((-.24, .10, .26), (-.30, -.10, .42)), toe=(1.2, 1.3), **_HO),
    b1_smash=Q(A.DOWN, hip=(.56, 0, .15), curl=-.3, nod=-.10, yaw=-.60, feet=two((-.20, .10, .14), (-.22, -.10, .22)), hands=two((1.06, .30, .04), _GR), **_SA), b1_down=Q(A.DOWN, nod=-.35, yaw=-1.15, curl=-.2, hands=two((1.06, .30, .04), _GR), **_SA), b1_spent=Q(A.DOWN, hip=(.62, 0, .155), nod=-.10, yaw=-1.20, curl=.2, hands=two((1.06, .32, .04), _GR), **_SA),
    e_back=P_(**_BK, hands=two((-.10, .34, .06), (-.16, -.32, .06)), yaw=.20, nod=.10, curl=-.4), e_backend=P_(**_BK, hands=two((-.10, .34, .06), (-.16, -.32, .06)), yaw=.20, nod=.10, curl=.5), e_finger=P_(**_BK, hands=two((-.10, .34, .06), (-.34, -.20, .76)), yaw=.05, nod=.28, curl=.2, brow=.4, wide=1.2),
    b8_drive=P_(lean=.17, curl=.35, nod=-.08), b8_proud=P_(lean=.04, curl=-.35, nod=-.05), b3_ease=P_(hip=(-.13, 0, .80), lean=.58, curl=.5, nod=.02, hands=sym(.36, .10, .52), feet=[(.46, .10, 0), (-.16, -.11, 0)], toe=(-.35, 0)), b3_there=P_(hip=(-.02, 0, .885), lean=.17, curl=.9, nod=.24, hands=two((.12, .20, .78), (.10, -.20, .78)), feet=A.APART), b3_full=P_(lean=-.10, curl=-.75, nod=-.24, hands=sym(.0, .29, .84), feet=A.APART),
    e_handup=P_(lean=.06, nod=-.05, hands=two((.10, .40, 1.72), (.05, -.20, .85))), e_pocket=P_(lean=.02, nod=.02, hands=two((.12, .10, 1.02), (.06, -.20, .80)), feet=A.APART), e_breathin=P_(hip=(0, 0, .93), lean=-.08, curl=-.6, nod=-.16, hands=sym(.02, .24, .82)), e_breathout=P_(hip=(-.01, 0, .905), lean=.03, curl=.2, nod=.06, hands=sym(.06, .20, .79)),
    # ---- summit
    e_phonetop=P_(lean=.02, curl=.7, nod=.42, hands=two((.42, .06, 1.20), (.06, -.20, .80)), feet=A.APART), e_photo=P_(lean=.04, curl=.4, nod=.20, hands=two((.40, .06, 1.34), (.40, -.06, 1.32)), feet=A.APART), e_lookup=P_(lean=-.02, curl=.1, nod=-.10, brow=1., hands=two((.26, .12, .94), (.04, -.20, .80)), feet=A.APART), e_turnlook=P_(lean=-.02, yaw=1.15, tw=.30, nod=.05, brow=1.2, hands=two((.22, .14, .90), (.04, -.20, .80)), feet=A.APART), e_bench=Q("sit", lean=-.06, nod=-.05, hands=sym(.26, .13, .70)), e_benchlook=Q("sit", lean=.0, yaw=-.95, nod=.0, hands=sym(.26, .13, .70)), e_slide=Q("sit", lean=.14, hands=sym(.02, .30, .60)), e_benchtie=Q("sit", lean=.90, curl=.8, nod=.10, hands=two((.48, .16, .24), (.48, .06, .24))), e_benchphone=Q("sit", lean=.05, curl=.5, nod=.30, yaw=.30, hands=two((.38, .30, 1.00), (.26, -.13, .70))), e_benchpocket=Q("sit", lean=.0, nod=-.12, hands=two((.12, .10, .68), (.26, -.13, .70))))
def poses(): PO.update(POSES)
# ---- b1
POSES_0_ = dict(
    # the number bursts: knees give, the free arm goes over the head, the shoes stay in the right hand over the bin
    b1_shield=P_(**{**_OV, "hip": (-.07, 0, .775), "lean": .30, "nod": .62, "brow": 1.3, "wide": 1.2, "hands": two((.15, .19, 1.72), (.51, -.05, 1.07))}),
    b1_peek=P_(**{**_OV, "hip": (-.05, 0, .80), "lean": .24, "nod": .40, "yaw": -.25, "brow": 1.2, "wide": 1.1, "hands": two((.17, .22, 1.52), (.53, -.05, 1.075))}),
    # he turns his head up to the last gold behind him
    b1_glance=P_(**{**_OV, "hip": (-.02, 0, .865), "lean": .06, "curl": .4, "nod": -.34, "yaw": -.95, "brow": 1.1, "wide": 1.2, "hands": two((-.02, .21, .80), (.54, -.05, 1.10))}),
    # the red 0 lands: head between the shoulders, fist at the chest
    b1_crush=P_(**{**_OV, "hip": (-.08, 0, .745), "lean": .34, "curl": 1.4, "nod": .72, "yaw": 0., "brow": 1.4, "wide": .7, "hands": two((.17, .15, 1.08), (.50, -.05, 1.02))}),
    b1_small=P_(**{**_OV, "hip": (-.06, 0, .79), "lean": .28, "curl": 1.3, "nod": .60, "brow": 1.2, "hands": two((.03, .19, .78), (.53, -.05, 1.045))}),
    # the shadow bends over him
    b1_over=P_(hip=(-.05, 0, .85), lean=.38, curl=1.1, nod=.36, hands=sym(.20, .27, .84), feet=A.APART))
b1_BIG = dict(at=(-.50, 1.35, 4.66), size=2.40)
b1_RED = dict(at=(-.60, 1.35, 4.32), size=2.12)
b1_SH = (1.85, -.25, 180)
b1_PHONE = (-.02, 2.46, 1.005, 72)
b1_PIECE = (.55, .35, 0, 40)
b1_LIE = (TR((.55, .35, 0)) @ RZ(math.radians(40))).inverted() @ TR((.90, .02, .115)) @ RY(1.45)
b1_w = lambda w: round(word("s1", w) - word("s1", "This") + .1, 2)
b1_RAIN = dict(k="storm", n=130, at=(.35, 4.6, 0), box=(2.4, 1.2, 5), slant=.10)
b1_SLAM = .95
# ---- b33
def b33_pan(who, pos, off, lens, why, to=None, hand=.25):
    """the camera stands at pos and turns with somebody who comes closer; off counts from the ground under him, to=(off, lens) at the end"""
    p, a, b = Vector(pos), Vector(off), Vector(to[0]) if to else Vector(off); l1 = to[1] if to else lens
    def f(c, t): x, y, z, k = c["where"](who, t); e = ss(t / c["dur"]); return p, Vector((x, y, z)) + a.lerp(b, e), mix(lens, l1, e), 0.
    return dict(move="track", why=why, fn=f, hand=hand)
b33_SOFT = ("summitblue", "sunrise", -640., 360.)
b33_EL = [(-.15, .35, -1.), (-.25, .55, -.8)]
b33_KNEE = (.27, -.13, .70)
POSES_1_ = dict(
    b33_turn=P_(lean=-.02, curl=-.1, nod=.02, tw=.18, hands=two((.10, .24, .84), (.08, -.22, .82)), feet=A.APART),
    b33_touched=P_(hip=(-.01, 0, .915), lean=.05, curl=.2, nod=.16, tilt=.10, hands=two((.08, .19, .80), (.10, -.19, .82)), feet=A.APART),
    b33_lower=Q("sit", hip=(.12, 0, .74), lean=.66, curl=.2, nod=-.12, hands=two((.40, .17, .74), (.02, -.31, .66))),
    b33_sat=Q("sit", hip=(0, 0, .545), lean=.24, curl=.6, nod=.12, hands=two((.34, .14, .70), (.30, -.15, .70))),
    b33_sigh=Q("sit", hip=(0, 0, .565), lean=-.10, curl=-.45, nod=-.14, hands=sym(.24, .14, .70)),
    b33_shift=Q("sit", hip=(0, .06, .60), lean=.26, side=.12, nod=.06, yaw=-.40, hands=two((.02, .34, .58), (.04, -.26, .60))),
    b33_feel=Q("sit", lean=-.03, curl=-.1, nod=-.06, hands=two((.20, .19, .72), b33_KNEE)),
    b33_dip=Q("sit", lean=-.02, curl=.3, nod=.46, yaw=.32, brow=.6,hands=two((.17, .20, .70), b33_KNEE)),
    b33_draw=Q("sit", lean=.02, curl=.3, nod=.40, yaw=.34, brow=.7,hands=two((.30, .26, .88), b33_KNEE), el=b33_EL),
    b33_see=Q("sit", lean=.05, curl=.3, nod=.26, yaw=.46, brow=.8, wide=1.1,hands=two((.43, .28, 1.05), b33_KNEE), el=b33_EL),
    b33_sun=Q("sit", lean=-.08, curl=-.5, nod=-.22, yaw=.05, hands=sym(.25, .13, .70)),
    b33_glance=Q("sit", hip=(0, 0, .566), lean=-.07, curl=-.4, nod=-.10, yaw=1.30, tw=.35, brow=.6, hands=sym(.25, .13, .70)))
def b33_pk(x=0., y=0.): return ("Y", "back", TR((.09 + x, .06 + y, -.36)))
def b33_hand(turn): return ("Y", "hangL", TR((0, 0, .085)) @ RZ(turn) @ RY(.25))
def b33_half(x=0., z=0.): return ("Y", "hangL", TR((.02 + x, .01, .02 + z)) @ RZ(-1.05) @ RY(.25))
b33_HUM = [(round(.05 + .045 * i, 3), b33_half(.007 * (-1) ** i, .005 * (-1) ** (i // 2)), .04) for i in range(1, 11)]
# ---- b9
def b9_beside(who, v, keys, stop, why, hand=.35):
    """runs along with somebody of even speed v, then lets them go. keys=[(second, position, target, lens)] count from the ground under them; stop=(second, how long): the camera runs out and stands"""
    def f(c, t):
        a, d = stop; x, y, z, k = c["where"](who, min(t, a)); u = clamp((t - a) / d); x += v * d * (u - u * u / 2) if t > a else 0.
        i = max(j for j, q in enumerate(keys) if q[0] <= t or j == 0); p = keys[i]; q = keys[min(i + 1, len(keys) - 1)]; e = ss((t - p[0]) / max(q[0] - p[0], 1e-3)); o = Vector((x, y, z))
        return o + Vector(p[1]).lerp(Vector(q[1]), e), o + Vector(p[2]).lerp(Vector(q[2]), e), mix(p[3], q[3], e), 0.
    return dict(move="track", why=why, fn=f, hand=hand)
b9_FAR = (-20., -8.)
def b9_dk(x, y, deg, roll=0., nose=0.): return ("duck2", TR((x - b9_FAR[0], y - b9_FAR[1], .008 + .05 * abs(roll))) @ RZ(math.radians(deg)) @ RX(roll) @ RY(nose))
b9_ICE = [dict(k="snow", n=45, box=(6, 1.8, 5)), dict(k="motes", n=70, col="#ffffff")]
POSES_2_ = dict(
    # pass: he changes how he runs without stopping. A run shows the pose of the key BEFORE it, and the feet of a key stand exactly where the last two steps before it land (step .875, 1.167, .794 m), otherwise they slide
    # b9_over: a neck that is allowed to look far over the right shoulder; until he does, eyes= holds the head straight with a far point on the left
    b9_over=Q("hunch", lean=.24, yaw=-3.2),
    b9_try=P_(hip=(0, 0, .885), lean=.26, curl=.1, nod=-.26, feet=two((0, .055, 0), (-.875, -.055, 0))), b9_run1=P_(hip=(-.04, 0, .85), lean=.38, curl=1.2, nod=.26, feet=two((0, .055, 0), (-1.1667, -.055, 0))), b9_drop=P_(hip=(-.10, 0, .84), lean=.55, curl=1., nod=.20, hands=sym(.16, .18, .64), feet=two((0, .055, 0), (-.79375, -.055, 0))),
    b9_spent=P_(hip=(-.20, 0, .76), lean=.98, curl=.7, nod=-.30, hands=sym(.13, .17, .52), feet=A.APART), b9_spent2=P_(hip=(-.18, 0, .785), lean=.84, curl=.3, nod=-.34, hands=sym(.13, .17, .54), feet=A.APART),
    # duck: hip .49 and not .50, because motion.relax() would lay the hands of everybody who sits (.50 to .60) on the knees
    b9_lace0=P_(**{**_KNE, "hip": (-.05, 0, .49)}, lean=.68, curl=.8, nod=.12, hands=two((.35, .17, .23), (.35, .05, .23))),
    b9_lace1=P_(**{**_KNE, "hip": (-.05, 0, .49)}, lean=.58, curl=.7, nod=.10, hands=two((.36, .29, .34), (.36, -.07, .34))),
    b9_caught=P_(**{**_KNE, "hip": (-.05, 0, .49)}, lean=.48, curl=.5, nod=-.05, hands=two((.34, .18, .30), (.34, .04, .30))))
# ---- b32
def b32_steps(dur, x0, v, y=0., back=.8, slow=None):
    """[(second of the picture, x, y), ...] of every landing of a run made with go(dur, x0, v, y)"""
    T = dur + back + 1.; D = v * T; st = max(.78, min(1.34, v * .31 * 1.08)); N = max(1, round(D / st)); L = D / N; w = D / (T - .32); O = []
    for j in range(1, N):
        t = (j * L - .24 * L) / w + .15 - back
        if slow and t > slow[0]: t = slow[0] + (t - slow[0]) / slow[2]
        if -.05 < t < dur: O.append((round(t, 3), round(x0 - v * back + j * L, 3), round(y + .055 * (1 if j % 2 == 0 else -1), 3)))
    return O
def b32_water(S, size=.5, n=36, hillside=True, **k):
    return [dict(k="spray", t=max(0., t), at=up(x, y) if hillside else (x, y, 0.), size=size, n=n, lean=(-.22, -.05), col="#cfe0ff", sheet="#a9c4f0", dur=.5, seed=i * 13, **k) for i, (t, x, y) in enumerate(S)]
def b32_ride(who, a, b, why, hand=.3, wait=0.):
    """camera tied to somebody; a, b = (position, target, lens) counted from the ground under them; drifts from a to b, begins after `wait` of the scene"""
    def f(c, t): x, y, z, k = c["where"](who, t); o = Vector((x, y, z)); e = ss((t / c["dur"] - wait) / (1 - wait)); return o + Vector(a[0]).lerp(Vector(b[0]), e), o + Vector(a[1]).lerp(Vector(b[1]), e), mix(a[2], b[2], e), 0.
    return dict(move="travel", why=why, fn=f, hand=hand)
b32_BEAT = 3 * .31 * 1.08
def b32_lungs(dur, x0, v):
    """a run while the chest goes on breathing: out for three steps from second 0, in for the next three"""
    a, b = go(dur, x0, v, 0, "b8_proud"); r = 3.4 / (2 * b32_BEAT); return [(a[0], f"breathe@{r:.4f}+{1.7 + a[0] * r:.4f}", *a[2:]), b]
b32_LAMP = (-.79, .98, 2.25)
b32_HEAD = (-.15, -.35, .10)
b32_SLOW = (.60, 4.6, .18)
b32_lie = dict(hip=(0, 0, .13), lean=-1.50, feet=two((.62, .15, .02), (.80, -.12, .02)))
b32_sit = dict(hip=(0, 0, .15), feet=two((.60, .16, .02), (.52, -.13, .02)))
POSES_3_ = dict(
    # the past self: heavy breath, the arm tries, sinks, and then gets up to the lamp
    b32_heave=A.P(**{**b32_lie, "hip": (0, 0, .145)}, hands=two((-.10, .34, .06), (-.16, -.32, .06)), yaw=.30, nod=.14, curl=-.9, brow=.8, wide=.6),
    b32_sink=A.P(**b32_lie, hands=two((-.10, .34, .06), (-.16, -.32, .06)), yaw=.30, nod=.10, curl=.5, brow=.9, wide=.5),
    b32_try=A.P(**b32_lie, hands=two((-.10, .34, .06), (.02, -.34, .36)), yaw=.05, nod=.34, curl=-.3, brow=.9, wide=1.1),
    b32_drop=A.P(**b32_lie, hands=two((-.10, .34, .06), (-.02, -.36, .20)), yaw=.05, nod=.30, curl=.4, brow=1.1, wide=1.1),
    b32_reach=A.P(**b32_lie, hands=two((-.10, .34, .06), (-.30, -.18, .80)), yaw=.0, nod=.36, curl=-.5, brow=.5, wide=1.3),
    b32_down=A.P(lean=.06, curl=-.15, nod=.72, yaw=-.95, brow=.3, wide=1.1),          # he runs upright and looks down at the one on the road
    # it hears him, looks along its own body, then up at him
    b32_hear=A.P(**b32_lie, hands=two((-.10, .34, .06), (-.26, -.18, .74)), yaw=.30, nod=.85, curl=.7, brow=1., wide=1.35),
    b32_see=A.P(**b32_lie, hands=two((-.10, .34, .06), (-.02, -.38, .22)), yaw=.16, nod=.52, lx=-.6, curl=.3, brow=1.2, wide=1.35),
    # the wind of him pulls it up: it sits and looks after him, up the hill
    b32_gust=A.P(**{**b32_lie, "lean": -1.15}, hands=two((-.24, .36, .06), (.10, -.24, .72)), yaw=.10, nod=.20, curl=.9, brow=1.2, wide=1.35),
    b32_after=A.P(**b32_sit, lean=-.22, tw=.45, curl=.2, yaw=1.15, nod=-.16, lx=.9, lz=.4, hands=two((.10, .42, .52), (-.34, -.26, .05)), brow=1.2, wide=1.3),
    b32_after2=A.P(**b32_sit, lean=-.14, tw=.50, curl=-.2, yaw=1.20, nod=-.26, lx=.9, lz=.6, hands=two((.12, .52, .74), (-.34, -.26, .05)), brow=.6, wide=1.2))
# ---- b15
POSES_4_ = dict(
    # the shoe gives up under him: the knee hits the road, one hand catches the weight
    b15_drop=P_(**{**_KNE, "hip": (-.03, 0, .43)}, lean=.70, curl=1.1, nod=.10, brow=1.4, wide=1.3, hands=two((.34, .24, .50), (.42, -.24, .16))),
    b15_touch=P_(**_KNE, lean=.66, curl=1.0, nod=.22, yaw=.12, brow=1.1, wide=1.1, hands=two((.27, .23, .36), (.50, .04, .17))),
    b15_lift=P_(**_KNE, lean=.56, curl=.9, nod=.30, yaw=.12, brow=1.2, wide=1.1, hands=two((.27, .22, .40), (.50, .04, .27))),
    b15_sag=P_(**{**_KNE, "hip": (-.07, 0, .47)}, lean=.40, curl=1.4, nod=.56, yaw=.05, brow=1.3, wide=.6, hands=two((.25, .20, .54), (.34, -.04, .36))),
    # the umbrella comes between his face and the shoe
    b15_back=P_(**_KNE, lean=-.17, curl=.3, nod=.16, yaw=.15, brow=1.1, wide=1.3, hands=two((.18, .25, .58), (.06, -.26, .62))),
    b15_ask=P_(**_KNE, lean=-.15, curl=.5, nod=-.24, yaw=.35, brow=1., wide=1.1, hands=two((.22, .22, .57), (.12, -.20, .55))),
    b15_wet=P_(**_KNE, lean=-.10, curl=1.4, nod=.42, yaw=.10, brow=1.3, wide=.6, hands=two((.24, .20, .56), (.20, -.17, .52))),
    # he hears her stop, and turns
    b15_up=P_(**_KNE, lean=.02, curl=.2, tw=.45, nod=-.32, yaw=1.00, brow=.9, wide=1.3, hands=two((.20, .24, .57), (.24, -.04, .60))),
    b15_reach=P_(**_KNE, lean=.02, curl=.1, tw=.80, nod=-.26, yaw=.95, brow=.8, wide=1.3, hands=two((.14, .28, .57), (.18, .32, .90)), el=[(-.7, .7, -.3), (.5, .5, -.8)]),
    b15_got=P_(**_KNE, lean=.04, curl=.3, tw=.62, nod=-.24, yaw=1.05, brow=.5, wide=1.2, hands=two((.24, .22, .59), (.25, .22, .98)), el=[(-.7, .7, -.3), (.4, .5, -.8)]),
    # the shadow: dry under its umbrella, then so very kind
    b15_dry=P_(hip=(-.02, 0, .89), lean=.10, curl=.4, nod=.16, tilt=.12, hands=two((.10, .22, .84), (.28, -.26, 1.50)), feet=A.APART),
    b15_kind=P_(hip=(-.10, 0, .82), lean=.50, curl=.5, nod=.06, tilt=.16, hands=two((.02, .24, .74), (.48, -.10, .76)), feet=A.STEP),
    b15_kind2=P_(hip=(-.13, 0, .79), lean=.58, curl=.6, nod=-.04, tilt=-.16, hands=two((.06, .26, .72), (.48, -.10, .74)), feet=A.STEP),
    # she
    b15_give=P_(hip=(.05, 0, .84), lean=.50, curl=.3, nod=.02, hands=two((.12, .22, .74), (.80, -.05, 1.20)), feet=A.STEP),
    b15_calm=P_(hip=(-.01, 0, .91), lean=.03, curl=.1, nod=.22, hands=two((.05, .20, .79), (.10, -.21, .80)), feet=A.APART))
b15_OPEN = 3.05
b15_S = (-1.62, .88, -62)
b15_R = (-2.45, .55, -15)
b15_K = (-1.75, 0, 0)
def b15_low(c, t):
    """beside the running shoes, close to the water; when he falls the camera stays with him and comes nearer to the shoe"""
    x, y, z, k = c["where"]("Y", t); o = Vector((x, y, z)); e = ss((t - b15_OPEN - .25) / .9); g = ss((t - 4.15) / 1.15)
    p = o + Vector((.95, -1.05, 0)).lerp(Vector((.60, -1.50, 0)), e).lerp(Vector((1.12, -1.02, 0)), g)   # the road climbs: the height counts from the ground under the camera
    return Vector(up(p.x, p.y, mix(.17, .30, e))), o + Vector((.10, 0, .30)).lerp(Vector((.46, .02, .66)), e).lerp(Vector((.22, .06, .64)), g), mix(30, 23, e), 0.
def b15_steps(t0, t1, x0, v, y):
    return [dict(k="splash", t=round(t0 + i * .33, 2), at=up(x0 + v * i * .33, y + .10 * (-1) ** i), size=.5) for i in range(int((t1 - t0) / .33) + 1)]
# ---- b28
b28_AWAY = dict(tape2=[(0, -30., -30., 0)])
b28_FACEUP = ("Y", "hangL", TR((.03, 0, .045)) @ RX(.75) @ RY(1.25))
b28_FACEDOWN = RX(PI) @ RY(PI / 2)
b28_TURNED = ("Y", "hangL", TR((0, 0, -.040)) @ b28_FACEDOWN)
b28_LAID = ("tape2", TR((31.22, 31.19, .512)) @ b28_FACEDOWN)
b28_AT = (.66, 1.10, 0)
b28_PH = (-.36, .25, 1.36)
POSES_5_ = dict(
    # offer: he. (motion.relax lifts the hips of standing poses by .04)
    b28_hear=P_(hip=(0, 0, .875), lean=.0, curl=.3, nod=.02, hands=two((.05, .20, .80), (.10, -.22, .86)), feet=A.APART),
    b28_flinch=P_(hip=(-.09, 0, .80), lean=-.12, curl=.9, nod=.12, brow=1.2, wide=1.2, hands=two((.16, .22, .98), (.02, -.25, .84)), feet=A.APART),
    b28_shoes=P_(hip=(-.02, 0, .865), lean=.08, curl=.6, nod=.42, yaw=-.35, brow=.6, hands=two((.06, .20, .79), (.30, -.22, 1.03)), feet=A.APART),
    b28_firm=P_(hip=(0, 0, .885), lean=-.05, curl=-.5, nod=-.04, hands=two((.04, .21, .80), (.12, -.24, .86)), feet=A.APART),
    b28_reach=P_(hip=(.02, 0, .875), lean=.09, curl=-.1, nod=.02, hands=two((.43, .10, 1.24), (.08, -.24, .85)), feet=A.APART),
    # offer: the shadow, phone between both palms
    b28_keep=P_(hip=(-.02, 0, .83), lean=.12, curl=.6, nod=.25, hands=sym(.27, .068, 1.05), feet=A.APART), b28_give=P_(hip=(.02, 0, .82), lean=.32, curl=.6, nod=.06, hands=sym(.52, .068, 1.02), feet=A.STEP),
    b28_give2=P_(hip=(.05, 0, .81), lean=.40, curl=.5, nod=-.02, hands=sym(.58, .068, 1.05), feet=A.STEP), b28_give3=P_(hip=(.0, 0, .82), lean=.24, curl=.6, nod=.10, tilt=.14, hands=sym(.51, .068, 1.02), feet=A.STEP),
    # over
    b28_hold=P_(hip=(-.02, 0, .87), lean=.14, curl=.3, nod=.05, hands=two((.36, .12, 1.06), (.02, -.24, .82)), feet=A.STEP),
    b28_lift=P_(hip=(-.03, 0, .87), lean=.10, curl=.1, nod=.0, hands=two((.40, .12, 1.16), (.0, -.24, .82)), feet=A.STEP),
    b28_lay=P_(hip=(-.16, 0, .70), lean=.88, curl=.5, nod=-.25, hands=two((.56, .09, .565), (-.04, -.26, .68)), feet=A.STEP),
    b28_leave=P_(hip=(-.06, 0, .84), lean=.34, curl=.5, nod=.10, hands=two((.36, .16, .82), (-.02, -.24, .78)), feet=A.STEP),
    b28_done=P_(hip=(-.01, 0, .88), lean=.02, curl=.2, nod=.10, hands=two((.06, .20, .80), (.02, -.21, .80)), feet=A.STEP),
    # dark: the hands of the shadow look for something to do
    b28_empty=P_(hip=(0, 0, .86), lean=.16, curl=.5, nod=.02, hands=sym(.46, .09, 1.04), feet=A.APART), b28_palms=P_(hip=(-.01, 0, .86), lean=.08, curl=.7, nod=.40, hands=sym(.33, .15, 1.14), feet=A.APART),
    b28_fold=P_(hip=(0, 0, .88), lean=.02, curl=.5, nod=.10, hands=sym(.19, .035, .88), feet=A.APART), b28_behind=P_(hip=(.01, 0, .885), lean=-.05, curl=-.2, nod=-.02, hands=sym(-.20, .05, .92), feet=A.APART),
    b28_neck=P_(hip=(0, .03, .875), lean=.03, curl=.5, nod=.12, tilt=.16, hands=two((.06, .20, .80), (-.02, -.20, 1.56)), el=[(-.7, .7, -.3), (.2, 1., .1)], feet=A.APART), b28_hang=P_(hip=(-.03, 0, .84), lean=.14, curl=1.1, nod=.28, hands=sym(.10, .19, .74), feet=A.APART),
    # ring, laces: he sits on the edge of the bed (hip .604 and more, so motion.relax leaves the hands alone)
    b28_rest=P_(**_BED, lean=.31, curl=.6, tw=-.38, yaw=-.12, nod=.22, brow=.1, wide=.9, hands=two((.24, .15, .72), (.485, -.60, .858))),
    b28_half=Q("sit", hip=(0, 0, .605), lean=.80, curl=.6, nod=.10, yaw=.25, hands=two((.55, .23, .35), (.55, -.03, .35))),
    b28_loop=Q("sit", hip=(0, 0, .605), lean=.84, curl=.7, nod=.10, yaw=.25, hands=two((.55, .21, .37), (.55, -.01, .37))),
    b28_loop2=Q("sit", hip=(0, 0, .605), lean=.85, curl=.8, nod=.12, yaw=.25, hands=two((.54, .185, .33), (.54, .015, .33))))
# ---- b20
b20_COLD = ("sunrise", "summitblue", -200., 260.)
def b20_hand(turn, up_=.085): return dict(sphone=[(0, ("Y", "hangL", TR((0, 0, up_)) @ RZ(turn) @ RY(.25)))])
def b20_round(frm, to, r, h, lens, why, t=(0., 1.)):
    """a half circle round him that also comes closer or goes away: every value is (start, end)"""
    def f(c, tr): e = glide((tr / c["dur"] - t[0]) / (t[1] - t[0]), .4, .45); a = math.radians(mix(frm, to, e)); q = mix(*r, e); x, y, z, k = c["where"]("Y", tr); return Vector((x + math.sin(a) * q, y - math.cos(a) * q, mix(*h, e) - .35 * math.sin(PI * e))), Vector((x, y + .10, mix(1.42, 1.34, e))), mix(*lens, e), 0.
    return dict(move="orbit", why=why, fn=f, hand=.2)
b20_MIST = [dict(k="halo", t=-3, dur=.1, at=q, dz=0, r=r, a=1., col="#eaa56c") for q, r in (((22, 7.5, -13), 13), ((32, 7.5, -13), 15), ((44, 7.5, -13), 17), ((58, 7.5, -13), 20), ((76, 8, -13), 24), ((100, 8, -13), 28), ((130, 8, -13), 34), ((50, 14, -13), 20), ((80, 20, -13), 30))]
POSES_6_ = dict(
    b20_sink=P_(hip=(-.01, 0, .905), lean=.04, curl=.3, nod=.10, hands=two((.10, .24, .82), (.05, -.23, .80)), feet=A.APART),
    b20_draw=P_(lean=.03, curl=.5, nod=.34, brow=.6, hands=two((.28, .24, .98), (.05, -.21, .79)), feet=A.APART),
    b20_top=P_(lean=.02, curl=.7, nod=.36, brow=.6, hands=two((.39, .17, 1.08), (.06, -.20, .80)), feet=A.APART),
    b20_near=P_(hip=(.01, -.02, .915), lean=.07, curl=.9, nod=.42, tilt=.05, brow=.7, wide=1.1, hands=two((.37, .15, 1.11), (.07, -.19, .82)), feet=A.APART),
    b20_yes=P_(hip=(0, 0, .935), lean=-.01, curl=.4, nod=.32, brow=.9, wide=1.2, hands=two((.40, .16, 1.13), (.22, -.22, 1.05)), feet=A.APART),
    b20_shift=Q("sit", hip=(0, .06, .60), lean=.26, side=.12, nod=.06, yaw=-.40, hands=two((.02, .34, .58), (.04, -.26, .60))),
    b20_pat=Q("sit", lean=.02, side=-.10, yaw=-.55, nod=.22, hands=two((.26, .13, .70), (.06, -.46, .64))),
    b20_patup=Q("sit", lean=.0, side=-.06, yaw=-.80, nod=.04, brow=.8, hands=two((.26, .13, .70), (.10, -.44, .76))),
    b20_ask=Q("sit", lean=.04, yaw=-.95, nod=-.04, brow=1., hands=two((.26, .13, .70), (.08, -.42, .62))))
# ---- b31
b31_SLOW = [(.55, .95, .55), (.95, 5.7, .17), (5.7, 6.1, .55)]
def b31_real(t, slow):
    """second of the movement -> second of the picture"""
    a, b = 0., 60.
    for _ in range(40):
        m = (a + b) / 2; o = m - sum(clamp(m - q, 0, r - q) * (1 - k) for q, r, k in slow); a, b = (m, b) if o < t else (a, m)
    return a
def b31_steps(dur, x0, v, y=0., slow=(), back=.8, gait="sprint"):
    """[(second of the picture, x, y), ...] of every landing of a run made with go(dur, x0, v, y), worked out like stick_motion.py does it"""
    f, lo, hi, g = dict(run=(.31, .78, 1.34, .24), sprint=(.20, 1.15, 1.90, .20))[gait]; T = dur + back + 1.; D = v * T; N = max(1, round(D / max(lo, min(hi, v * f * 1.08)))); L = D / N; w = D / (T - .32); O = []
    for j in range(1, N):
        t = (j * L - g * L) / w + .15 - back
        if 0 < t < dur: O.append((round(b31_real(t, slow), 3), round(x0 - v * back + j * L, 3), round(y + .055 * (1 if j % 2 == 0 else -1), 3)))
    return O
def b31_water(S, size=.6, n=44, **k): return [dict(dict(k="spray", t=t, at=(x, y, 0.), size=size, n=n, lean=(-.24, -.05), col="#cfe0ff", sheet="#a9c4f0", dur=.5, seed=i * 13), **k) for i, (t, x, y) in enumerate(S)]
def b31_crown(S, size=.58, dur=2.4):
    """the same water in slow motion: a crown that opens and drops that rise and hang"""
    return [q for i, (t, x, y) in enumerate(S) for q in (dict(k="splash", t=t, at=(x, y, .01), size=size, dur=dur, n=0, seed=i, crown="#a9c4f0", lean=(-.10, 0)), dict(k="lift", t=t, at=(x, y, 0.), size=size * .75, dur=dur, n=60, seed=i + 40))]
def b31_with(who, keys, why, hand=.3):
    """a path of the camera that counts from the ground under somebody: keys like travel()"""
    q = travel(keys, why)["fn"]
    def f(c, t): x, y, z, k = c["where"](who, t); o = Vector((x, y, z)); p, a, l, r = q(c, t); return o + p, o + a, l, r
    return dict(move="travel", why=why, fn=f, hand=hand)
def b31_round(who, keys, why, hand=.25):
    """a circle whose radius and height change: keys (part of the scene, degrees, radius, height of the camera, height it looks at, lens). 90 = from ahead of him, 0 = from the street side, -90 = from behind"""
    q = travel([(u, (d, r, z), (h, 0, 0), l) for u, d, r, z, h, l in keys], why)["fn"]
    def f(c, t): x, y, z, k = c["where"](who, t); p, a, l, r = q(c, t); w = math.radians(p[0]); return Vector((x + math.sin(w) * p[1], y - math.cos(w) * p[1], z + p[2])), Vector((x, y, z + a[0])), l, 0.
    return dict(move="orbit", why=why, fn=f, hand=hand)
def b31_loop(a, b, n, t0, t1, every): return [(round(t0 + every * i, 3), (a, b)[i % 2], *n, every * .9) for i in range(max(0, int((t1 - t0) / every + .01)))]
b31_wall = dict(hip=(-.08, 0, .76), feet=two((.38, .13, 0), (.48, -.13, 0)))
b31_WALL = (10.55, 1.97, -90)
b31_DOOR = (2.42, 2.05, 90)
b31_nap = dict(_SEAT, el=[(-.3, .8, -.5)] * 2)
b31_busy = SMO.BUSY.add("b31_high")
POSES_7_ = dict(
    b31_high=A.P(lean=.08, nod=-.05, yaw=-.45, hands=two((.30, .26, 1.96), (.10, -.22, .95)), brow=.4, smile=.6),
    b31_puff=A.P(**b31_wall, lean=-.12, curl=.95, nod=.40, side=.05, hands=two((.22, .16, .68), (.05, -.16, .92)), el=[(-.4, .8, -.3), (-.5, 1., -.1)], brow=1., wide=.7),
    b31_puff2=A.P(**{**b31_wall, "hip": (-.08, 0, .72)}, lean=-.02, curl=1.45, nod=.58, side=.07, hands=two((.24, .16, .62), (.06, -.16, .88)), el=[(-.4, .8, -.3), (-.5, 1., -.1)], brow=1.1, wide=.55),
    b31_flat=A.P(**{**b31_wall, "hip": (-.10, 0, .80)}, lean=-.04, curl=-.05, nod=.02, hands=two((-.14, .42, .82), (-.14, -.40, .88)), brow=1.3, wide=1.35),
    b31_reach=A.P(**{**b31_wall, "hip": (.06, .07, .80)}, lean=.18, curl=.5, side=.20, nod=.10, tilt=.10, hands=two((.22, .66, 1.14), (.12, -.14, .94)), el=[(-.3, .5, -.8), (-.5, 1., -.1)], brow=1.3, wide=1.2),
    b31_droop=A.P(**b31_wall, lean=-.03, curl=.9, side=.12, nod=.30, hands=two((.16, .36, .70), (.05, -.15, .90)), el=[(-.3, .5, -.8), (-.5, 1., -.1)], brow=1.2, wide=.8),
    # the friends: two sleep on the sofa, one has fallen asleep standing at the glass
    b31_doze=A.P(**b31_nap, lean=-.10, curl=1.0, nod=.62, tilt=.28, hands=two((.28, .06, .72), (.26, -.10, .72)), wide=.12),
    b31_doze2=A.P(**b31_nap, lean=-.13, curl=.7, nod=.52, tilt=.32, hands=two((.28, .06, .74), (.26, -.10, .74)), wide=.12),
    b31_stir=A.P(**b31_nap, lean=.05, curl=.2, nod=-.05, yaw=.80, hands=two((.28, .13, .72), (.26, -.14, .72)), brow=.8, wide=1.1),
    b31_nod0=A.P(hip=(-.04, 0, .87), lean=.24, curl=.9, nod=.42, tilt=.12, hands=two((.08, .20, .80), (.12, -.20, .80)), feet=A.APART, wide=.2),
    b31_wake=A.P(hip=(-.02, 0, .90), lean=.04, curl=-.2, nod=-.10, yaw=.60, hands=two((.14, .22, .90), (.18, -.22, .96)), feet=A.APART, wide=1.35, brow=1.2),
    b31_fist=A.P(hip=(-.05, 0, .89), lean=.02, tw=-.18, yaw=.45, hands=two((.40, .17, 1.22), (.14, -.24, 1.52)), feet=A.APART, wide=1.3, brow=.9),
    b31_thump=A.P(hip=(.01, 0, .89), lean=.10, tw=.12, yaw=.40, hands=two((.42, .17, 1.22), (.43, -.10, 1.50)), feet=A.APART, wide=1.3, brow=.9),
    b31_press=A.P(hip=(.01, 0, .90), lean=.12, curl=-.1, yaw=-.10, nod=-.04, hands=two((.42, .17, 1.24), (.42, -.12, 1.52)), feet=A.APART, wide=1.3, brow=.3))
# ---- b4
POSES_8_ = dict(
    # the last long arm toward the door, then the air is gone
    b4_reach=P_(hip=(.02, 0, .86), lean=.46, curl=.2, nod=-.28, brow=1.2, wide=1.35, hands=two((-.10, .28, .88), (.68, -.10, 1.38)), feet=A.STEP),
    b4_fold=P_(hip=(-.12, 0, .78), lean=.84, curl=1.0, nod=.20, brow=1.2, wide=.7, hands=sym(.22, .16, .53), feet=A.APART),
    b4_after=P_(hip=(-.12, 0, .83), lean=.58, curl=.6, nod=-.42, brow=1.1, wide=1.2, hands=sym(.18, .16, .57), feet=A.APART),
    b4_wait=P_(hip=(-.05, 0, .88), lean=.20, curl=.4, nod=-.10, brow=1.1, wide=1.2, hands=two((.18, .18, .66), (.30, -.28, 1.72)), feet=A.APART),
    b4_wait2=P_(hip=(-.05, 0, .88), lean=.16, curl=.4, nod=-.06, tilt=-.10, brow=1.1, wide=1.2, hands=two((.18, .18, .66), (.10, -.46, 1.66)), feet=A.APART),
    b4_give=P_(hip=(-.06, 0, .86), lean=.30, curl=1.4, nod=.42, brow=1.2, wide=.6, hands=sym(.14, .16, .70), feet=A.APART),
    # in front of the bench: he looks at the patting hand
    b4_offer=P_(hip=(-.02, 0, .89), lean=.20, curl=1.0, nod=.30, yaw=-.12, brow=.9, wide=.9, hands=sym(.14, .17, .74), feet=A.APART),
    b4_tempt=P_(hip=(-.05, 0, .86), lean=.26, curl=1.1, nod=.40, yaw=.05, brow=.6, wide=1., hands=sym(.16, .18, .70), feet=A.APART))
b4_V = 3.0
b4_X = 3.2
b4_AT = (9.85, -.2, 0)
# ---- b16
b16_A = math.atan(HILLSLOPE)
def b16_foot(x, y, deg): return [(0, (x, y, -3., deg))]
def b16_band(dx, tilt=0., lift=0., deg=0., z=.040): return TR((0, 0, 3.)) @ RY(-b16_A * math.cos(math.radians(deg))) @ TR((.13, 0, 0)) @ RY(lift) @ TR((dx - .13, 0, z)) @ RZ(PI / 2 + tilt)
b16_AWAY = (0, (-30., -30., 0.))
b16_K = (-1.75, 0, 0)
b16_KNE = dict(hip=(-.05, 0, .488), feet=two((.27, .11, 0), (-.42, -.11, .02)), toe=(0, .9), lean=.66, curl=.8, brow=.7)
b16_BACK = (-34., -6., -9.)
POSES_9_ = dict(
    b16_heel=P_(hip=(.03, .02, .905), lean=.07, curl=0., nod=.0, hands=two((.02, .20, .80), (.12, -.21, .82)), feet=[(.02, .19, 0), (-.02, -.19, .07)], toe=(0, .55)),
    b16_right=P_(**b16_KNE, nod=.12, hands=two((.25, .23, .31), (.38, -.05, .24))),
    b16_over=P_(**b16_KNE, nod=.10, side=.03, hands=two((.25, .23, .31), (.38, .11, .37))),
    b16_left=P_(**b16_KNE, nod=.12, side=.05, hands=two((.24, .22, .33), (.40, .25, .24))),
    b16_front=P_(**b16_KNE, nod=.14, hands=two((.25, .23, .31), (.52, .11, .25))),
    b16_tear=P_(**{**b16_KNE, "lean": .50, "curl": .5}, nod=.16, hands=two((.31, .19, .32), (.46, -.12, .56))),
    b16_thumb=P_(**{**b16_KNE, "lean": .70}, nod=.14, hands=two((.24, .23, .32), (.37, .10, .315))),
    b16_thumb2=P_(**{**b16_KNE, "lean": .76, "hip": (-.03, 0, .49)}, nod=.18, hands=two((.24, .23, .31), (.39, .10, .285))),
    b16_see=P_(**{**b16_KNE, "lean": .16, "curl": .1, "brow": 1.}, nod=-.22, wide=1.3, hands=two((.27, .19, .60), (.20, -.20, .52))),
    b16_push=P_(hip=(.10, 0, .74), lean=.48, curl=.2, nod=-.30, hands=two((.30, .20, .74), (-.16, -.26, .72)), feet=two((.27, .11, 0), (-.42, -.11, .03)), toe=(0, .7)),
    b16_wind=P_(lean=.30, curl=.6, nod=.02, brow=.7, wide=.7),
    b16_sunk=P_(hip=(-.02, 0, .88), lean=.22, curl=1.4, nod=.34, brow=1.2, wide=.8))
# ---- b7
b7_ONE = (1.48, 1.20, .505)
b7_OFF = (1.22, .66, 1.20)
b7_PH = dict(sphone=[(0, ("Y", "hangL", TR((.03, 0, .05)) @ RZ(-.62) @ RY(.25)))])
b7_UP = dict(hip=(0, 0, .13), lean=-1.42, feet=two((.62, .15, .02), (.80, -.12, .02)))
b7_DAD = dict(hip=(0, 0, .18), lean=-.72, curl=.5, feet=sym(.62, .09, .0), wide=1.1)
POSES_10_ = dict(
    # finger: the arm is heavy, it comes up slowly, then one short push towards the lamp
    b7_lie=P_(**b7_UP, hands=two((.06, .30, .05), (-.08, -.32, .06)), el=[(0, .6, -1.), (0, -1., .1)], yaw=1.0, nod=.15, curl=-.2),
    b7_heavy=P_(**b7_UP, hands=two((.06, .30, .05), (-.10, -.30, .30)), el=[(0, .6, -1.), (0, -1., .1)], yaw=.95, nod=.30, curl=.1, brow=.5, wide=1.1),
    b7_point=P_(**b7_UP, hands=two((.06, .30, .05), (-.34, -.20, .72)), el=[(0, .6, -1.), (0, -1., .1)], yaw=.80, nod=.45, curl=.2, brow=.4, wide=1.2),
    b7_point2=P_(**{**b7_UP, "lean": -1.30}, hands=two((.07, .30, .05), (-.36, -.20, .80)), el=[(0, .6, -1.), (0, -1., .1)], yaw=.80, nod=.50, curl=.3, brow=.1, wide=1.25),
    b7_point3=P_(**{**b7_UP, "lean": -1.36}, hands=two((.06, .30, .05), (-.36, -.20, .80)), el=[(0, .6, -1.), (0, -1., .1)], yaw=.95, nod=.38, tilt=.08, curl=.2, brow=-.1, wide=1.1),
    # bedside: the shadow
    b7_offer=P_(**b7_DAD, yaw=-.5, nod=.10, hands=two((-.02, .20, .34), (-.04, -.46, .68))), b7_offer2=P_(**b7_DAD, yaw=-.6, nod=.05, tilt=.10, hands=two((-.02, .20, .34), (-.08, -.52, .86))), b7_offer3=P_(**b7_DAD, yaw=-.6, nod=.20, hands=two((-.02, .20, .34), (-.06, -.48, .72))),
    # bedside: he
    b7_see=P_(hip=(-.02, 0, .85), lean=.10, curl=.9, nod=.16, hands=sym(.06, .20, .78), feet=A.APART), b7_no=P_(hip=(-.03, 0, .84), lean=-.02, curl=.2, nod=.02, hands=two((.10, .24, .86), (.10, -.24, .86)), feet=A.APART),
    b7_sat=P_(**_BED, lean=.24, curl=.8, nod=.10, hands=two((.24, .15, .72), (.24, -.15, .72))),
    # alarm: the right hand turns the key on the side of the clock, then rests on top
    b7_wind0=P_(**_BED, lean=.32, curl=.6, tw=-.40, yaw=-.12, nod=.24, brow=.2, wide=.8, hands=two((.24, .15, .72), (.34, -.55, .80))), b7_wind1=P_(**_BED, lean=.34, curl=.6, tw=-.42, side=-.03, yaw=-.12, nod=.26, brow=.4, wide=.7, hands=two((.24, .15, .72), (.32, -.58, .71))),
    b7_top=P_(**_BED, lean=.31, curl=.6, tw=-.38, yaw=-.12, nod=.22, brow=.1, wide=.9, hands=two((.24, .15, .72), (.485, -.60, .858))), b7_over=P_(**_BED, lean=.28, curl=.5, tw=-.36, yaw=-.12, nod=.20, brow=.1, wide=.9, hands=two((.24, .15, .72), (.46, -.57, .95))),
    # phone1, one
    b7_read=P_(**_SEAT, lean=.14, curl=.7, nod=.22, hands=two((.42, .22, 1.00), (.28, -.13, .72))), b7_tap0=P_(**_SEAT, lean=.15, curl=.7, nod=.24, hands=two((.42, .22, 1.00), (.26, .02, 1.04))), b7_tap1=P_(**_SEAT, lean=.17, curl=.7, nod=.26, hands=two((.425, .22, .995), (.335, .10, 1.05))), b7_lift=P_(**_SEAT, lean=.06, curl=.4, nod=.06, brow=.8, wide=1.25, hands=two((.42, .22, .99), (.27, -.14, .76))),
    b7_after=P_(**_SEAT, lean=.02, curl=.2, nod=-.04, yaw=-.2, brow=.8, wide=1.2, hands=two((.40, .20, .86), (.28, -.13, .72))), b7_after2=P_(**_SEAT, lean=.14, curl=.5, tw=-.15, yaw=-.2, nod=.10, brow=.6, wide=1.1, hands=two((.34, .18, .75), (.30, -.16, .72))), b7_calm=P_(**_SEAT, lean=.08, curl=.6, tw=-.10, yaw=-.2, nod=.12, brow=.1, wide=.9, hands=two((.32, .17, .73), (.28, -.15, .72))),
    # night1
    b7_snug=P_(hip=(0, 0, .14), lean=-1.48, curl=.1, yaw=.62, nod=.10, feet=sym(.80, .09, .02), hands=sym(.02, .17, .12), el=[(0, 1, .1)] * 2))
# ---- b21
def b21_hand(turn, up_=.085): return dict(sphone=[(0, ("Y", "hangL", TR((0, 0, up_)) @ RZ(turn) @ RY(.25)))])
b21_MIST = [dict(k="halo", t=-3, dur=.1, at=q, dz=0, r=r, a=.9, col="#b4bec8") for q, r in (((22, 60, -13), 16), ((44, 60, -13), 20), ((62, 70, -13), 24), ((90, 80, -13), 34), ((80, 120, -13), 34))]
b21_ZERO = 1.86
POSES_11_ = dict(
    b21_near=P_(hip=(.01, -.02, .915), lean=.07, curl=.9, nod=.42, tilt=.05, brow=.7, wide=1.1, hands=two((.37, .15, 1.11), (.07, -.19, .82)), feet=A.APART),
    b21_top=P_(lean=.02, curl=.7, nod=.36, brow=.6, hands=two((.39, .17, 1.08), (.06, -.20, .80)), feet=A.APART),
    # the photo: he turns a little away from her and holds it up beside his head, the right finger presses
    b21_dip=P_(hip=(-.01, 0, .895), lean=.10, curl=.8, nod=.40, brow=.5, hands=two((.32, .10, 1.02), (.18, -.20, .94)), feet=A.APART),
    b21_snap=P_(lean=-.03, curl=.0, nod=-.02, tw=-.34, yaw=-.30, tilt=-.08, brow=.6, wide=1.1, hands=two((.42, -.16, 1.54), (.30, -.42, 1.40)), feet=A.APART),
    b21_press=P_(lean=-.01, curl=.1, nod=.0, tw=-.34, yaw=-.30, tilt=-.08, brow=.6, wide=.7, hands=two((.42, -.16, 1.53), (.39, -.27, 1.50)), feet=A.APART),
    # the runner on the bench
    b21_ask=Q("sit", lean=.04, yaw=-.95, nod=-.04, brow=1., hands=two((.26, .13, .70), (.08, -.42, .62))),
    b21_hope=Q("sit", lean=.18, curl=.1, side=-.06, yaw=-1.0, nod=-.06, brow=1.2, wide=1.2, hands=two((.28, .13, .70), (.10, -.44, .62))),
    b21_pat=Q("sit", lean=.06, side=-.10, yaw=-.70, nod=.14, brow=.9, hands=two((.26, .13, .70), (.08, -.46, .63))),
    b21_patup=Q("sit", lean=.04, side=-.06, yaw=-.85, nod=.02, brow=1., hands=two((.26, .13, .70), (.12, -.44, .77))),
    b21_give=Q("sit", lean=.10, curl=.9, yaw=-.15, nod=.34, brow=1., wide=.7, hands=two((.28, .10, .71), (.28, -.09, .72))),
    b21_lace=Q("sit", lean=.88, curl=.8, nod=.10, hands=two((.50, .15, .25), (.50, .06, .25))),
    b21_tug=Q("sit", lean=.66, curl=.4, nod=.14, hands=two((.58, .27, .45), (.58, -.07, .45))),
    b21_knees=Q("sit", lean=.24, curl=.3, yaw=.60, nod=-.04, brow=1.1, hands=two((.30, .14, .68), (.30, -.14, .68))),
    b21_rise=Q("sit", hip=(.12, 0, .72), lean=.62, curl=.3, nod=-.10, hands=two((.30, .16, .72), (.30, -.16, .72))),
    b21_last=P_(lean=.02, curl=.4, yaw=.55, nod=.06, tilt=.08, brow=1.1, wide=.9, hands=two((.10, .20, .81), (.08, -.20, .80)), feet=A.APART),
    # an ordinary morning
    b21_up=P_(hip=(0, 0, .915), lean=-.03, curl=.1, nod=-.12, brow=.9, wide=1.35, hands=two((.24, .18, .92), (.05, -.20, .80)), feet=A.APART),
    b21_blink=P_(hip=(-.01, 0, .905), lean=.02, curl=.3, nod=.02, yaw=.25, brow=1., wide=.9, hands=two((.16, .20, .86), (.05, -.20, .80)), feet=A.APART),
    b21_see=P_(hip=(.02, 0, .91), lean=.08, curl=.1, nod=.04, yaw=.10, brow=1.2, wide=1.4, hands=two((.14, .20, .84), (.12, -.21, .86)), feet=A.APART),
    b21_late=P_(hip=(-.02, 0, .875), lean=.10, curl=1.1, nod=.24, tilt=.10, brow=1.4, wide=.9, hands=two((.10, .19, .79), (.08, -.19, .77)), feet=A.APART),
    # the number in his room
    b21_shade=P_(hip=(-.05, 0, .87), lean=-.10, curl=.2, nod=-.30, brow=.9, wide=.6, hands=two((.10, .24, .84), (.28, -.10, 1.62)), feet=A.APART),
    b21_grab=P_(hip=(.02, 0, .93), lean=.08, curl=-.2, nod=-.25, brow=.4, hands=two((.34, .24, 1.72), (.34, -.24, 1.76)), feet=A.STEP),
    b21_haul=P_(hip=(-.12, 0, .62), lean=.62, curl=.6, nod=.0, brow=.3, wide=.6, hands=two((.42, .24, .98), (.42, -.24, .98)), feet=A.STEP),
    b21_wind=P_(hip=(-.02, 0, .70), lean=.48, curl=.5, nod=-.10, hands=two((-.18, .26, .74), (-.18, -.26, .74)), feet=A.APART, brow=.5),
    b21_ontop=Q("sit", hip=(0, 0, .604), lean=.16, curl=.5, nod=-.04, brow=.9, wide=1.1, hands=two((-.04, .28, .52), (-.04, -.28, .52))),
    b21_roll=P_(hip=(0, 0, .30), lean=-1.15, curl=.5, nod=.10, feet=two((.36, .16, 1.02), (.44, -.14, .90)), toe=(-.6, -.6), hands=two((.02, .46, .52), (.02, -.46, .58)), brow=1.3, wide=1.5),
    b21_sunk=P_(hip=(-.05, 0, .15), lean=-.10, curl=1.1, nod=.20, feet=two((.52, .14, .06), (.46, -.14, .06)), hands=two((.10, .30, .16), (.10, -.30, .16)), brow=1., wide=.5),
    b21_glare=P_(hip=(-.05, 0, .15), lean=.10, curl=.6, nod=.0, feet=two((.52, .14, .06), (.46, -.14, .06)), hands=two((.34, .14, .30), (.34, -.14, .30)), brow=1.2, wide=.8),
    b21_sigh=P_(**{**_LIE, "wide": 1.35, "brow": 1.1, "lean": -1.44}, yaw=.16, nod=.36, hands=sym(-.04, .22, .17)))
# ---- b23
b23_PH = dict(sphone=[(0, ("Y", "both", TR((.01, 0, .085)) @ RZ(-.90) @ RY(.35)))])
b23_ARM = two((.02, .17, .12), (-.46, -.65, .09))
b23_S = (.02, .42, 12)
b23_00 = (NR[0] + .585, NR[1] + .02, 0)
POSES_12_ = dict(
    b23_sleep=P_(**{**_LIE, "wide": .06, "brow": .4}, yaw=-.75, nod=.12, hands=b23_ARM),
    b23_blink=P_(**{**_LIE, "wide": .45, "brow": .5}, yaw=-.80, nod=.14, hands=b23_ARM),
    b23_shut=P_(**{**_LIE, "wide": .10, "brow": .5}, yaw=-.70, nod=.20, hands=two((.02, .17, .12), (-.44, -.58, .14))),
    b23_open=P_(**{**_LIE, "wide": 1.35, "brow": 1.1}, yaw=-.75, nod=.22, hands=two((.02, .17, .12), (-.42, -.52, .18))),
    b23_up=P_(**{**_LIE, "lean": -1.10, "wide": 1.5, "brow": 1.3}, yaw=-.80, nod=.30, hands=sym(-.18, .26, .10)),
    b23_read=P_(**_SEAT, lean=.12, curl=.6, nod=.26, brow=.8, wide=1.1, hands=sym(.46, .045, .93)),
    b23_jolt=P_(**_SEAT, lean=.02, curl=.3, nod=.14, brow=1.3, wide=1.5, hands=sym(.47, .045, .95)),
    b23_look=P_(**_SEAT, lean=.10, curl=.6, nod=-.16, brow=1.3, wide=1.4, hands=sym(.38, .045, .76)),
    b23_small=P_(**_SEAT, lean=.32, curl=1.4, nod=.50, brow=1.4, wide=.7, hands=sym(.40, .045, .72)),
    b23_glance=P_(**_SEAT, lean=.10, curl=1.1, nod=-.34, brow=1.4, wide=1.4, hands=sym(.40, .045, .74)),
    b23_rise=P_(hip=(-.12, 0, .74), lean=.50, curl=.7, nod=-.10, hands=sym(.24, .24, .66), feet=A.APART),
    b23_ear=P_(hip=(-.10, 0, .70), lean=.84, curl=.7, nod=-.02, tilt=.14, hands=two((.30, .34, .56), (.26, -.26, .54)), feet=A.STEP),
    b23_ear2=P_(hip=(-.07, 0, .67), lean=.92, curl=.8, nod=.02, tilt=.20, hands=two((.32, .34, .52), (.28, -.26, .50)), feet=A.STEP))
# ---- b2
b2_RED = dict(at=(-.60, 1.35, 4.32), size=2.12, zero=-9)
b2_AWAY = dict(tape2=[(0, -30., -30., 0)])
b2_lies = lambda a, up=0.: ("tape2", TR((30.90, 30.02, .115 + up)) @ RY(a))
b2_RATTLE = [(1.55 + .055 * i, b2_lies(1.45 + (.10, -.07)[i % 2] * (1 - i / 14), .012 * (i % 2)), .05) for i in range(13)]
b2_LOW = TR((.02, 0, -.285)) @ RX(.22) @ RY(.10)
b2_SHOE = lambda deg, z=1.10: (-1.85, .33, z, deg)
POSES_13_ = dict(
    # tall: he and the shadow
    b2_hunch=P_(**{**_OV, "hip": (-.05, 0, .81), "lean": .24, "nod": .52, "brow": 1.2, "hands": two((.0, .19, .78), (.54, -.05, 1.06))}), b2_shiver=P_(**{**_OV, "hip": (-.07, 0, .78), "lean": .29, "curl": 1.3, "nod": .62, "brow": 1.3, "hands": two((.05, .18, .80), (.53, -.05, 1.04))}),
    b2_ceil=P_(hip=(-.02, 0, .90), lean=.10, curl=1.1, nod=.70, hands=sym(.04, .26, .86), feet=A.APART), b2_down=P_(hip=(-.08, 0, .84), lean=.44, curl=1.4, nod=.46, hands=sym(.02, .28, .72), feet=A.APART),
    # fingers: the hand goes out over the rim, sinks, lets go a little
    b2_grip=P_(hip=(0, 0, .885), lean=.0, curl=.3, nod=.42, hands=two((-.03, .20, .80), (.45, -.09, 1.20)), feet=_F, el=_EL), b2_out=P_(hip=(.01, 0, .88), lean=.09, curl=.7, nod=.52, hands=two((-.03, .20, .80), (.54, -.08, 1.10)), feet=_F, el=_EL), b2_let=P_(hip=(.01, 0, .875), lean=.12, curl=.9, nod=.58, side=.02, hands=two((-.02, .20, .79), (.55, -.07, 1.08)), feet=_F, el=_EL),
    # smile: his head sinks, the shadow folds its hands and enjoys it
    b2_bow=P_(**{**_OV, "nod": .62, "lean": .26, "curl": 1.3, "brow": 1.2, "hands": two((-.02, .20, .77), (.55, -.05, 1.05))}),
    b2_watch=P_(hip=(-.02, 0, .87), lean=.20, curl=.8, nod=.40, hands=sym(.20, .20, .92), feet=A.APART), b2_fold=P_(hip=(-.01, 0, .88), lean=.12, curl=.6, nod=.20, tilt=.10, hands=sym(.24, .035, 1.08), feet=A.APART), b2_enjoy=P_(hip=(.01, 0, .87), lean=.24, curl=.6, nod=.16, tilt=.24, side=.05, hands=sym(.25, .035, 1.10), feet=A.APART))
# ---- b19
b19_X0, b19_V = -4.4, 3.5
b19_HAND = lambda t: (b19_X0 + b19_V * t + .62, .16, HILL(b19_X0 + b19_V * t, 0) + 1.02)
def b19_bird(x, y, z, vx, size, ph):
    """a small dark bird far out over the city: it sinks and climbs with every beat of its wings"""
    n = 14; T = [i * .42 for i in range(n)]
    return dict(t="~", at=[(t, (x + vx * t, y, z + .22 * t + .16 * math.sin(i * 1.7 + ph))) for i, t in enumerate(T)], size=[(t, .30 * size * (1. if i % 2 else .75)) for i, t in enumerate(T)], grey=1, lum=.03, light=0.)
POSES_14_ = dict(
    # ninenine: the shadow leans into the number and pushes it over the floor
    b19_set=P_(hip=(-.04, 0, .84), lean=.26, curl=.5, nod=.02, hands=sym(.50, .12, 1.10), feet=two((.12, .10, 0), (-.26, -.10, 0))),
    b19_push=P_(hip=(.06, 0, .78), lean=.50, curl=.4, nod=-.14, hands=sym(.62, .12, 1.02), feet=two((.22, .10, 0), (-.34, -.10, 0))),
    b19_show=P_(hip=(-.02, 0, .88), lean=.12, curl=.4, nod=.10, tilt=.14, hands=two((.46, .14, 1.12), (.40, -.18, .98)), feet=A.STEP),
    # he on the bed: first the phone, then the light
    b19_low=P_(**_SEAT, lean=.18, curl=.9, nod=.30, brow=.5, hands=two((.42, .10, .90), (.28, -.13, .72))),
    b19_dazzle=P_(**_SEAT, lean=-.10, curl=.2, nod=.0, brow=1.1, wide=.35, hands=two((.32, .14, .76), (.36, -.12, 1.36))),
    b19_squint=P_(**_SEAT, lean=.04, curl=.5, nod=.02, brow=1., wide=.40, hands=two((.30, .14, .74), (.36, -.17, 1.18))),
    b19_bask=P_(**_SEAT, lean=.10, curl=.6, nod=-.02, brow=.9, wide=.45, hands=two((.30, .14, .74), (.27, -.13, .74))),
    # edge: he comes to a stop, breathes, opens
    b19_stop=P_(hip=(-.08, 0, .84), lean=-.06, curl=.2, nod=.06, hands=two((.22, .24, .98), (.14, -.28, .94)), feet=A.STEP),
    b19_blow=P_(hip=(-.04, 0, .87), lean=.28, curl=1.0, nod=.26, hands=two((.12, .22, .80), (.12, -.20, .76)), feet=A.APART))
# ---- b24
b24_busy = SMO.BUSY.update({"b24_carry", "b24_rim", "b24_reach", "b24_down", "b24_tug", "b24_floor0", "b24_floor1", "b24_floor2"})
b24_low = A.LOW.update({"b24_floor0", "b24_floor1", "b24_floor2", "b24_perch0", "b24_perch1", "b24_perch2"})
b24_HIM = (1.38, .22, 200)
b24_PERCH = (2.36, 1.32, 228)
b24_LAY = (.30, .25, .022, 180)
b24_PH = (-.02, 2.46, 1.005, 72)
b24_00 = (NR[0] + .585, NR[1] + .02, 0)
def b24_num(lum, dx=0.):
    """the cracked grey 100 that stands in the room since the zero. dx: a little to the left where it would hide the window"""
    return [dict(t="100", at=(NR[0] + dx, *NR[1:]), size=2.35, lum=lum, grey=.74), dict(t="00", at=(b24_00[0] + dx, *b24_00[1:]), size=2.35, lum=lum, grey=.74, light=0, crack=1)]
def b24_brolly(t, a, b, d, y=3.35, z=.62): return [(0, (a, y, z)), (t, (b, y, z), d, .035)]
b24_S = dict(hip=(0, 0, .15), feet=two((.24, -.10, .02), (.28, .12, .03)), el=[(-.2, 1, -.2)] * 2)
POSES_15_ = dict(
    b24_floor0=Q("sitfloor", lean=.06, curl=.9, nod=.30, hands=two((.30, .16, .48), (.24, -.17, .44)), brow=1.1, wide=.8),
    b24_floor1=Q("sitfloor", lean=.14, curl=1.3, nod=.52, hands=two((.30, .16, .45), (.22, -.18, .40)), brow=1.2, wide=.6),
    b24_floor2=Q("sitfloor", lean=.20, curl=1.5, nod=.66, hands=two((.31, .16, .42), (.10, -.28, .10)), brow=1.3, wide=.45),
    b24_perch0=P_(**b24_S, lean=.04, curl=.4, nod=.15, hands=sym(.24, .28, .28)),
    b24_perch1=P_(**b24_S, lean=.32, curl=.9, nod=.20, hands=sym(.32, .28, .28)),
    b24_perch2=P_(**b24_S, lean=.50, curl=1.1, nod=.15, hands=sym(.38, .28, .28)),
    b24_reach=P_(hip=(-.14, 0, .68), lean=.80, curl=.8, nod=.20, hands=two((.14, .20, .58), (.38, -.12, .52)), feet=A.APART, brow=1.),
    b24_down=P_(hip=(-.20, 0, .63), lean=.98, curl=.9, nod=.05, hands=two((.14, .20, .52), (.41, -.11, .265)), feet=A.APART, brow=1.),
    b24_tug=P_(hip=(-.20, 0, .66), lean=.96, curl=1.0, nod=.22, hands=two((.14, .20, .54), (.41, -.12, .30)), feet=A.APART, brow=1.2),
    b24_carry=P_(hip=(-.03, 0, .845), lean=.24, curl=1.3, nod=.36, hands=two((.02, .19, .75), (.25, -.22, .97)), brow=1.),
    b24_rim=P_(**{**_OV, "lean": .15, "nod": .40, "hands": two((-.03, .20, .79), (.52, -.06, 1.16))}))
b24_BURST = 1.55
# ---- b30
b30_SLOW = [(.27, 1.37, .25)]
def b30_at(x): return round((x + 17.) / 4.9, 3)
def b30_fires(X, y=-.95):
    """one light after the other wakes up on the wet road when he runs through it, and stays"""
    return [q for i, x in enumerate(X) for q in (
        dict(k="halo", t=b30_at(x), at=(x, y, -.62), dz=0., r=1.9, a=1., col="#ffae3a", dur=.35),
        dict(k="embers", t=b30_at(x), at=(x, y, 0), box=(1.1, .5, 1.5), n=16, col="#ffc45a"),
        dict(k="halo", t=b30_at(x) + .10, at=(x, .7, .5), dz=0., r=2.2, a=.42, col="#ff9e36", dur=.6),
        dict(k="wave", t=b30_at(x), at=(x, y, 0), size=.9, dur=.7),
        dict(k="spray", t=b30_at(x), at=(x, -1.2, 0), size=.65, n=46, lean=(-.24, -.05), dur=.6, seed=i * 11, sheet="#c89a58"),
        dict(k="sparks", t=b30_at(x) + .04, at=(x, y, .1), n=18, size=.8, col="#ffd27a"))]
def b30_heads(L):
    """the lamps themselves flare up: (x, y, second)"""
    return [q for x, y, t in L for q in (dict(k="halo", t=t, at=(x, y, 3.63), dz=0., r=2.3, a=.95, col="#ffbe55", dur=.4), dict(k="star", t=t, at=(x, y, 3.6), size=1.1, dur=.25, col="#ffe2a0"), dict(k="sparks", t=t, at=(x, y, 3.6), n=26, size=1.1, col="#ffd27a"))]
b30_FEET = two((.62, .13, .34), (.24, -.15, .02))
b30_FEET2 = two((.18, .15, .02), (.66, -.13, .44))
b30_busy = SMO.BUSY.add("b30_grab")
POSES_16_ = dict(
    b30_grab=P_(hip=(.04, 0, .87), lean=.30, curl=.20, nod=-.16, hands=two((.80, .16, 1.10), (.74, -.26, .94)), brow=-.5, wide=1.2),
    b30_slip=P_(hip=(-.12, .02, .74), lean=-.58, curl=.35, nod=.18, side=.14, hands=two((.10, .52, 1.72), (-.34, -.44, 1.02)), feet=b30_FEET, brow=1.2, wide=1.4),
    b30_slip2=P_(hip=(-.16, -.03, .70), lean=-.42, curl=.45, nod=.20, side=-.18, hands=two((-.30, .48, 1.00), (.16, -.50, 1.70)), feet=b30_FEET2, brow=1.3, wide=1.4),
    b30_save=P_(hip=(.02, 0, .74), lean=.72, curl=.35, nod=-.20, side=.10, hands=two((.44, .44, .66), (.10, -.54, .98)), feet=A.STEP, brow=1.1, wide=1.3))
# ---- b8
b8_BED = (2.14, 1.25, -90)
b8_L = {**_LIE, "hands": sym(.02, .17, .12), "feet": two((.80, .09, .02), (.80, -.20, .0))}
b8_RAIL = dict(hands=two((.24, -.32, 1.12), (.02, -.32, .99)), yaw=.40, brow=1.1)
POSES_17_ = dict(
    # one foot against the whole bed
    b8_under=P_(**{**b8_L, "wide": .08}, yaw=.55, nod=.12),
    b8_heard=P_(**{**b8_L, "wide": .35, "brow": .3}, yaw=-.55, nod=.18),
    b8_out=P_(**{**b8_L, "wide": .7, "brow": .7, "hip": (0, -.10, .13), "feet": two((.78, .06, .02), (.34, -.78, -.36))}, yaw=-.55, nod=.22),
    b8_toes=P_(**{**b8_L, "wide": 1.1, "brow": 1.2, "hip": (0, -.10, .13), "feet": two((.78, .06, .02), (.32, -.71, -.42)), "toe": (0, -.30)}, yaw=-.55, nod=.24),
    b8_in=P_(**{**b8_L, "wide": .06, "brow": 1.2, "curl": .3}, yaw=.20, nod=.30),
    b8_floor=P_(**{**b8_L, "wide": .8, "brow": .8, "hip": (0, -.10, .13), "feet": two((.78, .06, .02), (.32, -.70, -.44))}, yaw=-.55, nod=.26),
    # backwards down the stairs: one foot feels for the step below, the weight follows, the other foot comes after
    b8_hold=P_(hip=(-.03, 0, .875), lean=.14, curl=.5, nod=.26, feet=two((.02, .10, 0), (.0, -.10, 0)), **b8_RAIL),
    b8_feel=P_(hip=(-.05, 0, .76), lean=.26, curl=.6, nod=.40, side=.04, feet=two((.02, .10, 0), (-.28, -.10, 0)), **b8_RAIL),
    b8_down=P_(hip=(.02, 0, .80), lean=.24, curl=.7, nod=.30, side=-.04, feet=two((.30, .10, 0), (.0, -.10, 0)), **b8_RAIL),
    b8_legs=P_(hip=(-.04, .02, .83), lean=.24, curl=.9, nod=.34, feet=two((.02, .10, 0), (.0, -.10, 0)), **b8_RAIL),
    b8_legs2=P_(hip=(-.02, -.02, .805), lean=.25, curl=.9, nod=.35, feet=two((.02, .10, 0), (.0, -.10, 0)), **b8_RAIL),
    b8_give=P_(hip=(-.10, .02, .69), lean=.40, curl=1.0, nod=.10, side=.03, feet=two((.02, .10, 0), (.0, -.10, 0)), **b8_RAIL),      # the knees give way, the rail holds him
    # between warm and cold
    b8_cold=P_(hip=(-.01, 0, .905), lean=.03, curl=.7, nod=.04, brow=.9, hands=two((.24, -.06, 1.12), (.24, .06, 1.06)), el=[(.15, .9, -.5)] * 2, feet=A.APART),
    b8_cold2=P_(hip=(-.01, 0, .895), lean=.05, curl=.95, nod=.08, brow=1.1, hands=two((.24, -.09, 1.15), (.24, .09, 1.09)), el=[(.15, .9, -.5)] * 2, feet=A.APART),
    b8_back=P_(hip=(-.02, 0, .905), lean=.0, curl=.5, tw=-.60, yaw=-1.15, nod=.10, brow=1.1, wide=1.15, hands=two((.24, -.04, 1.08), (.20, .02, 1.02)), el=[(.15, .9, -.5)] * 2, feet=A.APART),
    b8_want=P_(hip=(-.05, -.02, .895), lean=-.05, curl=.7, tw=-.72, yaw=-1.20, nod=.20, tilt=.08, brow=1.3, wide=1.2, hands=two((.20, .04, 1.02), (.12, -.38, 1.02)), feet=A.APART),
    b8_offer=P_(hip=(.03, 0, .885), lean=.16, curl=.3, nod=.10, tilt=.18, hands=two((.10, .20, .84), (.52, -.12, 1.14)), feet=A.APART),
    b8_offer2=P_(hip=(.03, 0, .885), lean=.18, curl=.3, nod=.06, tilt=-.12, hands=two((.10, .20, .84), (.54, -.12, 1.22)), feet=A.APART))
# ---- b5
def b5_rain(front=150, back=110): return [rain(n=front, at=(0, 4.1, 0)), rain(n=back, at=(0, -6.9, 0), seed=5)]
def b5_drop(x, y, land, high, fall=.42, size=.36): return dict(k="bead", at=(x, y, .01), land=land, fall=fall, high=high, size=size)
def b5_with(who, keys, why, hand=.35):
    """a path of the camera that counts from the ground under somebody: keys like travel()"""
    q = travel(keys, why)["fn"]
    def f(c, t): x, y, z, k = c["where"](who, t); o = Vector((x, y, z)); p, a, l, r = q(c, t); return o + p, o + a, l, r
    return dict(move="travel", why=why, fn=f, hand=hand)
b5_V, b5_B = 13.4, -11.6
b5_wheel = lambda x: round((x + 2.5 - b5_B) / b5_V, 3)
b5_wave = [dict(k="spray", t=b5_wheel(x) + .02 * (i % 2), at=(x, .62 - .08 * (i % 3), 0), size=2.0 + .35 * (i % 2), n=80, dur=1.05, lean=(.16, -1.45), col="#cfe0ff", sheet="#a9c4f0", seed=i * 17) for i, x in enumerate((-2.4, -1.8, -1.2, -.6, 0., .6, 1.2, 1.8, 2.4))]
b5_HIT = 1.50
b5_T0 = -.85
b5_run = [(b5_T0, "b5_wild", -15.0, -1.2, 0), (b5_T0 + .05, "stand", 18.6, -1.2, 0, 5.60)]
def b5_lands(keys):
    """[(second, x, y, foot), ...] every step of a run, worked out by the same machine that moves him"""
    a = SMO.Actor([(k[0], "stand", *k[2:]) for k in keys], lambda t: 1., None, 1.08); return sorted({(round(c[1], 3), round(c[0][0] + .06, 3), round(c[0][1], 3), f) for i in a.W for f in (0, 1) for c in a.contacts(i, f)[1:]})
b5_S_ = b5_lands(b5_run)
b5_PUD = [(-8.2, 1.15), (0., 1.1), (8.4, 1.15)]
def b5_water(S, t1):
    """small water at every step, a real splash where he hits a puddle"""
    o = []
    for i, (t, x, y, f) in enumerate(S):
        if not 0 <= t < t1: continue
        big = any(abs(x - a) < r * .85 for a, r in b5_PUD); o.append(dict(k="spray", t=t, at=(x, y, 0.), size=1.15 if big else .5, n=90 if big else 30, lean=(-.24, -.06), col="#cfe0ff", sheet="#a9c4f0", dur=.62 if big else .45, seed=i * 13))
    return o
b5_w = lambda h1, h2, **k: P_(**{**dict(hip=(.02, 0, .90), lean=-.12, curl=-.3, nod=-.06, brow=1., wide=1.35, hands=two(h1, h2)), **k})
b5_busy = SMO.BUSY.add("b5_wild")
b5_mir = lambda h, f: h if f else [(q[0], -q[1], q[2]) for q in h[::-1]]
def b5_arms(f, u):
    """arms at the landing of foot f (0 left, 1 right). u = 0: a hard sprint, the other arm in front; u = 1: both arms fly round, he can hardly stay on his feet"""
    h = [tuple(mix(a, b, u) for a, b in zip(p, q)) for p, q in zip(b5_mir([(.42, .14, 1.32), (-.36, -.24, 1.02)], f), b5_mir([(.30, .44, 1.74), (-.30, -.50, 1.30)], f))]; s = 1 if f else -1
    return P_(hip=(.02, 0, .90), lean=mix(.02, -.13, u), curl=mix(.1, -.35, u), nod=-.06, side=-.08 * s * u, tilt=.09 * s * u, brow=mix(.4, 1.1, u), wide=mix(1., 1.4, u), hands=h, el=[tuple(mix(a, b, u) for a, b in zip((-.75, .22, -.95), (-.25, .9, -.4)))] * 2)
b5_clip = A.CLIPS.update(b5_wild=("once", 6., [(0, b5_arms(1, 0.), "s")] + [(round(t - b5_T0, 3), b5_arms(f, ss((t - 1.05) / .9)), "s") for t, x, y, f in b5_S_ if t > b5_T0 + .1 and t < 4.6]))
b5_lap = two((.32, .11, .70), (.32, -.11, .70))
POSES_18_ = dict(
    # the bench: he has just dropped onto it, hopes for one second, gets the water
    b5_plump=Q("sitslump", hip=(0, 0, .545), lean=.46, nod=.40, hands=b5_lap),
    b5_hope=Q("sit", hip=(.03, 0, .565), lean=.16, nod=-.04, brow=.7, wide=1.25, hands=b5_lap),
    b5_hit=Q("sit", hip=(-.02, 0, .555), lean=.02, curl=1.3, nod=.30, brow=1.2, wide=.10, hands=b5_lap),
    b5_soak=Q("sit", hip=(0, 0, .555), lean=.16, curl=1.0, nod=.16, brow=.9, wide=.75, hands=b5_lap),
    b5_show=Q("sit", lean=.06, yaw=.45, tilt=.06, hands=two((.34, .44, 1.14), (.30, -.13, .70))),
    b5_showwet=Q("sit", lean=.02, curl=.6, nod=.10, wide=.12, hands=two((.34, .42, 1.10), (.30, -.13, .70))),
    b5_showstill=Q("sit", lean=.03, curl=.3, nod=.02, wide=.9, hands=two((.34, .42, 1.09), (.30, -.13, .70))),
    # he sees the hill: the back becomes long, the head goes back
    b5_half=Q("sit", lean=.22, curl=.8, nod=.12, hands=b5_lap),
    b5_see=Q("sit", hip=(.02, 0, .57), lean=-.03, curl=-.6, nod=-.28, brow=.5, wide=1.3, hands=sym(.27, .15, .70)),
    # getting up: weight over the feet, hands push on the knees
    b5_lean=Q("sit", hip=(.12, 0, .575), lean=.74, curl=.3, nod=-.35, hands=sym(.44, .14, .60)),
    b5_push=P_(hip=(-.12, 0, .72), lean=.62, curl=.3, nod=-.30, hands=sym(.10, .15, .56), feet=sym(-.03, .11, 0)),
    b5_tall=P_(hip=(0, 0, .925), lean=-.06, curl=-.55, nod=-.10, hands=sym(.02, .23, .81), feet=sym(-.03, .11, 0)),
    # the shadow reaches over to the empty half of the bench
    b5_pat0=Q("sit", lean=.08, side=-.12, yaw=-.55, hands=two((.28, .14, .70), (.24, -.62, .98))),
    b5_pat1=Q("sit", lean=.12, side=-.36, yaw=-.55, nod=.10, hands=two((.30, .10, .71), (.20, -.84, .575))),
    b5_pat2=Q("sit", lean=.14, curl=.6, side=-.34, yaw=-.55, nod=.26, hands=two((.30, .10, .71), (.20, -.84, .57))),
    b5_sink=Q("sit", hip=(0, 0, .55), lean=.18, curl=1.1, nod=.16))
b5_dusk = [dict(k="halo", t=-3, dur=.1, at=(6, 104, 44), dz=0, r=120, a=.80, col="#c47a96"), dict(k="halo", t=-3, dur=.1, at=(6, 102, 34), dz=0, r=66, a=.90, col="#f0a480")]
b5_S, b5_Y = SEATS["shadow"], SEATS["him"]
# ---- b27
b27_SLOW = .5
b27_LOOSE = GRIP @ TR((.02, 0, -.05)) @ RY(.25)
POSES_19_ = dict(
    # the hand closes, the shoes come up over the rim and to the chest
    b27_snap=P_(hip=(-.02, 0, .865), lean=.13, curl=.7, nod=.46, brow=.9, wide=1.2, hands=two((.06, .22, .86), (.52, -.09, 1.07)), feet=_F, el=_EL),
    b27_lift=P_(hip=(-.05, 0, .885), lean=-.03, curl=.1, nod=.26, brow=.8, wide=1.2, hands=two((.24, .16, .98), (.46, -.07, 1.40)), feet=_F),
    b27_chest=P_(hip=(-.02, 0, .875), lean=.05, curl=.8, nod=.42, brow=.7, hands=two((.30, .02, 1.00), (.22, -.04, 1.29)), feet=_F),
    b27_keep=P_(hip=(-.01, 0, .89), lean=.02, curl=.55, nod=.36, tilt=.08, brow=.5, wide=.8, hands=two((.25, .02, 1.03), (.18, -.04, 1.32)), feet=_F))
# ---- b14
b14_busy = SMO.BUSY.add("b14_look")
b14_Y = (.45, -.1, 0)
b14_F = (1.52, -.06, 180)
b14_X, b14_V = -12.6, 2.9
def b14_float(dur, back, y, h):
    return [(round(i / 30, 4), up(b14_X + b14_V * i / 30 - back, y, h + .05 * math.sin(i / 30 * 2.1))) for i in range(int(dur * 30) + 2)]
b14_rail = dict(feet=two((.60, .10, .93), (-.14, -.10, 0)), toe=(-.5, 0))
b14_L = dict(hip=(-.03, 0, .87), lean=.12, curl=.3, nod=.08, hands=two((.05, .20, .80), (.36, -.06, .98)), feet=A.APART)
b14_H = dict(hip=(.03, 0, .90), lean=.04, curl=-.2, nod=-.16, hands=two((.02, .24, .84), (.47, .01, 1.46)), feet=A.APART, brow=.4, wide=1.1)
POSES_20_ = dict(
    b14_low=P_(**b14_L, yaw=-.45), b14_lowf=P_(**b14_L, yaw=.45), b14_high=P_(**b14_H, yaw=-.45), b14_highf=P_(**b14_H, yaw=.45),
    b14_seatlow=P_(**_SEAT, lean=.10, curl=.3, nod=.02, hands=two((.28, .14, .72), (.34, -.16, .84))),
    b14_seathigh=P_(**_SEAT, lean=-.04, nod=-.14, hands=two((.28, .14, .72), (.26, -.24, 1.42))),
    b14_sit=P_(**{**_LIE, "lean": -.30, "curl": .5, "wide": .6, "brow": 1.}, yaw=.25, nod=.10, hands=sym(-.28, .24, .10)),
    b14_look=P_(lean=.02, curl=-.2, nod=.06, yaw=-.55, hands=two((.06, .20, .80), (-.02, -.21, .81))),
    b14_tall=P_(**b14_rail, hip=(-.07, 0, .89), lean=-.02, curl=-.2, nod=-.04, yaw=-.30, hands=sym(.10, .17, 1.00)),
    b14_bow=P_(**b14_rail, hip=(-.09, 0, .875), lean=.42, curl=.5, nod=.02, yaw=-.35, hands=sym(.38, .11, 1.06)),
    b14_deep=P_(**b14_rail, hip=(-.12, 0, .86), lean=.72, curl=.7, nod=.06, yaw=-.35, hands=sym(.55, .08, 1.02), wide=.8),
    b14_deep2=P_(**b14_rail, hip=(-.12, 0, .855), lean=.80, curl=.8, nod=.10, yaw=-.35, hands=sym(.58, .08, 1.01), wide=.7))
# ---- b18
b18_L = {**_LIE, "wide": 1.15, "brow": .6}
POSES_21_ = dict(
    # dinner: the phone in the left hand, the fork stops halfway and is forgotten
    b18_bite=Q("sit", lean=.14, curl=.6, nod=.22, brow=.3, hands=two((.36, .10, .98), (.40, -.18, 1.02))),
    b18_forget=Q("sit", lean=.20, curl=1.0, nod=.50, brow=.7, wide=1.2, hands=two((.37, .08, .97), (.42, -.22, .92))),
    # three o'clock: the phone over the face, the arm gets heavy, the phone falls on the nose
    b18_night=P_(**b18_L, yaw=.05, nod=.34, hands=two((-.54, .06, .68), (-.02, -.19, .14))),
    b18_nightlow=P_(**{**b18_L, "wide": .35, "brow": .2}, yaw=.10, nod=.28, hands=two((-.56, .08, .60), (-.02, -.19, .14))),
    b18_wide=P_(**{**b18_L, "wide": 1.35, "brow": 1.2}, yaw=.0, nod=.38, hands=two((-.53, .05, .70), (-.02, -.19, .14))),
    b18_bonk=P_(**{**b18_L, "wide": .3, "brow": 1.3}, yaw=-.06, nod=.16, hands=two((-.42, .30, .60), (-.16, -.30, .36))),
    b18_fetch=P_(**{**b18_L, "wide": .7, "brow": 1.}, yaw=.0, nod=.20, hands=two((-.62, .12, .50), (-.04, -.20, .16))),
    # the friends: one looks at the free seat, one wins
    b18_win=P_(**_SEAT, lean=-.10, curl=-.3, nod=-.12, brow=.5, hands=two((.30, .13, .82), (.08, -.24, 1.62))),
    b18_nudge=P_(**_SEAT, lean=.10, curl=.4, side=.10, nod=.10, hands=two((.24, .44, .72), (.34, -.08, .82))),
    # his phone rings: he sees the friends, he sees the number
    b18_see=P_(**_BED, lean=.10, curl=.5, tw=-.12, yaw=-.30, nod=.18, brow=.8, wide=1.2, hands=two((.24, .15, .72), (.26, -.17, .73))),
    b18_over=P_(**_BED, lean=.30, curl=.5, tw=-.36, yaw=-.10, nod=.16, brow=.9, wide=1.1, hands=two((.24, .15, .72), (.52, -.44, .98))),
    b18_doubt=P_(**_BED, lean=.26, curl=.6, tw=-.32, yaw=-.22, nod=.12, tilt=.10, brow=1.1, wide=1.1, hands=two((.24, .15, .72), (.48, -.42, 1.02))),
    b18_mute=P_(**_BED, lean=.42, curl=.5, tw=-.40, yaw=-.02, nod=.16, brow=.4, wide=.7, hands=two((.24, .15, .72), (.58, -.48, .82))),
    b18_glad=P_(**_BED, lean=.14, curl=.5, tw=-.12, yaw=-.26, nod=.14, tilt=-.08, brow=.1, wide=.8, hands=two((.26, .13, .73), (.28, -.13, .75))),
    # the shadow and its cloth: small loving circles on the gold
    b18_rubup=P_(hip=(.0, .02, .90), lean=.14, curl=.4, nod=.10, tilt=.10, hands=two((.04, .24, .84), (.54, -.02, 1.16)), feet=A.STEP),
    b18_rubdown=P_(hip=(-.04, -.01, .84), lean=.26, curl=.6, nod=.16, tilt=.04, hands=two((.06, .25, .80), (.55, -.10, .94)), feet=A.STEP),
    b18_rubside=P_(hip=(-.02, .02, .87), lean=.20, curl=.5, nod=.12, tilt=-.06, hands=two((.05, .24, .82), (.55, .08, 1.06)), feet=A.STEP),
    b18_adore=P_(hip=(-.05, 0, .90), lean=.04, curl=.2, nod=.10, yaw=-.80, tilt=.20, hands=two((.14, .14, .98), (.30, -.10, 1.02)), feet=A.STEP),
    b18_dab=P_(hip=(-.01, .02, .88), lean=.20, curl=.4, nod=.14, yaw=-.60, tilt=.18, hands=two((.12, .16, .94), (.55, .02, 1.12)), feet=A.STEP))
b18_UP = TR((-.10, 0, .02)) @ RX(-.55) @ RY(-1.30)
fx_UP = TR((-.10, 0, .02)) @ RX(-1.10) @ RY(-1.30)      # turned so far that we can read it too
b18_NOSE = TR((.205, .0, -.06)) @ RY(.06)
b18_S = (-2.45, .48, 25)
def b18_ring(t0, t1, x=1.20, y=1.20, z=.60, d=50):
    """the phone hums on the wood in bursts: small steps to and fro"""
    K, i, t = [(0, (x, y, z, d))], 0, t0
    while t < t1:
        on = (t - t0) % 1.0 < .62; s = (-1) ** i if on else 0; K.append((round(t, 3), (x + .007 * s, y, z + (.006 if s > 0 else 0), d + 5 * s), .05)); i += 1; t += .07
    return K + [(round(t1, 3), (x, y, z, d), .05)]
def b18_walk(c, t):
    """from behind the shadow, in front of the number, to the smile over the gold"""
    e = ss(t / 3.9); a = math.radians(mix(-46, 50, e)); r = mix(3.5, 2.5, e); o = Vector((-1.62, .62, 1.22)).lerp(Vector((-2.12, .55, 1.74)), e)
    return o + Vector((math.sin(a) * r, -math.cos(a) * r, .10)), o, 36, 0.
# ---- b6
b6_HEAD = (-.79, .96, HILL(0, 1.4) + 2.25)
def b6_steps(t0, T, x0, x1, y=0.):
    """[(second, x, y), ...] of the landings of one run on the hill"""
    D = x1 - x0; v = D / T; N = max(1, round(D / max(.78, min(1.34, v * .335)))); L = D / N; w = D / (T - .32)
    return [(round(t0 + .15 + (j - .24) * L / w, 3), x0 + j * L, y + .055 * (1 if j % 2 == 0 else -1)) for j in range(1, N) if t0 + .15 + (j - .24) * L / w > 0]
def b6_water(S, size=.5, n=36): return [dict(k="spray", t=t, at=up(x, y), size=size, n=n, lean=(-.22, -.05), col="#cfe0ff", sheet="#a9c4f0", dur=.5, seed=i * 13) for i, (t, x, y) in enumerate(S)]
def b6_with(who, keys, why, hand=.35):
    """a path of the camera that counts from the ground under somebody: keys like travel()"""
    q = travel(keys, why)["fn"]
    def f(c, t): x, y, z, k = c["where"](who, t); o = Vector((x, y, z)); p, a, l, r = q(c, t); return o + p, o + a, l, r
    return dict(move="travel", why=why, fn=f, hand=hand)
b6_gr = two((1.06, .30, .04), _GR)
POSES_22_ = dict(
    b6_bent=P_(hip=(-.05, 0, .86), lean=.36, curl=.6, nod=-.02, hands=sym(.16, .20, .80), brow=1., wide=1.),
    # he runs out of breath: hands on the knees, back up and down, then on
    b6_knees=P_(hip=(-.14, 0, .76), lean=.82, curl=.7, nod=-.06, hands=two((.20, .15, .50), (.24, -.15, .50)), feet=A.STEP, brow=1.3, wide=.7),
    b6_knees2=P_(hip=(-.14, 0, .79), lean=.66, curl=.4, nod=-.30, hands=two((.20, .15, .51), (.24, -.15, .51)), feet=A.STEP, brow=1.2, wide=1.2),
    b6_heavy=P_(hip=(-.10, .02, .80), lean=.52, curl=.9, side=.07, nod=-.10, hands=two((.24, .22, .60), (.08, -.24, .62)), brow=1.3, wide=.9),
    # on the ground
    b6_bounce=Q(A.DOWN, hip=(.58, 0, .19), curl=-.5, nod=.05, yaw=-.70, feet=two((-.18, .10, .24), (-.20, -.10, .30)), hands=b6_gr, brow=1.4, wide=.5),
    b6_heave=Q(A.DOWN, hip=(.61, 0, .165), nod=-.12, yaw=-1.15, curl=.1, hands=b6_gr, brow=1.2, wide=.7),
    b6_try=Q(A.DOWN, hip=(.56, 0, .15), lean=1.18, nod=-.50, yaw=-.35, curl=-.5, hands=two((.98, .30, .04), (1.00, -.30, .04)), brow=1.3, wide=1.4),
    b6_drop=Q(A.DOWN, hip=(.62, 0, .13), nod=.10, yaw=-.60, curl=.3, hands=b6_gr, brow=1.4, wide=.25),
    # on his back: big breath in, long breath out
    b6_in=P_(hip=(0, 0, .15), lean=-1.42, feet=_BK["feet"], hands=two((-.20, .43, .06), (-.24, -.41, .06)), yaw=.10, nod=-.15, curl=-.85, brow=1., wide=1.3),
    b6_out=P_(hip=(0, 0, .125), lean=-1.50, feet=_BK["feet"], hands=two((-.10, .35, .06), (-.16, -.33, .06)), yaw=.24, nod=.16, curl=.55, brow=.8, wide=.7))
# ---- b29
b29_STEP = (-3.50, 2.80, -90)
b29_DROP = (-3.42, 2.40, .13)
def b29_z(t): return b29_DROP[2] + .03 + 2.32 * (1 - min(1., max(0., (t + .05) / 2.58)) ** 1.7)
def b29_with(c, t):
    """the camera sinks together with the drop: past his face, past his hands, down to the shoes"""
    z = b29_z(t); e = min(1., max(0., t / 2.4)); e = e * e * (3 - 2 * e); return Vector((-3.72 + .10 * e, 1.42 + .06 * e, .20 + (z - .20) * .93)), Vector((-3.46, 2.40, z - .10 * (1 - e) - .02 * e)), 34., 0.
def b29_drip(x, *T): return [dict(k="bead", at=(x, 2.40, .13), size=.42, high=2.35, land=t, fall=.75) for t in T]
POSES_23_ = dict(
    # the knot: he gathers strength over the shoe, pulls, and sits up
    b29_dip=Q("sit", hip=(0, 0, .605), lean=.93, curl=.9, nod=.16, yaw=.25, hands=two((.53, .155, .29), (.53, .045, .29))),
    b29_look=Q("sit", hip=(0, 0, .605), lean=.50, curl=.0, nod=-.26, yaw=.10, brow=-.25, hands=two((.50, .20, .56), (.50, -.12, .56))),
    b29_bend=P_(hip=(-.16, 0, .72), lean=.74, curl=.6, nod=-.05, hands=two((.10, .24, .66), (.14, -.24, .64)), feet=A.APART),
    b29_ear=P_(hip=(-.12, 0, .69), lean=.90, curl=.6, nod=-.10, tilt=.16, hands=two((.16, .26, .60), (.20, -.26, .58)), feet=A.APART),
    b29_jolt=P_(hip=(-.14, 0, .72), lean=.18, curl=.9, nod=.10, brow=1.2, wide=1.3, hands=two((.26, .20, 1.00), (.24, -.20, .98)), feet=A.APART),
    b29_back=P_(hip=(-.08, 0, .77), lean=.12, curl=1.0, nod=.14, brow=1.2, hands=two((.22, .10, .98), (.20, -.10, .94)), feet=A.APART),
    # at the house door: phone away, hand on the knob, push
    b29_phone=P_(hip=(0, 0, .885), lean=.02, curl=.1, nod=.0, hands=two((.30, .10, 1.13), (.04, -.21, .80)), feet=A.APART),
    b29_tuck=P_(hip=(-.01, .01, .885), lean=.05, curl=.3, nod=.02, hands=two((.155, .055, .985), (.06, -.21, .82)), feet=A.APART),
    b29_knob=P_(hip=(.02, 0, .875), lean=.08, curl=.1, nod=-.02, hands=two((.06, .20, .80), (.50, -.36, 1.04)), feet=A.STEP),
    b29_push=P_(hip=(.08, 0, .85), lean=.20, curl=.1, nod=-.10, hands=two((-.04, .22, .84), (.64, -.28, 1.08)), feet=A.STEP),
    b29_open=P_(hip=(.04, 0, .895), lean=-.02, curl=-.4, nod=-.10, brow=-.1, hands=two((.02, .22, .80), (.30, -.27, .92)), feet=A.STEP),
    # one breath
    b29_wait=P_(hip=(0, 0, .90), lean=.02, curl=.35, nod=.12, brow=.2, hands=sym(.05, .21, .81), feet=A.APART),
    b29_in=P_(hip=(-.01, 0, .945), lean=-.10, curl=-.8, nod=-.14, brow=.1, wide=.12, hands=sym(.0, .29, .89), feet=A.APART),
    b29_out=P_(hip=(0, 0, .875), lean=.05, curl=.55, nod=.08, brow=-.05, wide=.5, hands=sym(.07, .20, .75), feet=A.APART),
    b29_calm=P_(hip=(0, 0, .885), lean=.0, curl=.15, nod=-.08, brow=-.25, wide=1., hands=sym(.05, .20, .77), feet=A.APART),
    b29_ready=P_(hip=(.05, 0, .80), lean=.22, curl=.3, nod=-.10, brow=-.4, hands=two((.24, .19, 1.02), (-.12, -.22, .92)), feet=two((.10, .10, 0), (-.16, -.10, .03)), toe=(0, .55)))
# ---- b34
b34_G = (-1.03, -.72, 90)
def b34_gold(n, t0, t1, seed=5, r=3.4, a=.62):
    """the city catches the sun: soft gold lights over its houses, the far ones first, then nearer and nearer to us"""
    R = random.Random(seed); O = []
    for i in range(n):
        u = i / max(1, n - 1); y = mix(135., 48., u ** .8)
        O.append(dict(k="halo", t=round(mix(t0, t1, u), 3), at=(clamp(R.uniform(-.44, .46) * y, -46., 46.), y, mix(-19., -22., u)), dz=0., r=r * R.uniform(.7, 1.3) * mix(1.7, 1., u), a=a, col="#ffab38", dur=.9))
    return O
def b34_wash(t0, t1):
    """behind the single lights the whole district turns warm, row after row"""
    return [dict(k="halo", t=round(mix(t0, t1, i / 6), 3), at=((-22., 24., 0., -34., 32., -12., 18.)[i], 130. - 13. * i, -23.), dz=0., r=30. - 1.6 * i, a=.50, col="#ff9a2e", dur=1.6) for i in range(7)]
def b34_sun(t, d): return [dict(k="halo", t=t, at=(26., 165., 8.), dz=0., r=44., a=.62, col="#ffd078", dur=d), dict(k="halo", t=t, at=(26., 164., 8.), dz=0., r=15., a=.95, col="#fff3c4", dur=d)]
def b34_bird(x, y, z, vx, vz, size, ph=0., T0=0.):
    """a small dark bird far out over the city: it sinks and climbs with every beat of its wings, then glides"""
    T = [(i * .28, i) for i in range(30)]; beat = lambda i: (1. if i % 2 else .62) if (i + int(ph)) % 10 < 6 else .80
    return dict(t="~", at=[(t, (x + vx * (t - T0), y, z + vz * t + .10 * math.sin(i * 1.3 + ph))) for t, i in T], size=[(t, .30 * size * beat(i)) for t, i in T], grey=1, lum=.03, light=0.)
b34_wind = dict(k="leaves", n=16)
POSES_24_ = dict(
    b34_puff=P_(hip=(-.05, 0, .80), lean=.62, curl=.9, nod=-.05, hands=two((.24, .17, .50), (.24, -.17, .50)), feet=A.APART, brow=1.1, wide=.8),
    b34_puff2=P_(hip=(-.05, 0, .77), lean=.74, curl=1.3, nod=.20, hands=two((.24, .17, .48), (.24, -.17, .48)), feet=A.APART, brow=1.1, wide=.6),
    b34_ask=P_(hip=(-.02, 0, .86), lean=.08, curl=.2, nod=-.45, yaw=.30, hands=sym(.16, .20, .84), feet=A.APART, brow=1.2, wide=1.2),
    b34_plop=P_(hip=(-.05, 0, .15), feet=two((.44, .14, 0), (.40, -.15, 0)), hands=two((-.24, .22, .06), (-.24, -.22, .06)), lean=-.16, curl=.3, nod=-.10, brow=.6),
    b34_rest=P_(hip=(-.05, 0, .15), feet=two((.40, .12, 0), (.36, -.13, 0)), hands=two((.28, .10, .42), (.28, -.08, .42)), lean=.14, curl=.8, nod=-.12, brow=.4),
    b34_down=Q("sit", hip=(0, 0, .566), lean=.04, curl=.2, yaw=-1.05, nod=.30, hands=sym(.25, .13, .70)),
    b34_near=Q("sit", hip=(0, 0, .566), lean=-.06, side=-.10, tilt=-.24, nod=-.04, hands=sym(.25, .13, .70)),
    b34_near2=Q("sit", hip=(0, 0, .566), lean=-.08, side=.05, tilt=.12, nod=-.10, hands=sym(.25, .13, .70)))
# ---- b3
b3_SH = (1.74, .62, 215)
b3_GU = (-1.50, 1.42, 165)
b3_TOP = (-2.094, 1.575, 1.31)
b3_heel = lambda a, b, **k: Q("sit", **{**dict(hip=(0, 0, .604), feet=two((.46, .12, .17), (.52, -.06, .19)), toe=(a, b), lean=-.10, hands=sym(-.12, .26, .66), nod=.05), **k})
POSES_25_ = dict(
    b3_rest=b3_heel(-.50, -.50),
    b3_tapa=b3_heel(-.85, -.20, lean=-.14, side=.04, tilt=.08, nod=.0),
    b3_tapb=b3_heel(-.20, -.85, lean=-.08, side=-.04, tilt=-.08, nod=.08),
    b3_stretch=b3_heel(-.70, -.70, lean=-.26, curl=-.4, nod=-.22, hands=two((-.20, .30, .64), (.10, -.52, 1.42))),
    # the towel
    b3_carry=P_(lean=.04, curl=.3, nod=.12, hands=two((.08, .20, .82), (.36, -.14, 1.16)), feet=A.APART),
    b3_swing=P_(hip=(-.04, 0, .89), lean=-.04, curl=.0, nod=.02, tw=-.16, hands=two((.10, .22, .86), (.24, -.24, 1.38)), feet=A.STEP),
    b3_hang=P_(hip=(.03, 0, .89), lean=.20, curl=.2, nod=.02, hands=two((.12, .20, .86), (.60, -.01, 1.34)), feet=A.STEP),
    b3_done=P_(hip=(-.02, 0, .905), lean=.0, curl=.2, nod=.10, tilt=.08, brow=-.1, hands=two((.10, .20, .84), (.28, -.18, 1.12)), feet=A.APART),
    b3_hips=P_(hip=(-.02, .02, .90), lean=-.06, curl=.0, nod=.06, tilt=-.10, side=-.04, brow=-.2, hands=sym(.02, .17, .98), el=[(-.35, 1., 0)] * 2, feet=A.APART),
    # the cup
    b3_cup0=Q("sit", lean=.20, curl=.4, nod=.22, hands=two((.40, .24, .80), (.42, -.34, 1.02))),
    b3_cup1=Q("sit", lean=.46, curl=.4, nod=.22, hands=two((.40, .24, .80), (.64, -.05, 1.02))),
    b3_cup2=Q("sit", lean=.50, curl=.5, nod=.24, hands=two((.40, .24, .80), (.645, -.05, .872))),
    b3_cup3=Q("sit", lean=.42, curl=.6, nod=.26, tilt=.06, hands=two((.40, .24, .80), (.645, -.05, .872))),
    # salad or pizza
    b3_glum=Q("sit", lean=.30, curl=.9, nod=.20, tilt=.16, brow=1.1, wide=.6, hands=two((.36, .13, 1.12), (.46, -.26, .80))),
    b3_poke=Q("sit", lean=.34, curl=.9, nod=.26, tilt=.16, brow=1.2, wide=.5, hands=two((.36, .13, 1.10), (.46, -.17, .90))),
    b3_spot=Q("sit", lean=.14, curl=.1, nod=-.02, tilt=-.06, brow=.6, wide=1.4, hands=two((.34, .22, .80), (.44, -.24, .80))),
    b3_push0=Q("sit", lean=.26, curl=.4, nod=.10, brow=.2, hands=two((.34, .24, .80), (.54, -.25, .84))),
    b3_push1=Q("sit", lean=.34, curl=.4, nod=.06, tw=.16, brow=-.1, hands=two((.24, .30, .80), (.49, .04, .84))),
    b3_grab=Q("sit", lean=.62, curl=.3, nod=.0, brow=.1, wide=1.2, hands=two((.30, .30, .80), (.86, -.03, .80))),
    b3_pull=Q("sit", lean=.16, curl=.4, nod=.18, brow=-.3, wide=1.2, hands=two((.30, .30, .80), (.50, -.10, .80))),
    b3_happy=Q("sit", lean=.26, curl=.6, nod=.20, tilt=-.10, brow=-.4, wide=1.1, hands=two((.36, .24, .82), (.50, -.10, .80))))
# ---- b10
b10_POLE = (-.56, 1.12, 0)
b10_KERB = 1.95
POSES_26_ = dict(
    # up from the shoe that was tied all the time
    b10_peek=P_(**{**_KNE, "hip": (-.05, 0, .49)}, lean=.42, curl=.3, nod=-.22, brow=.6, wide=1.2, hands=two((.33, .18, .30), (.33, .02, .30))),
    b10_press=P_(hip=(.06, 0, .62), lean=.62, curl=.8, nod=-.05, brow=.9, wide=.5, hands=two((.33, .15, .60), (.30, -.02, .60)), feet=two((.27, .11, 0), (-.34, -.11, .02)), toe=(0, .8)),
    b10_up=P_(hip=(-.03, 0, .89), lean=.12, curl=.9, nod=.18, brow=.7, hands=two((.08, .20, .78), (.10, -.21, .76)), feet=A.APART),
    # on his belly: he reaches for the hill, the arm falls, the back pumps
    b10_flat=Q(A.DOWN, hip=(.61, 0, .13), lean=1.54, nod=.02, yaw=-1.10, curl=.0, hands=two((1.06, .32, .04), (1.50, -.27, .05)), **_SA),
    b10_heave=Q(A.DOWN, hip=(.60, 0, .20), lean=1.40, nod=-.06, yaw=-1.10, curl=1.2, hands=two((1.06, .32, .04), (1.50, -.27, .05)), **_SA),
    b10_reach=Q(A.DOWN, hip=(.61, 0, .15), lean=1.16, nod=-.62, yaw=-.30, curl=-.6, hands=two((.98, .32, .04), (1.42, -.24, .62)), **_SA),
    # on his knees: down on the hands, then the air comes out
    b10_sink=P_(hip=(-.16, 0, .43), lean=.92, curl=1.2, nod=.35, brow=1.3, wide=.1, hands=two((.50, .18, .05), (.52, -.18, .05)), feet=sym(-.46, .11, .03), toe=(1.2, 1.2)),
    b10_gasp=P_(hip=(-.10, 0, .49), lean=-.10, curl=-.5, nod=-.42, brow=1.3, wide=.3, hands=sym(.10, .21, .50), feet=sym(-.46, .11, .03), toe=(1.2, 1.2)),
    b10_blow=P_(hip=(-.12, 0, .46), lean=.30, curl=1.1, nod=.18, brow=1.1, wide=.5, hands=sym(.16, .20, .46), feet=sym(-.46, .11, .03), toe=(1.2, 1.2)),
    # hands on his knees, and a gust that pushes him
    b10_gust=P_(hip=(-.16, 0, .84), lean=.22, curl=.9, nod=.30, brow=1.3, wide=.1, hands=two((.14, .18, .60), (.36, -.06, 1.42)), feet=two((.16, .13, 0), (-.30, -.13, 0))),
    # one hand on the pole
    b10_lean=P_(hip=(-.22, .02, .82), lean=.62, curl=1.2, nod=.50, brow=.7, wide=.5, hands=two((.50, .27, 1.12), (.16, -.19, .56)), feet=two((.10, .10, 0), (-.18, -.11, 0))),
    b10_head=P_(hip=(.0, .02, .90), lean=.02, curl=-.3, nod=-.30, brow=.1, wide=1.2, hands=two((.50, .27, 1.24), (.04, -.22, .79)), feet=two((.10, .10, 0), (-.18, -.11, 0))),
    b10_tall=P_(hip=(.02, .01, .925), lean=-.05, curl=-.7, nod=-.38, brow=-.1, wide=1.25, hands=two((.50, .27, 1.28), (.02, -.24, .82)), feet=two((.10, .10, 0), (-.18, -.11, 0))))
# ---- b17
POSES_27_ = dict(
    b17_even=P_(lean=.17, curl=.35, nod=-.02, feet=two((0, .055, 0), (-1.0125, -.055, .07)), toe=(0, .8)),            # eight steps of 1.0125 m: after them he wants to keep up
    b17_spent=P_(hip=(-.02, 0, .88), lean=.28, curl=1.0, nod=.04, brow=1.1, feet=two((0, .055, 0), (-1.34, -.055, .07)), toe=(0, .8)),   # six long steps, then no air is left
    b17_easy=P_(lean=.04, curl=-.35, nod=-.05, feet=two((-1.330, .055, .07), (0, -.055, 0)), toe=(.8, 0)),             # her: thirteen steps of 1.2635 m
    b17_wave=P_(lean=.05, curl=-.35, nod=-.04, hands=two((.36, .30, 1.98), (.06, -.22, .94))),
    b17_slow=P_(hip=(-.02, 0, .895), lean=.12, curl=.9, nod=.20, brow=.9, feet=two((-.56, .085, 0), (.06, -.085, 0))),
    b17_tally1=P_(hip=(-.02, 0, .895), lean=.05, curl=.7, nod=.08, yaw=-.30, brow=.9, wide=1.1, hands=two((.46, -.25, 1.43), (.08, -.22, .82)), feet=A.STEP),
    b17_tally2=P_(hip=(.01, .01, .885), lean=.11, curl=.9, nod=.14, yaw=-.34, tilt=.05, brow=1.2, wide=.9, hands=two((.43, -.27, 1.47), (.12, -.23, .84)), feet=A.STEP),
    b17_warm=P_(hip=(0, 0, .905), lean=-.02, curl=-.1, nod=.06, brow=.2, wide=1.2, hands=two((.32, .10, 1.06), (.08, -.20, .82)), feet=A.APART),
    # work: the hand lies forgotten over the belt while the head sinks, exactly as at dinner afterwards
    b17_work=P_(hip=(0, 0, .90), lean=.08, curl=.5, nod=.20, brow=.3, hands=two((.42, .02, 1.34), (.44, -.27, .98)), feet=A.APART),
    b17_lost=P_(hip=(-.01, 0, .89), lean=.13, curl=.9, nod=.42, brow=.7, wide=1.2, hands=two((.40, .02, 1.31), (.34, -.30, .88)), feet=A.APART))
b17_busy = SMO.BUSY.update({"b17_wave"})
def b17_round(c, t):
    """from his side to over his shoulder: the number near, she far away behind it"""
    x, y, z, k = c["where"]("Y", t); o = Vector((x, y, z)); e = ss((t - 1.5) / 2.9); a = math.radians(mix(-72, -152, e)); r = mix(3.0, 1.70, e)
    return o + Vector((math.cos(a) * r, math.sin(a) * r, mix(1.30, 1.45, e))), o + Vector((.12, 0, 1.28)).lerp(Vector((.925, -.20, 1.75)), e), 40, 0.
# ---- b25
b25_LEFT = GRIP @ TR((0, .115, .03)) @ RZ(.14)
b25_IN = GRIP @ TR((.05, -.105, 0)) @ RZ(-.10) @ (TR((0, 0, -.20)) @ RY(1.0) @ TR((-.05, 0, -.17))).inverted()
def b25_hang(a=0., z=0.): return ("Y", "hangR", TR((.05, -.06, -.05 + z)) @ RZ(1.1) @ RY(a))
b25_SLIP = 3.60
b25_TURN = lambda deg: (-1.85, .33, 1.10, deg)
b25_O = (-1.80, .45, 1.38)
b25_T = Vector((-1.773, .481, 1.067))
b25_C = b25_T + Vector((-.656, -.755, 0)) * .31 + Vector((0, 0, -.02))
b25_D = Vector((-.656, -.755, 0))
def b25_print(*R):
    """the print of his thumb in the tape: thin dark rings, one in the other, each a little off the middle"""
    return [dict(k="ring", t=-1000., dur=1e4, at=tuple(b25_T + b25_D * .036 + Vector((.755 * o, -.656 * o, .013 - o))), size=r / .335, col="#120c0a") for r, o in R]
POSES_28_ = dict(
    b25_open=P_(hip=(-.02, 0, .875), lean=.12, curl=.9, nod=.44, hands=two((-.03, .20, .80), (.52, -.10, 1.07)), feet=_F, el=_EL),
    b25_catch=P_(hip=(-.06, 0, .82), lean=.30, curl=.8, nod=.40, brow=1.3, wide=1.4, hands=two((.16, .26, .92), (.53, -.10, 1.10)), feet=_F, el=_EL),
    b25_hold=P_(hip=(-.03, 0, .86), lean=.18, curl=.9, nod=.42, brow=1., wide=1.1, hands=two((.04, .22, .82), (.52, -.10, 1.12)), feet=_F, el=_EL),
    b25_look=P_(hip=(0, 0, .885), lean=.06, curl=.5, nod=.20, yaw=-.15, brow=.7, wide=1., hands=two((-.02, .20, .80), (.50, -.12, 1.30)), feet=_F),
    b25_look2=P_(hip=(.02, 0, .885), lean=.12, curl=.6, nod=.26, yaw=-.15, tilt=.10, brow=1.2, wide=1.25, hands=two((.02, .20, .82), (.50, -.12, 1.30)), feet=_F))
# ---- b11
b11_EL = [(-.35, 1., 0)] * 2
b11_X = 8.0
b11_DOOR = 11.05
b11_TOAST = dict(toast=[(0, ("Y", "hangR", TR((.03, -.03, .05)) @ RZ(.85)))])
b11_TOASTF = dict(toast=[(0, ("Y", "hangR", TR((.02, 0, .02))))])
b11_in = lambda **k: P_(**{**dict(feet=A.APART), **k})
b11_busy = SMO.BUSY.update({"b11_jog", "b11_atdoor", "b11_step", "b11_munch", "b11_chew", "b11_see", "b11_mine", "b11_huh"})
POSES_29_ = dict(
    # above the lamp: he brakes, then he looks for something and does not know what
    b11_brake=P_(hip=(-.10, 0, .83), lean=-.10, curl=.3, nod=.10, hands=two((.22, .26, .98), (.20, -.28, 1.00)), feet=A.STEP),
    b11_back=P_(lean=-.03, curl=-.1, tw=-.30, yaw=-1.05, nod=.0, brow=.4, wide=1.2, hands=sym(.02, .16, .98), el=b11_EL, feet=A.APART),
    b11_kerb=P_(hip=(-.07, 0, .87), lean=.40, curl=.5, nod=.16, yaw=.25, brow=.5, wide=1.2, hands=sym(.04, .17, .92), el=b11_EL, feet=A.APART),
    b11_other=P_(lean=-.02, curl=-.1, yaw=.95, nod=-.06, tilt=.05, brow=.6, wide=1.2, hands=sym(.02, .16, .98), el=b11_EL, feet=A.APART),
    b11_huh=P_(hip=(-.02, .03, .90), lean=-.07, curl=.1, side=.06, tilt=.24, yaw=-.10, nod=.0, brow=.8, wide=1.1, hands=sym(.02, .16, .98), el=b11_EL, feet=A.APART),
    # beside the bus
    b11_jog=P_(lean=.05, curl=-.2, nod=-.04, brow=-.2, hands=two((-.06, .22, .98), (.50, -.20, 1.20))),
    b11_atdoor=P_(hip=(.0, 0, .89), lean=.06, curl=.1, nod=-.10, brow=-.2, hands=two((.20, .26, 1.00), (.16, -.44, 1.26)), feet=A.APART),
    b11_step=P_(hip=(.10, .02, .90), lean=.20, curl=.1, nod=-.12, brow=-.3, hands=two((.40, .24, 1.20), (.10, -.50, 1.22)), feet=two((-.10, .10, 0), (.46, -.10, .49)), toe=(.4, 0)),
    # in the bus
    b11_munch=b11_in(lean=.02, curl=.2, nod=.10, brow=-.3, wide=.6, hands=two((.06, .22, .84), (.29, -.09, 1.33))),
    b11_chew=b11_in(lean=.0, curl=.1, nod=.0, tilt=.06, brow=-.1, wide=.9, hands=two((.06, .22, .84), (.32, -.30, 1.16))),
    b11_see=b11_in(lean=.10, curl=.2, nod=.12, tilt=-.10, brow=.8, wide=1.3, hands=two((.06, .22, .84), (.32, -.32, 1.10))),
    b11_mine=b11_in(lean=.04, curl=.4, nod=.16, yaw=-.35, tilt=.14, brow=.9, wide=1.1, hands=two((.06, .22, .84), (.32, -.34, 1.16))))
# ---- b26
b26_EYES = (-6., -.1, 1.65)
def b26_along(c, t):
    """goes up the hill beside him, then the camera gets slower and he runs out of the picture"""
    x = c["where"]("Y", t)[0]; b = max(0., t - 2.9); cx = x - .95 * b * b; e = min(1., max(0., (t - .5) / 1.4)); e = e * e * (3 - 2 * e)
    return Vector(up(cx + .75 + .35 * e, -3.0 - .55 * e, .85 + .15 * e)), Vector(up(cx + .22 + .10 * e, .05, .74 + .30 * e)), 36., 0.
def b26_search(c, t):
    """his look goes from the road in front of his feet up to the top, and finds nobody"""
    e = min(1., max(0., (t - .10) / 1.35)); e = e * e * (3 - 2 * e); a, b = Vector(up(-1.6, -.75, .35)), Vector(up(4., .1, 1.75)); q = a.lerp(b, e); q.y += .9 * math.sin(PI * e); return Vector(up(*b26_EYES)), q, 32., 0.
POSES_30_ = dict(
    b26_thumb=P_(**{**b16_KNE, "lean": .64}, nod=.12, hands=two((.17, .27, .30), (.325, .02, .335))),
    b26_press=P_(**{**b16_KNE, "lean": .72, "hip": (-.03, 0, .49)}, nod=.18, hands=two((.17, .26, .29), (.335, .055, .285))),
    b26_off=P_(**{**b16_KNE, "lean": .48, "curl": .5, "brow": .3}, nod=.10, hands=two((.24, .30, .50), (.40, -.10, .52))),
    b26_rise=P_(hip=(-.02, 0, .87), lean=.16, curl=.5, nod=.34, brow=.4, hands=two((.16, .24, .88), (.10, -.24, .86)), feet=two((.16, .10, 0), (-.12, -.11, 0))),
    b26_lift=P_(hip=(-.05, -.03, .885), lean=.10, curl=.4, nod=.40, brow=.3, hands=two((.20, .28, .98), (.04, -.28, .94)), feet=two((.20, .10, .20), (-.08, -.10, 0)), toe=(-.2, 0)),
    b26_calm=P_(lean=.04, curl=-.3, nod=-.02, brow=.08, wide=.85))
# ---- b22
b22_L = {**_LIE, "wide": 1.2, "brow": .9}
b22_FLAT = {**_LIE, "feet": sym(.92, .08, .02)}
b22_ARMS =[(.4, 1., .35), (.4, -1., .35)]
POSES_31_ = dict(
    # the pillow: he feels for it, presses it on his face, turns away with it, throws it out of the bed
    b22_reach=P_(**b22_L, yaw=-.70, nod=.25, hands=two((-.02, .18, .14), (-.70, -.44, .30))),
    b22_press=P_(**{**b22_L, "el": b22_ARMS}, yaw=.0, nod=.12, hands=two((-.70, .30, .40), (-.70, -.30, .40))),
    b22_away=P_(**{**b22_L, "el": b22_ARMS}, yaw=.80, nod=.12, side=.10, hands=two((-.60, .34, .30), (-.74, -.12, .50))),
    b22_fling=P_(**{**b22_L, "brow": 1.4}, yaw=.45, nod=.28, hands=two((-.36, .58, .44), (-.10, -.24, .20))),
    b22_huff=P_(**{**b22_L, "wide": .8, "lean": -1.43, "curl": .5}, yaw=.05, nod=.32, hands=sym(-.04, .22, .17)),
    # ninety nine: stiff, the fingers hold the edge of the quilt
    b22_stiff=P_(**{**b22_L, "wide": 1.45, "brow": 1.3}, yaw=.05, nod=.30, hands=sym(-.36, .17, .28)),
    b22_peek=P_(**{**b22_L, "wide": 1.2, "brow": 1.5}, yaw=-.75, nod=.34, hands=sym(-.42, .15, .30)),
    b22_wide=P_(**{**b22_L, "wide": 1.6, "brow": 1.5}, yaw=.0, nod=.38, hands=sym(-.45, .14, .31)),
    # the guard: straight, hands on the knees, then it bends down to him and tilts its head
    b22_post=Q("sit", hip=(0, 0, .604), lean=-.05, curl=-.3, nod=.02, hands=two((.30, .17, .70), (.30, -.17, .70))),
    b22_scan=Q("sit", hip=(0, 0, .604), lean=.0, curl=-.2, nod=.10, tw=.12, hands=two((.30, .17, .70), (.30, -.17, .70)), feet=two((.44, .11, .06), (.40, -.11, 0))),
    b22_stoop=Q("sit", hip=(0, 0, .604), lean=.38, curl=.6, nod=.18, hands=two((.33, .19, .70), (.33, -.19, .70))),
    b22_tilt=Q("sit", hip=(0, 0, .604), lean=.42, curl=.6, nod=.14, tilt=.42, side=.05, hands=two((.33, .19, .70), (.33, -.19, .70)), feet=two((.40, .11, 0), (.45, -.11, .06))),
    # seven o'clock: the arm lies limp on the night table, feels for the clock once, misses it and gives up
    b22_limp=P_(**{**b22_FLAT, "wide": .1}, yaw=-.45, nod=.15, hands=two((.02, .17, .12), (-.30, -.69, .165))),
    b22_feel=P_(**{**b22_FLAT, "wide": .1, "brow": .9}, yaw=-.55, nod=.24, hands=two((.02, .17, .12), (-.36, -.62, .44))),
    b22_miss=P_(**{**b22_FLAT, "wide": .1, "brow": .9}, yaw=-.55, nod=.20, hands=two((.02, .17, .12), (-.28, -.70, .155))),
    b22_gone=P_(**{**b22_FLAT, "wide": .1, "brow": .1}, yaw=.35, nod=.08, hands=two((.02, .17, .12), (-.31, -.68, .16))))
b22_FAR = dict(tape2=[(0, -30., -30., 0)])
def b22_at(x, y, z, M): return ("tape2", TR((x + 30., y + 30., z)) @ M)
b22_N = Vector((-.06, -.24, .97)).normalized()
b22_T = (Vector((0, 1, 0)) - b22_N * b22_N.y).normalized()
b22_LAY = Matrix((-b22_N, b22_T.cross(-b22_N), b22_T)).transposed().to_4x4()
b22_PH = b22_at(2.86, 1.72, .55, b22_LAY)
b22_FACE = ("Y", "head", TR((.26, 0, .02)) @ RY(PI / 2))
b22_PILLOW = b22_at(1.70, 2.12, .62, RY(-.30) @ RZ(.3))
def b22_bed(at, key, why, act, t, big, lum, look, **k):
    """the same picture every night: only he, the number and the light change"""
    H = dict(sphone=[(0, b22_PH)], **k.pop("hold", {}))
    return sh(at, key, "room", hold((2.05, .35, 3.15), (2.25, 1.62, .50), 38, why), dict(Y=act), look=look, z=dict(Y=.44), quilt=1, noblob=1, noant=1, go=b22_FAR, hold=H, size=dict(sphone=3.3, rag=2.9), phone=[(0, t)], num=dict(t=t, at=(.55, .6, 0), size=big, turn=60, lum=lum, light=k.pop("light", 1.)), **k)
def b22_ring(t0, t1, a, b, amp=1.):
    """the clock hops over the table in bursts from a to b (x, y)"""
    K, i, t = [], 0, t0
    while t < t1:
        u = (t - t0) / (t1 - t0); on = 1. if (t - t0) % .62 < .46 else .15; s = (-1) ** i * amp * on; K.append((round(t, 3), b22_at(mix(a[0], b[0], u) + .006 * s, mix(a[1], b[1], u), .505 + (.026 * amp * on if i % 2 else 0), RZ(.10 * s) @ RY(.09 * s)), .045)); i += 1; t += .05
    return K
def b22_buzz(t0, t1):
    """on the floor it goes on for a moment, weaker and weaker"""
    K, i, t = [], 0, t0
    while t < t1: s = (-1) ** i * (1 - (t - t0) / (t1 - t0)); K.append((round(t, 3), b22_at(1.13 + .008 * s, .72, .112 + .010 * max(0, s), RZ(.18 + .05 * s) @ RY(-PI / 2 + .06 * s)), .045)); i += 1; t += .05
    return K + [(t1, b22_at(1.13, .72, .112, RZ(.18) @ RY(-PI / 2)), .05)]
# ---- b13
b13_F1, b13_F2, b13_F3 = (-.95, 1.74, -90), (-1.62, 1.72, -80), (.95, 1.74, -90)
b13_TV = (-2.3, .30, 1.0)
b13_PAD = (.30, 1.62, .53, -65)
b13_low = A.LOW.update({"b13_slide", "b13_floor1", "b13_floor2", "b13_floor3", "b13_floor4"})
b13_busy = SMO.BUSY.update({"b13_bye", "b13_bye2", "b13_byewalk"})
def b13_loop(a, b, n, t0, t1, every): return [(round(t0 + every * i, 3), (a, b)[i % 2], *n, every * .92) for i in range(max(0, int((t1 - t0) / every + .01)))]
b13_belly = lambda x, z: two((x, .07, z), (x + .03, -.06, z - .07))
POSES_32_ = dict(
    b13_r=P_(**_SEAT, lean=.16, curl=.5, side=-.24, tilt=-.20, nod=.02, hands=two((.36, -.02, .78), (.36, -.20, .90))),      # the last moment of "play"
    # laughing friends, the controllers stay in their hands
    b13_ha1=P_(**_SEAT, lean=-.10, curl=-.2, nod=-.26, wide=.30, brow=.8,hands=two((.30, .07, .80), (.30, -.07, .80))),
    b13_ha2=P_(**_SEAT, lean=.16, curl=.5, nod=.02, wide=.30, brow=.8,hands=two((.36, .07, .76), (.36, -.07, .76))),
    # he: still leaning with the game, then it bursts out of him
    b13_burst=P_(**_SEAT, lean=.42, curl=.9, side=-.10, nod=.20, wide=.25, brow=.9,hands=two((.40, .06, .74), (.40, -.08, .78))),
    b13_back=P_(hip=(.14, 0, .60), feet=two((.62, .16, .30), (.58, -.14, .16)), lean=-.42, curl=-.4, nod=-.40, wide=.20, brow=1.,hands=two((.16, .42, 1.30), (.20, -.40, 1.36))),
    b13_slide=P_(hip=(.24, 0, .36), feet=two((.62, .20, .92), (.66, -.18, .74)), lean=-.50, curl=.1, nod=-.30, wide=.25, brow=.9,hands=two((.10, .50, .98), (.14, -.48, 1.06))),
    b13_floor1=P_(hip=(.15, 0, .17), feet=two((.44, .50, .74), (.42, -.48, .58)), lean=-.16, curl=.3, nod=-.30, wide=.18, brow=1.,hands=b13_belly(.37, .50)),
    b13_floor2=P_(hip=(.15, .02, .19), feet=two((.42, .48, .56), (.44, -.50, .76)), lean=.14, curl=.8, side=.12, tilt=.12, nod=.02, wide=.18, brow=1.,hands=b13_belly(.42, .47)),
    b13_floor3=P_(hip=(.15, 0, .17), feet=two((.44, .50, .72), (.42, -.48, .54)), lean=-.12, curl=.3, side=-.18, tilt=-.18, nod=-.28, wide=.18, brow=1.,hands=b13_belly(.37, .49)),
    b13_floor4=P_(hip=(.15, -.02, .19), feet=two((.42, .48, .54), (.44, -.50, .68)), lean=.12, curl=.7, side=-.08, nod=-.02, wide=.22, brow=1.,hands=b13_belly(.41, .47)),
    # ten o'clock: hands on the knees, over the feet, up
    b13_ready=Q("sit", brow=.5, hip=(.02, 0, .575), lean=.22, nod=.0, hands=sym(.34, .14, .62)),
    b13_lean=Q("sit", hip=(.12, 0, .575), lean=.74, curl=.3, nod=-.35, hands=sym(.44, .14, .60)),
    b13_push=P_(hip=(-.02, 0, .72), lean=.58, curl=.3, nod=-.30, hands=sym(.20, .15, .58), feet=sym(.08, .11, 0)),
    b13_up=P_(brow=.5, hip=(.04, 0, .925), lean=-.05, curl=-.3, nod=-.06, hands=sym(.06, .22, .81), feet=sym(.08, .11, 0)),
    b13_bye=P_(brow=.6, lean=.0, nod=-.04, side=.06, hands=two((.05, .20, .80), (.14, -.44, 1.66)), feet=A.APART),
    b13_bye2=P_(brow=.6, lean=.03, nod=-.02, side=-.04, hands=two((.05, .20, .80), (.20, -.16, 1.76)), feet=A.APART),
    b13_byewalk=P_(lean=.03, nod=.0, hands=two((.02, .21, .80), (.10, -.34, 1.80))),
    b13_w1=P_(**_SEAT, brow=.6, lean=.0, side=-.06, nod=-.10, hands=two((.28, .14, .74), (.18, -.46, 1.48))),
    b13_w2=P_(**_SEAT, brow=.6, lean=.03, side=.05, nod=-.06, hands=two((.28, .14, .74), (.26, -.16, 1.58))),
    b13_v1=P_(**_SEAT, brow=.6, lean=.0, side=.06, nod=-.10, hands=two((.18, .46, 1.48), (.28, -.14, .74))),
    b13_v2=P_(**_SEAT, brow=.6, lean=.03, side=-.05, nod=-.06, hands=two((.26, .16, 1.58), (.28, -.14, .74))),
    # the shadow
    b13_s0=P_(lean=.03, curl=.3, yaw=.5, hands=sym(.05, .21, .80), feet=sym(-.02, .11, 0)),
    b13_s1=P_(hip=(-.18, 0, .74), lean=.55, curl=.5, nod=.0, hands=sym(.26, .20, .66), feet=sym(-.02, .11, 0)),
    b13_s2=Q("sit", hip=(-.02, 0, .53), lean=.34, curl=1.1, nod=.30, hands=sym(.32, .12, .70)),
    b13_s3=Q("sit", hip=(0, 0, .56), lean=.14, curl=.6, nod=.10, hands=sym(.30, .13, .70)),
    b13_s4=Q("sit", hip=(0, 0, .55), lean=.16, curl=.9, side=.16, yaw=.12, nod=.10, hands=two((.24, .44, .56), (.30, -.13, .70))),
    b13_s5=Q("sit", hip=(0, 0, .54), lean=.22, curl=1.2, side=.20, yaw=.14, tilt=.14, nod=.16, hands=two((.24, .46, .555), (.30, -.13, .70))),
    # the depot: the legs give, then the back does the rest
    b13_grip=P_(hip=(-.14, 0, .74), lean=.72, curl=.3, nod=-.10, hands=sym(.68, .21, .91), feet=two((.10, .13, 0), (-.16, -.13, 0))),
    b13_lift=P_(hip=(.0, 0, .915), lean=-.12, curl=-.1, nod=-.04, hands=sym(.46, .21, 1.30), feet=two((.10, .13, 0), (-.16, -.13, 0))))
b13_S = (-.30, 1.74, -90)
b13_FL = (0, 1.30, -90)
# ---- b12
b12_busy = SMO.BUSY.update({"b12_dark", "b12_read", "b12_s0", "b12_s1", "b12_s2", "b12_s3", "b12_take", "b12_almost", "b12_got"})
b12_PH = TR((.01, 0, .085)) @ RZ(-.60) @ RY(.35)
b12_PADM = TR((.10, -.02, .07)) @ Matrix.Rotation(1.0, 4, "X") @ RZ(PI / 2)
b12_PADY = TR((.09, .02, .05)) @ RZ(PI) @ Matrix.Rotation(1.0, 4, "X") @ RZ(PI / 2)
b12_TV = (-2.3, .30, 1.0)
b12_SEAT = (0, 1.6, .65)
b12_AT = (.74, -.10, 180)
b12_SH = (-.42, -.05, -8)
b12_F1, b12_F2, b12_F3 = (-.95, 1.74, -90), (-1.62, 1.72, -80), (.95, 1.74, -90)
POSES_33_ = dict(
    b12_dark=P_(**_SEAT, lean=.16, curl=.9, nod=.40, brow=.3, wide=.7, hands=sym(.44, .045, .90)),
    b12_read=P_(**_SEAT, lean=.06, curl=.4, nod=.16, brow=.9, wide=1.25, hands=sym(.50, .045, 1.00)),
    # friends
    b12_up=P_(**_SEAT, lean=.02, side=-.05, nod=-.08, hands=two((.28, .14, .74), (.18, -.44, 1.50))),
    b12_up2=P_(**_SEAT, lean=.05, side=.05, nod=-.04, hands=two((.28, .14, .74), (.14, -.28, 1.62))),
    b12_hey=P_(**_SEAT, lean=-.04, nod=-.12, hands=two((.14, .50, 1.44), (.32, -.10, .80))),
    b12_hey2=P_(**_SEAT, lean=.02, nod=-.06, hands=two((.14, .34, 1.58), (.32, -.10, .80))),
    b12_pat0=P_(**_SEAT, lean=.08, side=-.16, tilt=-.10, nod=.02, hands=two((.30, .14, .74), (.18, -.56, .92))),
    b12_pat1=P_(**_SEAT, lean=.10, side=-.20, tilt=-.10, nod=.06, hands=two((.30, .14, .74), (.18, -.58, .68))),
    # he in the door
    b12_shy=P_(lean=-.02, nod=.04, brow=.8, hands=two((.05, .20, .80), (.24, -.22, 1.28)), feet=A.APART),
    # the shadow: low, friendly, slow
    b12_s0=P_(hip=(.0, 0, .86), lean=.12, curl=.5, nod=.10, hands=two((.02, .22, .82), (.30, -.18, .84)), feet=A.STEP),
    b12_s1=P_(hip=(.04, 0, .84), lean=.26, curl=.6, nod=.02, hands=two((.02, .22, .82), (.50, -.12, .97)), feet=A.STEP),
    b12_s2=P_(hip=(.05, 0, .84), lean=.30, curl=.6, nod=-.04, tilt=.20, hands=two((.02, .22, .82), (.52, -.12, 1.03)), feet=A.STEP),
    b12_s3=P_(hip=(.0, 0, .86), lean=.10, curl=.4, nod=.06, tilt=.08, hands=two((.10, .16, .90), (.24, -.20, .88)), feet=A.STEP),
    # he takes it
    b12_almost=P_(lean=.05, curl=.3, nod=.22, brow=.9, hands=two((.05, .20, .80), (.26, -.16, .94)), feet=A.APART),
    b12_take=P_(lean=.10, curl=.3, nod=.24, brow=.5, hands=two((.05, .20, .80), (.44, -.08, 1.03)), feet=A.APART),
    b12_got=P_(lean=.02, curl=.3, nod=.26, brow=.3, hands=two((.08, .18, .84), (.34, -.08, 1.05)), feet=A.APART),
    # the game
    b12_l=P_(**_SEAT, lean=.20, curl=.6, side=.24, tilt=.20, nod=.04, hands=two((.36, .20, .90), (.36, .02, .78))),
    b12_r=P_(**_SEAT, lean=.16, curl=.5, side=-.24, tilt=-.20, nod=.02, hands=two((.36, -.02, .78), (.36, -.20, .90))))
def b12_lean(n, o): return [(-1, "b2_playr", *n), (-.10 + o, "b12_l", *n, .34), (.62 + o, "b12_r", *n, .36)]
# ---- r1j
POSES_34_ = dict(
    # her: fourteen steps of 1.2635 m, so the left foot is the one that has just landed
    r1j_easy=P_(lean=.04, curl=-.35, nod=-.05, feet=two((0, .055, 0), (-1.330, -.055, .07)), toe=(0, .8)))
# ---- r1p
POSES_35_ = dict(
    # offer: he draws the shoes back from the phone, then his head goes to it after all
    r1p_wary=P_(hip=(-.07, 0, .855), lean=-.09, curl=.1, nod=.0, brow=.8, hands=two((.10, .23, .92), (-.04, -.25, .88)), feet=A.APART),
    r1p_peek=P_(hip=(.03, 0, .85), lean=.20, curl=.4, nod=.06, brow=.7, hands=two((.12, .21, .88), (.02, -.25, .84)), feet=A.APART),
    # offer: the shadow pushes the phone nearer and lower, then lifts it and tilts its head
    r1p_urge=P_(hip=(.05, 0, .77), lean=.46, curl=.6, nod=.02, tilt=-.10, hands=sym(.60, .068, .94), feet=A.STEP),
    r1p_plead=P_(hip=(.0, 0, .84), lean=.26, curl=.5, nod=.04, tilt=.18, hands=sym(.52, .068, 1.14), feet=A.STEP))
# ---- r1a
POSES_36_ = dict(
    # the shadow straightens and lifts its head to the number; it ducks when the number lands
    r1a_up=P_(hip=(.0, 0, .90), lean=.02, curl=.1, nod=-.30, yaw=.10, hands=sym(.02, .30, .86), feet=A.APART), r1a_duck=P_(hip=(-.07, 0, .80), lean=.30, curl=1.1, nod=.36, hands=sym(.18, .33, .98), feet=A.APART),
    # he shudders: shoulders up, the free arm comes to the body
    r1a_shud=P_(**{**_OV, "hip": (-.09, .02, .755), "lean": .33, "curl": 1.4, "nod": .52, "yaw": -.16, "side": .05, "brow": 1.4, "hands": two((.20, .13, .98), (.52, -.05, 1.02))}),
    # he breathes in and lets it out
    r1a_in=P_(**{**_OV, "hip": (-.02, 0, .87), "nod": .46, "lean": .14, "curl": .8, "brow": 1.2, "hands": two((-.05, .22, .82), (.55, -.05, 1.10))}),
    # the shadow laughs without a sound
    r1a_laugh=P_(hip=(.0, 0, .885), lean=.14, curl=.4, nod=.04, tilt=.16, side=.02, hands=sym(.24, .035, 1.15), feet=A.APART))
r1a_T = round(word("s4", None, -1.) - sec(26.6), 3)
r1a_V = 26.
# ---- r1c
POSES_37_ = dict(
    # overroof: the shadow turns its head to him, then looks where he looks, before it sinks
    r1c_peek=Q("sit", hip=(0, .01, .604), lean=.07, side=-.08, yaw=-.75, nod=.02, tilt=-.10, hands=two((.30, .14, .70), (.26, -.18, .70))),
    r1c_follow=Q("sit", lean=-.02, yaw=-.15, nod=-.20),
    # lamp1: he pushes himself up, sits for a moment with his back to the hill and lets himself fall onto his back: so he lies in the next scene
    r1c_sit=P_(hip=(-.05, 0, .16), lean=.12, curl=1.0, nod=.30, feet=_BK["feet"], hands=two((-.30, .30, .06), (-.32, -.30, .06)), brow=1.2, wide=.6),
    r1c_back=P_(hip=(-.02, 0, .14), lean=-.85, curl=.7, nod=.35, feet=_BK["feet"], hands=two((-.34, .34, .06), (-.36, -.33, .06)), brow=1.2, wide=.5))
# ---- r1e
POSES_38_ = dict(
    # pass: the same run as b9_run1 and b9_drop with shorter steps (1.0 and .8 m), so that he starts where frost ends and stops where tie begins
    r1e_run1=P_(hip=(-.04, 0, .85), lean=.38, curl=1.2, nod=.26, feet=two((0, .055, 0), (-1.0, -.055, 0))),
    r1e_drop=P_(hip=(-.10, 0, .84), lean=.55, curl=1., nod=.20, hands=sym(.16, .18, .64), feet=two((-.80, .055, 0), (0, -.055, 0))),
    r1e_go=P_(lean=.04, curl=-.35, nod=-.05, feet=two((0, .055, 0), (-1.324, -.055, 0))))
# ---- r1l
POSES_39_ = dict(
    # he never looks up: only his weight goes from one leg to the other while the phone comes nearer
    r1l_shift=P_(hip=(.0, .05, .895), lean=.05, curl=.95, side=.05, nod=.46, tilt=-.07, brow=.8, wide=1., hands=two((.35, .13, 1.13), (.16, -.20, .88)), feet=A.APART),
    r1l_shift2=P_(hip=(.0, -.05, .90), lean=.03, curl=.7, side=-.05, nod=.36, tilt=.06, brow=.6, wide=1.1, hands=two((.40, .16, 1.09), (.08, -.24, .84)), feet=A.APART),
    # she bends forward to see his face, and he does not notice
    r1l_bend=Q("sit", lean=.24, curl=.2, side=-.06, yaw=-.95, nod=-.10, tilt=.16, brow=1.2, wide=1.2, hands=two((.28, .13, .70), (.12, -.44, .62))))
# ---- r1k
POSES_40_ = dict(
    # he scrolls with his right thumb while it polishes; the phone stays in the left hand
    r1k_tap0=P_(**_SEAT, lean=.16, curl=.8, nod=.30, hands=two((.44, .10, .92), (.30, -.10, .98))), r1k_tap1=P_(**_SEAT, lean=.22, curl=1.0, nod=.38, side=.03, hands=two((.44, .10, .90), (.37, .02, .96))))
r1k_A = word("s28", None, -.2) - word("s27", "Then", -.1)
r1k_Y = -.26 + 2.80 * (r1k_A - 3.814) - 2.20
r1k_R = 12.96 - 4.297 * (6.80 - r1k_A)
r1k_B = b19_X0 - 3.3 * (word("s33", "The", -.1) - sec(286.6))
# ---- r1t
r1t_KNEES = sym(.25, .13, .70)
def r1t_calm(a, b, seat, t0, t1, step):
    """slow breathing on the bench: a and b take turns, every person with an own step, so nobody breathes in time with the other"""
    return [(round(t0 + step * i, 2), (a, b)[i % 2], *seat, round(step * .92, 2)) for i in range(int((t1 - t0) / step) + 1)]
POSES_41_ = dict(
    # sitdown: she looks up at him while he stands, follows him down with her head, gives him a nod
    r1t_up=Q("sit", lean=-.09, yaw=-.95, nod=-.30, tilt=.06, hands=sym(.26, .13, .70)),
    r1t_down=Q("sit", hip=(0, .02, .604), lean=.05, yaw=-1.0, nod=.08, tilt=-.06, hands=sym(.26, .13, .70)),
    r1t_nod=Q("sit", lean=.09, yaw=-.85, nod=.30, brow=.3, hands=sym(.26, .13, .70)),
    # day1: he looks closer at the small number, breathes out
    r1t_closer=Q("sit", lean=.07, curl=.35, nod=.38, yaw=.42, tilt=.10, brow=1.1, wide=1.2, hands=two((.48, .30, .98), b33_KNEE), el=b33_EL),
    r1t_out=Q("sit", lean=-.02, curl=.2, nod=.18, yaw=.44, brow=.4, wide=1., hands=two((.42, .28, 1.02), b33_KNEE), el=b33_EL),
    # away2: she sees the phone go down, then lifts her head to the sun
    r1t_peek=Q("sit", lean=.04, yaw=-.60, nod=.16, tilt=-.08, hands=sym(.26, .13, .70)),
    r1t_sky=Q("sit", hip=(0, 0, .610), lean=-.12, curl=-.3, nod=-.24, hands=sym(.26, .13, .70)),
    # breathing: chest and head rise, chest and head sink
    r1t_Rin=Q("sit", hip=(0, 0, .612), lean=-.13, curl=-.3, nod=-.20, hands=sym(.26, .13, .70)),
    r1t_Rout=Q("sit", hip=(0, 0, .598), lean=.0, curl=.2, nod=.02, tilt=-.06, hands=sym(.26, .13, .70)),
    r1t_Yin=Q("sit", hip=(0, 0, .612), lean=-.16, curl=-.6, nod=-.28, yaw=.05, hands=r1t_KNEES),
    # small: she bends forward to see past him who is panting there
    r1t_past=Q("sit", lean=.24, curl=.4, yaw=-.95, nod=.24, side=-.04, hands=sym(.30, .13, .70)),
    # backs and view: she leans at his side and still breathes, he looks along the gold
    r1t_nearin=Q("sit", hip=(0, 0, .576), lean=-.14, side=-.08, tilt=-.16, nod=-.16, hands=r1t_KNEES),
    r1t_nearout=Q("sit", hip=(0, 0, .562), lean=-.02, side=-.12, tilt=-.28, nod=.04, hands=r1t_KNEES),
    r1t_along=Q("sit", hip=(0, 0, .574), lean=-.13, side=.03, tilt=.06, nod=-.18, yaw=-.35, hands=r1t_KNEES),
    r1t_along2=Q("sit", hip=(0, 0, .562), lean=-.02, side=.06, tilt=.14, nod=.0, yaw=.20, hands=r1t_KNEES),
    # the small shadow: legs stretched, one foot after the other, looks up to them
    r1t_kick=P_(hip=(-.05, 0, .15), feet=two((.46, .14, .10), (.40, -.15, 0)), hands=two((-.24, .22, .06), (-.24, -.22, .06)), lean=-.24, curl=.2, nod=-.26, yaw=.45, brow=.6),
    r1t_kick2=P_(hip=(-.05, 0, .15), feet=two((.44, .14, 0), (.42, -.15, .10)), hands=two((-.24, .22, .06), (-.24, -.22, .06)), lean=-.10, curl=.3, nod=-.04, yaw=.10, brow=.6))
# ---- r1n
POSES_42_ = dict(
    # greyday: he breathes in and out, that is all he does; the shadow gets bored: it leans to the side and taps on its knee
    r1n_sigh=Q("sitfloor", hip=(-.04, 0, .16), lean=-.04, curl=.55, nod=.16, hands=two((.27, .18, .51), (.21, -.19, .47)), brow=1.2, wide=.9),
    r1n_bored=P_(**b24_S, lean=.26, curl=.7, nod=.10, side=.12, tilt=.26, hands=two((.32, .28, .28), (.30, -.28, .40))), r1n_tap=P_(**b24_S, lean=.29, curl=.8, nod=.14, side=.10, tilt=.24, hands=two((.32, .28, .28), (.32, -.28, .28))),
    # again0: the shadow looks up to the number before it breaks
    r1n_up=P_(hip=(.0, 0, .90), lean=.02, curl=.1, nod=-.30, yaw=.10, hands=sym(.02, .30, .86), feet=A.APART),
    # snow: the breath he held goes out, the shoulders sink; the hand with the shoe stays
    r1n_out=P_(hip=(-.05, 0, .835), lean=.25, curl=1.2, nod=.50, brow=1.1, wide=.8, hands=two((.05, .20, .78), (.52, -.10, 1.10)), feet=_F, el=_EL),
    # thumb: he bends a little nearer before he understands
    r1n_near=P_(hip=(.0, .02, .88), lean=.13, curl=.6, nod=.27, yaw=-.15, tilt=-.05, brow=.6, wide=.9, hands=two((.05, .22, .86), (.50, -.12, 1.30)), feet=_F))
# ---- r1m
POSES_43_ = dict(
    # gone: his head goes along the grey horizon, he looks for the sun that was there
    r1m_search=P_(hip=(0, .03, .915), lean=.02, curl=.1, nod=-.10, yaw=-.50, tilt=-.05, side=.03, brow=1., wide=1.35, hands=two((.20, .20, .88), (.07, -.22, .81)), feet=A.APART),
    # seven: the clock hits the floor, he flinches and sleeps on
    r1m_flinch=P_(**{**b22_FLAT, "wide": .1, "brow": 1.}, yaw=-.10, nod=.34, side=.06, hands=two((.02, .17, .12), (-.40, -.60, .30))),
    # tower: the shadow comes to his ear, he makes himself smaller and turns his head away from it
    r1m_shrink=P_(**_SEAT, lean=.44, curl=1.6, nod=.62, yaw=-.35, side=-.06, brow=1.5, wide=.3, hands=sym(.36, .045, .70)))
# ---- r1q
POSES_44_ = dict(
    # drop: the chest fills once more before he gets ready
    r1q_breath=P_(hip=(-.02, 0, .93), lean=-.11, curl=-.65, nod=-.12, brow=-.3, hands=sym(.0, .27, .87), feet=A.APART),
    # chase: the shadow flails, but its right foot stays on the wet road
    r1q_skid=P_(hip=(-.10, .0, .76), lean=-.46, curl=.35, nod=.16, side=.14, hands=two((.10, .52, 1.72), (-.34, -.44, 1.02)), feet=two((.58, .14, .32), (.12, -.13, 0)), brow=1.2, wide=1.4),
    r1q_skid2=P_(hip=(-.04, -.03, .72), lean=.34, curl=.45, nod=-.10, side=-.16, hands=two((-.30, .48, 1.00), (.30, -.50, 1.62)), feet=two((-.30, .16, .20), (.12, -.13, 0)), brow=1.3, wide=1.4))
# ---- r1b
POSES_45_ = dict(
    # he smells the pizza, then he looks over at the salad with a bad conscience; both hands stay where b3_happy has them
    r1b_smell=Q("sit", lean=.42, curl=.7, nod=.30, tilt=-.04, brow=-.2, wide=.5, hands=two((.36, .24, .82), (.50, -.10, .80))),
    r1b_guilt=Q("sit", lean=.12, curl=.4, nod=.10, yaw=.45, tilt=.10, brow=.9, wide=1.2, hands=two((.36, .24, .82), (.50, -.10, .80))))
r1b_X = b4_X + b4_V * (word("s6", "Eleven", -.1) - word("s6", None, -.1))
# ---- r1g
def r1g_dive(p0, a0, l0, p1, a1, l1, why, t=(0., 1.), ease=(.5, .35), hand=.2):
    """a fall into something small: the picture grows by the same share every moment, so it does not shoot forward at the end"""
    P0, A0, P1, A1 = Vector(p0), Vector(a0), Vector(p1), Vector(a1); d0, d1 = (P0 - A0).length, (P1 - A1).length
    def f(c, tr): e = glide((tr / c["dur"] - t[0]) / (t[1] - t[0]), *ease); u = (1 - (d1 / d0) ** e) / (1 - d1 / d0); return P0.lerp(P1, u), A0.lerp(A1, u), l0 * (l1 / l0) ** e, 0.
    return dict(move="push", why=why, fn=f, hand=hand)
r1g_SCREEN = (1.153, .783, 1.141)
POSES_46_ = dict(
    # the shadow helps a little: it leans in and holds the controller nearer to him
    r1g_nudge=P_(hip=(.07, 0, .83), lean=.37, curl=.6, nod=-.08, tilt=.06, hands=two((.02, .22, .82), (.56, -.12, 1.08)), feet=A.STEP))
r1g_up, r1g_up2 = P_(**_SEAT, lean=.02, side=-.05, nod=-.08, hands=two((.28, .14, .74), (.18, -.44, 1.50))), P_(**_SEAT, lean=.05, side=.05, nod=-.04, hands=two((.28, .14, .74), (.14, -.28, 1.62)))
r1g_come, r1g_come2 = P_(**_SEAT, lean=.10, side=-.06, nod=-.04, hands=two((.28, .14, .74), (.44, -.34, 1.14))), P_(**_SEAT, lean=.02, side=-.02, nod=-.10, hands=two((.28, .14, .74), (.22, -.28, 1.36)))
r1g_clips = A.CLIPS.update(r1g_wave=A.swing_(r1g_up, r1g_up2, .80), r1g_beckon=A.swing_(r1g_come, r1g_come2, .95), r1g_play=A.swing_(P_(**_SEAT, lean=.18, curl=.6, side=.09, tilt=.10, nod=.06, hands=two((.36, .12, .86), (.34, -.02, .78))), P_(**_SEAT, lean=.10, curl=.4, side=-.09, tilt=-.10, nod=.0, hands=two((.34, .02, .78), (.36, -.12, .86))), 1.7))
# ---- r1i
POSES_47_ = dict(
    # stops: we see only her legs, so the run is still in them: weight on one leg, the other heel comes up, then she stands
    r1i_shift=P_(hip=(.0, .07, .875), lean=.10, side=.06, curl=.3, nod=.20, hands=two((.08, .22, .78), (.12, -.20, .79)), feet=two((.05, .13, 0), (-.10, -.13, .14)), toe=(0, .95)),
    r1i_shift2=P_(hip=(.01, -.07, .870), lean=.06, side=-.06, curl=.2, nod=.22, hands=two((.06, .20, .80), (.10, -.22, .78)), feet=two((-.08, .13, .14), (-.03, -.13, 0)), toe=(.95, 0)))
# ---- r1s
r1s_k = lambda **k: Q("sit", **{**dict(lean=-.06, nod=-.05, hands=sym(.26, .13, .70)), **k})
r1s_clips = A.CLIPS.update(r1s_sun=("once", 6.2, [(0, r1s_k(), "s"), (.9, r1s_k(), "s"), (1.8, r1s_k(lean=.10, curl=.5, nod=.10, hands=sym(.32, .13, .70)), "s"), (2.8, r1s_k(lean=-.13, curl=-.6, nod=-.26, side=.03, hands=two((.10, .24, .66), (.10, -.24, .66))), "s"), (3.7, r1s_k(lean=-.11, curl=-.4, nod=-.16, side=-.07, tilt=.22, hands=two((.10, .24, .66), (.10, -.24, .66)), feet=two((.50, .11, .05), (.38, -.11, 0))), "s"), (4.6, r1s_k(lean=-.09, curl=-.3, nod=-.14, side=.06, tilt=-.14, hands=two((.12, .22, .66), (.14, -.22, .67)), feet=two((.38, .11, 0), (.50, -.11, .05))), "s"), (5.7, r1s_k(), "s"), (6.2, r1s_k(), "l")]))
# ---- r1h
POSES_48_ = dict(
    # the shadow straightens up behind the umbrella, pleased with itself, and bends down to him again; the hand with the umbrella stays where it is
    r1h_proud=P_(hip=(-.05, 0, .89), lean=.26, curl=.3, nod=.10, tilt=.26, hands=two((.10, .24, .84), (.48, -.10, .76)), feet=A.STEP))
# ---- r1r
r1r_WALL = (10.55, 1.91, -90)
POSES_49_ = dict(
    # glass: the friend on the sofa sits up, takes the headphones off one ear, and leans over to see what is going on
    r1r_ear=A.P(**b31_nap, lean=.10, curl=.1, nod=-.04, yaw=.85, tilt=-.14, hands=two((.28, .13, .72), (.10, -.34, 1.24)), brow=.9, wide=1.2),
    r1r_over=A.P(**b31_nap, lean=.30, curl=-.1, side=.12, nod=-.14, yaw=.95, hands=two((.30, .24, .70), (.34, -.16, .72)), brow=1., wide=1.3))
# ---- r1d
r1d_BED = (2.28, 1.37, -90)
r1d_L = dict(lean=-1.48, feet=sym(.80, .09, .02), hands=sym(.02, .17, .12), el=[(0, 1, .1)] * 2, wide=.05, brow=.1)
POSES_50_ = dict(
    # alarm: two short pats on the clock, then the hand stays on it
    r1d_lift=P_(**_BED, lean=.30, curl=.6, tw=-.37, yaw=-.12, nod=.18, brow=.1, wide=.9, hands=two((.24, .15, .72), (.475, -.59, .925))),
    r1d_rest=P_(**_BED, lean=.34, curl=.7, tw=-.39, yaw=-.12, nod=.27, brow=.0, wide=.8, hands=two((.24, .15, .72), (.485, -.60, .856))),
    # night1: he breathes in his sleep and turns the head to the little light
    r1d_out=P_(**r1d_L, hip=(0, 0, .14), curl=.1, yaw=.10, nod=.10), r1d_in=P_(**r1d_L, hip=(0, 0, .155), curl=-.25, yaw=.05, nod=-.04),
    r1d_turn=P_(**r1d_L, hip=(0, 0, .14), curl=.15, yaw=-.45, nod=.14), r1d_turnin=P_(**r1d_L, hip=(0, 0, .155), curl=-.25, yaw=-.40, nod=-.02),
    # door: the shadow shakes the blanket once, to tempt him
    r1d_shake=P_(hip=(.05, 0, .87), lean=.22, curl=.4, nod=.16, tilt=.05, hands=two((.12, .20, .84), (.56, -.12, 1.30)), feet=A.APART))
# ---- r2d
POSES_51_ = dict(
    # small: the shadow has sat down. He straightens up with a deep breath and lets it out, his shoulders sink
    r2d_breath=Q("sit", hip=(0, 0, .618), lean=-.20, curl=-.6, nod=-.26, yaw=-.30, tilt=.10, hands=sym(.20, .15, .72)),
    r2d_sigh=Q("sit", hip=(0, 0, .570), lean=.13, curl=.5, nod=.14, yaw=.12, tilt=-.08, hands=sym(.34, .13, .70)),
    # backs: the small shadow lifts its head to the two on the bench, then sinks over its knees
    r2d_up=P_(hip=(-.05, 0, .16), feet=two((.40, .12, 0), (.36, -.13, 0)), hands=two((.20, .14, .34), (.20, -.12, .34)), lean=-.06, curl=.1, nod=-.40, yaw=.70, brow=.6),
    r2d_sink=P_(hip=(-.05, 0, .14), feet=two((.40, .12, 0), (.36, -.13, 0)), hands=two((.32, .08, .44), (.32, -.06, .44)), lean=.30, curl=1.0, nod=.10, yaw=.05, brow=.3))
# ---- r2c
POSES_52_ = dict(
    # tower: while the shadow grows to the ceiling his head goes up with it, he leans away and pulls the hands to his chest
    r2c_upat=P_(**_SEAT, lean=-.12, curl=.5, nod=-.62, side=.04, brow=1.5, wide=1.6, hands=sym(.27, .06, .92)),
    # greyday: the light walks over him, he turns his face away from it and pulls the knees closer
    r2c_away=Q("sitfloor", hip=(-.05, 0, .16), lean=.24, curl=1.2, nod=.42, yaw=.55, tilt=.12, hands=two((.36, .15, .53), (.30, -.16, .50)), brow=1.2, wide=.5),
    # greyday: the bored finger goes higher before it taps
    r2c_bored=P_(**b24_S, lean=.24, curl=.7, nod=.08, side=.14, tilt=.32, hands=two((.32, .28, .28), (.28, -.30, .54))),
    # offer: it holds the phone still and bends down over it, to see whether he takes it
    r2c_greedy=P_(hip=(.05, 0, .79), lean=.40, curl=.7, nod=.20, tilt=-.12, hands=sym(.51, .068, 1.02), feet=A.STEP))
# ---- r2a
POSES_53_ = dict(
    # the offer was not taken: the blanket sinks and his head with it, still holding it
    r2a_sink=P_(hip=(.0, 0, .87), lean=.14, curl=.8, nod=.30, tilt=-.10, hands=two((.10, .20, .80), (.34, -.12, .94)), feet=A.APART))
# ---- r2b
r2b_R = r1k_R + .97
POSES_54_ = dict(
    # bench: the first second. He takes a breath over the phone and the free hand comes up a little; the phone itself stays where it is sharp
    r2b_breath=P_(hip=(.0, .03, .925), lean=-.03, curl=.55, side=.03, nod=.30, tilt=-.07, brow=1., wide=1.2, hands=two((.37, .15, 1.12), (.15, -.21, .92)), feet=A.APART))
# ---- r3a
POSES_55_ = dict(
    # b22_reach, but the right elbow points down to the quilt, half way to b22_press: so it turns slowly instead of flipping while the hand lies on the pillow, and stays off his face
    r3a_reach=P_(**{**b22_L, "el": [_LIE["el"][0], (1., -.35, .10)]}, yaw=-.70, nod=.25, hands=two((-.02, .18, .14), (-.70, -.44, .30))))
# ---- r3b
def r3b_tap(l, r, **k): return P_(hip=(-.05, 0, .15), feet=two((.44, .14, l), (.40, -.15, r)), hands=two((-.24, .22, .06), (-.24, -.22, .06)), brow=.6, **k)
POSES_56_ = dict(r3b_tapl=r3b_tap(.03, 0, lean=-.26, curl=.2, nod=-.28, yaw=.45), r3b_tapr=r3b_tap(0, .03, lean=-.08, curl=.3, nod=-.02, yaw=.05))
SHOTS = [
    sh(0, "open", "room", push((-.50, -4.30, 1.55), (-.50, 1.35, 2.52), 28, "we sink from the huge breaking number down to the small person under it", to=((-.95, -3.15, 1.35), (-.62, .50, 1.62), 30)),
       dict(Y=[(-1, "b5_over", *BINAT), (.40, "b1_shield", *BINAT, .18), (1.15, "b1_peek", *BINAT, .40), (1.62, "b5_sag", *BINAT, .60)], S=[(-1, "b4_loom", *b1_SH), (.44, "r1a_up", *b1_SH, .32), (1.10, "b1_over", *b1_SH, 1.1)]),
       look=("roomgold", "roomcold", .5, 1.8), scale=dict(S=1.45), vio=dict(S=[(0, 2.6), (.6, 2.6), (1.8, 1.4)]), count=dict(**b1_BIG, burst=.40, dim=.68), gold=[(0, 1.), (.4, 1.), (1.3, 0)], shine=dict(Y=[(0, .12), (.4, .12), (1.5, 0)]), hold=SHOES, hit=[.40], hitk=.8, focus="Y", fstop=5.6, smile=dict(S=.2), eyes=dict(S=[(0, "Y")]),
       fx=[dict(k="sparks", t=.40, at=(-.6, 1.1, 4.0), n=40, size=1.8), dict(k="goldfall", t=.55, n=80, at=(-.6, .5, 0), box=(3.2, 1.3, 5.)), b1_RAIN, MOTES], shadowres=.7),
    sh(sec(2.8), "rim", "room", hold((-2.45, -1.12, .86), (-1.68, .28, 1.06), 46, "we stand at the bin and see how little holds the shoes"), dict(Y=[(-1, "b5_sag", *BINAT), (.15, "b5_over", *BINAT, .7)]), look="roomcold", hold=SHOES, fingers=dict(Y=("R", 1)), lit=dict(wpair=.02), focus=(-1.85, .28, .98), fstop=2.8, count=dict(**b1_BIG, burst=-1.8), fx=[dict(k="goldfall", n=50, at=(-1.6, .5, 0), box=(1.6, .7, 3.)), GREYM]),
    sh(word("s1", "This", -.1), "farhill", "room", push((-1.72, -1.15, 1.34), (.05, 2.6, 1.72), 45, "past the shoe we come to the phone, and behind the phone stands the hill", to=((-.50, .88, 1.36), (.24, 2.6, 1.53), 42), t=(.06, .95), ease=(.35, .55), hand=.15), dict(), look="roomcold", without=("curtain", "outside"), show=("hillwin",),
       hold=dict(dshoe=[(0, (-1.62, -.42, 1.71, 200)), (.01, (-1.62, -.42, 1.71, 250), 4.5)], sphone=[(0, b1_PHONE)]), phone=[(0, "dark"), (b1_w("number"), "0")], lit=dict(dshoe=.03),
       focus=[(0, (-1.62, -.42, 1.40)), (.40, (-1.62, -.42, 1.40)), (.90, b1_PHONE[:3]), (b1_w("couldn't"), b1_PHONE[:3]), (b1_w("couldn't") + .55, (1.8, 6.7, 1.9))], fstop=1.8, fx=[dict(b1_RAIN, n=170)]),
    sh(word("s1", "couldn't", 1.25), "zero", "room", hold((-.10, -4.60, .40), (-.20, .60, 1.95), 33, "the camera lies on the floor and stays there: only the zero falls and only the shadow grows"),
       dict(Y=[(-1, "b5_sag", *BINAT), (.05, "b1_glance", *BINAT, .55), (b1_SLAM, "b1_crush", *BINAT, .16), (2.0, "b1_small", *BINAT, 1.1), (3.5, "b5_sag", *BINAT, 1.)], S=[(-1, "b4_loom", *b1_SH), (.12, "r1a_up", *b1_SH, .60), (b1_SLAM + .03, "r1a_duck", *b1_SH, .22), (1.22, "b1_over", 1.20, .15, 184, 1.05)]),
       look="roomcold", scale=dict(S=1.55), vio=dict(S=[(0, 1.4), (1.2, 1.4), (2.4, 2.2)]),
       num=dict(t="0", at=[(0, (-.60, 1.35, 3.14)), (.22, (-.57, 1.35, 3.09)), (.42, (-.62, 1.35, 3.13)), (.60, (-.60, 1.35, 3.14)), (.90, (-.60, 1.35, 3.50))], size=2.35, lum=1.45, crack=[(0, .3), (.85, 1.)], light=.8, out=b1_SLAM - .08),
       count=dict(**b1_RED, burst=-9, zero=b1_SLAM), gold=[(0, .7), (.85, .7), (1.0, 0)], without=("alarm",),
       hold=dict(**SHOES, piecelow=[(0, b1_PIECE), (b1_SLAM + .02, b1_PIECE, .32, .09)], aclock=[(0, (1.28, 1.36, .51)), (b1_SLAM + .05, ("piecelow", b1_LIE), .50, .16, 1)], sphone=[(0, b1_PHONE)]), phone=[(0, "0")],
       hit=[b1_SLAM], hitk=1.2, smile=dict(S=[(0, .1), (2.2, .1), (3.6, .5)]), eyes=dict(S=[(0, "Y")]), focus="Y", fstop=5.6,
       fx=[dict(k="sparks", t=b1_SLAM, at=(-.6, 1.1, 3.6), n=44, size=1.8, col="#ff5a3c"), dict(k="goldfall", n=45, at=(-.6, .6, 0), box=(3., 1.2, 4.5)), b1_RAIN, MOTES], shadowres=.7),
    # the 0 has landed: now his face, before anybody can ask what it means to him (2026-12-24)
    sh(word("s1", "couldn't", 1.25 + 2.25), "zeroface", "room", push((-2.62, -.92, 1.12), (-1.36, .42, 1.60), 40, "the number is only a number, so we go to the one it hits", to=((-2.36, -.60, 1.20), (-1.42, .38, 1.56), 42), hand=.15),
       dict(Y=[(-1, "b1_small", *BINAT), (.10, "fx_up", *BINAT, .55), (1.05, "fx_down", *BINAT, .60), (1.85, "b1_small", *BINAT, .50), (2.55, "fx_down", *BINAT, .55), (3.3, "b1_small", *BINAT, .6)], S=[(-1, "b1_over", .50, .95, 190), (-.1, "b1_over", .26, .80, 195, .9), (.8, "fx_lean", .26, .80, 195, .9), (1.8, "b1_over", .26, .80, 195, .9), (2.7, "fx_lean", .26, .80, 195, .8)]),
       look="roomcold", soft=1.4, scale=dict(S=1.55), vio=dict(S=1.9), hold=SHOES, smile=dict(S=[(0, .15), (1.0, .15), (2.0, .6)]), eyes=dict(S=[(0, "Y")]), count=dict(at=(-3.1, -2.6, 4.6), size=2.12, zero=-9), focus="Y", fstop=4., fx=[dict(k="goldfall", n=30, at=(-1.4, .5, 0), box=(1.6, .8, 3.)), GREYM]),
    sh(word("s2", None, -.1), "clock", "room", travel([(0, (.35, -1.75, .52), (1.70, .80, .42), 35), (.46, (.74, -.78, .26), (.84, .12, .15), 42), (1, (.82, -.62, .21), (.88, .08, .13), 45)], "from the empty bed we find the clock that rang for nobody"), dict(), look="roomcold", soft=1.3, without=("alarm",), go=b2_AWAY,
       hold=dict(aclock=[(0, b2_lies(1.45)), *b2_RATTLE, (2.35, b2_lies(1.45), .12)], piecelow=[(0, (.55, .35, 0, 40)), (.001, (.55, .35, 0, -30), 5., 1e-6)], piecelow2=[(0, (1.30, .30, 0, 0)), (.001, (1.30, .30, 0, 160), 3.2)], piecelow3=[(0, (.66, -.12, 0, 80)), (.001, (.66, -.12, 0, -70), 2.6)]), size=dict(piecelow2=.42, piecelow3=.24),
       count=dict(**b2_RED), focus=[(0, (1.7, .8, .4)), (.8, (1.7, .8, .4)), (1.7, (.90, -.03, .12))], fstop=2.8, fx=[dict(k="goldfall", n=26, at=(.7, .5, 0), box=(1.8, .8, 1.8)), MOTES]),
    sh(sec(16.9), "tall", "room", hold((-1.98, -1.62, .28), (-.72, .40, 1.68), 24, "from below the shadow has no more room above its head; only the shadow comes nearer"), dict(Y=[(-1, "b2_hunch", *BINAT), (.25, "r1a_shud", *BINAT, .34), (.72, "b2_shiver", *BINAT, .30), (1.12, "r1a_shud", *BINAT, .26), (1.45, "b2_shiver", *BINAT, .40)], S=[(-1, "b2_ceil", .16, .50, 180), (.10, "b2_down", .16, .50, 180, 1.5)]), look="roomcold", soft=1.7, show=("ceiling",), scale=dict(S=1.75), hold=SHOES, vio=dict(S=2.6), smile=dict(S=.35), eyes=dict(S=[(0, "Y")]), num=dict(t="0", at=(-3.4, -2.6, .3), size=.8, red=1, lum=1.2, light=5.5), fstop=5.6, fx=[GREYM]),
    sh(word("s3", None, -.2), "fingers", "room", push((-2.42, -.88, 1.20), (-1.80, .28, .96), 44, "the whole decision lies in these fingers", by=.14), dict(Y=[(-1, "b2_grip", *BINAT), (.20, "b2_out", *BINAT, .75), (1.45, "b2_let", *BINAT, .50)]), look="roomcold", soft=1.3, fingers=dict(Y=("R", [(0, 1), (1.20, 1), (1.75, .42)])), hold=dict(wpair=[(0, ("Y", "hangR", GRIP)), (1.55, ("Y", "hangR", b2_LOW), .16)]), count=dict(**b2_RED, dim=.6), focus=(-1.84, .25, 1.0), fstop=3.2, fx=[GREYM]),
    sh(word("s3", "And", -.1), "smile", "room", push((-3.05, -.45, 1.50), (-.70, .40, 1.72), 37, "past his bowed head we go to the one who enjoys it", to=((-2.25, -.42, 1.95), (-.25, .47, 2.14), 44), t=(.08, .80)), dict(Y=[(-1, "b5_sag", *BINAT), (.8, "b2_bow", *BINAT, 1.2), (2.05, "r1a_in", *BINAT, .75), (2.85, "b2_bow", *BINAT, .80), (3.7, "b5_sag", *BINAT, 1.)], S=[(-1, "b2_watch", -.10, .50, 180), (.55, "b2_fold", -.10, .50, 180, 1.1), (2.3, "b2_enjoy", -.10, .50, 180, .90), (3.25, "r1a_laugh", -.10, .50, 180, .20), (3.47, "b2_enjoy", -.10, .50, 180, .20), (3.69, "r1a_laugh", -.10, .50, 180, .20), (3.91, "b2_enjoy", -.10, .50, 180, .45)]), look="roomcold", soft=1.3, vio=dict(S=1.6), scale=dict(S=1.45), smile=dict(S=[(0, 0), (.9, 0), (2.1, .6), (3.0, .6), (4.0, 1)]), hold=SHOES, focus=[(0, "Y"), (.5, "Y"), (1.3, "S")], fstop=2.8, eyes=dict(S=[(0, "Y"), (2.5, "camera")]), fx=[GREYM]),
    sh(sec(26.6), "turn", "room", hold((-1.85, -.95, .88), (-1.85, .33, .80), 66, "the worn shoe turns, and time turns with it"), dict(), look="roomcold", soft=1.6, without=("bin",), hold=dict(dshoe=[(0, b2_SHOE(-70 + r1a_V * r1a_T)), (.001, b2_SHOE(-70), r1a_T, 1e-6)]), count=dict(**b2_RED, dim=.5), focus=(-1.85, .33, .9), fstop=2., fx=[GREYM]),
    sh(word("s4", None, -1.), "newshoe", "room", hold((-1.85, -.95, .88), (-1.85, .33, .80), 66, "exactly the same picture, but the shoe is new"), dict(), look="roomgrey", later="a hundred days earlier: grey morning light, the shoe has never been worn", soft=2.0, drain=.4, without=("bin",), hold=dict(dnew=[(0, b2_SHOE(-70)), (.001, b2_SHOE(-70 - r1a_V * 1.6), 1.6, 1e-6), (1.61, b2_SHOE(-150, .30), 1.05)]), focus=(-1.85, .33, .9), fstop=2., fx=[MOTES]),
    sh(word("s4", "They", -.1), "box", "room", hold((.50, -1.50, .44), (1.42, .55, .74), 34, "nothing happens for seven months, so the camera does nothing either"), dict(S=[(-1, "b3_rest", *b3_SH), (.35, "b3_tapa", *b3_SH, .35), (.95, "b3_tapb", *b3_SH, .35), (1.55, "b3_stretch", *b3_SH, .60), (2.55, "b3_rest", *b3_SH, .50), (3.30, "b3_tapa", *b3_SH, .40), (3.95, "b3_tapb", *b3_SH, .35), (4.50, "b3_tapa", *b3_SH, .35), (5.00, "b3_tapb", *b3_SH, .35)]), later="the new shoes have gone into the box, seven months go by", look=("roommorn", "roomrain", 2.0, 3.3), drain=[(0, .60), (1.1, 0), (2.2, 0), (3.3, .35)], hold=dict(shoebox=[(0, (1.32, .30, 0, 35))]), patch=[(0, 0), (1.25, 1), (1.26, 0), (2.5, 1), (2.51, 0), (3.8, 1)], smile=dict(S=[(0, .25), (1.6, .3), (2.8, .7)]), eyes=dict(S=[(0, None), (2.7, "camera")]), fx=[dict(k="motes", n=110), dict(k="goldfall", n=110, at=(.35, 3.3, .8), box=(1.1, .35, 2.2), t=0, dur=2.6), dict(k="storm", n=120, at=(.35, 3.5, 0), box=(1.2, .4, 4), t=2.4), dict(k="dust", t=.62, at=(1.36, .34, .17), size=.25), dict(k="dust", t=1.22, at=(1.36, .34, .17), size=.25)]),
    sh(word("s5", None, -.1), "guitar", "kitchen", push((-2.10, -.95, 1.10), (-1.80, 1.5, .92), 37, "we come closer and see what the guitar is good for now", by=.12), dict(Y=[(-1, "b3_carry", *b3_GU), (.12, "b3_swing", *b3_GU, .30), (.50, "b3_hang", *b3_GU, .38), (1.45, "b3_done", *b3_GU, .40), (2.10, "b3_hips", *b3_GU, .50)]), hold=dict(towel=[(0, ("Y", "hangR")), (.90, (*b3_TOP, -26), .14, 1e-6)]), cling=dict(Y=[(.95, 1.45, "R", (-2.07, 1.565, 1.335))]), eyes=dict(Y=[(0, b3_TOP), (1.7, (-2.05, 1.5, .55))])),
    sh(word("s5", "Nine", -.1), "book", "kitchen", hold((.46, -.04, 1.60), (.36, .50, .77), 36, "from above page nine is only a coaster"), dict(Y=[(-1, "b3_cup0", *CHAIR), (.04, "b3_cup1", *CHAIR, .46), (.54, "b3_cup2", *CHAIR, .20), (.95, "b3_cup3", *CHAIR, .40)]), later="another evening at the kitchen table", hold=dict(spanish=[(0, (.40, .50, .762, 10)), (.74, (.41, .51, .762, 5), .12, 1e-6)], cup=[(0, ("Y", "hangR", TR((.115, 0, -.02)))), (.74, (.34, .50, .852), .06, 1e-6)]), fx=[dict(k="splash", t=.76, at=(.34, .50, .88), size=.07, n=10, col="#7a4a28", crown="#7a4a28")], cling=dict(Y=[(.74, 9, "R", (.225, .50, .872))])),
    sh(word("s5", "diet", -.3), "salad", "kitchen", push((.95, -1.75, 1.28), (.14, .55, .98), 52, "his eyes decide before his hand does", by=.15), dict(Y=[(-1, "b3_glum", *CHAIR), (.25, "b3_poke", *CHAIR, .40), (.95, "b3_spot", *CHAIR, .45), (1.80, "b3_push0", *CHAIR, .28), (2.12, "b3_push1", *CHAIR, .42), (2.58, "b3_grab", *CHAIR, .36), (3.00, "b3_pull", *CHAIR, .50), (3.60, "b3_happy", *CHAIR, .40), (4.10, "r1b_smell", *CHAIR, .45), (4.70, "r1b_guilt", *CHAIR, .35), (5.35, "b3_happy", *CHAIR, .40)]), hold=dict(salad=[(0, (.12, .50, .762)), (2.12, (.07, .79, .762), .42, 1e-6)], pizza=[(0, (.66, .60, .762, -90)), (3.0, (.30, .52, .762, -90), .50, 1e-6)]), eyes=dict(Y=[(0, (.12, .50, .85)), (.95, (.66, .60, .85)), (1.55, (.12, .50, .85)), (2.1, (.62, .58, .85)), (3.2, (.30, .52, .80)), (4.65, (.07, .79, .85)), (5.30, (.30, .52, .80))]), focus="Y"),
    sh(word("s6", None, -.1), "bus1", "busstop", ride("Y", (1.9, -4.1, 1.25), (1.1, 0, 1.15), 32, "we run beside him, and the open door comes nearer", to=((1.5, -3.7, 1.15), (.95, 0, 1.12))),
       dict(Y=go(2.07, b4_X, b4_V, -.2, "wave")), gait=dict(Y="run"), go=dict(bus=[(0, 8.2, 2.1, 0)]), busdoor=[(0, 1), (1.6, 1), (2.1, .7)],
       fx=[rain(), dict(k="splash", t=.95, at=(5.7, -.2, 0), size=.7), dict(k="splash", t=1.6, at=(7.8, -.2, 0), size=.6), breath(every=.5)], blur=.3),
    sh(word("s6", "Eleven", -.1), "eleven", "busstop", push((9.0, -4.2, 1.0), (10.4, .3, 1.12), 37, "he stops, the bus does not: distance grows in one still place", to=((9.2, -3.3, .90), (10.30, .1, 1.00), 38)),
       dict(Y=[(-.6, "e_arm", r1b_X - 1.65, -.2, 0), (-.55, "e_arm", r1b_X + .20, -.2, 0, .62), (.10, "b4_reach", r1b_X + .36, -.2, 0, .32), (.70, "b4_fold", *b4_AT, .40), (1.15, "pant", *b4_AT, .30), (2.05, "b4_after", *b4_AT, .35), (2.75, "pant", *b4_AT, .35)]),
       go=dict(bus=[(0, 8.2, 2.1, 0), (.75, 8.2, 2.1, 0), (3.35, 23., 2.1, 0, (.75, 0.))]), busdoor=[(0, .7), (.42, 0)], eyes=dict(Y=[(0, (11.05, .9, 1.4)), (.8, None), (2.05, (18, 1.5, 1.6)), (2.8, None)]), hit=[.42], hitk=.55,
       fx=[rain(), dict(k="sweat", who="Y", t=.5, dur=2.5), breath(every=.62, size=.9), dict(k="splash", t=.45, at=(9.8, -.15, 0), size=.6), dict(k="spray", t=1.3, at=(7.6, 1.0, 0), size=.7, dur=1.2)]),
    sh(sec(53.2), "child", "busstop", ride("bus", (-2.50, .10, 1.84), (-6.5, -.90, 1.42), 25, "from the child's seat we see how small he gets", to=((-2.62, .02, 1.84), (-6.5, -.30, 1.50)), hand=.5),
       dict(Y=[(-1, "b4_after", *b4_AT), (.35, "b4_wait", *b4_AT, .40), (.80, "b4_wait2", *b4_AT, .28), (1.10, "b4_wait", *b4_AT, .28), (1.40, "b4_wait2", *b4_AT, .28), (1.85, "b4_give", *b4_AT, .60), (2.7, "tired", *b4_AT, .60)]),
       go=dict(bus=[(-.3, 16.4, 2.1, 0), (3.8, 27., 2.1, 0, (.5, 0))]), eyes=dict(Y=[(0, "camera")]), fx=[rain(at=(10, 1, 0)), rain(n=120, at=(15, 1.5, 0))], focus=(9.85, -.2, 1.3), fstop=8.),
    sh(word("s7", None, -.1), "pat", "busstop", push((.25, 3.7, 1.18), (.14, -1.1, .90), 46, "the shadow offers the easiest thing in the world", by=.17),
       dict(S=[(-1, "e_pat0", *SEATS["shadow"]), (.30, "e_pat1", *SEATS["shadow"], .16), (.55, "e_pat0", *SEATS["shadow"], .2), (.95, "e_pat1", *SEATS["shadow"], .16), (1.2, "e_pat0", *SEATS["shadow"], .2), (1.55, "e_pat1", *SEATS["shadow"], .16)], Y=[(-.6, "b4_offer", 2.75, -.42, 180), (-.55, "b4_offer", .72, -.48, 180, 1.55), (1.05, "b4_offer", .66, -.48, 165, .3), (1.40, "b4_tempt", .66, -.48, 150, .45)]),
       later="the bus is gone, he walks back to the shelter", vio=dict(S=1.3), smile=dict(S=[(0, .3), (1.0, .6)]), eyes=dict(S=[(0, "Y"), (1.45, "camera")]), focus="S", fstop=5.6, fx=[rain(at=(0, 1.4, 0)), breath(every=.7, size=.7)]),
    sh(sec(58.8), "splash", "busstop", hold((0., 4.45, 1.50), (0, -1.2, .98), 55, "the still camera lets the bus make the joke"),
       dict(S=[(-1, "sit", *b5_S), (.02, "b5_show", *b5_S, .34), (b5_HIT, "b5_showwet", *b5_S, .10), (1.86, "b5_showstill", *b5_S, .30), (2.40, "sit", *b5_S, .50)],
            Y=[(-1, "b5_plump", *b5_Y), (-.12, "sitslump", *b5_Y, .28), (.28, "b5_hope", *b5_Y, .26), (b5_HIT, "b5_hit", *b5_Y, .09), (1.95, "b5_soak", *b5_Y, .40), (2.45, "sitslump", *b5_Y, .45)]),
       go=dict(bus=[(0, b5_B, 2.1, 0), (3.2, b5_B + b5_V * 3.2, 2.1, 0, (0, 0))]), smile=dict(S=[(0, .6), (b5_HIT, .6), (b5_HIT + .12, 0)]),
       eyes=dict(Y=[(0, None), (.26, (-6, 2.1, 1.7)), (.80, (0, 2.1, 1.6)), (1.05, (7, 2.1, 1.7)), (b5_HIT, None)], S=[(0, None), (.15, (-6, 2.1, 1.7)), (b5_HIT, None), (2.15, "Y")]),
       fx=[*b5_rain(), *b5_wave, *[dict(k="spray", t=b5_HIT + .02 * i, at=q, size=.8, n=60, dur=.6, lean=(0, .35), col="#dfeaff", sheet="#b9cff4", seed=91 + i) for i, q in enumerate(((.45, -.98, 1.02), (-.45, -.98, 1.02), (.30, -.86, .60), (-.58, -.86, .60)))],
           *[b5_drop(*q) for q in ((.40, -.84, 1.92, 1.0), (-.52, -.86, 2.02, 1.0), (-.87, -.90, 2.10, 1.05), (.62, -1.02, 2.20, .42, .28), (-.30, -1.02, 2.32, .42, .28), (.36, -.82, 2.42, 1.0), (-.87, -.90, 2.52, 1.05), (.10, -.42, 2.12, 2.3, .62), (-1.05, -.42, 2.36, 2.3, .62), (1.10, -.42, 2.62, 2.3, .62), (.52, -.84, 2.80, 1.0), (-.45, -.86, 2.72, 1.0))]]),
    sh(word("s8", None, -.1), "overroof", "busstop", push((-.14, -4.25, 1.14), (.10, 8., 1.95), 50, "under the roof edge the hill comes up behind his head, it was there all the time", to=((-.02, -2.62, .86), (.40, 8., 4.22), 53), t=(.02, .82), ease=(.35, .5), hand=.12),
       dict(S=[(-1, "sit", *b5_S), (.25, "r1c_peek", *b5_S, .45), (.95, "r1c_follow", *b5_S, .45), (1.55, "b5_sink", *b5_S, .75)], Y=[(-1, "sitslump", *b5_Y), (.45, "b5_half", *b5_Y, .45), (1.15, "b5_see", *b5_Y, .60)]), eyes=dict(Y=[(0, None), (1.05, (6, 84, 44))]),
       fx=[*b5_dusk, *b5_rain(170, 0)[:1], b5_drop(.40, -.84, .5, 1.0), b5_drop(-.52, -.86, .9, 1.0)], focus=[(0, "Y"), (1.2, "Y"), (1.9, 40.)], fstop=4.),
    sh(word("s8", "And", -.1), "standup", "busstop", push((-.10, 4.30, 1.15), (.10, -1.0, 1.02), 53, "he leaves the picture, we stay with the shadow and the empty place it cannot understand", to=((-.02, 2.75, 1.05), (-.10, -1.2, .92), 53), t=(.42, 1.), hand=.1),
       dict(S=[(-1, "sit", *b5_S), (.62, "b5_pat0", *b5_S, .26), (.94, "b5_pat1", *b5_S, .14), (1.12, "b5_pat0", *b5_S, .18), (1.36, "b5_pat1", *b5_S, .14), (1.56, "b5_pat0", *b5_S, .20), (2.05, "b5_pat1", *b5_S, .18), (2.45, "b5_pat0", *b5_S, .30), (3.00, "b5_pat1", *b5_S, .22), (3.30, "b5_pat2", *b5_S, .40)],
            Y=[(-1, "b5_see", *b5_Y), (.06, "b5_lean", *b5_Y, .30), (.38, "b5_push", .45, -.82, 90, .24), (.62, "b5_tall", .45, -.82, 90, .34), (1.20, "b5_tall", .62, -.46, 40, .32), (1.50, "stand", 5.2, -.20, 0, 2.45)]),
       eyes=dict(Y=[(0, (6, 84, 44)), (.10, None), (.70, (6, 84, 44)), (1.20, None)], S=[(0, "Y"), (2.95, (.09, -1.25, .5))]), smile=dict(S=[(0, .45), (1.5, .45), (2.3, 0)]), vio=dict(S=1.8), focus="S", fstop=8.,
       fx=[*b5_rain(), breath(every=.8, size=.6), *[b5_drop(*q) for q in ((.40, -.60, .80, 1.1), (.60, -1.02, .55, .42, .28), (.42, -1.02, 1.5, .42, .28), (.10, -.42, 1.2, 2.3, .62), (-1.05, -.42, 2.1, 2.3, .62), (-.52, -.86, 1.9, 1.0), (.55, -1.02, 2.7, .42, .28), (.95, -.42, 3.2, 2.3, .62))]], blur=.3),
    sh(sec(68.2), "wetrun", "road", b5_with("Y", [(0, (.95, -2.75, .26), (.34, 0, .84), 35), (.46, (1.05, -3.2, .55), (.44, 0, .98), 35), (1., (.95, -3.6, .85), (.42, 0, 1.04), 34)], "from the new shoes in the water up to his arms: he is much too fast"),
       dict(Y=[(b5_T0, "fx_panic", *b5_run[0][2:]), (b5_T0 + .05, "fx_panic", *b5_run[1][2:])]), armk=dict(Y=1.06), feet=NEW, belt=NOBELT, fx=[rain(who="Y"), *b5_water(b5_S_, 3.8), breath(every=.42, size=.6)], blur=.4),
    sh(sec(71.6), "slope", "hill", b6_with("Y", [(0, (1.0, -3.5, 1.45), (.35, 0, 1.12), 45), (.45, (.9, -3.4, 1.25), (.30, 0, 1.00), 44), (1., (.35, -3.5, .80), (.75, 0, 1.38), 33)], "the camera gets lower while the hill gets heavier"), dict(Y=[(-.80, "b6_bent", -10.6, 0, 0), (-.75, "b6_bent", -4.0, 0, 0, 3.05), (2.36, "b6_knees", -4.0, 0, 0, .24), (2.66, "b6_knees2", -4.0, 0, 0, .26), (2.94, "b6_heavy", -2.2, 0, 0, 2.25)]), look="hillrain", gait=dict(Y={1: "run", 4: "trudge"}), feet=NEW, belt=NOBELT, eyes=dict(Y=[(0, None), (2.6, b6_HEAD)]), fx=[hillrain(), dict(k="sweat", who="Y", t=0, dur=6), breath(every=.45, size=.6), *b6_water(b6_steps(-.75, 3.05, -10.6, -4.0))]),
    sh(word("s9", None, -.5), "fall", "hill", push((1.0, -4.5, HILL(1.0, 0) + .85), (-.55, 0, .98), 41, "we go down to the ground together with him", by=.14), dict(Y=[(-.6, "b6_heavy", -2.95, 0, 0), (-.5, "b6_heavy", *FALL, 1.7), (1.22, "b1_catch", *FALL, .15), (1.38, "b1_dive", *FALL, .22), (1.60, "b1_smash", *FALL, .10), (1.71, "b6_bounce", *FALL, .13), (1.86, "b6_drop", *FALL, .16), (2.20, "b1_down", *FALL, .50)]), look="hillrain", gait=dict(Y="trudge"), feet=NEW, belt=NOBELT, eyes=dict(Y=[(0, b6_HEAD), (1.2, None)]), hit=[1.64], hitk=.9, fx=[hillrain(), breath(every=.5, size=.6), dict(k="splash", t=1.64, at=up(.05, -.05), size=1.0), *b6_water([(1.64, .10, -.25), (1.66, -.35, -.10)], .9, 60)], blur=.3),
    sh(word("s9", "You", -.1), "lamp1", "hill", push(*LAMPCAM, "he believed it was over, but the hill has only begun", to=((-5.6, -12.5, 2.6), (1.4, 3., 4.0), 30), t=(.30, 1.)), dict(Y=[(-1, "b1_down", *FALL), (.10, "b6_heave", *FALL, .50), (.95, "b6_try", *FALL, .60), (2.25, "b6_drop", *FALL, .20), (2.75, "b6_heave", *FALL, .60), (3.8, "b1_spent", *FALL, .80), (4.95, "b6_try", *FALL, .50), (5.50, "r1c_sit", *ONBACK, .65), (6.25, "r1c_back", *ONBACK, .35), (6.55, "b6_out", *ONBACK, .35), (7.00, "b6_in", *ONBACK, .45), (7.50, "b6_out", *ONBACK, .45)]), look="hillrain", feet=NEW, belt=NOBELT, noblob=1, eyes=dict(Y=[(0, None), (1.1, (30., 20., 26.)), (2.2, None)]), fx=[hillrain(n=340), breath(), dict(k="splash", t=2.40, at=up(.25, -.05), size=.35)]),
    sh(word("s10", None, -.2), "back", "hill", hold((-.30, .24, 4.15), (-.30, .38, 0.), 45, "past the head of the lamp we look down at someone who can only breathe"), dict(Y=[(-1, "b6_out", *ONBACK), (-.1, "b6_in", *ONBACK, .30), (.24, "b6_out", *ONBACK, .32), (.60, "b6_in", *ONBACK, .36), (1.0, "b6_out", *ONBACK, .42), (1.48, "b6_in", *ONBACK, .50), (2.05, "b6_out", *ONBACK, .60)]), look="hillrain", feet=NEW, belt=NOBELT, noblob=1, noant=1, eyes=dict(Y=[(0, b6_HEAD)]), fx=[hillrain(n=200), breath(every=.8, size=.6)]),
    sh(word("s10", "Then", -.1), "finger", "hill", push((-1.55, -1.45, HILL(-1.55, 0) + .80), (-.20, .40, .92), 31, "one finger against a broken lamp: the first promise", by=.20), dict(Y=[(-1, "b7_lie", *ONBACK), (.45, "b7_heavy", *ONBACK, .55), (1.05, "b7_point", *ONBACK, .75), (2.15, "b7_point2", *ONBACK, .22), (3.3, "b7_point3", *ONBACK, .8), (4.7, "b7_point2", *ONBACK, .7)]), look="hillrain", feet=NEW, belt=NOBELT, noblob=1, noant=1, fingers=dict(Y=("R", [(0, .3), (1.6, .45), (2.15, .95)])), num=dict(t="I", at=(-.41, .20, .775), size=[(0, .001), (2.18, .001), (2.36, .19)], turn=-42, lum=.7, light=0.), fx=[hillrain(n=180), breath(every=1.2)]),
    sh(word("s11", None, -.2), "bedside", "room", hold((1.32, -2.20, 1.59), (1.70, .9, .94), 44, "the bed is warm and somebody already holds the blanket"), dict(S=[(-1, "b7_offer", 2.28, 1.25, -90), (.05, "b7_offer2", 2.28, 1.25, -90, .5), (1.5, "b7_offer3", 2.28, 1.25, -90, .6)], Y=[(-1, "b7_see", 1.18, .58, 20), (.62, "b7_no", 1.42, .66, -95, .5), (1.15, "b7_sat", 1.80, .72, -180, .75)]), look="roomrain", quilt=1, soft=1.6, z=dict(S=.44), vio=dict(S=1.3), noblob=1, noant=1, smile=dict(S=[(1.1, .6), (1.8, .05)]), hold=dict(blanket=[(0, ("S", "hangR", TR((0, 0, -.02)) @ RZ(.25)))]), size=dict(blanket=.95), eyes=dict(S=[(0, "Y")], Y=[(0, "S"), (.95, (.3, -.6, 1.0))]), fx=[MOTES]),
    sh(word("s11", "This", -.1), "alarm", "room", push((.45, -.55, 1.02), (1.50, 1.05, .82), 44, "the picture leaves the warm bed and goes to the clock, like his decision", to=((.78, .42, .86), (1.33, 1.32, .72), 46), t=(.10, .75)), dict(Y=[(-1, "b7_sat", *BESIDE), (.20, "b7_wind0", *BESIDE, .55), (.95, "b7_wind1", *BESIDE, .20), (1.25, "b7_wind0", *BESIDE, .18), (1.50, "b7_wind1", *BESIDE, .20), (1.80, "b7_wind0", *BESIDE, .18), (2.05, "b7_wind1", *BESIDE, .22), (2.45, "b7_over", *BESIDE, .30), (2.90, "b7_top", *BESIDE, .22), (3.40, "r1d_lift", *BESIDE, .25), (3.75, "r1d_rest", *BESIDE, .30)]), look="roomrain", soft=1.4, fstop=2.4, focus=[(0, (1.95, 1.0, .6)), (.7, (1.95, 1.0, .6)), (1.2, (1.28, 1.32, .70))], eyes=dict(Y=[(0, (.80, .20, 1.0)), (.25, (1.0, .85, .75))]), fx=[MOTES]),
    sh(word("s12", None, -.1), "phone1", "room", hold((1.88, -.09, 1.43), (1.42, .50, 1.14), 45, "over his shoulder we read his first number with him, only the number moves"), dict(Y=[(-1, "b7_read", *BESIDE), (.85, "b7_tap0", *BESIDE, .4), (1.40, "b7_tap1", *BESIDE, .16), (1.72, "b7_tap0", *BESIDE, .25), (2.1, "b7_lift", *BESIDE, .6)]), look="roomrain", hold=b7_PH, phone=[(0, "1")], num=dict(t="1", at=[(0, (1.40, .46, 1.11)), (1.6, (1.40, .46, 1.11)), (3.62, b7_OFF)], size=[(0, .001), (1.55, .001), (1.75, .07), (3.4, .16)], turn=42), eyes=dict(Y=[(0, (1.36, .50, 1.1)), (2.3, (1.28, .54, 1.3))]), fx=[MOTES], focus=(1.38, .50, 1.1), fstop=4.),
    sh(word("s12", "Miss", -.1), "one", "room", push((.10, -.40, 1.28), (1.45, .90, .95), 37, "we follow the little number to its place beside the clock", to=((.52, .02, 1.10), (1.50, 1.02, .88), 35), t=(.10, .70)), dict(Y=[(-1, "b7_lift", *BESIDE), (.10, "b7_after", *BESIDE, .5), (.85, "b7_after2", *BESIDE, .7), (2.3, "b7_calm", *BESIDE, .7)]), look="roomrain", soft=1.4, hold=b7_PH, phone=[(0, "1"), (1.75, "dark")], num=dict(t="1", at=[(0, b7_OFF), (.5, (1.18, .78, 1.34)), (1.05, (1.26, 1.06, 1.08)), (1.60, b7_ONE), (1.73, (1.48, 1.20, .555)), (1.88, b7_ONE)], size=.16, turn=-30, light=2.5), eyes=dict(Y=[(0, (1.05, .55, 1.32)), (.7, (1.05, .80, 1.0)), (1.4, (1.18, .95, .75))]), fx=[MOTES], focus=[(0, "Y"), (1.0, "Y"), (1.7, (1.4, 1.25, .6))], fstop=4.),
    sh(sec(109.9), "night1", "room", hold((-.10, -1.00, 1.30), (1.72, 1.25, .72), 45, "everything rests, only the little number stays awake"), dict(Y=[(-1, "r1d_out", *r1d_BED), (.05, "r1d_in", *r1d_BED, .85), (1.0, "r1d_turn", *r1d_BED, .70), (1.75, "r1d_turnin", *r1d_BED, .80), (2.65, "r1d_turn", *r1d_BED, .85)]), look=("roomrain", "roomblue", .12, .50), later="the lamp goes out, he is in bed", soft=1.4, z=dict(Y=.44), quilt=1, noblob=1, noant=1, num=dict(t="1", at=b7_ONE, size=.16, turn=-25, lum=[(0, 1.3), (1.5, 1.8), (3.0, 1.3)], light=3.5), fx=[dict(k="storm", n=150, at=(.35, 4.6, 0), box=(2.4, 1.2, 5)), MOTES], fstop=5.6),
    sh(sec(113), "foot", "room", push((.42, -.40, .78), (1.62, 1.08, .46), 40, "the whole fight is one foot, so we watch only that", to=((.55, -.20, .56), (1.52, 1.00, .30), 42), t=(.45, 1.)),
       dict(Y=[(-1, "b8_under", *LIE), (.12, "b8_heard", *LIE, .14), (.30, "b8_out", *b8_BED, .28), (.60, "b8_toes", *b8_BED, .12), (.80, "b8_in", *LIE, .20), (1.28, "b8_out", *b8_BED, .26), (1.58, "b8_floor", *b8_BED, .32)]),
       look="roomrain", later="the next morning", z=dict(Y=.44), quilt=1, ring=[(0, 1.2)], noblob=1, noant=1, num=dict(t="1", at=(1.48, 1.20, .505), size=.14, turn=-15), fx=[dict(k="storm", n=170, at=(.35, 4.6, 0), box=(2.4, 1.2, 5))]),
    sh(word("s13", "rains", -.2), "puddle", "road", push((-7.6, -3.6, .40), (-8.0, -1.2, .70), 34, "the foot from the bed lands in the cold water", by=-.10), dict(Y=go(3.4, -8.35, 2.6, -1.2, "hunch")), feet=NEW, hit=[.14], hitk=.4,
       fx=[rain(who="Y"), dict(k="spray", t=.14, at=(-7.95, -1.28, 0), size=1., n=110, col="#bcd6ff", sheet="#b4ccec"), dict(k="splash", t=.14, at=(-7.95, -1.28, 0), size=.8)], blur=.3),
    sh(word("s13", "four", -.4), "stairs", "stairs", push((1.05, -3.3, 1.70), (-.95, .2, 1.66), 37, "step by step backwards, the stairs are bigger than he is", to=((-.35, -2.15, 1.80), (-1.32, .25, 1.72), 41), t=(.08, .75)),
       dict(Y=[(-1, "b8_hold", -1.90, .30, 180), (.35, "b8_feel", -1.90, .30, 180, .50), (.95, "b8_down", -1.62, .30, 180, .42), (1.50, "b8_hold", -1.62, .30, 180, .38), (2.30, "b8_feel", -1.62, .30, 180, .60), (3.00, "b8_down", -1.34, .30, 180, .42), (3.60, "b8_legs", -1.34, .30, 180, .40), (4.40, "b8_legs2", -1.34, .30, 180, .35), (5.30, "b8_give", -1.34, .30, 180, .55)]), feet=NEW, focus="Y"),
    sh(word("s14", None, -.2), "door", "stairs", hold((.76, -2.33, 1.39), (1.90, -.20, 1.20), 36, "warm on one side, cold on the other, he stands exactly between"),
       dict(Y=[(-1, "b8_cold", 2.38, -.25, 0), (.10, "b8_cold2", 2.38, -.25, 0, .16), (.30, "b8_cold", 2.38, -.25, 0, .16), (.50, "b8_cold2", 2.38, -.25, 0, .16), (.90, "b8_back", 2.38, -.25, -55, .50), (1.75, "b8_want", 2.36, -.25, -75, .60)], S=[(-1, "e_blanketarm", 1.28, -.15, 0), (.55, "b8_offer", 1.28, -.15, 0, .55), (1.25, "r1d_shake", 1.28, -.15, 0, .22), (1.52, "b8_offer", 1.28, -.15, 0, .20), (1.80, "b8_offer2", 1.28, -.15, 0, .50)]),
       leaf=1, later="he has come down the rest of the stairs", vio=dict(S=1.9), feet=NEW, hold=dict(blanket=[(0, ("S", "hangR", TR((-.10, 0, .02))))]), smile=dict(S=[(0, .3), (1.2, .7)]), eyes=dict(Y=[(0, (8, -.3, 1.4)), (.90, (1.7, -.50, 1.15))], S=[(0, "Y")]), fx=[breath(every=1.)]),
    sh(sec(126.3), "shut", "stairs", push((5.5, -.95, 1.35), (2.6, 0, 1.18), 38, "he passes us, and we go to the door until nothing is left of the talk but wood", to=((3.68, -.28, 1.28), (2.93, -.255, 1.25), 48), t=(.42, .93)), dict(Y=[(-1, "stand", 2.40, -.25, 0), (.05, "e_scarfup", 2.40, -.25, 0, .32), (.65, "hunch", 6.25, .85, 12, 2.1)], S=[(-1, "b8_offer2", 1.25, -.42, 0), (.35, "b8_offer", 1.25, -.42, 0, .45), (.95, "e_blanketarm", 1.25, -.42, 6, .55), (1.50, "r2a_sink", 1.25, -.42, 6, .95)]), leaf=[(0, 1), (1.45, 1), (2.0, 0)], hit=[2.0], hitk=.4, blur=.3, feet=NEW, belt=dict(Y=1), smile=dict(S=[(0, .7), (.8, .6), (1.5, .1)]), hold=dict(blanket=[(0, ("S", "hangR", TR((-.10, 0, .02))))]), eyes=dict(S=[(0, "Y")]), fx=[breath(every=1.)]),
    sh(word("s15", None, -.2), "frost", "canal", ride("Y", (.3, -4.0, 1.05), (-.95, 0, 1.05), 34, "we go at his slow speed and leave room behind him, because somebody comes from there"), dict(Y=go(6., -16.6, 2.5, .30, "b9_over"), R=go(6., -23.8, 4.5, -.40, "b8_proud")), feet=NEW, eyes=dict(Y=[(0, (86., 143., 1.6)), (.80, "R")]), fx=[*[breath(every=.62, size=q) for q in (.8, 1.05, 1.3)], *b9_ICE]),
    sh(word("s15", "And", -.1), "pass", "canal", b9_beside("R", 4.5, [(0, (3.9, -2.9, .98), (1.7, 0, 1.02), 35), (1.5, (3.1, -3.0, .92), (.70, 0, 1.02), 35), (3.0, (2.5, -2.9, .82), (-.45, .1, .98), 35), (4.5, (2.6, -2.9, .85), (-.45, .1, .98), 35), (6.3, (2.6, -2.9, 1.0), (-.38, -.89, .95), 36)], (3.9, 1.6), "the camera leaves him for the one who is faster; from the front we see him get small behind her"),
       dict(Y=[(-.85, "hunch", -14.25, .35, 0), (-.8, "b9_try", -9.0, .35, 0, 2.1), (1.3, "r1e_run1", -3.0, .35, 0, 2.0), (3.3, "r1e_drop", 1.0, .35, 0, 1.9), (5.2, "tired", 1.8, .30, 25, .75), (6.0, "b9_spent", 1.8, .30, 25, .35), (6.40, "b9_spent2", 1.8, .30, 25, .26), (6.69, "b9_spent", 1.8, .30, 25, .26), (6.97, "b9_spent2", 1.8, .30, 25, .26), (7.25, "b9_spent", 1.8, .30, 25, .30), (7.57, "b9_spent2", 1.8, .30, 25, .26)],
            R=[(-.85, "b8_proud", -19.33, -.40, 0), (-.8, "r1e_go", 8.35, -.40, 0, 6.15), (5.35, "b8_proud", 15.0, .10, 0, 3.6)]), feet=NEW, eyes=dict(Y=[(0, "R"), (4.2, None), (6.3, "R")]), fx=[breath(every=.5, size=.85), *b9_ICE], fstop=4., blur=.3),
    sh(word("s16", None, -.1), "tie", "canal", hold((-.6, -3.0, 1.15), (3.73, -.50, .98), 38, "one look down the path: he is at the end, she has only begun"), dict(Y=[(-1, "pant", 2.0, .1, 0), (.95, "e_hipslook2", 2.0, .1, 0, .42)], R=go(5., 13.3, 4.5, .10, "b8_proud")), feet=NEW, eyes=dict(Y=[(0, None), (.25, "R"), (.95, (-8, -3, 1.6)), (1.55, (3, -9, 1.3))]), fx=[*[breath(every=.62, size=q) for q in (.8, 1.05, 1.3)], *b9_ICE], focus="Y", fstop=5.6),
    sh(word("s16", "You", -.1), "duck", "canal", hold((1.55, -2.5, .50), (2.91, .17, .64), 34, "the joke needs a camera that does not blink: only the duck moves"), dict(Y=[(-1, "stand", 2.0, .1, 0), (-.25, "e_tieknee", 2.0, .1, 0, .6), (.50, "b9_lace1", 2.0, .1, 0, .20), (.76, "b9_lace0", 2.0, .1, 0, .18), (1.0, "b9_lace1", 2.0, .1, 0, .20), (1.25, "b9_lace0", 2.0, .1, 0, .18), (1.52, "b9_caught", 2.0, .1, 0, .30), (2.25, "b9_lace1", 2.0, .1, 0, .18), (2.48, "e_tieknee", 2.0, .1, 0, .18)]), feet=NEW, eyes=dict(Y=[(0, None), (1.48, (2.92, -.72, .35)), (2.22, None)]),
       go=dict(duck2=[(0, *b9_FAR, 0)]), hold=dict(duck=[(0, b9_dk(3.10, -.84, 95)), (.50, b9_dk(3.10, -.84, 160, .08), .24), (.95, b9_dk(3.02, -.78, 170, -.13), .16), (1.12, b9_dk(2.95, -.74, 174, .13), .16), (1.29, b9_dk(2.92, -.72, 175), .14), (1.85, b9_dk(2.92, -.72, 175, .26, -.10), .20)]), fx=[breath(every=.8, size=.7), *b9_ICE], fstop=5.6),
    sh(sec(143.6), "goon", "canal", push((-.4, -3.0, 1.0), (3.2, .2, 1.05), 34, "he goes on although nobody would have seen it", to=((1.1, -2.7, 1.12), (5.6, .2, 1.12), 36), t=(.30, 1.)),
       dict(Y=[(-1, "e_tieknee", 2.0, .1, 0), (.08, "b10_peek", 2.0, .1, 0, .30), (.62, "b10_press", 2.0, .1, 0, .34), (.98, "b10_up", 2.0, .1, 0, .42), (1.55, "hunch", 9.6, .1, 0, 3.6)]), feet=NEW,
       go=dict(duck2=[(0, *b9_FAR, 0)]), hold=dict(duck=[(0, b9_dk(2.92, -.72, 175, .26, -.10)), (.50, b9_dk(2.92, -.72, 175), .20), (1.75, b9_dk(2.94, -.74, 95, .10), .30), (2.25, b9_dk(2.98, -.74, 20, -.10), .30), (2.65, b9_dk(2.98, -.74, 8, .24, -.08), .22)]),
       eyes=dict(Y=[(0, None), (.10, (16, .2, 1.4)), (.60, None), (1.1, (18, 0, 1.6))]), fx=[breath(every=.8), *b9_ICE]),
    sh(word("s17", None, -.2), "lampa", "hill", hold(*LAMPCAM, "always the same picture, so only he can change"),
       dict(Y=[(-1, "b10_flat", *FALL), (.10, "b10_reach", *FALL, .50), (.78, "b10_flat", *FALL, .20), (1.12, "b10_heave", *FALL, .32), (1.48, "b10_flat", *FALL, .32), (1.84, "b10_heave", *FALL, .32)]), look="hillrain", feet=NEW, noblob=1, noant=1,
       fx=[hillrain(), breath(every=.72, size=.8), dict(k="splash", t=.90, at=up(.55, -.27), size=.35)]),
    sh(sec(150.2), "lampb", "hill", hold(*LAMPCAM, "always the same picture, this time he kneels"),
       dict(Y=[(-1, "b10_blow", -.45, 0, 0), (.08, "b10_sink", -.45, 0, 0, .36), (.72, "b10_gasp", -.45, 0, 0, .48), (1.36, "b10_blow", -.45, 0, 0, .50)]), look="hillfog", later="another morning", feet=NEW, noblob=1, noant=1, fx=[breath(every=9., size=1.5) | dict(t=1.38), breath(every=9., size=.9) | dict(t=.30)]),
    sh(sec(152.3), "lampc", "hill", hold(*LAMPCAM, "always the same picture, this time he stands"),
       dict(Y=[(-1, "pant", -.45, 0, 0), (.66, "b10_gust", -.55, 0, 0, .24), (1.32, "pant", -.55, 0, 0, .40)]), look="hillwind", later="another morning", feet=NEW, wind=(-1.2, .2), fx=[dict(k="leaves", n=90, at=(0, 0, 1), box=(6, 2, 3)), breath(every=.62)]),
    sh(sec(154.4), "lampd", "hill", hold(*LAMPCAM, "always the same picture, and now he looks up"),
       dict(Y=[(-1, "b10_lean", *b10_POLE), (.50, "b10_head", *b10_POLE, .75), (1.45, "b10_tall", *b10_POLE, .80)]), look="hillclear", feet=USED, eyes=dict(Y=[(0, None), (.55, (14, 2, 9))]), later="another morning, weeks after the windy one",
       fx=[breath(every=1.2), dict(k="leaves", n=26, at=(-.3, -.6, .2), box=(4.5, 1.6, 3.2)), dict(k="leaves", n=26, at=(-.8, -2.2, 0), box=(2.4, .8, 2.6), seed=7)]),
    sh(sec(157), "past1", "hill", hold(*LAMPCAM, "the camera waits for him to stop, and he does not"), dict(Y=go(6., -8.2, 2.9, 0, "b8_proud")), look="hillclear", gait=dict(Y="run"), feet=USED,
       eyes=dict(Y=[(1.5, (b10_KERB, -1.6, 1.0)), (3.75, None)]), smile=dict(Y=[(1.6, 0), (2.2, .7)]), size=dict(duck=1.35),
       hold=dict(duck=[(0, (b10_KERB, -1.62, .115, 175)), (.25, (b10_KERB - .16, -1.62, .115, 180), .24, .06), (.62, (b10_KERB, -1.62, .115, 170), .24, .06), (1.0, (b10_KERB, -1.62, .115, 150), .25), (2.55, (b10_KERB, -1.62, .115, 195), .22), (3.35, (b10_KERB + .05, -1.62, .115, 90), .26, .07), (3.80, (b10_KERB + .10, -1.62, .115, 15), .26, .05), (5.45, (b10_KERB + .10, -1.62, .115, 165), .35),
                      # nobody else comes: it hops after him, twice, and gives up too
                      (6.05, (b10_KERB + .10, -1.62, .115, 15), .28), (6.42, (b10_KERB + .30, -1.62, .115, 10), .26, .09), (6.80, (b10_KERB + .50, -1.62, .115, 10), .26, .09), (7.25, (b10_KERB + .50, -1.62, .115, 160), .32)]),
       later="another morning: this time he does not stop",
       fx=[breath(every=.9), dict(k="leaves", n=40, at=(-.3, -.6, .2), box=(4.5, 1.6, 3.2)), dict(k="leaves", n=34, at=(-.8, -2.2, 0), box=(2.4, .8, 2.6), seed=7),   # the light wind of lampd goes on, so the picture lives before he comes
                                  dict(k="leaves", t=2.75, n=26, at=(.3, .3, .1), box=(2.2, .9, 1.9)), dict(k="leaves", t=2.9, n=44, at=(.2, -.8, .2), box=(4.2, 1.4, 2.8)), dict(k="leaves", t=3.1, n=28, at=(-.8, -2.2, 0), box=(2.4, .8, 2.6), seed=7)]),
    sh(sec(164.2), "nobird", "hill", push(up(4.1, -3.7, 1.25), up(8.35, .1, 1.05), 52, "far above he notices that something is missing", by=.17),
       dict(Y=[(-.8, "b8_proud", 5.6, 0, 0), (-.7, "b8_proud", b11_X, 0, 0, 1.2), (.52, "b11_brake", b11_X, 0, 0, .22), (.95, "b11_back", b11_X, 0, 0, .50), (1.90, "b11_kerb", b11_X, 0, -105, .60), (2.95, "b11_other", b11_X, 0, -105, .50), (3.75, "b11_huh", b11_X, 0, -105, .45)]),
       later="the same run, further up the hill", look="hillclear", feet=USED, eyes=dict(Y=[(0, None), (1.95, up(7.9, -1.65, .1)), (2.85, None)]), fx=[breath(every=.8), dict(k="leaves", t=0, n=30, at=up(8, .5, .6), box=(5, 2, 1.6)), dict(k="dust", t=.55, at=up(8.15, -.1), size=.3)]),
    sh(word("s18", "The", -.2), "lampknow", "hill", hold(up(-2.0, -1.13, 3.0), (.75, .68, 2.75), 42, "the lamp is the only witness, so it gets the picture and we keep still"),
       dict(Y=[(-1, "b11_huh", b11_X, 0, -105), (1.05, "ready", b11_X, 0, 0, .45), (1.55, "b8_proud", 14.5, 0, 0, 2.6)]), look="hillclear", feet=USED, focus=(-.80, .95, 2.4), fstop=2.8,
       fx=[dict(k="leaves", n=44, at=(1.4, .8, 1.5), box=(3.0, 1.5, 2.6)), dict(k="leaves", t=0, n=36, at=(-.4, .8, 1.9), box=(2.4, .9, 1.6))]),
    sh(sec(172.5), "toast", "busstop", ride("Y", (1.9, -4.1, 1.25), (1.1, 0, 1.15), 32, "the same picture as the evening of the eleven steps, now it is easy", to=((.9, -3.1, 1.25), (.35, .3, 1.18))),
       dict(Y=[(-.85, "b11_jog", 1.1, -.2, 0), (-.8, "b11_jog", b11_DOOR - .1, .15, 0, 4.0), (3.22, "b11_atdoor", b11_DOOR, .48, 80, .50), (3.76, "b11_step", b11_DOOR, .48, 80, .34)]),
       look="busmorn", feet=USED, belt=dict(Y=0), hold=b11_TOAST, size=dict(toast=1.8), smile=dict(Y=.6), gait=dict(Y="run"), eyes=dict(Y=[(0, None), (3.2, (11.05, 1.6, 1.9))]),
       go=dict(bus=[(0, 3.6, 2.1, 0), (2.9, 8.2, 2.1, 0, (0., .6))]), busdoor=[(0, 0), (2.5, 0), (3.1, 1)], fx=[breath(every=.8)]),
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
    sh(word("s21", "laugh", -.3), "laugh", "den", hold((.34, -1.45, 2.42), (-.04, 1.40, .77), 47, "from above the table we see him land; the camera stays, he is the one who falls out of it"),
       dict(Y=[(-1, "b13_r", *SOFA), (-.10, "b13_burst", *SOFA, .22), (.14, "b13_back", *SOFA, .18), (.34, "b13_slide", *b13_FL, .16), (.51, "b13_floor1", *b13_FL, .15), (.74, "b13_floor2", *b13_FL, .17), (.93, "b13_floor3", *b13_FL, .17), (1.12, "b13_floor4", *b13_FL, .17), (1.31, "b13_floor1", *b13_FL, .18), (1.50, "b13_floor2", *b13_FL, .18), (1.70, "b13_floor3", *b13_FL, .20), (1.92, "b13_floor4", *b13_FL, .20), (2.14, "b13_floor1", *b13_FL, .22), (2.38, "b13_floor2", *b13_FL, .24), (2.64, "b13_floor3", *b13_FL, .26)],
            F1=[(-1, "b13_r", *b13_F1), *b13_loop("b13_ha2", "b13_ha1", b13_F1, .30, 2.9, .24)], F2=[(-1, "b13_r", *b13_F2), *b13_loop("b13_ha1", "b13_ha2", b13_F2, .46, 2.9, .26)], F3=[(-1, "b13_r", *b13_F3), *b13_loop("b13_ha1", "b13_ha2", b13_F3, .36, 2.9, .25)]),
       z=FZ, eyes={n: [(0, b13_TV), (.22, "Y")] for n in ("F1", "F2", "F3")}, size=dict(pad=1.2), hold=dict(pad=[(0, ("Y", "both")), (.24, b13_PAD, .55, .75, 1)], **PADS), hit=[.62], hitk=.5,
       fx=[dict(k="shards", t=.38, at=(-.02, .72, .56), n=38, size=.80, v=(0, .1, 3.4), col="#fff0c0"), dict(k="shards", t=.42, at=(-.02, .72, .56), n=16, size=.5, v=(.2, -.2, 4.2), col="#ffd98a"), dict(k="dust", t=.64, at=(0, 1.12, .02), size=.6)]),
    sh(word("s21", "And", .15), "leave", "den", hold((-.34, -3.05, 1.50), (.40, 1.6, .98), 51, "one quiet picture holds the friends and the door, he walks from the one to the other"),
       dict(Y=[(-1, "b13_ready", 0, 1.62, -90), (-.05, "b13_lean", 0, 1.62, -90, .30), (.25, "b13_push", 0, 1.30, -80, .22), (.47, "b13_up", 0, 1.30, -60, .30), (.80, "stand", 1.50, .72, -15, 1.10), (1.95, "b13_bye", 1.50, .72, 150, .30), (2.24, "b13_bye2", 1.50, .72, 150, .17), (2.42, "b13_byewalk", 2.20, 2.55, 80, 1.50)],
            F1=[(-1, "gamepad", *b13_F1), (.80, "b13_v1", *b13_F1, .35), *b13_loop("b13_v2", "b13_v1", b13_F1, 1.25, 3.9, .27)], F2=[(-1, "gamepad", *b13_F2), (1.55, "b13_w1", *b13_F2, .35), *b13_loop("b13_w2", "b13_w1", b13_F2, 1.95, 3.9, .30)], F3=[(-1, "gamepad", *b13_F3), (1.05, "b13_v1", *b13_F3, .35), *b13_loop("b13_v2", "b13_v1", b13_F3, 1.5, 3.9, .25)]),
       z=FZ, eyes=dict(F1=[(0, "Y")], F2=[(.2, "Y")], F3=[(.3, "Y")], Y=[(0, None), (.55, "F1"), (.85, None), (1.95, "F1"), (2.6, None)]), size=dict(pad=1.2), fstop=5.,
       hold=dict(pad=[(0, b13_PAD)], pad1=[(0, ("F1", "both")), (.80, ("F1", "hangR"), .2)], pad2=[(0, ("F2", "both")), (1.55, ("F2", "hangL"), .2)], pad3=[(0, ("F3", "both")), (1.05, ("F3", "hangR"), .2)])),
    sh(sec(202.5), "seat", "den", push((.42, -1.15, 1.42), (.02, 1.6, 1.00), 38, "the room is empty, we come down to the one thing it looks at", to=((.30, -.55, 1.16), (.0, 1.66, .80), 46), t=(.15, 1.)),
       dict(S=[(-1, "b13_s0", -.30, 1.30, -90), (.45, "b13_s1", -.30, 1.38, -90, .32), (.76, "b13_s2", *b13_S, .22), (1.0, "b13_s3", *b13_S, .35), (1.55, "b13_s4", *b13_S, .55), (2.3, "b13_s5", *b13_S, .7)]),
       size=dict(pad=1.2), hold=dict(pad=[(0, b13_PAD)]), eyes=dict(S=[(0, (2.2, 2.4, 1.4)), (.45, None), (1.5, (.42, 1.05, .5))]), smile=dict(S=[(0, .4), (1.2, .3), (2.2, 0)]), vio=dict(S=1.8), focus="S", fstop=6., fx=[dict(k="motes", n=40)]),
    sh(word("s22", None, -.1), "mwork", "depot", hold((.45, -3.2, 1.15), (.45, .2, 1.08), 40, "four days in four hands: the same movement goes on"),
       dict(Y=[(-1, "b13_grip", .05, .1, 0), (.14, "b13_lift", .05, .1, 0, 1.10)]), size=dict(parcel=1.36), hold=dict(parcel=[(0, ("Y", "both"))])),
    sh(word("s22", "Friends", -.05), "mfriends", "den", hold((.85, -3.3, 1.15), (.85, -.10, 1.18), 40, "the lift goes on, now it is a cup"), dict(Y=[(-1, "b14_low", *b14_Y), (-.10, "b14_high", *b14_Y, .42)], F3=[(-1, "b14_lowf", *b14_F), (-.10, "b14_highf", *b14_F, .42)], F1=[(-1, "b14_seatlow", -.95, 1.74, -90), (-.05, "b14_seathigh", -.95, 1.74, -90, .45)]), noant=1, size=dict(cup=1.7, cup2=1.7, cup3=1.7), smile=dict(Y=.8, F3=.8, F1=.8), hold=dict(cup=[(0, ("Y", "hangR", TR((.02, -.04, .03))))], cup2=[(0, ("F3", "hangR", TR((.02, .04, .03))))], cup3=[(0, ("F1", "hangR"))]), fx=[dict(k="sparks", t=.30, at=(.93, -.10, 1.52), n=12, size=.5, col="#ffe2a0")]),
    sh(word("s22", "Sleep", -.05), "msleep", "room", hold((.10, -1.75, 1.35), (2.30, 1.38, .76), 50, "the movement goes down and becomes sleep"), dict(Y=[(-1, "b14_sit", *LIE), (-.04, "sleeping", *LIE, .46)]), look="roomblue", soft=1.7, z=dict(Y=[(0, .64), (.24, .44)]), noant=1, noblob=1, num=dict(t="35", at=(1.40, 1.36, .505), size=.24, turn=-15), without=("alarm",), fx=[MOTES]),
    sh(word("s22", "Run", -.05), "mrun", "road", travel([(0, (-3.35, -2.85, .24), (-3.80, -1.2, .52), 32), (.35, (-3.30, -3.0, .24), (-3.66, -1.2, .56), 32), (1., (-2.75, -3.7, .40), (-2.75, -1.2, .86), 32)], "the movement lands on the road and carries on", hand=.15), dict(Y=go(2., -4.6, 3.1, -1.2, "b8_proud")), look="roadwind", feet=USED, hit=[.23], hitk=.4, fx=[dict(k="spray", t=.22, at=(-3.86, -1.2, 0), size=.7, n=46, dur=.5, col="#ffd9a8", sheet="#b98a78"), dict(k="leaves", n=26)], blur=.3),
    sh(word("s22", "For", 0), "oneday", "hill", ride("Y", (.9, -3.9, .85), (-.15, 0, 1.15), 36, "for once everything goes at the same easy speed"), dict(Y=go(6., b14_X, b14_V, 0, "b8_proud")), look="hillclear", gait=dict(Y="run"), feet=USED, smile=dict(Y=[(0, .3), (1.4, .8)]), num=dict(t="44", at=b14_float(5.6, 1.75, .35, 1.15), size=.55, turn=0, lum=1.5, light=1.2), fx=[breath(every=.9), dict(k="motes", n=40)]),
    sh(word("s23", None, -.2), "walk", "canal", ride("Y", (1.0, -3.6, 2.55), (.45, .6, .52), 32, "a slow camera for a slow morning"), dict(Y=go(4., 10.75, 1.2, .1, "loose")), look="canalfog", feet=USED, size=dict(duck=1.9, duck2=1.7), eyes=dict(Y=[(.5, (16.0, 1.6, .3))]), hold=dict(duck=[(0, (11.75, 2.68, -.60, 0)), (0, (12.9, 2.68, -.60, 0), 4., 1e-6)], duck2=[(0, (10.95, 2.62, -.60, 0)), (0, (12.1, 2.62, -.60, 0), 4., 1e-6)]), fx=[breath(every=1.3)]),
    sh(word("s23", "That", -.1), "rail", "canal", push((11.0, .30, 2.40), (8.2, 1.40, .84), 34, "we stay with him because resting belongs to it", by=.10), dict(Y=[(-1, "b14_tall", 8.0, .70, 90), (.25, "b14_bow", 8.0, .70, 90, .9), (1.45, "b14_deep", 8.0, .70, 90, .9), (2.65, "b14_deep2", 8.0, .70, 90, .7), (3.35, "b14_deep", 8.0, .70, 90, .6)]), later="the same slow morning, a little later: he has stopped at the rail", look="canalfog", feet=USED, smile=dict(Y=[(0, .1), (2.2, .6)]), size=dict(duck=1.5), eyes=dict(Y=[(.5, (9.6, 2.3, .2))]), hold=dict(duck=[(0, (6.9, 2.72, -.66, 0)), (0, (8.7, 2.72, -.66, 0), 4.2, 1e-6)]), fx=[breath(every=1.5)]),
    sh(word("s24", None, -.2), "split", "hill", dict(move="travel", why="we run beside the shoe through the water and see it give up", fn=b15_low, hand=.3),
       dict(Y=[(-.9, "b1_worn", -14.2, 0, 0), (-.85, "b1_worn", -2.15, 0, 0, 4.05), (3.2, "b1_stagger", -1.92, 0, 0, .35), (3.66, "b15_drop", *b15_K, .34), (4.35, "b15_touch", *b15_K, .40), (4.85, "b15_lift", *b15_K, .30), (5.25, "b15_sag", *b15_K, .60)]),
       look="hillrain", gait=dict(Y="run"), without=HAZE, hold=SKYN, feet=dict(Y=[(0, ("used", "used")), (b15_OPEN, ("open", "used"))]), hit=[4.0], hitk=.5, noblob=1, blur=.35,
       fx=[hillrain(who="Y"), *b15_steps(.1, 2.8, -11.2, 2.95, 0), dict(k="splash", t=b15_OPEN, at=up(-2.5, .1), size=.8), dict(k="splash", t=4.0, at=up(-2.1, -.1), size=.9), breath(every=.6)]),
    sh(word("s25", None, -.4), "umbrella", "hill", hold(up(-.55, -2.95, 1.42), up(-1.48, .23, 1.14), 40, "the still camera holds the roof, the hand and the wet shoe in one picture: a kind offer to stop"),
       dict(Y=[(-1, "b15_sag", *b15_K), (.95, "b15_back", *b15_K, .45), (2.1, "b15_ask", *b15_K, .45), (3.6, "b15_wet", *b15_K, .8)], S=[(-1, "fx_dry", *b15_S), (.25, "fx_roof", *b15_S, .80), (1.9, "fx_offer", *b15_S, .60), (3.0, "fx_roof", *b15_S, .60), (4.0, "fx_offer", *b15_S, .70)]),
       look="hillrain", feet=dict(Y=("open", "used")), noant=1, noblob=1, size=dict(umbrella=.86), without=("hillhaze",), hold=dict(**SKYN, umbrella=[(0, ("S", "hangR", RX(.10))), (.25, ("S", "hangR", RX(.46) @ RY(.16)), .8)]), smile=dict(S=[(0, .45), (.7, .9)]), eyes=dict(S=[(0, up(-1.4, .1, .1)), (2.2, "Y")]), vio=dict(S=1.3),
       fx=[hillrain(n=320), breath(every=1.1)]),
    sh(word("s26", None, -.6), "stops", "hill", push(up(-.72, .66, .34), up(-1.95, .32, .24), 34, "from his shoe we see the feet that never stop, stop", to=(up(-.98, .70, .30), up(-2.05, .38, .20), 34), t=(.30, 1.)),
       dict(Y=[(-1, "b15_touch", *b15_K), (.15, "b15_lift", *b15_K, .35), (.6, "b15_touch", *b15_K, .35), (1.35, "b15_up", *b15_K, .5)], R=[(-.7, "b8_proud", -8.3, .55, 0), (-.65, "b8_proud", -2.45, .55, 0, 1.65), (1.0, "b15_calm", *b15_R, .35), (1.50, "r1i_shift", *b15_R, .45), (2.15, "r1i_shift2", *b15_R, .50), (2.90, "b15_calm", *b15_R, .50)]),
       look="hillrain", gait=dict(R="run"), without=HAZE, hold=SKYN, feet=dict(Y=("open", "used")), noant=1, focus=[(0, up(-1.42, .11, .08)), (.95, up(-1.42, .11, .08)), (1.5, up(-2.40, .55, .10))], fstop=4., blur=.3,
       fx=[hillrain(n=200), dict(k="splash", t=.35, at=up(-4.2, .55), size=.7), dict(k="splash", t=.68, at=up(-3.3, .55), size=.8), dict(k="splash", t=1.0, at=up(-2.35, .5), size=1.), *[dict(k="bead", t=1.2 + .42 * i, at=up(-2.28 - .05 * (i % 2), .80), high=.95, land=.35, fall=.35) for i in range(5)]]),
    sh(word("s26", "She", -.1), "gives", "hill", hold(up(-.64, 1.34, 1.17), up(-1.98, .22, 1.02), 37, "a hand comes down to him, and nothing else moves"),
       dict(Y=[(-1, "b15_up", *b15_K), (.10, "b15_reach", *b15_K, .45), (.80, "b15_got", *b15_K, .5)], R=[(-1, "b15_calm", *b15_R), (-.35, "b15_give", *b15_R, .75), (.80, "b15_calm", *b15_R, .60)]),
       look="hillrain", feet=dict(Y=("open", "used")), noant=1, noblob=1, size=dict(tape=1.6), without=HAZE, hold=dict(**SKYN, tape=[(0, ("R", "R", TR((0, 0, -.07)))), (.64, ("Y", "R", TR((0, 0, -.07))), .12)]), lit=dict(tape=.03), eyes=dict(R=[(0, "Y")], Y=[(0, "R")]), smile=dict(R=.2), focus=up(-1.75, .3, .95), fstop=4, fx=[hillrain()]),
    sh(word("s26", "see", -.1), "hertape", "hill", push(up(-1.62, -.12, .46), up(-2.40, .52, .11), 52, "we look with his eyes: her shoes tell more than she does", by=.22),
       dict(R=[(-1, "b15_calm", *b15_R), (2.0, "b16_heel", *b15_R, .45)]), look="hillrain", noblob=1,
       size=dict(tape3=1.36, tape4=1.42, tape5=1.30, tape6=1.40, tape7=1.30),
       hold=dict(rag7=b16_foot(-2.515, .381, -15), rag8=b16_foot(-2.385, .719, -15), **{f"tape{n}": [(0, ("rag7", b16_band(d, q, 0, -15))), (2.0, ("rag7", b16_band(d, q, .55, -15)), .45)] for n, d, q in ((3, .035, .12), (4, .070, -.14), (5, .108, .05))}, **{f"tape{n}": [(0, ("rag8", b16_band(d, q, 0, -15)))] for n, d, q in ((6, .050, -.10), (7, .100, .12))}),
       fx=[hillrain(n=120), *[dict(k="bead", t=.1 + .45 * i, at=up(-2.30 + .16 * (i % 3), .30 + .17 * (i % 2)), high=.7, land=.3 + .45 * i, fall=.25, size=.11) for i in range(6)]], focus=up(-2.45, .42, .08), fstop=3.4),
    sh(sec(238.8), "wind", "hill", push(up(-.30, .56, .42), up(-1.46, .04, .44), 31, "from his worried face down to the small thing that will hold", to=(up(-.62, .56, .40), up(-1.44, .07, .19), 38), t=(.12, .80)),
       dict(Y=[(-1, "b16_right", *b16_K), (.10, "b16_over", *b16_K, .22), (.32, "b16_left", *b16_K, .20), (.52, "b16_front", *b16_K, .20), (.72, "b16_right", *b16_K, .18), (.90, "b16_over", *b16_K, .20), (1.10, "b16_left", *b16_K, .18), (1.32, "b16_tear", *b16_K, .16), (1.62, "b16_thumb", *b16_K, .24), (1.95, "b16_thumb2", *b16_K, .22)]),
       look="hillrain", feet=dict(Y=[(0, ("open", "used")), (.36, ("worn", "used"))]), noant=1, noblob=1, eyes=dict(Y=[(0, up(-1.40, .11, .05))]), size=dict(tape=1.3, tape3=1.40, tape4=1.32),
       without=HAZE, hold=dict(**SKYN, rag7=b16_foot(-1.48, .11, 0), tape3=[b16_AWAY, (.40, ("rag7", b16_band(.060, .10)))], tape4=[b16_AWAY, (1.02, ("rag7", b16_band(.098, -.10)))], tape=[(0, ("Y", "R", TR((0, 0, -.07)))), (1.60, ("Y", "L", TR((0, 0, -.07))), .16)]),
       fx=[hillrain(n=130)], focus=up(-1.42, .11, .12), fstop=4.),
    sh(sec(241.3), "after", "hill", travel([(0, up(-3.5, -2.5, 1.10), up(-.9, .1, 1.00), 34), (1, up(-3.5, -2.5, 1.10), up(.6, .1, 1.05), 38)], "we stay behind and only look after him: he has to be quick if he wants to say thank you", hand=.25),
       dict(Y=[(-1, "b16_thumb", *b16_K), (.0, "b16_see", *b16_K, .24), (.30, "b16_push", *b16_K, .18), (.46, "b8_drive", *b16_K, .14), (.56, "b8_drive", 7., 0, 0, 2.6)], R=go(4., 3.2, 3.8, .3, "b8_proud")), look="hillrain", feet=WORN, noant=1, blur=.3, eyes=dict(Y=[(0, "R")]), fx=[hillrain(), dict(k="splash", t=.62, at=up(-1.4, -.1), size=.22), dict(k="splash", t=.95, at=up(-.6, .1), size=.22)]),
    sh(word("s27", None, -.1), "alone1", "hill", ride("Y", (.45, -4.3, 1.05), (-.20, 0, 1.02), 43, "the same picture on every morning, only the empty road stays"), dict(Y=go(3., -14., 2.9, 0, "b8_drive")), look="hillrain", gait=dict(Y="run"), feet=WORN, eyes=dict(Y=[(0, b16_BACK), (1.35, None)]), fx=[hillrain(), breath(every=.7)], blur=.3, later="the first of nine mornings"),
    sh(word("s27", "nobody", -1.2), "alone2", "hill", ride("Y", (.45, -4.3, 1.05), (-.20, 0, 1.02), 43, "the same picture, another weather, nobody behind him"), dict(Y=go(3., -14., 2.7, 0, "b16_wind")), look=("hillwind", "hillfog", -300., 260.), gait=dict(Y="run"), feet=WORN, wind=(-1.3, .2), eyes=dict(Y=[(0, None), (.40, b16_BACK)]), fx=[dict(k="leaves", n=170, at=(-12.5, -.6, 0), box=(6, 2, -6.5))], blur=.3, later="another morning, wind"),
    sh(word("s27", "nobody", -.1), "alone3", "hill", ride("Y", (.45, -4.3, 1.05), (-.20, 0, 1.02), 43, "the same picture for the third time, he stops looking round"), dict(Y=go(3., -14., 2.4, 0, "b16_sunk")), look="hillclear", gait=dict(Y="run"), feet=WORN, eyes=dict(Y=[(0, (-20., -5., 4.)), (.55, (-6., 0., -6.))]), fx=[breath(every=.7)], blur=.3, later="another morning, clear"),
    sh(word("s27", "Then", -.1), "again", "hill",
       b9_beside("R", 4.5, [(0, (2.3, -4.6, 1.75), (1.9, 0, 1.55), 34), (2.0, (.5, -4.0, 1.10), (.2, 0, 1.08), 34), (3.8, (.3, -4.0, 1.10), (.0, 0, 1.08), 34), (6.0, (-1.45, -5.6, .85), (-1.75, 0, .58), 34)], (9., 1.), "she comes into the same picture as if nothing had happened, and for six steps they share it"),
       # her wave starts after 14 steps, when the left hand swings forward anyway: after 13 it was behind her and had to jump up
       dict(Y=[(-.80, "b8_drive", -16.4, .25, 0), (-.80, "b17_even", -8.3, .25, 0, 2.7), (1.90, "b17_spent", -.26, .25, 0, 1.914), (3.814, "b17_spent", 8.70, .25, 0, 3.2)],
            R=[(-.80, "b8_proud", -19.8, -.40, 0), (-.80, "r1j_easy", -2.112, -.40, 0, 4.0923), (3.2923, "b17_wave", 12.96, -.40, 0, 3.5077)]),
       look="hillclear", gait=dict(Y="run", R="run"), feet=WORN, eyes=dict(Y=[(.9, (5., -37., -1.6)), (2.2, (24., -26., 1.)), (3.1, (40., -10., 14.)), (4.3, (60., -4., 24.))], R=[(2.4, (0., 40., 0.)), (3.4, None)]), fx=[breath(every=.7), breath("R", every=1.1)], blur=.3, later="the morning she is back"),
    sh(word("s28", None, -.2), "count", "hill", dict(move="orbit", why="we begin with his face and end behind his shoulder: the number is big, she is a dot", fn=b17_round, hand=.25),
       dict(Y=[(-.9, "b16_sunk", 1.0 + r1k_Y, .25, 0), (-.9, "b17_slow", 2.86 + r1k_Y, .25, 0, 1.4), (.5, "e_phonewalk", 5.86 + r1k_Y, .25, 0, 2.3), (2.85, "b17_tally1", 5.86 + r1k_Y, .25, 0, .45), (3.9, "b17_tally2", 5.86 + r1k_Y, .25, 0, .55)], R=go(6., r2b_R, 4.3, -.40, "b8_proud")),
       blur=.3, look="hillclear", gait=dict(R="run"), feet=WORN, hold=dict(sphone=[(0, ("Y", "hangL", PHL)), (2.6, ("Y", "hangL", TR((-.02, 0, .10)) @ RZ(.22) @ RY(.12)), .6)]), size=dict(sphone=[(0, 1.3), (2.0, 1.3), (3.4, 2.1)]), phone=[(0, "71")], fstop=11., fx=[breath(every=1.0)]),
    sh(sec(259.5), "chair71", "room", push((-4.30, -1.30, 1.45), (-2.75, 1.25, .80), 32, "the number has a chair now and grows, his clothes have the floor", to=((-3.90, -.45, 1.25), (-2.62, 1.25, 1.03), 32)),
       dict(Y=[(-.3, "e_phonewalk", 1.20, .95, 169), (-.3, "e_phonewalk", -1.50, 1.45, 169, 2.4), (2.15, "b17_warm", -1.50, 1.45, 180, .55)]),
       look="roomgold", show=("clothes",), without=("bin",), hold=INL, phone=[(0, "71")], num=dict(t="71", at=(-3.05, 1.24, .485), size=[(0, .78), (3.4, .95)], turn=-20, lum=[(0, 1.25), (3.4, 1.5)]), gold=.35, eyes=dict(Y=[(2.1, (-3.05, 1.28, 1.1))]), fx=[MOTES], focus=(-3.0, 1.2, .9), fstop=5.6),
    sh(word("s29", "You", -.1), "checkw", "depot", push((.62, -2.95, 1.32), (.22, .05, .92), 35, "the same bowed head at work, and the work falls down", by=.04),
       dict(Y=[(-1, "b17_work", .05, .1, 0), (.12, "b17_lost", .05, .1, 0, .45)]),
       hold=dict(parcel=[(0, (.72, -.52, .87, 8)), (.06, (.16, -.52, .125, 38), .32, .10), (.38, (.10, -.55, .125, 50), .15, .04)], parcel2=[(0, (-.50, -.34, .125, -25))], **INL), size=dict(sphone=1.4), phone=[(0, "72")], blueface=1, hit=[.38], hitk=.35, fx=[dict(k="dust", t=.38, at=(.14, -.58, 0), size=.4)]),
    sh(word("s29", "dinner", -.5), "checkd", "kitchen", hold((1.05, -1.35, 1.28), (-.02, .52, 1.10), 54, "the same bowed head at dinner"),
       dict(Y=[(-1, "b18_bite", *CHAIR), (.12, "b18_forget", *CHAIR, .45)]), look="roomblue", size=dict(chisel=1., sphone=1.2),
       hold=dict(salad=[(0, (.30, .50, .762))], chisel=[(0, ("Y", "hangR", TR((.02, 0, .02)) @ RY(-.45)))], **INL), phone=[(0, "76")], blueface=1, focus="Y", fstop=4.),
    sh(word("s29", "three", -.2), "checkn", "room", push((1.02, 1.30, 1.06), (2.24, 1.86, .92), 44, "from his pillow we read the number that keeps him awake", by=.16),
       dict(Y=[(-1, "fx_night", *LIE), (.30, "fx_nightlow", *LIE, 1.5), (1.95, "fx_nightwide", *LIE, .16), (2.45, "fx_night", *LIE, .45), (2.95, "fx_nightlow", *LIE, 1.1), (4.22, "fx_bonk", *LIE, .12), (4.58, "fx_feel", *LIE, .30), (5.02, "fx_night", *LIE, .42), (5.6, "fx_nightwide", *LIE, .40)]),
       look="roomblue", soft=1.5, z=dict(Y=.44), noblob=1, noant=1, quilt=1, size=dict(sphone=1.75), hold=dict(sphone=[(0, ("Y", "hangL", fx_UP)), (4.12, ("Y", "head", b18_NOSE), .12), (4.92, ("Y", "hangL", fx_UP), .10)]), phone=[(0, "79")], blueface=1, focus="Y", fstop=4.),
    sh(word("s30", None, -.45), "window", "den", travel([(0, (-1.25, -4.7, 1.45), (-.55, 1.5, 1.05), 42), (1, (.66, -4.3, 1.40), (.02, 1.5, .98), 46)], "we slide along the glass like somebody who does not go in"),
       dict(F1=[(-1, "b2_playl", *F_["F1"][0][2:]), (.45, "b2_playr", *F_["F1"][0][2:], .35), (.95, "b18_nudge", *F_["F1"][0][2:], .40), (1.6, "b2_playl", *F_["F1"][0][2:], .40)], F2=FP["F2"], F3=[(-1, "b2_playr", *F_["F3"][0][2:]), (.35, "b2_playl", *F_["F3"][0][2:], .35), (1.0, "b18_win", *F_["F3"][0][2:], .28), (1.75, "b2_playr", *F_["F3"][0][2:], .40)]),
       show=("winframe",), z=FZ, hold=dict(pad1=[(0, ("F1", "both")), (.95, ("F1", "hangR"), .2), (1.75, ("F1", "both"), .25)], pad2=PADS["pad2"], pad3=[(0, ("F3", "both")), (.95, ("F3", "hangL"), .2), (1.95, ("F3", "both"), .2)], pad4=[(0, (0, 1.50, .53, -70))]), eyes=dict(F1=[(.8, (0, 1.4, .7)), (1.7, None)]), fx=[dict(k="storm", n=160, at=(0, -3.8, 0), box=(4, .5, 4.5))], focus=(0, 1.7, 1.), fstop=4.),
    sh(sec(273.7), "ring84", "room", push((.10, -.55, 1.22), (1.48, 1.05, .98), 38, "the friends are only a small light beside the big one", to=((.36, -.15, 1.12), (1.44, 1.10, .94), 41)),
       dict(Y=[(-1, "b18_see", *BESIDE), (.45, "b18_over", *BESIDE, .50), (1.15, "b18_doubt", *BESIDE, .45), (1.80, "b18_mute", *BESIDE, .22), (2.30, "b18_glad", *BESIDE, .65)]),
       look="roomgold", without=("alarm",), hold=dict(sphone=b18_ring(.05, 1.92)), phone=[(0, "call"), (1.98, "dark")], num=dict(t="84", at=(1.36, 1.46, .505), size=.46, turn=-12, lum=1.4),
       eyes=dict(Y=[(0, (1.20, 1.20, .65)), (1.15, (1.36, 1.46, .75)), (1.65, (1.20, 1.20, .65)), (2.35, (1.36, 1.46, .75))]), smile=dict(Y=[(2.3, 0), (3.0, .4)]), focus=(1.3, 1.2, .7), fstop=4.),
    sh(word("s31", None, -.2), "polish", "room", dict(move="orbit", why="we walk round the shadow and see how gently it does this", fn=b18_walk, hand=.2),
       dict(S=[(-1, "b18_rubup", *b18_S), (.05, "b18_rubside", *b18_S, .80), (.95, "b18_rubdown", *b18_S, .85), (1.95, "b18_rubup", *b18_S, .95), (3.05, "b18_adore", *b18_S, .60), (4.35, "b18_dab", *b18_S, .60)],
            Y=[(-1, "e_phoneL", *BESIDE), (.05, "r1k_tap0", *BESIDE, .32), (.42, "r1k_tap1", *BESIDE, .22), (.74, "r1k_tap0", *BESIDE, .24), (1.10, "r1k_tap1", *BESIDE, .24), (1.6, "b4_phonesink", *BESIDE, .8), (3.2, "e_phoneL", *BESIDE, .8), (4.15, "r1k_tap0", *BESIDE, .35), (4.60, "r1k_tap1", *BESIDE, .28), (4.95, "r1k_tap0", *BESIDE, .28), (5.28, "r1k_tap1", *BESIDE, .28)]),
       look="roomgold", without=("bin",), scale=dict(S=1.30), hold=dict(rag=[(0, ("S", "R"))], **INL), phone=[(0, "99")], num=dict(t="99", at=(-1.15, .92, 0), size=1.55, turn=0, lum=1.35), gold=.6, smile=dict(S=[(0, .2), (1.3, .2), (3.2, .9)]), eyes=dict(S=[(0, (-1.6, .8, 1.3)), (2.9, None)]), vio=dict(S=1.6)),
    sh(word("s32", None, -.2), "ninenine", "room", push((.05, -3.75, .62), (-.15, .70, 1.12), 38, "from the floor the number comes over him, he is only what it shines on", to=((.45, -2.95, .60), (.22, .70, 1.06), 38), t=(.05, .85)),
       dict(Y=[(-1, "b19_low", *BESIDE), (.85, "b19_dazzle", *BESIDE, .30), (1.75, "b19_squint", *BESIDE, .40), (2.75, "b19_bask", *BESIDE, .80)], S=[(-1, "b19_set", -2.41, .62, 6), (.20, "b19_push", -2.20, .62, 6, .55), (.85, "b19_set", -2.10, .62, 6, .45), (1.42, "b19_push", -1.93, .62, 6, .60), (2.30, "b19_show", -1.84, .62, 6, .70)]),
       look="roomgold", soft=1.5, without=("bin",), scale=dict(S=1.33), hold=INL, phone=[(0, "99")], num=dict(t="99", at=[(0, (-1.15, .92, 0)), (.20, (-1.15, .92, 0)), (.75, (-.75, .92, 0)), (1.42, (-.75, .92, 0)), (2.02, (-.33, .92, 0))], size=[(0, 1.55), (.20, 1.55), (.75, 1.70), (1.42, 1.70), (2.02, 1.92)], turn=20, lum=[(0, 1.25), (2.1, 1.6)], light=1.3),
       gold=[(0, .6), (2.1, 1.)], vio=dict(S=2.4), smile=dict(S=[(0, .7), (2.4, .7), (3.1, 1.)]), eyes=dict(S=[(0, "Y")], Y=[(.75, (-.4, .5, 1.3))]), shine=dict(Y=[(0, .1), (.75, .25), (1.42, .25), (2.1, .55)]), fx=[MOTES], fstop=5.6),
    sh(sec(286.6), "blue", "hill", ride("Y", (.6, -3.9, .75), (.15, 0, 1.10), 34, "one long run without a cut in his strength", to=((1.9, -3.7, .95), (.65, 0, 1.18))), dict(Y=go(5., r1k_B, 3.3, 0, "e_runphone")), gait=dict(Y="run"), freearm=FREER, soft=1.3, feet=WORN, hold=INL, phone=[(0, "99")], shine=dict(Y=.6), fx=[breath(every=.6)], blur=.3),
    sh(word("s33", "The", -.1), "passlamp", "hill", ride("Y", (3.1, -1.15, 1.95), (-.30, .12, 1.02), 34, "we run in front of him: the lamp goes past behind him and he does not look"), dict(Y=go(6., b19_X0, b19_V, 0, "e_runphone")), gait=dict(Y="run"), freearm=dict(Y=(1, 2)), without=HAZE, soft=1.3, feet=WORN, hold=dict(**INL, **SKYN), phone=[(0, "99")], shine=dict(Y=.6), eyes=dict(Y=[(2.1 + .2 * i, b19_HAND(2.2 + .2 * i)) for i in range(16)]), fx=[breath(every=.6)], blur=.3),
    sh(sec(295.6), "edge", "summit", crane((.70, -7.6, .85), (0, -1.5, 1.30), ((.85, -2.55, 2.70), (-.30, 6.0, .95)), 30, "we come over the edge with him, and the whole city opens", t=(0., .72)), dict(Y=[(-.6, "e_runphone", 0, -5.4, 90), (-.55, "e_runphone", *EDGE, 2.5), (1.95, "b19_stop", *EDGE, .30), (2.35, "b19_blow", *EDGE, .55), (3.15, "e_breathin", *EDGE, .80), (4.2, "b3_full", *EDGE, .70)]), look="summitblue", soft=1.4, sun=[(0, 0), (2.4, 0), (5.2, .42)], gait=dict(Y="run"), freearm=FREER, feet=WORN, hold=INL, phone=[(0, "99")], shine=dict(Y=.3),
       num=[b19_bird(-7., 16., 3.6, 1.35, .66, 0.), b19_bird(-8.6, 17., 4.6, 1.40, .56, 2.), b19_bird(-9.6, 18., 3.3, 1.42, .48, 4.)], fx=[breath(every=.8), dict(k="leaves", t=0, dur=99, n=9, at=(0, 1, 0), box=(4, 2, 3))]),
    sh(word("s34", None, -.2), "sun", "summit", push((-1.15, -2.6, 1.85), (.55, 4.5, 1.55), 36, "over his shoulder the light runs across the whole city towards us", to=((-.95, -1.75, 1.81), (.55, 4.5, 1.55), 36)), dict(Y=[(-1, "b3_full", *EDGE), (.15, "b20_sink", *EDGE, .35), (.50, "b20_draw", *EDGE, .35), (.85, "b20_top", *EDGE, .45), (1.40, "r1l_shift", *EDGE, .60), (2.05, "r1l_shift2", *EDGE, .50), (2.6,"b20_near", *EDGE, .9)]), look=("summitblue", "sunrise", .9, 3.4), sun=[(0, .45), (1.2, .55), (3.7, .96)], feet=WORN, hold=b20_hand(-.45), phone=[(0, "99")], shine=dict(Y=[(0, .3), (1.4, .4), (3.3, 1.5)]), fx=[dict(k="motes", n=40), dict(k="halo", t=1.1, dur=2.6, at=(26, 168, 7), dz=0, r=75, a=.75, col="#ffc766"), dict(k="halo", t=1.4, dur=2.2, at=(26, 167, 7), dz=0, r=17, a=1., col="#fff2c4")]),
    sh(sec(304.8), "half", "summit", b20_round(-16, -156, (2.5, 1.95), (1.55, 1.42), (34, 36), "the turn shows what he turns his back on: the light is on the city, his face has only the phone"), dict(Y=[(-1, "b20_near", *EDGE), (.7, "b20_top", *EDGE, .7), (1.7, "b20_near", *EDGE, .8)]), look=("sunrise", "summitblue", .4, 3.6), sun=.96, feet=WORN, hold=b20_hand(-.45), phone=[(0, "99")], glass=.8, blueface=1, shine=dict(Y=[(0, 1.4), (1.8, .4)]), focus="Y", fstop=1.0, fx=[*b20_MIST, dict(k="halo", t=-3, dur=.1, at=(26, 168, 7), dz=0, r=75, a=.75, col="#ffc766"), dict(k="halo", t=-3, dur=.1, at=(26, 167, 7), dz=0, r=17, a=1., col="#fff2c4")]),
    sh(word("s35", None, -.2), "hundred", "summit", push((-.60, .70, 1.54), (-.15, 1.34, 1.235), 62, "the biggest sunrise of the year is as big as a thumbnail", by=.12), dict(Y=[(-1, "b20_top", *EDGE), (.55, "b20_near", *EDGE, .4), (1.0, "b20_yes", *EDGE, .22), (1.5, "b20_top", *EDGE, .6), (3.6, "b20_near", *EDGE, 1.1)]), sun=.96, feet=WORN, hold=b20_hand(-.60, .118), phone=[(0, "99"), (1.0, "100")], glass=1., focus=[(0, (-.17, 1.34, 1.19)), (3.0, (-.17, 1.34, 1.19)), (3.6, (30., 45., -10.)), (4.5, (30., 45., -10.)), (5.1, (-.17, 1.34, 1.19))], fstop=4., fx=[dict(k="confetti", t=1.0, dur=9., n=90, at=(.6, 2.5, 0), box=(1.1, .6, 2.2))]),
    sh(word("s36", None, -.2), "bench", "summit", rack((.60, 4.20, 1.40), (-.555, 1.11, 1.225), 70, "the focus finds the friend that he does not see", (-.17, 1.34, 1.19), "R", .55, .55), dict(Y=[(-1, "b20_near", *EDGE), (.08, "r2b_breath", *EDGE, .70), (1.0, "b20_top", *EDGE, .9), (1.90, "r1l_shift", *EDGE, .60), (2.75, "r1l_shift2", *EDGE, .60), (3.6, "b20_near", *EDGE, .8)], R=[(-1, "e_bench", -2.07, -.78, 90), (.65, "e_benchlook", -2.07, -.78, 90, .40), (1.35, "b20_shift", -2.28, -.78, 90, .28), (1.63, "e_benchlook", *BL, .40), (2.25, "b20_pat", *BL, .28), (2.55, "b20_patup", *BL, .20), (2.77, "b20_pat", *BL, .18), (3.2, "b20_ask", *BL, .45), (3.80, "r1l_bend", *BL, .45), (4.45, "b20_ask", *BL, .45)]), look=b20_COLD, sun=.96, feet=dict(Y=("worn", "worn"), R=(None, None)), hold=dict(upair=[(0, (-1.62, -.20, 0, 80))], **b20_hand(-.45)), phone=[(0, "100")], blueface=1, shine=dict(Y=.1, R=.05), eyes=dict(R=[(0, None), (.65, "Y"), (2.25, (-1.70, -.70, .60)), (3.1, "Y")]), fstop=.8, fx=[dict(k="motes", n=40)]),
    sh(sec(319.8), "wait", "summit", hold((.25, -3.25, 1.33), (-1.24, .05, .90), 47, "nobody says a word, the free seat says it"), dict(Y=[(-1, "b21_near", *EDGE), (.40, "b21_dip", *EDGE, .30), (.72, "b21_snap", *EDGE, .42), (1.55, "b21_press", *EDGE, .16), (1.78, "b21_snap", *EDGE, .22), (2.40, "b21_near", *EDGE, .75)], R=[(-1, "b21_ask", *BL), (.15, "b21_hope", *BL, .50), (1.15, "b21_patup", *BL, .20), (1.35, "b21_pat", *BL, .13), (1.55, "b21_patup", *BL, .18), (1.73, "b21_pat", *BL, .13), (2.05, "b21_hope", *BL, .35), (2.75, "b21_give", *BL, .80)]), look=("sunrise", "summitgrey", 1., 9.), feet=dict(Y=("worn", "worn"), R=(None, None)), hold=dict(upair=[(0, (-1.62, -.20, 0, 80))], **b21_hand(-.45)), phone=[(0, "100")], eyes=dict(R=[(0, "Y"), (1.15, (-1.70, -.70, .60)), (1.95, "Y"), (2.9, (-1.75, -.10, .1))]), fx=[dict(k="ring", t=1.62, at=(.22, 1.36, 1.60), size=.26, dur=.35, col="#fff2c4"), dict(k="motes", n=30)]),
    sh(sec(323.6), "shoeson", "summit", push((-2.60, 3.40, 1.42), (-1.24, -.34, .84), 38, "she gives up waiting without a bad word", by=.09), dict(R=[(-1, "b21_lace", *BL), (.20, "b21_tug", *BL, .28), (.62, "b21_lace", *BL, .24), (.88, "b21_tug", *BL, .24), (1.22, "b21_knees", *BL, .40), (1.80, "b21_rise", -2.45, -.62, 90, .28), (2.08, "b21_last", -2.45, -.26, 80, .42), (2.78, "stand", -6.2, -.20, 180, 2.0)], Y=[(-1, "b21_near", *EDGE), (.15, "r1l_shift", *EDGE, .55), (1.0, "b21_top", *EDGE, .8), (1.9, "r1l_shift2", *EDGE, .6), (2.7,"b21_near", *EDGE, .8)]), look=("sunrise", "summitgrey", -2.8, 5.), feet=WORN, hold=b21_hand(-.45), phone=[(0, "100")], blueface=1, eyes=dict(R=[(0, None), (1.25, "Y"), (2.72, None)]), fx=[dict(k="motes", n=30)]),
    sh(word("s37", None, -.2), "gone", "summit", travel([(0, (-1.15, -2.6, 1.85), (.55, 4.5, 1.55), 34), (.36, (-1.08, -2.95, 1.83), (.50, 4.5, 1.53), 34), (.78, (-.35, -4.6, 1.66), (-.94, .60, .98), 43), (1., (-.30, -4.5, 1.64), (-.94, .60, .98), 45)], "the same picture as the sunrise, then we step back and the empty bench comes in"), dict(Y=[(-1, "b21_near", *EDGE), (.60, "b21_up", *EDGE, .55), (1.18, "r1m_search", *EDGE, .50), (1.75, "b21_blink", *EDGE, .55), (2.45, "b21_blink", 0, .95, 150, .55), (3.05, "b21_see", 0, .95, 212, .60), (4.30, "b21_late", 0, .95, 212, .95)]), look="summitgrey", without=("sun",), drain=.22, feet=WORN, hold=b21_hand(-.45), phone=[(0, "100")], eyes=dict(Y=[(0, None), (2.6, (-1.70, -.78, .60))]), fx=[*b21_MIST, breath(every=1.6, size=.4), dict(k="leaves", t=0, dur=99, n=16, at=(0, 1, 0), box=(4, 2, 3))]),
    sh(sec(334.2), "full", "room", travel([(0, (.0, -5.85, 1.45), (-.12, .2, 1.48), 32), (.42, (.05, -5.70, 1.45), (-.05, .2, 1.46), 32), (.86, (.42, -5.05, 1.95), (.30, .2, 1.34), 33), (1., (.46, -4.95, 1.98), (.34, .2, 1.33), 33)], "the number has eaten the room, he has to climb over it to his bed"), dict(Y=[(-1, "b21_shade", -1.75, -1.70, 20), (.50, "stand", b21_ZERO, -1.36, 5, 1.45), (1.95, "b21_grab", b21_ZERO, -1.32, 90, .28), (2.30, "b21_haul", b21_ZERO, -1.32, 90, .42), (2.80, "b21_wind", b21_ZERO, -1.30, -90, .32), (3.14, "b21_ontop", b21_ZERO, -.58, -90, .30), (3.62, "b21_roll", 1.98, .22, -90, .34), (4.02, "b21_sunk", 2.12, .86, -90, .36), (4.55, "b21_glare", 2.12, .82, -90, .50)]), look="roomgold", show=("ceiling",), num=[dict(t="10", at=(-1.26, -.55, -.45), size=3.74, lum=1.35, light=.65), dict(t="0", at=[(0, (b21_ZERO, -.55, -.45)), (2.32, (b21_ZERO, -.55, -.45)), (2.68, (b21_ZERO, -.55, -3.15)), (2.80, (b21_ZERO, -.55, -3.03)), (3.40, (b21_ZERO, -.55, -3.03)), (3.46, (b21_ZERO, -.55, -3.09)), (4.40, (b21_ZERO, -.55, -3.09)), (4.75, (b21_ZERO, -.55, -3.03))], size=3.74, lum=1.35, light=.12)], z=dict(Y=[(0, 0), (3.14, 0), (3.28, .38), (3.44, .20), (3.62, .20), (3.80, .56), (4.02, .52), (4.30, .47)]), gold=1., shine=dict(Y=[(0, .1), (2.3, .3), (2.8, 1.5)]), eyes=dict(Y=[(0, (0, -.6, 2.4)), (1.9, None), (4.5, (-.4, -.9, 2.2))]), fx=[MOTES, dict(k="dust", t=2.6, at=(b21_ZERO, -1.0, 0), size=.8)], shadowres=.7),
    sh(sec(340), "w95", "room", hold((2.05, .35, 3.15), (2.25, 1.62, .50), 38, "from above every night looks the same"), dict(Y=[(-1, "e_awake", *LIE), (.10, "b21_sigh", *LIE, .45), (.85, "e_sider", *LIE, .55)]), look="roomblue", z=dict(Y=.44), quilt=1, noblob=1, noant=1, num=dict(t="95", at=(.55, .6, 0), size=1.2, turn=60, lum=.9)),
    b22_bed(sec(341.7), "w96", "from above the light has become stronger", [(-1, "e_sider", *LIE), (.30, "b22_huff", *LIE, .45), (.85, "e_awake", *LIE, .3)], "96", 1.4, 1.1, ("roomblue", "roomgold", -300., 900.), hold=dict(rag=[(0, b22_PILLOW)])),
    b22_bed(sec(343.2), "w97", "from above he hides from the light", [(-1, "e_awake", *LIE), (.08, "r3a_reach", *LIE, .28), (.42, "b22_press", *LIE, .28), (.92, "b22_away", *LIE, .35)], "97", 1.6, 1.3, ("roomblue", "roomgold", -600., 600.), hold=dict(rag=[(0, b22_PILLOW), (.42, b22_FACE, .28, .12)])),
    b22_bed(sec(344.7), "w98", "from above he turns once more", [(-1, "b22_away", *LIE), (.25, "b22_fling", *LIE, .22), (.75, "fx_flung", *LIE, .45), (1.25, "fx_flung2", *LIE, .3)], "98", 1.8, 1.4, "roomgold", hold=dict(rag=[(0, b22_FACE), (.33, b22_at(3.24, 1.15, .10, RZ(.5)), .42, .22)])),
    b22_bed(sec(346.2), "w99", "from above there is no night any more", [(-1, "b22_stiff", *LIE), (.60, "b22_peek", *LIE, .35), (1.35, "b22_stiff", *LIE, .30), (1.90, "b22_wide", *LIE, .16)], "99", 2.0, 1.7, "roomgold", soft=6., shine=dict(Y=[(0, 1.2), (2.2, 2.2)]), light=6.),
    sh(sec(348.4), "guard", "room", push((2.45, 1.42, 1.02), (-.66, .20, 1.90), 26, "from his pillow the number is a wall, and somebody sits on it", to=((1.75, 1.12, 1.12), (-.78, .10, 2.16), 28)),
       dict(S=[(-1, "b22_post", -.80, .08, 20), (.55, "b22_scan", -.80, .08, 20, .6), (1.75, "b22_stoop", -.80, .08, 20, .6), (2.65, "b22_tilt", -.80, .08, 20, .45)]),
       look="roomgold", without=("alarm",), scale=dict(S=1.2), z=dict(S=1.33), noblob=1, noant=1, eyes=dict(S=[(0, (3., -2.5, 1.6)), (.75, (1.5, 3.5, 1.6)), (1.55, (2.3, 1.7, .7))]), vio=dict(S=[(0, 1.6), (2.6, 2.6)]), smile=dict(S=[(0, 0), (2.7, 0), (3.3, .5)]), num=dict(t="100", at=(-.90, .16, 0), size=1.95, turn=110, lum=1.4, light=.8), gold=.6, fx=[MOTES], focus="S", fstop=5.6),
    sh(sec(352), "seven", "room", travel([(0, (.80, .02, .88), (1.34, 1.42, .64), 42), (.33, (.80, .02, .86), (1.32, 1.36, .62), 42), (.47, (.66, -.26, .60), (1.18, 1.05, .36), 36), (1., (.70, -.16, .54), (1.20, 1.05, .34), 36)], "the clock does everything it can, and nobody comes", hand=.15),
       dict(Y=[(-1, "b22_limp", 2.18, 1.25, -90), (.55, "b22_feel", 2.18, 1.25, -90, .32), (.98, "b22_miss", 2.18, 1.25, -90, .10), (1.35, "b22_limp", 2.18, 1.25, -90, .5), (2.40, "r1m_flinch", 2.18, 1.25, -90, .22), (2.80, "b22_limp", 2.18, 1.25, -90, .7), (3.9,"b22_gone", 2.18, 1.25, -90, .8)]),
       look="roommorn", without=("alarm",), z=dict(Y=.44), quilt=1, noblob=1, noant=1, go=b22_FAR,
       hold=dict(aclock=[(0, b22_at(1.22, 1.38, .505, RZ(0))), *b22_ring(.10, 1.72, (1.22, 1.38), (1.17, 1.21)), (1.74, b22_at(1.17, 1.17, .505, RX(.32)), .16), (1.95, b22_at(1.13, .72, .112, RZ(.10) @ RY(-PI / 2)), .40, .06), (2.38, b22_at(1.13, .72, .112, RZ(.18) @ RY(-PI / 2)), .14, .05), *b22_buzz(2.55, 3.45), (3.85, b22_at(1.13, .72, .124, RZ(.22) @ RY(-PI / 2 + .10)), .05), (3.92, b22_at(1.13, .72, .112, RZ(.18) @ RY(-PI / 2)), .06)]),
       hit=[2.35], hitk=.3, patch=[(0, .2), (5.4, .6)], fx=[MOTES, dict(k="dust", t=2.35, at=(1.05, .70, 0), size=.4)], focus=[(0, (1.2, 1.3, .65)), (1.9, (1.2, 1.3, .65)), (2.4, (1.1, .9, .3))], fstop=6.),
    sh(sec(357.4), "dusty", "room", push((1.28, 1.02, 1.36), (2.22, 1.98, .72), 38, "we wait with the dust until he understands the light", by=.16),
       dict(Y=[(-1, "b23_sleep", *LIE), (.75, "b23_blink", *LIE, .25), (1.10, "b23_shut", *LIE, .20), (1.65, "b23_open", *LIE, .16), (2.35, "b23_up", *LIE, .28)]), look="roommorn", without=("alarm",), z=dict(Y=.44), quilt=1, noblob=1, noant=1, patch=[(0, .62), (3.6, .74)], fx=[dict(k="motes", n=90, at=(1.9, 1.7, 0), box=(.8, .6, 2.2))], focus="Y"),
    sh(sec(361), "drain1", "room", push((1.72, -.12, 1.36), (1.44, .68, 1.09), 50, "close beside his cheek we read it with him", by=.12),
       dict(Y=[(-1, "b23_read", *BESIDE), (.9, "b23_jolt", *BESIDE, .14), (1.35, "b23_read", *BESIDE, .7)]), look="roommorn", hold=b23_PH, phone=[(0, "100"), (.9, "0")], drain=[(0, 0), (1.0, 0), (2.4, .22)], grey=dict(Y=[(1.0, 0), (2.4, .3)]), hit=[.9], hitk=.3, focus=(1.34, .72, 1.0), fstop=5.6,
       fx=[dict(k="halo", t=.95, dur=1.4, at=(1.30, .74, 1.0), dz=0, r=1.7, a=.85, col="#5c616a")]),
    sh(sec(363.4), "drain2", "room", pull((.15, -4.6, 1.40), (.25, .8, 1.15), 42, "the colour leaves the room, and we have to leave with it", by=.10),
       dict(Y=[(-1, "b23_read", *BESIDE), (.30, "b23_look", *BESIDE, .35), (1.20, "b23_small", *BESIDE, .55)]), look=("roommorn", "roomgrey", .2, 1.7), hold=b23_PH, phone=[(0, "0")], num=[dict(t="100", at=NR, size=2.35, lum=[(0, 1.15), (1.5, 1.7)], grey=[(.2, 0), (1.5, .74)]), dict(t="00", at=b23_00, size=2.35, lum=[(0, 1.15), (1.5, 1.7)], grey=[(.2, 0), (1.5, .74)], light=0, crack=[(.75, 0), (1.6, 1)])], drain=[(0, .22), (.35, .26), (1.6, .92)], grey=dict(Y=[(0, .3), (1.6, .8)]), hit=[.80], hitk=.4, shadowres=.7,
       fx=[dict(k="dust", t=.85, at=(-.60, .92, 1.5)), dict(k="dust", t=1.15, at=(.10, .92, .5))]),
    sh(word("s40", None, -.8), "tower", "room", push((.75, -2.30, .38), (.88, .70, 1.42), 26, "from the floor it does not stop growing", to=((.95, -1.75, .66), (1.12, .62, 1.52), 29), t=(.48, .95)),
       dict(S=[(-1, "sit", .30, .55, 5), (.15, "b23_rise", *b23_S, .45), (.60, "b4_loom", *b23_S, .55), (2.1, "e_ceiling", *b23_S, .60), (3.1, "b23_ear", *b23_S, 1.0), (4.6, "b23_ear2", *b23_S, .8)], Y=[(-1, "b23_small", *BESIDE), (1.1, "b23_glance", *BESIDE, .7), (1.95, "r2c_upat", *BESIDE, .95), (3.2, "b23_small", *BESIDE, .8), (4.25, "r1m_shrink", *BESIDE, .65), (5.10, "b23_small", *BESIDE, .70)]),
       look="roomgrey", show=("ceiling",), scale=dict(S=[(0, 1.05), (.55, 1.05), (.95, 1.30), (1.2, 1.30), (1.6, 1.62), (1.85, 1.62), (2.4, 1.98)]), grey=dict(Y=.8), drain=.45, hold=b23_PH, phone=[(0, "0")],
       num=[dict(t="0", at=(.30, .46, 0), size=.56, red=.8, lum=1.1), dict(t="100", at=NR, size=2.35, lum=1.7, grey=.74), dict(t="00", at=b23_00, size=2.35, lum=1.7, grey=.74, light=0, crack=1)], vio=dict(S=[(0, 1), (2.4, 2)]), smile=dict(S=.7), eyes=dict(S=[(0, "Y")])),
    sh(word("s41", None, -.3), "greyday", "room", hold((2.80, -2.45, .92), (1.10, .62, 1.06), 37, "the day goes by, he does not"),
       dict(Y=[(-1, "b24_floor0", *b24_HIM), (.20, "r1n_sigh", *b24_HIM, .80), (1.05, "b24_floor0", *b24_HIM, .75), (1.9, "b24_floor1", *b24_HIM, 1.2), (3.15, "r2c_away", *b24_HIM, .95), (4.3, "b24_floor2", *b24_HIM, 1.5)], S=[(-1, "b24_perch0", *b24_PERCH), (.5, "b24_perch1", *b24_PERCH, 1.8), (2.35, "r2c_bored", *b24_PERCH, .60), (3.00, "r1n_tap", *b24_PERCH, .16), (3.20, "r2c_bored", *b24_PERCH, .20), (3.44, "r1n_tap", *b24_PERCH, .16), (3.9, "b24_perch2", *b24_PERCH, 2.4)]),
       later="the whole grey day afterwards: he slid down to the floor, the shadow took the bed", look=("roomgrey", "roomblue", 4.2, 6.3), scale=dict(S=1.5), z=dict(S=.49), noblob=1, noant=1, grey=dict(Y=.70), drain=[(0, .7), (4., .6), (6.2, .35)], num=b24_num([(0, 1.4), (3.8, 1.2), (6.2, .55)], -1.05), without=("chair",),
       hold=dict(wpair=[(0, b24_LAY)], sphone=[(0, b24_PH)], umbrella=b24_brolly(.05, -1.5, 1.6, 1.9, 3.35, .90), umbrella2=b24_brolly(1.5, 1.7, -1.7, 2.0, 3.75, .98), umbrella3=b24_brolly(3.1, -1.7, 1.6, 2.0, 3.45, .88),
                 tape2=[(0, (2.4, 6.8, 5.6)), (.01, (-2.4, 6.8, 3.6), 5.8, .01)]), size=dict(tape2=.01), lit=dict(tape2=[(0, 60), (3.4, 110), (4.9, 80), (6.1, 0)]),      # the sun behind the house: its window light walks over the floor and over him
       phone=[(0, "0")], vio=dict(S=[(0, .7), (4, .8), (6.2, 1.8)]), smile=dict(S=[(0, .1), (4.2, .1), (5.8, .5)]), eyes=dict(S=[(0, "Y")]), fx=[dict(b1_RAIN, n=110), GREYM], focus="Y", fstop=5.6),
    sh(word("s42", None, -.2), "pick", "room", push((-.80, -.95, .30), (.33, .22, .50), 31, "we wait on the floor for the hand, and go up with the shoes because they are heavy", to=((-.95, -1.25, .62), (.42, .20, .84), 32), t=(.30, 1.), ease=(.45, .35), hand=.1),
       dict(Y=[(-1, "b24_reach", .75, .15, 180), (-.05, "b24_down", .75, .15, 180, .52), (.62, "b24_tug", .75, .15, 180, .30), (.86, "b24_carry", .75, .15, 180, .85)]), later="later that evening: he has got up from the floor, the lamp is on", look="roomcold", grey=dict(Y=.55), drain=.45, num=b24_num(.95),
       hold=dict(wpair=[(0, b24_LAY), (.50, ("Y", "hangR", GRIP), .14)], sphone=[(0, b24_PH)]), phone=[(0, "0")], fingers=dict(Y=("R", [(0, .15), (.40, .2), (.60, 1)])), eyes=dict(Y=[(0, b24_LAY[:3]), (1.15, (-1.85, .30, .55))]), focus="Y", fstop=5.6, fx=[GREYM]),
    sh(word("s42", "And", -.1), "carry", "room", hold((-2.75, -1.40, .50), (-.75, .50, 1.02), 26, "the bin does not have to do anything, he comes to it by himself"),
       dict(Y=[(-1.3, "b24_carry", .75, .15, 180), (-1.2, "b24_carry", *BINAT, 2.80), (1.60, "b24_rim", *BINAT, .65)]), gait=dict(Y="heavy"), look="roomcold", grey=dict(Y=.5), drain=.40, hold=SHOES, fingers=dict(Y=("R", 1)), num=b24_num(.95), eyes=dict(Y=[(0, (-1.85, .30, .45))]), focus="Y", fstop=5.6, fx=[GREYM]),
    sh(sec(382.6), "again0", "room", push((-3.90, -3.30, .75), (-.85, .60, 3.05), 25, "we know this picture, but now we stand on the other side and come down to him", to=((-3.20, -2.70, .95), (-1.05, .45, 1.95), 28), t=(.10, 1.)),
       dict(Y=[(-1, "b24_rim", *BINAT), (-.15, "b5_over", *BINAT, .7), (b24_BURST, "e_flinch", *BINAT, .22), (b24_BURST + .45, "b5_sag", *BINAT, .75)], S=[(-1, "b4_loom", *b1_SH), (.25, "r1n_up", *b1_SH, .85), (b24_BURST - .1, "b1_over", *b1_SH, 1.3)]),
       look="roomcold", scale=dict(S=1.45), grey=dict(Y=.45), drain=[(0, .34), (b24_BURST - .1, .08), (2.8, .15)], count=dict(at=(-.62, 1.35, 4.62), size=2.05, burst=b24_BURST, dim=.68), gold=[(0, 0), (b24_BURST - .1, .8), (b24_BURST, .8), (b24_BURST + .8, 0)], hold=SHOES, fingers=dict(Y=("R", 1)), smile=dict(S=.2), eyes=dict(S=[(0, "Y")]), focus="Y", fstop=5.6,
       fx=[dict(k="goldfall", t=.3, n=70, at=(-.9, .6, 0), box=(2.6, 1.2, 4.2)), b1_RAIN, MOTES], shadowres=.7),
    sh(sec(385.2), "snow", "room", push((-2.65, -2.35, 1.22), (-1.56, .28, 1.08), 42, "gold falls like snow, and we wait for one hand", to=((-2.25, -1.25, 1.14), (-1.66, .30, 1.10), 42)), dict(Y=[(-1, "b5_loose", *BINAT), (1.9, "b25_open", *BINAT, 1.5), (b25_SLIP + .12, "b25_catch", *BINAT, .18), (4.35, "b25_hold", *BINAT, .9), (5.30, "r1n_out", *BINAT, .75), (6.15, "b25_hold", *BINAT, .80)]), look="roomcold", grey=dict(Y=.45), drain=.15, noant=1,
       fingers=dict(Y=("R", [(0, 1), (1.7, .95), (b25_SLIP, .25), (b25_SLIP + .15, .25), (b25_SLIP + .30, .75)])),
       hold=dict(wshoe=[(0, ("Y", "hangR", b25_LEFT))], dshoe=[(0, ("Y", "hangR", b25_IN)), (2.3, ("Y", "hangR", TR((.01, 0, -.03)) @ b25_IN), 1.2), (b25_SLIP, b25_hang(.20), .34), (b25_SLIP + .34, b25_hang(-.16, .02), .34), (b25_SLIP + .68, b25_hang(.09), .38), (b25_SLIP + 1.06, b25_hang(), .45)],
                 piece=[(0, (-2.36, -.05, 2.55, 20)), (0, (-2.30, -.05, .10, 200), 6.4, 1e-6)], piece2=[(0, (-.95, .95, 3.0, -30)), (0, (-.85, .95, 1.0, 120), 6.6, 1e-6)], piece3=[(0, (-2.55, .95, 1.9, 70)), (0, (-2.6, .95, .05, -60), 5.6, 1e-6)]),
       size=dict(piece=.30, piece2=.42, piece3=.34), eyes=dict(Y=[(0, (-1.85, .30, .85)), (.9, (-2.0, -.2, 1.95)), (1.7, (-2.0, -.2, 1.70)), (2.5, (-2.0, -.15, 1.40)), (3.2, (-1.95, .0, 1.05)), (b25_SLIP + .05, (-1.88, .20, .75))]),
       fx=[dict(k="goldfall", n=110, at=(-1.6, .1, 0), box=(2.4, 1.6, 3.4)), MOTES], focus="Y", fstop=4.),
    sh(word("s43", None, -.3), "flash", "room", push((-1.85, -.95, .88), (-1.85, .33, .80), 66, "the turning shoe again, now it shows its other side", to=((-1.86, -.74, .84), (-1.86, .33, .76), 70), t=(.35, 1.)), dict(), look="roomcold", soft=1.4, without=("bin",),
       hold=dict(dshoe=[(0, b25_TURN(5)), (.001, b25_TURN(-98), 1.75), (1.75, b25_TURN(-80), .7), (2.45, b25_TURN(-88), .65)], piece=[(0, (-1.60, .20, 1.45, -40)), (.55, (-1.63, .20, .30, 150), 2.1, 1e-6)]), size=dict(piece=.20),
       num=dict(t="1", at=(-2.75, -.55, 1.0), size=.35, lum=[(0, .1), (1.1, .4), (1.7, 3.2), (2.2, 2.2), (3.1, 1.6)], light=3.),
       fx=[dict(k="halo", t=1.45, at=(-1.85, .20, .755), dz=0., r=.24, a=.50, col="#ffe6b0", dur=.35), dict(k="star", t=1.70, at=(-1.83, .20, .765), size=.075, dur=.34), dict(k="sparks", t=1.72, at=(-1.88, .16, .77), n=14, size=.25, col="#ffe9b8"), dict(k="goldfall", n=60, at=(-1.85, .9, 0), box=(1.6, .5, 2.6))], focus=(-1.86, .24, .78), fstop=2.),
    sh(word("s44", None, -1.7), "thumb", "room", travel([(0, tuple(b25_C), tuple(b25_C + Vector((.80, .60, .36))), 27), (.40, tuple(b25_C + Vector((-.02, -.02, 0))), tuple(b25_C + Vector((.80, .57, .38))), 27), (1., (-2.32, -.46, 1.27), (-1.54, .38, 1.36), 42)], "from the tape to the face that remembers it", hand=.1),
       dict(Y=[(-1, "b25_look", *BINAT), (.10, "r1n_near", *BINAT, .80), (1.0, "b25_look2", *BINAT, .9)]), look="roomcold", soft=1.4, noant=1, grey=dict(Y=[(0, .45), (2.6, .36)]), fingers=dict(Y=("R", .85)), cling=dict(Y=[(-1, 9, "R", (b25_O[0], b25_O[1], b25_O[2] + .01))]), hold=dict(dshoe=[(0, (*b25_O, -131))]),
       eyes=dict(Y=[(0, (-1.95, .20, 1.10))]), fx=[*b25_print((.0185, 0), (.0135, .0007), (.0086, .0014), (.0038, .0018)),dict(k="goldfall", n=40, at=(-1.2, .9, 0), box=(1.6, .5, 2.6))], focus=[(0, tuple(b25_T)), (1.15, tuple(b25_T)), (1.8, "Y")], fstop=2.),
    sh(word("s44", "From", -.1), "press", "hill", push(up(-.66, .30, .36), up(-1.41, .10, .14), 74, "the same thumb on the same tape, on the day it mattered", to=(up(-.30, .42, .54), up(-1.44, .05, .54), 31), t=(.50, 1.)),
       dict(Y=[(-1, "b26_thumb", *b16_K), (.12, "b26_press", *b16_K, .22), (.55, "b26_thumb", *b16_K, .20), (.82, "b26_press", *b16_K, .20), (1.35, "b26_off", *b16_K, .45)]), look="hillrain", feet=WORN, noant=1, noblob=1, eyes=dict(Y=[(0, up(-1.40, .11, .05))]),
       size=dict(tape3=1.40, tape4=1.32), without=HAZE, hold=dict(**SKYN, rag7=b16_foot(-1.48, .11, 0), tape3=[(0, ("rag7", b16_band(.060, .10)))], tape4=[(0, ("rag7", b16_band(.098, -.10)))]), fx=[hillrain(n=130)], focus=up(-1.42, .11, .14), fstop=4., blur=.3),
    sh(word("s44", "ran", -.2), "ran", "hill", dict(move="travel", why="we get up with him and run beside him, until he is faster than we are", fn=b26_along, hand=.3),
       dict(Y=[(-1, "b26_off", *b16_K), (.02, "b16_push", *b16_K, .24), (.28, "b26_rise", *b16_K, .24), (.52, "b26_lift", *b16_K, .18), (.76, "b8_drive", *b16_K, .13), (.92, "b8_drive", 15., 0, 0, 4.7)]), look="hillrain", gait=dict(Y="run"), feet=WORN, noant=1,
       eyes=dict(Y=[(0, None), (.80, up(30., 0., 2.))]), hit=[.86], hitk=.2, fx=[hillrain(n=300), dict(k="splash", t=.86, at=up(-1.60, .10), size=.40), breath(every=.7)], blur=.3),
    sh(word("s45", None, -.2), "her1", "hill", dict(move="pan", why="through his eyes: he looks for her all the way up, morning after morning", fn=b26_search, hand=.6), dict(), look=("hillfog", "hillwind", .5, 1.5), blur=.3, fx=[dict(k="leaves", t=.7, n=70, at=up(-1.5, 0, 0), box=(5, 2.4, 3.2))]),
    sh(word("s45", "And", -.1), "her2", "hill", push(up(*b26_EYES), up(4., .1, 1.75), 32, "through his eyes she comes back, and we finally watch her", to=(up(-5.75, -.1, 1.62), up(4., .75, 1.35)), t=(.10, .75)),
       dict(R=[(-1.20, "b8_proud", -10.88, 1.25, 0), (-1.17, "e_handup", 6.48, .85, 0, 4.34)]), look="hillclear", gait=dict(R="run"), blur=.3, fx=[breath("R", every=.8)]),
    sh(word("s45", "Nobody", -.1), "herface", "hill", ride("R", (1.65, -1.50, 1.46), (.06, 0, 1.40), 44, "what he never looked at: a calm face", to=((1.60, -1.05, 1.50), (.06, 0, 1.44))), dict(R=go(6., .75, 3.4, .95, "b26_calm")), look="hillclear", gait=dict(R="run"), without=HAZE, hold=SKYD, blur=.3,
       eyes=dict(R=[(0, up(60., -2., 1.))]), smile=dict(R=.35), fx=[breath("R", every=.8)]),
    sh(sec(413.8), "mem1", "stairs", hold((.15, -2.30, 1.75), (-1.18, .25, 1.62), 38, "one step on the stairs, no longer"),
       dict(Y=[(-1, "b8_feel", -1.34, .30, 180), (.14, "b8_down", -1.06, .30, 180, .42)]), feet=NEW),
    sh(sec(414.7), "mem2", "canal", ride("Y", (1.75, -1.35, 1.40), (.18, 0, 1.40), 44, "one breath in the frost, no longer"), dict(Y=go(2., -6., 2.5, .1, "hunch")), feet=NEW, eyes=dict(Y=[(0, (40., -6., 1.5))]),
       fx=[*[breath(every=3., size=q) | dict(t=.10) for q in (.8, 1.05, 1.3)], dict(k="snow", n=50)]),
    sh(sec(415.6), "mem3", "road", hold((-7.6, -3.6, .40), (-8.0, -1.2, .70), 34, "the same picture as on day two, only slower"), dict(Y=go(3.4, -8.35, 2.6, -1.2, "hunch")), feet=NEW, slow=[(0, 4., b27_SLOW)], hit=[.28], hitk=.3,
       fx=[rain(who="Y"), dict(k="spray", t=.28, at=(-7.95, -1.28, 0), size=1., n=110, dur=1.1, col="#bcd6ff", sheet="#b4ccec"), dict(k="splash", t=.28, at=(-7.95, -1.28, 0), size=.8)]),
    sh(word("s46", None, -.2), "withhim", "hill", ride("Y", (1.35, -2.9, 1.0), (.25, 0, 1.36), 34, "this time the camera does not wait at the lamp, it goes with him", to=((2.1, -2.5, 1.15), (-.15, 0, 1.36))), dict(Y=go(5., -4.6, 2.9, 0, "b8_proud")), look="hillclear", gait=dict(Y="run"), without=HAZE, hold=SKYD, feet=USED,
       eyes=dict(Y=[(.6, "duck"), (2.35, None)]), smile=dict(Y=[(0, 0), (.9, .1), (1.5, .7)]), go=dict(duck=[(0, 1.80, -1.35, 150), (1.2, 1.80, -1.35, 150), (2.6, 2.20, -1.48, -20)]), fx=[breath(every=.9)]),
    sh(sec(420.3), "away", "hill", ride("Y", (2.05, .50, 1.50), (-3.0, .72, .72), 30, "we look back with him, and the lamp gets small"), dict(Y=go(5., 2.42, 3.1, -.30, "b8_proud")), look="hillclear", gait=dict(Y="run"), without=HAZE, hold=SKYD, feet=USED, smile=dict(Y=.6), fx=[breath(every=.9)]),
    sh(sec(423.2), "close", "room", push((-2.60, -1.45, 1.28), (-1.60, .28, 1.14), 42, "the hand answers before he does", by=.12),
       dict(Y=[(-1, "b5_loose", *BINAT), (.55, "b27_snap", *BINAT, .16), (1.00, "b27_lift", *BINAT, .55), (1.75, "b27_chest", *BINAT, .55), (2.45, "b27_keep", *BINAT, 1.30)]),
       look="roomcold", fingers=dict(Y=("R", [(.3, .25), (.62, 1)])), hold=dict(wshoe=[(0, ("Y", "hangR", b25_LEFT))], dshoe=[(0, b25_hang()), (.55, ("Y", "hangR", b25_IN), .20)]), grey=dict(Y=[(.55, .36), (1.5, 0)]), drain=[(.5, .15), (1.4, 0)], hit=[.64], hitk=.25, focus="Y", fstop=4., fx=[MOTES]),
    sh(word("s47", None, -2.), "offer", "room", push((-.75, -2.40, 1.30), (-.42, .25, 1.22), 37, "the picture slides from the polite hands to the one who decides", to=((-.85, -2.15, 1.28), (-.50, .25, 1.24)), t=(.42, 1.)), dict(Y=[(-1, "e_hug", -1.10, .26, -179), (-.40, "b28_hear", -.95, .25, 0, .65), (.70, "r1p_wary", -.95, .25, 0, .50), (1.42, "r1p_peek", -.95, .25, 0, .55), (2.15, "b28_flinch", -.95, .25, 0, .30), (3.05, "b28_shoes", -.95, .25, 0, .55), (4.15, "b28_firm", -.95, .25, 0, .60), (5.10, "b28_reach", -.95, .25, 0, .75)], S=[(-1, "b28_keep", .35, .25, 180), (.45, "b28_give", .35, .25, 180, .85), (1.95, "b28_give2", .35, .25, 180, .40), (2.65, "r1p_urge", .35, .25, 180, .50), (3.35, "r1p_plead", .35, .25, 180, .45), (3.95, "b28_give2", .35, .25, 180, .45), (4.45, "b28_give3", .35, .25, 180, .60), (5.20, "r2c_greedy", .35, .25, 180, .95)]), look="roomcold", scale=dict(S=1.30),
       hold=dict(sphone=[(0, ("S", "both", PHB @ RZ(PI + .95)))], **SHOES), phone=[(0, "0")], num=dict(t="0", at=(-2.15, 1.55, .35), size=1.5, red=1, lum=[(0, .06), (.45, .06), (.62, .7), (.72, .3), (.95, 1.1)], light=1.2), smile=dict(S=[(3.2, .45), (4.8, .08)]), eyes=dict(S=[(0, "Y")], Y=[(0, (.10, -.50, 1.80)), (2.05, (-.36, -.12, 1.36)), (3.0, (-.62, 0., .70)), (4.15, (.10, -.50, 1.90)), (5.05, (-.36, -.12, 1.36))]), fx=[MOTES], fstop=5.),
    sh(word("s48", None, -.2), "over", "room", hold((.55, -1.15, 1.35), (.66, 1.15, .98), 40, "the camera stays calm like him: only the light changes"), dict(Y=[(-1, "b28_hold", *b28_AT), (.05, "b28_lift", *b28_AT, .25), (.40, "b28_lay", *b28_AT, .52), (1.42, "b28_leave", *b28_AT, .35), (1.80, "b28_done", *b28_AT, .45)]), look=("roomcold", "roomblue", .98, 1.35), later="he has taken the phone and carried it to the night table",
       go=b28_AWAY, hold=dict(sphone=[(0, b28_FACEUP), (.24, b28_TURNED, .24), (.92, b28_LAID, .06)], wpair=[(0, ("Y", "hangR", GRIP))]), phone=[(0, "0"), (.90, "dark")], num=dict(t="0", at=(-.55, 1.55, .35), size=1.5, red=1, lum=[(0, 1.1), (.98, 1.1), (1.02, .25), (1.09, .85), (1.20, .02)], out=1.22, light=1.2), eyes=dict(Y=[(0, (1.5, -.30, 1.25)), (1.45, (1.30, .30, .95)), (1.85, (1.7, -.2, 1.15))]), fx=[MOTES], fstop=5.),
    sh(word("s48", "weeks", -.1), "dark", "room", hold((-1.35, -2.6, 1.55), (.77, 1.40, .95), 43, "for the first time there is nothing to do for the shadow, not even for the camera"), dict(Y=[(-1, "sleeping", *LIE)], S=[(-1, "b28_empty", -.20, .75, -62), (.70, "b28_palms", -.20, .75, -62, .45), (1.60, "b28_fold", -.20, .75, -62, .45), (2.45, "b28_behind", -.20, .75, -62, .55), (3.35, "b28_neck", -.20, .75, -62, .50), (4.30, "b28_fold", -.20, .75, -62, .50), (5.25, "b28_hang", -.20, .75, -62, .60)]), look="roomblue", later="he has gone to bed", soft=1.7, vio=dict(S=2.1), eyelight=dict(S=1.3), scale=dict(S=1.15), z=dict(Y=.44), quilt=1, noant=1, noblob=1,
       go=b28_AWAY, hold=dict(sphone=[(0, b28_LAID)], wpair=[(0, (1.18, .28, 0, 200))]), phone=[(0, "dark")], eyes=dict(S=[(0, (2.28, 1.9, .7)), (.70, (-.10, -.10, .95)), (1.60, (.60, -2.2, 1.3)), (2.45, (2.28, 1.9, .7)), (3.3, (-.6, -2.5, 1.2)), (4.25, (2.28, 1.9, .7)), (5.2, (-.05, -.60, .45))]), fx=[dict(k="storm", n=170, at=(.35, 4.6, 0), box=(2.4, 1.2, 5)), MOTES], focus="S", fstop=5.6),
    sh(sec(443), "ring", "room", push((.80, .45, .86), (1.32, 1.32, .72), 48, "one ring is enough now, and we come close enough to see how quiet the hand is", by=.10), dict(Y=[(-1, "b2_hover", *BESIDE), (.10, "b2_press", *BESIDE, .18), (.62, "b28_rest", *BESIDE, .55)]), look="roomblue", soft=1.4, ring=[(0, .27)], go=b28_AWAY, hold=dict(sphone=[(0, b28_LAID)]), phone=[(0, "dark")], fx=[MOTES], focus=(1.28, 1.32, .70), fstop=4.),
    sh(sec(445), "laces", "room", hold((.40, -.48, .56), (1.36, .66, .66), 35, "down at the laces, where it is really decided, the hands have the whole picture"), dict(Y=[(-1, "b5_tie", *BESIDE), (.10, "b5_dip", *BESIDE, .25), (.50, "b28_half", *BESIDE, .28), (1.05, "b5_dip", *BESIDE, .28), (1.50, "b28_loop", *BESIDE, .32), (2.10, "b28_loop2", *BESIDE, .35)]), look="roomblue", soft=1.4, feet=WORN, fx=[dict(k="lace", who="Y", foot="L", size=1.6, keys=[(.50, .15), (.78, .95), (1.1, .5), (1.8, .45), (2.4, .3)]), MOTES]),
    sh(word("s49", None, -.2), "ear", "room", push((.10, -1.35, .92), (1.42, .60, .88), 38, "its last sentence is answered by a knot", to=((-.10, -1.72, 1.02), (1.50, .50, 1.00), 36), t=(.42, .85)),
       dict(Y=[(-1, "b28_loop2", *BESIDE), (.95, "b29_dip", *BESIDE, .30), (1.38, "b5_pull", *BESIDE, .20), (2.00, "b29_look", *BESIDE, .55)],
            S=[(-1, "b29_bend", 1.92, .0, 130), (.05, "b29_ear", 1.92, .0, 130, .50), (1.46, "b29_jolt", 1.96, -.06, 130, .24), (2.00, "b29_back", 2.16, -.12, 140, .60)]),
       look="roomblue", soft=1.6, vio=dict(S=2.2), feet=WORN, scale=dict(S=1.10), eyelight=dict(S=1.3, Y=[(1.4, 0), (2.2, .7)]), eyes=dict(S=[(0, (1.0, .30, .70)), (1.95, (.2, -1.0, .8))]), smile=dict(S=[(0, .3), (1.4, .3), (1.55, 0)]), hit=[1.52], hitk=.3, blur=.25,
       fx=[dict(k="lace", who="Y", foot="L", size=1.6, keys=[(0, .3), (1.35, .25), (1.52, 1)]), MOTES]),
    sh(sec(450.4), "pocket", "stairs", push((2.60, -2.00, 1.22), (2.32, -.24, 1.16), 36, "no look at the phone, the door is more important", to=((1.25, -2.40, 1.25), (2.45, -.20, 1.16)), t=(.32, .9)),
       dict(Y=[(-1, "b29_phone", 2.24, -.25, -48), (.14, "b29_tuck", 2.24, -.25, -44, .42), (.92, "b29_knob", 2.30, -.25, 0, .38), (1.45, "b29_push", 2.38, -.25, 0, .40), (1.95, "b29_open", 2.40, -.25, 0, .50)]),
       look=("stairsdim", "roomblue", 1.4, 2.3), leaf=[(0, 0), (1.45, 0), (2.15, 1)], feet=WORN, belt=dict(Y=1), hold=dict(sphone=[(0, ("Y", "hangL", PHL))]), size=dict(sphone=[(0, 1), (.42, 1), (.60, .02)]), phone=[(0, "dark")], eyes=dict(Y=[(0, (9, -.3, 1.6))])),
    sh(sec(453), "porch", "road", push((-4.05, -.45, 1.20), (-3.50, 2.75, 1.48), 32, "one quiet breath before everything", by=.40),
       dict(Y=[(-1, "b29_wait", *b29_STEP), (.20, "b29_in", *b29_STEP, 1.15), (1.55, "b29_out", *b29_STEP, .85), (2.45, "b29_calm", *b29_STEP, .60)]), look="roadrain", z=dict(Y=.14), noblob=1, eyelight=dict(Y=.7), shine=dict(Y=.6), feet=WORN,
       fx=[dict(k="storm", n=420, at=(-3.6, .55, 0), box=(5, 1.7, 6.5)), dict(k="breath", who="Y", t=1.62, every=9., size=.8), *b29_drip(-4.05, .5, 1.9), *b29_drip(-2.95, 1.2, 2.7)], focus="Y"),
    sh(sec(456.2), "drop", "road", dict(move="travel", why="everything becomes as small and quiet as one drop, and we sink with it", fn=b29_with, hand=.1),
       dict(Y=[(-1, "b29_calm", *b29_STEP), (.10, "r1q_breath", *b29_STEP, .95), (1.15, "b29_ready", *b29_STEP, .90)]), look="roadrain", z=dict(Y=.14), noblob=1, eyelight=dict(Y=.7), shine=dict(Y=.6), feet=WORN,
       fx=[dict(k="bead", at=b29_DROP, size=.8, high=2.32, land=2.53, fall=2.58), dict(k="storm", n=300, at=(-3.6, .55, 0), box=(5, 1.7, 6.5), slow=[(0, 9., .12)])], focus=1.02, fstop=2.8, blur=.25),
    sh(sec(458.7), "burst", "road", travel([(0, (.42, -2.75, .15), (.02, -1.2, .30), 32), (.22, (.46, -2.85, .15), (.10, -1.2, .36), 31), (.62, (.85, -3.55, .20), (.55, -1.2, .72), 29), (1., (1.75, -3.75, .22), (2.25, -1.2, .82), 28)], "at the ground we feel the blow of the first step, then we let him go", hand=.15), dict(Y=go(3., -.97, 4.6, -1.2, "b8_drive")), **HOT, later="he has come down from the porch onto the road", gait=dict(Y="sprint"), hit=[.26], hitk=1., slow=b30_SLOW, fx=[rain(who="Y", slow=b30_SLOW),
        dict(k="splash", t=.25, at=(0, -1.2, .01), size=1.05, dur=1.7, n=0, crown="#a9c4f0"), dict(k="wave", t=.25, at=(0, -1.2, 0), size=1.7, dur=1.5), dict(k="lift", t=.25, at=(0, -1.2, 0), size=1.0, dur=1.9, n=130), dict(k="spray", t=.25, at=(0, -1.2, 0), size=1.1, n=90, dur=.9), dict(k="halo", t=.22, at=(0, -1.1, -.62), dz=0., r=1.9, a=.9, col="#ffae3a", dur=.2),
        dict(k="spray", t=1.54, at=(2.32, -1.2, 0), size=.8, n=60, dur=.6, lean=(-.24, 0)), dict(k="spray", t=1.78, at=(3.48, -1.2, 0), size=.8, n=60, dur=.6, lean=(-.24, 0))], blur=.4),
    sh(sec(461), "lamps", "road", ride("Y", (.75, -3.2, .40), (.05, 0, .98), 31, "low beside him every light on the street wakes up as he passes", to=((2.0, -2.8, .48), (-.70, .1, 1.02))), dict(Y=go(7., -17., 4.9, -1.2, "b8_proud")), **dict(HOT, shine=dict(Y=[(.5, 1.1), (4.5, 2.2)])), later="farther down the road", gait=dict(Y="sprint"), fx=[rain(who="Y"), *b30_fires((-14.9, -12.7, -10.5, -8.3, -6.1, -3.9, -1.7, .5, 2.7, 4.9, 7.1, 9.3, 11.5)), *b30_heads(((-11.2, 1.0, 1.15), (1.08, 1.2, 3.65), (12.2, 1.0, 5.6)))], blur=.4),
    sh(sec(467), "chase", "road", ride("Y", (4.2, -1.9, 1.25), (-.80, -.10, 1.15), 37, "in front of both of them we see who slips", to=((3.2, -2.5, 1.0), (-1.3, .1, 1.05))), dict(Y=go(6., -13., 4.9, -1.2, "b8_drive"), S=[(-.85, "b30_grab", -19.8, -1.7, 0), (-.8, "b30_grab", -9.7, -1.7, 0, 2.0),
        (1.22, "b30_slip", -9.28, -1.7, 0, .18), (1.42, "b30_slip2", -8.86, -1.7, 0, .20), (1.64, "b30_save", -8.50, -1.7, 0, .20), (1.86, "b30_grab", .1, -1.7, 0, 1.44),
        (3.32, "r1q_skid2", .52, -1.7, 0, .18), (3.52, "r1q_skid", .92, -1.7, 0, .22), (3.78, "r1q_skid2", 1.27, -1.7, 0, .24), (4.06, "r1q_skid", 1.60, -1.7, 0, .28)]),
        **HOT, later="farther down the road", scale=dict(S=1.45), vio=dict(S=7.), gait=dict(Y="sprint", S="sprint"), eyes=dict(S=[(0, "Y")]), fx=[rain(who="Y"), dict(k="spray", t=1.24, at=(-9.0, -1.7, 0), size=1.1, n=70, lean=(.25, 0), col="#cfe0ff"), dict(k="spray", t=1.52, at=(-8.5, -1.7, 0), size=.9, n=50, lean=(.25, 0), col="#cfe0ff"), dict(k="spray", t=3.70, at=(1.5, -1.7, 0), size=1., n=60, lean=(.25, 0), col="#cfe0ff"), dict(k="spray", t=3.34, at=(.8, -1.7, 0), size=1.2, n=70, lean=(.25, 0), col="#cfe0ff")], blur=.4),
    sh(sec(471.6), "orbit", "road", b31_round("Y", [(0., 56, 1.75, 1.18, 1.38, 30), (.28, 26, 2.05, .62, 1.10, 29), (.60, -28, 2.25, .48, 1.02, 28), (1., -78, 2.90, 1.35, 1.25, 31)], "we go round him because nothing can stop him now"), dict(Y=go(9., -16., 4.9, -1.2, "b8_proud")), **dict(HOT, shine=dict(Y=[(.5, 1.1), (1.8, 2.4)])), later="farther down the road", gait=dict(Y="sprint"), slow=b31_SLOW, fx=[rain(n=620, who="Y", slow=b31_SLOW), *b31_water([q for q in b31_steps(4., -16., 4.9, -1.2, b31_SLOW) if q[0] < .7 or 6.1 < q[0] < 7.3], .8, 60), *b31_crown([q for q in b31_steps(4., -16., 4.9, -1.2, b31_SLOW) if .7 <= q[0] <= 6.1]), dict(k="embers", n=46, box=(2.6, 1.6, 2.4), col="#ffc45a"), dict(k="motes", n=60)], blur=.3, shadowres=.7),
    sh(sec(479), "glass", "den", travel([(0, (-.12, -.75, 1.38), (1.75, 2.5, 1.02), 32), (.16, (-.05, -.65, 1.38), (1.78, 2.5, 1.04), 32), (.55, (1.42, 1.42, 1.46), (2.76, 3.6, 1.24), 30), (1., (1.50, 1.56, 1.46), (2.94, 3.7, 1.24), 30)], "from the empty seat we go to the glass with the one who wakes", hand=.15), dict(F1=b31_loop("b31_doze", "b31_doze2", (-.95, 1.74, -90), -1, 4.6, 1.1), F3=[(-1, "b31_doze2", .95, 1.74, -90), (.3, "b31_doze", .95, 1.74, -90, 1.), (1.2, "b31_stir", .95, 1.74, -90, .45), (1.75, "r1r_ear", .95, 1.74, -90, .55), (2.45, "r1r_over", .95, 1.74, -90, .60), (3.20, "b31_stir", .95, 1.74, -90, .60)], F2=[(-1, "b31_nod0", *b31_DOOR), (.55, "b31_wake", *b31_DOOR, .30), (1.15, "b31_fist", *b31_DOOR, .22), (1.40, "b31_thump", *b31_DOOR, .12), (1.58, "b31_fist", *b31_DOOR, .16), (1.78, "b31_thump", *b31_DOOR, .12), (1.96, "b31_fist", *b31_DOOR, .16), (2.16, "b31_thump", *b31_DOOR, .12), (2.60, "b31_press", *b31_DOOR, .40)], Y=[(-.6, "b31_high", -5.2, 3.8, 0), (-.55, "b31_high", 11.8, 3.8, 0, 6.7)]), show=("doorglass",), slow=[(2.2, 3.1, .42)], blur=.25,gait=dict(Y="run"), feet=WORN, belt=dict(Y=1), eyelight=dict(Y=.8), shine=dict(Y=3.), eyes=dict(F2=[(.75, "Y")], F3=[(1.3, "F2")], Y=[(1.9, (2.42, 2.05, 1.6))]), fx=[dict(k="storm", n=320, at=(3.0, 5.6, 0), box=(4.5, 2.4, 5)), dict(k="ring", t=1.50, at=(2.31, 2.60, 1.50), size=.10, dur=.3, col="#ffe9c8"), dict(k="ring", t=1.88, at=(2.31, 2.60, 1.50), size=.10, dur=.3, col="#ffe9c8"), dict(k="ring", t=2.26, at=(2.31, 2.60, 1.50), size=.10, dur=.3, col="#ffe9c8")]),
    sh(sec(483), "tunnel", "tunnel", b31_with("Y", [(0, (-2.5, .70, 1.30), (2.5, -.1, 1.45), 27), (.36, (-2.0, .15, .55), (2.5, .05, 1.10), 26), (.68, (-2.2, -.75, .36), (2.5, .15, 1.05), 26), (1., (-6.4, -.45, .60), (2.5, .05, 1.10), 30)], "through the curtain of rain into a place that is only steps, until he outruns us"), dict(Y=go(7., -7.5, 4.4, -.1, "b8_drive")), **dict(HOT, shine=dict(Y=[(1.3, 1.1), (2.2, 3.6)])), gait=dict(Y="sprint"), fx=[dict(k="storm", n=520, at=(-6.6, 0, 0), box=(6.2, 3.5, 5.2)), dict(k="storm", n=170, at=(-.55, 0, 0), box=(.22, 2.1, 3.5), slant=0), *b31_water([q for q in b31_steps(5., -7.5, 4.4, -.1) if q[1] < .2], .85, 60), *b31_water([q for q in b31_steps(5., -7.5, 4.4, -.1) if q[1] >= .2], .50, 34, col="#ffd27a", sheet="#c89a58")], blur=.4),
    sh(sec(488), "lean", "tunnel", travel([(0, (8.70, -1.45, .95), (10.42, 1.75, .78), 40), (.42, (8.72, -1.42, .95), (10.44, 1.75, .78), 41), (1., (9.10, -.75, .92), (10.52, 1.75, .76), 44)], "he only crosses the picture, then we go to the one who is left behind", hand=.15), dict(S=[(-1, "b31_puff", *r1r_WALL), (-.30, "b31_puff2", *r1r_WALL, .30), (.05, "b31_puff", *r1r_WALL, .30), (.38, "b31_puff2", *r1r_WALL, .26), (.68, "b31_flat", *r1r_WALL, .26), (1.42, "b31_reach", *r1r_WALL, .45), (2.10, "b31_droop", *r1r_WALL, .50), (2.60, "b31_puff2", *r1r_WALL, .35), (2.95, "b31_puff", *r1r_WALL, .35)], Y=go(4., 4.6, 4.9, -.1, "b8_drive")), **HOT, scale=dict(S=.85), gait=dict(Y="sprint"), eyes=dict(S=[(.55, "Y"), (2.45, None)]), focus="S", fx=[*b31_water([q for q in b31_steps(4., 4.6, 4.9, -.1) if q[0] < 2.], .5, 34, col="#ffd27a", sheet="#c89a58")], blur=.4),
    sh(sec(491.3), "old", "tunnel", b32_ride("Y", ((-2.0, -.80, 1.62), (6., .5, 1.75), 32), ((-5.4, -.60, .62), (6., -.60, 3.62), 42), "he runs out and gets small, and the old enemy stands there, whole"), dict(Y=go(5., 13.2, 4.6, -.1, "b8_drive")), **HOT, gait=dict(Y="run"), fx=[dict(k="storm", n=460, at=(28.2, 0, 0), box=(9.6, 5, 8)), *b32_water([q for q in b32_steps(5., 13.2, 4.6, -.1) if q[1] > 18.3 and q[0] < 2.9], .75, 50, False)], blur=.3),
    sh(sec(494.3), "stride", "hill", b32_ride("Y", ((.95, -1.42, .42), (.02, 0, .40), 42), ((.15, -1.50, .20), (.06, 0, .42), 42), "the feet that once fell here know the way", hand=.4), dict(Y=go(5., -23.5, 3.1, 0, "b8_drive")), look="hillrain", **HOT, gait=dict(Y="run"), fx=[hillrain(n=300), *b32_water(b32_steps(5., -23.5, 3.1)[:10], .62, 54)], blur=.4),
    sh(sec(497), "breath", "hill", b32_ride("Y", ((2.10, -1.25, 1.10), (.02, 0, 1.40), 50), ((1.85, -1.10, 1.12), (.05, 0, 1.48), 54), "his breath is calm, that is the difference", hand=.3), dict(Y=b32_lungs(5., -15., 3.1)), look="hillrain", **HOT, gait=dict(Y="run"), without=HAZE, hold=SKYN, eyes=dict(Y=[(1.75, b32_LAMP)]), fx=[hillrain(n=240), *[breath(every=2 * b32_BEAT, size=.65) | dict(t=round(.06 + .27 * i, 3), seed=i) for i in range(3)]], blur=.3),
    sh(sec(500), "memory", "hill", hold(*LAMPCAM, "exactly the first picture of the lamp: we have been here"), dict(P=[(-1, "b32_sink", *ONBACK), (.05, "b32_heave", *ONBACK, .40), (.50, "b32_sink", *ONBACK, .40), (.95, "b32_try", *ONBACK, .40), (1.35, "b32_drop", *ONBACK, .30), (1.70, "b32_reach", *ONBACK, .60), (2.5, "e_finger", *ONBACK, .50)]), look="hillrain", feet=dict(P=("new", "new")), belt=dict(P=0), noblob=1, noant=1, ghost=dict(P=[(0, 0), (.7, .80)]), aura=dict(P=.15), fx=[hillrain(), breath("P", every=.9, size=.7)]),
    sh(sec(503.2), "both", "hill", push(up(-.70, -3.35, .70), up(-.45, .35, 1.16), 33, "for one breath both of them are here and look at each other", to=(up(-.35, -2.45, .72), up(-.12, .45, .98), 33)), dict(P=[(-1, "e_finger", *ONBACK), (.20, "b32_hear", *ONBACK, .35), (.54, "b32_see", *ONBACK, .66)], Y=go(4., -5.80, 4.2, .92, "b32_down")), look="hillrain", **HOT, noant=1, gait=dict(Y="run"), slow=[b32_SLOW], ghost=dict(P=.80), aura=dict(P=.15), eyes=dict(Y=[(.35, b32_HEAD)]), fx=[hillrain(n=420, who="Y", slow=[b32_SLOW]), breath("P", every=1.6, size=.7), *[dict(k="lift", t=t, at=up(x, y), size=.55, dur=2.6, n=54, seed=i) for i, (t, x, y) in enumerate(b32_steps(4.2, -5.80, 4.2, .92,slow=b32_SLOW)) if t > .3], dict(k="motes", n=40)], shadowres=.7, blur=.3),
    sh(sec(507.4), "swing", "hill", push(*LAMPCAM, "the same picture lets him go, then only the lamp still knows that he was here", to=((-1.35, -3.0, 1.30), (-.50, .6, 2.10), 37), t=(.40, 1.), hand=0), dict(P=[(-1, "b32_see", *ONBACK), (.12, "b32_gust", *ONBACK, .40), (.55, "b32_after", -.40, 0, 228, .60), (1.25, "b32_after2", -.40, 0, 228, .60)], Y=go(4., -.10, 4.8, .92, "b8_proud")), look="hillrain", **HOT, noant=1, noblob=1, gait=dict(Y="run"), ghost=dict(P=[(0, .80), (1.45, .80), (2.15, 0)]), scale=dict(P=[(2.08, 1.), (2.18, .02)]), aura=dict(P=.15), fx=[hillrain(),*b32_water(b32_steps(4., -.10, 4.8, .92)[:6], .8, 60)], blur=.3),
    sh(word("s50", None, -.2), "ridge", "hill", b33_pan("Y", up(22.6, 2.7, .95), (0, -.75, 1.25), 80, "a long lens lets him come up to us out of the dark, away from the lamp", to=((0, .12, 1.18), 74)), dict(Y=go(6., 7.5, 3.7, 0, "b8_proud")), look=("hillrain", "hillclear", .6, 7.5), **HOT, gait=dict(Y="run"), focus="Y", eyes=dict(Y=[(1.5, up(40., 2., 3.2))]), fx=[hillrain(n=130), breath(every=1.), dict(k="splash", t=1.75, at=up(12.6, -.1), size=.45)], blur=.3, later="he has run on, the lamp lies behind him"),
    sh(sec(514), "rise", "summit", crane((.75, -7.4, .80), (0, -1.0, 1.35), ((-.60, -3.6, 2.05), (.30, 3.0, 1.60)), 30, "the same way into the light as on day one hundred, but he looks"), dict(Y=[(-.6, "b8_proud", 0, -5.4, 90), (-.55, "b8_proud", *EDGE, 2.5), (2.0, "b3_there", *EDGE, .5), (2.9, "e_breathin", *EDGE, .8), (3.9, "b3_full", *EDGE, .7)], R=[(-1, "r1s_sun", -2.07, -.78, 90)]), look=("summitblue", "sunrise", 1., 5.), sun=[(0, .72), (5, .96)], gait=dict(Y="run"), feet=WORN, shine=dict(Y=[(0, 1.), (4, .4)]), fx=[dict(k="rain", n=45, t=0, dur=.7), dict(k="rain", n=35, t=0, dur=1.3), dict(k="rain", n=25, t=0, dur=2.1), breath(every=.9), MOTES]),
    sh(sec(519.3), "slide", "summit", hold((-2.6, -3.9, 1.45), (-1.40, .3, 1.08), 45, "she makes room, and the sun stands in the gap between them"), dict(R=[(-1, "e_bench", -2.07, -.78, 90), (.15, "e_benchlook", -2.07, -.78, 90, .35), (.85, "b33_shift", -2.28, -.78, 90, .28), (1.13, "e_benchlook", *BL, .40)], Y=[(-1, "b3_full", -.10, .85, 90), (.30, "b33_turn", -.10, .85, 215, .65), (1.35, "b33_touched", -.10, .85, 215, .45), (1.95, "stand", -.75, .10, 205, .9)]), sun=.96, feet=WORN, shine=dict(Y=.3), eyes=dict(Y=[(.35, "R")]), fx=[MOTES], fstop=4., focus="R"),
    sh(sec(522), "sitdown", "summit", hold((-2.25, 2.45, 1.00), (-2.05, -.70, 1.03), 46, "nothing has to be said, so nothing moves but him"), dict(R=[(-1, "e_benchlook", *BL), (.05, "r1t_up", *BL, .50), (.80, "r1t_down", *BL, .55), (1.50, "r1t_nod", *BL, .30), (2.0, "e_bench", *BL, .7)], Y=[(-.35, "stand", -1.00, .02, 180), (-.25, "stand", -1.70, -.20, 180, .70), (.42, "stand", -1.70, -.36, 90, .40), (.80, "b33_lower", *BR, .40), (1.20, "b33_sat", *BR, .22), (1.55, "b33_sigh", *BR, .65), (2.4, "e_bench", *BR, .6)]), look=b33_SOFT, sun=.96, feet=WORN, shine=dict(Y=.05), eyes=dict(Y=[(0, None), (1.5, "R"), (2.15, (4., 40., 3.))]), fx=[MOTES]),
    sh(sec(525), "day1", "summit", travel([(0, (-2.60, -.26, 1.10), (-1.80, -.56, 1.06), 31), (.30, (-2.60, -.26, 1.10), (-1.80, -.56, 1.07), 31), (1, (-2.58, -.32, 1.22), (-1.90, -.48, 1.19), 36)], "we sit where she sits and see how small the number is now", hand=.15), dict(Y=[(-1, "b33_feel", *BR), (.30, "b33_dip", *BR, .35), (.90, "b33_draw", *BR, .40), (1.3, "b33_see", *BR, .50), (2.0, "r1t_closer", *BR, .55), (2.65, "r1t_out", *BR, .50), (3.15, "b33_see", *BR, .50)], R=[(-1, "e_bench", *BL)]), look=b33_SOFT, sun=.96, feet=WORN, hold=dict(sphone=[(0, b33_half()), *b33_HUM, (.90, b33_hand(-1.05), .30)]), phone=[(0, "dark"), (.9, "DAY 1")], glass=[(1.7, 0), (2.6, .8)], shine=dict(Y=.05), fx=[MOTES], focus=[(0, (-1.85, -.62, .80)), (.95, (-1.85, -.62, .80)), (1.75, (-1.98, -.35, 1.2))], fstop=5.6),
    sh(sec(528.6), "away2", "summit", push((-2.25, -2.10, 1.20), (-2.02, .10, 1.19), 36, "the phone goes down, and behind it stands the sun he once missed", by=.12), dict(Y=[(-1, "b33_see", *BR), (.45, "b33_draw", *BR, .40), (.85, "b33_dip", *BR, .35), (1.35, "b33_sun", *BR, .55), (2.3, "b33_glance", *BR, .50)], R=[(-1, "e_bench", *BL), (.15, "r1t_peek", *BL, .50), (1.0, "r1t_sky", *BL, .60), (2.1, "e_bench", *BL, .60)]), sun=.965, feet=WORN, shine=dict(Y=[(.6, .2), (2.2, .6)]), eyes=dict(Y=[(0, None), (2.3, "R")], R=[(0, None), (1.9, "Y")]), hold=dict(sphone=[(0, b33_hand(-.45)), (1.15, b33_pk(), .15)]), size=dict(sphone=[(0, 1.), (.95, 1.), (1.3, .6)]), phone=[(0, "DAY 1"), (1.0, "dark")], glass=[(0, .8), (.6, 0)], fx=[MOTES], focus=[(0, (-1.98, -.35, 1.2)), (.7, (-1.98, -.35, 1.2)), (1.6, "Y")], fstop=5.6),
    sh(sec(532), "small", "summit", push((-1.05, -3.75, 1.08), (-1.50, .4, .82), 40, "even the shadow may sit down now, it is only small", by=.14), dict(R=[(-1, "e_bench", *BL), (.10, "r1t_Rin", *BL, .75), (1.0, "r1t_Rout", *BL, .75), (1.85, "r1t_Rin", *BL, .60), (2.55, "r1t_past", *BL, .55), (3.35, "r1t_Rout", *BL, .65), (4.2, "b34_near", *BL, .9), (5.15, "r1t_nearin", *BL, .7)], Y=[(-1, "b33_sun", *BR), (.05, "r1t_Yin", *BR, .85), (1.0, "b33_sun", *BR, .80), (2.0, "b34_down", *BR, .55), (4.0, "r2d_breath", *BR, .60), (4.62, "r2d_sigh", *BR, .60), (5.24, "e_bench", *BR, .70)], S=[(-.75, "tired", 1.95, -1.15, 175), (-.7, "tired", -.80, -.80, 175, 2.5), (1.85, "b34_puff", *b34_G[:2], 160, .30), (2.2, "b34_puff2", *b34_G[:2], 160, .35), (2.6, "b34_puff", *b34_G[:2], 160, .30), (2.95, "b34_ask", *b34_G[:2], 140, .35), (3.65, "b34_plop", *b34_G, .50), (4.45, "b34_rest", *b34_G, .70)]), scale=dict(S=.38), vio=dict(S=.5), sun=[(0, .965), (5.8, .975)], feet=WORN, eyes=dict(Y=[(2.2, "S"), (4.0, None)], S=[(2.9, "Y"), (3.9, None)]), fx=[MOTES, b34_wind, breath("S", every=.6, size=.35, dur=4.)]),
    sh(word("s51", None, -.2), "backs", "summit", crane((-1.70, -3.25, 1.30), (-1.66, 2.0, 1.12), ((-1.50, -5.0, 3.35), (-.4, 12., -.6)), 34, "we rise behind three small backs until the city is bigger than all of it"), dict(R=[(-1, "r1t_nearin", *BL), *r1t_calm("r1t_nearout", "r1t_nearin", BL, .05, 3.0, .95), (3.95, "b34_near", *BL, .8)], Y=[(-1, "e_bench", *BR), (.7, "b34_near2", *BR, 1.0), (1.75, "r1t_along", *BR, .85), (2.75, "r1t_along2", *BR, .90), (3.80, "b34_near2", *BR, .90)], S=[(-1, "b34_rest", *b34_G), (.05, "r2d_up", *b34_G, .60), (.72, "r2d_sink", *b34_G, .62), (1.4, "b34_plop", *b34_G, .8), (2.25, "r3b_tapl", *b34_G, .45), (2.95, "r3b_tapr", *b34_G, .45), (3.60, "r3b_tapl", *b34_G, .45), (4.25, "b34_plop", *b34_G, .50)]), scale=dict(S=.38), vio=dict(S=.5), sun=[(0, .975), (5.2, .99)], feet=WORN, noant=1, noblob=1, num=[b34_bird(-11., 20., 4.6, 2.6, .12, .9)], fx=[*b34_sun(.2, 4.6), *b34_wash(.4, 3.6), *b34_gold(34, .5, 4.4), MOTES, b34_wind]),
    sh(sec(543), "view", "summit", push((-1.62, -4.35, 1.78), (-.40, 12., 1.55), 35, "we stay behind the three of them: the view he had missed belongs to somebody now", to=((-1.66, -3.55, 1.62), (-.20, 12., 1.95), 35), t=(0., 1.), ease=(.10, .55), hand=.12), dict(R=[(-1, "b34_near", *BL), *r1t_calm("r1t_nearin", "r1t_nearout", BL, .05, 6.6, .95)], Y=[(-1, "b34_near2", *BR), *r1t_calm("r1t_along", "r1t_along2", BR, .15, 6.6, 1.05)], S=[(-1, "b34_plop", *b34_G), *r1t_calm("r3b_tapl", "r3b_tapr", b34_G, .10, 6.6, .70)]), scale=dict(S=.38), vio=dict(S=.5), sun=[(0, .99), (7., 1.)], feet=WORN, blur=.5, noant=1, noblob=1, num=[b34_bird(-13., 24., 2.6, 3.4, .32, 1.3), b34_bird(-16.5, 27., 3.9, 3.5, .30, 1.1, 4.)], fx=[*b34_sun(-6., 1.), *b34_wash(-6., -3.), *b34_gold(34, -4., -1.), *b34_gold(16, .3, 5.5, 9), b34_wind, dict(k="motes", n=40)]),
]
import stick_body; stick_body.on(globals(), air=("b21_ontop", "b21_roll", "b21_sunk"), extra={"pass": dict(armk=dict(Y=.88))})   # arms, shoulders, knees and heads that cannot bend the wrong way (2026-12-24). Leave this line here
HUD = []
HP = globals().get("HP", {})
_poses_0 = poses
def poses():
    _poses_0()
    motion.relax(POSES_0_); PO.update(POSES_0_)
_poses_1 = poses
def poses():
    _poses_1()
    motion.relax(POSES_1_); PO.update(POSES_1_)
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
_poses_22 = poses
def poses():
    _poses_22()
    motion.relax(POSES_22_); PO.update(POSES_22_)
_poses_23 = poses
def poses():
    _poses_23()
    motion.relax(POSES_23_); PO.update(POSES_23_)
_poses_24 = poses
def poses():
    _poses_24()
    motion.relax(POSES_24_); PO.update(POSES_24_)
_poses_25 = poses
def poses():
    _poses_25()
    motion.relax(POSES_25_); PO.update(POSES_25_)
_poses_26 = poses
def poses():
    _poses_26()
    motion.relax(POSES_26_); PO.update(POSES_26_)
_poses_27 = poses
def poses():
    _poses_27()
    motion.relax(POSES_27_); PO.update(POSES_27_)
_poses_28 = poses
def poses():
    _poses_28()
    motion.relax(POSES_28_); PO.update(POSES_28_)
_poses_29 = poses
def poses():
    _poses_29()
    motion.relax(POSES_29_); PO.update(POSES_29_)
_poses_30 = poses
def poses():
    _poses_30()
    motion.relax(POSES_30_); PO.update(POSES_30_)
_poses_31 = poses
def poses():
    _poses_31()
    motion.relax(POSES_31_); PO.update(POSES_31_)
_poses_32 = poses
def poses():
    _poses_32()
    motion.relax(POSES_32_); PO.update(POSES_32_)
_poses_33 = poses
def poses():
    _poses_33()
    motion.relax(POSES_33_); PO.update(POSES_33_)
_poses_34 = poses
def poses():
    _poses_34()
    motion.relax(POSES_34_); PO.update(POSES_34_)
_poses_35 = poses
def poses():
    _poses_35()
    motion.relax(POSES_35_); PO.update(POSES_35_)
_poses_36 = poses
def poses():
    _poses_36()
    motion.relax(POSES_36_); PO.update(POSES_36_)
_poses_37 = poses
def poses():
    _poses_37()
    motion.relax(POSES_37_); PO.update(POSES_37_)
_poses_38 = poses
def poses():
    _poses_38()
    motion.relax(POSES_38_); PO.update(POSES_38_)
_poses_39 = poses
def poses():
    _poses_39()
    motion.relax(POSES_39_); PO.update(POSES_39_)
_poses_40 = poses
def poses():
    _poses_40()
    motion.relax(POSES_40_); PO.update(POSES_40_)
_poses_41 = poses
def poses():
    _poses_41()
    motion.relax(POSES_41_); PO.update(POSES_41_)
_poses_42 = poses
def poses():
    _poses_42()
    motion.relax(POSES_42_); PO.update(POSES_42_)
_poses_43 = poses
def poses():
    _poses_43()
    motion.relax(POSES_43_); PO.update(POSES_43_)
_poses_44 = poses
def poses():
    _poses_44()
    motion.relax(POSES_44_); PO.update(POSES_44_)
_poses_45 = poses
def poses():
    _poses_45()
    motion.relax(POSES_45_); PO.update(POSES_45_)
_poses_46 = poses
def poses():
    _poses_46()
    motion.relax(POSES_46_); PO.update(POSES_46_)
_poses_47 = poses
def poses():
    _poses_47()
    motion.relax(POSES_47_); PO.update(POSES_47_)
_poses_48 = poses
def poses():
    _poses_48()
    motion.relax(POSES_48_); PO.update(POSES_48_)
_poses_49 = poses
def poses():
    _poses_49()
    motion.relax(POSES_49_); PO.update(POSES_49_)
_poses_50 = poses
def poses():
    _poses_50()
    motion.relax(POSES_50_); PO.update(POSES_50_)
_poses_51 = poses
def poses():
    _poses_51()
    motion.relax(POSES_51_); PO.update(POSES_51_)
_poses_52 = poses
def poses():
    _poses_52()
    motion.relax(POSES_52_); PO.update(POSES_52_)
_poses_53 = poses
def poses():
    _poses_53()
    motion.relax(POSES_53_); PO.update(POSES_53_)
_poses_54 = poses
def poses():
    _poses_54()
    motion.relax(POSES_54_); PO.update(POSES_54_)
_poses_55 = poses
def poses():
    _poses_55()
    motion.relax(POSES_55_); PO.update(POSES_55_)
_poses_56 = poses
def poses():
    _poses_56()
    motion.relax(POSES_56_); PO.update(POSES_56_)
# ---- after the review of 2026-12-24
POSES_FX_ = dict(
    # the red 0 over him: he looks up at it, then down at the shoes in his hand
    fx_up=P_(**{**_OV, "hip": (-.04, 0, .83), "lean": .12, "curl": .9, "nod": -.30, "yaw": .12, "brow": 1.5, "wide": 1.35, "hands": two((.10, .17, .96), (.53, -.05, 1.06))}),
    fx_down=P_(**{**_OV, "hip": (-.06, 0, .80), "lean": .24, "curl": 1.3, "nod": .34, "yaw": .16, "brow": 1.5, "wide": .75, "hands": two((.12, .16, .98), (.52, -.05, 1.05))}),
    fx_lean=P_(hip=(-.02, 0, .84), lean=.46, curl=1.1, nod=.30, tilt=.14, hands=sym(.22, .27, .86), feet=A.APART),
    # much too fast in new shoes: upright, head back, eyes wide. The arms come from the joints of the runner
    fx_panic=P_(hip=(.02, 0, .90), lean=.02, curl=-.25, nod=-.10, side=.04, brow=1.1, wide=1.4),
    # the umbrella: first over itself, the hand beside the face, then over the kneeling runner
    fx_dry=P_(hip=(-.02, 0, .89), lean=.06, curl=.3, nod=.14, tilt=.10, hands=two((.10, .22, .84), (.30, -.30, 1.18)), feet=A.APART),
    fx_roof=P_(hip=(-.06, 0, .86), lean=.22, curl=.4, nod=.16, tilt=.16, hands=two((.12, .24, .84), (.50, -.36, 1.24)), feet=A.STEP),
    fx_offer=P_(hip=(-.07, 0, .84), lean=.28, curl=.4, nod=.10, tilt=-.10, hands=two((.42, .30, .98), (.51, -.36, 1.21)), feet=A.STEP),
    # three o'clock: his face turned to us and to the phone, the other arm stays under the blanket
    fx_night=P_(**b18_L, yaw=-.62, nod=.30, hands=two((-.44, -.10, .66), (-.02, -.19, .14))),
    fx_nightlow=P_(**{**b18_L, "wide": .35, "brow": .2}, yaw=-.55, nod=.22, hands=two((-.47, -.08, .56), (-.02, -.19, .14))),
    fx_nightwide=P_(**{**b18_L, "wide": 1.4, "brow": 1.2}, yaw=-.66, nod=.36, hands=two((-.43, -.10, .70), (-.02, -.19, .14))),
    fx_bonk=P_(**{**b18_L, "wide": .3, "brow": 1.3}, yaw=-.50, nod=.14, hands=two((-.46, -.02, .64), (-.02, -.19, .14))),
    fx_feel=P_(**{**b18_L, "wide": .3, "brow": 1.3}, yaw=-.50, nod=.14, hands=two((-.50, -.05, .49), (-.02, -.19, .14))),   # the hand feels for the phone on his face
    # the arm that threw the pillow stays where it fell, on top of the bed
    fx_flung=P_(**{**b22_L, "wide": .8, "brow": 1.2}, yaw=.10, nod=.32, hands=two((-.37, .60, .40), (-.10, -.24, .20))),
    fx_flung2=P_(**{**b22_L, "wide": 1.2, "brow": 1.}, yaw=-.12, nod=.34, hands=two((-.35, .60, .42), (-.10, -.24, .20))))
_poses_fx = poses
def poses():
    _poses_fx()
    motion.relax(POSES_FX_); PO.update(POSES_FX_)
# one hand holds the phone, the other arm runs: field freearm={person: (1 = right arm, number that is raised after a change here)}. The arm is the one of stick_joints.py
def _one_arm():
    import stick_joints as J
    inner = J.bake
    def bake(s, *a, **k):
        out, act = inner(s, *a, **k)
        for n, (i, ver) in (s.get("freearm") or {}).items():
            q = act[n]; R = []; last = None
            for g, f in enumerate(out[n]):
                t = g / 30; w = q.W.get(q.idx(t)); run = bool(w and w["name"] in J.RUNS)
                if run: z = q.far(w, t) / w["L"]; c = lambda o: [math.cos(PI * (z + o - (1 if j == w["lead"] else 0))) for j in (0, 1)]; last = (w["name"], c(.72), c(.66))
                R.append((f["on"] if run else 0., last))
            W = J.smooth([min(1., r[0] * 1.25) for r in R]); first = next((r[1] for r in R if r[1]), None)
            for g, f in enumerate(out[n]):
                nm, V, X = R[g][1] or first; m, sw, e0, e1, e2, tw = J.ARMS[nm]; v, x = V[1 - i], X[1 - i]; p = dict(f["p"]); arm = (m + sw * v - .35 * p["lean"], e0 + e1 * x + e2 * x * x, .33 - .04 * v, J.mix(.10, -.27, J.ss((x + 1) / 2)), W[g])
                still = (*arm[:4], 0.); two_ = [still, still]; two_[i] = arm; p["tw"] = p["tw"] + W[g] * .5 * tw * (V[0] - V[1]) / 2
                if ver > 1:   # the hand with the phone goes down and forward with the chest: otherwise the head dips into the phone at every step
                    p0 = PO[J.A.base(f["nm"])]; mid = lambda q_: sum(J.shoulders(q_), J.Vector()) / 2; h_ = list(p["hands"]); to = mid(p) + J.Vector(p0["hands"][1 - i]) - mid(p0) + J.Vector((.06, 0, -.05)); h_[1 - i] = tuple(J.mix(x_, y_, W[g]) for x_, y_ in zip(h_[1 - i], to)); p["hands"] = h_
                p["arm"] = tuple((*c_, *h) for c_, h in zip(two_, p["hands"])); p = J.aimed(p); p["arm"] = tuple((*c_, *h) for c_, h in zip(two_, p["hands"])); f["p"] = p
        return out, act
    J.bake = bake
_one_arm()
