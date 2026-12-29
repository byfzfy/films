"""World of the engine test: a small yard. Uses the real places library when it is complete, otherwise a stand-in with one present, so the engine can be tested alone."""
import os, sys, types, math
import people as B
from toonrig import lin
from rooms.kit import *
from rooms.kit import move
RX = B.RX
import bpy
try: import places
except (ModuleNotFoundError, ImportError) as e:
    if not str(getattr(e, "name", "")).startswith("places"): raise
    [sys.modules.pop(k, None) for k in ("places", "places_out", "places_in")]; places = types.ModuleType("places"); places.STUB = True; places.THINGS = {}; places.fog = lambda *a: None; places.wheels = lambda *a: None; places.live = lambda *a: None; sys.modules["places"] = places; print("STUB places")
if hasattr(places, "thing"): places.thing("gift", "gift")
else: g = B.Mesh(); g.box((.38, .38, .32), (0, 0, 0), "#8f6fe0", "plastic", .03); [g.box(q, (0, 0, 0), "#ffd84a", "cloth", .008) for q in ((.39, .07, .33), (.07, .39, .33))]; places.THINGS["gift"] = g.make("th_gift")
if hasattr(places, "street"):   # the finished places: a street for the tall film, a school hallway for the wide one
    from places import *
    WIDE = "wide" in os.environ["BLOCKY_FILM"]; (hallway if WIDE else street)("yard")
else:
    with Room("yard"):
        g = B.Mesh(); g.box((40, 30, .4), (0, 8, -.2), "#6aa84a", "cloth", .02); g.box((40, 2.6, .02), (0, .1, .004), "#d8c49a", "cloth", .005)
        for i in range(26): g.box((.16, 1.0 + .06 * (i % 3), .10), (-6.5 + i * .52, 3.2, .62), "#f7f3e8", "cloth", .02, RX(B.PI / 2))
        [g.box((13.6, .07, .12), (0, 3.28, z), "#efe8d6", "cloth", .02) for z in (.38, .82)]
        for x, y, h, c in ((-4.2, 6, 3.4, "#4c9a4a"), (-1.2, 8.5, 4.2, "#5fae52"), (4.6, 6.4, 3.6, "#4c9a4a"), (7.5, 9, 4.4, "#3f8a48")): g.box((.45, .45, h * .6), (x, y, h * .3), "#8a5a34", "cloth", .06); g.box((2.2, 2.0, 1.3), (x, y, h * .72), c, "cloth", .22); g.box((1.4, 1.3, .9), (x + .2, y, h * .72 + .95), B.shade(c, 1.15), "cloth", .2)
        g.box((4.6, 3.4, 2.8), (1.7, 8.2, 1.4), "#f0d9a8", "cloth", .05); g.box((5.2, 4.0, .5), (1.7, 8.2, 3.0), "#c2543c", "cloth", .12); g.box((3.6, 2.8, .5), (1.7, 8.2, 3.45), "#b34a34", "cloth", .12); g.box((.9, .1, 1.7), (1.2, 6.48, .85), "#3f7a8c", "cloth", .03); [g.box((.8, .1, .8), (x, 6.48, 1.6), "#bfe4ff", "plastic", .02) for x in (.0, 3.0)]
        g.make("yard")
CAST = dict(Bo=(dict(skin="#8a5634", hair="curls", hairc="#241a1c", top="#f0b429", trim="#e2483c", wear=["stripe", "watch"], eyes="#7a4a24"), 11), Pip=(dict(skin="#f3cba6", hair="ponytail", hairc="#c4602c", top="#e76f8a", pants="#5d4a8a", wear=["hoodie"], eyes="#3f9a5c", build="kid"), 23))
LOOKS = dict(day=dict(low="#cfe8ff", high="#3f8fe0", sky=.85, sun=5.0, suncol="#fff0d2", dir=(.55, .50, -.85), key=40, keycol="#ffffff", rim="#fff4d8", rimk=60, night=0, fog=("#a8cfee", 18, 70, .55)))
if hasattr(places, "street"): LOOKS = dict(day=places.ALL["indoor_day" if WIDE else "morning"])
