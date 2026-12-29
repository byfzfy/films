"""Part r2b: the scenes door, handle, flood. Everything in ../shots.py can be used here as it is. New names begin with r2b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- stairs: the walk of the engine knows no treads (hips sink, feet hang in the air). Here every footfall has its own tread and the hips follow the feet.
# The scene gives M the height -r2b_Z, so the engine leaves the ground alone and all heights below are real heights of the world
r2b_S, r2b_Z = .94, .6
def r2b_curve(K, t):
    """[(second, number), ...] as one flowing line"""
    if t <= K[0][0]: return K[0][1]
    if t >= K[-1][0]: return K[-1][1]
    n = len(K) - 1; m = lambda i: (K[i + 1][1] - K[i - 1][1]) / (K[i + 1][0] - K[i - 1][0]) if 0 < i < n else 0.
    i = max(j for j in range(n) if K[j][0] <= t); (a, p), (b, q) = K[i], K[i + 1]; h = b - a; u = (t - a) / h
    return (2 * u ** 3 - 3 * u * u + 1) * p + (u ** 3 - 2 * u * u + u) * h * m(i) + (3 * u * u - 2 * u ** 3) * q + (u ** 3 - u * u) * h * m(i + 1)
def r2b_foot(K, t):
    """K = [(x, height of the tread, second it leaves, second it lands), ...] -> x, z, toe"""
    for i, (x, z, go, _) in enumerate(K):
        if t <= go or i == len(K) - 1: return x, z, (.45 * ss((t - go + .10) / .10) if i < len(K) - 1 else 0.)
        x1, z1, _, on = K[i + 1]
        if t < on:
            u = (t - go) / (on - go); e = ss(u / .65) if z1 > z else ss((u - .35) / .65); far = min(1., abs(x1 - x) / .3)
            return mix(x, x1, mix(ss(u), u, .35)), mix(z, z1, e) + (.07 if z1 > z else .03) * far * math.sin(math.pi * u), .45 * (1 - ss(u / .6))
def r2b_way(names, keys, way, L, R, X, H, body, end):
    """keys: the two engine keys (second, x); names: a clip for each. X, H: hips in the world; body(t, v): upper body, v = how far the right foot is in front"""
    (t0, x0), (t1, x1, T) = keys
    def clip(at, kx):
        def f(t):
            a, b = r2b_foot(L, t), r2b_foot(R, t); v = clamp(way * (b[0] - a[0]) / .6, -1, 1); p = body(t, v); q = t + .045   # the hips of the engine come .045 s late
            ox = way * (r2b_curve(X, q) - mix(x0, x1, clamp((q - t1) / T))) / r2b_S; hz = (r2b_curve(H, q) + r2b_Z) / r2b_S; dx, dz = ox - p["hip"][0], hz - p["hip"][2]
            return dict(p, hip=(ox, p["hip"][1], hz), hands=[(h[0] + dx, h[1], h[2] + dz) for h in p["hands"]], feet=[(way * (c[0] - kx) / r2b_S, y, (c[1] + r2b_Z) / r2b_S) for c, y in ((a, .10), (b, -.10))], toe=(a[2], b[2]))
        return ("loop", 12., [(i / 30, f(at + i / 30), "l") for i in range(int((end - at) * 30) + 8)] + [(11.4, f(at - .6), "l"), (12., f(at), "l")])
    MINE[names[0]], MINE[names[1]] = clip(t0, x0), clip(t1, x1)
def r2b_arms(p, v, a, w=1.): h = p["hands"]; return dict(p, hands=[(h[0][0] + a * v * w, h[0][1], h[0][2] + .3 * a * v * w), (h[1][0] - a * v * w, h[1][1], h[1][2] - .3 * a * v * w)], tw=p.get("tw", 0) - .16 * v * w)
r2b_climb = A.P(lean=.17, curl=.2, nod=-.08, hands=two((.16, .21, .99), (.16, -.21, .99)))
r2b_dry = A.P(hip=(0, 0, .915), lean=.02, curl=-.05, hands=two((.24, .26, 1.10), (.26, -.24, 1.08)))
r2b_door = A.P(hip=(.02, 0, .915), lean=.10, hands=two((.08, .20, .80), (.36, -.24, 1.06)))
def r2b_f_up(t, v): return r2b_arms(b6_keys([(.70, r2b_climb, "s"), (1.10, r2b_dry, "s"), (1.22, r2b_dry, "l"), (1.60, r2b_door, "s")], t), v, .20, 1 - ss((t - .78) / .25))
def r2b_f_down(t, v): return r2b_arms(b6_keys([(0, b6_heavy, "s"), (.45, b6_follow, "s"), (.80, b6_go, "s")], t), v, .15, ss((t - .50) / .2))
r2b_ready = [
    r2b_way(("r2b_up0", "r2b_up1"), ((-.6, -.45), (-.55, DM[0], 1.65)), 1,
            [(.62, 0., .22, -1), (1.66, .30, .74, .46), (2.424, .45, 9, .98)], [(.15, 0., -.10, -1), (1.28, .15, .48, .20), (2.06, .45, 1.02, .72), (2.236, .45, 9, 1.18)],
            [(-.6, -.50), (-.06, .55), (.20, .98), (.46, 1.46), (.72, 1.87), (.98, 2.23), (1.20, 2.349), (1.9, 2.349)],
            [(-.6, .815), (.16, .815), (.42, .94), (.70, 1.11), (.96, 1.28), (1.15, 1.31), (1.9, 1.31)], r2b_f_up, 1.9),
    r2b_way(("r2b_down0", "r2b_down1"), ((0., DM[0]), (.42, .90, 1.40)), -1,
            [(2.33, .45, .72, -1), (1.70, .30, 1.28, 1.00), (1.00, 0., 9, 1.56)], [(2.33, .45, .42, -1), (1.98, .45, 1.00, .68), (1.35, .15, 1.56, 1.28), (.76, 0., 9, 1.82)],
            [(0, 2.33), (.42, 2.29), (.68, 2.13), (1.00, 1.84), (1.28, 1.53), (1.56, 1.18), (1.82, .92), (2.1, .88)],
            [(0, 1.303), (.68, 1.303), (.86, 1.285), (1.00, 1.165), (1.13, 1.145), (1.28, 1.015), (1.41, .998), (1.56, .865), (1.70, .858), (2.1, .858)], r2b_f_down, 1.9)]
r2b_air = [q.update({"r2b_up0", "r2b_up1", "r2b_down0", "r2b_down1"}) for q in (A.AIRY, A.FAST)]   # no steps of the engine for these
# ---- the hand lies ON the lever, near its free end, so that lever and plate stay visible
r2b_ON, r2b_PRESS = (2.622, -.225, 1.522), (2.622, -.225, 1.506)
r2b_EL = [(-.7, .7, -.3), (-.45, .10, -.95)]
r2b_moves = MINE.update(dict(r2b_hold=b4_still(A.P(hip=(.02, 0, .915), lean=.10, hands=two((.08, .20, .80), (.36, -.24, 1.06)), el=r2b_EL, feet=two((.10, .10, 0), (-.10, -.10, 0)))), r2b_sink=b4_still(A.P(hip=(0, 0, .90), lean=.10, curl=.9, nod=.30, hands=two((.10, .18, .78), (.36, -.24, 1.06)), el=r2b_EL, feet=two((.10, .10, 0), (-.10, -.10, 0))))))
SHOTS = [
    sh(bar(10), "door", "porch", hold((1.55, -4.3, 1.45), (1.62, 0., 1.46), 35, "we stay outside with the umbrella while he runs into the dry"), dict(M=[(-.6, "r2b_up0", -.45, 0., 0), (-.55, "r2b_up1", *DM, 0, 1.65)], P=[(0, "p_give", *DP, 0)]), z=dict(M=-r2b_Z),
       um=umP(b4_path([(0, .47, .02, 1.45, .06, 0.), (.22, .50, .02, 1.46, .10, 0.), (.72, .61, .02, 1.48, .46, 0.), (1.02, .60, .02, 1.46, .39, 0.), (1.8, .60, .02, 1.47, .42, 0.)], 1.9)), wash=dict(P=1.1), street=dict(blue=1., gut=1., pool=.6, front=0.), rain=dict(n=0, slant=.15), fx=r1c_RAIN, wind=(.03, .05), blur=.6,
       later="they have walked on and are home: the house with the lamp over the door",
       eyes=dict(M=[(0, (3.6, 0., 2.0)), (1.22, (2.75, -.20, 1.45))]), cling=dict(M=[(1.62, 9., "R", r2b_ON)])),
    sh(bar(11), "handle", "porch", hold((1.98, -1.20, 1.78), (2.69, -.26, 1.48), 60, "everything stands still, only his hand decides"), dict(M=[(0, "r2b_hold", *DM, 0), (.36, "r2b_sink", *DM, 0, .55)]), wash=dict(P=1.1), cling=dict(M=b4_slide(r2b_ON, r2b_PRESS, .08, .30) + b4_slide(r2b_PRESS, r2b_ON, .46, .80)[1:]), street=dict(blue=1., gut=1., pool=.8, front=0.), rain=dict(n=300, slant=.10), fstop=8.),
    sh(bar(13), "flood", "porch", crane((1.44, -2.98, 2.48), (.95, 3., .95), ((.75, -3.3, 4.9), (.15, 5.5, 0.)), 24, "up over the street: this is how long it has been going on"), dict(P=[(0, "r1d_wait", *DP, 0), (.86, "r1d_back", -.27, 0., -12, .55)], M=[(0, "r2b_down0", *DM, 180), (.42, "r2b_down1", .90, 0., 180, 1.40)]), z=dict(M=-r2b_Z),
       um=umP([(0, .56, .14, 1.44, .34, 0.), (.85, .56, .13, 1.43, .35, 0.), (1.50, .48, .10, 1.55, .20, 0.)]), wash=dict(P=1.1), run=dict(P=.4), street=dict(blue=1., gut=1., pool=1., pud=1., wide=1.5, front=0.), rain=dict(n=460, slant=.10),
       eyes=dict(M=[(0, (.05, 0., 1.5)), (.12, (.1, .6, .0)), (.30, (-.7, 5., .0)), (.80, "P")], P=[(0, (2.33, 0., 1.9)), (.95, "M")])),
]
