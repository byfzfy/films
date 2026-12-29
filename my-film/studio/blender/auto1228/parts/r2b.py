"""Part r2b: the scenes look, steps, top. Everything in ../shots.py can be used here as it is. New names begin with r2b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def r2b_up(k, f, w):
    """one ledge up, with weight: "a" the boot is set on the next ledge while the body is still low and behind it, "b" the bent leg takes the weight, "m" it has pushed the body up and the other boot is lifted high over the next edge"""
    a, c = foot(k, -f) if k else (-.08, -.10 * f, 0), foot(k + 1, f); rx = (a if w == "a" else c)[0] - .06
    if w == "a": hip, F, q = (a[0] + .20, 0, a[2] + .82), (a, c), dict(lean=.40, nod=-.30, tw=.18 * f)
    elif w == "b": hip, F, q = (c[0] - .02, 0, c[2] + .72), ((c[0] - .34, a[1], c[2] + .10), c), dict(lean=.42, nod=-.28, tw=.05 * f)
    else: hip, F, q = (c[0] + .06, 0, c[2] + .90), ((c[0] + .10, a[1], c[2] + .74), c), dict(lean=.10, nod=-.18, tw=-.18 * f)
    s = Matrix_(hip, q["lean"]); lead = [(s[0] + .30, .22, s[2] - .24), (s[0] - .20, -.24, s[2] - .46)]; H = lead if (f < 0) == (w != "m") else [(x, -y, z) for x, y, z in lead[::-1]]
    t = (.45, 0) if w == "a" else (.8, 0) if w == "b" else (.1, 0); F, t = (F, t) if f < 0 else (F[::-1], t[::-1])
    F = [(x, y, z - max(-.4, min(.4, G(x) - G(rx)))) for x, y, z in F]; return rx, W(rx, hip, F, H, toe=t, **q)
r2b_U = {(k, w): r2b_up(k, 1 if k % 2 else -1, w) for k in range(6) for w in "abm"}
r2b_known = A.POSES.update({f"r2b_{k}{w}": v[1] for (k, w), v in r2b_U.items()}); r2b_free = A.FREE.update({f"r2b_{k}{w}" for k in range(6) for w in "abm"})
def r2b_stairs(t, dt=.45):
    o = []
    for k in range(6):
        o.append((round(t + k * dt, 3), f"r2b_{k}b", r2b_U[k, "b"][0], 0, 0, dt * .30))
        if k < 5: o += [(round(t + k * dt + dt * .32, 3), f"r2b_{k}m", r2b_U[k, "m"][0], 0, 0, dt * .36), (round(t + k * dt + dt * .70, 3), f"r2b_{k + 1}a", r2b_U[k + 1, "a"][0], 0, 0, dt * .28)]
    return o
r2b_half = A.POSES.update(r2b_half=P(hip=(-.02, 0, .52), lean=.52, feet=two((.30, .10, 0), (-.46, -.12, .03)), toe=(0, 1.2), hands=two((.28, .16, .52), (.66, -.10, .82)), nod=-.40)); r2b_low = A.LOW.update({"r2b_half"})
r2b_C = (-.35, .95, .02, 70)   # where the fifth block came to rest in "slip"
SHOTS = [
    dict(at=bar(5), key="look", set="ice5", look="iceblue", cam=travel([(0, (.35, -3.05, .66), (-.72, .20, .72), 40), (.26, (.35, -3.05, .66), (-.72, .20, .72), 40), (.62, (-1.45, -3.2, 1.25), (.22, .05, .78), 36), (1, (-1.55, -3.2, 1.30), (.34, .05, .84), 36)], "he laughs behind you, then only you and the edge are left"),
         act=dict(Y=[(-.5, "snowin", LX, 0, 0), (.85, "lift", LX, 0, 0, .50), (1.50, "r1b_fours", -.80, 0, 0, .50), (2.12, "r1b_half", -.50, 0, 0, .55), (2.95, "r2b_half", -.50, 0, 0, .60)], M=[(-.5, "slapping", MX, MY, 0), (.62, "laughing", MX, MY, 0, .3), (1.75, "comfy", MX, MY, 0, .5)]),
         hold=dict(CR, chunk=[(0, r2b_C)]), size=SZ5, eyes=dict(Y=[(1.0, (.60, 0, .60))]), fx=[AIR]),
    dict(at=bestdrop(), key="steps", set="ice5", look="iceblue", cam=travel([(0, (-3.6, -2.5, 2.2), (.95, 0, 1.75), 33), (.22, (-4.1, -1.5, 3.1), (1.35, 0, 2.0), 33), (1, (-2.5, -2.3, 4.5), (2.75, .1, 3.35), 34)], "only from the front the broken pieces are a staircase"),
         act=dict(Y=[(-.5, "r2b_half", -.50, 0, 0), (.0, "r1b_rise", -.30, 0, 0, .44), (.47, "r2b_0a", r2b_U[0, "a"][0], 0, 0, .40), *r2b_stairs(beat(2) - beat(0)), (3.40, "stand", TOP + .17, 0, 0, .19)], M=[(-.5, "comfy", MX, MY, 0), (1.60, "see", -.34, 0, 0, 1.75)]),
         hold=dict(CR, chunk=[(0, r2b_C)]), size=SZ5, eyes=dict(Y=[(0, (2.6, 0, 3.0)), (1.6, (3.6, .6, 4.7))], M=[(0, "Y")]), fx=[AIRS]),
    dict(at=bar(9), key="top", set="ice5", look="iceblue", cam=travel([(0, (-2.75, -2.15, 1.25), (-.10, .05, 1.35), 32), (.30, (-2.85, -2.15, 1.25), (-.05, .05, 1.45), 32), (.56, (-3.55, -2.35, 1.30), (1.05, .10, 2.45), 30), (1, (-3.55, -2.35, 1.30), (1.05, .10, 2.45), 30)], "first the one who counted, then the whole way you made and both of you in one picture"),
         act=dict(Y=[(-.5, "stand", TOP + .17, 0, 0), (-.05, "nodquiet", TOP + .20, 0, 180, .55), (1.45, "crouched", TOP + .20, 0, 180, .65)], M=[(-.5, "see", -.34, 0, 0), (.25, "lookup", -.34, 0, 0, .5), (1.20, "see", -.34, 0, 0, .4), (2.05, "r2b_0a", r2b_U[0, "a"][0], 0, 0, .42), (2.72, "r2b_0b", r2b_U[0, "b"][0], 0, 0, .34), (3.10, "r2b_0m", r2b_U[0, "m"][0], 0, 0, .46)]),
         hold=dict(CR, chunk=[(0, r2b_C)]), size=SZ5, hit=[2.47], hitk=.6, blur=1, eyes=dict(Y=[(0, "M")], M=[(0, "Y")]), fx=[AIR]),
]
