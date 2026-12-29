"""Part b34: the scenes small, backs, view. Everything in ../shots.py can be used here as it is. New names begin with b34_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b34_G = (-1.03, -.72, 90)          # where the shadow sits: in the grass between the bench and the road
def b34_gold(n, t0, t1, seed=5, r=3.4, a=.62):
    """the city catches the sun: soft gold lights over its houses, the far ones first, then nearer and nearer to us"""
    R = random.Random(seed); O = []
    for i in range(n):
        u = i / max(1, n - 1); y = mix(135., 48., u ** .8)
        O.append(dict(k="halo", t=round(mix(t0, t1, u), 3), at=(clamp(R.uniform(-.44, .46) * y, -46., 46.), y, mix(-19., -22., u)), dz=0., r=r * R.uniform(.7, 1.3) * mix(1.7, 1., u), a=a, col="#ffab38", dur=.9))
    return O
def b34_wash(t0, t1):
    """behind the single lights the whole district turns warm, row after row"""
    return [dict(k="halo", t=round(mix(t0, t1, i / 6), 3), at=((-22., 24., 0., -34., 32., -12., 18.)[i], 130. - 13. * i, -23.), dz=0., r=30. - 1.6 * i, a=.50, col="#ff9a2e", dur=1.6) for i in range(7)]
def b34_sun(t, d): return [dict(k="halo", t=t, at=(26., 165., 8.), dz=0., r=44., a=.62, col="#ffd078", dur=d), dict(k="halo", t=t, at=(26., 164., 8.), dz=0., r=15., a=.95, col="#fff3c4", dur=d)]
def b34_bird(x, y, z, vx, vz, size, ph=0., T0=0.):
    """a small dark bird far out over the city: it sinks and climbs with every beat of its wings, then glides"""
    T = [(i * .28, i) for i in range(30)]; beat = lambda i: (1. if i % 2 else .62) if (i + int(ph)) % 10 < 6 else .80
    return dict(t="~", at=[(t, (x + vx * (t - T0), y, z + vz * t + .10 * math.sin(i * 1.3 + ph))) for t, i in T], size=[(t, .30 * size * beat(i)) for t, i in T], grey=1, lum=.03, light=0.)
b34_wind = dict(k="leaves", n=16)
POSES = dict(
    b34_puff=P_(hip=(-.05, 0, .80), lean=.62, curl=.9, nod=-.05, hands=two((.24, .17, .50), (.24, -.17, .50)), feet=A.APART, brow=1.1, wide=.8),
    b34_puff2=P_(hip=(-.05, 0, .77), lean=.74, curl=1.3, nod=.20, hands=two((.24, .17, .48), (.24, -.17, .48)), feet=A.APART, brow=1.1, wide=.6),
    b34_ask=P_(hip=(-.02, 0, .86), lean=.08, curl=.2, nod=-.45, yaw=.30, hands=sym(.16, .20, .84), feet=A.APART, brow=1.2, wide=1.2),
    b34_plop=P_(hip=(-.05, 0, .15), feet=two((.44, .14, 0), (.40, -.15, 0)), hands=two((-.24, .22, .06), (-.24, -.22, .06)), lean=-.16, curl=.3, nod=-.10, brow=.6),
    b34_rest=P_(hip=(-.05, 0, .15), feet=two((.40, .12, 0), (.36, -.13, 0)), hands=two((.28, .10, .42), (.28, -.08, .42)), lean=.14, curl=.8, nod=-.12, brow=.4),
    b34_down=Q("sit", hip=(0, 0, .566), lean=.04, curl=.2, yaw=-1.05, nod=.30, hands=sym(.25, .13, .70)),
    b34_near=Q("sit", hip=(0, 0, .566), lean=-.06, side=-.10, tilt=-.24, nod=-.04, hands=sym(.25, .13, .70)),
    b34_near2=Q("sit", hip=(0, 0, .566), lean=-.08, side=.05, tilt=.12, nod=-.10, hands=sym(.25, .13, .70)))
SHOTS = [
    sh(sec(532), "small", "summit", push((-1.05, -3.75, 1.08), (-1.50, .4, .82), 40, "even the shadow may sit down now, it is only small", by=.08), dict(R=[(-1, "e_bench", *BL), (4.2, "b34_near", *BL, .9)], Y=[(-1, "b33_sun", *BR), (2.0, "b34_down", *BR, .55), (4.0, "e_bench", *BR, .8)], S=[(-.75, "tired", 1.95, -1.15, 175), (-.7, "tired", -.80, -.80, 175, 2.5), (1.85, "b34_puff", *b34_G[:2], 160, .30), (2.2, "b34_puff2", *b34_G[:2], 160, .35), (2.6, "b34_puff", *b34_G[:2], 160, .30), (2.95, "b34_ask", *b34_G[:2], 140, .35), (3.65, "b34_plop", *b34_G, .50), (4.45, "b34_rest", *b34_G, .70)]), scale=dict(S=.38), vio=dict(S=.5), sun=[(0, .965), (5.8, .975)], feet=WORN, eyes=dict(Y=[(2.2, "S"), (4.0, None)], S=[(2.9, "Y"), (3.9, None)]), fx=[MOTES, b34_wind, breath("S", every=.6, size=.35, dur=4.)]),
    sh(word("s51", None, -.2), "backs", "summit", crane((-1.70, -3.25, 1.30), (-1.66, 2.0, 1.12), ((-1.50, -5.0, 3.35), (-.4, 12., -.6)), 34, "we rise behind three small backs until the city is bigger than all of it"), dict(R=[(-1, "b34_near", *BL)], Y=[(-1, "e_bench", *BR), (.7, "b34_near2", *BR, 1.0)], S=[(-1, "b34_rest", *b34_G), (1.4, "b34_plop", *b34_G, .8)]), scale=dict(S=.38), vio=dict(S=.5), sun=[(0, .975), (5.2, .99)], feet=WORN, noant=1, noblob=1, num=[b34_bird(-11., 20., 4.6, 2.6, .12, .9)], fx=[*b34_sun(.2, 4.6), *b34_wash(.4, 3.6), *b34_gold(34, .5, 4.4), MOTES, b34_wind]),
    sh(sec(543), "view", "summit", travel([(0, (-2.0, -3.3, 2.15), (-4.5, 40., -3.5), 36), (.45, (-1.6, -.4, 3.15), (-1., 40., -3.0), 35), (1., (-.6, 3.3, 5.2), (5., 40., 1.0), 36)], "over their heads and on, until there is only the view that he had missed", hand=.12), dict(R=[(-1, "b34_near", *BL)], Y=[(-1, "b34_near2", *BR)], S=[(-1, "b34_plop", *b34_G)]), scale=dict(S=.38), vio=dict(S=.5), sun=[(0, .99), (7., 1.)], feet=WORN, noant=1, noblob=1, num=[b34_bird(-13., 24., 2.6, 3.4, .32, 1.3), b34_bird(-16.5, 27., 3.9, 3.5, .30, 1.1, 4.)], fx=[*b34_sun(-6., 1.), *b34_wash(-6., -3.), *b34_gold(34, -4., -1.), *b34_gold(16, .3, 5.5, 9), b34_wind, dict(k="motes", n=40)]),
]
