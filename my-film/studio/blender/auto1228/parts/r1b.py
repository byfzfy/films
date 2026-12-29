"""Part r1b: the scenes look, steps, top. Everything in ../shots.py can be used here as it is. New names begin with r1b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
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
SHOTS = [
    dict(at=bar(5), key="look", set="ice5", look="iceblue", cam=travel([(0, (.35, -3.05, .66), (-.72, .20, .72), 40), (.26, (.35, -3.05, .66), (-.72, .20, .72), 40), (1, (-1.15, -3.0, 1.0), (.02, .05, .66), 38)], "he laughs behind you, then only you and the edge are left"),
         act=dict(Y=[(-.5, "snowin", LX, 0, 0), (.85, "lift", LX, 0, 0, .50), (1.50, "r1b_fours", -.80, 0, 0, .50), (2.15, "r1b_half", -.42, 0, 0, .62)], M=[(-.5, "slapping", MX, MY, 0), (.62, "laughing", MX, MY, 0, .3), (1.75, "comfy", MX, MY, 0, .5)]),
         hold=dict(CR, chunk=[(0, CH5)]), size=SZ5, eyes=dict(Y=[(1.0, (.60, 0, .60))]), fx=[AIR]),
    dict(at=bestdrop(), key="steps", set="ice5", look="iceblue", cam=travel([(0, (-3.6, -2.5, 2.2), (.95, 0, 1.75), 33), (.22, (-4.1, -1.5, 3.1), (1.35, 0, 2.0), 33), (1, (-2.5, -2.3, 4.5), (2.75, .1, 3.35), 34)], "only from the front the broken pieces are a staircase"),
         act=dict(Y=[(-.5, "r1b_half", -.42, 0, 0), (.0, "r1b_rise", -.28, 0, 0, .44), (.47, "r1b_0a", r1b_U[0, "a"][0], 0, 0, .38), *r1b_stairs(beat(2) - beat(0)), (3.40, "stand", TOP + .17, 0, 0, .19)], M=[(-.5, "sitwatch", MX, MY, 0), (1.75, "see", -.34, 0, 0, 1.6)]),
         hold=dict(CR, chunk=[(0, CH5)]), size=SZ5, eyes=dict(Y=[(0, (2.6, 0, 3.0)), (1.6, (3.6, .6, 4.7))], M=[(0, "Y")]), fx=[AIRS]),
    dict(at=bar(9), key="top", set="ice5", look="iceblue", cam=travel([(0, (-2.75, -2.15, 1.25), (-.10, .05, 1.35), 32), (.30, (-2.85, -2.15, 1.25), (-.05, .05, 1.45), 32), (.56, (-3.55, -2.35, 1.30), (1.05, .10, 2.45), 30), (1, (-3.55, -2.35, 1.30), (1.05, .10, 2.45), 30)], "first the one who counted, then the whole way you made and both of you in one picture"),
         act=dict(Y=[(-.5, "stand", TOP + .17, 0, 0), (-.05, "stand", TOP + .30, 0, 172, .55), (1.45, "offer", TOP + .30, 0, 172, .5)], M=[(-.5, "see", -.34, 0, 0), (.25, "lookup", -.34, 0, 0, .5), (1.20, "see", -.34, 0, 0, .4), (2.05, "r1b_0a", r1b_U[0, "a"][0], 0, 0, .42), (2.80, "r1b_0b", r1b_U[0, "b"][0], 0, 0, .55)]),
         hold=dict(CR, chunk=[(0, CH5)]), size=SZ5, hit=[2.47], hitk=.25, blur=1, eyes=dict(Y=[(0, "M")], M=[(0, "Y")]), fx=[AIR]),
]
