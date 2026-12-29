"""Part b2: the scenes look, steps, top. Everything in ../shots.py can be used here as it is. New names begin with b2_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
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
b2_hand = A.POSES.update(b2_hand=P(hip=(-.02, 0, .88), lean=.20, hands=two((.10, .20, .80), (.52, -.10, .62)), nod=-.10, feet=two((.06, .11, 0), (-.12, -.11, 0))))   # his friend touches the first edge before he believes it
SHOTS = [
    dict(at=bar(5), key="look", set="ice5", look="iceblue", cam=travel([(0, (-1.45, -4.0, 1.05), (-.95, .3, .78), 35), (.22, (-1.45, -4.0, 1.05), (-.95, .3, .78), 35), (1, (-1.15, -3.0, 1.0), (.02, .05, .66), 38)], "he laughs behind you, then only you and the edge are left"),
         act=dict(Y=[(-.5, "snowin", LX, 0, 0), (.85, "lift", LX, 0, 0, .60), (2.05, "touch", -.42, 0, 0, .75)], M=[(-.5, "slapping", MX, MY, 0), (1.35, "sitwatch", MX, MY, 0, .5)]),
         hold=dict(CR, chunk=[(0, CH5)]), size=SZ5, eyes=dict(Y=[(1.0, (.60, 0, .60))]), fx=[AIR]),
    dict(at=bestdrop(), key="steps", set="ice5", look="iceblue", cam=travel([(0, (-3.6, -2.5, 2.2), (.95, 0, 1.75), 33), (.22, (-4.1, -1.5, 3.1), (1.35, 0, 2.0), 33), (1, (-2.5, -2.3, 4.5), (2.75, .1, 3.35), 34)], "only from the front the broken pieces are a staircase"),
         act=dict(Y=[(-.5, "see", -.30, 0, 0), (.45, "b2_0a", b2_U[0, True][0], 0, 0, .40), *b2_stairs(beat(2) - beat(0)), (3.40, "stand", TOP + .17, 0, 0, .19)], M=[(-.5, "sitwatch", MX, MY, 0)]),
         hold=dict(CR, chunk=[(0, CH5)]), size=SZ5, eyes=dict(Y=[(0, (2.6, 0, 3.0)), (1.6, (3.6, .6, 4.7))], M=[(0, "Y")]), fx=[AIRS]),
    dict(at=bar(9), key="top", set="ice5", look="iceblue", cam=travel([(0, (1.2, -3.3, 4.75), (3.75, .15, 4.35), 38), (.18, (1.1, -3.3, 4.7), (3.65, .15, 4.30), 38), (.60, (-2.5, -4.1, 1.9), (-.20, 0, 1.15), 35), (1, (-2.2, -3.4, 1.35), (.0, 0, .85), 38)], "from you at the light down over your steps to the one who counted"),
         act=dict(Y=[(-.5, "stand", TOP + .62, 0, 165), (.5, "calm", TOP + .62, 0, 165)], M=[(-.5, "see", -.34, 0, 0), (.9, "b2_hand", -.34, 0, 0, .5), (2.05, "b2_0a", b2_U[0, True][0], 0, 0, .42)]),
         hold=dict(CR, chunk=[(0, CH5)]), size=SZ5, hit=[2.47], hitk=.25, eyes=dict(Y=[(0, "M")], M=[(0, "Y")]), fx=[AIR]),
]
