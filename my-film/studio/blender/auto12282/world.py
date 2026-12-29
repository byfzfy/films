"""Places and things of "The 10-Grip Wall". Written by a program from src/films/<film>/local.json (local AI). Animators do not change this file."""
import math
from stick_places import *
import stick_places as PL

def t_wall(g):
    g.on((1.6, 5, 0.15), 0, 2, 0, "#3a3f47", "rock", r=0.03)
PL.t_wall = t_wall

def t_lamp(g):
    g.on((0.25, 0.25, 0.25), 0, 3.5, 0, "#ffcf2e", "lava", r=0.03)
PL.t_lamp = t_lamp

@place("ownempty")
def place_ownempty():
    """dark wet floor, zero distractions. wall stands alone."""
    MAKERS["empty"]()
    WIND["ownempty"] = WIND.get("empty", (.05, 0)); low = GROUND.get("empty") or (lambda x, y=0.: 0.); SPOTS["ownempty"] = SPOTS.get("empty", {})
    TOP = [(-0.8, 0.8, -0.5, 4.5, 0.15), (-0.125, 0.125, 3.375, 3.625, 0.25)]
    GROUND["ownempty"] = lambda x, y=0.: max([low(x, y)] + [h for a, b, c, d, h in TOP if a <= x <= b and c <= y <= d])
    g = Big()
    g.on((1.6, 5, 0.15), 0, 2, 0, "#3a3f47", "rock", r=0.03)
    g.on((0.25, 0.25, 0.25), 0, 3.5, 0, "#ffcf2e", "lava", r=0.03)
    g.on((0.04, 0.28, 0.04), 0, 2.4, 0, "#ffffff", "rock", r=0.008)
    g.on((0.35, 0.08, 0.08), 0, 0.15, 0, "#ff6b8a", "rock", r=0.016)
    g.make("ownempty")
    lamp("POINT", (0, 3.5, 0), 0.8, "#ffcf2e", size=.5); glow((0, 3.5, 0), .55, "#ffcf2e", .35)
