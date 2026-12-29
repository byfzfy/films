"""Part b5: the scenes bees, toe, bike, ball, roll. Everything in ../shots.py can be used here as it is. New names begin with b5_ . See studio/tools/parts.py."""
import math
import motion
from storykit import P, PO, sym
from cinema import *
def b5_keys(f, t0, t1): return [(round(t0 + j / 30, 4), tuple(round(q, 4) for q in f(t0 + j / 30))) for j in range(int(round((t1 - t0) * 30)) + 1)]      # a thing follows an exact path, one key for every tick
def b5_line(K, t):
    """straight from key to key"""
    if t <= K[0][0]: return K[0][1]
    for a, b in zip(K, K[1:]):
        if t <= b[0]: u = (t - a[0]) / (b[0] - a[0]); return tuple(p + (q - p) * u for p, q in zip(a[1], b[1]))
    return K[-1][1]
# ---- bees that fly around him: tiny yellow and brown things on restless loops, never nearer than his head is thick
def b5_bee(i):
    a0, w, r, z, h = 2.4 * i, (3.1, -3.8, 2.6, -2.9, 4.2)[i % 5], .29 + .05 * (i % 4), .90 + .075 * (i % 7), .05 + .02 * (i % 3)
    def f(t): a = a0 + w * t + .5 * math.sin(3.3 * t + i); q = r + .05 * math.sin(7 * t + 2 * i); return (q * math.cos(a), .5 + q * math.sin(a), z + h * math.sin(5.1 * t + i) + .014 * math.sin(23 * t + i), 0, 20 * math.sin(9 * t), math.degrees(a) + 90)
    return b5_keys(f, 0, 2.0)
# ---- the bicycle: rides evenly, the front wheel stops in the hedge, the back wheel goes up and falls down again
b5_V, b5_HIT, b5_BX = 2.75, .56, 2.46
def b5_bx(t): return b5_BX + b5_V * (t - b5_HIT)
def b5_bike(t):
    if t <= b5_HIT: return (b5_bx(t), b5_RY, 0, 0, 0, 0)
    u = t - b5_HIT; px = b5_BX + .336 + .17 * (1 - math.exp(-u * 16)); d = 34 * math.sin(math.pi * u / .50) if u < .50 else 7 * math.sin(math.pi * (u - .50) / .20) if u < .70 else 0; a = math.radians(d); s = ss((u - .72) / .42) + (.10 * math.exp(-(u - 1.14) * 9) * math.sin((u - 1.14) * 24) if u > 1.14 else 0); return (px - .336 * math.cos(a), b5_RY + .04 * s, .336 * math.sin(a), -20 * s, d, 5 * s)      # then it leans over to the left, so the hole is free to see
def b5_bars(): return [(round(j / 15 - .2, 3), round(j / 15 - .2 + (.11 if j < 9 else .05), 3), h, (b5_bx(j / 15 - .2 + .02) + .216, b5_RY + y, .635)) for j in range(10) for h, y in (("L", .148), ("R", -.148))]
b5_RY = .64                                                              # he rides a little to the left of the hole, so the bicycle never stands in front of it
b5_TOP = [dict(k="shards", t=.70, at=(x, .02 + .062 * i, 1.24 + .03 * (i % 2)), n=9, size=1.15, col=("#3d6c2e", "#335e27", "#457636")[i % 3], v=(0, 0, .02), floor=1.225 + .03 * (i % 2)) for i in range(7) for x in (3.06, 3.16, 3.28)]      # leaves over his head: the hole gets a closed top
# ---- the ball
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
b5_EL = [(-.05, .12, -1.), (-.25, -.55, -.8)]                            # the stroking arm: elbow down before the chest, so the forearm does not stick out behind the neck
b5_TOE = [(-.16, .12, 0), (.515, .087, .02)]
POSES = dict(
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
BUSY = {"b5_bite", "b5_chew", "b5_str0", "b5_str1", "b5_note0", "b5_note1", "b5_flinch", "b5_shrug", "b5_peek", "b5_peek1", "b5_peek2", "b5_stare", "b5_brr", "b5_hair"}
SHOTS = [
    sh(word("s10", None, -.1), "bees", "garden", push((.72, -1.42, 1.16), (-.10, .5, 1.12), 40, "near enough to see that his second scarf is alive, and he eats an apple", by=.12), dict(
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
    sh(word("s11", None, -.1), "ball", "gymhall", push((-.05, -2.85, 1.02), (-.28, .1, .82), 38, "the hall holds its breath, he does not even blink", by=.08), dict(
        YK=[st("b5_still", .75, 0, 180), (1.12, "b5_stilldown", .75, 0, 180, .4)], A=[(-1, "k_throw0", -1.85, 0, 0), (-.16, "k_throw1", -1.85, 0, 0, .18), (.42, "b5_stare", -1.85, 0, 0, .35)], B=[st("b5_wait", 1.75, 1.1, 180), (.24, "b5_brr", 1.75, 1.1, 180, .16), (1.0, "b5_wait", 1.75, 1.1, 180, .4)]), scale=dict(A=.68, B=.68),
        lay=dict(dodgeball=b5_keys(b5_hitball, 0, 1.7)), hit=[.30], hitk=.45, fx=[dict(k="star", t=.29, at=(.56, -.05, 1.15), size=.55), dict(k="dust", t=1.08, at=(.35, 0, .02), n=6, size=.45)]),
    sh(word("s11", "The", -.1), "roll", "gymhall", push((-1.35, -3.15, 1.20), (.95, .15, .66), 34, "even the ball wants to leave, and the camera leans after it like the three of them", to=((-.85, -2.85, 1.10), (2.05, .12, .68), 35), t=(.05, .80)), dict(
        YK=[st("b5_stilldown", .75, 0, 180), (.30, "b5_still", .75, 0, -110, .45), (.95, "b5_still", .75, 0, -12, .45)], A=[st("b5_stare", -1.45, .45, 0), (.35, "b5_wait", -.25, .80, 0, 1.25), (2.35, "b5_hair", -.25, .80, 0, .45)], B=[st("b5_wait", 1.95, 1.2, 180), (.70, "b5_wait", 2.20, 1.15, -95, .45), (1.35, "b5_wait", 2.35, 1.15, -15, .45)]), scale=dict(A=.68, B=.68),
        lay=dict(dodgeball=b5_keys(b5_roll, 0, 4.4)), eyes=dict(YK=b5_look(), A=b5_look(), B=b5_look())),
]
