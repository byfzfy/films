"""The Water Climbs When You Climb. All scenes in the order of src/films/auto1225/storyboard.json. Read PLAN.md there first.
THE RULE: the water stands two steps under your feet.  You on step n: feet at top(n), water at sea(n).  1 waist, 2 chest, 3 shoulders, 0 knees, -1 feet, -2 and -3 under the ledge.
You always walk on y = YY exactly (then the body glides up the stairs and every foot lands on its own step by itself). A step up or down = a key with the next X(n), .32 to .40 s. No z= needed.
track() and see() do not know the stairs: write camera points yourself, or use frm()."""
from cinema import *
from storykit import P, PO, sym
BODY = "classic"; SIZE = dict(You=.95, Bro=.74); HEAD, TAIL = .2, .9; VOICE = {}
GAP = dict(s5=.9, s12=1.3, s13=3.0)          # s5: the water falls unseen. s12: silence before the first step down. s13: the gate opens without words
RISE, TREAD, YY = .28, .42, -.80             # nearer to the wall the arms go into the stone
X = lambda n: 1.07 + TREAD * (n + 2)          # middle of step n (n = -2 .. 3); the ledge (-3) is everything left of x .86
top = lambda n: RISE * (n + 3)
sea = lambda n: RISE * (n + 1)
BX, BY = -.135, .17                           # the brother at the gate: his face stands between two bars, his left arm (our right) goes out through the wide gap
def ground(x, y):
    """root of You (exactly on YY): a smooth line up the stairs. Every foot: the real step under it"""
    if x < .60: return 0.
    if abs(y - YY) < 1e-4: return max(0., min(top(4), RISE * (x - X(-2)) / TREAD + RISE))
    z = 0.
    for n in range(-2, 5): e = .86 + TREAD * (n + 2); z += RISE * ss((x - e + .13) / .12)
    return z
GROUND = dict(tower=ground)
def poses():
    PO.update(
        # ---- You. Forward = uphill when you face 0, downhill when you face 180. R = the foot and hand near the camera when you face 0
        liftR=P(hip=(.10, 0, .93), lean=.20, hands=[(.26, .36, 1.02), (-.14, -.38, .88)], feet=[(-.04, .15, 0), (.46, -.15, .14)]),
        stepR=P(hip=(.18, 0, .93), lean=.22, hands=[(.22, .36, 1.0), (-.12, -.38, .88)], feet=[(-.04, .15, 0), (.50, -.15, 0)]),
        backlift=P(hip=(.10, 0, .93), lean=.12, yaw=-1.15, nod=.10, lx=-.9, lz=-.6, hands=[(.24, .42, 1.12), (-.10, -.46, 1.0)], feet=[(-.04, .15, 0), (.46, -.15, .12)]),
        backstep=P(hip=(.16, 0, .93), lean=.10, yaw=-1.15, nod=.10, lx=-.9, lz=-.6, hands=[(.24, .44, 1.14), (-.08, -.48, 1.02)], feet=[(-.04, .15, 0), (.50, -.15, 0)]),
        lookback=P(lean=.02, yaw=-1.15, nod=.12, lx=-.9, lz=-.7, hands=[(.10, .40, .92), (.02, -.44, .94)]),
        lookup=P(lean=-.04, nod=-.34, hands=[(.08, .36, .88), (.08, -.36, .88)]),
        slip1=P(hip=(-.10, 0, .84), lean=-.24, hands=[(.30, .62, 1.52), (.10, -.66, 1.62)], feet=[(.24, .16, .06), (-.10, -.17, 0)]),
        slip2=P(hip=(-.10, 0, .70), lean=.40, nod=.10, hands=[(.34, .60, 1.12), (.22, -.62, 1.18)], feet=[(.12, .20, 0), (-.12, -.20, 0)]),
        reachbell=P(hip=(.05, 0, .97), lean=-.02, nod=-.40, hands=[(.02, .38, .86), (.40, -.42, 1.98)], feet=[(-.06, .15, 0), (.10, -.15, 0)]),
        hangfoot=P(hip=(.04, 0, .93), lean=.12, nod=.42, hands=[(.14, .52, 1.06), (.14, -.52, 1.06)], feet=[(-.05, .15, 0), (.44, -.15, .24)]),
        lookdown=P(lean=.10, nod=.40, hands=[(.10, .40, .92), (.10, -.40, .92)]),
        # ---- the brother. L = his left arm, on our right, through the wide gap
        bars=P(hip=(0, 0, .94), lean=.06, hands=[(.34, .30, 1.18), (.34, -.20, 1.16)], nod=-.08),
        barsdown=P(hip=(0, 0, .94), lean=.08, hands=[(.34, .30, 1.18), (.34, -.20, 1.16)], nod=.34),
        reachL=P(hip=(.03, 0, .94), lean=.06, hands=[(.62, .37, 1.62), (.34, -.20, 1.16)], nod=-.16, open=.6),
        shoutL=P(hip=(.05, 0, .92), lean=.14, hands=[(.70, .38, 1.52), (.36, -.20, 1.14)], nod=-.26, open=1.),
        pointL=P(hip=(.04, 0, .94), lean=.04, hands=[(.62, .50, 1.34), (.34, -.20, 1.16)], nod=-.10),
        gatepush=P(hip=(.02, 0, .88), lean=.26, hands=[(.46, .28, 1.10), (.46, -.26, 1.10)], feet=[(.10, .16, 0), (-.34, -.16, 0)], nod=-.10),
        gateback=P(hip=(-.12, 0, .90), lean=-.14, hands=[(.40, .30, 1.22), (.40, -.28, 1.22)], feet=[(.06, .16, 0), (-.20, -.17, 0)]),
        chinup=P(hip=(0, 0, .96), lean=-.06, nod=-.44, hands=[(.30, .34, 1.10), (.30, -.24, 1.10)]),
        handon=P(hip=(.03, 0, .94), lean=.04, nod=-.22, hands=[(.62, .24, 1.36), (.05, -.36, .84)]))
def frm(at, deg, d, up=0.):
    """camera place: d metres from the point at, deg degrees from the front to the right, up metres higher"""
    a = math.radians(deg); return at[0] + math.sin(a) * d, at[1] - math.cos(a) * d, at[2] + up
def look(at, deg, d, lens, why, up=.3, by=.06, **k): return push(frm(at, deg, d, up), at, lens, why, by=by, **k)
def still_(at, deg, d, lens, why, up=.3): return hold(frm(at, deg, d, up), at, lens, why)
def W(level, *more): return [dict(k="water", level=level, area=(64, 64), at=(0, -1), n=170, chop=.22, alpha=.86, cols=("#1c83a4", "#56bfcf", "#fffaf0")), *more]
def UP(n, t=0.): """the water jumps from step n-1 to n: a little too high, then it settles"""; return [(t, sea(n - 1)), (t + .20, sea(n) + .05), (t + .42, sea(n) - .01), (t + .62, sea(n))]
def DOWN(n, t=0.): """the water falls from step n+1 to n"""; return [(t, sea(n + 1)), (t + .26, sea(n) - .03), (t + .50, sea(n))]
def foam(t, n, at=(-.05, -.35), k=1.): """ring of foam and a few drops at the bars"""; return [dict(k="ring", t=t, at=(at[0], at[1], sea(n) + .03), power=.62 * k, size=.10, n=34, dur=.75, cols=["#ffffff", "#e8fbff"]), dict(k="debris", t=t, at=(at[0], at[1], sea(n)), n=26, power=.62 * k, size=.055, dur=.75, cols=["#ffffff", "#bfeef6", "#7fd3e4"])]
def bro(*keys, pose="bars", a=-76): """the brother at the gate. keys: (second, pose, seconds of change[, degrees])"""; return [(0, pose, BX, BY, a), *[(k[0], k[1], BX, BY, k[3] if len(k) > 3 else a, k[2]) for k in keys]]
def sh(at, key, cam, act, water, **k): return dict(at=at, key=key, set="tower", cam=cam, act=act, fx=water, look=k.pop("look", "gold"), fstop=k.pop("fstop", 6.3), **k)
G_ = lambda *v: dict(gate=v[0] if len(v) == 1 else list(v))
START = (1.45,-.3, 1.62)     # what the first and the last camera look at
# ---- b6
POSES_0_ = dict(
    # You: the arm sinks from the rope (in front, so the face stays free), then the step nobody planned: knees give, arms spread for balance
    b6_letgo=P(hip=(.03, 0, .96), lean=.0, nod=-.20, hands=[(.20, .38, 1.52), (.02, -.40, .88)], feet=[(-.06, .15, 0), (.10, -.15, 0)]),
    b6_look=P(lean=.02, yaw=-1.15, nod=.12, lx=-.9, lz=-.7, hands=[(-.04, .38, .88), (.02, -.44, .94)]),
    b6_sink=P(hip=(-.03, 0, .90), lean=.06, yaw=-1.15, nod=.18, lx=-.9, lz=-.7, hands=[(.16, .56, 1.06), (.08, -.58, 1.08)]),
    # the brother: up toward you = it looks like "help". Level to the side = the wet line. The swing between them goes over the cut
    b6_reach=P(hip=(.04, .02, .95), lean=.08, hands=[(.50, .46, 1.76), (.34, -.20, 1.16)], nod=-.20, open=.6),
    b6_swing=P(hip=(.05, .06, .955), lean=.06, side=.05, hands=[(.36, .56, 1.55),(.34, -.20, 1.16)], nod=-.10),
    b6_point=P(hip=(.0, .08, .97), lean=-.05, side=.07, hands=[(.27, .89, 1.49), (.34, -.20, 1.16)], nod=-.08))
b6_LINE = (1.4, -.05, 1.10)
b6_YOU = (2.75, -.8, 2.95)
# ---- b7
POSES_1_ = dict(
    # know: both feet together on step 2, arms a little away from the jacket
    b7_foot=P(lean=.13, nod=.46, yaw=-.10, lz=-.8, hands=[(.16, .54, .96), (.16, -.54, .96)], feet=[(0, .13, 0), (0, -.13, 0)]),
    b7_line=P(lean=.08, nod=.20, yaw=-.80, lx=-.8, lz=-.5, hands=[(.14, .54, .96), (.16, -.54, .98)], feet=[(0, .13, 0), (0, -.13, 0)]),
    b7_got=P(hip=(-.04, 0, .95), lean=-.13, nod=.06, yaw=-.92, lx=-.7, lz=-.4, hands=[(.26, .60, 1.16), (.28, -.60, 1.20)], feet=[(0, .13, 0), (0, -.13, 0)]),
    # choose: the hand wants the rope, then sinks
    b7_want=P(hip=(.05, 0, .94), lean=.05, nod=-.34, hands=[(.86, .26, 1.50), (.02, -.40, .88)]),
    b7_point=P(hip=(.04, 0, .95), lean=.04, hands=[(.52, .66, 1.62), (.34, -.20, 1.20)], nod=-.14, open=.4),
    # turnaway: weight down before the turn, then he stands firm and looks at the water
    b7_wind=P(hip=(-.03, 0, .87), lean=.10, nod=.16, yaw=.12, hands=[(.10, .40, .88), (-.02, -.40, .88)]),
    b7_set=P(hip=(.02, 0, .94), lean=.05, nod=.14))
def b7_drops(*D):
    """small drops that run off the wet edge: (second, x). Each falls straight down into the water"""
    return [dict(k="debris", t=t, at=(x, -.045, sea(3) - .09 - .03 * (i % 3)), n=1, power=0., size=.019, dur=.9, seed=i, cols=[("#bfe6f2", "#8fd0e6")[i % 2]]) for i, (t, x) in enumerate(D)]
# ---- b1
POSES_2_ = dict(
    # ---- You: the foot is a finger's width over the stone, the look is already back at him
    b1_foot=P(hip=(.13, 0, .92), lean=.14, yaw=-1.15, nod=.10, lx=-.9, lz=-.6, hands=[(.24, .40, 1.02), (-.06, -.44, .98)], feet=[(-.04, .15, 0), (.49, -.15, .05)]),
    b1_land=P(hip=(.17, 0, .90), lean=.12, yaw=-1.15, nod=.12, lx=-.9, lz=-.6, hands=[(.24, .42, .96), (-.04, -.46, .94)], feet=[(-.04, .15, 0), (.50, -.15, 0)]),
    b1_up=P(hip=(.02, 0, .91), lean=.03, yaw=-1.15, nod=.12, lx=-.9, lz=-.7, hands=[(.08, .37, .86), (.02, -.42, .90)]),
    b1_recoil=P(hip=(-.05, 0, .88), lean=-.10, yaw=-1.12, nod=.12, lx=-.9, lz=-.7, hands=[(.16, .42, 1.04), (.10, -.52, 1.10)]),
    b1_toward=P(hip=(.0, 0, .91), lean=.05, side=-.09, yaw=-1.18, nod=.18, lx=-.9, lz=-.7, hands=[(.10, .33, .80), (.12, -.74, 1.14)]),
    # ---- the brother. L = his left arm, our right, through the wide gap
    b1_low=P(hip=(.0, 0, .92), lean=.06, hands=[(.62, .40, 1.32), (.34, -.20, 1.16)], nod=-.06, open=.6),
    b1_lifted=P(hip=(-.02, 0, 1.0), lean=-.05, hands=[(.58, .42, 1.58), (.32, -.22, 1.24)], nod=-.20, open=1.),
    b1_feel=P(hip=(-.02, 0, .93), lean=.04, hands=[(.58, .44, 1.08), (.34, -.20, 1.16)], nod=.34, open=.4),
    b1_flinch=P(hip=(-.10, 0, .98), lean=-.12, hands=[(.54, .46, 1.36), (.34, -.22, 1.24)], nod=-.10, open=.6),
    # ---- the gate: he swings back on his arms and throws himself forward. The face stays behind the bars, the hips do the way
    b1_wind=P(hip=(-.40, 0, .84), lean=-.28, side=.10, hands=[(.36, .30, 1.14), (.36, -.28, 1.14)], feet=[(.06, .16, 0), (-.40, -.17, 0)], nod=.16),
    b1_ram=P(hip=(-.10, 0, .82), lean=.32, side=.16, hands=[(.42, .29, 1.10), (.42, -.27, 1.10)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.04),
    b1_bounce=P(hip=(-.24, 0, .92), lean=-.10, hands=[(.38, .30, 1.20), (.38, -.28, 1.20)], feet=[(.06, .16, 0), (-.34, -.17, 0)], nod=.10),
    b1_ram2=P(hip=(-.06, 0, .82), lean=.38, side=.18, hands=[(.60, .29, 1.08), (.48, -.27, 1.08)], feet=[(.06, .16, 0), (-.40, -.17, 0)], nod=-.10),
    b1_strain=P(hip=(-.03, 0, .86), lean=.27, side=-.04, hands=[(.60, .29, 1.12), (.48, -.27, 1.12)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.14))
FAST_2_ = {"b1_ram", "b1_ram2", "b1_recoil", "b1_flinch"}
def b1_W(level, wave, *more): w = W(level)[0]; return [dict(w, wave=wave, spray=26), *more]
def b1_drops(t, at, n=22, k=.4, size=.045): return dict(k="debris", t=t, at=at, n=n, power=k, size=size, dur=.70, cols=["#ffffff", "#bfeef6", "#7fd3e4"])
def b1_ring(t, z, k, dur, size=.075, n=64): return dict(k="ring", t=t, at=(-.05, -.42, z), power=k, size=size, n=n, dur=dur, cols=["#ffffff", "#e8fbff"])
b1_YOU = (2.3, -.6, 2.7)
# ---- b5
b5_poses = PO.update(
    # the brother holds the two bars left and right of his face (bars at x -.20 and .20 when he stands at BX, BY and looks to -76)
    b5_low=P(hip=(0, 0, .93), lean=.05, nod=-.06, hands=[(.37, .214, 1.05), (.29, -.097, 1.05)]),
    b5_high=P(hip=(.01, 0, 1.0), lean=-.02, nod=.08, hands=[(.37, .214, 1.30), (.30, -.097, 1.30)], toe=(.45, .45)),
    b5_chin=P(hip=(.02, 0, 1.01), lean=-.05, yaw=.34, nod=-.48, lx=.9, lz=.8, hands=[(.38, .214, 1.30), (.31, -.097, 1.30)], toe=(.5, .5)),
    b5_neck=P(hip=(0, 0, .97), lean=.0, nod=-.16, hands=[(.37, .214, 1.10), (.29, -.097, 1.10)]),
    b5_neckup=P(hip=(.02, 0, 1.02), lean=-.04, yaw=.10, nod=-.34, tilt=.07, lx=.9, lz=.8, hands=[(.38, .214, 1.12), (.31, -.097, 1.12)], toe=(.55, .55)),
    b5_arm=P(hip=(.03, 0, .97), lean=.06, nod=-.20, hands=[(.62, .37, 1.66), (.29, -.097, 1.20)]),
    # you: one step, then the right arm goes for the rope, then once more on the toes. The hand stays a little short of the red end of the rope
    b5_step=P(hip=(.18, 0, .93), lean=.20, nod=-.16, hands=[(.20, .38, .98), (.00, -.40, .90)], feet=[(-.04, .15, 0), (.50, -.15, 0)]),
    b5_stand=P(hip=(.02, 0, .93), lean=.02, nod=-.18, hands=[(.08, .40, .90), (.06, -.42, .90)]),
    b5_reach=P(hip=(.06, 0, .97), lean=.05, nod=-.14, hands=[(.34, .34, 1.42), (-.04, -.42, .90)], feet=[(-.10, .15, 0), (.10, -.15, 0)]),
    b5_strain=P(hip=(.05, 0, 1.02), lean=.10, nod=-.20, hands=[(.26, .36, 1.66), (-.12, -.46, .94)], feet=[(-.10, .15, 0), (.10, -.15, 0)], toe=(.55, .40)))
def b5_foam(t, n, p=.5, size=.045, m=56, k=16):
    """a fine foam ring round him and a few small drops beside him, never in front of his face"""
    return [dict(k="ring", t=t, at=(BX, BY, sea(n) + .02), power=p, size=size, n=m, dur=.7, cols=["#ffffff", "#e8fbff"]), dict(k="debris", t=t, at=(BX + .62, BY - .40, sea(n)), n=k, power=p * .8, size=size * .8, dur=.6, cols=["#ffffff", "#bfeef6"])]
# ---- b4
b4_FEET = [(-.16, .13, 0), (.12, -.13, 0)]
POSES_3_ = dict(
    # ---- You on step 1: still catching the slip, then his voice, then the weight of it
    b4_catch=P(hip=(0, 0, .82), lean=.14, yaw=-.65, nod=.14, lx=-.7, lz=-.3, feet=b4_FEET, hands=[(.18, .46, .96), (.14, -.46, .96)]),
    b4_flinch=P(hip=(-.02, 0, .91), lean=-.07, yaw=-.90, nod=-.04, lx=-1., lz=-.5, feet=b4_FEET, hands=[(.18, .46, 1.02), (.14, -.46, 1.02)]),
    b4_heard=P(hip=(0, 0, .89), lean=.03, yaw=-1.34, nod=.20, lx=-1., lz=-.7, feet=b4_FEET, hands=[(.04, .36, .73), (.04, -.36, .73)]),
    b4_heavy=P(hip=(0, 0, .85), lean=.12, side=-.03, yaw=-1.34, nod=.34, lx=-.9, lz=-.8, feet=b4_FEET, hands=[(.08, .35, .65), (.08, -.35, .65)]),
    b4_stay=P(hip=(0, 0, .88), lean=.08, yaw=-1.25, nod=.22, lx=-.9, lz=-.7, feet=b4_FEET, hands=[(.06, .36, .70), (.26, -.62, 1.08)]),
    b4_go=P(hip=(.02, 0, .88), lean=.08, nod=-.06, hands=[(.06, .36, .72), (.06, -.36, .72)]),
    b4_gaze=P(hip=(0, 0, .92), lean=-.03, nod=-.32, hands=[(.02, .36, .76), (.02, -.36, .76)]),
    b4_coil=P(hip=(-.03, 0, .77), lean=.30, nod=-.16, hands=[(-.18, .38, .88), (.24, -.38, .98)]),
    # the left arm goes forward with the right leg
    b4_drive=P(hip=(.10, 0, .89), lean=.24, nod=-.14, hands=[(.30, .37, 1.04), (-.18, -.38, .86)], feet=[(-.04, .15, 0), (.44, -.15, .20)]),
    b4_drive2=P(hip=(.18, 0, .91), lean=.30, nod=-.16, hands=[(.34, .37, 1.08), (-.20, -.38, .88)], feet=[(-.04, .15, 0), (.46, -.15, .16)]),
    b4_stamp=P(hip=(.20, 0, .84), lean=.32, nod=-.10, hands=[(.26, .37, 1.00), (-.18, -.38, .86)], feet=[(-.04, .15, 0), (.44, -.15, 0)]),
    # x -.09 on step 2 is exactly the spot where the shoe of b4_stamp came down: it stays planted
    b4_on2=P(hip=(-.04, 0, .90), lean=.14, nod=-.16, hands=[(.02, .37, .88), (.18, -.38, .94)], feet=[(-.02, .15, 0), (-.09, -.15, 0)]),
    b4_on3=P(hip=(-.06, 0, .79), lean=.40, nod=-.22, hands=[(-.18, .38, .88), (.26, -.38, 1.00)], feet=[(-.02, .15, 0), (-.09, -.15, 0)]),
    # ---- the brother calls with his whole left arm, beside his face, never over it
    b4_call1=P(hip=(.05, 0, .89), lean=.12, hands=[(.66, .48, 1.44), (.35, -.20, 1.15)], nod=-.24, open=1.),
    b4_call2=P(hip=(.03, 0, .86), lean=.18, hands=[(.70, .52, 1.20), (.35, -.20, 1.13)], nod=-.16, open=1.))
# ---- b3
def b3_poses():
    PO.update(
        # ---- You: the standing shoe (L) goes over the edge behind you, the other one was already on its way up
        b3_slide=P(hip=(-.10, 0, .86), lean=-.26, nod=-.04, hands=[(.36, .56, 1.40), (-.12, -.68, 1.18)], feet=[(-.22, .15, 0), (.34, -.17, .22)]),
        b3_land=P(hip=(-.14, 0, .72), lean=.40, nod=.10, lz=-.7, hands=[(.26, .56, 1.06), (.10, -.66, 1.08)], feet=[(-.22, .14, 0), (.02, -.20, 0)]),
        b3_catch=P(hip=(-.14, 0, .80), lean=.22, nod=.06, lz=-.9, hands=[(.22, .58, 1.18), (.08, -.66, 1.0)], feet=[(-.22, .14, 0), (.02, -.20, 0)]),
        # ---- the brother: both hands really on the two thin bars (x -.20 and .20), also when he turns to the wall
        b3_bars=P(hip=(0, 0, .94), lean=.05, nod=-.10, hands=[(.37, .18, 1.22), (.30, -.10, 1.18)]),
        b3_jolt=P(hip=(-.05, 0, .91), lean=-.05, nod=.24, hands=[(.42, .18, 1.22), (.35, -.10, 1.18)]),
        b3_see=P(hip=(-.03, 0, .95), lean=.03, nod=.10, hands=[(.42, .16, 1.22), (.24, -.10, 1.18)]),
        b3_wind=P(hip=(-.05, 0, .89), lean=-.04, nod=-.06, hands=[(.30, .40, 1.14), (.38, -.08, 1.16)]),
        b3_shout=P(hip=(.0, 0, .96), lean=.08, nod=-.24, open=1., hands=[(.40, .72, 1.50), (.34, -.08, 1.16)]),
        b3_down=P(hip=(.0, 0, .93), lean=.12, nod=-.16, open=1., hands=[(.42, .72, 1.26), (.34, -.08, 1.16)]))
b3_ready = b3_poses()
b3_line = (1.25, -.42, .80)
b3_you = (2.3, -.6, 2.7)
b3_x1 = X(1) - .05
# ---- b2
POSES_4_ = dict(
    # ---- shut. b2_strain is the last pose of the scene before; the hands stay on the bars, the hips do the way
    b2_strain=P(hip=(-.03, 0, .86), lean=.27, side=-.04, hands=[(.60, .29, 1.12), (.48, -.27, 1.12)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.14),
    b2_brace=P(hip=(-.02, 0, .82), lean=.34, side=.08, hands=[(.54, .29, 1.10), (.46, -.27, 1.10)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.16),
    b2_thrown=P(hip=(-.24, 0, .93), lean=-.18, side=.06, hands=[(.42, .30, 1.24), (.42, -.28, 1.24)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=.04),
    b2_shaken=P(hip=(-.21, 0, .91), lean=-.13, side=-.03, hands=[(.40, .30, 1.20), (.40, -.28, 1.20)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.10),
    # ---- goal: the look goes up the steps, then the weight goes forward
    b2_steps=P(lean=.02, nod=.02, hands=[(.06, .36, .88), (.06, -.36, .88)]),
    b2_see=P(hip=(-.02, 0, .95), lean=-.06, nod=-.38, hands=[(.08, .37, .90), (.08, -.37, .90)]),
    b2_go=P(hip=(.07, 0, .89), lean=.22, nod=-.42, hands=[(.24, .38, 1.00), (-.12, -.36, .90)]))
FAST_4_ = {"b2_thrown"}
def b2_W(level, wave, *more): w = W(level)[0]; return [dict(w, wave=wave, spray=26), *more]
def b2_drops(t, at, n=22, k=.4, size=.04): return dict(k="debris", t=t, at=at, n=n, power=k, size=size, dur=.70, cols=["#ffffff", "#bfeef6", "#7fd3e4"])
def b2_ring(t, z, k, dur, size=.055, n=26): return dict(k="ring", t=t, at=(-.05, -.42, z), power=k, size=size, n=n, dur=dur, cols=["#ffffff", "#e8fbff"])
b2_you = (2.3, -.6, 2.7)
# ---- b8
POSES_5_ = dict(
    b8_set=P(hip=(.02, 0, .94), lean=.05, nod=.14, feet=[(0, .15, 0), (0, -.15, 0)]),
    b8_out=P(hip=(-.02, .05, .80), lean=-.05, nod=.40, hands=[(.26, .60, 1.12), (.08, -.31, 1.04)], feet=[(0, .15, 0), (.52, -.15, .50)]),
    b8_low=P(hip=(.03, .05, .77), lean=.06, nod=.46, hands=[(.34, .60, 1.14), (.06, -.31, 1.02)], feet=[(0, .15, 0), (.52, -.15, .31)]),
    b8_down=P(hip=(.10, -.02, .74), lean=.12, nod=.36, hands=[(.30, .50, 1.00), (.02, -.31, .90)], feet=[(-.265, .15, 0), (.265, -.15, 0)]),
    b8_wow=P(hip=(-.02, 0, .93), lean=-.03, nod=.26, hands=[(.22, .56, 1.04), (.22, -.31, 1.00)], feet=[(0, .15, 0), (0, -.15, 0)]),
    b8_outL=P(hip=(0, -.05, .80), lean=.0, nod=.38, hands=[(-.02, .52, .98), (.28, -.31, 1.02)], feet=[(.50, .15, .48), (0, -.15, 0)]),
    b8_downL=P(hip=(.10, .02, .74), lean=.12, nod=.36, hands=[(-.06, .50, .96), (.32, -.31, 1.00)], feet=[(.265, .15, 0), (-.265, -.15, 0)]),
    b8_sure=P(hip=(.02, 0, .95), lean=.05, nod=.30, hands=[(.12, .44, .94), (.17, -.31, .92)], feet=[(0, .15, 0), (0, -.15, 0)]))
b8_H = TREAD / 2
# ---- b10
b10_poses = PO.update(
    # he: left hand on your right arm. you: turned half to us, so that both faces are seen. The heads stay open to the camera, the eyes go to the other one
    b10_touch=P(hip=(.0, 0, .94), lean=.02, yaw=.12, nod=-.20, lx=.9, lz=.6, hands=[(.37, .273, 1.34), (.05, -.36, .84)]),
    b10_lean=P(hip=(.03, 0, .95), lean=.05, side=.05, yaw=.22, nod=-.30, tilt=-.08, lx=.9, lz=.7, hands=[(.36, .273, 1.38), (.08, -.35, .86)]),
    b10_you=P(hip=(0, 0, .93), lean=.0, yaw=.10, nod=.12, lx=-.9, lz=-.7, hands=[(.04, .36, .85), (.02, -.35, .85)]),
    b10_bow=P(hip=(.02, 0, .92), lean=.07, yaw=.02, nod=.24, tilt=.09, lx=-.9, lz=-.7, hands=[(.10, .37, .87), (.04, -.35, .86)]))
# ---- b9
POSES_6_ = dict(
    # ---- You go down: one foot feels for the next step, the other arm comes forward
    b9_dnR=P(hip=(.14, 0, .86), lean=.10, nod=.30, hands=[(.24, .38, .96), (-.10, -.40, .90)], feet=[(-.04, .15, 0), (.48, -.15, 0)]),
    b9_dnL=P(hip=(.14, 0, .86), lean=.10, nod=.26, hands=[(-.10, .40, .90), (.24, -.38, .96)], feet=[(.48, .15, 0), (-.04, -.15, 0)]),
    b9_on=P(hip=(.02, 0, .90), lean=.08, nod=.28, hands=[(.10, .38, .88), (.06, -.38, .88)]),
    b9_onA=P(hip=(.02, 0, .90), lean=.08, nod=.28, hands=[(-.10, .38, .86), (.18, -.38, .92)]),
    b9_watch=P(hip=(.03, 0, .91), lean=.07, nod=.12, hands=[(.16, .38, .94), (.08, -.38, .86)]),
    b9_awe=P(hip=(-.04, 0, .91), lean=-.05, nod=.08, hands=[(.20, .42, 1.04), (.16, -.42, 1.0)]),
    b9_wait=P(hip=(.02, 0, .90), lean=.08, nod=.20, hands=[(.14, .36, .86), (.22, -.36, .94)]),
    b9_arm=P(hip=(.0, 0, .90), lean=.04, nod=.26, hands=[(.04, .34, .80), (.38, -.34, 1.04)]),
    # ---- the brother, now in the middle of the gap: a hand on each bar
    b9_down=P(hip=(0, 0, .92), lean=.10, hands=[(.36, .28, 1.18), (.36, -.28, 1.18)], nod=.36),
    b9_light=P(hip=(-.02, 0, 1.0), lean=.0, side=.07, hands=[(.36, .28, 1.22), (.36, -.28, 1.22)], nod=.30),
    b9_other=P(hip=(-.02, 0, .95), lean=.08, side=-.08, hands=[(.36, .28, 1.18), (.36, -.28, 1.18)], nod=.34),
    b9_up=P(hip=(-.02, 0, .97), lean=-.02, hands=[(.34, .28, 1.18), (.30, -.29, 1.08)], nod=-.14),
    b9_back=P(hip=(-.05, 0, .92), lean=-.06, hands=[(.22, .36, 1.08), (.20, -.36, 1.04)], nod=.02),
    b9_start=P(hip=(-.12, 0, .90), lean=-.16, hands=[(.28, .42, 1.18), (.26, -.42, 1.16)], nod=.0),
    b9_free=P(hip=(.02, 0, .94), lean=.02, hands=[(.08, .36, .84), (.08, -.36, .84)], nod=-.10),
    b9_lift=P(hip=(.0, 0, .92), lean=.02, hands=[(.34, .32, 1.16), (.05, -.36, .86)], nod=-.18),
    b9_touch=P(hip=(.05, 0, .94), lean=.04, hands=[(.62, .30, 1.34), (.04, -.36, .84)], nod=-.24))
def b9_drops(t, at): """a few drops where the foot lands and the water gives way"""; return dict(k="debris", t=t, at=at, n=14, power=.42, size=.04, dur=.6, cols=["#ffffff", "#bfeef6", "#7fd3e4"])
b9_LINES = [sea(2), sea(1), sea(0)]
# ---- r1c
r1c_poses = PO.update(
    # choose: the eyes go to the bell, to him, and down. No hand goes for the rope: it really is two steps away
    r1c_bell=P(hip=(.03, 0, .95), lean=.03, nod=-.36, hands=[(.16, .37, .94), (.06, -.38, .88)]),
    r1c_him=P(hip=(-.03, 0, .94), lean=-.02, yaw=-1.15, nod=.14, lx=-.9, lz=-.7, hands=[(.08, .38, .88), (.04, -.44, .92)]),
    # hang: the shoe feels for the step, shies back, and goes down again. It never stands still in the air
    r1c_out=P(hip=(-.02, .05, .80), lean=-.05, nod=.40, hands=[(.26, .60, 1.12), (.08, -.31, 1.04)], feet=[(0, .15, 0), (.50, -.15, .44)]),
    r1c_dip=P(hip=(.04, .05, .76), lean=.08, nod=.46, hands=[(.32, .60, 1.12), (.04, -.31, 1.00)], feet=[(0, .15, 0), (.54, -.15, .16)]),
    r1c_shy=P(hip=(-.04, .05, .81), lean=-.06, nod=.42, hands=[(.28, .62, 1.22), (.10, -.33, 1.10)], feet=[(0, .15, 0), (.46, -.15, .46)]))
# ---- r1a
POSES_7_ = dict(
    # ---- the brother in jump: the whole body stays behind the bars, only his left arm goes out, slanting through the wide gap
    r1a_reach=P(hip=(.0, 0, .94), lean=.03, hands=[(.44, .47, 1.60), (.34, -.21, 1.16)], nod=-.16, open=.6),
    r1a_feel=P(hip=(-.02, 0, .93), lean=.02, hands=[(.44, .47, 1.10), (.34, -.21, 1.16)], nod=.34, open=.4),
    r1a_flinch=P(hip=(-.10, 0, .98), lean=-.10, hands=[(.40, .48, 1.38), (.34, -.23, 1.24)], nod=-.10, open=.6),
    # ---- You in steptwo: the shoe comes down on the back half of the step and the shin stays steep, so the next stone is free
    r1a_drive=P(hip=(.10, 0, .93), lean=.28, nod=-.16, hands=[(.34, .37, 1.08), (-.20, -.38, .88)], feet=[(-.08, .15, 0), (.38, -.15, .16)]),
    r1a_stamp=P(hip=(.08, 0, .93), lean=.30, nod=-.10, hands=[(.26, .37, 1.00), (-.18, -.38, .86)], feet=[(-.08, .15, 0), (.37, -.15, 0)]),
    # x -.16 on step 2 is the spot where the shoe of r1a_stamp came down
    r1a_on2=P(hip=(-.14, 0, .935), lean=.12, nod=-.16, hands=[(.02, .37, .88), (.18, -.38, .94)], feet=[(-.15, .15, 0), (-.16, -.15, 0)]),
    r1a_on3=P(hip=(-.24, 0, .885), lean=.34, nod=-.22, hands=[(-.18, .38, .88), (.22, -.38, 1.00)], feet=[(-.15, .15, 0), (-.16, -.15, 0)]))
FAST_7_ = {"r1a_flinch"}
def r1a_bro(*keys): """the brother straight behind the bars, a little further back than in the wide picture"""; return [(0, "r1a_reach", BX, .23, -90), *[(t, p, BX, .23, -90, d) for t, p, d in keys]]
# ---- r1b
r1b_X3 = 3.05
r1b_BRO = (-.085, .28)
POSES_8_ = dict(
    # the hand sinks close to the body, so it never crosses the rope
    r1b_letgo=P(hip=(.0, 0, .95), lean=.0, nod=-.16, hands=[(.16, .34, 1.40), (.02, -.40, .88)], feet=[(-.06, .15, 0), (.06, -.15, 0)]),
    r1b_look=P(hip=(0, 0, .90), lean=.02, yaw=-1.30, nod=.12, lx=-.9, lz=-.7, hands=[(-.04, .38, .88), (.02, -.44, .94)]),
    # the step down: the knees give first, the right foot (near us) hangs over the lower step, then it stands. The left one stays planted on step 3
    # and the hips turn to us, so that the bent left knee points to us and not into the landing
    # the left foot stands a little in front of the hips: only then its sole lies flat on the stone while the knee is bent
    r1b_feel=P(hip=(-.10, .04, .77), lean=.15, yaw=-.65, nod=.18, lx=-.9, lz=-.7, hands=[(.12, .50, .98), (.06, -.56, 1.02)], feet=[(.17, .112, 0), (-.02, -.232, .20)]),
    r1b_sink=P(hip=(-.12, -.02, .79), lean=.16, yaw=-.65, nod=.20, lx=-.9, lz=-.7, hands=[(.14, .54, 1.00), (.08, -.58, 1.04)], feet=[(.19, .172, 0), (0, -.172, 0)]))
# ---- r1e
r1e_poses = PO.update(
    # open: You lean away from the gate, both arms behind the front of the body, so that the bars swing past
    r1e_awe=P(hip=(-.03, 0, .86), lean=-.14, nod=.08, hands=[(-.12, .52, .96), (-.12, -.52, .96)]),
    # You wait with the far arm behind the body, so that his arm has free room when he walks past it
    r1e_wait=P(hip=(.02, 0, .90), lean=.06, nod=.20, hands=[(.14, .36, .86), (-.14, -.42, .84)]),
    r1e_watch=P(hip=(-.02, 0, .92), lean=.01, nod=.16, hands=[(.08, .38, .84), (-.16, -.42, .85)]),
    # out and end: the two hands meet in the gap between the bodies. You: right hand open and low. He: left hand on top of it
    r1e_offer=P(hip=(.0, 0, .92), lean=.02, nod=.24, hands=[(.04, .36, .82), (.14, -.23, .83)]),
    r1e_lift=P(hip=(.0, 0, .92), lean=.02, nod=-.18, hands=[(.26, .32, 1.24), (.05, -.36, .84)]),
    r1e_hold=P(hip=(.02, 0, .94), lean=.04, nod=-.22, hands=[(.40, .27, 1.30), (.05, -.36, .84)]),
    r1e_laugh=P(hip=(-.02, 0, .94), lean=-.05, nod=.06, hands=[(.06, .46, .90), (.19, -.23, .90)]),
    r1e_bow=P(hip=(.0, 0, .90), lean=.06, nod=.30, tilt=.08, hands=[(.04, .36, .82), (.14, -.23, .83)]),
    r1e_cheer=P(hip=(.0, 0, 1.0), lean=-.02, nod=-.28, hands=[(.40, .27, 1.39), (.10, -.72, 1.34)], toe=(.40, .40)),
    r1e_down=P(hip=(.02, 0, .90), lean=.07, side=.04, nod=-.24, hands=[(.40, .27, 1.30), (.06, -.50, .96)]))
# ---- r1d
POSES_9_ = dict(
    r1d_dn=P(hip=(-.095, .05, .664), lean=.08, nod=.34, hands=[(.30, .48, 1.00), (.16, -.29, .96)], feet=[(-.151, .15, 0), (.379, -.15, 0)]),
    # water: the shoe slides out over the edge first, low, then goes down
    r1d_edge=P(hip=(.02, .04, .804), lean=.05, nod=.36, hands=[(-.02, .52, .98), (.28, -.29, 1.02)], feet=[(.224, .15, .03), (0, -.15, 0)]),
    r1d_dnL=P(hip=(.14, .05, .835), lean=.08, nod=.34, hands=[(-.06, .50, .96), (.32, -.29, 1.00)], feet=[(.226, .15, 0), (-.304, -.15, 0)]),
    # drain: two steps, knees soft in between, the right shoe already near the edge for the second one
    r1d_dr1=P(hip=(.17, .05, .899), lean=.08, nod=.34, hands=[(.30, .48, 1.00), (.16, -.29, .96)], feet=[(-.290, .15, 0), (.239, -.15, 0)]),
    r1d_mid=P(hip=(.05, .03, .79), lean=.10, nod=.30, hands=[(.06, .42, .90), (.22, -.30, .94)], feet=[(-.03, .15, 0), (.12, -.15, 0)]),
    r1d_dr2=P(hip=(.046, .05, .628), lean=.08, nod=.34, hands=[(-.06, .50, .96), (.32, -.29, 1.00)], feet=[(.412, .15, 0), (.002, -.15, 0)]))
# ---- r2a
POSES_10_ = dict(
    # ---- shout: the body stays behind the bars, the left arm goes out slanting through the wide gap, so no bar touches the sleeve
    r2a_see=P(hip=(-.02, 0, .95), lean=.02, nod=.10, hands=[(.44, .46, 1.18), (.34, -.21, 1.18)]),
    r2a_wind=P(hip=(-.06, 0, .89), lean=-.04, nod=-.04, hands=[(.40, .46, 1.08), (.34, -.21, 1.14)]),
    r2a_shout=P(hip=(.0, 0, .97), lean=.03, nod=-.24, open=1., hands=[(.44, .47, 1.64), (.34, -.21, 1.18)]),
    r2a_down=P(hip=(.0, 0, .92), lean=.04, nod=-.14, open=1., hands=[(.46, .47, 1.22), (.34, -.21, 1.14)]),
    # ---- neck: both arms lie on the water left and right of the bars, so the head has a body
    r2a_float=P(hip=(0, 0, .97), lean=.0, nod=-.16, hands=[(.44, .56, 1.54), (.46, -.44, 1.54)]),
    r2a_floatup=P(hip=(.0, 0, .995), lean=-.02, yaw=.10, nod=-.26, tilt=.07, lx=.9, lz=.8, hands=[(.44, .58, 1.64), (.46, -.46, 1.62)], toe=(.4, .4)),
    # ---- hang: the shoe lands on the edge and stays there. The knees sink, then it goes over the edge once and down into the cut
    r2a_edge=P(hip=(.03, .03, .90), lean=.04, nod=.36, hands=[(.18, .52, 1.00), (.10, -.36, .94)], feet=[(0, .15, 0), (.20, -.15, 0)]),
    r2a_peer=P(hip=(.05, .05, .82), lean=.12, nod=.46, hands=[(.30, .60, 1.10), (.10, -.42, 1.02)], feet=[(0, .15, 0), (.20, -.15, 0)]))
r2a_Y = .23
# ---- r2c
r2c_poses = PO.update(
    # his hand stops where it touches yours: the front of one block hand against the front of the other, not one inside the other
    r2c_lift=P(hip=(.0, 0, .92), lean=.02, nod=-.18, hands=[(.16, .32, 1.10), (.05, -.36, .84)]),
    r2c_hold=P(hip=(.0, 0, .94), lean=.02, nod=-.22, hands=[(.18, .29, 1.20), (.05, -.36, .84)]),
    r2c_offer=P(hip=(.0, 0, .92), lean=.02, nod=.24, hands=[(.04, .36, .82), (.07, -.24, .84)]))
# ---- r2b
r2b_K = .95 * .835
def r2b_p(x, deg, L, R, low, h, hands, lean=.08, nod=.32, hx=0.):
    """x: place of the body. L, R: x of the shoes in the world. low: height of the lower step. h: hips above the lower step, in the measure of the body"""
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); F = []
    for X_, q in ((L, 1), (R, -1)): dx, dy = X_ + s * q * .10 * r2b_K - x, c * q * .15 * r2b_K; F.append(((c * dx + s * dy) / r2b_K, (-s * dx + c * dy) / r2b_K, 0))
    return P(hip=(hx, 0, h + (low - RISE * ((x - X(-2)) / TREAD + 1)) / r2b_K), lean=lean, nod=nod, hands=hands, feet=F)
r2b_LF = [(.20, .46, .98), (.10, -.30, .96)]
r2b_LB = [(.04, .48, .94), (.24, -.30, 1.00)]
POSES_11_ = dict(
    # water: step 1 -> 0, the left shoe (near us) first
    r2b_wa=r2b_p(2.27, -168, 2.125, 2.28, top(0), 1.04, r2b_LB),
    r2b_wb=r2b_p(2.14, -168, 1.945, 2.125, top(0), .88, r2b_LF, lean=.10),
    r2b_wc=r2b_p(1.91, -168, 1.945, 1.865, top(0), .90, [(.12, .44, .94), (.17, -.31, .92)], lean=.05, nod=.30),
    # drain: step 0 -> -1 with the left shoe, then -1 -> -2 with the right one, like walking
    # the scene begins in the middle of the first step, so the second one has time and the body stays tall and over the front foot
    r2b_db=r2b_p(1.65, -166, 1.525, 1.715, top(-1), .92, r2b_LF),
    r2b_dc=r2b_p(1.48, -166, 1.525, 1.445, top(-1), .91, r2b_LF),
    r2b_dd=r2b_p(1.44, -164, 1.525, 1.285, top(-2), 1.17, r2b_LF, lean=.05),
    r2b_de=r2b_p(1.21, -164, 1.295, 1.065, top(-2), .92, r2b_LB),
    r2b_df=r2b_p(1.07, -160, 1.12, 1.05, top(-2), .92, [(.16, .38, .94), (.08, -.38, .86)], lean=.07, nod=.12),
    # open: step -2 -> the ledge
    r2b_oa=r2b_p(1.04, -168, .865, 1.12, 0, 1.16, [(.02, .50, .94), (-.14, -.48, .92)], lean=.05),   # the far arm stays behind the body: his arm is there
    r2b_ob=r2b_p(.79, -166, .645, .87, 0, .92, [(.16, .46, .94), (-.14, -.46, .90)]),
    # the brother: both hands on the bars, he leans on the gate, it gives way, and the arms still point after it
    r2b_push=P(hip=(.04, 0, .91), lean=.24, hands=[(.52, .17, 1.16), (.52, -.17, 1.16)], nod=-.10),
    r2b_gave=P(hip=(.0, 0, .93), lean=.08, hands=[(.50, .20, 1.10), (.50, -.20, 1.10)], nod=-.04))
# ---- r3b
POSES_12_ = dict(
    r3b_wa=r2b_p(2.20, -168, 2.125, 2.145, top(0), 1.13, r2b_LB),
    r3b_wb=r2b_p(2.04, -168, 1.945, 2.145, top(0), .93, r2b_LF),
    r3b_wc=r2b_p(1.91, -168, 1.945, 1.865, top(0), .94, [(.12, .44, .94), (.17, -.31, .92)], lean=.05, nod=.30),
    r3b_oa=r2b_p(.96, -168, .865, .89, 0, 1.15, [(.02, .50, .94), (-.14, -.48, .92)], lean=.04, nod=.24),
    r3b_ob=r2b_p(.76, -166, .645, .89, 0, .94, [(.16, .46, .94), (-.14, -.46, .90)], lean=.04, nod=.24),
    # the brother: the weight goes on the gate, then his right arm sends it away to the side
    r3b_push=P(hip=(.05, 0, .90), lean=.26, hands=[(.52, .17, 1.20), (.54, -.20, 1.20)], nod=-.12),
    r3b_send=P(hip=(.02, -.02, .93), lean=.12, side=-.06, hands=[(.20, .34, .96), (.46, -.62, 1.26)], nod=-.06),
    # end: both let go and take half a step back. Every arm keeps to its own side
    r3b_yay=P(hip=(.0, 0, 1.0), lean=-.04, nod=-.24, hands=[(.02, .40, .84), (.10, -.72, 1.36)]),
    r3b_glad=P(hip=(.0, 0, .91), lean=.04, side=.03, nod=-.20, hands=[(.04, .38, .84), (.08, -.52, .98)]),
    r3b_laugh=P(hip=(-.02, 0, .94), lean=-.05, nod=.08, hands=[(.10, .50, .98), (-.08, -.40, .84)]),
    r3b_bow=P(hip=(.0, 0, .90), lean=.06, nod=.30, tilt=.08, hands=[(.05, .38, .84), (-.06, -.40, .84)]))
# ---- r3a
r3a_K = .95 * .835
def r3a_p(x, deg, B, L, R, low, h, hands, **k):
    """x: place in the scene (it only decides how high the body may stand: the engine keeps the hips under .93 over that place). B, L, R: x of the hips and of the shoes in the world.
    low: height of the step the hips are measured from. h: hips above it, in the measure of the body (.93 = legs straight, so no knee goes into the next stone)"""
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); F = []
    for X_, q in ((L, 1), (R, -1)): dx, dy = X_ + s * q * .10 * r3a_K - x, c * q * .15 * r3a_K; F.append(((c * dx + s * dy) / r3a_K, (-s * dx + c * dy) / r3a_K, 0))
    b = (B - x) / r3a_K; up = (low - RISE * ((x - X(-2)) / TREAD + 1)) / r3a_K
    return P(hip=(b * c, -b * s, h + up), hands=[(q[0] + b * c, q[1] - b * s, q[2] + up) for q in hands], feet=F, **k)
r3a_L, r3a_R, r3a_LOW = 3.10, 3.107, 2.72
r3a_X0, r3a_X1 = 2.92, 2.94
POSES_13_ = dict(
    r3a_step=r3a_p(r3a_X0, -6, 2.81, 2.69, r3a_R, top(2), .93, [(.20, .38, .98), (.00, -.40, .90)], lean=.18, nod=-.16),
    r3a_stand=r3a_p(X(3), -8, 3.05, r3a_L, r3a_R, top(3), .92, [(.08, .40, .90), (.06, -.42, .90)], lean=.03, nod=-.18),
    r3a_reach=r3a_p(X(3), -8, 3.06, r3a_L, r3a_R, top(3), .93, [(.34, .34, 1.42), (-.04, -.42, .88)], lean=.05, nod=-.14),
    r3a_strain=r3a_p(X(3), -8, 3.08, r3a_L, r3a_R, top(3), .93, [(.28, .36, 1.68), (-.12, -.44, .88)], lean=.12, nod=-.20),
    # back: he stands on both feet while he looks round. Then one short step down with the near foot, the other one stays where it is
    r3a_letgo=r3a_p(X(3), -14, 3.05, r3a_L, r3a_R, top(3), .93, [(.16, .34, 1.40), (.02, -.40, .88)], nod=-.10, yaw=-.35),
    r3a_look=r3a_p(X(3), -20, 3.05, r3a_L, r3a_R, top(3), .92, [(-.04, .38, .88), (.02, -.42, .90)], lean=.02, yaw=-1.15, nod=.12, lx=-.9, lz=-.7),
    r3a_down=r3a_p(r3a_X1, -26, 2.80, r3a_L, r3a_LOW, top(2), .93, [(.16, .54, 1.04), (.06, -.54, 1.00)], lean=.06, yaw=-1.05, nod=.18, lx=-.9, lz=-.7),
    r3a_rest=r3a_p(r3a_X1, -26, 2.78, r3a_L, r3a_LOW, top(2), .92, [(.12, .46, .92), (.04, -.46, .90)], lean=.08, yaw=-1.05, nod=.24, lx=-.9, lz=-.8),
    # point: the whole arm is the finger. Out, a little back, and out again further, with the body behind it
    # (the hips stay left enough for the face to be free between the two bars)
    r3a_point=P(hip=(.0, .05, .97), lean=-.03, side=.03, hands=[(.27, .89, 1.46), (.34, -.20, 1.16)], nod=-.08),
    r3a_cock=P(hip=(.0, .01, .95), lean=.0, side=-.01, hands=[(.36, .70, 1.46), (.34, -.22, 1.16)], nod=-.04),
    r3a_jab=P(hip=(.0, .05, .97), lean=-.03, side=.03, hands=[(.25, .94, 1.42), (.34, -.20, 1.16)], nod=-.10))
def r3a_drops(*D):
    """drops that run off the wet edge at the place he points to: (second, x)"""
    return [dict(k="debris", t=t, at=(x, -.06, sea(3) - .05), n=1, power=0., size=.036, dur=.8, seed=i, cols=["#dff6fc"]) for i, (t, x) in enumerate(D)]
# ---- review 1
POSES_14_ = dict(
    # climb: the near shoe stands on the next step, the weight goes over it and the far heel comes up
    v1_press=P(hip=(.20, 0, .92), lean=.36, nod=-.12, hands=[(-.12, .38, .90), (.30, -.38, 1.04)], feet=[(-.04, .15, 0), (.37, -.15, 0)], toe=(.40, 0)),
    # the far shoe never leaves its step: its place is the same as in b4_go and b4_coil. A shift of more than 5 cm becomes a step of its own, and then he stands on nothing
    v2_drive=P(hip=(.10, 0, .93), lean=.28, nod=-.16, hands=[(.34, .37, 1.08), (-.20, -.38, .88)], feet=[(-.04, .15, 0), (.38, -.15, .16)]),
    v2_stamp=P(hip=(.08, 0, .93), lean=.30, nod=-.10, hands=[(.26, .37, 1.00), (-.18, -.38, .86)], feet=[(-.04, .15, 0), (.37, -.15, 0)]),
    # back: both shoes stay where they are, he sinks into the knees and bends towards his brother; the step itself belongs to "line"
    v1_lean=r3a_p(X(3), -20, 3.02, r3a_L, r3a_R, top(3), .86, [(.10, .48, 1.02), (.06, -.46, .94)], lean=.16, yaw=-1.10, nod=.24, lx=-.9, lz=-.8),
    # line: the far shoe comes down beside the near one
    v1_both=r3a_p(2.80, -34, 2.72, 2.79, r3a_LOW, top(2), .93, [(.14, .50, .98), (.06, -.50, .96)], lean=.06, yaw=-.8, nod=.26, lx=-.9, lz=-.8),
    # shut: his head stays behind the bars and between two of them, each arm goes through its own gap
    v1_strain=P(hip=(-.03, 0, .88), lean=.20, side=-.03, hands=[(.60, .52, 1.16), (.56, -.54, 1.16)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.10),
    v1_brace=P(hip=(-.02, 0, .84), lean=.26, side=.05, hands=[(.62, .53, 1.12), (.58, -.55, 1.12)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.12),
    v1_thrown=P(hip=(-.24, 0, .94), lean=-.18, side=.05, hands=[(.42, .54, 1.30), (.40, -.56, 1.28)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=.04),
    v1_shaken=P(hip=(-.18, 0, .92), lean=-.11, side=-.03, hands=[(.44, .52, 1.22), (.42, -.54, 1.22)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.08))
FAST_14_ = {"v1_thrown"}
SHOTS = [
    sh(0, "start", push(frm((1.25, -.3, 1.60), 32, 7.1, .45), (1.25, -.3, 1.60), 48, "you and him in one picture: your step takes you away from him", to=(frm((1.40, -.3, 1.64), 31, 7.6, .45), (1.40, -.3, 1.64)), t=(.04, .75), _n="pull"),
       dict(You=[(0, "b1_foot", X(0), YY, -40), (.01, "b1_land", X(0), YY, -40, .08), (.16, "b1_up", X(1), YY, -42, .34), (.60, "b1_recoil", X(1), YY, -42, .16), (.90, "b1_toward", X(1), YY, -44, .32)],
            Bro=bro((.06, "b1_lifted", .20), (.52, "b1_low", .26), (.95, "reachL", .28), pose="b1_low")),
       W([(0, .38), (.17, .64), (.36, .53), (.54, .575), (.72, .56)], b1_ring(-.07, .42, .45, .30), b1_ring(.08, .60, .56, .80, .10, 27), b1_ring(.10, .60, .68, .85, .06, 23), b1_drops(-.06, (.0, -.45, .42), 34, .62, .06), b1_drops(.10, (-.1, -.40, .58), 18, .45, .05)),
       hit=[.07], hitk=.95, face=dict(You=[(0, "shocked"), (.62, "scared")], Bro="shocked"), eyes=dict(Bro=[(0, "You")]), cheat=False, focus="You", fstop=9),
    sh(("s1", "So", -.05), "jump", look((.11, 0, 1.10), 24, 3.2, 54, "we go to the one who pays for your step", by=.10),
       dict(Bro=r1a_bro((.14, "r1a_feel", .24), (.56, "r1a_flinch", .16), (.90, "r1a_reach", .28))),
       b1_W([(0, .56), (.30, .53), (.62, .60), (.95, .55), (1.3, .56)], [dict(t=0, frm=(0, -1.75), dir=90, speed=3., h=.11, length=.5, wide=3.2, dur=.75, grow=.15)], b1_drops(.54, (-.02, -.20, .60), 24, .40)),
       face=dict(Bro=[(0, "shocked"), (.24, "worried"), (.58, "scared")]), eyes=dict(Bro=[(0, b1_YOU), (.14, (.1, -.6, .5)), (.88, b1_YOU)]), focus="Bro"),
    sh(("s2", "Your", -.05), "trap", still_((.13, 0, .94), 21, 4.15, 50, "a still picture: only he and the gate fight, so we feel every blow"),
       dict(Bro=bro((.14, "b1_wind", .22), (.40, "b1_ram", .12), (.60, "b1_bounce", .22), (.92, "b1_wind", .24), (1.22, "b1_ram2", .13), (1.55, "b1_strain", .35), pose="gateback")),
       b1_W([(0, .56), (.45, .56), (.60, .585), (.85, .55), (1.25, .555), (1.42, .60), (1.75, .55), (2.1, .56)], [dict(t=1.30, frm=(0, -.15), dir=-90, speed=2.3, h=.055, length=.22, wide=1.6, dur=.12, grow=.12)],
            b1_drops(.49, (-.35, -.25, .57), 10, .42, .04), b1_drops(.50, (.35, -.25, .57), 10, .42, .04), b1_drops(1.32, (-.40, -.35, .57), 16, .52), b1_drops(1.33, (.45, -.40, .57), 18, .52)),
       parts=G_((0, 0), (.47, 0), (.53, .018), (.62, 0), (1.29, 0), (1.42, .15), (1.60, .105), (1.9, .125), (2.15, .12)), hit=[.50, 1.33], hitk=.7,
       face=dict(Bro=[(0, "scared"), (.74, "worried"), (("s2", "trapped", 0), "scared")]), focus="Bro"),
    sh(("s2", "The", -.05), "shut", look((.02, -.05, .98), -30, 3.3, 48, "from the other side and just over the water: we see the wave come and press the gate shut", up=-.06, by=.10),
       dict(Bro=[(0, "v1_strain", .07, .27, -92), (.40, "v1_brace", .07, .27, -92, .34), (1.28, "v1_thrown", .07, .27, -92, .12), (1.50, "v1_shaken", .07, .27, -92, .30)]),
       b2_W([(0, .56), (.9, .54), (1.28, .60), (1.6, .55), (1.9, .56)], [dict(t=.42, frm=(0, -2.6), dir=90, speed=2.8, h=.13, length=.45, wide=3.0, dur=.95, grow=.25)],
            b2_drops(1.28, (-.40, -.30, .60), 20, .50), b2_drops(1.29, (.45, -.30, .60), 20, .50)),
       parts=G_((0, .12), (.40, .13), (.80, .075), (1.0, .10), (1.18, .095), (1.28, 0), (1.36, .018), (1.44, 0)), hit=[1.28], hitk=.8,
       face=dict(Bro=[(0, "scared"), (.45, "worried"), (1.30, "shocked"), (1.75, "scared")]), eyes=dict(Bro=[(0, (.2, -1.6, .6)), (1.5, b2_you)]), focus="Bro"),
    sh(("s3", "Three", -.05), "goal", push((.72, -4.45, 2.45), (3.02, -.55, 2.60), 31, "over your shoulder: what you see and want", by=.07),
       dict(You=[(0, "b2_steps", X(1), YY, 20), (.12, "b2_see", X(1), YY, 18, .46), (.78, "b2_go", X(1), YY, 12, .38)]), W(sea(1)), face=dict(You="hopeful"), focus="You", fstop=11),
    sh(("s3", "bell", -.08), "bell", crane((3.05, -4.9, 2.10), (4.46, -.6, 2.95), ((3.05, -4.6, 2.40), (4.40, -.6, 3.46)), 46, "the look climbs up the rope to the way out", late=.05),
       {}, W(sea(1)), parts=dict(bell=[(0, .10), (.22, .34), (.50, -.26), (.80, .14)]), focus=(3.9, -.6, 3.8), fstop=9),
    sh(("s3", "rescue", -.05), "two", look((1.56, -.3, 1.98), 31, 7.7, 48, "you step to the goal and he sinks deeper behind you", up=.45, by=.05),
       dict(You=[(0, "lookup", X(1), YY, -14), (.06, "liftR", X(1), YY, -14, .16), (.22, "stepR", X(1), YY, -14, .12), (.38, "lookup", X(2), YY, -10, .36)],
            Bro=bro((.40, "chinup", .16), (.62, "reachL", .22), pose="bars")),
       W(UP(2, .32), b2_ring(.36, sea(2) + .02, .52, .55), b2_drops(.36, (-.05, -.40, sea(2)), 24, .45)),
       face=dict(You="determined", Bro=[(0, "scared"), (.42, "shocked")]), eyes=dict(Bro=[(0, "You")]), focus="You", fstop=9),
    sh(("s4", "But", -.05), "slip", push(frm((2.52, -.6, 2.10), 8, 4.7, .3), (2.52, -.6, 2.10), 48, "the picture drops with you, so we lose the step too", to=(frm((2.31, -.6, 1.84), 8, 4.75, .3), (2.31, -.6, 1.84)), t=(.50, .82), ease=(.35, .5)),
       dict(You=[(0, "lookup", X(2), YY, -10), (.10, "liftR", X(2), YY, -10, .26), (.48, "b3_slide", X(2), YY, -18, .18), (.72, "b3_land", b3_x1, YY, -30, .24), (1.10, "b3_catch", b3_x1, YY, -32, .28)]),
       W([(0, sea(2)), (.98, sea(2)), (1.45, .80)], dict(k="debris", t=.54, at=(2.52, -.98, 1.42), n=7, power=.28, size=.045, dur=.7, cols=["#c9b7a4", "#8f8078"])), wet=sea(2), hit=[.94], hitk=.6,
       face=dict(You=[(0, "determined"), (("s4", "slip", 0), "shocked")]), eyes=dict(You=[(0, (3.7, -2.7, 2.9)), (.90, (2.48, -1.5, 1.2))]), focus="You"),
    sh(("s4", "one", .0), "drop", still_((.54, 0, .98), 18, 4.55, 50, "a still picture: only the water moves, and only he and we see it", up=.25),
       dict(Bro=[(0, "b3_bars", BX, BY, -76), (.34, "b3_jolt", BX, BY, -76, .16), (.68, "b3_see", BX, BY, -70, .30)]),
       W([(0, .80), (.14, .79), (.46, sea(1) - .03), (.72, sea(1))]), wet=sea(2),
       face=dict(Bro=[(0, "scared"), (.42, "shocked")]), eyes=dict(Bro=[(0, b3_you), (.28, (.1, -.6, .56)), (.66, b3_line)]), focus="Bro"),
    sh(("s5", "Come", -.10), "shout", look((.13, 0, 1.12), 23, 3.45, 54, "nearer: he has something to say to us", by=.14),
       dict(Bro=[(0, "r2a_see", BX, r2a_Y, -88), (.07, "r2a_wind", BX, r2a_Y, -90, .13), (.21, "r2a_shout", BX, r2a_Y, -90, .20), (.56, "r2a_down", BX, r2a_Y, -90, .16), (.80, "r2a_shout", BX, r2a_Y, -90, .20)]),
       W(sea(1)), wet=sea(2), face=dict(Bro=[(0, "shocked"), (("s5", "Come", .02), "cry")]), eyes=dict(Bro=[(0, b3_line), (.06, b3_you)]), focus="Bro"),
    sh(("s5", "shouts", .10), "hear", look((2.20, -.8, 2.42), 6, 3.4, 52, "his voice reaches you, we wait for your face", up=.12, by=.10), dict(You=[(0, "b4_catch", X(1), YY, -30), (.16, "b4_flinch", X(1), YY, -32, .16), (.40, "b4_heard", X(1), YY, -37, .34), (.95, "b4_heavy", X(1), YY, -37, .50)]), W(sea(1)), wet=sea(2), face=dict(You=[(0, "shocked"), (.34, "worried"), (1.0, "sad")]), cheat=False, focus="You"),
    sh(("s6", "He", -.05), "think", still_((1.855, -1.10, 2.10), 32, 4.3, 40, "still, both in one picture: you read him wrong", up=.55), dict(You=[(0, "b4_heavy", X(1), YY, -37), (.12, "b4_stay", X(1), YY, -36, .28), (.98, "b4_go", X(1), YY, -14, .36)], Bro=bro((.22, "b4_call1", .22), (.55, "b4_call2", .20), (.88, "b4_call1", .22), (1.18, "b4_call2", .20), pose="shoutL")), W(sea(1)), wet=sea(2), gest=dict(You=[(.16, "shake")]), face=dict(You=[(0, "sad"), (1.10, "determined")], Bro="shocked"), eyes=dict(Bro=[(0, "You")]), cheat=False, focus="You", fstop=9),
    sh(("s6", "So", -.05), "climb", pull(frm((1.89, -1.03, 2.02), 28, 4.5, -.75), (1.89, -1.03, 2.02), 34, "we go up with you and he gets smaller", by=.12), dict(You=[(0, "b4_go", X(1), YY, -14), (.06, "b4_coil", X(1), YY, -8, .24), (.36, "v2_drive", X(1), YY, -4, .26), (.66, "v2_stamp", X(1), YY, -4, .18), (.92, "v1_press", X(1), YY, -4, .72)], Bro=bro((.20, "b4_call1", .22), (.52, "b4_call2", .20), (.94, "chinup", .16), (1.22, "reachL", .24), pose="b4_call2")), W(UP(2, .82), b2_ring(.86, sea(2) + .02, .52, .55), b2_drops(.86, (-.05, -.40, sea(2)), 24, .45)), hit=[.84], hitk=.5, wet=sea(2), face=dict(You="determined", Bro="shocked"), eyes=dict(Bro=[(0, "You")]), focus="You", fstop=9),
    sh(("s7", "Two", -.05), "steptwo", still_((2.62, -.85, 1.42), 24, 3.3, 50, "still and low: the second shoe comes up at once and the water is already right under it", up=.16),
       dict(You=[(0, "v1_press", X(1), YY, -4), (.01, "r1a_on2", X(2), YY, -4, .32), (.62, "r1a_on3", X(2), YY, -4, .36)]),
       # the splash belongs to the water: it laps up along the wall under the shoe, not out of the trousers
       W([(0, sea(2) - .02), (.25, sea(2) - .03), (.42, sea(2) + .05), (.66, sea(2) - .01), (.86, sea(2))],b1_drops(.29, (2.30, -1.46, .80), 16, .42, .05), b1_drops(.31, (2.78, -1.46, .80), 18, .46, .05)),
       wet=sea(2), hit=[.25], hitk=.5, look=("gold", "late", .15, .95), face=dict(You="determined"), focus=(2.74, -.95, 1.45), fstop=5.6),
    sh(("s7", "The", -.05), "chest", push(frm((.36, 0, 1.12), 22, 3.9, .16), (.36, 0, 1.12), 52, "first the wet line goes under, then we are with him", to=(frm((-.04, 0, 1.14), 20, 2.45, .16), (-.04, 0, 1.14))), dict(Bro=bro((.17, "b5_high", .20), (.80, "b5_chin", .34), pose="b5_low")), W(UP(2, .10), *b5_foam(.18, 2)), wet=sea(2), look="late", shiver=dict(Bro=.006), face=dict(Bro=[(0, "worried"), (.20, "shocked"), (.80, "scared")]), eyes=dict(Bro=[(0, (2.7, -.6, 3.0)), (.18, (.1, -.9, .6)), (.76, None)]), focus="Bro"),
    sh(("s8", "One", -.05), "last", push((4.55, -3.9, 4.0), (2.78, -.96, 2.90), 24.5, "from the bell down: rope, hand, you and far below him", by=.05), dict(You=[(0, "r3a_step", r3a_X0, YY, -6), (.06, "r3a_stand", X(3), YY, -8, .32), (.44, "r3a_reach", X(3), YY, -8, .34), (.84, "r3a_strain", X(3), YY, -8, .24)], Bro=bro((.98, "b5_chin", .30), pose="b5_arm")), W(UP(3, .22), *b5_foam(.30, 3, .7, .06, 50)), wet=sea(3), look="late", face=dict(You="determined", Bro="scared"), eyes=dict(You=[(0, (3.86, -1.4, 3.0))], Bro=[(0, "You")]), focus="You", fstop=11),
    sh(("s8", "It's", -.05), "neck", still_((-.05, .10, 1.27), 14, 2.95, 54, "the picture holds its breath with him: only the water moves", up=.15), dict(Bro=[(0, "r2a_float", *r1b_BRO, -80), (.42, "r2a_floatup", *r1b_BRO, -78, .30)]), W([(0, sea(3)), (.28, sea(3) - .015), (.58, sea(3) + .04), (.95, sea(3) + .005), (1.35, sea(3) + .025)]), z=dict(Bro=.045), wet=sea(3), look="late", shiver=dict(Bro=.006), face=dict(Bro=[(0, "scared"), (.50, "worried")]), eyes=dict(Bro=[(0, (.1, -1.2, .9)), (.38, None)]), focus="Bro", fstop=4.5),
    sh(("s9", "You", -.05), "back", push(frm((3.06, -.7, 2.52), 6, 5.0, .3), (3.06, -.7, 2.52), 48, "we sink with you: you forget the bell and bend towards him", to=(frm((2.90, -.7, 2.34), 6, 4.8, .3), (2.90, -.7, 2.34)), t=(.50, 1.)), dict(You=[(0, "r3a_letgo", X(3), YY, -14), (.10, "r3a_look", X(3), YY, -20, .34), (.62, "v1_lean", X(3), YY, -20, .45)]), W(sea(3)), wet=sea(3), look="late", face=dict(You=[(0, "determined"), (.34, "worried")]), cheat=False, focus="You"),
    sh(("s9", "He", -.05), "notreach", crane((2.45, -3.30, 2.95), (.36, 0, 1.06), ((2.25, -3.05, 2.60), (.42, 0, 1.04)), 46, "from your height down to him: we look again, longer, and the wet line comes into the picture"), dict(Bro=bro((1.12, "b6_swing", .45, -88), pose="b6_reach")), W([(0, sea(3) - .07), (.20, sea(2) - .03), (.44, sea(2))]), wet=sea(3), look="late", face=dict(Bro=[(0, "scared"), (1.0, "worried")]), eyes=dict(Bro=[(0, b6_YOU), (1.0, b6_LINE)]), focus="Bro"),
    sh(("s9", "He's", -.05), "point", push(frm((.58, -.05, 1.14), -2, 4.9, .3), (.58, -.05, 1.14), 52, "face, arm and the marked wet line in one row, and we lean the way he points", to=(frm((.68, -.05, 1.12), -2, 4.6, .3), (.68, -.05, 1.12)), t=(.45, 1.)), dict(Bro=[(0, "b6_swing", BX, .46, -88), (.02, "r3a_point", BX, .46, -88, .26), (.42, "r3a_cock", BX, .46, -88, .16), (.60, "r3a_jab", BX, .46, -88, .16)]), W(sea(2)), wet=sea(3), look="late", face=dict(Bro=[(0, "worried"), (.58, "shocked")]), eyes=dict(Bro=[(0, b6_LINE), (.42, (1.5, -3.2, 2.3))]), focus="Bro"),
    sh(("s10", "The", -.05), "line", crane(frm((2.60, -.9, 1.40), 16, 3.6, .24), (2.60, -.9, 1.40), (frm((2.56, -.9, 1.26), 16, 3.4, .24), (2.56, -.9, 1.26)), 48, "cause and effect in one picture: your shoe comes down and the water falls away under it", late=.05), dict(You=[(0, "r3a_look", X(3), YY, -20), (.01, "r3a_down", r3a_X1, YY, -26, .32), (.48, "v1_both", 2.80, YY, -34, .32)]), W([(0, sea(3)), (.30, sea(3)), (.60, sea(2) - .03), (.82, sea(2))]), wet=sea(3), look="late", hit=[.32], hitk=.4, face=dict(You="worried"), cheat=False, focus=(2.6, -1.0, 1.35), fstop=9),
    sh(("s10", "when", -.05), "know", orbit((X(2) - .06, YY, 2.91), "the world turns a little while you understand", -24, 2, r=2.75, h=2.91, z=(.10, .02), lens=56), dict(You=[(0, "b7_foot", X(2) - .06, YY, -66), (.14, "b7_line", X(2) - .06, YY, -64, .28), (.48, "b7_got", X(2) - .06, YY, -60, .20)]), W(sea(2)), wet=sea(3), look="late", face=dict(You=[(0, "worried"), (("s10", "did", 0), "shocked")]), cheat=False, focus="You", fstop=4.5),
    sh(("s11", "The", -.05), "choose", push(frm((1.98, -.4, 3.0), 14, 9.6, -.3), (1.98, -.4, 3.0), 41, "both ends of the stairs in one picture, and it closes in on you while you choose", to=(frm((1.96, -.4, 2.72), 14, 9.0, -.2), (1.96, -.4, 2.72))), dict(You=[(0, "r1c_bell", X(2), YY, -22), (.42, "r1c_him", X(2), YY, -34, .30), (1.20, "lookup", X(2), YY, -20, .42)], Bro=bro((.30, "b7_point", .24), (.70, "b4_call2", .22), (1.06, "b7_point", .22), pose="bars")), W(sea(2)), wet=sea(3), look=("late", "gold", .20, 1.50), face=dict(You=[(0, "worried"), (("s11", "away", 0), "sad")], Bro="hopeful"), eyes=dict(Bro=[(0, "You")]), focus="You", fstop=16),
    sh(("s11", "But", -.05), "turnaway", push((.25, -4.15, 1.45), (3.00, -.55, 2.62), 37, "from the water up at you: you turn to us and to it", by=.08), dict(You=[(0, "lookup", X(2), YY, 4), (.08, "b7_wind", X(2), YY, -4, .22), (.32, "b7_set", X(2), YY, -165, .46)]), W(sea(2)), wet=sea(3), face=dict(You=[(0, "sad"), (.76, "determined")]), focus="You", fstop=9),
    sh(("s11", ">", .12), "hang", look((2.47, -.7, 1.52), -34, 3.15, 46, "only the shoe, the edge and the water: will it work?", up=.12, by=.08), dict(You=[(0, "b8_set", X(2), YY, -165), (.08, "r2a_edge", X(2), YY, -168, .28), (.44, "r2a_peer", X(2), YY, -168, .34), (.84, "b8_low", X(2), YY, -168, .34)]), W(sea(2)), wet=sea(3), face=dict(You=[(0, "determined"), (.35, "scared")]), focus="You"),
    sh(("s12", "You", -.05), "down", pull((-.05, -3.5, 1.50), (2.42, -.6, 1.94), 38, "backwards in front of your feet, the water between us", by=.05), dict(You=[(0, "b8_low", X(2), YY, -168), (.04, "r1d_dn", X(2) - .285 * TREAD, YY, -166, .20), (.18, "b8_wow", X(1), YY, -165, .306)]), W(DOWN(1, .22)), wet=sea(3), lines=[sea(2)], face=dict(You=[(0, "scared"), (.46, "shocked")]), focus="You", fstop=9),
    sh(("s12", "straight", .20), "water", push(frm((1.98, -.7, 1.00), -16, 3.3, .16), (1.98, -.7, 1.00), 46, "low beside your shoes, nearly still: you go down through the picture and the water runs from you", to=(frm((1.94, -.7, .95), -16, 3.25, .17), (1.94, -.7, .95)), t=(.15, .95)), dict(You=[(0, "b8_wow", X(1), YY, -165), (.08, "r3b_wa", 2.20, YY, -168, .30), (.40, "r3b_wb", 2.04, YY, -168, .28), (.68, "r3b_wc", 1.91, YY, -168, .30)]), W(DOWN(0, .58)), wet=sea(3), lines=[sea(2), sea(1)], face=dict(You="hopeful"), focus=(1.8, -.9, .9), fstop=9),
    sh(("s12", ">", .02), "drain", crane((.80, -5.0, 1.45), (.52, -.1, 1.12), ((.80, -5.0, 1.20), (.52, -.1, .90)), 48, "the look sinks with the water: knees, feet, stone, he comes free", t=(.10, .75)),
       dict(Bro=[(0, "b9_down", 0, BY, -84), (.24, "b9_light", 0, BY, -84, .24), (.56, "b9_other", 0, BY, -84, .24), (.92, "b9_up", 0, BY, -72, .28)],
            You=[(0, "r2b_db", 1.65, YY, -166), (.04, "r2b_dc", 1.48, YY, -166, .28), (.36, "r2b_dd", 1.44, YY, -164, .27), (.58, "r2b_de", 1.21, YY, -164, .28), (.93, "r2b_df", 1.07, YY, -160, .28)]),
       W([(0, sea(0)), (.18, sea(0)), (.44, sea(-1) - .02), (.60, sea(-1)), (.72, sea(-1)), (1.02, sea(-2) - .02), (1.2, sea(-2))], b9_drops(.16, (-.25, -.5, .12)), b9_drops(.18, (.45, -.6, .12))),
       wet=sea(3), lines=b9_LINES, face=dict(Bro=[(0, "scared"), (.60, "hopeful")], You="hopeful"), eyes=dict(You=[(1.02, "Bro")], Bro=[(.90, "You")]), focus="Bro", fstop=9),
    sh(("s12", ">", 1.42), "open", still_((.55, -.45, 1.50), -3, 7.8, 44, "a wide breath: he leans on the gate, it gives way, and the whole way out lies in the picture", up=.45),
       dict(You=[(0, "b9_watch", X(-2), YY, -160), (.14, "r1e_awe", 1.14, YY, -176, .28), (.54, "r3b_oa", .96, YY, -168, .30), (.84, "r3b_ob", .76, YY, -166, .28), (1.12, "r1e_wait", .58, YY, -164, .30)],
            Bro=[(0, "b9_back", 0, BY + .06, -80), (.08, "r3b_push", 0, BY + .06, -88, .27), (.36, "r3b_send", 0, BY + .06, -88, .27), (.80, "b9_free", -.28, -.16, -62, .34)]),   # one quick stride: two short ones slid, a slow one stretched the leg
       W(DOWN(-3, .94)), wet=sea(3), lines=b9_LINES, parts=G_((0, 0), (.22, 0), (.32, .03), (.40, .04), (.90, .97), (1.02, 1.03), (1.18, .99), (1.35, 1)),
       face=dict(You=[(0, "hopeful"), (.34, "shocked"), (.96, "hopeful")], Bro=[(0, "hopeful"), (.52, "happy")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, (.5, -.3, .9)), (.42, (-1.2, -1.2, .8)), (.92, "You")]), focus="Bro", fstop=9),
    sh(("s13", "He", -.05), "out", push(frm((.02, -.2, 1.06), 4, 3.9, .16), (.02, -.2, 1.06), 46, "near him: we go along with his steps until his hand lies in yours", to=(frm((.0, -.8, 1.16), 14, 3.3, .20), (.0, -.8, 1.16)), t=(.05, .60), _n="travel"),
       dict(You=[(0, "r1e_wait", .58, YY, -164), (.30, "r1e_watch", .58, YY, -166, .34), (.98, "r2c_offer", .58, YY, -168, .30)],
            # he walks straight, sets both feet, and turns to you in two small steps: no foot has to swing far while it is low
            Bro=[(0, "b9_free", -.28, -.16, -62), (.10, "b9_free", -.46, YY, -100, .82), (.92, "b9_free", -.46, YY, -62, .30), (1.26, "r2c_lift", -.46, YY, -24, .20), (1.46, "r2c_hold", -.46, YY, -24, .24)]),
       W(sea(-3)), wet=sea(3), lines=b9_LINES, parts=G_(1),
       face=dict(You=[(0, "hopeful"), (1.36, "relieved")], Bro=[(0, "happy"), (1.42, "grin")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, "You")]), gest=dict(You=[(1.50, "nod")]), focus="You", fstop=9),
    sh(("s13", "telling", -.35), "end", pull(frm((.22, -.7, 1.42), 6, 6.0, .25), (.22, -.7, 1.42), 44, "the two of them stay the picture, and the dry stairs beside them come into it", to=(frm((.36, -.6, 1.50), 6, 7.2, .28), (.36, -.6, 1.50), 42), t=(.24, 1.), ease=(.45, .5)),
       dict(You=[(0, "r2c_offer", .58, YY, -168), (.12, "r3b_laugh", .47, YY, -168, .32), (.86, "r3b_bow", .47, YY, -168, .32), (1.42, "r3b_laugh", .47, YY, -168, .34), (1.90, "r3b_bow", .47, YY, -168, .34)],
            Bro=[(0, "r2c_hold", -.46, YY, -24), (.10, "r3b_yay", -.56, YY, -28, .32), (.86, "r3b_glad", -.56, YY, -28, .32), (1.42, "r3b_yay", -.56, YY, -28, .34), (1.90, "r3b_glad", -.56, YY, -28, .34)]),
       W(sea(-3)), wet=sea(3), lines=[sea(2), sea(1), sea(0)], parts=G_(1), face=dict(You=[(0, "relieved"), (.40, "happy")], Bro=[(0, "grin"), (.44, "laugh"), (1.05, "happy")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, "You")]), focus="You", fstop=11),
]
import run_arms; run_arms.on(globals())
import motion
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
    motion.FAST |= set(FAST_2_)
_poses_3 = poses
def poses():
    _poses_3()
    motion.relax(POSES_3_); PO.update(POSES_3_)
_poses_4 = poses
def poses():
    _poses_4()
    motion.relax(POSES_4_); PO.update(POSES_4_)
    motion.FAST |= set(FAST_4_)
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
    motion.FAST |= set(FAST_7_)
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
    motion.FAST |= set(FAST_14_)
