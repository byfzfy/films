"""Places, things and extra fields of "I Lost My 100-Day Streak. Did I Lose Everything?". FINISHED: the animators use it and do not change it (every change here draws all scenes again).
base_world.py and ownfx.py in this folder are this film's OWN COPIES of the Short auto12242 (his room, den, road, hill, summit, shoes, the breaking 100, effects). They are made once, when they are missing. The Short itself is only read.
PLACES   room den road hill summit (the Short, summit with a bench)      new: kitchen busstop stairs canal depot tunnel
THINGS   from the Short: pair wpair pad sphone piece piecelow      new shoes, single, origin under the ankle: nshoe (new) ushoe (used) oshoe (broken open) wshoe (taped)     dnew dshoe = one shoe that hangs from its lace, origin = upper end of the lace
         aclock (alarm clock, origin = its feet; hide the one of the room with without=("alarm",))   shoebox  towel (hangs from its origin)  spanish (open book)  salad  pizza  parcel (.36 wide, origin = middle)  toast  umbrella (origin = grip, roof 0.85 above)
         tape (roll)  rag  blanket (hangs over an arm)  duck (origin = ground)  bus (go=; origin = ground under its middle, x forward, door on the side of the pavement at x +2.85, back window at x -4)
FIELDS   all fields of base_world.py (wear, count, day, smile, eyelight, ghost, shine, vio, gold, ring, cal, quilt, patch, fingers)  and new:
  feet={"Y": ("open", "used")}  or keys [(s, (left, right)), ...]     shoes per foot: "new" "used" "open" "worn" "sock" "boot" None. Without the field he wears socks (depot and busstop: boots).The runner R always has taped shoes; feet={"R": (None, None)} takes them off
  belt={"Y": 0 | 1}    running belt with pocket. Without this field he wears it on road, hill, canal, tunnel and summit
  num=dict(t="71" | [(0, "99"), (1.2, "100")], at=(x, y, z) | keys, size=height in metres | keys, turn=0, lum=1.2 | keys, light=1., grey=keys, crack=keys 0..1, red=keys, pop=1)   golden number that stands in the place, at = middle of its foot. Up to three: num=[dict, dict]
  phone=[(s, "100")]   what sphone shows: any number, "DAY 1", "call", "dark"        glass=keys 0..1   the sunrise as a small reflection on the glass
  drain=keys 0..1      colour leaves the whole picture             sun=keys 0..1   summit: the sun comes up (0 = below the edge; without the field it is up)
  leaf=keys 0..1       stairs: the house door opens               busdoor=keys 0..1   1 = open           kid=keys 0..1   the child's mouth opens
  show=("winframe",)   den: window frame with rain drops in front (camera y < -3.2)         show=("doorglass",)   den: the back door is a closed glass door"""
import math, os, random, shutil, sys
_H = os.path.dirname(os.path.abspath(__file__))
for _a, _b in (("world.py", "base_world.py"), ("ownfx.py", "ownfx.py")):
    if not os.path.exists(f"{_H}/{_b}"): shutil.copyfile(f"{_H}/../auto12242/{_a}", f"{_H}/{_b}")
import base_world as BW
from base_world import *
import ownfx
BUSY = {}

# ------------------------------------------------------------------ light of the new places and moments
LOOKS.update(
    roomgrey=mood("lamp", low="#6a7078", high="#474d56", sky=1.5, stars=0., key=105, keycol="#c0c5cc", rimc="#d0d4da", rimk=55, rim=.5, fog="#50545a", fogat=2.4, foglen=6., fogk=.5, lamps=.10, flat=.58, tint="#d8dadd", exp=.95),
    roomblue=mood("lamp", low="#2c3c66", high="#141c38", sky=1.0, stars=.3, key=62, keycol="#7f96e0", rimc="#a8c0ff", rimk=70, rim=.8, fog="#18203c", fogk=.35, lamps=.22, flat=.56, tint="#e2e6ff", exp=.95),
    kitchnight=mood("lamp", low="#4a4a5e", high="#262a40", sky=1.2, key=110, keycol="#c0b4c8", rimc="#ffc27a", rimk=80, rim=.8, lamps=1.7, flat=.68, tint="#fff0dc", exp=1.15),
    kitchcold=mood("lamp", low="#26365c", high="#121a34", sky=.9, key=66, keycol="#86a0ea", rimc="#9fc0ff", rimk=70, rim=.8, fog="#1a2444", lamps=.42, flat=.58, tint="#e6ecff", exp=.95),
    busrain=mood("rain", low="#4a4a6c", high="#1c2342", key=105, rimc="#ffce8a", rimk=110, rim=.95, flat=.70, tint="#fff0dc", fog="#343a5c", fogat=14., foglen=70., fogk=.75, lamps=1.2, exp=.95),
    busmorn=mood("cold", low="#ffd0a0", high="#7f9cc8", sun=2.4, suncol="#ffdcae", dir=(-.6, .45, -.5), fog="#b8b4be", fogat=14., foglen=70., lamps=.4, flat=.86, exp=.05),
    stairsdim=mood("lamp", low="#33507c", high="#182444", sky=1.0, key=62, keycol="#90a4e0", rimc="#ffc27a", rimk=70, lamps=1.0, flat=.62, exp=.85),
    canalfrost=mood("cold", low="#ffc9a0", high="#7f9ad0", sky=.95, sun=2.0, suncol="#ffd2a0", dir=(-.75, .35, -.30), key=60, keycol="#bcd0f6", rimc="#ffe6c0", rimk=80, rim=.7, fog="#c0b4c4", fogat=5., foglen=22., fogk=.75, mist=.35, lamps=.5, flat=.82, exp=.05),
    canalfog=mood("cold", low="#b4bec6", high="#8c9aa8", sun=.5, fog="#a4b0ba", fogat=3., foglen=11., fogk=.9, mist=.7, lamps=.9, flat=.80, exp=.05),
    depotcold=mood("lamp", low="#33405c", high="#1a2338", key=80, keycol="#9fb0dc", rimc="#ffc27a", rimk=80, rim=.8, fog="#262f46", fogat=6., foglen=22., fogk=.6, lamps=1.0, flat=.66, exp=.75),
    tunnelcold=mood("rain", low="#3c4870", high="#1a2140", key=62, keycol="#8ea2e0", rimc="#ffca80", rimk=120, rim=1., fog="#262f50", fogat=9., foglen=40., fogk=.6, lamps=1.0, flat=.68, exp=.85),
    hillrain=mood("rain", low="#4e5676", high="#20284a", key=100, rimc="#ffcf96", rimk=90, rim=.9, fog="#3c4466", fogat=9., foglen=42., fogk=.85, lamps=1.3, flat=.70, tint="#f4ead8", exp=.95),
    hillfog=mood("cold", low="#b0b8c4", high="#8a98aa", sun=.4, fog="#a2acb8", fogat=3.5, foglen=13., fogk=.92, mist=.5, lamps=1.2, flat=.80, exp=.05),
    hillwind=mood("dawn", low="#e8b088", high="#5a6a9c", rimk=80, flat=.80, fogat=10., foglen=60., exp=.08),
    hillclear=mood("dawn", low="#ffd0a0", high="#5f86c4", sun=3.0, suncol="#ffdcae", rimk=70, flat=.86, fog="#c0a8a8", fogat=16., foglen=95., fogk=.6, exp=.05),
    summitblue=mood("night", low="#a86a6c", high="#1c2856", sky=1.0, stars=.35, sun=.8, suncol="#90a8ff", dir=(.35, .55, -.7), key=88, keycol="#93a6e0", rimc="#ffb890", rimk=70, rim=.8, fog="#54507e", fogat=20., foglen=110., fogk=.75, mist=0., lamps=1., flat=.64, exp=.80),
    summitgrey=mood("cold", low="#dde2e6", high="#a3b2c0", sun=1.0, fog="#c0c8d0", fogat=18., foglen=90., fogk=.7, lamps=.1, flat=.82, exp=.0))
import stick_looks
stick_looks.DEFAULT.update(kitchen="kitchnight", busstop="busrain", stairs="stairsdim", canal="canalfrost", depot="depotcold", tunnel="tunnelcold")

# ------------------------------------------------------------------ shoes in four states
def drop_part(g, k):
    n = len(g.P[k]); [L.pop(k) for L in (g.P, g.N, g.I, g.T, g.C, g.K, g.S)]; g.nv -= n
    for j in range(k, len(g.I)): g.I[j] = g.I[j] - n
def shoe4(g, sd, kind="worn", at=(0, 0, 0), rz=0.):
    n0 = len(g.P)
    if kind in ("sock", "boot"):   # what he wears when he does not run: thick socks at home, dark shoes at work and in town
        c = "#e9e1cf" if kind == "sock" else "#4a3230"; g.box((.285, .150, .115), (.045, -sd * .004, .060), c, "cloth", .052, n=3); g.rod((-.010, 0, .070), (-.012, 0, .200), .072, c, "cloth", r2=.070, nu=22); g.rod((-.012, 0, .185), (-.012, 0, .215), .078, "#e8743a" if kind == "sock" else "#2c1e20", "cloth", nu=22)
        if kind == "boot": g.box((.300, .158, .030), (.045, -sd * .004, .015), "#1c1a22", "rubber", .012)
        moved(g, n0, TR(at) @ RZ(rz)); return
    shoe(g, sd, 0 if kind == "new" else 1)
    if kind in ("used", "open"): drop_part(g, len(g.P) - 7)   # the strip of tape
    if kind == "open":   # the upper lifts off the sole like a mouth
        for j in range(n0, len(g.P) - 1):
            if j in (n0 + 1, n0 + 2): continue
            P = g.P[j].copy(); P[:, 2] += np.maximum(0, P[:, 0] - .045) * .62; g.P[j] = P
        g.box((.115, .135, .010), (.105, 0, .052), "#3a1214", "cloth", .004); g.ball(.040, (.110, 0, .066), "#e8c890", "cloth", (1.5, 1.1, .5))
    moved(g, n0, TR(at) @ RZ(rz))
def _hang(g, kind):
    n0 = len(g.P); shoe4(g, -1, kind); moved(g, n0, TR((0, 0, -.20)) @ RY(1.0) @ TR((-.05, 0, -.17))); c = "#f0482a" if kind == "new" else "#6e6250"; g.rope([(0, 0, .05), (.004, .004, -.04), (-.003, 0, -.12), (0, 0, -.20)], .0065, c, "cloth", nu=6)
def t_nshoe(g): shoe4(g, 1, "new")
def t_ushoe(g): shoe4(g, 1, "used")
def t_oshoe(g): shoe4(g, 1, "open")
def t_wshoe(g): shoe4(g, 1, "worn")
def t_upair(g): shoe4(g, 1, "used", (0, .105, 0), .14); shoe4(g, -1, "used", (.05, -.105, 0), -.10)
def t_dnew(g): _hang(g, "new")
def t_dshoe(g): _hang(g, "worn")

# ------------------------------------------------------------------ things
def t_aclock(g):
    c = Vector((0, 0, .15)); g.rod(c + Vector((0, -.045, 0)), c + Vector((0, .045, 0)), .105, "#d9483b", "plain", nu=28); g.rod(c + Vector((0, -.055, 0)), c + Vector((0, -.044, 0)), .086, "#fff6dc", "glow", nu=28, a_=.7); [g.ball(.042, c + Vector((e * .066, 0, .110)), "#d9b46a", "metal", (1, 1, .8)) for e in (1, -1)]; g.rod(c + Vector((0, 0, .10)), c + Vector((0, 0, .150)), .008, "#d9b46a", "metal"); g.ball(.016, c + Vector((0, 0, .150)), "#d9b46a", "metal")
    [g.rod(c + Vector((e * .055, 0, -.08)), c + Vector((e * .085, 0, -.150)), .012, "#d9b46a", "metal") for e in (1, -1)]; g.box((.011, .010, .066), c + Vector((0, -.060, .028)), "#201a1a", r=.002); g.box((.048, .010, .011), c + Vector((-.020, -.060, 0)), "#201a1a", r=.002)
def t_shoebox(g): g.on((.38, .27, .13), 0, 0, 0, "#c65a3a", "paper", r=.008); g.on((.40, .29, .045), .01, 0, .115, "#e8dcc4", "paper", r=.008); g.box((.12, .006, .05), (0, -.148, .06), "#f6f1e4", "paper", .002)
def t_towel(g): g.box((.34, .035, .50), (0, 0, -.24), "#e9efe8", "cloth", .014, n=2, warp=lambda x, y, z: (x * (1 + .06 * np.sin(z * 9)), y + .018 * np.sin(x * 22), z)); [g.box((.345, .040, .022), (0, 0, z), "#3f8f8a", "cloth", .008) for z in (-.40, -.44)]
def t_spanish(g):
    g.box((.44, .30, .014), (0, 0, .007), "#c0392f", "paper", .005); [g.box((.205, .275, .026), (s * .104, 0, .024), "#f4eedd", "paper", .008, rot=RY(s * .06)) for s in (1, -1)]; [g.box((.15, .010, .002), (s * .105, .10 - .028 * i, .040 + .001 * s), "#8b8478", "paper", .001, rot=RY(s * .06), n=1) for s in (1, -1) for i in range(7) if not (s > 0 and i > 4)]; g.box((.040, .012, .003), (.175, -.118, .036), "#c0392f", "paper", .001)
def t_salad(g):
    g.rod((0, 0, 0), (0, 0, .085), .085, "#e6e0d2", "plain", r2=.155, nu=26); R = random.Random(4)
    for i in range(16): a = R.uniform(0, 6.28); r = R.uniform(0, .11); g.rock((.10, .08, .035), (math.cos(a) * r, math.sin(a) * r, .095 + R.uniform(0, .03)), R.choice(("#5f9a3c", "#79b04a", "#4a8038")), "leaf", seed=i, nu=10, rough=.5)
    [g.ball(.024, (x, y, .125), "#d8402f", "plain", nu=12) for x, y in ((.05, .03), (-.05, -.03), (.01, .07))]
def t_pizza(g):
    g.box((.42, .42, .035), (0, 0, .018), "#c9a26a", "paper", .005); g.box((.42, .03, .40), (0, .22, .20), "#b98f58", "paper", .005, rot=RX(-.2)); n = 30; P = [(0, 0, .058)] + [(math.cos(a) * .165, math.sin(a) * .165, .055) for a in np.linspace(.75, 2 * PI, n)]; put(g, P, [(0, i, i + 1) for i in range(1, n)], "#f0b545", "plain", 0, False, False); g.rope([(math.cos(a) * .165, math.sin(a) * .165, .058) for a in np.linspace(.75, 2 * PI, 22)], .017, "#c07a35", "plain"); [g.rod((x, y, .056), (x, y, .064), .024, "#b8372a", "plain", nu=12) for x, y in ((-.06, .06), (.03, -.10), (-.10, -.03), (.02, .11), (-.02, -.02))]
def t_parcel(g): g.box((.36, .30, .24), (0, 0, 0), "#b98a56", "paper", .010); g.box((.364, .055, .244), (0, 0, 0), "#dcc08c", "paper", .006); g.box((.13, .09, .004), (-.07, -.085, .121), "#f4efe2", "paper", .002); [g.box((.012, .05, .002), (-.115 + .018 * i, -.085, .1235), "#1d1b22", "paper", .001, n=1) for i in range(5)]
def t_toast(g): g.box((.022, .12, .12), (0, 0, .05), "#b87a3a", "paper", .010); g.box((.026, .095, .092), (0, 0, .05), "#e7b56a", "paper", .008); g.ball(.024, (0, .058, .105), "#f6e8b0", "plain", (.7, 1, 1), nu=10)
def t_umbrella(g):
    g.rod((0, 0, -.10), (0, 0, .95), .013, "#1c1a26", "metal"); g.rope([(0, 0, -.10), (.02, 0, -.15), (.055, 0, -.15), (.07, 0, -.10)], .015, "#7a4a2c", "wood"); n = 24; P = [(0, 0, .94)]
    for r, z in ((.24, .90), (.44, .80), (.58, .66)): P += [(math.cos(2 * PI * j / n) * r * (1 - .05 * abs(math.sin(4 * 2 * PI * j / n)) * (r > .5)), math.sin(2 * PI * j / n) * r * (1 - .05 * abs(math.sin(4 * 2 * PI * j / n)) * (r > .5)), z + (.03 * abs(math.sin(4 * 2 * PI * j / n)) if r > .5 else 0)) for j in range(n)]
    put(g, P, [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)] + [(1 + k * n + j, 1 + (k + 1) * n + j, 1 + (k + 1) * n + (j + 1) % n, 1 + k * n + (j + 1) % n) for k in (0, 1) for j in range(n)], "#4a3c8c", "cloth", 0, True, False); [g.rod((0, 0, .92), (math.cos(a) * .55, math.sin(a) * .55, .67), .005, "#8a86a8", "metal", nu=5) for a in np.linspace(0, 2 * PI, 9)[:-1]]; g.rod((0, 0, .94), (0, 0, 1.02), .010, "#1c1a26", "metal")
def t_tape(g): n = 26; P = [(math.cos(2 * PI * j / n) * r, y, math.sin(2 * PI * j / n) * r) for r, y in ((.062, -.026), (.062, .026), (.036, .026), (.036, -.026)) for j in range(n)]; put(g, P, [(k * n + j, k * n + (j + 1) % n, ((k + 1) % 4) * n + (j + 1) % n, ((k + 1) % 4) * n + j) for k in range(4) for j in range(n)], "#d3dae2", "metal", .12, True, False); g.box((.050, .050, .003), (.030, 0, -.060), "#e6ecf2", "metal", .001, a=.12)
def t_rag(g): g.box((.15, .19, .05), (0, 0, 0), "#e8e2d2", "cloth", .02, n=3, warp=lambda x, y, z: (x, y, z + .016 * np.sin(x * 40 + y * 24)))
def t_blanket(g): g.box((.16, .62, .10), (0, 0, .03), "#345c94", "cloth", .045); g.box((.055, .60, .70), (.075, 0, -.31), "#345c94", "cloth", .026, warp=lambda x, y, z: (x + .02 * np.sin(y * 17), y, z)); g.box((.055, .58, .52), (-.070, 0, -.22), "#2e5286", "cloth", .026); g.box((.060, .605, .08), (.076, 0, -.63), "#dfe7f2", "cloth", .02)
def t_duck(g):
    g.ball(.13, (0, 0, .155), "#8a6a4c", "leaf", (1.35, .85, .78)); g.ball(.09, (-.15, 0, .19), "#5f4632", "leaf", (1.2, .6, .5)); g.rod((.10, 0, .19), (.145, 0, .31), .042, "#2f7a55", "plain", r2=.036); g.rod((.105, 0, .215), (.112, 0, .232), .046, "#f2eee0", "plain"); g.ball(.056, (.155, 0, .335), "#2f7a55", "plain"); g.box((.075, .045, .016), (.222, 0, .322), "#e8a52e", "plain", .007); [g.ball(.010, (.180, s * .044, .350), "#0d0a16", "plain", nu=8) for s in (1, -1)]; [(g.rod((.01, s * .045, .08), (.02, s * .045, .015), .008, "#e8a52e", "plain", nu=6), g.box((.06, .045, .010), (.035, s * .045, .006), "#e8a52e", "plain", .004)) for s in (1, -1)]
def t_bus(g):
    B1, B2, D = "#2f6480", "#efe3c8", "#1a1f2c"; g.box((8, 2.36, .12), (0, 0, .42), "#4a505c", "metal", .02); g.box((8, 2.44, .12), (0, 0, 2.94), B2, "metal", .05)
    for y in (1.2, -1.2):
        for a, b in (((-4, 4),) if y > 0 else ((-4, 2.2), (3.5, 4))): g.box((b - a, .08, .78), ((a + b) / 2, y, .80), B1, "metal", .02); g.box((b - a, .09, .10), ((a + b) / 2, y, 1.21), B2, "metal", .02)
        g.box((8, .08, .42), (0, y, 2.68), B2, "metal", .02); [g.box((.10, .08, 1.3), (x, y, 1.84), B1, "metal", .015) for x in ((-3.95, -2.6, -1.3, 0, 1.2, 2.15, 3.55, 3.95) if y < 0 else (-3.95, -2.6, -1.3, 0, 1.3, 2.6, 3.95))]
        [(g.rod((x, y * .92, .42), (x, y * 1.045, .42), .42, "#14151c", "rubber", nu=26), g.rod((x, y * 1.045, .42), (x, y * 1.06, .42), .20, "#98a2b0", "metal", nu=18)) for x in (-2.5, 1.5)]
    for x, a in ((-4.0, "#ff3a2a"), (4.0, "#fff0c8")): g.box((.08, 2.4, .78), (x, 0, .80), B1, "metal", .03); g.box((.09, 2.4, .42), (x, 0, 2.68), B2, "metal", .03); [g.box((.09, .16, 1.3), (x, s * 1.12, 1.84), B1, "metal", .02) for s in (1, -1)]; [g.ball(.09, (x * 1.012, s * .92, .82), a, "glow", (.4, 1, 1), a=5.) for s in (1, -1)]; g.box((.12, 2.3, .14), (x, 0, .46), D, "rubber", .03)
    g.box((.05, 1.3, .22), (4.05, 0, 2.70), "#ffc56a", "glow", .01, a=2.2); g.box((.05, .5, .16), (-4.05, .4, 2.70), "#ffc56a", "glow", .01, a=2.0); g.box((7.2, .20, .03), (0, 0, 2.86), "#fff0d0", "glow", .01, a=4.)
    for i in range(5):
        for s in (1, -1):
            if s < 0 and i > 3: continue
            x = -2.7 + 1.15 * i; g.box((.46, .86, .12), (x, s * .70, .86), "#a8433c", "cloth", .04); g.box((.10, .86, .66), (x - .24, s * .70, 1.22), "#a8433c", "cloth", .04)
    g.box((.60, 2.2, .14), (-3.45, 0, .92), "#a8433c", "cloth", .05); [g.rod((x, -.35, .48), (x, -.35, 2.85), .018, "#ffcf4a", "metal", nu=8) for x in (-1.9, .4, 2.3)]
    C, x, y = "#ff8a3a", -3.52, .30; g.rod((x, y, 1.0), (x, y, 1.40), .13, C, "plain", r2=.10, nu=18); g.ball(.185, (x, y, 1.62), C, "plain", nu=26); g.ball(.192, (x + .025, y, 1.665), "#6a3a22", "cloth", (1., 1.02, .95), nu=26); [g.ball(.024, (x - .172, y + s * .066, 1.65), "#0d0a16", "plain", (.5, 1, 1.4), nu=10) for s in (1, -1)]; [g.rod((x - .02, y + s * .12, 1.34), (x - .34, y + s * .20, 1.22), .042, C, "plain") for s in (1, -1)]
    g.ball(.185, (x - .006, y, 1.612), C, "plain", nu=26)
for f in (t_nshoe, t_ushoe, t_oshoe, t_wshoe, t_upair, t_dnew, t_dshoe, t_aclock, t_shoebox, t_towel, t_spanish, t_salad, t_pizza, t_parcel, t_toast, t_umbrella, t_tape, t_rag, t_blanket, t_duck, t_bus): setattr(PL, f.__name__, f)

# ------------------------------------------------------------------ summit with the bench, den with windows
BENCH = dict(left=(-2.45, -.78, 90), right=(-1.70, -.78, 90))
@place("summit")
def summit2():
    """the summit of the Short and a wooden bench that looks at the city: seats at x -2.45 and -1.70, y -.78 (90 degrees, hip .56). He arrives on the road (x 0) and stops at the edge (0, 1.0)"""
    a = len(PL.stick_build.MADE); BW.summit()
    for o in PL.stick_build.MADE[a:]:
        if o.name.startswith(("disc", "shaft")): o["name"] = "sun"
    g = Big(); X, Y = -2.075, -.86; [g.box((1.62, .115, .045), (X, Y + .14 - .135 * i, .445), "#8a5a38", "wood", .012) for i in range(3)]; [g.box((1.62, .035, .115), (X, Y - .27 - .03 * i, .66 + .15 * i), "#8a5a38", "wood", .012, rot=RX(.18)) for i in range(2)]
    for s in (1, -1): x = X + s * .66; g.box((.07, .42, .06), (x, Y, .40), "#3a3f4e", "metal", .012); [g.box((.07, .06, .42), (x, Y + q, .20), "#3a3f4e", "metal", .012) for q in (.17, -.17)]; g.box((.06, .05, .52), (x, Y - .27, .66), "#3a3f4e", "metal", .012, rot=RX(.18))
    g.make("bench", ink=.010)
@place("den")
def den2():
    BW.den(); g = Big(); W = "#4c3c44"; [g.box(s, at, W, "stone", .01, n=1) for s, at in (((8, .12, 1.4), (0, -2.9, -.05)), ((8, .12, 4), (0, -2.9, 4.45)), ((3, .12, 5), (-3.45, -2.9, 1.9)), ((3, .12, 5), (3.45, -2.9, 1.9)))]; fr = "#d8ceba"; [g.box((3.9, .16, .10), (0, -2.94, z), fr, "wood", .015) for z in (.68, 2.42)]; [g.box((.10, .16, 1.8), (x, -2.94, 1.55), fr, "wood", .015) for x in (-1.92, 0, 1.92)]; R = random.Random(3)
    [g.ball(R.uniform(.006, .018), (R.uniform(-1.85, 1.85), -2.97, R.uniform(.78, 2.32)), "#cfe2ff", "glass", (1, .5, 1.3), nu=8, a=.35) for _ in range(150)]; g.make("winframe", ink=0)
    g = Big(); A, B = 1.76, 2.64; [g.box((.07, .05, 2.12), (x, 2.62, 1.06), "#e2d2b4", "wood", .01) for x in (A + .03, B - .03)]; [g.box((B - A, .05, .07), ((A + B) / 2, 2.62, z), "#e2d2b4", "wood", .01) for z in (.06, .80, 2.10)]; [g.ball(R.uniform(.005, .014), (R.uniform(A, B), 2.66, R.uniform(.1, 2.1)), "#cfe2ff", "glass", (1, .5, 1.3), nu=8, a=.35) for _ in range(60)]; g.make("doorglass", ink=.004)

@place("room")
def room2():
    """his room of the Short and a chair (-3.05, 1.28, seat .47). show=("ceiling",) a low ceiling at 3.30     show=("clothes",) his clothes on the floor in front of the chair"""
    BW.room(); g = Big(); X, Y = -3.05, 1.28; g.box((.46, .46, .05), (X, Y, .455), "#8a4a3c", "wood", .015); [g.on((.045, .045, .44), X + a * .19, Y + b * .19, 0, "#5a3226", "woodz") for a in (1, -1) for b in (1, -1)]; [g.on((.045, .045, .54), X + a * .19, Y + .20, .47, "#5a3226", "woodz") for a in (1, -1)]; [g.box((.40, .03, .09), (X, Y + .20, .70 + .18 * i), "#8a4a3c", "wood", .012) for i in range(2)]; g.make("chair", ink=.007)
    g = Big(); g.box((8.7, 8.6, .12), (-.65, -1.7, 3.40), "#3c4668", "concrete", .01, n=1); [g.box((8.7, .16, .14), (-.65, y, 3.30), "#2e3654", "wood", .02, n=1) for y in (-3, -1.2, .6, 2.4)]; g.make("ceiling", ink=.006)
    g = Big(); [g.box(s, p, c, "cloth", .035, rz=r, warp=lambda x, y, z: (x, y, z + .022 * np.sin(x * 21 + y * 15))) for s, p, c, r in (((.46, .34, .07), (-2.62, .62, .045), "#3f6d8c", .4), ((.38, .22, .07), (-2.40, .78, .095), "#d8d2c4", -.5), ((.56, .16, .08), (-2.88, .50, .05), "#7a4450", .1), ((.20, .10, .06), (-2.20, .48, .04), "#e8743a", .9))]; g.make("clothes", ink=.006)
    # show=("hillwin",) without=("outside",): his hill in the window instead of the roofs, for a camera left of the window that looks right
    g = Big(); hz = lambda x: .55 + 2.75 * math.exp(-((x - 2.45) / 1.25) ** 2); X_ = np.linspace(-2.5, 7.5, 60); n = len(X_); put(g, [(x, 6.8, -1.) for x in X_] + [(x, 6.8, hz(x)) for x in X_], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], "#2c4078", "glow", .55, False, False)
    Q_ = [(1.05, .95), (3.35, 1.35), (1.75, 1.95), (2.95, 2.40), (2.15, 2.85), (2.45, 3.22)]; g.rope([(x, 6.76, z) for x, z in Q_], .035, "#5a74b8", "glow", nu=6); [g.ball(.045, (a[0] + (b[0] - a[0]) * u, 6.70, a[1] + (b[1] - a[1]) * u + .07), "#ffd08a", "glow", nu=8, a=3.) for a, b in zip(Q_, Q_[1:]) for u in (.15, .5, .85)]; g.make("hillwin", ink=0)

# ------------------------------------------------------------------ 6 kitchen
@place("kitchen")
def kitchen():
    """his small kitchen at night. Table middle (.45, .55), top .76; his chair (-.42, .55, 0) = looks right; guitar with laundry (-2.05, 1.75), stand at (-1.45, 1.55, 180); sink left at the back with a dripping tap; fridge right (2.2, 1.95); hanging lamp with a moth over the table; window (0, 2.4)"""
    g = Big(); tiles(g, (-4.2, 3.0), (-5.4, 2.4), "#6a5f58", "#8a7a68", .60); g.make("floor", ink=.003); g = Big(); W = "#4f6470"; panel(g, 7.4, 4.6, (-.6, 2.46, 2.3), W); panel(g, 8, 4.6, (3.06, -1.5, 2.3), shade(W, .85), "x"); panel(g, 8, 4.6, (-4.26, -1.5, 2.3), shade(W, .85), "x"); g.box((7.4, .05, .14), (-.6, 2.38, .07), "#2c3844", "wood", .01)
    for i in range(12):
        for j in range(3): g.box((.235, .03, .165), (-3.95 + .245 * i, 2.385, 1.02 + .175 * j), vary("#d8d2c0", .07), "tile", .006, n=1)
    window(g, .35, 2.38, 1.95, 1.15, 1.10, "#d0c6b2", "#4a68a8", .55); g.box((3.0, .62, .86), (-2.55, 2.10, .43), "#7a4a3a", "wood", .02); g.box((3.06, .68, .05), (-2.55, 2.08, .89), "#d2c8b4", "concrete", .01); [(g.box((.68, .02, .66), (-3.65 + .74 * i, 1.78, .46), "#8a5644", "wood", .015), g.ball(.018, (-3.38 + .74 * i, 1.76, .70), "#d9b46a", "metal")) for i in range(4)]
    g.box((.62, .42, .02), (-2.95, 2.08, .918), "#8f9aa6", "metal", .008); g.box((.54, .34, .012), (-2.95, 2.08, .926), "#3a424e", "metal", .006); g.rope([(-2.95, 2.32, .92), (-2.95, 2.32, 1.16), (-2.95, 2.24, 1.22), (-2.95, 2.14, 1.20), (-2.95, 2.12, 1.14)], .017, "#c7cedb", "metal"); [g.rod((-2.45 + .02 * (i % 2), 2.1, .92 + .035 * i), (-2.45 + .02 * (i % 2), 2.1, .945 + .035 * i), .125, ("#e6e0d2", "#7fa0b8")[i % 2], "plain", nu=22) for i in range(5)]; g.rod((-1.75, 2.12, .92), (-1.75, 2.12, 1.12), .095, "#c94f3a", "metal", r2=.075); g.rope([(-1.83, 2.12, 1.10), (-1.80, 2.12, 1.22), (-1.70, 2.12, 1.22), (-1.67, 2.12, 1.10)], .011, "#2a2a32", "metal"); shelf(g, -2.6, 2.28, 1.85, 1.7)
    F = 2.25; g.box((.80, .74, 1.92), (F, 2.0, .97), "#dcd8cc", "metal", .05); g.box((.76, .03, .012), (F, 1.62, 1.32), "#8f8c84", "metal", .004); [g.box((.03, .05, .34), (F - .32, 1.60, z), "#8f9aa6", "metal", .01) for z in (1.10, 1.56)]; [g.box((.13, .008, .11), (F + x, 1.622, z), c, "paper", .003, rz=0, rot=RY(q)) for x, z, c, q in ((.05, 1.62, "#ffe08a", .1), (.20, 1.50, "#ff9a7a", -.15), (-.06, 1.05, "#a8d8ff", .06))]
    X, Y = .45, .55; g.box((1.12, .80, .05), (X, Y, .735), "#9a6a44", "wood", .015); [g.on((.055, .055, .71), X + a * .50, Y + b * .34, 0, "#5f3f2a", "woodz") for a in (1, -1) for b in (1, -1)]
    for cx, sg in ((-.42, 1), (1.42, -1)): g.box((.42, .42, .045), (cx, Y, .455), "#a8573c", "wood", .015); [g.on((.04, .04, .44), cx + a * .18, Y + b * .18, 0, "#6a3626", "woodz") for a in (1, -1) for b in (1, -1)]; [g.on((.04, .04, .50), cx - sg * .19, Y + b * .18, .46, "#6a3626", "woodz") for b in (1, -1)]; [g.box((.03, .38, .08), (cx - sg * .19, Y, .72 + .16 * i), "#a8573c", "wood", .01) for i in range(2)]
    g.make("furniture"); g = Big(); n0 = len(g.P)   # guitar leans in the corner, one string is broken, socks and a shirt hang on it
    def body_(r0, r1, z, a, b, c): R_ = [[(math.cos(t) * r0 * k, y, z + math.sin(t) * r1 * k) for t in np.linspace(0, 2 * PI, 25)[:-1]] for y, k in ((a, .96), (a + .012, 1.), (b - .012, 1.), (b, .96))]; loft(g, R_, c, "wood")
    body_(.215, .195, .24, -.05, .05, "#b5652e"); body_(.165, .15, .50, -.05, .05, "#b5652e"); g.rod((0, -.056, .42), (0, -.050, .42), .055, "#1c1210", "plain", nu=22); g.box((.062, .034, .62), (0, -.030, .93), "#4a2c1e", "wood", .01); g.box((.092, .028, .17), (0, -.024, 1.31), "#2a1a14", "wood", .01); g.box((.13, .02, .025), (0, -.058, .24), "#2a1a14", "wood", .004); [g.rod((x, -.062, .24), (x, -.050, 1.26), .0022, "#e8e2d0", "metal", nu=4) for x in (-.016, -.004, .008)]; g.rope([(.020, -.062, .24), (.05, -.10, .42), (.10, -.12, .40), (.13, -.10, .30)], .0024, "#e8e2d0", "metal", nu=4); [g.ball(.013, (s * .056, -.02, 1.27 + .035 * i), "#d9b46a", "metal", nu=8) for s in (1, -1) for i in range(3)]
    g.box((.36, .06, .42), (-.09, -.075, .90), "#7fa0c8", "cloth", .025, rot=RY(.10)); [g.box((.07, .03, .19), (x, -.08, 1.12 - .02 * abs(x) * 10), c, "cloth", .014) for x, c in ((.075, "#e8e2d2"), (.15, "#e8743a"))]; g.rod((-.30, -.03, 1.20), (.24, -.03, 1.20), .009, "#5f3f2a", "wood"); moved(g, n0, TR((-2.05, 1.62, 0)) @ RZ(-.45) @ RX(-.10)); g.make("guitar")
    g = Big(); g.rod((X, Y, 1.96), (X, Y, 4.6), .008, "#20222c", "metal", nu=6); g.rod((X, Y, 1.78), (X, Y, 1.98), .24, "#c9573a", "metal", r2=.06, nu=26); g.ball(.055, (X, Y, 1.79), "#ffe2a6", "glow", a=7.); g.make("lamp"); drop_ = Big(); drop_.ball(.012, (0, 0, 0), "#cfe6ff", "glass", (1, 1, 1.5), nu=10, a=.6); o = drop_.make("drip", ink=0); moving(o, lambda m, T: TR((-2.95, 2.12, 1.13 - 4.9 * min(.205, max(0, (T % 1.7) - 1.2)) ** 2)))
    q = Big(); [q.ball(.016, (0, s * .018, 0), "#f0e2c0", "paper", (.6, 1.3, .2), nu=8, a=.5) for s in (1, -1)]; q.ball(.008, (0, 0, 0), "#6a5a48", nu=6); o = q.make("moth", ink=0); moving(o, lambda m, T: TR((X + .20 * math.sin(T * 2.7) + .06 * math.sin(T * 9.1), Y + .18 * math.cos(T * 3.3), 1.70 + .07 * math.sin(T * 5.3))) @ RX(.9 * math.sin(T * 46)))
    lamp("SPOT", (X, Y, 1.76), 330, "#ffc57e", (X, Y, 0), .35, 130); lamp("POINT", (X, Y - .1, 1.66), 26, "#ffb766", size=.5); lamp("AREA", (.35, 2.25, 1.95), 30, "#8fb2ff", (.3, -.6, .4), 1.0); shaft((X, Y + .05, 1.76), (X, Y + .05, .76), .36, 1.25, "#ffce90", .14); glow((X, Y - .06, 1.78), .52, "#ffc27a", .40); shaft((.35, 2.3, 2.4), (.2, .5, .05), .9, 1.6, "#8fb4ff", .12); SPOTS["kitchen"] = dict(chair=(-.42, .55, 0), guitar=(-1.45, 1.55, 180), table=(.45, .55, .76)); WIND["kitchen"] = (.03, 0)

# ------------------------------------------------------------------ 7 bus stop
def across(f, y, name, ink=.006):
    g = Big(); f(g); o = g.make(name, ink=ink); o.matrix_world = TR((0, y, 0)) @ RZ(PI); return o
@place("busstop")
def busstop():
    """bus stop at the end of the day. Pavement y -5.2 .. .6 (people run at y -.2), road y .6 .. 7: the bus drives to the right on y 2.1. Shelter x -1.6 .. 1.6, y -1.9 .. -.6: bench looks at the road, seats x -.45 and .45, y -1.25, 90 degrees. Film the bench from the road (y 3 .. 5, looking to -y: then +x is LEFT in the picture). The hill stands over the houses on the far side (y+)"""
    g = Big(); tiles(g, (-20, 24), (-5.2, .55), "#5c6070", "#525666", .72, "wet"); g.box((44, .18, .15), (2, .62, -.03), "#8a8d9b", "concrete", .03); g.box((44, .18, .15), (2, 7.1, -.03), "#8a8d9b", "concrete", .03); g.make("pavement", ink=.004); g = Big(); g.box((60, 6.5, .06), (2, 3.85, -.06), "#2c303d", "wet", .004, n=1); [g.box((1.2, .11, .006), (-18 + 2.8 * i, 4.0, -.028), "#a9a48f", "wet", .001, n=1) for i in range(15)]; g.box((60, 2.6, .10), (2, 8.45, -.03), "#525666", "wet", .01, n=1); g.make("road", ink=0)
    g = Big(); [lookbox(g, x, 9.6, 0, 4.9, h, c, .5, 70 + i) for i, (x, h, c) in enumerate(((-17, 5.2, "#5d4149"), (-12, 4.4, "#54505e"), (-7, 5.0, "#6d4538"), (-2, 4.2, "#4c4a5c"), (3, 4.8, "#5d4149"), (8, 4.3, "#54505e"), (13, 5.2, "#6d4538"), (18, 4.5, "#4c4a5c")))]; g.make("houses", ink=.006)
    def back(g):
        [lookbox(g, x, 3.6, 0, 4.9, h, c, .45, 90 + i) for i, (x, h, c) in enumerate(((-22, 6, "#4c4a5c"), (-17, 7.2, "#5d4149"), (-12, 5.4, "#54505e"), (-7, 6.8, "#6d4538"), (-2, 5.6, "#4c4a5c"), (3, 7.4, "#5d4149"), (8, 6.0, "#54505e"), (13, 7.0, "#6d4538"), (18, 6.2, "#4c4a5c")))]; g.box((46, .24, .62), (-2, .10, .31), "#6d5a54", "stone", .03); [g.rock((.95, .55, .62), (-24 + .78 * i, .16, .86), vary("#3f5a3c", .18), "leaf", seed=i, nu=10, rough=.45) for i in range(58)]
    across(back, -5.3, "backhouses"); g = Big(); g.box((60, 5, .05), (2, -7.6, -.04), "#4a4e5e", "wet", .01, n=1); g.make("yard", ink=0)
    g = Big(); F = "#2f3646"; [g.box((.08, .08, 2.45), (x, y, 1.22), F, "metal", .015) for x in (-1.6, 1.6) for y in (-1.9, -.65)]; g.box((3.6, 1.65, .09), (0, -1.28, 2.48), F, "metal", .03); g.box((3.3, .06, .08), (0, -.52, 2.42), "#ffe2ae", "glow", .01, a=2.6); [g.box((3.2, .04, .07), (0, -1.9, z), F, "metal", .01) for z in (.35, 1.35, 2.25)]; [g.box((.04, .04, 1.9), (x, -1.9, 1.3), F, "metal", .008) for x in (-.55, .55)]; [g.box((2.2, .125, .05), (0, -1.42 + .14 * i, .445), "#9a6a44", "wood", .012) for i in range(3)]; [g.box((.07, .34, .42), (x, -1.28, .21), F, "metal", .012) for x in (-.85, .85)]
    g.box((.12, 1.1, 1.75), (1.62, -1.28, 1.25), F, "metal", .02); g.box((.02, .96, 1.58), (1.55, -1.28, 1.25), "#7fb4d8", "glow", .006, a=1.2); g.box((.022, .60, .40), (1.538, -1.28, 1.55), "#ffd27a", "glow", .006, a=1.4); g.rod((2.35, .15, 0), (2.35, .15, 2.55), .035, F, "metal"); g.box((.05, .52, .52), (2.35, .15, 2.62), "#e0b13c", "metal", .03); g.rod((3.0, -1.9, 0), (3.0, -1.9, .62), .20, "#4d5a5e", "metal", nu=18, r2=.23); g.make("shelter", ink=.008); sign("BUS", (2.35, .115, 2.62), .17, "#e0b13c", "#1d2230", .48, .46)
    for x in (-7.5, 5.2): g = Big(); g.on((.34, .34, .30), x, -2.3, 0, "#2b2e3a", "metal", r=.05); g.rod((x, -2.3, .2), (x, -2.3, 3.7), .052, "#2b2e3a", "metal", r2=.04); g.rod((x, -2.3, 3.65), (x, -1.6, 3.90), .03, "#2b2e3a", "metal"); g.rod((x, -1.6, 3.92), (x, -1.6, 3.74), .07, "#2b2e3a", "metal", r2=.21); g.ball(.10, (x, -1.6, 3.71), "#ffe0a4", "glow", a=9.); g.make("post"); shaft((x, -1.55, 3.7), (x, -1.4, .05), .5, 3.2, "#ffd39a", .16); glow((x, -1.65, 3.71), .85, "#ffd39a", .45); lamp("SPOT", (x, -1.6, 3.62), 800, "#ffc987", (x, -.7, 0), .5, 125)
    g = Big(); hillfar(g, 6., 84., 56., 34., 34., [(-32, 60), (26, 54), (-10, 62), (20, 70), (2, 77), (6, 84)]); g.make("hillfar", ink=0); lamp("AREA", (0, -.75, 2.36), 95, "#ffdca8", (0, -.9, 0), 2.2, flicker=.35); lamp("AREA", (1.4, -1.28, 1.3), 24, "#9fd0ff", (0, -1.0, .8), .9, flicker=.5); SPOTS["busstop"] = dict(seatR=(-.45, -1.25, 90), seatL=(.45, -1.25, 90)); WIND["busstop"] = (.25, 0)

# ------------------------------------------------------------------ 8 stairwell with the house door
@place("stairs")
def stairs():
    """old stairwell. The stairs climb to the LEFT: 14 steps (.28 x .17) from x .2 up to x -3.7 (height = shots.STAIRS). People at y .15, hand rail on the wall side y .66. Lift with its sign in the back wall (1.35, 1.5). House door in the right wall: x 2.9, y -.80 .. .30, field leaf = how far it is open; outside it (x 3.0 .. 9) pavement and blue morning"""
    g = Big(); tiles(g, (-9.04, 2.84), (-3.0, 1.5), "#6a6058", "#4c4a50", .44); g.make("floor", ink=.003); g = Big(); W = "#6f7a58"; H_ = 6.2; panel(g, 28.0, H_, (-11.1, 1.56, H_ / 2), W); g.box((28.0, .05, 1.2), (-11.1, 1.485, .6), "#4a5a48", "concrete", .01, n=1); g.box((.12, 2.2, H_), (2.9, -1.9, H_ / 2), shade(W, .85), "concrete", .01, n=1); g.box((.12, 1.26, H_), (2.9, .93, H_ / 2), shade(W, .85), "concrete", .01, n=1); g.box((.12, 1.1, H_ - 2.2), (2.9, -.25, 2.2 + (H_ - 2.2) / 2), shade(W, .85), "concrete", .01, n=1); [g.box((.20, .08, 2.24), (2.9, y, 1.12), "#c9b48c", "wood", .015) for y in (-.84, .34)]; g.box((.20, 1.26, .10), (2.9, -.25, 2.25), "#c9b48c", "wood", .015)
    for i in range(14): x1 = .2 - .28 * i; g.box((.30, 1.5, .17 * (i + 1)), (x1 - .14, .70 - .75, .17 * (i + 1) / 2), vary("#8a8078", .06), "stone", .008, n=1); g.box((.05, 1.5, .02), (x1 - .02, -.05, .17 * (i + 1) + .002), "#5c5650", "stone", .005, n=1)
    g.box((6.2, 1.5, 2.38), (-6.82, -.05, 1.19), "#8a8078", "stone", .01, n=1); a = Vector((.35, .62, .98)); b = Vector((-3.75, .62, .98 + 2.45)); g.rod(a, b, .030, "#7a4a2c", "wood"); [g.rod((.2 - .28 * (i + .5), .62, .17 * (i + 1)), (.2 - .28 * (i + .5), .62, .98 + .598 * .28 * (i + .5) + .07), .010, "#2f3440", "metal", nu=6) for i in range(14)]; g.rod((.35, .62, 0), (.35, .62, 1.06), .038, "#5a3522", "wood"); g.ball(.055, (.35, .62, 1.10), "#7a4a2c", "wood")
    g.box((1.06, .06, 2.12), (1.35, 1.48, 1.06), "#39424e", "metal", .02); [g.box((.46, .04, 2.0), (1.35 + s * .24, 1.45, 1.02), "#7f8a96", "metal", .01) for s in (1, -1)]; g.ball(.030, (2.02, 1.47, 1.15), "#ff5a3a", "glow", (1, .5, 1), a=3.); [g.box((.30, .13, .36), (2.62, 1.40, 1.25 + .40 * j), "#8a9098", "metal", .012) for j in range(2)]; g.box((.9, .5, .02), (2.3, -.25, .012), "#5a4030", "cloth", .006); g.make("house"); sign("OUT OF\nORDER", (1.35, 1.40, 1.50), .115, "#f2ead2", "#b8352a", .62, .36)
    g = Big(); g.box((.06, 1.04, 2.14), (0, -.52, 1.08), "#6b3a2c", "wood", .015); [g.box((.085, .36, .74), (0, -.52 + s * .23, z), "#7d4a38", "wood", .015) for s in (1, -1) for z in (.58, 1.50)]; [g.ball(.040, (s * .07, -.92, 1.04), "#e0b34c", "metal") for s in (1, -1)]; o = g.make("leaf"); o.matrix_world = TR((2.9, .28, .01))
    g = Big(); g.box((9, 14, .06), (7.5, -.25, -.04), "#4c5468", "wet", .01, n=1); g.box((.10, 9, 7), (2.99, -5.4, 3.5), "#6d4538", "stone", .01, n=1); g.box((.10, 9, 7), (2.99, 4.9, 3.5), "#6d4538", "stone", .01, n=1); g.box((.10, 1.3, 4.6), (2.99, -.25, 4.62), "#6d4538", "stone", .01, n=1); g.box((.34, 1.5, .10), (3.12, -.25, .02), "#7a7d8b", "concrete", .02); [g.box((3, 3.4, h), (13.5, -9 + 3.7 * i, h / 2), ("#33405e", "#3a4568")[i % 2], "concrete", .02) for i, h in enumerate((5, 6.4, 4.6, 7, 5.4, 6))]; [g.box((.05, .5, .7), (11.97, -9.6 + 1.2 * i, 1.6 + 1.5 * (i * 7 % 3)), "#ffcf8a", "glow", .004, n=1, a=1.4) for i in range(16) if i % 3]; g.make("outside", ink=.006)
    q = Big(); q.rod((0, 0, 0), (0, 0, -1.6), .007, "#20222c", "metal", nu=6); q.rod((0, 0, -1.56), (0, 0, -1.66), .03, "#20222c", "metal"); q.ball(.062, (0, 0, -1.73), "#ffe2a6", "glow", a=8.); o = q.make("bulb"); o.matrix_world = TR((.75, .1, 4.6)); moving(o, swing(.05, 1.1, "Y")); lamp("POINT", (.75, 0, 2.82), 150, "#ffc27a", size=.3, flicker=.18); glow((.75, -.05, 2.87), .6, "#ffc27a", .42); lamp("AREA", (4.6, -.25, 2.6), 170, "#86a8ff", (1.6, -.1, .4), 1.6); lamp("SPOT", (-3.6, -.6, 5.6), 260, "#ffbf80", (-2.4, .2, 1.4), .5, 80); shaft((4.2, -.25, 2.3), (1.2, -.25, .05), .9, 1.7, "#9cb8ff", .15); SPOTS["stairs"] = dict(door=(2.25, -.25, 0), outside=(3.9, -.25, 0)); WIND["stairs"] = (.05, 0)

# ------------------------------------------------------------------ 9 canal
@place("canal")
def canal():
    """path beside a canal on a frosty morning. People run on y -.6 .. .6 along x (-24 .. 30). Water y 2.0 .. 8.5, .7 lower, with ducks. A railing stands at y 1.30 from x 5 to 11 (upper bar .96), behind it a footbridge arches over the water (x 9.6). Reeds, steam, bare trees, houses in the haze"""
    R = random.Random(12); f = lambda X, Y: -.02 - .85 * ss_(np, (Y - 1.55) / .75) * (Y < 5) + .05 * np.sin(X * 1.3 + Y) * np.clip((np.abs(Y) - 1.1) / .4, 0, 1) - .04 * np.maximum(0, -1.6 - Y); g = Big(); g.land((-28, 34), (-9, 2.5), f, lambda x, y, z: np.array(lin("#8c9a92"))[None, :3] * (1 + .22 * np.sin(x * 2.3 + y) * np.sin(y * 3.1))[:, None], "grass", (220, 60)); g.make("bank", ink=0); g = Big(); g.land((-28, 34), (-.98, .98), lambda X, Y: X * 0 + .005, "#8a8480", "earth", (120, 8)); [g.box((.62, .20, .12), (-27.7 + .64 * i, 1.32, .0), vary("#9aa0a8", .12), "stone", .03) for i in range(96)]; g.make("path", ink=.004)
    g = Big(); g.box((90, 8.0, .05), (3, 5.6, -.62), "#2c4456", "water", .01, n=1); g.make("water", ink=0); g = Big(); g.land((-40, 46), (8.6, 20), lambda X, Y: -.55 + .55 * ss_(np, (Y - 8.8) / 1.2) + .12 * np.sin(X * .5), "#7d8c86", "grass", (90, 16)); g.make("farbank", ink=0)
    g = Big(); [lookbox(g, x, 15, 0, 4.6, h, c, .4, 120 + i) for i, (x, h, c) in enumerate(((-22, 4.6, "#6a6272"), (-15, 5.8, "#7a5a58"), (-5, 4.4, "#5f6278"), (2.5, 6.2, "#6a6272"), (14, 5.0, "#7a5a58"), (21, 6.0, "#5f6278")))]; g.make("houses", ink=0)
    g = Big()
    for x, y, k in ((-13, 10.2, 1.3), (-8.5, 9.8, 1.1), (6.5, 10.4, 1.4), (17, 9.9, 1.2), (-16, -4.6, 1.2), (12, -5.0, 1.3)):
        g.rod((x, y, -.3), (x + .1, y, 1.9 * k), .12 * k, "#54484a", "woodz", r2=.07 * k)
        for i in range(9): a = R.uniform(0, 6.28); z = (1.1 + .13 * i) * k; p = Vector((x + math.cos(a) * .9 * k, y + math.sin(a) * .5 * k, z + R.uniform(.6, 1.1) * k)); g.rod((x + .06, y, z), p, .040 * k, "#54484a", "woodz", r2=.012, nu=6); [g.rod(Vector((x + .06, y, z)).lerp(p, .6), p + Vector((R.uniform(-.4, .4), R.uniform(-.2, .2), R.uniform(.0, .4))) * k, .013, "#a8b0b8", "woodz", r2=.003, nu=4) for _ in range(3)]
    g.make("trees", ink=.006); g = Big(); L = lambda x, y: float(f(np.array([[x]]), np.array([[y]]))[0, 0]); tufts(g, R, 260, (-20, 26), (-5.0, -1.15), L, ("#a8b4a4", "#c4ccc4", "#8a9c84")); tufts(g, R, 120, (-20, 26), (1.75, 2.2), lambda x, y: -.62, ("#a89a6c", "#8c8258", "#c0b48c"), (.5, 1.15)); g.make("reeds", ink=0)
    g = Big(); F = "#3f5a5c"; [g.rod((x, 1.30, 0), (x, 1.30, .96), .030, F, "metal") for x in np.arange(5, 11.1, 1.0)]; [g.rod((5, 1.30, z), (11, 1.30, z), r, F, "metal") for z, r in ((.96, .034), (.52, .018))]; n = 14
    for i in range(n): y0, y1 = 1.7 + 7.0 * i / n, 1.7 + 7.0 * (i + 1) / n; h = lambda y: 1.15 * math.sin(PI * (y - 1.7) / 7.0); g.box((1.5, .54, .10), (13.0, (y0 + y1) / 2, h((y0 + y1) / 2) + .0), vary("#7a6a5a", .1), "wood", .02, rot=RX(math.atan2(h(y1) - h(y0), y1 - y0))); [g.rod((13.0 + s * .72, y0, h(y0)), (13.0 + s * .72, y0, h(y0) + .95), .022, F, "metal", nu=8) for s in (1, -1)]; [g.rod((13.0 + s * .72, y0, h(y0) + .95), (13.0 + s * .72, y1, h(y1) + .95), .030, F, "metal", nu=8) for s in (1, -1)]
    g.make("bridge"); g = Big(); [(g.rod((x, -1.75, 0), (x, -1.75, 2.9), .045, "#39424e", "metal"), g.rod((x, -1.75, 2.86), (x, -1.75, 3.05), .15, "#39424e", "metal", r2=.06), g.ball(.10, (x, -1.75, 2.80), "#ffe0a4", "glow", a=5.)) for x in (-10.5, 8.5)]; g.make("posts"); [glow((x, -1.8, 2.8), .6, "#ffd39a", .35) for x in (-10.5, 8.5)]
    for i, (x, y, sp) in enumerate(((-3, 3.2, .16), (-1.9, 3.7, .16), (4.5, 3.0, .12), (7.2, 2.7, -.10), (12, 5, -.14))): q = Big(); t_duck(q); o = q.make("duckw", ink=.006); moving(o, lambda m, T, x=x, y=y, sp=sp, i=i: TR((x + sp * ((T * 1.0 + i * 3) % 40 - 20), y + .12 * math.sin(T * .4 + i), -.70 + .012 * math.sin(T * 2 + i))) @ RZ(0 if sp > 0 else PI))
    for i in range(3): o = haze(0, "#e4ecf4", .22, (-50, 50), (0, 1.5)); moving(o, lambda m, T, i=i: TR((3 + 1.5 * math.sin(T * .22 + i * 2), 2.8 + 1.7 * i, -.60)) @ Matrix.Diagonal((1, 1, 1 + .22 * math.sin(T * .4 + i * 2), 1)))      # one wide band each: its ends never come into the picture
    lamp("SPOT", (8.5, -1.75, 2.7), 300, "#ffd39a", (8.5, -.6, 0), .5, 120); haze(12.5, "#d8c8cc", .42, (-46, 50), (-1, 7)); SPOTS["canal"] = dict(rail=(8.0, .72, 90), stop=(2.0, 0, 0)); WIND["canal"] = (.12, 0)
def ss_(n, x): x = n.clip(x, 0, 1); return x * x * (3 - 2 * x)

# ------------------------------------------------------------------ 10 parcel depot
@place("depot")
def depot():
    """parcel depot in the evening. He stands at (0, .1, 0) and works at the belt in front of him (belt x .55 .. 1.15, top .74, runs from the back y 6 toward the camera y -1.4). Shelves behind, roller door, fork-lift with a turning warning light (-3.4, 2.6)"""
    g = Big(); g.box((22, 18, .06), (0, 1.5, -.03), "#4a4e5a", "wet", .006, n=1); [g.box((.10, 8, .004), (x, 1.5, .003), "#e0b13c", "track", .001, n=1) for x in (-.75, 2.3)]; g.make("floor", ink=0); g = Big(); g.box((22, .2, 7), (0, 7.4, 3.5), "#48546a", "concrete", .01, n=1); g.box((.2, 14, 7), (6.6, 1, 3.5), "#3f4a60", "concrete", .01, n=1); g.box((.2, 14, 7), (-7.4, 1, 3.5), "#3f4a60", "concrete", .01, n=1); [g.box((3.4, .06, .16), (-3.6, 7.26, .1 + .18 * i), vary("#8a94a4", .04), "metal", .01, n=1) for i in range(20)]; [g.box((.16, .22, 3.8), (-3.6 + s * 1.8, 7.2, 1.9), "#e0b13c", "metal", .02) for s in (1, -1)]; [g.rod((-7 + 3.4 * i, 7.0, 0), (-7 + 3.4 * i, 7.0, 7), .12, "#38425a", "metal") for i in range(5)]
    R = random.Random(8); C = ("#b98a56", "#a87a48", "#c79a66", "#9a6f42")
    for x0 in (2.6, 4.6):
        for z in (.12, 1.15, 2.18, 3.2):
            g.box((1.9, .95, .06), (x0, 5.2, z), "#c9573a", "metal", .01); x = x0 - .85
            while x < x0 + .7: w = R.uniform(.28, .5); h = R.uniform(.22, .62); g.on((w, .55, h), x + w / 2, 5.1, z + .03, R.choice(C), "paper", r=.01); g.on((.05, .555, h + .004), x + w / 2, 5.1, z + .03, "#dcc08c", "paper", r=.004); x += w + .05
        [g.box((.08, .08, 4.0), (x0 + s * .96, 5.2 + q * .44, 2.0), "#3a5a8a", "metal", .01) for s in (1, -1) for q in (1, -1)]
    g.box((.60, 7.6, .05), (.85, 2.3, .715), "#20222c", "rubber", .01); [g.box((.06, 7.6, .16), (.85 + s * .33, 2.3, .68), "#e0b13c", "metal", .02) for s in (1, -1)]; [g.on((.07, .07, .62), .85 + s * .30, y, 0, "#3a3f4e", "metal") for s in (1, -1) for y in (-1.3, .6, 2.5, 4.4, 5.9)]; [g.rod((.55, -1.4 + .30 * i, .66), (1.15, -1.4 + .30 * i, .66), .035, "#9aa4b2", "metal", nu=10) for i in range(26)]
    [g.on((w, d, h), x, y, 0, C[i % 4], "paper", r=.012) for i, (w, d, h, x, y) in enumerate(((.6, .5, .5, -1.9, 1.9), (.5, .5, .4, -2.4, 2.2), (.7, .5, .6, 2.2, -.2), (.45, .4, .35, 2.9, .3), (.5, .45, .4, 2.2, .45)))]; g.on((.46, .42, .34), -1.88, 1.92, .5, C[2], "paper", r=.012); F = (-3.4, 2.9); g.box((1.5, .95, .62), (F[0], F[1], .55), "#e08a2a", "metal", .08); g.box((.7, .80, .5), (F[0] - .45, F[1], 1.05), "#2a2e3a", "metal", .06); [g.box((.06, .06, 1.35), (F[0] + p * .55, F[1] + q * .40, 1.5), "#20222c", "metal", .01) for p in (1, -1) for q in (1, -1)]; g.box((1.25, .92, .06), (F[0], F[1], 2.18), "#20222c", "metal", .02); [g.rod((F[0] + p * .5, F[1] + q * .46, .24), (F[0] + p * .5, F[1] + q * .56, .24), .24, "#14151c", "rubber", nu=20) for p in (1, -1) for q in (1, -1)]; [g.box((.08, .10, 2.3), (F[0] + .86, F[1] + q * .30, 1.2), "#3a3f4e", "metal", .01) for q in (1, -1)]; [g.box((1.0, .12, .04), (F[0] + 1.35, F[1] + q * .25, .12), "#9aa4b2", "metal", .01) for q in (1, -1)]
    [(g.box((1.6, .18, .08), (x, y, 4.4), "#c9d2d8", "metal", .012), g.box((1.5, .12, .02), (x, y, 4.35), "#eaf4ff", "glow", .004, a=4.5)) for x, y in ((-2, 1), (2.2, 1), (-2, 4.4), (2.2, 4.4))]; g.make("hall", ink=.007)
    for i in range(6): q = Big(); q.on((.36, .30 + .05 * (i % 3), .20 + .05 * (i % 2)), 0, 0, 0, C[i % 4], "paper", r=.012); q.on((.05, .305 + .05 * (i % 3), .204 + .05 * (i % 2)), 0, 0, 0, "#dcc08c", "paper", r=.004); o = q.make("ride"); moving(o, lambda m, T, i=i: TR((.85 + .03 * (i % 3 - 1), 6.0 - (T * .42 + 1.24 * i) % 7.44, .742)) @ RZ(.12 * math.sin(i * 3)))
    q = Big(); q.rod((0, 0, 0), (0, 0, .12), .07, "#ff9a2a", "glow", nu=16, a_=3.); o = q.make("beacon", ink=0); o.matrix_world = TR((F[0], F[1], 2.21)); b = lamp("SPOT", (F[0], F[1] - .1, 2.4), 420, "#ff9a2a", (0, 0, 1), .3, 60); moving(b, lambda m, T: TR((F[0], F[1], 2.42)) @ RZ(T * 3.2) @ RX(1.35)); glow((F[0], F[1] - .5, 2.30), .5, "#ff9a2a", .4)
    [lamp("AREA", (x, 1.0, 4.3), 170, "#dfeaff", (x, .8, 0), 1.4) for x in (-2, 2.2)]; lamp("SPOT", (.2, -.6, 4.3), 260, "#ffd9a6", (.3, .1, .6), .5, 60); [shaft((x, 1.2, 4.3), (x, 1.2, .05), 1.3, 3.0, "#cfe0ff", .08) for x in (-2, 2.2)]; SPOTS["depot"] = dict(work=(0, .1, 0)); WIND["depot"] = (.04, 0)

# ------------------------------------------------------------------ 11 tunnel under the railway
@place("tunnel")
def tunnel():
    """a tiled tunnel under the railway, along x from 0 to 18, inside y -2.2 .. 2.2, 3 m high. He runs to the right. In front of it (x < 0) the wet street, behind it (x > 18) the road and the whole hill. Every 13 seconds a lit train crosses above. Put rain (fx rain, at=(-3, 0, 0) or (21, 0, 0)) only outside"""
    g = Big(); g.box((60, 4.4, .06), (9, 0, -.03), "#343844", "wet", .004, n=1); g.box((26, 30, .05), (-13, 0, -.04), "#2c303d", "wet", .004, n=1); g.box((60, 40, .05), (48, 0, -.05), "#33405a", "grass", .004, n=1); [g.box((1.1, .10, .006), (-14 + 2.7 * i, -.9, .003), "#a9a48f", "wet", .001, n=1) for i in range(22)]; [g.box((18, .34, .06), (9, s * 2.0, .02), "#5c6070", "wet", .02, n=1) for s in (1, -1)]; g.make("road", ink=0)
    g = Big()
    for i in range(36):
        for j in range(10): c = "#3f8a8c" if j in (3, 4) else "#c4c8c0"; [g.box((.485, .05, .245), (.25 + .5 * i, s * 2.24, .13 + .26 * j), vary(c, .09), "tile", .008, n=1) for s in (1, -1)]
    [g.box((18, .9, .10), (9, s * 1.92, 2.86), "#4a5060", "concrete", .02, rot=RX(s * -.72), n=1) for s in (1, -1)]; g.box((18, 3.4, .12), (9, 0, 3.16), "#4a5060", "concrete", .02, n=1); [g.box((.24, 4.3, .20), (1.5 + 3 * i, 0, 3.02), "#3c4252", "metal", .02) for i in range(6)]; g.make("tiles", ink=.003)
    g = Big(); [bricks(g, s * 2.35 if s > 0 else -13, 13 if s > 0 else -2.35, 0, 5.4, -.02, "#6d5048", "x", .55, .26) for s in (1, -1)]; bricks(g, -2.4, 2.4, 3.25, 5.4, -.02, "#6d5048", "x", .55, .26); [g.box((18, 11, 5.3), (9.05, s * 7.95, 2.65), "#4a3c40", "stone", .01, n=1) for s in (1, -1)]; g.box((18, 27, .5), (9.05, 0, 5.4), "#3a3f4e", "concrete", .02, n=1)
    for x in (-.10, 18.12): [g.box((.36, .44, .32), (x, math.cos(a) * 2.35, 1.0 + max(0, math.sin(a)) * 2.20), "#8a8078", "stone", .03, rot=RX(a)) for a in np.linspace(0, PI, 15)]; [g.box((.36, .44, .50), (x, s * 2.35, .25 + .5 * j), "#8a8078", "stone", .03) for s in (1, -1) for j in range(2)]
    [g.rod((18.3 - 18.6 * k, -12 + 2 * i, 5.6), (18.3 - 18.6 * k, -12 + 2 * i, 6.5), .03, "#20242e", "metal", nu=6) for k in (0, 1) for i in range(13)]; g.make("bridge", ink=.006)
    g = Big(); [lookbox(g, x, 5.0, 0, 4.9, h, c, .5, 140 + i) for i, (x, h, c) in enumerate(((-4, 5.6, "#5d4149"), (-9, 6.6, "#4c4a5c"), (-14, 5.2, "#6d4538")))]; g.make("houses", ink=.005); across(lambda g: [lookbox(g, x, 5.0, 0, 4.9, h, c, .5, 150 + i) for i, (x, h, c) in enumerate(((4, 6.4, "#54505e"), (9, 5.4, "#5d4149"), (14, 6.8, "#4c4a5c")))], 0, "houses2", .005)
    q = Big(); q.box((2.6, 17, 2.3), (0, 0, 1.2), "#3c4c74", "metal", .06); [q.box((2.64, .9, .8), (0, -7.4 + 1.35 * i, 1.55), "#ffd890", "glow", .02, n=1, a=2.6) for i in range(12)]; o = q.make("train", ink=0); moving(o, lambda m, T: TR((9, 95 - 24 * (T % 13), 5.7)))
    for i in range(6): x = 1.5 + 3 * i; g = Big(); g.box((1.0, .10, .10), (x, 1.92, 2.52), "#2a2e3a", "metal", .02); g.box((.92, .05, .07), (x, 1.85, 2.49), "#ffdca0", "glow", .01, a=6.); g.make("tube"); lamp("AREA", (x, 1.65, 2.45), 62, "#ffcf90", (x, -.3, .2), .8, flicker=.7 if i == 2 else .06); glow((x, 1.78, 2.49), .50, "#ffcf90", .26)
    g = Big(); hillfar(g, 96., 0., 52.); g.make("hillfar", ink=0); [(lambda y: (lamp("SPOT", (-6, y, 4.0), 700, "#ffc987", (-6, 0, 0), .5, 110), glow((-6, y, 4.0), .8, "#ffd39a", .4)))(y) for y in (3.6,)]; lamp("AREA", (22, 0, 4), 260, "#8fa8ff", (17, 0, .5), 3.0); SPOTS["tunnel"] = dict(middle=(9, 0, 0)); WIND["tunnel"] = (.25, 0)

# ------------------------------------------------------------------ effect goldfall: flakes of the broken number sink slowly. dict(k="goldfall", n=90, at=(x, y, 0), box=(half width, half depth, height))
def f_goldfall(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    c, b = e.get("at", (0, 0, 0)), e.get("box", (2, 1, 3)); R = random.Random(e.get("seed", 5))
    for q in range(e.get("n", 90)):
        u, v, w, k, a = (R.random() for _ in range(5)); z = b[2] - (w * b[2] + tr * (.22 + .20 * k)) % b[2]; p = Vector((c[0] + (2 * u - 1) * b[0] + .12 * math.sin(tr * (.8 + k) + q), c[1] + (2 * v - 1) * b[1], c[2] + z)); m = Matrix.Rotation(tr * (1 + 2 * k) + q, 3, Vector((u - .5, v - .5, .4))); r = .014 + .026 * a * a
        s.put("glow", [tuple(p + m @ Vector(h) * r) for h in ((1, 0, 0), (.1, .8, .1), (-.9, .1, 0), (0, -.7, .1))], [(0, 1, 2, 3)], ("#ffc84a", "#ffb02e", "#ffdc7a")[q % 3])
setattr(BW.Fx, "f_goldfall", f_goldfall)

# ------------------------------------------------------------------ marks of this film: white braid of the runner, his running belt
_marks = SP.Stick.marks
def _ring(R1, r, z, sx=1., sq=1.4, n=40, k=8): return [((R1 + r * math.cos(2 * PI * j / k)) * math.cos(2 * PI * i / n) * sx, (R1 + r * math.cos(2 * PI * j / k)) * math.sin(2 * PI * i / n), z + r * sq * math.sin(2 * PI * j / k)) for i in range(n) for j in range(k)], [(i * k + j, ((i + 1) % n) * k + j, ((i + 1) % n) * k + (j + 1) % k, i * k + (j + 1) % k) for i in range(n) for j in range(k)]
def marks(s):
    _marks(s); R = s.HR; mk = s.K["mark"]; mk = (mk,) if isinstance(mk, str) else mk
    if s.nm == "Y" or "runbelt" in mk:
        m = SP.skin(s.nm + "_rbelt", "#2c2a3c", rough=.8); z = SP.HIPZ + .085; s.bit("rbelt", [("geo", *_ring(.120, .015, z, .74, 2.2))], m, bone="pelvis"); s.bit("rpocket", [("ball", .052, (.088, .050, z), (.55, 1.25, 1.15))], m, bone="pelvis")
    if "braid" in mk:
        m = SP.skin(s.nm + "_hair", "#f4f2ea", rough=.8); s.bit("hair", [("ball", R * 1.07, (-R * .05, 0, R * .05), (1., 1.02, 1.03))], m); s.cut("hair", lambda v: v.x > R * .36 or (v.x > -R * .1 and v.z < -R * .05) or v.z < -R * .80); s.bit("tie", [("ball", .036, (-R * 1.06, 0, -R * .10), (1, 1.15, 1.05))], SP.skin(s.nm + "_tie", "#2ec4b0"))
        i = len(s.tails); s.tails.append(("hair", (-R * 1.08, 0, -R * .16), .66, .092)); me = bpy.data.meshes.new(f"tail{i}"); n = 9; me.from_pydata([(0, 0, 0)] * (n * 2), [], [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(n - 1)]); me.materials.append(m); me.polygons.foreach_set("use_smooth", [True] * (n - 1)); o = bpy.data.objects.new(f"st_{s.nm}_tail{i}", me); bpy.context.scene.collection.objects.link(o); q = o.modifiers.new("t", "SOLIDIFY"); q.thickness = .070; q.offset = 0; q = o.modifiers.new("b", "BEVEL"); q.width = .026; q.segments = 3; s.ob[f"tail{i}"] = o; s.objs.append(o)
SP.Stick.marks = marks

# ------------------------------------------------------------------ what this film puts on every picture
_init = BW.init
def fitfoot(c):
    """the bare foot shrinks a little so that it stays inside the shoe (as for him in the Short)"""
    z0 = SP.rest()["footL"][0].z - SP.ANK
    for sd in "LR": f = SP.rest()["foot" + sd][0]; Q = c.hp; d = Q - np.array((.02, f.y, z0)); near = (np.abs(d[:, 1]) < .14) & (d[:, 2] < .16); k = np.clip((.16 - d[:, 2]) / .05, 0, 1) * near; Q[:, :2] -= d[:, :2] * (.20 * k)[:, None]; Q[:, 2] -= np.maximum(0, d[:, 2]) * .12 * k; c.hn = c.hn * (1 - .35 * k)[:, None]
    c.body.data.vertices.foreach_set("co", c.hp.astype(np.float32).ravel()); c.body.data.update()
def init(CAST):
    _init(CAST); G_["sk"] = {}; G_["nums"] = {}; G_["nm"] = []; G_["nl"] = []
    for i in range(3): G_["nm"].append(shining(f"num{i}", GOLD, DEEP)); G_["nl"].append(light_("POINT", GOLD, .35))
    G_["nink"] = shining("numink", "#120c14", "#120c14")
    if "R" in CAST: fitfoot(CAST["R"])
    G_["psun"] = shining("psun", "#ffb45e", "#ffb45e"); P = [(-.0120, y, z) for y, z in ((-.052, -.020), (.052, -.020), (.052, -.044), (-.052, -.044))] + [(-.0122, math.cos(a) * .020, -.020 + math.sin(a) * .020) for a in np.linspace(0, PI, 13)]; me = bpy.data.meshes.new("psun"); me.from_pydata(P, [], [(0, 1, 2, 3), tuple(range(4, 17))]); G_["sunglass"] = own(me, G_["psun"])
    G_["busleaf"] = [bigown(lambda g: (g.box((.62, .05, 2.25), (0, 0, 1.62), "#2f6480", "metal", .02), g.box((.44, .056, 1.20), (0, 0, 2.02), "#9fc0d8", "glow", .01, a=.35))) for _ in (0, 1)]; G_["buslight"] = light_("POINT", "#ffe2b0", .5); G_["buslight2"] = light_("POINT", "#ffe2b0", .5); q = bpy.data.meshes.new("kidm"); q.from_pydata([tuple(p) for p in BALL[0]], [], [tuple(f) for f in BALL[1]]); G_["kidm"] = own(q, G_["nink"])
    t = bpy.context.scene.compositing_node_group; G_["sat"] = next((n for n in t.nodes if n.bl_idname == "CompositorNodeHueSat"), None) if t else None; bpy.context.view_layer.update()
BW.init = init
def footobj(n, kind, i):
    if n == "Y" and kind in ("new", "worn"): return G_["shoes"]["Y"][int(kind == "worn")][i]
    if (n, kind, i) not in G_["sk"]: G_["sk"][(n, kind, i)] = bigown(lambda g: shoe4(g, 1 - 2 * i, kind))
    return G_["sk"][(n, kind, i)]
def numobj(j, t):
    if (j, t) not in G_["nums"]:
        me, bk = letters(t, 1., .085), letters(t, 1., .05, .026); X = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", X); X = X.reshape(-1, 3); a, b = X.min(0), X.max(0); k = 1 / (b[2] - a[2]); M = Matrix.Scale(k, 4) @ TR((-(a[0] + b[0]) / 2, 0, -a[2])); me.transform(M); bk.transform(TR((.012, .11, -.004)) @ M); w = (b[0] - a[0]) * k; y = a[1] * k - .004; R = random.Random(len(t) + 3); P, F = [], []
        for c in range(4 if len(t) > 1 else 2):
            x = w * (-.42 + .27 * c); z = 1. if c % 2 == 0 else .72; pts = []
            while z > .06: pts.append((x, y, z)); x += R.uniform(-.055, .06); z -= R.uniform(.05, .12)
            v, f = tube(pts, [.012 * (1 - .7 * q / len(pts)) for q in range(len(pts))], 5); k0 = len(P); P += v; F += [tuple(k0 + i for i in q) for q in f]
        cr = bpy.data.meshes.new("crack"); cr.from_pydata(P, [], F); G_["nums"][(j, t)] = (own(me, G_["nm"][j]), own(bk, G_["nink"]), own(cr, G_["nink"]), w)
    return G_["nums"][(j, t)]
def screen(t):
    if t not in G_["screen"]:
        RT = Matrix(((0, 0, -1, 0), (-1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))) @ RX(-PI / 2); wh, rd, gr, pg = G_["pmats"]
        def pt(s, size, z, m): q = letters(s, size, .001); q.transform(TR((-.0115, 0, .06 + z)) @ RT); return own(q, m)
        G_["screen"][t] = [] if t == "dark" else [pt("DAY 1", .040, .010, wh)] if t == "DAY 1" else [pt(t, .062, .012, wh), pt("DAY STREAK", .0165, -.040, gr)]
    return G_["screen"][t]
_move = BW.move
def move(s, tr, T, CAST, kv):
    phone = next((q for q in s["hold"] if q.startswith("sphone")), None); s1 = dict(s, hold={k: v for k, v in s["hold"].items() if k != phone}) if phone else s; _move(s1, tr, T, CAST, kv); F = s.get; show = lambda o, m: ([setattr(q, "hide_render", False) for q in (o, *o.children)], setattr(o, "matrix_world", m)); ex = 2 ** bpy.context.scene.view_settings.exposure
    # shoes per foot, belt
    for n in s["act"]:
        c = CAST[n]; k = (F("feet") or {}).get(n, ("worn", "worn") if n == "R" else ("new", "new") if n == "P" else (("boot",) * 2 if s["set"] in ("depot", "busstop") else ("sock",) * 2) if n == "Y" else None);k = [v for a, v in k if a <= tr or a == k[0][0]][-1] if isinstance(k, list) else k
        for i in (0, 1):
            if k and k[i]: show(footobj(n, k[i], i), shoemat(c, i) @ Matrix.Scale(c.k, 4) if abs(c.k - 1) > .01 and False else shoemat(c, i))
        if "rbelt" in c.ob:
            b = (F("belt") or {}).get(n, s["set"] in ("road", "hill", "canal", "tunnel", "summit"))
            for q in ("rbelt", "rpocket"): [setattr(c.ob[x], "hide_render", not b) for x in (q, q + "_ink") if x in c.ob]
    # golden numbers
    N = F("num") or (); N = [N] if isinstance(N, dict) else N
    for j, d in enumerate(N):
        if tr < d.get("t0", -9) or tr > d.get("out", 1e9): continue
        t, ta = d["t"], None
        if not isinstance(t, str): ta, t = [q for q in t if q[0] <= tr or q == t[0]][-1]
        o, bk, cr, w = numobj(j, t); at = d["at"] if not isinstance(d["at"], list) else kv(d["at"], tr); z = kv(d.get("size", .4), tr); v = tr - ta if ta else 9.; z *= 1 + .22 * math.exp(-v * 11) * math.cos(v * 24) * (v > 0 and v < 2); M = TR(at) @ RZ(math.radians(d.get("turn", 0))) @ Matrix.Scale(z, 4); g, r = kv(d.get("grey"), tr, 0.), kv(d.get("red"), tr, 0.); L_ = kv(d.get("lum", 1.2), tr) * (1 + .05 * math.sin(T * 2.1 + j)); m = G_["nm"][j]; E = next(q for q in m.node_tree.nodes if q.type == "VALTORGB").color_ramp.elements
        for e, a, b, c_ in zip(E, (DEEP, GOLD), ("#3a3c44", "#8d9099"), (DARKRED, RED)): e.color = (*(mix(mix(x, y, g), q, r) for x, y, q in zip(lin(a)[:3], lin(b)[:3], lin(c_)[:3])), 1)
        show(o, M); show(bk, M); lum(m, L_ * (1 - .72 * g)); lum(G_["nink"], 1.); k = kv(d.get("crack"), tr, 0.)
        if k > .02: show(cr, M @ TR((0, 0, 1 - k)) @ Matrix.Diagonal((1, 1, k, 1)))
        q = G_["nl"][j]; q.hide_render = False; q.location = M @ Vector((0, -.55, .55)); q.data.color = tuple(mix(a, b, r) for a, b in zip(lin(GOLD)[:3], lin(RED)[:3])); q.data.energy = 46 * z ** 1.35 * L_ * d.get("light", 1.) * (1 - g)
    # the phone
    if phone:
        what = [v for a, v in F("phone", [(0, "100")]) if a <= tr or a == 0][-1]; M = THINGS[phone].matrix_world; [show(o, M) for o in screen(what)]; [lum(m, 1.25) for m in G_["pmats"]]
        if what != "dark": o = G_["ptlight"]; o.hide_render = False; o.location = M @ Vector((-.16, 0, .08)); o.data.color = lin({"0": "#ff6a5a", "call": "#8fe0a8"}.get(what, "#a8c4ff" if F("blueface") else "#ffd27a"))[:3]; o.data.energy = 3.2 * (2. if F("blueface") else 1.)
        k = kv(F("glass"), tr, 0.)
        if k > .02: show(G_["sunglass"], M); lum(G_["psun"], 1.5 * k)
    if G_["sat"]: G_["sat"].inputs["Saturation"].default_value = GRADE[3] * (1 - kv(F("drain"), tr, 0.))
    want = F("show") or ()
    if s["set"] in ("room", "den", "stairs", "summit"):
        k = kv(F("sun"), tr, 1.); op = kv(F("leaf"), tr, 0.)
        for o in SETS[s["set"]]:
            n = o.get("name", "")
            if n in ("winframe", "doorglass", "ceiling", "clothes", "hillwin"): o.hide_render = n not in want
            elif n == "sun": o.hide_render = k < .01; o.matrix_world = TR((0, 0, -30 * (1 - k)))
            elif n == "leaf" and not o.get("line"): o.matrix_world = TR((2.9, .28, .01)) @ RZ(1.85 * op)
    if "bus" in s["go"]:
        M = THINGS["bus"].matrix_world; k = kv(F("busdoor"), tr, 0.)
        for i, o in enumerate(G_["busleaf"]): show(o, M @ TR((2.53 + .64 * i + (.60 * k if i else -.60 * k), -1.215 - .05 * k, 0)))
        for q, x in (("buslight", -2.3), ("buslight2", 2.0)): o = G_[q]; o.hide_render = False; o.location = M @ Vector((x, -.2, 2.4)); o.data.energy = 85
        k = kv(F("kid"), tr, 0.); lum(G_["nink"], 1.); show(G_["kidm"], M @ TR((-3.698, .30, 1.565)) @ Matrix.Diagonal((.012, .022 + .026 * k, .006 + .046 * k, 1)))
