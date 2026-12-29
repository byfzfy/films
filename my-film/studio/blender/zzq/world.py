"""Places and things of "The Wall That Bounces Back". Written by a program from src/films/<film>/local.json (local AI). Animators do not change this file."""
import math
from stick_places import *
import stick_places as PL


@place("ownempty")
def place_ownempty():
    """dark wet floor, best for built pieces"""
    from stick_scenery import scenery, facade
    scenery("city")
    facade(-0.5, 5.3, 1.42, 4.82, "#6a5fa0", deep=1.9)
    low = GROUND.get("empty") or (lambda x, y=0.: 0.); SPOTS["ownempty"] = SPOTS.get("empty", {})
    GROUND["ownempty"] = lambda x, y=0.: max([0.] + [c + (a + b * x) * (1. if ya is None else (y - ya) / (yb - ya)) for x0, x1, y0, y1, c, a, b, ya, yb in ((-0.1, 3.825, 0.3, 0.87, 0, -0.1, 0.8, 0.3, 0.85), (3, 4.2, 0.86, 1.45, 2.78, 2.04, 0, 0.86, 1.4), (-0.5, 5.3, 1.4, 3.3, 4.82, 0, 0, None, None),) if x0 <= x <= x1 and y0 <= y <= y1])
    g = Big()
    g.on((5.8, 1.9, 4.82), 2.4, 2.37, 0, "#6a5fa0", "snow", r=0.03)
    g.on((5.9, 0.1, 0.12), 2.4, 1.4, 4.72, "#8f80d8", "snow", r=0.02)
    g.on((0.74, 0.46, 0.08), 0.45, 1.2, 2.17, "#ffb52e", "plain", r=0.016)
    g.on((0.74, 0.46, 0.08), 0.9, 1.2, 2.53, "#ffb52e", "plain", r=0.016)
    g.on((0.74, 0.46, 0.08), 1.35, 1.2, 2.89, "#ffb52e", "plain", r=0.016)
    g.on((0.74, 0.46, 0.08), 1.8, 1.2, 3.25, "#ffb52e", "plain", r=0.016)
    g.on((0.74, 0.46, 0.08), 2.25, 1.2, 3.61, "#ffb52e", "plain", r=0.016)
    g.on((0.74, 0.46, 0.08), 2.7, 1.2, 3.97, "#ffb52e", "plain", r=0.016)
    g.on((0.74, 0.46, 0.08), 3.15, 1.2, 4.33, "#ffb52e", "plain", r=0.016)
    g.on((0.74, 0.46, 0.08), 3.6, 1.2, 4.69, "#ffb52e", "plain", r=0.016)
    g.rod((4.85, 2.72, 4.82), (4.85, 2.72, 7.42), 0.04, "#3a3f4a", "metal")
    g.ball(1, (4.85, 2.72, 7.52), "#ffd28a", "glow", sca=(0.15, 0.15, 0.15), a=2.2)
    g.make("ownempty")
    lamp("POINT", (4.85, 2.47, 7.42), 260, "#ffc27a", size=.5); glow((4.85, 2.47, 7.42), .55, "#ffc27a", .35)
