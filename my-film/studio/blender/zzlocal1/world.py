"""Places and things of "He Counted Your Falls. He Missed This.". Written by a program from src/films/<film>/local.json (local AI). Animators do not change this file."""
import math
from stick_places import *
import stick_places as PL

def t_key(g):
    g.ball(1, (0, 0, 0.06), "#e0b13c", "metal", sca=(0.06, 0.02, 0.06))
    g.on((0.18, 0.03, 0.03), 0.12, 0, 0.04, "#e0b13c", "metal", r=0.006)
PL.t_key = t_key

@place("wall")
def place_wall():
    """a yard with a wall of five boxes that become stairs"""
    MAKERS["empty"]()
    WIND["wall"] = WIND.get("empty", (.05, 0)); low = GROUND.get("empty") or (lambda x, y=0.: 0.); SPOTS["wall"] = SPOTS.get("empty", {})
    TOP = [(1.325, 1.875, -0.6, 1, 0.3), (1.875, 2.425, -0.6, 1, 0.6), (2.425, 2.975, -0.6, 1, 0.9), (2.975, 3.525, -0.6, 1, 1.2), (3.525, 4.075, -0.6, 1, 1.5)]
    GROUND["wall"] = lambda x, y=0.: max([low(x, y)] + [h for a, b, c, d, h in TOP if a <= x <= b and c <= y <= d])
    g = Big()
    g.on((0.55, 1.6, 0.3), 1.6, 0.2, 0, "#6d7fae", "concrete", r=0.03)
    g.on((0.55, 1.6, 0.6), 2.15, 0.2, 0, "#6d7fae", "concrete", r=0.03)
    g.on((0.55, 1.6, 0.9), 2.7, 0.2, 0, "#6d7fae", "concrete", r=0.03)
    g.on((0.55, 1.6, 1.2), 3.25, 0.2, 0, "#6d7fae", "concrete", r=0.03)
    g.on((0.55, 1.6, 1.5), 3.8, 0.2, 0, "#6d7fae", "concrete", r=0.03)
    g.rock((3, 2, 4), (-4, 5, 2), "#39406a", "rock", seed=13, rz=math.radians(0))
    g.rock((4, 2, 5), (5, 6, 2.5), "#39406a", "rock", seed=53, rz=math.radians(0))
    g.make("wall")
    lamp("POINT", (4.2, 1.4, 3.4), 260, "#ffc27a", size=.5); glow((4.2, 1.4, 3.4), .55, "#ffc27a", .35)
