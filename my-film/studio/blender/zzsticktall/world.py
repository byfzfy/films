"""The place of this film: three stone pillars in a lake of lava."""
from stick_places import *
import stick_places as PL
from stick_looks import mood
LOOKS = dict(lavalight=mood("ember", low="#3d2338", high="#0c0f22", sky=.8, stars=.8, sun=.7, suncol="#8fa8ff", dir=(.4, .5, -.9), key=90, keycol="#93a2d8", rimc="#ff8a3a", rimk=170, fog="#33202c", fogat=9., fogk=.7, tint="#ffe9dc", flat=.60, exp=.35))
import stick_looks; stick_looks.DEFAULT["pillars"] = "lavalight"
X3 = (-1.25, 0., 1.25)
@place("pillars")
def pillars():
    pit(bridge=False); g = Big(); R_ = random.Random(4)
    for i, x in enumerate(X3):
        g.rod((x, 0, -.16), (x, 0, 0), .54, "#5b6378", "stone", nu=26); g.rod((x, 0, -.30), (x, 0, -.16), .47, "#414759", "stone", nu=26)
        for k in range(6): r = R_.uniform(.40, .47); g.rod((x + R_.uniform(-.02, .02), 0, -.30 - .74 * (k + 1)), (x, 0, -.32 - .74 * k), r, vary("#434a5e", .12), "stone", nu=18)
    g.make("pillars"); lamp("AREA", (0, -2.2, -3.6), 330, "#ff5208", (0, 0, 1.2), 5, flicker=.10); lamp("SPOT", (.6, -3.0, 6.2), 900, "#dfe6ff", (0, 0, .8), .6, 46); PL.WIND["pillars"] = (.10, .02)
