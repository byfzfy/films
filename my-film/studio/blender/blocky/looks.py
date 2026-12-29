"""Light and ground of the block worlds. No Blender in here, so shots.py may import it.
  from looks import LOOKS as ALL, hills, slope
A look: low, high, sky = colour of the air near the ground and above, and how strong; sun, suncol, dir = strength, colour, direction the sun or moon light travels; key, keycol = soft light from the camera side;
rim, rimk = edge light that touches only the people; night 0..1 (stars, lit windows, street lamps); fog = (colour, metres before it starts, metres until it is thick, how thick at most)
Only for the classic body: expo = exposure, glow, hdr = name of a sky picture in assets/sky, people = (strength, colour) of the key, fill and rim light of every person"""
import math
def L(low, high, sky, sun, suncol, dir, key, keycol, rim, rimk, night, fog): return dict(low=low, high=high, sky=sky, sun=sun, suncol=suncol, dir=dir, key=key, keycol=keycol, rim=rim, rimk=rimk, night=night, fog=fog)
LOOKS = dict(
    morning=L("#ffdcbc", "#6fb2ea", .75, 4.2, "#ffd6a8", (.85, .30, -.52), 34, "#dfe8ff", "#ffe0b0", 90, 0, ("#ecc9b4", 10, 45, .58)),
    day=L("#cfe8ff", "#3f8fe0", .80, 4.8, "#fff0d2", (.55, .50, -.85), 30, "#fff4e6", "#fff4d8", 60, 0, ("#a8cfee", 18, 70, .52)),
    golden=L("#ffc07e", "#5f7cc4", .66, 5.0, "#ffb168", (.95, .20, -.36), 40, "#dcdcff", "#ffc27a", 130, 0, ("#e8a47c", 11, 48, .52)),
    dusk=L("#f59a78", "#3c4196", .52, 1.7, "#ff9a6c", (.95, .15, -.24), 80, "#d6d2ff", "#ffa878", 150, .65, ("#8a6a9c", 10, 40, .55)),
    night=L("#2c4aa0", "#0b1238", .62, 1.5, "#a8c0ff", (.60, .35, -.70), 70, "#c4ccff", "#a8c4ff", 150, 1, ("#20377a", 10, 42, .58)),
    storm=L("#6d7d92", "#2c3848", .60, .9, "#c4d4ea", (.40, .40, -.85), 50, "#d0dcf0", "#d4e2ff", 120, .55, ("#56677c", 7, 26, .70)),
    indoor_day=L("#e4f0fc", "#9cc6ee", .60, 5.6, "#ffe2b0", (.80, .10, -.62), 46, "#fff0dc", "#fff0d0", 60, 0, ("#ecdcc4", 9, 60, .22)),
    indoor_evening=L("#4c4a86", "#191d48", .30, .8, "#8f9cff", (.80, .10, -.60), 62, "#ffd9b0", "#ffb878", 110, .9, ("#4a3550", 7, 40, .32)),
    lab=L("#22405a", "#0c1826", .36, 0, "#a8e0ff", (.2, .5, -.8), 66, "#d8ecff", "#7fe6ff", 130, .8, ("#1c4458", 6, 30, .42)),
    cave=L("#2a2650", "#0c0a18", .55, 0, "#a8b8ff", (.2, .5, -.8), 84, "#d8c8f0", "#ffb060", 140, 1, ("#2c2454", 6, 24, .55)),
    dark=L("#16162e", "#07070f", .34, 0, "#ffffff", (.2, .5, -.8), 46, "#ccccf6", "#8f96ff", 130, 1, ("#101024", 7, 28, .55)))
# The warm look of the Roblox Style: a low sun, a sky picture (stage.py), an own key, fill and rim light for every person, a little more exposure and a soft glow. More sun than this bleaches yellow and pink clothes to peach. The first choice outdoors for new films
LOOKS["gold"] = dict(L("#ffb070", "#5f86d8", 1.0, 3.0, "#ffecd8", (.84, .40, -.33), 14, "#ccd4ff", "#ffc27a", 0, 0, ("#e8a478", 14, 60, .32)), expo=.19, glow=.40, hdr="evening_gold", people=((10, "#ffffff"), (13, "#c8d0ff"), (32, "#ffb070")))   # sky: our own, assets/make_sky.py; a low, nearly white sun, so that yellow and pink clothes keep their colours; the evening comes from the sky and the long shadows
# What the classic body adds to the other looks. The old body never reads these four names, so its films stay as they are. People get enough light of their own that a face is never dark, also at night
for _k, _q in dict(
    morning=dict(expo=.15, hdr="morning_soft", people=((14, "#fff0e0"), (8, "#c4d4ff"), (50, "#ffd090"))),
    day=dict(expo=.10, hdr="day_blue", people=((14, "#fff6ec"), (8, "#c8dcff"), (36, "#fff0c8"))),
    golden=dict(expo=.22, glow=.40, hdr="evening_gold", people=((14, "#fff4ea"), (9, "#b4c0ff"), (70, "#ff9238"))),
    dusk=dict(expo=.30, glow=.40, hdr="dusk_violet", people=((38, "#fff0e4"), (17, "#b8b0ff"), (64, "#ff8a50"))),
    night=dict(expo=.35, glow=.40, people=((44, "#f0ecff"), (16, "#9cb0ff"), (52, "#a8c4ff"))),
    storm=dict(expo=.20, people=((34, "#eef0ff"), (13, "#b0c4e8"), (42, "#d4e2ff"))),
    indoor_day=dict(expo=.12, people=((20, "#fff2e4"), (9, "#ffe8d4"), (26, "#ffe2b4"))),
    indoor_evening=dict(expo=.45, glow=.40, people=((40, "#ffe6cc"), (15, "#d0b8ff"), (46, "#ffa860"))),
    lab=dict(expo=.30, glow=.40, people=((42, "#fff0e4"), (15, "#9adfff"), (46, "#7fe6ff"))),
    cave=dict(expo=.40, glow=.40, people=((42, "#ffe6cc"), (15, "#b0a0ff"), (50, "#ffb060"))),
    dark=dict(expo=.15, people=((32, "#ffeadc"), (12, "#a4a0ff"), (46, "#8f96ff")))).items(): LOOKS[_k].update(_q)
# The two first choices for rooms with classic people: warmer than indoor_*, more light on the walls, and a sun through the window that does not bleach clothes
LOOKS["room_day"] = dict(L("#fff0dc", "#a8ccee", .66, 3.4, "#ffe4c0", (.80, .10, -.62), 44, "#fff0dc", "#fff0d0", 0, 0, ("#f0dcc0", 9, 60, .20)), expo=.16, glow=.30, people=((17, "#fff4e8"), (9, "#ffe8d4"), (24, "#ffe2b4")))
LOOKS["room_evening"] = dict(L("#7a5f86", "#332c5c", .46, .8, "#8f9cff", (.80, .10, -.60), 120, "#ffd2a0", "#ffb878", 0, .9, ("#6a4650", 8, 44, .28)), expo=.34, glow=.40, people=((34, "#ffe8d0"), (14, "#d8c0ff"), (44, "#ffa860")))
def hills(x, y):
    """soft hills; almost flat in the middle where people act"""
    d = math.hypot(x, y * 1.2); k = min(1, max(0, (d - 1.2) / 5)); return k * (.35 * math.sin(x * .33 + .6) + .30 * math.sin(y * .41 + x * .12) + .10 * math.sin(x * .9 + y * .7))
def slope(x, y):
    """a path that climbs to the right"""
    return .16 * x + .05 * math.sin(x * .8)
