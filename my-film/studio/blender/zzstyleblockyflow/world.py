"""Places, people and things of "Test of the forms". Written by a program from the forms in src/films/<film>/local/ (local AI). Animators do not change this file."""
import math
from places import *
import more
import fxmore
living("home_eve", sun=False)
living("home")
with Room("park"):   # a square with steps
    g = Big(); lawn(g, -18, 18, 3.2, 26, "#5c9a3c", tufts=1500, flowers=30, clear=lambda x, y: any(a - .3 < x < b + .3 and c - .4 < y < d + .4 for a, b, c, d in ((-1, -0.45, -0.65, 1.25), (-0.45, 0.1, -0.65, 1.25), (0.1, 0.65, -0.65, 1.25), (0.65, 3.05, -0.65, 1.25), (5, 6.6, -0.45, 1.05),))); paving(g, -18, 18, -7, 3.2, .8, "#b9b3aa", z=0.); fence(g, -18, 18, 3.4)
    tree(g, -6.4, 5.2, 4.6, "round"); tree(g, 6.8, 5.8, 5, "round"); tree(g, -3.6, 8.6, 5.4, "pine"); tree(g, 3.4, 9.2, 5.2, "birch"); tree(g, -10.5, 9.5, 5.8, "pine"); tree(g, 10.8, 9, 5.6, "round"); bush(g, -4.6, 3.8, 1.1); bush(g, 4.9, 4.2, 1); bush(g, -8.2, 3.4, 1.2); bush(g, 8.6, 3.2, 1.1)
    ridge(g, 27, 6., seed=1.); sky(6, 40, 15)
    g.on((0.55, 1.9, 0.2), -0.725, 0.3, 0, "#a79a8c", "stone", r=0.04)
    g.on((0.55, 1.9, 0.4), -0.175, 0.3, 0, "#bbac9d", "stone", r=0.04)
    g.on((0.55, 1.9, 0.6), 0.375, 0.3, 0, "#a79a8c", "stone", r=0.04)
    g.on((2.4, 1.9, 0.8), 1.85, 0.3, 0, "#bbac9d", "stone", r=0.04)
    g.on((1.6, 1.5, 0.7), 5.8, 0.3, 0, "#8a6a4c", "wood", r=0.04)
    g.on((1.66, 1.56, 0.07), 5.8, 0.3, 0.64, "#b38a63", "wood", r=0.014)
    streetlamp(g, 9, 1.1, "yard1")
    g.rod((2.7, 0.5, 0.8), (2.7, 0.5, 3.1), 0.035, "#d8dbe2", "metalb")
    g.on((0.76, 0.035, 0.5), 3.1, 0.5, 2.52, "#e2483c", "cloth", r=0.007)
    g.make("park")
with Room("yard"):   # another square
    g = Big(); lawn(g, -18, 18, 3.2, 26, "#5c9a3c", tufts=1500, flowers=30, clear=lambda x, y: any(a - .3 < x < b + .3 and c - .4 < y < d + .4 for a, b, c, d in ((-1, -0.45, -0.65, 1.25), (-0.45, 0.1, -0.65, 1.25), (0.1, 0.65, -0.65, 1.25), (0.65, 3.05, -0.65, 1.25), (5, 6.6, -0.45, 1.05),))); paving(g, -18, 18, -7, 3.2, .8, "#b9b3aa", z=0.); fence(g, -18, 18, 3.4)
    tree(g, -6.4, 5.2, 4.6, "round"); tree(g, 6.8, 5.8, 5, "round"); tree(g, -3.6, 8.6, 5.4, "pine"); tree(g, 3.4, 9.2, 5.2, "birch"); tree(g, -10.5, 9.5, 5.8, "pine"); tree(g, 10.8, 9, 5.6, "round"); bush(g, -4.6, 3.8, 1.1); bush(g, 4.9, 4.2, 1); bush(g, -8.2, 3.4, 1.2); bush(g, 8.6, 3.2, 1.1)
    ridge(g, 27, 6., seed=1.); sky(6, 40, 15)
    g.on((0.55, 1.9, 0.2), -0.725, 0.3, 0, "#a79a8c", "stone", r=0.04)
    g.on((0.55, 1.9, 0.4), -0.175, 0.3, 0, "#bbac9d", "stone", r=0.04)
    g.on((0.55, 1.9, 0.6), 0.375, 0.3, 0, "#a79a8c", "stone", r=0.04)
    g.on((2.4, 1.9, 0.8), 1.85, 0.3, 0, "#bbac9d", "stone", r=0.04)
    g.on((1.6, 1.5, 0.7), 5.8, 0.3, 0, "#8a6a4c", "wood", r=0.04)
    g.on((1.66, 1.56, 0.07), 5.8, 0.3, 0.64, "#b38a63", "wood", r=0.014)
    streetlamp(g, 9, 1.1, "yard1")
    g.rod((2.7, 0.5, 0.8), (2.7, 0.5, 3.1), 0.035, "#d8dbe2", "metalb")
    g.on((0.76, 0.035, 0.5), 3.1, 0.5, 2.52, "#e2483c", "cloth", r=0.007)
    g.make("yard")
thing("gift", "gift"); thing("ball", "ball"); thing("phone", "phone")
CAST = dict(
    B=(dict(skin="#7a4a2e", hair="curls", hairc="#241a1c", top="#f0b429", trim="#ad821e", pants="#39405e", shoe="#f2f0ea", wear=["glasses"]), 11),   # Bo
    P=(dict(skin="#f3cba6", hair="ponytail", hairc="#c4602c", top="#e76f8a", trim="#a65063", pants="#5d4a8a", shoe="#f2f0ea", hat="cap", hatc="#3f8fd0", wear=["hoodie"]), 17),   # Pip
)
