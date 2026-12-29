"""Part r3b: the scenes steps, top. Everything in ../shots.py can be used here as it is. New names begin with r3b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def r3b_base(n): return (-.28, 0.) if n == 0 else (foot(n)[0], foot(n)[2])
def r3b_hop(n, w):
    """from ledge to ledge with both feet: "l" lands and sinks into the knees, "p" pushes off, "f" flies with both feet pulled up over the next edge. The feet stand still on the flat tread between two jumps"""
    x, z = r3b_base(n); nx, nz = r3b_base(min(n + 1, 6)); y = (.12, -.12); up = 0.
    if w == "l": rx, hip, F, q = x - .04, (x - .04, 0, z + .60), [(x, y[0], z), (x, y[1], z)], dict(lean=.50, nod=-.40, toe=(0, 0)); d = ((.36, .27, -.12), (.32, -.29, -.15))
    elif w == "p": rx, hip, F, q = x - .04, (x + .04, 0, z + .88), [(x, y[0], z), (x, y[1], z)], dict(lean=.20, nod=-.25, toe=(.5, .5)); d = ((.34, .26, .02), (.30, -.28, -.02))
    else: rx, hip, F, q = (x + nx) / 2 - .04, ((x + nx) / 2, 0, nz + .80), [(nx - .20, y[0], nz + .19), (nx - .23, y[1], nz + .16)], dict(lean=.38, nod=-.35, toe=(.6, .7)); d = ((.35, .27, .08), (.31, -.29, .04))
    s = Matrix_(hip, q["lean"]); H = [(s[0] + a, b, s[2] + c) for a, b, c in d]; F = [(a, b, c - max(-.4, min(.4, G(a) - G(rx)))) for a, b, c in F]
    return rx, W(rx, hip, F, H, **q)
r3b_U = {(n, w): r3b_hop(n, w) for n in range(7) for w in "lpf"}
r3b_known = A.POSES.update({f"r3b_{n}{w}": v[1] for (n, w), v in r3b_U.items()}); r3b_free = A.FREE.update({f"r3b_{n}{w}" for n in range(7) for w in "lpf"})
def r3b_stairs(t, dt=.45):
    """six jumps, each one lands on its beat: t, t + dt ..."""
    o = [(round(t - dt, 3), "r3b_0l", r3b_U[0, "l"][0], 0, 0, .14)]
    for n in range(6):
        e = t + n * dt; o += [(round(e - .32, 3), f"r3b_{n}p", r3b_U[n, "p"][0], 0, 0, .08), (round(e - .24, 3), f"r3b_{n}f", r3b_U[n, "f"][0], 0, 0, .12), (round(e - .12, 3), f"r3b_{n + 1}l", r3b_U[n + 1, "l"][0], 0, 0, .12)]
    return o
r3b_win = A.POSES.update(r3b_win=P(hip=(0, 0, .90), lean=-.06, nod=-.12, feet=two((.10, .15, 0), (-.08, -.15, 0)), hands=two((.16, .52, 1.78), (.10, -.52, 1.82))), r3b_winb=P(hip=(0, 0, .86), lean=.02, nod=.05, feet=two((.10, .15, 0), (-.08, -.15, 0)), hands=two((.18, .56, 1.62), (.12, -.56, 1.66))))
r3b_open = A.POSES.update(   # seen from behind: the arms stand away from the body, so no piece of outline shows between arm and back
    r3b_see=P(hip=(0, 0, .90), lean=.04, nod=-.22, feet=two((.08, .13, 0), (-.10, -.13, 0)), hands=two((.16, .46, .92), (.12, -.50, .88))),
    r3b_awe=P(hip=(-.02, 0, .89), lean=-.05, nod=-.34, feet=two((.08, .13, 0), (-.10, -.13, 0)), hands=two((.30, .44, 1.62), (.22, -.52, .98))))
SHOTS = [
    dict(at=bestdrop(), key="steps", set="ice5", look="iceblue", cam=travel([(0, (-3.6, -2.5, 2.2), (.95, 0, 1.75), 33), (.22, (-4.1, -1.5, 3.1), (1.35, 0, 2.0), 33), (1, (-2.5, -2.3, 4.5), (2.75, .1, 3.35), 34)], "only from the front the broken pieces are a staircase"),
         act=dict(Y=[(-.5, "r3a_half", -.58, 0, 0), (.0, "r1b_rise", -.32, 0, 0, .40), *r3b_stairs(beat(2) - beat(0)), (3.40, "stand", TOP + .145, 0, 0, .22)], M=[(-.5, "comfy", MX, MY, 0), (1.60, "r3b_see", -.34, 0, 0, 1.75)]),
         hold=dict(CR, chunk=[(0, r2b_C)]), size=SZ5, blur=1, eyes=dict(Y=[(0, (2.6, 0, 3.0)), (1.6, (3.6, .6, 4.7))], M=[(0, "Y")]), fx=[AIRS]),
    dict(at=bar(9), key="top", set="ice5", look="iceblue", cam=travel([(0, (-2.75, -2.15, 1.25), (-.10, .05, 1.35), 32), (.30, (-2.85, -2.15, 1.25), (-.05, .05, 1.45), 32), (.56, (-3.55, -2.35, 1.30), (1.05, .10, 2.45), 30), (1, (-3.55, -2.35, 1.30), (1.05, .10, 2.45), 30)], "first the one who counted, then the whole way you made and both of you in one picture"),
         act=dict(Y=[(-.5, "stand", TOP + .17, 0, 0), (-.45, "nodquiet", TOP + .22, -.42, 180, .5), (1.35, "r3b_win", TOP + .22, -.42, 180, .40), (2.10, "r3b_winb", TOP + .22, -.42, 180, .22), (2.40, "r3b_win", TOP + .22, -.42, 180, .20), (2.95, "r3b_winb", TOP + .22, -.42, 180, .24), (3.25, "r3b_win", TOP + .22, -.42, 180, .24)], M=[(-.5, "r3b_see", -.34, 0, 0), (.25, "r3b_awe", -.34, 0, 0, .5), (1.20, "r3b_see", -.34, 0, 0, .4), (2.05, "r3b_0l", r3b_U[0, "l"][0], 0, 0, .30), (2.60, "r3b_0p", r3b_U[0, "p"][0], 0, 0, .10), (2.70, "r3b_0f", r3b_U[0, "f"][0], 0, 0, .13), (2.83, "r3b_1l", r3b_U[1, "l"][0], 0, 0, .13), (3.15, "r3b_see", r3b_U[1, "l"][0], 0, 0, .35)]),
         hold=dict(CR, chunk=[(0, r2b_C)]), size=SZ5, hit=[2.47], hitk=.6, blur=1, eyes=dict(Y=[(0, "M")], M=[(0, "Y"), (2.0, (1.3, 0, 1.5))]), fx=[AIR]),
]
