"""Part r3a: the scenes last, back, point. Everything in ../shots.py can be used here as it is. New names begin with r3a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r3a_K = .95 * .835
def r3a_p(x, deg, B, L, R, low, h, hands, **k):
    """x: place in the scene (it only decides how high the body may stand: the engine keeps the hips under .93 over that place). B, L, R: x of the hips and of the shoes in the world.
    low: height of the step the hips are measured from. h: hips above it, in the measure of the body (.93 = legs straight, so no knee goes into the next stone)"""
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); F = []
    for X_, q in ((L, 1), (R, -1)): dx, dy = X_ + s * q * .10 * r3a_K - x, c * q * .15 * r3a_K; F.append(((c * dx + s * dy) / r3a_K, (-s * dx + c * dy) / r3a_K, 0))
    b = (B - x) / r3a_K; up = (low - RISE * ((x - X(-2)) / TREAD + 1)) / r3a_K
    return P(hip=(b * c, -b * s, h + up), hands=[(q[0] + b * c, q[1] - b * s, q[2] + up) for q in hands], feet=F, **k)
# the shoes on the last step: whole sole on the stone, a hand's width before the landing. They stay on this spot in both scenes
r3a_L, r3a_R, r3a_LOW = 3.10, 3.107, 2.72
r3a_X0, r3a_X1 = 2.92, 2.94          # places of the body while the shoes stand on two steps
POSES = dict(
    r3a_step=r3a_p(r3a_X0, -6, 2.81, 2.69, r3a_R, top(2), .93, [(.20, .38, .98), (.00, -.40, .90)], lean=.18, nod=-.16),
    r3a_stand=r3a_p(X(3), -8, 3.05, r3a_L, r3a_R, top(3), .92, [(.08, .40, .90), (.06, -.42, .90)], lean=.03, nod=-.18),
    r3a_reach=r3a_p(X(3), -8, 3.06, r3a_L, r3a_R, top(3), .93, [(.34, .34, 1.42), (-.04, -.42, .88)], lean=.05, nod=-.14),
    r3a_strain=r3a_p(X(3), -8, 3.08, r3a_L, r3a_R, top(3), .93, [(.28, .36, 1.68), (-.12, -.44, .88)], lean=.12, nod=-.20),
    # back: he stands on both feet while he looks round. Then one short step down with the near foot, the other one stays where it is
    r3a_letgo=r3a_p(X(3), -14, 3.05, r3a_L, r3a_R, top(3), .93, [(.16, .34, 1.40), (.02, -.40, .88)], nod=-.10, yaw=-.35),
    r3a_look=r3a_p(X(3), -20, 3.05, r3a_L, r3a_R, top(3), .92, [(-.04, .38, .88), (.02, -.42, .90)], lean=.02, yaw=-1.15, nod=.12, lx=-.9, lz=-.7),
    r3a_down=r3a_p(r3a_X1, -26, 2.80, r3a_L, r3a_LOW, top(2), .93, [(.16, .54, 1.04), (.06, -.54, 1.00)], lean=.06, yaw=-1.05, nod=.18, lx=-.9, lz=-.7),
    r3a_rest=r3a_p(r3a_X1, -26, 2.78, r3a_L, r3a_LOW, top(2), .92, [(.12, .46, .92), (.04, -.46, .90)], lean=.08, yaw=-1.05, nod=.24, lx=-.9, lz=-.8),
    # point: the whole arm is the finger. Out, a little back, and out again further, with the body behind it
    # (the hips stay left enough for the face to be free between the two bars)
    r3a_point=P(hip=(.0, .05, .97), lean=-.03, side=.03, hands=[(.27, .89, 1.46), (.34, -.20, 1.16)], nod=-.08),
    r3a_cock=P(hip=(.0, .01, .95), lean=.0, side=-.01, hands=[(.36, .70, 1.46), (.34, -.22, 1.16)], nod=-.04),
    r3a_jab=P(hip=(.0, .05, .97), lean=-.03, side=.03, hands=[(.25, .94, 1.42), (.34, -.20, 1.16)], nod=-.10))
def r3a_drops(*D):
    """drops that run off the wet edge at the place he points to: (second, x)"""
    return [dict(k="debris", t=t, at=(x, -.06, sea(3) - .05), n=1, power=0., size=.036, dur=.8, seed=i, cols=["#dff6fc"]) for i, (t, x) in enumerate(D)]
SHOTS = [
    sh(("s8", "One", -.05), "last", push((4.55, -3.9, 4.0), (2.78, -.96, 2.90), 24.5, "from the bell down: rope, hand, you and far below him", by=.05), dict(You=[(0, "r3a_step", r3a_X0, YY, -6), (.06, "r3a_stand", X(3), YY, -8, .32), (.44, "r3a_reach", X(3), YY, -8, .34), (.84, "r3a_strain", X(3), YY, -8, .24)], Bro=bro((.98, "b5_chin", .30), pose="b5_arm")), W(UP(3, .22), *b5_foam(.30, 3, .7, .06, 50)), wet=sea(3), look="late", face=dict(You="determined", Bro="scared"), eyes=dict(You=[(0, (3.86, -1.4, 3.0))], Bro=[(0, "You")]), focus="You", fstop=11),
    sh(("s9", "You", -.05), "back", push(frm((3.06, -.7, 2.52), 6, 5.0, .3), (3.06, -.7, 2.52), 48, "we sink with you: your foot goes back without you knowing what it does", to=(frm((2.90, -.7, 2.34), 6, 4.8, .3), (2.90, -.7, 2.34)), t=(.50, 1.)), dict(You=[(0, "r3a_letgo", X(3), YY, -14), (.10, "r3a_look", X(3), YY, -20, .34), (.60, "r3a_down", r3a_X1, YY, -26, .28), (.90, "r3a_rest", r3a_X1, YY, -26, .26)]), W([(0, sea(3)), (1.06, sea(3)), (1.32, sea(2))]), wet=sea(3), look="late", face=dict(You=[(0, "determined"), (.34, "worried")]), cheat=False, focus="You"),
    sh(("s9", "He's", -.05), "point", still_((.50, -.05, 1.12), 2, 4.6, 52, "the picture stands still: face, arm, wet line in one row", up=.3), dict(Bro=[(0, "b6_swing", BX, .27, -88), (.06, "r3a_point", BX, .27, -88, .28), (.42, "r3a_cock", BX, .27, -88, .16), (.60, "r3a_jab", BX, .27, -88, .16)]), W(sea(2), *r3a_drops((-.12, 1.12), (.02, 1.30), (.16, 1.42), (.30, 1.18), (.42, 1.36), (.56, 1.10), (.66, 1.26), (.76, 1.44), (.88, 1.16), (.98, 1.34))), wet=sea(3), look="late", face=dict(Bro=[(0, "worried"), (.58, "shocked")]), eyes=dict(Bro=[(0, b6_LINE), (.42, (1.5, -3.2, 2.3))]), focus="Bro"),
]
