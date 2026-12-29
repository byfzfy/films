import motion
from storykit import P, PO, sym
from cinema import *
"""YOU LOST YOUR 100-DAY STREAK. NOW WHAT?   40 scenes on the song. Read src/films/auto12242/PLAN.md first; places, things, effects and extra fields: top of world.py.
RULES FOR ANIMATORS: times (at), keys, CAST, poses, helpers and the shared cameras (LAMPCAM) stay. Inside a scene everything may become better: acting, camera, effects. Seconds in a scene count from its own start.
He always runs to the right. Foot landings: run(T, X) puts one landing of a running person exactly on second T at place X, the others follow every half beat."""
import math
from cinema import hold, push, pull, travel, track, orbit, crane, rack
from mathutils import Matrix
from storykit import PO
from stick_beats import *
from stick_beats import _lines
import stick_acts as A, stick_motion as SMO
import ownfx   # the effects spray and chunks of this film
HILLSLOPE = .36
def HILL(x, y): return HILLSLOPE * x + .03 * math.sin(x * .9) if isinstance(x, (int, float)) else HILLSLOPE * x + .03 * __import__("numpy").sin(x * .9)
GROUND = {"hill": HILL}
def up(x, y, z=0.): return (x, y, HILL(x, y) + z)      # a point over the hill road, for cameras and effects
FINISH = "round"
CAST = dict(Y=dict(trait="You", name="YOU", col="#ffae1c", face=True), P=dict(trait="You", name="DAY 1", col="#ffe9b8", face=True), S=dict(trait="Shadow", name="DOUBT", col="#2a2148", markc="#1d1733", face=True, size=1.35),
            F1=dict(trait="Crowd", name="FRIEND", col="#5fb7e0", mark="cap", markc="#22406a", face=True), F2=dict(trait="Crowd", name="FRIEND", col="#e8685a", mark="headband", markc="#fff2d8", face=True), F3=dict(trait="Crowd", name="FRIEND", col="#6ecf86", mark="headphones", markc="#23303c", face=True))
TR = Matrix.Translation; RZ = lambda a: Matrix.Rotation(a, 4, "Z"); RY = lambda a: Matrix.Rotation(a, 4, "Y")
GRIP = TR((.03, 0, -.235))                                # shoes hang from the fingers: ("Y", "hangR", GRIP)
PHONE = TR((0, 0, .10)) @ RZ(-1.05) @ RY(.25)                                     # the phone in both hands, screen to his eyes
PI = math.pi; B = 60 / 119.8                                        # one beat
sym, two, P_, Q = A.sym, A.two, A.P, A.Q
A.LOW.add("sleeping")
def poses():
    PO.update(
        overbin=P_(lean=.10, nod=.34, curl=.5, hands=two((.10, .19, .80), (.55, -.05, 1.12)), feet=A.APART),
        lowhead=P_(hip=(-.02, 0, .90), lean=.16, curl=1.1, nod=.55, hands=two((.08, .19, .80), (.10, -.21, .80))),
        tall=P_(lean=-.06, curl=-.6, nod=-.04, hands=two((.02, .23, .81), (.05, -.23, .81)), feet=A.APART),
        sitphone=Q("sit", lean=.14, curl=.7, nod=.30, hands=sym(.42, .045, .88)),
        sitreach=Q("sit", lean=.10, tw=-.35, yaw=-.5, hands=two((.28, .14, .68), (.38, -.50, .76))),
        sitshoes=Q("sit", lean=.62, curl=.6, nod=.20, hands=two((.28, .16, .66), (.52, -.10, .22))),
        tie=Q("sit", lean=.92, curl=.8, nod=.16, hands=two((.44, .17, .30), (.44, .04, .30))),
        tietight=Q("sit", lean=.74, curl=.5, nod=.24, hands=two((.40, .30, .50), (.40, -.07, .50))),
        setlow=P_(hip=(-.16, 0, .64), lean=.98, curl=.2, nod=-.62, hands=two((.46, .18, .10), (-.30, -.26, .74)), feet=two((.24, .10, 0), (-.46, -.10, .02)), toe=(0, .85)),
        whisper=P_(hip=(-.10, 0, .66), lean=.92, curl=.5, nod=-.20, hands=two((.62, .24, .74), (.30, -.24, .52)), feet=A.STEP),
        offerpad=P_(lean=.24, curl=.4, nod=.05, hands=two((.06, .22, .82), (.46, -.08, .80)), feet=A.STEP),
        gamepad=Q("sit", lean=.16, curl=.5, nod=.02, hands=sym(.34, .07, .80)),
        sleeping=P_(hip=(0, 0, .14), lean=-1.48, curl=.1, yaw=.35, feet=sym(.80, .09, .02), hands=sym(.02, .17, .12), el=[(0, 1, .1)] * 2),
        stretch=P_(hip=(-.20, 0, .72), lean=.86, curl=.3, nod=.10, hands=sym(.40, .10, .30), feet=two((.46, .10, .0), (-.16, -.11, 0)), toe=(-.35, 0)))
def run(T, X, y=-1.2, who="Y", gait="sprint", v=None, nm="run", back=1.4, after=3.6):
    """keys of a person who runs through the picture to the right and lands on X at second T. sprint: a landing every half beat (4.96 m/s). gait="run", v=2.6: the slower running of the first days. Give the scene gait={"Y": gait}"""
    lo, hi, st = (1.242, 2.05, .216) if gait == "sprint" else (.842, 1.447, .335); L = lo if v is None else min(hi, max(lo, v * st)); v = v or L / (B / 2); D = max(3, math.ceil(v * (back + after) / L)) * L; K = [(-back, nm, 0., y, 0), (-back, nm, D, y, 0, D / v + .32)]
    a = SMO.Actor(K, lambda t: 1., gait, tempo=1.08); C = [(c[1], c[0][0]) for f in (0, 1) for c in a.contacts(1, f)[1:] if c[1] > -back + .35]; t, x = min(C, key=lambda c: abs(c[0] - T)); return [(-back + T - t - .02, nm, X - x, y, 0), (-back + T - t, nm, X - x + D, y, 0, D / v + .32)]
def rain(who="Y", n=230, **k): return dict(k="storm", n=n, who=who, **k)
# the picture of Day 1 that comes back at the end: exactly this camera, twice
LAMPCAM = ((-2.4, -4.6, .55), (-.37, -.05, 1.20), 28)
FALL = (-.95, 0, 0)                                     # where he lies on Day 1, and where his past self lies later
RUG = (0, 0, -55); SHOES = (.72, -.45, 0, -35); NUM = (.30, 1.05, 3.02)  # the opening place: him, his worn shoes, the number
AT = {k: beat(n) for k, n in dict(open=0, smile=4, zero=6, d1run=8, d1far=12, d20bed=16, d20foot=19, d50offer=21, d50out=24, d80rain=26, d80fog=27, d80wind=28, d80rest=29, d100=30, asleep=35, phone0=38, cold=40, whisper=44, tobin=46, bin=48, piece=50, grip=51, breath=52, laces=54, drop1=56, start=58, drop=60, ground=64, puddle=66, side=67, orbit=68, shoulder=72, climb=76, stride=77, climb2=79, lamp=80, past=82, day1=85, ridge=88, land=94).items()}
LENGTH = ending(48.0)
WANT = dict(s1=.05, s2=22.25, s3=42.30, s4=44.72); HEAD = WANT["s1"]; GAP = {}; _e = None
for _i, _d, _w in _lines(): GAP.update({_i: round(WANT[_i] - _e, 4)} if _e is not None else {}); _e = WANT[_i] + _d
def sh(at, key, set_, cam, act, **k): return dict(at=at[key] if isinstance(at, dict) else at, key=key, set=set_, cam=cam, act=act, **k)   # at: always the table AT, the beat of the scene stands there
CAM80 = dict(off=(.7, -3.9, -.10), h=1.30, lens=32, lag=.06, lead=.1); DAY80 = dict(n=80, at=(.15, 1.6, 2.55), size=.55, follow="Y", still=1)   # the three mornings of Day 80 share one framing
def Y(*k): return dict(Y=list(k))
KNEEL = (-1, "knees", *RUG); WORN = dict(Y="worn"); NEW = dict(Y="new"); SPR = dict(Y="sprint"); LIT = dict(Y=1.); GO = dict(eyelight=LIT, shine=LIT, wear=WORN, gait=SPR)
H = lambda key, s: round(s - AT[key], 3)                # a second of the song -> second of the scene
# ---- b5
b5_F = two((-.03, .10, 0), (.07, -.10, 0))
b5_OVER = dict(hip=(-.03, 0, .845), lean=.17, curl=1.1, nod=.44, yaw=.30, brow=.9, wide=.8, feet=b5_F)
b5_EL = [(-.7, .7, -.3), (-.1, .3, -1.)]
POSES_0_ = dict(
    b5_over=P_(**{**b5_OVER, "hands": two((-.04, .20, .80), (.55, -.05, 1.12))}),
    b5_sag=P_(**{**b5_OVER, "nod": .54, "lean": .20, "hands": two((-.03, .20, .79), (.55, -.05, 1.075))}),
    b5_loose=P_(hip=(0, 0, .885), lean=.08, curl=.8, nod=.50, hands=two((-.03, .20, .80), (.288, -.446, 1.09)), feet=b5_F, el=b5_EL),
    b5_tight=P_(hip=(0, 0, .885), lean=.02, curl=.3, nod=.42, hands=two((-.03, .20, .80), (.265, -.440, 1.135)), feet=b5_F, el=b5_EL),
    b5_low=P_(hip=(-.03, 0, .845), lean=.20, curl=1.25, nod=.60, brow=1., wide=.35, hands=two((.08, .18, .78), (.13, -.25, .80)), feet=A.APART),
    b5_sink=P_(hip=(-.04, 0, .825), lean=.25, curl=1.45, nod=.68, brow=1., wide=.30, hands=two((.10, .17, .76), (.15, -.24, .785)), feet=A.APART),
    b5_fill=P_(hip=(.01, 0, .895), lean=-.11, curl=-1.0, nod=-.12, brow=.1, wide=1.2, hands=two((-.02, .27, .84), (.06, -.295, .845)), feet=A.APART),
    b5_calm=P_(hip=(0, 0, .890), lean=-.05, curl=-.7, nod=.02, brow=-.12, wide=1.05, hands=two((.0, .25, .82), (.08, -.28, .83)), feet=A.APART),
    b5_tie=Q("sit", hip=(0, 0, .605), lean=.88, curl=.8, nod=.10, yaw=.25, hands=two((.52, .15, .26), (.52, .05, .26))),
    b5_dip=Q("sit", hip=(0, 0, .605), lean=.95, curl=.9, nod=.14, yaw=.25, hands=two((.52, .13, .23), (.52, .07, .23))),
    b5_pull=Q("sit", hip=(0, 0, .605), lean=.66, curl=.3, nod=.10, yaw=.30, hands=two((.62, .30, .46), (.62, -.10, .46))),
    b5_up=Q("sit", hip=(0, 0, .605), lean=.62, curl=.1, nod=-.34, yaw=.34, hands=two((.61, .29, .45), (.61, -.09, .45))),
    b5_uneasy=P_(hip=(-.05, 0, .86), lean=-.14, curl=.7, nod=.02, hands=two((.20, .20, 1.00), (.16, -.20, .94)), feet=A.APART))
b5_HOOK = RZ(-.96) @ TR((.045, 0, -.262))
b5_HELD = RZ(-.96) @ TR((.030, -.030, -.212))
# ---- b4
b4_FEET = sym(-.46, .11, .03)
b4_LIE = dict(hip=(0, 0, .14), lean=-1.48, curl=.1, feet=sym(.80, .09, .02), el=[(0, 1, .1), (.6, .8, -.3)], wide=.3, brow=.3)
b4_KN = dict(feet=b4_FEET, toe=(1.2, 1.2), brow=1.)
b4_SEAT = dict(hip=(0, 0, .604), feet=A.SEAT)
b4_SHOES = (.38, -.46, 0, -35)
b4_SW = (-1.01, .65, -35)
POSES_1_ = dict(
    # asleep: right arm lies on the edge of the bed, comes up for the clock, falls down limp, and he turns away
    b4_sleep=P_(**b4_LIE, yaw=-.95, nod=.25, hands=two((.02, .17, .12), (-.46, -.64, .12))),
    b4_sleepup=P_(**b4_LIE, yaw=-1.05, nod=.30, hands=two((.02, .17, .12), (-.40, -.54, .46))),
    b4_sleepoff=P_(**b4_LIE, yaw=.55, nod=.10, hands=two((.02, .17, .12), (-.46, -.65, .09))),
    # phone0
    b4_phone=P_(**b4_SEAT, lean=.14, curl=.7, nod=.28, brow=.2, hands=sym(.46, .045, .91)),
    b4_phonehit=P_(**b4_SEAT, lean=.10, curl=.5, nod=.22, brow=1., wide=1.3, hands=sym(.47, .045, .89)),
    b4_phonesink=P_(**b4_SEAT, lean=.27, curl=1.2, nod=.44, brow=1., hands=sym(.45, .045, .80)),
    # cold: three bass hits press him to the floor
    b4_kneel=P_(**b4_KN, hip=(-.10, 0, .47), lean=.10, curl=.6, nod=.32, hands=sym(.12, .20, .46)),
    b4_sag=P_(**b4_KN, hip=(-.12, 0, .44), lean=.40, curl=1.2, nod=.50, hands=sym(.24, .19, .32)),
    b4_fold=P_(**b4_KN, hip=(-.18, 0, .39), lean=.90, curl=1.2, nod=.48, hands=sym(.34, .17, .09)),
    b4_small=P_(**b4_KN, hip=(-.24, 0, .34), lean=1.10, curl=1.4, nod=.60, hands=sym(.42, .14, .06)),
    b4_loom=P_(hip=(-.02, 0, .86), lean=.24, curl=.9, nod=.30, hands=sym(.12, .26, .90), feet=A.APART),
    # whisper
    b4_bowed=P_(**b4_KN, hip=(-.11, 0, .45), lean=.26, curl=1., nod=.30, hands=sym(.18, .20, .40)),
    b4_toshoe=P_(**b4_KN, hip=(-.05, 0, .45), lean=.72, curl=1.2, nod=.26, yaw=.06, hands=two((.24, .20, .22), (.56, .0, .19))),
    b4_bend0=P_(hip=(-.18, 0, .74), lean=.66, curl=.5, nod=-.05, hands=two((.34, .30, .66), (.22, -.24, .60)), feet=A.STEP),
    b4_ear=P_(hip=(-.10, 0, .66), lean=.92, curl=.6, nod=-.12, hands=two((.38, .32, .56), (.30, -.24, .52)), feet=A.STEP),
    b4_ear2=P_(hip=(-.06, 0, .60), lean=1.04, curl=.7, nod=-.16, hands=two((.38, .32, .50), (.30, -.24, .48)), feet=A.STEP),
    # tobin: the shoes are held away from the body, so they never touch the legs
    b4_slump=P_(hip=(-.03, 0, .845), lean=.26, curl=1.3, nod=.34, brow=1., hands=two((.04, .19, .76), (.38, -.20, .86))))
b4_busy = SMO.BUSY.add("b4_slump")
# ---- b8
b8_FT = dict(feet=[(-.20, .11, .03), (-.20, -.11, .03)], toe=(1.4, 1.4))
POSES_2_ = dict(
    b8_drive=P_(lean=.10, curl=.25, nod=-.06),                              # uphill at full speed: the chest leads
    b8_proud=P_(lean=.04, curl=-.35, nod=-.05),                              # the same speed, open chest: it costs him nothing any more
    b8_down=dict(A.DOWN),
    b8_hear=P_(hip=(.60, 0, .14), lean=1.36, curl=-.2, nod=-.62, yaw=.45, hands=two((1.08, .30, .04), (1.10, -.32, .04)), **b8_FT),
    b8_rise=P_(hip=(.60, 0, .15), lean=.98, curl=-.6, nod=-.92, yaw=.95, tw=.12, wide=1.35, brow=.8, hands=two((1.12, .30, .05), (1.10, -.28, .04)), **b8_FT),
    b8_after=P_(hip=(.60, 0, .15), lean=.92, curl=-.7, nod=-.98, yaw=.55, tw=.05, wide=1.35, brow=.8, hands=two((1.42, .24, .46), (1.10, -.28, .04)), **b8_FT))
def b8_run(T, X, y, nm): return [(k[0], nm, *k[2:]) for k in run(T, X, y=y)]
def b8_wet(t, x, size, **k): return {**dict(k="water", t=round(t, 3), at=up(x, 0), size=size * 1.5, gold=.45, n=150, sheet=.3), **k}
def b8_fire(**k): return dict(k="flame", who="Y", slope=HILLSLOPE, **k)
b8_HOT = {**GO, "shine": dict(Y=1.2), "aura": dict(Y=.7)}
b8_GHOST = {**b8_HOT, "wear": dict(Y="worn", P="new")}
b8_HALO = dict(k="halo", at=("P", "head"), dz=-.10, r=.95, a=.30, col="#a9c4ff")
b8_SUN = {**GO, "shine": dict(Y=.22), "soft": .35}
b8_HIT = H("ridge", beat(91))
# ---- b1
b1_FT = A.sym(-.46, .12, .0)
b1_FK = A.sym(-.46, .11, .03)
b1_HOPE = dict(brow=1.3, wide=1.2)
b1_SAD = dict(brow=1.4, wide=.9)
b1_GRAB = (1.60, -.27, .05)
b1_low = A.LOW.update({"b1_dive", "b1_smash", "b1_down", "b1_pull", "b1_spent"})
POSES_3_ = dict(
    b1_totter=P_(hip=(-.34, 0, .70), lean=.16, curl=.3, nod=-.16, hands=A.two((.44, .24, 1.12), (.04, -.36, .66)), feet=b1_FT, toe=(.20, .20), **b1_HOPE),
    b1_buckle=P_(hip=(-.22, 0, .61), lean=.24, curl=.6, nod=-.20, hands=A.two((.50, .26, 1.20), (.00, -.42, .70)), feet=b1_FT, toe=(.60, .60), **b1_HOPE),
    b1_land=P_(hip=(-.10, 0, .43), lean=.46, curl=1.0, nod=.20, hands=A.two((.36, .30, .60), (.30, -.34, .56)), feet=b1_FK, toe=(1.2, 1.2), **b1_SAD),
    b1_sink=P_(hip=(-.12, 0, .465), lean=.24, curl=1.1, nod=.44, hands=A.sym(.18, .20, .44), feet=b1_FK, toe=(1.2, 1.2), **b1_SAD),
    b1_plead=P_(hip=(-.10, 0, .48), lean=.02, curl=.1, nod=-.22, hands=A.two((.40, .16, .98), (.20, -.22, .56)), feet=b1_FK, toe=(1.2, 1.2), **b1_HOPE),
    b1_flinch=P_(hip=(-.16, 0, .43), lean=.40, curl=1.4, nod=.30, tilt=-.10, hands=A.two((.30, .20, 1.10), (.28, -.22, 1.00)), feet=b1_FK, toe=(1.2, 1.2), **b1_SAD),
    b1_kneel=P_(hip=(-.10, 0, .47), lean=.14, curl=.9, nod=.30, hands=A.sym(.14, .20, .46), feet=b1_FK, toe=(1.2, 1.2), **b1_SAD),
    b1_fold=P_(hip=(-.18, 0, .40), lean=.92, curl=1.2, nod=.42, hands=A.sym(.50, .17, .08), feet=b1_FK, toe=(1.2, 1.2), **b1_SAD),
    b1_loom=P_(lean=.13, curl=.5, nod=.20, hands=A.two((.12, .20, .80), (.10, -.20, .80))),
    b1_smug=P_(lean=.17, curl=.2, nod=.02, tilt=.20, side=-.05, hands=A.two((.10, .22, .81), (.12, -.22, .81))),
    b1_worn=P_(hip=(-.07, .02, .83), lean=.46, curl=.9, side=.05, nod=.02, hands=A.sym(.16, .20, .76), **b1_HOPE),
    b1_stagger=P_(hip=(-.10, .03, .79), lean=.62, curl=1.0, nod=.14, side=.10, tilt=.12, hands=A.two((.22, .26, .56), (.14, -.30, .62)), **b1_SAD),
    b1_catch=P_(hip=(.10, 0, .86), lean=.80, nod=-.25, hands=A.two((.86, .28, .92), (.98, -.31, 1.06)), feet=A.two((-.10, .10, .10), (-.40, -.10, .22)), toe=(.5, 1.0), **b1_HOPE),
    b1_dive=P_(hip=(.42, 0, .46), lean=1.32, nod=-.35, hands=A.two((1.00, .26, .22), (1.34, -.28, .36)), feet=A.two((-.24, .10, .26), (-.30, -.10, .42)), toe=(1.2, 1.3), **b1_HOPE),
    b1_smash=A.Q(A.DOWN, hip=(.56, 0, .15), curl=-.3, nod=-.10, yaw=-.60, feet=A.two((-.20, .10, .14), (-.22, -.10, .22)), hands=A.two((1.06, .30, .04), b1_GRAB), **b1_SAD),
    b1_down=A.Q(A.DOWN, nod=-.35, yaw=-1.15, curl=-.2, hands=A.two((1.06, .30, .04), b1_GRAB), **b1_SAD),
    b1_pull=A.Q(A.DOWN, hip=(.71, 0, .17), lean=1.40, nod=-.72, yaw=-.45, curl=-.4, feet=A.two((-.10, .11, .03), (-.02, -.13, .03)), hands=A.two((1.12, .30, .04), b1_GRAB), **b1_HOPE),
    b1_spent=A.Q(A.DOWN, hip=(.62, 0, .13), nod=-.10, yaw=-1.20, curl=.2, hands=A.two((1.06, .32, .04), b1_GRAB), **b1_SAD))
def b1_into(cam, pos, at, lens, a, b):
    """a camera that leaves its first move between second a and b and comes to rest somewhere else: here it falls down together with him"""
    old, p1, g1 = cam["fn"], Vector(pos), Vector(at)
    def f(c, t):
        p, g, l, r = old(c, t); e = glide((t - a) / (b - a), .55, .35); return p.lerp(p1, e), g.lerp(g1, e), mix(l, lens, e), r
    return {**cam, "fn": f}
b1_NUM = (.20, 1.05, 3.02)
b1_SHOES = (.58, -.44, 0, -35)
# ---- b6
b6_TALL = dict(hip=(0, 0, .885), lean=-.05, curl=-.5, brow=-.10, hands=two((.02, .23, .81), (.05, -.23, .81)), feet=A.APART)
b6_FEET = dict(feet=two((-.50, .11, .02), (.22, -.10, 0)), toe=(.85, 0))
POSES_4_ = dict(
    b6_stand=P_(**b6_TALL, yaw=-.42, nod=.02),
    b6_press=P_(**{**b6_TALL, "lean": .02, "toe": (.42, 0)}, yaw=-.44, nod=.04),
    b6_low=P_(hip=(-.15, 0, .48), lean=1.15, curl=.3, yaw=-.72, nod=-.72, tilt=.5, brow=-.12, hands=two((.40, .19, .072), (-.30, -.26, .64)), **b6_FEET),
    b6_coil=P_(hip=(-.11, 0, .495), lean=1.22, curl=.1, yaw=-.74, nod=-.82, tilt=.52, brow=-.16, hands=two((.40, .19, .072), (-.27, -.26, .86)), **b6_FEET))
b6_SLOW = slowinto(AT["start"], bestdrop(), before=.6, k=.18)
b6_HOT = {**GO, "shine": dict(Y=1.5), "aura": dict(Y=.85)}
# the drop: the foot strikes, for one beat everything hangs in the air, and the second step (exactly on the next beat) lets him loose
b6_HANG = [(.07, round(B, 3), round((B / 2 - .07) / (B - .07), 4))]
b6_LAND = [0.] + [B * (1 + .5 * i) for i in range(6)]
def b6_blast(c, t):
    """low beside the foot when it strikes; it drifts while he hangs; the second step throws the camera out ahead of him, and he comes after it"""
    x, y, z, k = c["where"]("Y", t); o = Vector((x, y, 0)); h = ss(t / B); e = 0. if t < B else 1 - math.exp(-(t - B) * 5.5)
    off = Vector((1.62, -1.62, .20)).lerp(Vector((1.85, -1.75, .30)), h).lerp(Vector((2.55, -2.00, .30)), e); at = Vector((-.24, 0, .66)).lerp(Vector((-.20, 0, .80)), h).lerp(Vector((-.10, 0, .92)), e)
    return o + off, o + at, mix(23, 27, e), mix(.02, .10, h) * (1 - e) - .05 * e
# ---- b2
b2_BED = dict(hip=(0, 0, .604), feet=sym(.28, .11, 0))
b2_SOFA = dict(hip=(0, 0, .604), feet=A.SEAT)
b2_NO = dict(hip=(-.02, 0, .885), feet=A.APART)
b2_AT = (1.80, .72, 180)
b2_SIDE = TR((.0, -.035, -.225)) @ RZ(-PI / 2)
b2_PH = RZ(-2.36)
POSES_5_ = dict(
    # d20bed
    b2_hover=P_(**b2_BED, lean=.22, curl=.5, tw=-.35, yaw=-.10, nod=.16, brow=.5, wide=.7, hands=two((.24, .15, .72), (.42, -.52, .99))),
    b2_hover2=P_(**b2_BED, lean=.17, curl=.6, tw=-.30, yaw=.05, nod=.20, brow=.7, wide=.7, hands=two((.24, .15, .72), (.38, -.48, 1.04))),
    b2_press=P_(**b2_BED, lean=.30, curl=.5, tw=-.38, yaw=-.12, nod=.22, brow=.2, wide=.8, hands=two((.24, .15, .72), (.47, -.58, .87))),
    b2_bedlook=P_(**b2_BED, lean=.12, curl=.6, tw=-.35, yaw=-1.15, nod=.10, brow=.9, hands=two((.24, .15, .72), (.38, -.50, .94))),
    b2_take=P_(**b2_BED, lean=1.0, curl=.6, nod=.05, yaw=-.10, hands=two((.32, .17, .62), (.53, -.10, .26))),
    b2_lift=P_(**b2_BED, lean=.50, curl=.3, nod=.30, yaw=-.12, hands=two((.28, .16, .72), (.50, -.12, .74))),
    # d50offer
    b2_phoneup=P_(**b2_NO, lean=.04, curl=.5, yaw=.25, nod=.34, brow=.3, hands=two((.32, .14, 1.12), (.06, -.19, .79))),
    b2_friends=P_(**b2_NO, lean=.02, curl=.2, yaw=-1.15, nod=.02, brow=.8, hands=two((.30, .15, 1.08), (.06, -.19, .79))),
    b2_padlook=P_(**b2_NO, lean=.12, curl=.5, yaw=-.50, nod=.34, brow=.7, hands=two((.28, .16, 1.04), (.18, -.18, .86))),
    b2_noA=P_(**b2_NO, lean=-.07, curl=-.2, yaw=.12, nod=.02, tilt=.05, hands=two((.22, .18, .96), (.0, -.22, .79))),
    b2_noB=P_(**b2_NO, lean=-.09, curl=-.3, yaw=-.75, nod=.02, tilt=-.05, hands=two((.24, .17, 1.00), (-.02, -.22, .79))),
    b2_offer0=P_(lean=.14, curl=.5, nod=.10, hands=two((.06, .22, .82), (.30, -.14, .84)), feet=A.STEP),
    b2_offer1=P_(hip=(.05, 0, .84), lean=.34, curl=.6, nod=.02, hands=two((.02, .24, .84), (.52, -.10, .82)), feet=A.STEP),
    b2_offer2=P_(hip=(.02, 0, .86), lean=.24, curl=.5, nod=.14, hands=two((.02, .24, .84), (.44, -.10, .78)), feet=A.STEP),
    # the friends lean with their game
    b2_playl=P_(**b2_SOFA, lean=.18, curl=.6, side=.09, tilt=.10, nod=.06, hands=two((.36, .12, .86), (.34, -.02, .78))),
    b2_playr=P_(**b2_SOFA, lean=.10, curl=.4, side=-.09, tilt=-.10, nod=.0, hands=two((.34, .02, .78), (.36, -.12, .86))),
    # d50out
    b2_go=P_(lean=.05, curl=.0, nod=.02, hands=two((.05, .18, .80), (.06, -.22, .80))))
b2_play = lambda x, y, o=0, T=.5: [(-1 + o * T + T * i, ("b2_playl", "b2_playr")[(i + int(2 * o)) % 2], x, y, -90, .36) for i in range(6)]
b2_F = dict(F1=b2_play(-.95, 1.72), F2=b2_play(0, 1.76, .5), F3=b2_play(.95, 1.72, .25))
# ---- b3
b3_LEG = dict(feet=[(.46, .10, 0), (-.16, -.11, 0)], toe=(-.35, 0))
POSES_6_ = dict(
    b3_ease=P_(hip=(-.13, 0, .80), lean=.58, curl=.5, nod=.02, hands=sym(.36, .10, .52), **b3_LEG),
    b3_deep=P_(hip=(-.25, 0, .66), lean=1.02, curl=.6, nod=.02, hands=sym(.53, .08, .20), **b3_LEG),
    b3_there=P_(hip=(-.02, 0, .885), lean=.17, curl=.9, nod=.24, hands=two((.12, .20, .78), (.10, -.20, .78)), feet=A.APART),     # he has arrived and lets go
    b3_full=P_(lean=-.10, curl=-.75, nod=-.24, hands=sym(.0, .29, .84), feet=A.APART))
b3_V, b3_L = 4.1, 4.1 * .335
b3_CAM = {**CAM80, "off": (1.45, -3.65, -.10), "lag": .04}
b3_DAY = {**DAY80, "at": (-.30, 1.6, 2.70), "size": .80}
b3_DAWN = ("roadwind", "roadrain", -12., 28.)
def b3_run(n):
    """morning n: the same spot of the street, but the legs go on where the scene before stopped. One run, three mornings"""
    return [(round(k[0] - n * B, 4), k[1], k[2] - n * B * b3_V, *k[3:]) for k in run(0., -9.5, gait="run", v=b3_V)]
# ---- b7
POSES_7_ = dict(b7_fly=P_(lean=.03, curl=.10, nod=-.04, brow=-.12))   # a sprinter: the gait itself leans him .42 forward, the eyes stay on the road ahead. More lean here made him fold up
def b7_run(T, X): return [(k[0], "b7_fly", *k[2:]) for k in run(T, X)]
def b7_wet(t, x, size=.6, y=-1.2, **k): return {**dict(k="water", t=round(t, 3), at=(x, y, 0), size=size, n=80, gold=.45, sheet=.35), **k}
def b7_fire(**k): return dict(k="flame", who="Y", **k)
b7_HOT = {**GO, "shine": dict(Y=1.5), "aura": dict(Y=.85)}
b7_HIT = H("orbit", beat(71))
b7_SLOW = [(round(b7_HIT - .70, 3), round(b7_HIT, 3), round(1 - (b7_HIT - 2 * B) / .70, 3))]   # the fifth landing arrives exactly on the beat
b7_LAND = [B / 2 * i for i in range(4)] + [b7_HIT + B / 2 * i for i in range(3)]
def b7_over(c, t):
    """close behind his shoulder. The camera falls back a little while the lens gets longer: he stays the same size, the hill behind him grows"""
    e = ss(t / c["dur"]); L = mix(23, 37, e); d = 1.50 * L / 23; x, y, z, k = c["where"]("Y", t)
    p = Vector((x - d, y - mix(.40, .40, e), mix(1.50, 1.42, e))); return p, p + Vector((10, 0, mix(3.05, 2.85, e))), L, mix(.03, 0, e)   # looks up: he is cut at the waist and the hill gets the picture
# ---- r1a
POSES_8_ = dict(
    r1a_offer0=P_(lean=.14, curl=.5, nod=.06, yaw=-.55, hands=two((.06, .22, .82), (.30, -.14, .84)), feet=A.STEP),
    r1a_offer1=P_(hip=(.05, 0, .84), lean=.34, curl=.6, nod=-.02, yaw=-.60, hands=two((.02, .24, .84), (.52, -.10, .82)), feet=A.STEP),
    r1a_offer2=P_(hip=(.02, 0, .86), lean=.24, curl=.5, nod=.10, yaw=-.45, hands=two((.02, .24, .84), (.44, -.10, .78)), feet=A.STEP))
# ---- c1: he really has the controller in his hand and puts it down himself (improvement pass 2026-12-24)
c1_AT = (1.10, .50, 180)
c1_PAD = TR((.09, .02, .05)) @ Matrix.Rotation(-.95, 4, "X")        # the buttons look at us
c1_R = (-.06, -.24, .80)
POSES_8_.update(
    c1_have=P_(hip=(-.02, 0, .88), lean=.12, curl=.6, nod=.42, brow=.4, hands=two((.40, .06, 1.06), c1_R), feet=A.APART),
    c1_tempt=P_(hip=(.01, 0, .885), lean=.16, curl=.4, yaw=-.62, nod=.02, brow=.8, wide=1.2, hands=two((.34, .06, 1.10), c1_R), feet=A.APART),
    c1_decide=P_(hip=(-.02, 0, .88), lean=.08, curl=.5, yaw=.12, nod=.40, brow=-.05, hands=two((.36, .06, 1.02), c1_R), feet=A.APART),
    c1_down=P_(hip=(-.20, 0, .72), lean=.98, curl=.4, yaw=.14, nod=-.05, brow=-.10, hands=two((.54, .05, .56), (-.10, -.26, .72)), feet=A.STEP),
    c1_letgo=P_(hip=(-.08, 0, .84), lean=.46, curl=.3, yaw=.20, nod=-.05, brow=-.12, hands=two((.40, .10, .80), (-.08, -.25, .78)), feet=A.STEP))
# ---- r1e
r1e_V = 1.242 / (B / 2)
r1e_G = -9.0 + r1e_V * 2 * B
r1e_SL = [(.08, .52, .22)]
r1e_P = round(r1e_G + .05 * r1e_V, 3)
r1e_S = round(r1e_G + (.08 + (B - .08) * .22) * r1e_V, 3)
r1e_O = round(r1e_S + r1e_V * B, 3)
r1e_H = round(r1e_O + 1.242 * 6, 3)
r1e_PY = -1.42
def r1e_run(T, X, y=-1.2): return [(k[0], "b7_fly", *k[2:]) for k in run(T, X, y=y)]
# ---- r1f
def r1f_with(move, why, frm, to, lens, hand=.35):
    """runs along with him at full speed from the first picture on (track() starts from rest, that was the jolt). frm, to: (camera, target) counted from the road under him; it drifts from one to the other"""
    def f(c, t):
        e = ss(t / c["dur"]); x, y, z, k = c["where"]("Y", t); o = Vector((x, y, z))
        return o + Vector(frm[0]).lerp(Vector(to[0]), e), o + Vector(frm[1]).lerp(Vector(to[1]), e), lens, 0.
    return dict(move=move, why=why, fn=f, hand=hand)
r1f_S = 1.242
r1f_X3 = -7.5
r1f_X2 = r1f_X3 - 2 * r1f_S
r1f_X1 = r1f_X3 - 8 * r1f_S + 2 * r1f_S
r1f_UP = dict(Y=.05)
# ---- r1g
r1g_X, r1g_Y = .45, .62
POSES_9_ = dict(r1g_day1=P_(lean=.04, curl=-.35, nod=-.03, yaw=-.45, brow=-.08),   # b8_proud with the face half to us
    r1g_rise=P_(hip=(.60, 0, .15), lean=.98, curl=-.6, nod=-.86, yaw=.62, tw=.12, wide=1.45, brow=.9, hands=two((1.12, .30, .05), (1.10, -.28, .04)), **b8_FT),   # b8_rise and b8_after, the head less turned away from us
    r1g_after=P_(hip=(.60, 0, .15), lean=.92, curl=-.7, nod=-.88, yaw=.30, tw=.05, wide=1.45, brow=.9, hands=two((1.42, .24, .46), (1.10, -.28, .04)), **b8_FT))
POSES_9_["c2_reach"] = P_(hip=(.60, 0, .16), lean=.80, curl=-.8, nod=-.72, yaw=.42, tw=.05, wide=1.5, brow=1.1, hands=two((1.18, .34, .92), (1.06, -.28, .04)), **b8_FT)   # he props himself up and stretches a hand out to the one he will become
POSES_9_["c2_back"] = P_(lean=.08, curl=-.20, nod=.05, yaw=-.45, brow=.75, wide=1.15)   # he sees himself lying there, and his face goes soft
def r1g_run(T, X, y): return [(k[0], "r1g_day1", *k[2:]) for k in run(T, X, y=y)]
# ---- r2a
r2a_X, r2a_Y = round(1.85 + 12 * 1.242, 3), .20   # the hit is the twelfth step after the start of day1: the same run goes on over the cut, and it ends where land begins
SHOTS = [
    sh(AT, "open", "room", travel([(0, (.32, -3.95, .80), (.12, .3, 1.40), 34), (.27, (.26, -3.52, .70), (.12, .3, 1.33), 34), (1, (.22, -3.36, .80), (.10, .3, 1.36), 34)], "we fall towards him as fast as he falls, then stay with the damage"),
          dict(Y=[(-.55, "b1_totter", *RUG), (-.24, "b1_buckle", *RUG, .44), (.17, "b1_land", *RUG, .30), (.52, "b1_sink", *RUG, .36), (.95, "b1_plead", *RUG, .40), (round(beat(3), 3) - .03, "b1_flinch", *RUG, .13), (round(beat(3), 3) + .20, "b1_kneel", *RUG, .32)],
               S=[(-1, "stare", -1.02, 1.75, -65), (.55, "b1_loom", -1.02, 1.75, -65, 1.3)]),
          count=dict(at=b1_NUM, size=1., burst=-.06, zero=round(beat(3), 3)), hold={"wpair": [(0, b1_SHOES)]}, hit=[round(beat(1), 3), round(beat(3), 3)], hitk=1., smile=dict(S=0.), eyes=dict(S=[(0, "Y")]), shine=dict(Y=[(0, 1.3), (1.35, .9), (1.6, .45)]), focus="Y",
          fx=[dict(k="goldfly", t=-.10, at=(.2, .9, 2.9), dur=.95, n=44, size=.34), dict(k="ring", t=round(beat(1), 3), at=(.05, -.08, .01), size=.6, flat=1, dur=.35, col="#ffcf7a"), dict(k="motes", n=50), dict(k="sparks", t=round(beat(3), 3), at=(.2, .9, 3.0), n=34, size=1.6, col="#ff5a3c")], blur=.5, shadowres=.7),
    sh(AT, "smile", "room", push((.02, -1.75, 1.12), (-.90, 1.65, 1.86), 40, "past his bowed head we see the thing that enjoys it", to=((.13, -1.47, 1.14), (-.88, 1.65, 1.90), 42)), dict(S=[(-1, "b1_loom", -1.02, 1.75, -72), (.12, "b1_smug", -1.02, 1.75, -72, .85)], Y=[(-1, "b1_kneel", *RUG)]),
          smile=dict(S=[(0, 0), (.22, 0), (.88, 1)]), count=dict(at=(1.05, 1.05, 3.0), size=.80, zero=-9, dim=1.7), hold={"wpair": [(0, b1_SHOES)]}, eyes=dict(S=[(0, (0, -.4, .9)), (.16, "camera")]), focus="S", fstop=1.8, fx=[dict(k="motes", n=40), dict(k="halo", at=("S", "head"), r=1.3, dz=0, dur=.1, col="#6a35ff", a=.35, t=-1)]),
    sh(AT, "zero", "room", push((.95, -2.5, .42), (0, .25, 1.30), 28, "from the floor the red zero stands over him like a verdict", by=.12), dict(Y=[(-1, "b1_kneel", *RUG), (.10, "b1_fold", *RUG, .42)], S=[(-1, "b1_loom", -1.02, 1.75, -65)]),
          smile=dict(S=1.), eyes=dict(S=[(0, "Y")]), count=dict(at=NUM, size=.80, zero=-9), hit=[round(B, 3)], hitk=.35, shine=dict(Y=.5), focus=[(0, "Y"), (.55, "Y"), (.90, .42)],
          hold={"wpair": [(0, (.60, -.74, 0, -35))], "piece": [(-1, (-.60, .30, 3.9, 190)), (0, (-.20, -.50, 1.95, 25), .50), (.50, (.77, -1.83, .63, 19), .50)]}, fx=[dict(k="motes", n=40)], blur=.5, shadowres=.7),
    sh(AT, "d1run", "hill", b1_into(track("Y", "we go along with him, every step gets heavier, and we go down with him", off=(1.5, -3.9, .05), h=1.22, lens=34, lead=.2), (1.52, -1.62, HILL(1.52, 0) + .36), (.08, -.05, HILL(.08, 0) + .36), 28, .99, 1.55),
          Y((-.6, "b1_worn", -3.97, 0, 0), (-.5, "b1_stagger", *FALL, 1.51), (1.02, "b1_catch", *FALL, .15), (1.15, "b1_dive", *FALL, .24), (1.34, "b1_smash", *FALL, .16), (1.53, "b1_down", *FALL, .28)),
          gait=dict(Y="run"), wear=NEW, hit=[H("d1run", beat(11))], hitk=.8, fingers=dict(Y=("R", [(0, .62), (1.04, .62), (1.20, 0), (1.41, 0), (1.80, 1)])), day=dict(n=1, at=(-1.15, 1.6, 2.92), size=.62, follow="Y", t=.0, out=1.27),
          fx=[dict(k="sweat", who="Y", t=.1, dur=1.2), dict(k="breath", who="Y", t=0, dur=1.6, every=.5), dict(k="splash", t=H("d1run", beat(11)), at=up(.10, .32), size=.6)], blur=.5),
    sh(AT, "d1far", "hill", push(*LAMPCAM, "he is on the ground, and the hill has only begun", to=((-5.0, -8.8, 1.5), (.6, 1.8, 3.65), 24), t=(.05, 1.12), ease=(.35, .35)), Y((-1.2, "b1_down", *FALL), (.10, "b1_pull", *FALL, .50), (1.20, "b1_spent", *FALL, .30)), wear=NEW, fingers=dict(Y=("R", 1.)), fx=[dict(k="breath", who="Y", t=.2, dur=2)]),
    sh(AT, "d20bed", "room", push((.38, -2.45, 1.12), (1.14, .95, .98), 31, "the bed is warm, and his hand has to choose", by=.12),
       Y((-1, "b2_hover2", *b2_AT), (-.10, "b2_hover", *b2_AT, .22), (.14, "b2_hover2", *b2_AT, .20), (round(B - .14, 3), "b2_press", *b2_AT, .15), (round(B + .07, 3), "b2_bedlook", *b2_AT, .20), (round(2 * B - .24, 3), "b2_take", *b2_AT, .28), (round(2 * B + .10, 3), "b2_lift", *b2_AT, .36)),
       look="roomrain", cal=19, ring=[(0, round(B, 3))], shine=dict(Y=.6), hold={"pair": [(0, (1.24, .82, 0, 180)), (round(2 * B + .05, 3), ("Y", "hangR", GRIP), .10)]}, day=dict(n=20, at=(1.30, 2.25, 2.42), size=.55, t=0., turn=-10),
       fx=[dict(k="storm", n=170, at=(.35, 4.6, 0), box=(2.2, 1.2, 5), slant=.12)]),
    sh(AT, "d20foot", "road", travel([(-.5, (-9.65, -2.75, .26), (-10.35, -1.2, .30), 34), (0, (-8.55, -2.75, .26), (-9.25, -1.2, .30), 34), (.5, (-7.45, -2.75, .26), (-8.15, -1.2, .30), 34), (1.02, (-7.25, -3.15, .34), (-6.95, -1.2, .74), 30)], "the shoes from the bedroom are already running, and we go with them into the puddle"),
       Y(*run(round(B, 3), -8.1, gait="run", v=2.7)), gait=dict(Y="run"), wear=NEW, shine=dict(Y=.7), hit=[round(B, 3)], hitk=.5, blur=.6,
       fx=[rain(n=200), dict(k="spray", t=round(B, 3), at=(-8.0, -1.2, 0), size=.78, n=90, lean=(.15, -.7), col="#bcd6ff", sheet="#b4ccec"), dict(k="ring", t=round(B, 3), at=(-8.0, -1.2, 0), size=.7, flat=1, dur=.5, col="#bcd8ff")]),
    sh(AT, "d50offer", "den", push((.42, -3.15, 1.30), (.38, .45, 1.10), 29, "we go down with his hand until the controller lies on the table", to=((.55, -2.40, 1.08), (.56, .45, .92), 31), t=(.35, 1.05)),
       dict(Y=[(-1, "c1_have", *c1_AT), (.12, "c1_tempt", *c1_AT, .24), (round(B, 3), "c1_decide", *c1_AT, .16), (round(2 * B - .30, 3), "c1_down", *c1_AT, .27), (round(2 * B + .10, 3), "c1_letgo", *c1_AT, .16), (round(2 * B + .22, 3), "b2_go", 1.36, .12, 50, .30)],
            S=[(-1, "r1a_offer1", -.42, .06, -16), (.10, "r1a_offer2", -.42, .06, -16, .30), (round(2 * B + .02, 3), "b5_uneasy", -.58, .06, -24, .28)], **b2_F), scale=dict(S=[(0, .84)]),
       smile=dict(S=[(0, .9), (round(2 * B - .10, 3), .9), (round(2 * B + .12, 3), 0)]), size={"pad": 1.8}, eyes=dict(F2=[(0, "Y")], F3=[(.55, "Y")]), hit=[round(2 * B, 3)], hitk=.18,
       hold={"pad": [(0, ("Y", "hangL", c1_PAD)), (round(2 * B - .03, 3), (.52, .45, .525, -65), .05)], "pad1": [(0, ("F1", "both"))], "pad2": [(0, ("F2", "both"))], "pad3": [(0, ("F3", "both"))], "pair": [(0, ("Y", "hangR", b2_SIDE))]}, day=dict(n=50, at=(.62, 2.35, 2.80), size=.62, t=0.)),
    sh(AT, "d50out", "den", hold((-.25, -2.7, 1.45), (1.52, 1.2, 1.12), 34, "we stay in the warm room and see him choose the cold"),
       dict(Y=[(-.40, "b2_go", 1.43, -.08, 55), (-.30, "b2_go", 2.28, 2.35, 78, 1.50)], **b2_F),
       size={"pad": 1.8}, hold={"pad": [(0, (.52, .45, .525, -65))], "pad1": [(0, ("F1", "both"))], "pad2": [(0, ("F2", "both"))], "pad3": [(0, ("F3", "both"))], "pair": [(0, ("Y", "hangR", b2_SIDE))]},
       eyes=dict(Y=[(0, "F3"), (.32, (2.2, 7., 1.7))], F2=[(0, "Y")], F3=[(.35, "Y")]), fx=[dict(k="breath", who="Y", t=.60, dur=1.)]),
    sh(AT, "d80rain", "road", track("Y", "the same picture on another morning: only the weather changes", **b3_CAM), Y(*b3_run(0)), look="roadrain", gait=dict(Y="run"), wear=WORN, day=ownfx.Day({**b3_DAY, "n": 60}),
       fx=[rain(n=230), dict(k="splash", t=.335, at=(-9.5 + b3_L, -1.2, 0), size=.70, n=40, crown="#4a5f98", col="#cfdcf6")]),
    sh(AT, "d80fog", "road", track("Y", "the same picture on another morning: only the weather changes", **b3_CAM), Y(*b3_run(1)), look="roadfog", gait=dict(Y="run"), wear=WORN, day=ownfx.Day({**b3_DAY, "n": 70}), blur=.4, fx=[dict(k="breath", who="Y", t=-.2, every=.5)]),
    sh(AT, "d80wind", "road", track("Y", "the same picture on another morning: only the weather changes", **b3_CAM), Y(*b3_run(2)), look=b3_DAWN, soft=.3, shine=dict(Y=.05), wind=(-1.6, .2), gait=dict(Y="run"), wear=WORN, day=b3_DAY, blur=.4,
       fx=[dict(k="leaves", n=150, at=(-7.5, -.2, 0), box=(5, 1.5, 3.4))]),
    sh(AT, "d80rest", "road", push((1.1, -4.1, .62), (.02, -1.2, .80), 38, "he also stops: rest belongs to it", by=.06), Y((-1, "b3_ease", -.1, -1.1, 0), (-.06, "b3_deep", -.1, -1.1, 0, .52)), look=b3_DAWN, soft=.3, shine=dict(Y=.05), wear=WORN,
       day=dict(n=80, at=(-.62, .5, 2.45), size=.72, still=1), fx=[dict(k="leaves", n=60, at=(.5, -.7, 0), box=(4, 1.3, 3.2)), dict(k="breath", who="Y", t=.0, size=.5)]),
    sh(AT, "d100", "summit", crane((.60, -6.2, .75), (0, -.4, 1.45), ((-.55, -4.0, 1.95), (.30, 1.0, 1.75)), 28, "we come over the edge with him, and the whole city opens"), Y((-.5, "stand", 0, -3.0, 90), (-.45, "stand", 0, 0, 90, 1.5), (1.10, "b3_there", 0, 0, 90, .32), (1.48, "b3_full", 0, 0, 90, .75)),
       look=("hilldark", "sunrise", -1.2, 1.5), gait=dict(Y="run"), wear=WORN, shine=dict(Y=[(0, .1), (1.0, .3), (2.0, .9)]), day=dict(n=[(0, 99), (round(2 * B, 3), 100)], at=(-.10, 3.2, 4.05), size=1.35), fx=[dict(k="breath", who="Y", t=1.15, every=.9), dict(k="motes", n=60)]),
    sh(AT, "asleep", "room", push((.05, -1.0, 1.30), (1.76, 1.45, .68), 28, "the clock shouts and only the light moves", by=.15),
       Y((-3, "b4_sleep", 2.28, 1.25, -90), (.10, "b4_sleepup", 2.28, 1.25, -90, .40), (round(2 * B - .22, 3), "b4_sleep", 2.28, 1.25, -90, .20), (round(2 * B + .06, 3), "b4_sleepoff", 2.28, 1.25, -90, .40)),
       z=dict(Y=.44), look="roommorn", quilt=1, noblob=1, ring=[(0, 1.52)], patch=[(0, 0), (1.5, 1)], hold={"wpair": [(0, (1.10, .55, 0, 200))]},
       fx=[dict(k="ring", t=round(B * i, 3), at=(1.28, 1.34, .70), size=.26, dur=.42, col="#ffe2a0") for i in range(3)]),
    sh(AT, "phone0", "room", push((1.46, -.66, 1.32), (1.42, .70, 1.12), 44, "close beside his cheek we read it with him", to=((1.38, -.36, 1.22), (1.36, .70, 1.05), 44)),
       Y((-1, "b4_phone", 1.80, .72, 180), (round(B, 3), "b4_phonehit", 1.80, .72, 180, .14), (round(B + .20, 3), "b4_phonesink", 1.80, .72, 180, .32)),
       look="roomcold", phone=[(0, "100"), (round(B, 3), "0")], size={"sphone": 1.25}, hold={"sphone": [(0, ("Y", "both", PHONE))]}, fstop=3.2, focus=(1.33, .70, 1.05), hit=[round(B, 3)], hitk=.3),
    sh(AT, "cold", "room", pull((.25, -3.6, 1.00), (0, .3, 1.42), 34, "the colder it gets, the smaller he is", by=.24),
       dict(Y=[(-1, "b4_kneel", *RUG), (H("cold", beat(41)) - .16, "b4_sag", *RUG, .24), (H("cold", beat(42)) - .20, "b4_fold", *RUG, .28), (H("cold", beat(43)) - .20, "b4_small", *RUG, .28)],
            S=[(-1, "stare", -1.02, 1.55, -65), (H("cold", beat(42)) - .10, "b4_loom", -.98, 1.04, -58, .75)]),   # it steps towards him, so the next picture finds it at his ear
       look=("night", "roomcold", 0, .8), grey=dict(Y=[(0, 0), (1.2, .55)]),
       scale=dict(S=[(0, 1), (.42, 1), (.54, 1.13), (.92, 1.13), (1.04, 1.27), (1.42, 1.27), (1.54, 1.40), (2., 1.44)]), eyes=dict(S=[(0, (0, 0, .9))]), vio=dict(S=[(0, 1), (1.9, 2.)]),
       smile=dict(S=1.), count=dict(at=NUM, size=.80, zero=-9, dim=.7), hold={"wpair": [(0, SHOES)]}, hit=[H("cold", beat(n)) for n in (41, 42, 43)], hitk=.35, fx=[dict(k="motes", n=40, col="#c8d4ff")], shadowres=.7),
    sh(AT, "whisper", "room", push((-.42, -2.60, .84), (-.17, .1, 1.00), 32, "it comes close to his ear, so do we", to=((-.32, -2.45, .82), (.03, .1, .92), 32)),
       dict(Y=[(-1, "b4_fold", *RUG), (.02, "b4_sag", *RUG, .40), (.50, "b4_toshoe", *RUG, .46)], S=[(-1, "b4_bend0", *b4_SW), (-.04, "b4_ear", *b4_SW, .36), (.56, "b4_ear2", *b4_SW, .44)]),
       look="roomcold", grey=dict(Y=.55), smile=dict(S=.9), vio=dict(S=1.4), hold={"wpair": [(0, b4_SHOES)]}, focus="Y", fstop=4.,
       fx=[dict(k="motes", n=30, col="#c8d4ff"), dict(k="breath", who="S", t=.24, every=.42, size=.5)]),
    sh(AT, "tobin", "room", push((-2.75, -1.90, .56), (-1.22, .28, .98), 28, "the bin waits in front, and he comes to it by himself", by=.04),
       Y((-.40, "b4_slump", .15, .14, 180), (-.30, "b4_slump", -1.30, .28, 180, 1.20)), gait=dict(Y="heavy"), later="he has picked up the shoes and got to his feet",
       look="roomcold", grey=dict(Y=.5), hold={"wpair": [(0, ("Y", "hangR", GRIP))]}, focus="Y", fstop=4., fx=[dict(k="motes", n=26, col="#c8d4ff")]),
    sh(AT, "bin", "room", hold((-1.25, -3.0, 1.02), (-1.52, .28, 1.02), 40, "nothing moves: he has to decide this alone"), Y((-1.0, "b4_slump", -1.30, .28, 180), (-.06, "b5_over", -1.30, .28, 180, .62), (.62, "b5_sag", -1.30, .28, 180, .36)),
       look="roomcold", grey=dict(Y=.45), fingers=dict(Y=("R", [(.50, .95), (.90, .35)])), hold={"wpair": [(0, ("Y", "hangR", GRIP))]}, fx=[dict(k="motes", n=26, col="#c8d4ff")]),
    sh(AT, "piece", "room", push((-.98, -2.05, .62), (-1.14, -.40, .36), 40, "one piece is left, and the hill is in it", by=.22, ease=(.1, .5)), Y((-1, "b5_sag", -1.30, .28, 180)),
       look="roomcold", grey=dict(Y=.45), hold={"wpair": [(0, ("Y", "hangR", GRIP))], "piecelow": [(0, (-1.12, -.42, 0, 14)), (.02, (-1.12, -.42, 0, 4), .40)]}, focus=(-1.12, -.42, .22), fstop=2.8, fx=[dict(k="fallen", thing="piecelow"), dict(k="halo", t=-.1, at=(-1.12, -.50, .24), dz=0, r=.80, dur=.2, col="#ffb52a", a=.5), dict(k="motes", n=60)]),
    sh(AT, "grip", "room", push((-2.30, -.80, 1.42), (-1.84, .28, 1.03), 46, "the hand answers before he does", by=.12), Y((-1, "b5_loose", -1.30, .28, 235), (.12, "b5_tight", -1.30, .28, 235, .28)),
       look=("roomcold", "roomgold", .1, .9), grey=dict(Y=[(.1, .45), (.45, 0)]), shine=dict(Y=[(.1, .1), (.45, .9)]), fingers=dict(Y=("R", [(.06, .30), (.36, 1)])), hold={"wpair": [(0, ("Y", "hangR", b5_HOOK)), (.14, ("Y", "hangR", b5_HELD), .20)]}, focus=(-1.84, .20, 1.08), fstop=3.2),
    sh(AT, "breath", "room", crane((-1.70, -2.58, .98), (-1.34, .28, 1.16), ((-1.50, -1.34, 1.54), (-1.32, .28, 1.56)), 46, "the camera rises together with his head: he gets up again inside"), Y((-1, "b5_low", -1.30, .28, -105), (0, "b5_sink", -1.30, .28, -105, .24), (.22, "b5_fill", -1.30, .28, -105, .52), (.72, "b5_calm", -1.30, .28, -105, .3)), wind=(.3, 1.7),
       look=("roomcold", "roomgold", -.4, .4), grey=dict(Y=0.), gold=[(.1, 0), (.8, 1)], eyelight=dict(Y=[(.40, 0), (.62, 1)]), shine=dict(Y=[(0, .5), (.7, .65)]), hold={"wpair": [(0, ("Y", "hangR", GRIP))]}, focus="Y", fx=[dict(k="halo", t=.36, at=("Y", "head"), dz=0, r=1.25, dur=.62, col="#ffb52a", a=.36), dict(k="embers", n=60, col="#ffc84a"), dict(k="motes", n=90)]),
    sh(AT, "laces", "room", crane((.98, -1.20, .66), (1.14, .62, .66), ((.98, -1.06, .28), (1.12, .62, .62)), 27, "down to the laces first, then we see who is afraid of them", t=(0., .8)), dict(Y=[(-1, "b5_tie", 1.80, .72, 180), (.06, "b5_dip", 1.80, .72, 180, .2), (.27, "b5_pull", 1.80, .72, 180, .24), (.60, "b5_up", 1.80, .72, 180, .3)], S=[(-1, "stare", .80, 1.98, -61), (.58, "b5_uneasy", .64, 2.24, -61, .32)]),
       look="roomgold", gold=1., wear=WORN, eyelight=LIT, shine=dict(Y=.6), smile=dict(S=[(0, .8), (.46, .8), (.62, 0)]), eyes=dict(S=[(0, "Y")]), focus=[(0, 1.75), (.54, 1.75), (.76, 3.2)], fstop=1.8, hit=[round(B, 3)], hitk=.60, later="he has gone from the bin to the bed and put the shoes on", fx=[dict(k="lace", who="Y", foot="L", size=1.5, keys=[(.18, 0), (round(B, 3), 1)]), dict(k="halo", t=-1, at=(2.20, 2.15, 1.40), dz=0, r=1.30, dur=.1, col="#ffb52a", a=.62), dict(k="motes", n=70)]),
    sh(AT, "drop1", "road", push((.22, -2.22, .17), (-.76, -1.24, .21), 52, "everything becomes as small and quiet as one drop", by=.08), Y((-2, "b6_stand", -.85, -1.2, 0), (.62, "b6_press", -.85, -1.2, 0, .3)),
       wear=WORN, eyelight=LIT, shine=dict(Y=.6), focus=[(0, (-.40, -1.62, .1)), (.55, (-.40, -1.62, .1)), (.90, (-.70, -1.24, .1))], fstop=3.2, fx=[dict(k="bead", at=(-.40, -1.62, 0), size=.46, high=.58, land=round(B, 3), fall=.5), rain(n=90, slow=[(0, 9, .25)])]),
    sh(AT, "start", "road", push((2.2, -2.85, .74), (-.78, -1.15, .90), 38, "eye to eye with somebody who has decided: we end at his burning eyes", to=((1.02, -2.02, .60), (-.42, -1.16, .74), 42)), wind=(-1.3, 0), act=dict(Y=[(-1.5, "b6_press", -.85, -1.2, 0), (-.04, "b6_low", -.85, -1.2, 0, .42), (.38, "b6_coil", -.85, -1.2, 0, .24)], S=[(-1, "scared", -2.35, -.92, 0), (.22, "scared", -2.60, -.86, 0, .32)]),
       wear=WORN, eyelight=LIT, shine=dict(Y=[(0, .6), (1, 2.)]), aura=dict(Y=[(.40, 0), (.98, .8)]), smile=dict(S=0.), slow=b6_SLOW, focus="Y", fx=[rain(n=200, slow=b6_SLOW), dict(k="embers", n=90, at=(-.75, -1.2, 0), box=(1.0, .7, 1.7), col="#ffc84a"), dict(k="halo", t=.38, at=("Y", "head"), dz=-.10, r=1.15, dur=.60, col="#ffb52a", a=.42)], shadowres=.7),
    sh(AT, "drop", "road", dict(move="travel", why="the blow throws the camera back and he comes after it", fn=b6_blast, hand=.3), dict(Y=b7_run(.0, .05), S=[(-1, "scared", -2.60, -.86, 0), (.03, "recoil", -2.90, -.86, 0, .16), (.62, "slump", -2.90, -.86, 0, .5)]), smile=dict(S=0.), **b6_HOT, slow=b6_HANG, hit=[0.0, round(B, 3)], hitk=1.4, blur=.7,
       fx=[b7_wet(-.03, .12, 1.9, n=230, dur=.85, gold=.7, slow=b6_HANG), b7_wet(-.03, .12, 1.05, n=120, dur=.7, gold=.35, seed=5, slow=b6_HANG), dict(k="shock", t=-.03, at=(.1, -1.2, 0), size=1.5, dur=1.0), dict(k="shock", t=round(B, 3), at=(1.29, -1.2, 0), size=1.5, dur=.9), dict(k="embers", n=120, at=(.6, -1.2, 0), box=(3.0, 1.6, 2.6), col="#ffc23a"), dict(k="sparks", t=round(B, 3), at=(1.29, -1.2, .05), n=60, size=1.9, col="#ffc23a"),
           rain(slow=b6_HANG), b7_fire(a=.62, slow=b6_HANG, n=90), *[b7_wet(q, .07 + 1.242 * i, 1.45 if i == 1 else .75, n=150 if i == 1 else 80, seed=i) for i, q in enumerate(b6_LAND) if i]], shadowres=.7),
    sh(AT, "ground", "road", track("Y", "down at the road every step is an earthquake", off=(.95, -1.20, -.82), h=1.02, lens=22, lag=.08), Y(*b7_run(0., -9.0)), **b6_HOT, blur=.6, hit=[0., round(B, 3)], hitk=.45, later="the same run, another stretch of the street",
       fx=[rain(), b7_fire(a=.55), *[b7_wet(B / 2 * i, -9.0 + 1.242 * i, 1.0 if i % 2 == 0 else .75, dur=.55, n=130, seed=i, lean=(.25, -.25)) for i in range(4)], *[dict(k="shock", t=round(B * i, 3), at=(-9.0 + 2.484 * i, -1.2, 0), size=.6, dur=.45) for i in range(2)]]),
    sh(AT, "puddle", "road", push((r1e_P + 1.05, r1e_PY - 1.75, .17), (r1e_P + .10, r1e_PY - .02, .25), 58, "the picture of Day 20 again, with another man in the shoes", by=.08), Y(*r1e_run(.05, r1e_P, r1e_PY)), **b7_HOT, slow=r1e_SL, hit=[.05], hitk=.6, blur=.4,
       fx=[rain(n=160, slow=r1e_SL), b7_fire(a=.4), b7_wet(.05, r1e_P + .07, 1.0, y=r1e_PY - .05, n=420, fine=.55, sheet=1., dur=.62, slow=r1e_SL, lean=(.1, -.15)), dict(k="shock", t=.05, at=(r1e_P + .05, r1e_PY - .05, 0), size=.55, dur=.6)]),
    sh(AT, "side", "road", track("Y", "close enough to feel how easily he flies", off=(.10, -3.25, -.42), h=1.06, lens=45, lead=.15, lag=.06), Y(*r1e_run(0., r1e_S)), **b7_HOT, blur=.5,
       fx=[rain(n=180), b7_fire(a=.6, n=90), b7_wet(0, r1e_S, .8), b7_wet(B / 2, r1e_S + 1.242, .8, seed=3)]),
    sh(AT, "orbit", "road", orbit("Y", "we go around him because nothing can stop him now", 70, -58, r=2.75, h=1.05, z=(-.60, -.10), lens=25, ease=(.25, .3)), dict(Y=r1e_run(0., r1e_O), S=[(-1, "recoil", r1e_O - 2.4, -1.78, 0), (.22, "slump", r1e_O - 2.4, -1.78, 0, .5)]), smile=dict(S=0.), eyes=dict(S=[(0, "Y")]), facelight=dict(Y=1.), **b7_HOT, slow=b7_SLOW, hit=[b7_HIT], hitk=.6, blur=.4,
       fx=[rain(n=200, slow=b7_SLOW), rain(n=620, at=(r1e_O + 5.5, -1.2, 0), box=(7., 1.25, 3.4), seed=8, slow=b7_SLOW), b7_fire(a=.6, n=90, slow=b7_SLOW), *[b7_wet(t, r1e_O + 1.242 * i, 1.3 if i == 4 else .7, n=260 if i == 4 else 150, seed=i, slow=b7_SLOW, near=2.1) for i, t in enumerate(b7_LAND)], dict(k="shock", t=b7_HIT, at=(r1e_O + 1.242 * 4, -1.2, 0), size=1.2, dur=.6)], shadowres=.7),
    sh(AT, "shoulder", "road", dict(move="dollyzoom", why="over his shoulder the old enemy appears and grows: the hill", fn=b7_over, hand=.3), Y(*r1e_run(0., r1e_H)), **{**b7_HOT, "aura": dict(Y=.30)}, blur=.3, look=("night", "hilldark", 0., 4.0),   # starts in the light of the run before it; the sky clears toward the night of the hill, so the hill stands out
       fx=[rain(n=170), *[b7_wet(B / 2 * i, r1e_H + 1.242 * i, .7, seed=i) for i in range(8)]]),
    sh(AT, "climb", "hill", r1f_with("track", "low on the wet road in front of him: the hill that broke him drops away behind", ((1.62, -1.62, .95), (.12, 0, 1.05)), ((1.42, -1.66, .95), (.02, 0, 1.05)), 24), Y(*b8_run(0., r1f_X1, y=0, nm="b8_drive")), **b8_HOT, z=r1f_UP, blur=.4,
       fx=[b8_fire(a=.5), b8_wet(.02, r1f_X1, .42), b8_wet(B / 2, r1f_X1 + r1f_S, .46, seed=3)]),
    sh(AT, "stride", "hill", r1f_with("track", "one planted foot carries him up the steep wet road", ((.36, -1.34, .44), (-.06, 0, .29)), ((.36, -1.34, .44), (-.06, 0, .29)), 39), Y(*b8_run(round(B, 3), r1f_X2, y=0, nm="b8_drive")), **b8_HOT, z=r1f_UP, blur=.6, hit=[round(B, 3)], hitk=.5,
       fx=[b8_fire(a=.45), b8_wet(B, r1f_X2 + .08, .62, n=260, fine=.6, near=.8, lean=(-.35, .10)), dict(k="sparks", t=round(B, 3), at=up(r1f_X2 + .05, 0, .04), n=16, size=.7)]),
    sh(AT, "climb2", "hill", r1f_with("crane", "we rise behind his back until the lamp stands before him", ((-1.50, .40, 1.42), (1.20, .20, 2.06)), ((-1.62, .44, 1.60), (1.20, .14, 2.16)), 28), Y(*b8_run(0., r1f_X3, y=0, nm="b8_drive")), **{**b8_HOT, "aura": dict(Y=.35)}, z=r1f_UP, blur=.3, fx=[b8_wet(B / 2 * i, r1f_X3 + r1f_S * i, .50, n=34, seed=i) for i in range(4)]),   # no trail from straight behind: it stood like two poles under his soles
    sh(AT, "lamp", "hill", hold(*LAMPCAM, "exactly the picture of Day 1: we have been here"), dict(P=[(-3, "b8_down", *FALL), (.42, "b8_hear", *FALL, .5)], Y=b8_run(round(2 * B, 3), r1g_X, y=r1g_Y, nm="b8_drive")), **b8_GHOST, ghost=dict(P=[(0, 0), (.35, .52)]),
       fx=[dict(b8_HALO, t=0, dur=.4), dict(k="breath", who="P", t=.25), b8_fire(a=.55, t=.35)]),
    sh(AT, "past", "hill", push((2.95, -1.30, 1.98), (.22, .26, .92), 26.5, "for one breath both of them are here: one reaches up, the other looks back, and his light goes over to him", to=((2.72, -1.22, 1.80), (.36, .30, .92), 27)),
       dict(P=[(-1, "b8_hear", *FALL), (-.05, "r1g_rise", *FALL, .10), (.05, "c2_reach", *FALL, .13)], Y=b8_run(.0, r1g_X, y=r1g_Y, nm="c2_back")), **{**b8_GHOST, "aura": dict(Y=.6, P=[(.45, 0), (1.05, .8)])}, eyes=dict(Y=[(0, (-.05, -.10, .55))]), ghost=dict(P=[(0, .92), (.95, .92), (1.44, .05)]), slow=[(0, 1.40, .115)], fstop=5.6, blur=.4,
       fx=[dict(b8_HALO, t=-1, dur=.1, col="#ffc45a", a=.34), b7_fire(a=.42, slow=[(0, 1.40, .115)]), dict(k="flow", t=.70, who="P", to="Y", dur=.86, n=240), dict(k="motes", n=60), dict(k="embers", n=60, at=(.2, .2, 0), box=(1.6, 1.0, 2.2), col="#ffc84a")], shadowres=.7),
    sh(AT, "day1", "hill", track("Y", "the number is small again, he is not", off=(1.6, -4.5, -.25), h=1.55, lens=32, lead=.1, lag=.06), Y(*r1g_run(0., 1.85, .35)), **{**b8_SUN, "aura": dict(Y=[(0, .5), (.35, 0)])}, look=("night", "hillgold", .05, 2.5),   # "night" is the light of lamp and past, so the sun really comes up in this scene
       day=dict(n=1, at=(-.55, 1.35, 3.0), size=1.5, follow="Y", t=round(B, 3)), fx=[b8_fire(a=.18), dict(k="motes", n=50)]),
    sh(AT, "ridge", "hill", orbit("Y", "we go round him until the light on the summit stands before him", 62, -1, r=2.2, h=1.35, z=(-.22, -.80), lens=22, t=(0., .72)), Y(*b8_run(b8_HIT, r2a_X, y=r2a_Y, nm="b8_proud")), **{**b8_SUN, "soft": .12, "shine": dict(Y=[(0, .05), (b8_HIT, .08), (b8_HIT + .2, .3)])}, look=("hilldark", "hillgold", -50, 30), hit=[b8_HIT], hitk=.7, blur=.3,
       fx=[dict(k="trail", who="Y", t=0), dict(k="wave", t=b8_HIT, at=up(r2a_X, r2a_Y), size=.72, dur=.6, slope=HILLSLOPE), dict(k="sparks", t=b8_HIT, at=up(r2a_X, r2a_Y, .05), n=34, size=1.3), dict(k="motes", n=60)]),
    sh(AT, "land", "hill", push(up(27.0, -.75, .26), up(25.6, 0, .60), 24, "the last step comes at us and breaks into the first picture", by=.08), Y(*b8_run(round(B - .26 * .55, 3), 25.6, y=0, nm="b8_drive")), **{**b8_SUN, "soft": .10, "shine": dict(Y=.04)}, look=("hilldark", "hillgold", -65, 35), slow=[(round(B - .26, 3), round(B, 3), .45), (round(B, 3), 1.1, .15)], hit=[round(B, 3)], hitk=1.3, blur=.5,
       fx=[dict(k="chunks", t=round(B, 3), at=up(25.7, 0, .12), dur=.56, n=110, size=.62), dict(k="chunks", t=round(B + .12, 3), at=up(25.7, 0, .15), dur=.50, n=80, size=.60, seed=5), dict(k="chunks", t=round(B + .21, 3), at=up(25.7, 0, .30), dur=.46, n=90, size=.60, seed=9), dict(k="wave", t=round(B, 3), at=up(25.6, 0), size=1.2, dur=.6, slope=HILLSLOPE), dict(k="sparks", t=round(B, 3), at=up(25.6, 0, .05), n=40, size=1.3)]),
]
import stick_body; stick_body.on(globals(), heads=False)   # running arms and walking shoulders that cannot turn the wrong way, and the check of all joints in  data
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
