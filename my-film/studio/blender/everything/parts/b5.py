"""Part b5: the scenes splash, overroof, standup, wetrun. Everything in ../shots.py can be used here as it is. New names begin with b5_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- rain falls in front of the shelter and behind it, never under its roof
def b5_rain(front=150, back=110): return [rain(n=front, at=(0, 4.1, 0)), rain(n=back, at=(0, -6.9, 0), seed=5)]
def b5_drop(x, y, land, high, fall=.42, size=.36): return dict(k="bead", at=(x, y, .01), land=land, fall=fall, high=high, size=size)
def b5_with(who, keys, why, hand=.35):
    """a path of the camera that counts from the ground under somebody: keys like travel()"""
    q = travel(keys, why)["fn"]
    def f(c, t): x, y, z, k = c["where"](who, t); o = Vector((x, y, z)); p, a, l, r = q(c, t); return o + p, o + a, l, r
    return dict(move="travel", why=why, fn=f, hand=hand)
# ---- the bus: V metres a second, its rear wheel throws the water over the kerb while it passes
b5_V, b5_B = 13.4, -11.6
b5_wheel = lambda x: round((x + 2.5 - b5_B) / b5_V, 3)         # when the rear wheel is at x
b5_wave = [dict(k="spray", t=b5_wheel(x) + .02 * (i % 2), at=(x, .62 - .08 * (i % 3), 0), size=2.0 + .35 * (i % 2), n=80, dur=1.05, lean=(.16, -1.45), col="#cfe0ff", sheet="#a9c4f0", seed=i * 17) for i, x in enumerate((-2.4, -1.8, -1.2, -.6, 0., .6, 1.2, 1.8, 2.4))]
b5_HIT = 1.50
# ---- much too fast: first the arms swing, then he has lost them
b5_T0 = -.85
b5_run = [(b5_T0, "b5_wild", -15.0, -1.2, 0), (b5_T0 + .05, "stand", 18.6, -1.2, 0, 5.60)]      # on the way the first name goes on playing: that are his arms
def b5_lands(keys):
    """[(second, x, y, foot), ...] every step of a run, worked out by the same machine that moves him"""
    a = SMO.Actor([(k[0], "stand", *k[2:]) for k in keys], lambda t: 1., None, 1.08); return sorted({(round(c[1], 3), round(c[0][0] + .06, 3), round(c[0][1], 3), f) for i in a.W for f in (0, 1) for c in a.contacts(i, f)[1:]})
b5_S_ = b5_lands(b5_run)
b5_PUD = [(-8.2, 1.15), (0., 1.1), (8.4, 1.15)]
def b5_water(S, t1):
    """small water at every step, a real splash where he hits a puddle"""
    o = []
    for i, (t, x, y, f) in enumerate(S):
        if not 0 <= t < t1: continue
        big = any(abs(x - a) < r * .85 for a, r in b5_PUD); o.append(dict(k="spray", t=t, at=(x, y, 0.), size=1.15 if big else .5, n=90 if big else 30, lean=(-.24, -.06), col="#cfe0ff", sheet="#a9c4f0", dur=.62 if big else .45, seed=i * 13))
    return o
b5_w = lambda h1, h2, **k: P_(**{**dict(hip=(.02, 0, .90), lean=-.12, curl=-.3, nod=-.06, brow=1., wide=1.35, hands=two(h1, h2)), **k})
b5_busy = SMO.BUSY.add("b5_wild")                              # his arms do what they want and do not swing with the steps
b5_mir = lambda h, f: h if f else [(q[0], -q[1], q[2]) for q in h[::-1]]
def b5_arms(f, u):
    """arms at the landing of foot f (0 left, 1 right). u = 0: a hard sprint, the other arm in front; u = 1: both arms fly round, he can hardly stay on his feet"""
    h = [tuple(mix(a, b, u) for a, b in zip(p, q)) for p, q in zip(b5_mir([(.42, .14, 1.32), (-.36, -.24, 1.02)], f), b5_mir([(.30, .44, 1.74), (-.30, -.50, 1.30)], f))]; s = 1 if f else -1
    return P_(hip=(.02, 0, .90), lean=mix(.02, -.13, u), curl=mix(.1, -.35, u), nod=-.06, side=-.08 * s * u, tilt=.09 * s * u, brow=mix(.4, 1.1, u), wide=mix(1., 1.4, u), hands=h, el=[tuple(mix(a, b, u) for a, b in zip((-.75, .22, -.95), (-.25, .9, -.4)))] * 2)
b5_clip = A.CLIPS.update(b5_wild=("once", 6., [(0, b5_arms(1, 0.), "s")] + [(round(t - b5_T0, 3), b5_arms(f, ss((t - 1.05) / .9)), "s") for t, x, y, f in b5_S_ if t > b5_T0 + .1 and t < 4.6]))
b5_lap = two((.32, .11, .70), (.32, -.11, .70))
POSES = dict(
    # the bench: he has just dropped onto it, hopes for one second, gets the water
    b5_plump=Q("sitslump", hip=(0, 0, .545), lean=.46, nod=.40, hands=b5_lap),
    b5_hope=Q("sit", hip=(.03, 0, .565), lean=.16, nod=-.04, brow=.7, wide=1.25, hands=b5_lap),
    b5_hit=Q("sit", hip=(-.02, 0, .555), lean=.02, curl=1.3, nod=.30, brow=1.2, wide=.10, hands=b5_lap),
    b5_soak=Q("sit", hip=(0, 0, .555), lean=.16, curl=1.0, nod=.16, brow=.9, wide=.75, hands=b5_lap),
    b5_show=Q("sit", lean=.06, yaw=.45, tilt=.06, hands=two((.34, .44, 1.14), (.30, -.13, .70))),
    b5_showwet=Q("sit", lean=.02, curl=.6, nod=.10, wide=.12, hands=two((.34, .42, 1.10), (.30, -.13, .70))),
    b5_showstill=Q("sit", lean=.03, curl=.3, nod=.02, wide=.9, hands=two((.34, .42, 1.09), (.30, -.13, .70))),
    # he sees the hill: the back becomes long, the head goes back
    b5_half=Q("sit", lean=.22, curl=.8, nod=.12, hands=b5_lap),
    b5_see=Q("sit", hip=(.02, 0, .57), lean=-.03, curl=-.6, nod=-.28, brow=.5, wide=1.3, hands=sym(.27, .15, .70)),
    # getting up: weight over the feet, hands push on the knees
    b5_lean=Q("sit", hip=(.12, 0, .575), lean=.74, curl=.3, nod=-.35, hands=sym(.44, .14, .60)),
    b5_push=P_(hip=(-.12, 0, .72), lean=.62, curl=.3, nod=-.30, hands=sym(.10, .15, .56), feet=sym(-.03, .11, 0)),
    b5_tall=P_(hip=(0, 0, .925), lean=-.06, curl=-.55, nod=-.10, hands=sym(.02, .23, .81), feet=sym(-.03, .11, 0)),
    # the shadow reaches over to the empty half of the bench
    b5_pat0=Q("sit", lean=.08, side=-.12, yaw=-.55, hands=two((.28, .14, .70), (.24, -.62, .98))),
    b5_pat1=Q("sit", lean=.12, side=-.36, yaw=-.55, nod=.10, hands=two((.30, .10, .71), (.20, -.84, .575))),
    b5_pat2=Q("sit", lean=.14, curl=.6, side=-.34, yaw=-.55, nod=.26, hands=two((.30, .10, .71), (.20, -.84, .57))),
    b5_sink=Q("sit", hip=(0, 0, .55), lean=.18, curl=1.1, nod=.16))
b5_dusk = [dict(k="halo", t=-3, dur=.1, at=(6, 104, 44), dz=0, r=120, a=.80, col="#c47a96"), dict(k="halo", t=-3, dur=.1, at=(6, 102, 34), dz=0, r=66, a=.90, col="#f0a480")]      # the last light of the day behind the hill, the same as over the slope
b5_S, b5_Y = SEATS["shadow"], SEATS["him"]
SHOTS = [
    sh(sec(58.8), "splash", "busstop", hold((0., 4.45, 1.50), (0, -1.2, .98), 55, "the still camera lets the bus make the joke"),
       dict(S=[(-1, "sit", *b5_S), (.02, "b5_show", *b5_S, .34), (b5_HIT, "b5_showwet", *b5_S, .10), (1.86, "b5_showstill", *b5_S, .30), (2.40, "sit", *b5_S, .50)],
            Y=[(-1, "b5_plump", *b5_Y), (-.12, "sitslump", *b5_Y, .28), (.28, "b5_hope", *b5_Y, .26), (b5_HIT, "b5_hit", *b5_Y, .09), (1.95, "b5_soak", *b5_Y, .40), (2.45, "sitslump", *b5_Y, .45)]),
       go=dict(bus=[(0, b5_B, 2.1, 0), (3.2, b5_B + b5_V * 3.2, 2.1, 0, (0, 0))]), smile=dict(S=[(0, .6), (b5_HIT, .6), (b5_HIT + .12, 0)]),
       eyes=dict(Y=[(0, None), (.26, (-6, 2.1, 1.7)), (.80, (0, 2.1, 1.6)), (1.05, (7, 2.1, 1.7)), (b5_HIT, None)], S=[(0, None), (.15, (-6, 2.1, 1.7)), (b5_HIT, None), (2.15, "Y")]),
       fx=[*b5_rain(), *b5_wave, *[dict(k="spray", t=b5_HIT + .02 * i, at=q, size=.8, n=60, dur=.6, lean=(0, .35), col="#dfeaff", sheet="#b9cff4", seed=91 + i) for i, q in enumerate(((.45, -.98, 1.02), (-.45, -.98, 1.02), (.30, -.86, .60), (-.58, -.86, .60)))],
           *[b5_drop(*q) for q in ((.40, -.84, 1.92, 1.0), (-.52, -.86, 2.02, 1.0), (-.87, -.90, 2.10, 1.05), (.62, -1.02, 2.20, .42, .28), (-.30, -1.02, 2.32, .42, .28), (.36, -.82, 2.42, 1.0), (-.87, -.90, 2.52, 1.05), (.10, -.42, 2.12, 2.3, .62), (-1.05, -.42, 2.36, 2.3, .62), (1.10, -.42, 2.62, 2.3, .62), (.52, -.84, 2.80, 1.0), (-.45, -.86, 2.72, 1.0))]]),
    sh(word("s8", None, -.1), "overroof", "busstop", push((-.14, -4.25, 1.14), (.10, 8., 1.95), 50, "under the roof edge the hill comes up behind his head, it was there all the time", to=((-.02, -2.62, .86), (.40, 8., 4.22), 53), t=(.02, .82), ease=(.35, .5), hand=.12),
       dict(S=[(-1, "sit", *b5_S), (1.45, "b5_sink", *b5_S, .80)], Y=[(-1, "sitslump", *b5_Y), (.45, "b5_half", *b5_Y, .45), (1.15, "b5_see", *b5_Y, .60)]), eyes=dict(Y=[(0, None), (1.05, (6, 84, 44))]),
       fx=[*b5_dusk, *b5_rain(170, 0)[:1], b5_drop(.40, -.84, .5, 1.0), b5_drop(-.52, -.86, .9, 1.0)], focus=[(0, "Y"), (1.2, "Y"), (1.9, 40.)], fstop=4.),
    sh(word("s8", "And", -.1), "standup", "busstop", push((-.10, 4.30, 1.15), (.10, -1.0, 1.02), 53, "he leaves the picture, we stay with the shadow and the empty place it cannot understand", to=((-.02, 2.75, 1.05), (-.10, -1.2, .92), 53), t=(.42, 1.), hand=.1),
       dict(S=[(-1, "sit", *b5_S), (.62, "b5_pat0", *b5_S, .26), (.94, "b5_pat1", *b5_S, .14), (1.12, "b5_pat0", *b5_S, .18), (1.36, "b5_pat1", *b5_S, .14), (1.56, "b5_pat0", *b5_S, .20), (2.05, "b5_pat1", *b5_S, .18), (2.45, "b5_pat0", *b5_S, .30), (3.00, "b5_pat1", *b5_S, .22), (3.30, "b5_pat2", *b5_S, .40)],
            Y=[(-1, "b5_see", *b5_Y), (.06, "b5_lean", *b5_Y, .30), (.38, "b5_push", .45, -.82, 90, .24), (.62, "b5_tall", .45, -.82, 90, .34), (1.20, "b5_tall", .62, -.46, 40, .32), (1.50, "stand", 5.2, -.20, 0, 2.45)]),
       eyes=dict(Y=[(0, (6, 84, 44)), (.10, None), (.70, (6, 84, 44)), (1.20, None)], S=[(0, "Y"), (2.95, (.09, -1.25, .5))]), smile=dict(S=[(0, .45), (1.5, .45), (2.3, 0)]), vio=dict(S=1.8), focus="S", fstop=8.,
       fx=[*b5_rain(), breath(every=.8, size=.6), *[b5_drop(*q) for q in ((.40, -.60, .80, 1.1), (.60, -1.02, .55, .42, .28), (.42, -1.02, 1.5, .42, .28), (.10, -.42, 1.2, 2.3, .62), (-1.05, -.42, 2.1, 2.3, .62), (-.52, -.86, 1.9, 1.0), (.55, -1.02, 2.7, .42, .28), (.95, -.42, 3.2, 2.3, .62))]]),
    sh(sec(68.2), "wetrun", "road", b5_with("Y", [(0, (.95, -2.75, .26), (.34, 0, .84), 35), (.46, (1.05, -3.2, .55), (.44, 0, .98), 35), (1., (.95, -3.6, .85), (.42, 0, 1.04), 34)], "from the new shoes in the water up to his arms: he is much too fast"),
       dict(Y=b5_run), feet=NEW, belt=NOBELT, fx=[rain(who="Y"), *b5_water(b5_S_, 3.8), breath(every=.42, size=.6)], blur=.4),
]
