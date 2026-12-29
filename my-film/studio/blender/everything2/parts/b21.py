"""Part b21: the scenes columns, shaking, dark, closed. Everything in ../shots.py can be used here as it is. New names begin with b21_ . See studio/tools/parts.py.
Swimming is worked out as one movement over the whole scene (b21_swim): the bare right hand leads, the left arm pulls, the legs beat from the hip. The legs hang a little under the line of the body, only then the knees bend to the right side."""
import math
from storykit import P, PO, sym
from cinema import *
# ------------------------------------------------------------------ the body in the water
b21_STROKE = [(0, (.96, .17, 1.13)), (.14, (.97, .17, 1.13)), (.28, (.86, .26, .84)), (.41, (.46, .31, .60)), (.53, (.02, .29, .70)), (.63, (-.10, .26, .84)), (.76, (.18, .26, .84)), (.88, (.62, .24, .93)), (1, (.96, .17, 1.13))]      # the way of the left hand: reach, catch, pull under the chest, push, bring back close to the body
def b21_line(K, x):
    for (a, p), (b, q) in zip(K, K[1:]):
        if x <= b: u = clamp((x - a) / (b - a)); return tuple(mix(m, n, u) for m, n in zip(p, q)) if isinstance(p, tuple) else mix(p, q, ss(u))
    return K[-1][1]
def b21_pull(ph):
    """left hand at the phase ph of a stroke, corners rounded"""
    Q_ = [b21_line(b21_STROKE, (ph + d) % 1) for d in (-.07, -.045, -.02, 0, .02, .045, .07)]; return tuple(sum(q[i] for q in Q_) / 7 for i in range(3))
def b21_leg(sy, down, D, toe, hip, lean):
    """foot of a stretched leg: down = degrees under the horizontal, D = hip to ankle"""
    a = math.radians(down); h = .75 * lean; x, z = hip[0] - .03 * math.sin(h) - D * math.cos(a), hip[2] - .03 * math.cos(h) - D * math.sin(a); c, s = math.cos(toe), math.sin(toe); return (x - .10 + .10 * c - .088 * s, sy * .085, z - .012 - .10 * s - .088 * c)
def b21_shake(t, k):
    """the hand trembles: two quick beats that never fall together"""
    return (.35 * k * math.sin(t * 31), k * math.sin(t * 43 + 1), k * (.75 * math.sin(t * 37) + .35 * math.sin(t * 23 + 2)))
def b21_swim(t, stroke, lean=1.15, reach=(.98, -.13, 1.14), k=.0, kick=1., yaw=0., nod=-.72, w=2.):
    """one moment: stroke = how many arm pulls so far, k = how much the right arm trembles (metres)"""
    ph = stroke % 1; f = 2 * PI * w * stroke; go = .06 * math.sin(2 * PI * (ph - .47)); q = b21_shake(t, k); hip = (go, 0, .92 + .012 * math.sin(f * 1.)); L = b21_pull(ph); m = 94 - math.degrees(lean); feet, toe = [], []
    for sy, o in ((1, 0.), (-1, PI)): g = f + o; tt = 2.05 + .22 * math.sin(g); toe.append(tt); feet.append(b21_leg(sy, m + 11 * kick * math.cos(g), .808 - .045 * kick * max(0., math.cos(g - 1.25 * PI)) ** 2, tt, hip, lean))
    return P(hip=hip, lean=lean + .025 * math.sin(f + .6), nod=nod - .05 * math.sin(2 * PI * ph), yaw=yaw, tw=.16 * math.sin(2 * PI * (ph + .30)) + .9 * q[2], curl=.12, feet=feet, toe=tuple(toe), hands=[(L[0] + go, L[1], L[2]), (reach[0] + go * .6 + q[0], reach[1] + q[1], reach[2] + q[2])], el=[(-.05, 1, .12), (-.15, .55 + 5 * q[2], -.8 + 5 * q[1])])
def b21_clip(fn, end=6.): return ("once", end + 1, [(i / 30, fn(i / 30 - 1), "l") for i in range(int(end * 30) + 31)])      # second 1 of the clip = first picture of the scene
# ------------------------------------------------------------------ what he does in every scene
def b21_f1(t): return b21_swim(t, .30 + t / 1.45, k=.008, reach=(.98, -.12, 1.15))
b21_AIM = [(0, .02), (1.35, .03), (1.75, -.24), (2.05, -.17), (9, -.17)]; b21_K2 = [(0, .012), (1.3, .012), (1.7, .040), (2.4, .034), (3.5, .052), (9, .052)]
def b21_f2(t): y = b21_line(b21_AIM, max(0, t)); return b21_swim(t, .15 + t / 1.5, k=b21_line(b21_K2, max(0, t)), reach=(.98 - .1 * abs(y), y, 1.14 + .03 * math.sin(t * 1.7)), yaw=1.3 * y, kick=1.05)
def b21_f3(t): return b21_swim(t, .05 + t / 1.6 - .012 * max(0, t) ** 2, k=b21_line([(0, .030), (2.2, .014), (3.4, .030), (9, .030)], max(0, t)), reach=(.98, -.12, 1.14), yaw=.35 * math.sin(max(0, t) * 1.5) * ss((t - .3) / 1.) * (1 - ss((t - 3.2) / .8)), kick=.95)
def b21_f4(t):
    """he hangs in the water and looks back; the light goes; the hand pulls him round and forward"""
    e, o = ss((t - 1.50) / .80), ss((t - 1.20) / .30) * (1 - ss((t - 1.6) / .4)); w = ss((t - .10) / .60) * (1 - ss((t - 1.18) / .32)); s = math.sin(t * 4.2); q = b21_shake(t, mix(.006, .026, e)); lean = mix(.06, .85, e) + .10 * o + .10 * w; g = lambda a, b: tuple(mix(m, n, e) for m, n in zip(a, b))      # w: he reaches back for the light, too late
    L, R = g((.04, .43 + .03 * s, .92 + .05 * s), (.16, .34, .92)), g((.36 + .12 * w, -.32 - .08 * w, 1.14 + .46 * w - .10 * o), (.90, -.10, 1.20))
    return P(hip=(0, 0, .92 + .015 * s), lean=lean, curl=.2 + .5 * o, nod=mix(-.16, -.30, e) + .28 * o, yaw=0., hands=[L, tuple(a + b for a, b in zip(R, q))], el=[(-.9, .4, -.2), (-.2, .6, -.8)], feet=[g((-.12 + .15 * s, .10, .17), (-.72 + .06 * s, .10, .36)), g((-.10 - .15 * s, -.10, .14), (-.62 - .06 * s, -.10, .22))], toe=(1., 1.))
b21_CLIPS = dict(b21_col=b21_clip(b21_f1), b21_shk=b21_clip(b21_f2), b21_drk=b21_clip(b21_f3), b21_cls=b21_clip(b21_f4))
b21_reg = [A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b21_CLIPS.items()}), A.CLIPS.update(b21_CLIPS), A.AIRY.update(b21_CLIPS), SMO.BUSY.update(b21_CLIPS)]
def b21_way(clip, *K):
    """the same movement goes on through all keys, only the way changes: (second, x, y, degrees, seconds). Cut into pieces of a tenth of a second: on a long piece the engine lets the feet stay behind the body"""
    o, a = [(K[0][0], clip, *K[0][1:4])], K[0][1:4]
    for t, x, y, d, T in K[1:]:
        n = max(1, round(T / .1))
        for i in range(n): u = (i + 1) / n; q = round(t + T * i / n, 4); o.append((q, f"{clip}@1+{q - K[0][0]:.4f}", mix(a[0], x, u), mix(a[1], y, u), mix(a[2], d, ss(u)), T / n))
        a = (x, y, d)
    return o
# ------------------------------------------------------------------ cameras
def b21_nearer(cam, by, shift, t0, t1):
    """a camera that goes along and comes closer to a point beside its target between the seconds t0 and t1"""
    def f(c, tr): p, a, l, r = cam["fn"](c, tr); e = glide((tr - t0) / (t1 - t0), .4, .5); b = a + V3(shift); return p.lerp(b, by * e) , a.lerp(b, e), l, r
    return dict(cam, fn=f)
def b21_round(why, a0, a1, r0, r1, h, lens, up):
    """once round him; up = how much higher the camera is while it passes in front of the hand"""
    def f(c, tr): e = glide(tr / c["dur"], .25, .35); d = mix(a0, a1, e); a = math.radians(d); p = point(c, "Y", tr, h); r = mix(r0, r1, e); return p + V3((math.sin(a) * r, -math.cos(a) * r, .05 + up * math.exp(-((d - 95) / 55) ** 2))), p, lens, 0.
    return dict(orbit("Y", why, a0, a1), fn=f)
SHOTS = [
    sh(sec(294.5), "columns", "under", travel([(0, (-2.6, -2.3, .65), (-.3, .15, 1.72), 34), (.5, (1.1, -1.95, .60), (1.85, .70, 1.72), 34), (1, (4.0, -1.3, .75), (4.1, 1.35, 1.58), 37)], "we go with him through the pillars of light, the ice far above"),
       dict(Y=b21_way("b21_col", (-1, -2.05, -.20, 15), (-.9, 5.15, 1.68, 15, 6))), look="underlight", z=dict(Y=[(0, .42), (2, .50), (4.2, .42)]), glove=dict(Y=0), ache=[(0, .35), (4, .5)], fingers=dict(Y="open"),
       fx=[drift(), bub((-.5, 0, 1.6), 26), bub((1.6, .5, 1.6), 16, t=1.3)]),
    sh(sec(298.5), "shaking", "under", b21_nearer(track("Y", "brighter means nearer: the hand leads and he follows", off=(.55, -2.35, .05), h=1.10, lens=42, lead=.1), .30, (.42, 0, .06), 1.3, 3.2),
       dict(Y=b21_way("b21_shk", (-1, 2.55, .62, 10), (-.9, 4.26, .86, 10, 2.4), (1.5, 4.95, .72, -16, 1.), (2.5, 7.10, .05, -16, 3))), look="underlight", z=dict(Y=.42), glove=dict(Y=0), ache=[(0, .3), (1.35, .3), (1.7, 1.1), (2.2, .85), (3.4, 1.3)], fingers=dict(Y="open"),
       fx=[drift(), bub((3.6, .7, 1.7), 12), bub((5.2, .6, 1.7), 14, t=1.6)]),
    sh(sec(302), "dark", "under", b21_round("the last light stays behind him, then there is nothing round him any more", 48, 328, 2.9, 2.45, 1.12, 38, .55),
       dict(Y=b21_way("b21_drk", (-1, 3.55, 1.25, -14), (-.9, 8.23, -.05, -14, 6.5))), look=("underlight", "underdark", .4, 3.0), z=dict(Y=[(0, .40), (4.5, .32)]), glove=dict(Y=0), ache=[(0, .8), (2.2, .55), (3.6, 1.0)], fingers=dict(Y="open"),
       fx=[drift(), bub((4.7, .9, 1.7), 12)]),
    sh(sec(306.5), "closed", "under", hold((7.0, -1.9, .55), (.98, -2.05, 1.88), 52, "the way back closes, and there is only forward"),
       dict(Y=b21_way("b21_cls", (-1, 3.95, -2.50, 176), (1.50, 4.05, -2.42, 52, .85))), look=("underlight", "underdark", -1.2, 1.3), lay=dict(slab1=[(0, (-3.5, 1.7, 2.86))]), size=dict(slab1=1.8), z=dict(Y=[(0, .10), (2.5, .16)]), glove=dict(Y=0), lid=[(0, .06), (.15, .06), (1.30, 1)], soft=.12, without=(None, "lightB", "lightE"), hit=[1.28], hitk=.35, ache=[(0, .25), (1.3, .25), (2.1, 1.0)], fingers=dict(Y="open"),
       fx=[drift(), bub((3.8, -2.4, 1.75), 9)]),
]
