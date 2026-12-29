"""The ice slope of "He Counted Your Falls. He Missed This." One place in two states: ice4 (four ledges are broken out), ice5 (five).
The slope rises to the right at 45 degrees from x 0, z 0 to x TOP, z TOP. The ground (GROUND) is the smooth ice, so whoever stands on a ledge stands below it: see tread().
Ledge n (1..5): its edge is at x = z = RISE * n, it is DEEP deep and lies between y -HALF and HALF. The thing "chunk" fills one ledge until it breaks out."""
from stick_places import *
import stick_places as PL
from stick_looks import mood
RISE, DEEP, HALF, TOP = .55, .42, .50, 3.30; FRONT, BACK = -1.55, 1.75
LOOKS = dict(iceblue=mood("night", low="#6d6aa6", high="#141d42", sky=1.05, stars=.8, sun=1.15, suncol="#a9c2ff", dir=(.55, .60, -.70), key=120, keycol="#a9b9e6", rimc="#ffc68a", rimk=90, rim=.6, fog="#4d5a90", fogat=9., foglen=34., fogk=.7, mist=.25, lamps=1., flat=.60, tint="#e6edfa", lit=1.4, exp=.38))
import stick_looks; stick_looks.DEFAULT.update(ice4="iceblue", ice5="iceblue")
def tread(n): return RISE * n
def prism(g, prof, y0, y1, col, kind="tile", side=None):
    """a profile in x and z pulled along y, every face flat"""
    P, N, F = [], [], []
    def face(q, n): a = len(P); P.extend(q); N.extend([n] * len(q)); F.append(tuple(range(a, a + len(q))))
    m = len(prof)
    for i in range(m):
        (xa, za), (xb, zb) = prof[i], prof[(i + 1) % m]; d = math.hypot(xb - xa, zb - za)
        if d > 1e-6: face([(xa, y0, za), (xb, y0, zb), (xb, y1, zb), (xa, y1, za)], ((za - zb) / d, 0, (xb - xa) / d))
    g.add(stick_build._np(P, N, F), col, kind)
    for y, s in ((y0, -1), (y1, 1)):   # the sides as strips from the bottom up to the surface, so that a ledge stays open
        P, N, F = [], [], []; low = min(z for _, z in prof); up = [q for q in prof if q[1] > low + 1e-6 or q[0] in (prof[0][0], prof[-1][0])]
        for (xa, za), (xb, zb) in zip(prof, prof[1:]):
            if xb - xa > 1e-6 and max(za, zb) > low + 1e-6: q = [(xa, y, low), (xb, y, low), (xb, y, zb), (xa, y, za)]; face(q if s < 0 else q[::-1], (0, s, 0))
        g.add(stick_build._np(P, N, F), side or col, kind)
def surface(n=0):
    """the top line of the ice from the foot to the plateau, with n ledges"""
    o = [(0, 0)]
    for i in range(1, n + 1): z = RISE * i; o += [(z, z), (z + DEEP, z), (z + DEEP, z + DEEP)]
    return o + [(TOP, TOP), (7.6, TOP)]
def ice(n):
    R_ = random.Random(12); low = -.6; box = lambda s: [(0, low)] + s + [(7.6, low)]; ICE, SIDE = "#8fbbe6", "#5f8fc6"
    g = Big(); prism(g, box(surface()), FRONT, -HALF, ICE, "wet", SIDE); prism(g, box(surface()), HALF, BACK, ICE, "wet", SIDE); prism(g, box(surface(n)), -HALF, HALF, ICE, "wet", SIDE); g.make("ice", ink=0)
    g = Big()   # snow on the ledges and a dark back wall: from the side they are scars, from the front they are steps
    for i in range(1, n + 1): z = RISE * i; g.box((DEEP - .02, HALF * 2 - .04, .035), (z + DEEP / 2 + .01, 0, z + .006), "#eef5ff", "snow", .012); g.box((.012, HALF * 2 - .02, DEEP - .03), (z + DEEP - .004, 0, z + DEEP / 2), "#2f5b95", "plain", .003, n=1); [g.box((DEEP, .014, .012), (z + DEEP / 2, s * HALF, z + DEEP * .5), "#cfe4fb", "plain", .003, n=1, rot=RY(-PI / 4)) for s in (-1, 1)]
    g.make("ledges", ink=0); g = Big()
    for i in range(34):   # scratches and light veins in the smooth ice
        t = R_.uniform(.15, TOP - .2); y = R_.choice((R_.uniform(FRONT + .1, -HALF - .12), R_.uniform(HALF + .12, BACK - .1))); l = R_.uniform(.18, .75); g.box((l, R_.uniform(.008, .022), .006), (t, y, t + .002), R_.choice(("#dcecff", "#bcd8f6", "#6b9bd2")), "plain", .002, n=1, rot=RZ(R_.uniform(-.25, .25)) @ RY(-PI / 4))
    for i in range(11): z = R_.uniform(.2, TOP - .3); g.box((R_.uniform(.4, 1.6), .012, .018), (z + .9 + R_.uniform(0, 1.6), FRONT - .003, z * .8), R_.choice(("#8bb6e6", "#4c7cb6")), "plain", .003, n=1, rot=RY(R_.uniform(-.12, .06)))
    g.make("veins", ink=0); g = Big(); g.box((4.4, BACK - FRONT + .10, .16), (TOP + 2.24, (BACK + FRONT) / 2, TOP + .03), "#eef4ff", "snow", .07)
    for i in range(9): x = TOP + .1 + i * .42; g.rod((x, FRONT - .03, TOP + .02), (x + R_.uniform(-.02, .02), FRONT - .05, TOP - R_.uniform(.18, .62)), .045, "#d6e8ff", "plain", r2=.004, nu=8)
    g.make("cap", ink=0)
    def ground(X, Y): e = np.clip((np.hypot(np.maximum(0, X), 0)) / 1, 0, 1); return -.02 + .10 * noise(np.stack([X.ravel() * .55, Y.ravel() * .55, X.ravel() * 0], 1), 4).reshape(X.shape) * np.clip((np.abs(Y) - 1.3) / 1.5, 0, 1) + .9 * np.clip((Y - 3) / 9, 0, 1) ** 1.6
    g = Big(); g.land((-16, 16), (-7, 15), ground, "#dfe9fa", "snow", (120, 80)); g.make("snowfield", ink=0); g = Big()
    for i in range(7): y = FRONT - .1 + i * .52; g.ball(.30, (-.02 + R_.uniform(-.05, .05), y if abs(y) > .75 else math.copysign(1.0, y + .01), -.10), "#e8f0ff", "snow", (1.1, 1.3, .75))
    g.make("drift", ink=0); g = Big()   # a wall of ice and rock behind, higher than the slope
    for i in range(13): x = -5.2 + i * 1.12; h = 1.5 + max(0, min(x, 5)) * 1.0 + R_.uniform(0, 1.3); g.rock((R_.uniform(1.5, 2.3), 1.7, h * 1.5), (x, 3.5 + R_.uniform(-.1, .7), h * .25), vary(R_.choice(("#5d79a8", "#4f6897", "#6d8bba")), .08), seed=30 + i, nu=24, edgy=1.1, rough=.4)
    g.make("wall", ink=.010); g = Big()
    for i in range(12): a = R_.uniform(7, 15); g.rock((R_.uniform(9, 15), 8, a * 1.7), (-44 + i * 8.2, 32 + (i % 3) * 10, a * .2 - 2), ("#5a6c9c", "#4b5c8b", "#6c7fae")[i % 3], seed=200 + i, nu=28, edgy=1.2, rough=.5)
    g.make("peaks", ink=0); g = Big()   # pines at the left, small in the distance
    for i in range(9):
        x, y = -9.5 + i * 1.05 + R_.uniform(-.3, .3), 7.5 + R_.uniform(-1.2, 2.6); h = R_.uniform(2.0, 3.6); z = .5; g.rod((x, y, 0), (x, y, z + h * .3), .09, "#3b3346", "wood", nu=8); [g.rod((x, y, z + h * k * .26), (x, y, z + h * (k * .26 + .42)), h * (.27 - .06 * k), vary("#33557a", .1), "plain", r2=.02, nu=9) for k in range(3)]
    g.make("pines", ink=.008); g = Big(); X = TOP + .62; Y = .62
    g.rod((X, Y, TOP + .05), (X, Y, TOP + 1.62), .042, "#5b4334", "wood"); g.rod((X, Y, TOP + 1.55), (X - .36, Y, TOP + 1.62), .026, "#5b4334", "wood"); g.rod((X - .33, Y, TOP + 1.60), (X - .33, Y, TOP + 1.50), .008, "#2b2e3a", "metal"); g.rod((X - .33, Y, TOP + 1.42), (X - .33, Y, TOP + 1.50), .125, "#2b2e3a", "metal", r2=.03); g.ball(.095, (X - .33, Y, TOP + 1.32), "#ffcf7a", "glow", (1, 1, 1.25), a=9.); g.rod((X - .33, Y, TOP + 1.16), (X - .33, Y, TOP + 1.20), .10, "#2b2e3a", "metal"); g.make("post", ink=.010)
    lamp("POINT", (X - .36, Y - .22, TOP + 1.30), 260, "#ffbf6e", size=.5, flicker=.06); lamp("SPOT", (X - .5, Y - .2, TOP + 1.9), 520, "#ffc67c", (.9, 0, .9), .5, 74); glow((X - .33, Y, TOP + 1.32), 1.5, "#ffc06a", .55); haze(11, "#8ea4d6", .30, (-24, 24), (0, 8))
    H = lambda x, y=0.: clamp(x, 0, TOP + .11); name = CUR[0]; GROUND[name] = H; WIND[name] = (.16, .03)
@place("ice4")
def ice4(): ice(4)
@place("ice5")
def ice5(): ice(5)
def t_chunk(g):
    """the piece that fills one ledge; its corner is the edge of the ledge"""
    prism(g, [(0, 0), (DEEP, DEEP), (DEEP, 0)], -HALF, HALF, "#a5cbf0", "wet", "#7fabdc")
PL.t_chunk = t_chunk
def t_seat(g): PL.t_crate(g)
PL.t_seat = t_seat
