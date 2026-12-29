"""Part b9: the scenes shut, frost, pass, tie, duck. Everything in ../shots.py can be used here as it is. New names begin with b9_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def b9_beside(who, v, keys, stop, why, hand=.35):
    """runs along with somebody of even speed v, then lets them go. keys=[(second, position, target, lens)] count from the ground under them; stop=(second, how long): the camera runs out and stands"""
    def f(c, t):
        a, d = stop; x, y, z, k = c["where"](who, min(t, a)); u = clamp((t - a) / d); x += v * d * (u - u * u / 2) if t > a else 0.
        i = max(j for j, q in enumerate(keys) if q[0] <= t or j == 0); p = keys[i]; q = keys[min(i + 1, len(keys) - 1)]; e = ss((t - p[0]) / max(q[0] - p[0], 1e-3)); o = Vector((x, y, z))
        return o + Vector(p[1]).lerp(Vector(q[1]), e), o + Vector(p[2]).lerp(Vector(q[2]), e), mix(p[3], q[3], e), 0.
    return dict(move="track", why=why, fn=f, hand=hand)
b9_FAR = (-20., -8.)      # a second duck stands there, out of every picture: the one we see hangs on it, so it can lean and tilt
def b9_dk(x, y, deg, roll=0., nose=0.): return ("duck2", TR((x - b9_FAR[0], y - b9_FAR[1], .008 + .05 * abs(roll))) @ RZ(math.radians(deg)) @ RX(roll) @ RY(nose))
b9_ICE = [dict(k="snow", n=45, box=(6, 1.8, 5)), dict(k="motes", n=70, col="#ffffff")]      # frost that glitters in the air
POSES = dict(
    # pass: he changes how he runs without stopping. A run shows the pose of the key BEFORE it, and the feet of a key stand exactly where the last two steps before it land (step .875, 1.167, .794 m), otherwise they slide
    # b9_over: a neck that is allowed to look far over the right shoulder; until he does, eyes= holds the head straight with a far point on the left
    b9_over=Q("hunch", lean=.24, yaw=-3.2),
    b9_try=P_(hip=(0, 0, .885), lean=.26, curl=.1, nod=-.26, feet=two((0, .055, 0), (-.875, -.055, 0))), b9_run1=P_(hip=(-.04, 0, .85), lean=.38, curl=1.2, nod=.26, feet=two((0, .055, 0), (-1.1667, -.055, 0))), b9_drop=P_(hip=(-.10, 0, .84), lean=.55, curl=1., nod=.20, hands=sym(.16, .18, .64), feet=two((0, .055, 0), (-.79375, -.055, 0))),
    b9_spent=P_(hip=(-.20, 0, .76), lean=.98, curl=.7, nod=-.30, hands=sym(.13, .17, .52), feet=A.APART), b9_spent2=P_(hip=(-.18, 0, .785), lean=.84, curl=.3, nod=-.34, hands=sym(.13, .17, .54), feet=A.APART),
    # duck: hip .49 and not .50, because motion.relax() would lay the hands of everybody who sits (.50 to .60) on the knees
    b9_lace0=P_(**{**_KNE, "hip": (-.05, 0, .49)}, lean=.68, curl=.8, nod=.12, hands=two((.35, .17, .23), (.35, .05, .23))),
    b9_lace1=P_(**{**_KNE, "hip": (-.05, 0, .49)}, lean=.58, curl=.7, nod=.10, hands=two((.36, .29, .34), (.36, -.07, .34))),
    b9_caught=P_(**{**_KNE, "hip": (-.05, 0, .49)}, lean=.48, curl=.5, nod=-.05, hands=two((.34, .18, .30), (.34, .04, .30))))
SHOTS = [
    sh(sec(126.3), "shut", "stairs", push((5.5, -.60, 1.35), (2.6, .05, 1.18), 38, "he passes us, and we go to the door until nothing is left of the talk but wood", to=((3.68, -.28, 1.28), (2.93, -.255, 1.25), 48), t=(.42, .93)), dict(Y=[(-1, "stand", 2.40, -.25, 0), (.05, "e_scarfup", 2.40, -.25, 0, .32), (.65, "hunch", 6.25, .85, 12, 2.1)], S=[(-1, "e_blanketarm", 1.25, .60, -8)]), leaf=[(0, 1), (1.45, 1), (2.0, 0)], hit=[2.0], hitk=.4, feet=NEW, belt=dict(Y=1), smile=dict(S=.5), hold=dict(blanket=[(0, ("S", "hangR", TR((-.10, 0, .02))))]), eyes=dict(S=[(0, "Y")]), fx=[breath(every=1.)]),
    sh(word("s15", None, -.2), "frost", "canal", ride("Y", (.3, -4.0, 1.05), (-.95, 0, 1.05), 34, "we go at his slow speed and leave room behind him, because somebody comes from there"), dict(Y=go(6., -16.6, 2.5, .30, "b9_over"), R=go(6., -23.8, 4.5, -.40, "b8_proud")), feet=NEW, eyes=dict(Y=[(0, (86., 143., 1.6)), (.80, "R")]), fx=[*[breath(every=.62, size=q) for q in (.8, 1.05, 1.3)], *b9_ICE]),
    sh(word("s15", "And", -.1), "pass", "canal", b9_beside("R", 4.5, [(0, (1.5, -3.7, 1.10), (1.1, 0, 1.02), 35), (1.2, (1.6, -3.5, 1.00), (.6, 0, 1.02), 35), (3.0, (2.5, -2.9, .82), (-.45, .1, .98), 35), (4.5, (2.6, -2.9, .85), (-.45, .1, .98), 35), (6.3, (2.6, -2.9, 1.0), (-.38, -.89, .95), 36)], (4.5, 1.6), "the camera leaves him for the one who is faster; from the front we see him get small behind her"),
       dict(Y=[(-.85, "hunch", -20.6, .35, 0), (-.8, "b9_try", -15.35, .35, 0, 2.1), (1.3, "b9_run1", -8.35, .35, 0, 2.0), (3.3, "b9_drop", -2.0, .35, 0, 2.75), (6.05, "tired", -1.2, .30, 25, .6), (6.65, "b9_spent", -1.2, .30, 25, .3), (6.97, "b9_spent2", -1.2, .30, 25, .26), (7.25, "b9_spent", -1.2, .30, 25, .30), (7.57, "b9_spent2", -1.2, .30, 25, .26)], R=go(8., -20.8, 4.5, -.40, "b8_proud")), feet=NEW, eyes=dict(Y=[(0, "R"), (4.2, None), (6.3, "R")]), fx=[breath(every=.5, size=.85), *b9_ICE], fstop=4., blur=.3),
    sh(word("s16", None, -.1), "tie", "canal", hold((-.6, -3.0, 1.15), (3.73, -.50, .98), 38, "one look down the path: he is at the end, she has only begun"), dict(Y=[(-1, "pant", 2.0, .1, 0), (.95, "e_hipslook2", 2.0, .1, 0, .42)], R=go(5., 8.5, 4.7, .35, "b8_proud")), feet=NEW, eyes=dict(Y=[(0, None), (.25, "R"), (.95, (-8, -3, 1.6)), (1.55, (3, -9, 1.3))]), fx=[*[breath(every=.62, size=q) for q in (.8, 1.05, 1.3)], *b9_ICE], focus="Y", fstop=5.6),
    sh(word("s16", "You", -.1), "duck", "canal", hold((1.55, -2.5, .50), (2.91, .17, .64), 34, "the joke needs a camera that does not blink: only the duck moves"), dict(Y=[(-1, "stand", 2.0, .1, 0), (-.25, "e_tieknee", 2.0, .1, 0, .6), (.50, "b9_lace1", 2.0, .1, 0, .20), (.76, "b9_lace0", 2.0, .1, 0, .18), (1.0, "b9_lace1", 2.0, .1, 0, .20), (1.25, "b9_lace0", 2.0, .1, 0, .18), (1.52, "b9_caught", 2.0, .1, 0, .30), (2.25, "b9_lace1", 2.0, .1, 0, .18), (2.48, "e_tieknee", 2.0, .1, 0, .18)]), feet=NEW, eyes=dict(Y=[(0, None), (1.48, (2.92, -.72, .35)), (2.22, None)]),
       go=dict(duck2=[(0, *b9_FAR, 0)]), hold=dict(duck=[(0, b9_dk(3.10, -.84, 95)), (.50, b9_dk(3.10, -.84, 160, .08), .24), (.95, b9_dk(3.02, -.78, 170, -.13), .16), (1.12, b9_dk(2.95, -.74, 174, .13), .16), (1.29, b9_dk(2.92, -.72, 175), .14), (1.85, b9_dk(2.92, -.72, 175, .26, -.10), .20)]), fx=[breath(every=.8, size=.7), *b9_ICE], fstop=5.6),
]
