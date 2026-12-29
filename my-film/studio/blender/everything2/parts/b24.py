"""Part b24: the scenes f3, f4, weak, knock, farlight. Everything in ../shots.py can be used here as it is. New names begin with b24_ . See studio/tools/parts.py.
Under water every body is one movement over the whole scene (b24_play, b24_carry, b24_borne): he and she are worked out on the same clock, so his arm stays on her."""
import math
from storykit import P, PO, sym
from cinema import *
# ------------------------------------------------------------------ the engine of the water scenes
def b24_clip(fn, end=5.): return ("once", end + 1, [(i / 30, fn(i / 30 - 1), "l") for i in range(int(end * 30) + 31)])      # second 1 of the clip = first picture of the scene
def b24_way(clip, *K):
    """one clip all the time, only the way changes: (second, x, y, degrees, seconds), in pieces of a tenth of a second"""
    o, a = [(K[0][0], clip, *K[0][1:4])], K[0][1:4]
    for t, x, y, d, T in K[1:]:
        n = max(1, round(T / .1))
        for i in range(n): u = (i + 1) / n; q = round(t + T * i / n, 4); o.append((q, f"{clip}@1+{q - K[0][0]:.4f}", mix(a[0], x, u), mix(a[1], y, u), mix(a[2], d, u), T / n))
        a = (x, y, d)
    return o
def b24_play(K, kick, shiver, ph=0.):
    """poses (second, pose, seconds) that melt into each other, and over them the water: legs that drift (kick = keys), a body that shivers (shiver = keys)"""
    def f(t):
        p = K[0][1]
        for a, q, d in K[1:]: p = A.mixp(p, q, ss(clamp((t - a) / d)))
        k, v, s, c = b24_line(kick, t), b24_line(shiver, t), math.sin(t * 3.4 + ph), math.cos(t * 2.3 + ph); j = v * math.sin(t * 39 + ph); H, F = p["hands"], p["feet"]
        return dict(p, lean=p["lean"] + .02 * c, curl=p["curl"] + j * 3, nod=p["nod"] + .03 * s + j * 2, hands=[(H[0][0], H[0][1], H[0][2] + .008 * s), (H[1][0] + .012 * c + j, H[1][1] - .008 * s, H[1][2] + .010 * s + j)], feet=[(F[0][0] + k * s, F[0][1], F[0][2] + .3 * k * c), (F[1][0] - k * s, F[1][1], F[1][2] - .3 * k * c)])
    return f
def b24_line(K, x):
    for (a, p), (b, q) in zip(K, K[1:]):
        if x <= b: u = clamp((x - a) / (b - a)); return tuple(mix(m, n, u) for m, n in zip(p, q)) if isinstance(p, tuple) else mix(p, q, ss(u))
    return K[-1][1]
b24_AIR = dict(hip=(0, 0, .92), toe=(.9, .9))
# ------------------------------------------------------------------ weak: he folds round her, the right arm slides off, they sink, he looks up
b24_w0 = P(**b24_AIR, lean=-.12, curl=-.3, nod=-.32, hands=[(.52, .17, 1.08), (.50, -.13, 1.22)], feet=[(-.10, .10, .16), (.04, -.10, .12)])
b24_w1 = P(**b24_AIR, lean=.20, curl=.9, nod=.42, hands=[(.54, .18, 1.04), (.52, -.13, 1.12)], feet=[(.06, .10, .22), (.16, -.10, .30)])
b24_w2 = P(**b24_AIR, lean=.14, curl=.8, nod=.46, side=.05, hands=[(.52, .17, .98), (.12, -.24, .77)], feet=[(-.06, .10, .11), (.06, -.10, .09)])
b24_w3 = P(**b24_AIR, lean=-.12, curl=.0, nod=-.55, hands=[(.53, .17, 1.02), (.26, -.24, .96)], feet=[(-.14, .10, .13), (-.02, -.10, .10)])
b24_j0 = P(**b24_AIR, lean=.05, curl=.3, nod=.36, hands=[(.10, .24, .80), (.12, -.24, .82)], feet=[(-.16, .10, .14), (-.24, -.10, .20)])
b24_j1 = P(**b24_AIR, lean=-.04, curl=.2, nod=-.05, tilt=.16, hands=[(.02, .24, .77), (.04, -.24, .78)], feet=[(-.08, .10, .10), (-.16, -.10, .14)])
b24_j2 = P(**b24_AIR, lean=-.08, curl=.1, nod=-.18, tilt=.22, hands=[(-.02, .26, .80), (.00, -.26, .82)], feet=[(-.04, .10, .09), (-.10, -.10, .12)])
# ------------------------------------------------------------------ knock: the ice is z 3, the wrist reaches it at 2.90
b24_k0 = P(**b24_AIR, lean=.03, nod=-.34, hands=[(.52, .17, 1.08), (.20, -.30, 1.42)], el=[(-.25, .8, -.5), (-.3, -.6, -.9)], feet=[(-.06, .10, .20), (.08, -.10, .24)])
b24_k1 = P(**b24_AIR, lean=-.04, nod=-.45, hands=[(.52, .17, 1.08), (.09, -.20, 1.955)], el=[(-.25, .8, -.5), (.2, -.9, -.2)], feet=[(-.14, .10, .11), (-.02, -.10, .07)])
b24_k2 = P(**b24_AIR, lean=.05, curl=.4, nod=-.02, hands=[(.52, .17, 1.08), (.08, -.20, 1.950)], el=[(-.25, .8, -.5), (.2, -.9, -.2)], feet=[(-.08, .10, .12), (.04, -.10, .10)])
b24_k3 = P(**b24_AIR, lean=-.22, side=-.03, nod=-.12, yaw=1.15, tw=.30, hands=[(.44, .17, 1.10), (.02, -.20, 1.940)], el=[(-.25, .8, -.5), (.2, -.9, -.2)], feet=[(-.02, .10, .14), (.10, -.10, .16)])
# ------------------------------------------------------------------ farlight: he lies in the water, the left arm round her, the right arm pulls
b24_STROKE = [(0, (.94, .17, 1.16)), (.14, (.95, .17, 1.15)), (.30, (.84, .28, .88)), (.43, (.46, .33, .66)), (.55, (.04, .30, .74)), (.65, (-.06, .27, .86)), (.78, (.20, .27, .88)), (.90, (.62, .25, .98)), (1, (.94, .17, 1.16))]
def b24_pull(ph): Q_ = [b24_line(b24_STROKE, (ph + d) % 1) for d in (-.07, -.045, -.02, 0, .02, .045, .07)]; return tuple(sum(q[i] for q in Q_) / 7 for i in range(3))
def b24_leg(sy, down, D, toe, hip, lean):
    """foot of a stretched leg: down = degrees under the horizontal, D = hip to ankle"""
    a = math.radians(down); h = .75 * lean; x, z = hip[0] - .03 * math.sin(h) - D * math.cos(a), hip[2] - .03 * math.cos(h) - D * math.sin(a); c, s = math.cos(toe), math.sin(toe); return (x - .10 + .10 * c - .088 * s, sy * .085, z - .012 - .10 * s - .088 * c)
def b24_go(t): return .05 * math.sin(2 * PI * (.12 + t / 1.25 - .47))          # every pull carries both a little forward
def b24_carry(t):
    n = .12 + t / 1.25; f = 4 * PI * n; go, lean, R, feet, toe = b24_go(t), 1.08 + .03 * math.sin(f + .6), b24_pull(n % 1), [], []; hip = (go, 0, .92 + .012 * math.sin(f))
    for sy, o in ((1, 0.), (-1, PI)): g = f + o; tt = 2.0 + .22 * math.sin(g); toe.append(tt); feet.append(b24_leg(sy, 36 + 11 * math.cos(g), .80 - .045 * max(0., math.cos(g - 1.25 * PI)) ** 2, tt, hip, lean))
    return P(hip=hip, lean=lean, curl=.15, nod=-.62 - .06 * math.sin(2 * PI * n), tw=-.14 * math.sin(2 * PI * (n + .30)), hands=[(.27 + go, .49, .84), (R[0] + go, -R[1], R[2])], el=[(-.3, 1, .25), (-.05, -1, .12)], feet=feet, toe=tuple(toe))
def b24_borne(t):
    s, c = math.sin(t * 5.03), math.cos(t * 5.03 + .5); return P(hip=(b24_go(t) / .95, 0, .92), lean=.98, curl=.45, nod=.10 + .05 * s, tilt=.10, hands=[(-.04 + .04 * s, .16, .76 + .02 * c), (.10 + .05 * c, -.20, .68 + .02 * s)], el=[(-.95, .25, -.3), (-.95, -.25, -.3)], feet=[(-.66, .10, .47 + .04 * s), (-.62, -.10, .38 + .04 * c)], toe=(1.3, 1.3))
b24_CLIPS = dict(
    b24_weak=b24_clip(b24_play([(0, b24_w0, 1), (.30, b24_w1, .85), (1.30, b24_w2, .80), (2.45, b24_w3, .85)], [(0, .07), (1.2, .05), (2.0, .02), (3.5, .03)], [(0, .012), (1.2, .009), (2.2, .003), (4, .004)])),
    b24_limp=b24_clip(b24_play([(0, b24_j0, 1), (.55, b24_j1, 1.1), (1.8, b24_j2, 1.4)], [(0, .02), (3, .03)], [(0, 0.), (3, 0.)], 1.1)),
    b24_knock=b24_clip(b24_play([(0, b24_k0, 1), (0, b24_k1, .15), (.32, b24_k0, .36), (.82, b24_k1, .14), (1.15, b24_k2, .45), (1.72, b24_k3, .50)], [(0, .05), (1.0, .05), (1.6, .025), (3, .04)], [(0, .003), (1.2, .003), (1.5, .007), (3, .007)])),
    b24_held=b24_clip(b24_play([(0, b24_j1, 1)], [(0, .03), (3, .03)], [(0, 0.), (3, 0.)], .4)),
    b24_swim=b24_clip(b24_carry), b24_towed=b24_clip(b24_borne))
b24_FL = dict(hip=(-.05, 0, .15), feet=[(.40, .14, 0), (.34, -.14, 0)], el=[(0, 1, -.35), (0, -1, -.35)])
POSES = dict(
    b24_c0=P(**b24_FL, lean=.60, curl=1.35, nod=.58, hands=sym(.47, .08, .50)),
    b24_c1=P(**b24_FL, lean=.70, curl=1.75, nod=.66, hands=sym(.50, .08, .44)),
    b24_c2=P(**b24_FL, lean=.55, curl=1.15, nod=.54, hands=sym(.42, .08, .45)))
BUSY = {"b24_c0", "b24_c1", "b24_c2"}
b24_reg = [A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b24_CLIPS.items()}), A.CLIPS.update(b24_CLIPS), A.AIRY.update(b24_CLIPS), SMO.BUSY.update(b24_CLIPS), A.LOW.update({"b24_c0", "b24_c1", "b24_c2"})]
SHOTS = [
    sh(sec(328.2), "f3", "kitchen", hold(*C_CRY, "the grief he sent away comes back"),
       dict(Y=[st("b24_c0", *FLOOR), (-.04, "b24_c1", *FLOOR, .11), (.08, "b24_c0", *FLOOR, .09), (.17, "b24_c1", *FLOOR, .09), (.26, "b24_c2", *FLOOR, .10), (.36, "b24_c1", *FLOOR, .10), (.46, "b24_c0", *FLOOR, .10)]), look="kitnight", show=("caphook",), clock=4),
    sh(sec(328.7), "f4", "porch", hold(*C_PORCH, "the goodbye he forgot comes back"),
       dict(J=[st("p_chest", 5.3, .22, 4), (-.9, "p_chest", 8.1, .42, 4, 2.5)]), scale=dict(J=[(0, 1), (.24, 1), (.242, .001)]), show=("prints",), fx=[snow(80)]),
    sh(word("s48", "And", -.1), "weak", "under", hold((12.0, -3.05, 1.00), (11.95, 0, .88), 38, "now he is only a boy in cold water"),
       dict(Y=b24_way("b24_weak", (-1, 11.66, -.02, 0), (.3, 11.70, -.02, 0, .8)), J=b24_way("b24_limp", (-1, 12.22, .09, 180))), soft=1.5,
       z=dict(Y=[(0, .16), (.7, .16), (3.4, -.45)], J=[(0, .18), (.7, .18), (3.4, -.43)]), glove=dict(Y=0), hatoff=dict(J=1), ache=[(0, .4), (1.5, .4), (2.4, .12)], frost=1, fingers=dict(Y="open"),
       fx=[drift(v=.4), bub((11.88, -.1, 1.85), 16), bub((11.72, -.1, 1.45), 9, t=2.75)]),
    sh(word("s49", None, -.1), "knock", "under", hold((11.45, -2.45, 1.72), (9.78, .05, 2.42), 43, "the same fist that broke everything breaks nothing"),
       dict(Y=b24_way("b24_knock", (-1, 9.9, 0, 0)), J=b24_way("b24_held", (-1, 10.46, .11, 180))), soft=1.5,
       z=dict(Y=[(0, .90), (.15, .95), (.42, .88), (.82, .89), (.96, .95), (1.25, .93), (1.6, .95)], J=[(0, .92), (.18, .96), (.48, .89), (.85, .90), (1.0, .96), (1.3, .94), (1.65, .96)]), hit=[.14, .95], hitk=.45, lay=dict(slab1=[(0, (9.95, .25, 3.195, 0, 0, 20))], slab2=[(0, (8.1, 1.0, 3.11, 0, 0, 100))], slab3=[(0, (11.6, 1.3, 3.12, 0, 0, 200))]), size=dict(slab1=2.5, slab2=1.8, slab3=1.9), glove=dict(Y=0), hatoff=dict(J=1), frost=1, ache=.3, fingers=dict(Y="grip"),
       fx=[drift(v=.5), dict(k="ring", t=.14, at=(9.98, -.20, 2.92), size=.35, flat=1, col="#9fd0e8", dur=.6), dict(k="ring", t=.95, at=(9.98, -.20, 2.92), size=.28, flat=1, col="#9fd0e8", dur=.6), bub((9.98, -.22, 2.75), 8, t=.14), bub((9.98, -.22, 2.75), 7, t=.95), bub((10.05, -.1, 2.5), 8, t=1.45)]),
    sh(sec(335.5), "farlight", "under", hold((5.55, -4.6, 1.10), (5.30, .6, 1.62), 33, "the only light is far, and he has two people to carry"),
       dict(Y=b24_way("b24_swim", (-1, 8.55, .02, 165), (-.9, 4.10, 1.21, 165, 3.7)), J=b24_way("b24_towed", (-1, 8.425, -.215, 165), (-.9, 3.975, .975, 165, 3.7))), look=("underdark", "underlight", .9, 2.8), soft=1.4,
       z=dict(Y=[(0, .62), (2.7, 1.0)], J=[(0, .38), (2.7, .76)]), glove=dict(Y=0), hatoff=dict(J=1), frost=1, ache=.3, fx=[drift(v=.5), bub((6.9, .4, 1.9), 10, t=.3), bub((5.3, .8, 2.1), 10, t=1.5)]),
]
