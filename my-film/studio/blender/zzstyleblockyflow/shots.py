"""Shot list of "Test of the forms" (20.11 s), Roblox Style. Plan: src/films/zzstyleblockyflow/PLAN.md. First version written by a program from src/films/zzstyleblockyflow/local/*.json (local AI on this PC)."""
import math
from cinema import *
from storykit import P, PO, sym
BODY = "classic"; SIZE = dict(B=1, P=0.78); LENGTH = 20.11
HEAD, TAIL = 0.1, 10.49; GAP = dict(p2=2.015, p3=0.42)
VOICE = dict(B="Bo", P="Pip")   # person = "who" in script.json: these lips move
def hill(h):
    """y exactly 0 is the line people walk on: there the body rises smoothly, each foot (never exactly on that line) finds its own step"""
    return lambda x, y=0.: sum(h(x + .045 * i, 0.) for i in range(-6, 7)) / 13 if abs(y) < 1e-6 else h(x, y)
GROUND = {
    "park": hill(lambda x, y=0.: max([0.] + [c + (a + b * x) * (1. if ya is None else (y - ya) / (yb - ya)) for x0, x1, y0, y1, c, a, b, ya, yb in ((-1, -0.45, -0.65, 1.25, 0.2, 0, 0, None, None), (-0.45, 0.1, -0.65, 1.25, 0.4, 0, 0, None, None), (0.1, 0.65, -0.65, 1.25, 0.6, 0, 0, None, None), (0.65, 3.05, -0.65, 1.25, 0.8, 0, 0, None, None), (5, 6.6, -0.45, 1.05, 0.7, 0, 0, None, None),) if x0 <= x <= x1 and y0 <= y <= y1])),
    "yard": hill(lambda x, y=0.: max([0.] + [c + (a + b * x) * (1. if ya is None else (y - ya) / (yb - ya)) for x0, x1, y0, y1, c, a, b, ya, yb in ((-1, -0.45, -0.65, 1.25, 0.2, 0, 0, None, None), (-0.45, 0.1, -0.65, 1.25, 0.4, 0, 0, None, None), (0.1, 0.65, -0.65, 1.25, 0.6, 0, 0, None, None), (0.65, 3.05, -0.65, 1.25, 0.8, 0, 0, None, None), (5, 6.6, -0.45, 1.05, 0.7, 0, 0, None, None),) if x0 <= x <= x1 and y0 <= y <= y1])),
}
SHOTS = [
    dict(at=0, key="come", set="home_eve", look="room_evening", cam=push((1.711, -7, 1.25), (-0.032, 1.114, 1.1), 41.562, "a test of this camera move", to=((1.168, -3.836, 1.17), (-0.107, 2.164, 1.02), 42)),
         act=dict(B=[(0, "situp", -0.715, 2.68, -90), (1.9, "situp", -0.715, 2.68, -90, 0.3), (2.3, "idle", -0.715, 2.22, -90, 0.33), (2.66, "carry", -0.5, 2.1, -40, 0.6), (3.6, "arms", -0.5, 2.1, -40, 0.35)],
                  P=[(0, "carry", 0.65, 0, 180), (0.3, "carry", 0.5, 2.1, 94.086, 1.4), (2.04, "give", 0.5, 2.1, -90, 0.35)]),
         face=dict(B=[(0, "bored"), (1.9, "shocked"), (2.3, "happy")], P=[(0, "happy"), (0.3, "grin")]),
         eyes=dict(B=[(0.4, "P")], P=[(0, "B")]),
         hold={"gift": [(0, ("P", "both")), (2.6, ("B", "both"), .16)]},
         focus="P", fstop=6.3),
    dict(at=4, key="think", set="home", look="room_day", cam=hold((1.157, -2.267, 1.17), (0.358, 2.27, 1.02), 42, "a test of this camera move"),
         act=dict(B=[(0, "think", 0, 2.1, -40), (0.2, "idle", 0, 2.1, -40, 0.4), (0.95, "idle", 0.715, 2.22, 39.049, 1.151), (2.441, "idle", 0.715, 2.22, -90, 0.3), (2.781, "situp", 0.715, 2.68, -90, 0.4)]),
         face=dict(B=[(0, "confused"), (0.2, "worried"), (0.95, "sad")]),
         gest=dict(B=[(0.5, "shrug")]),
         hold={"ball": [(0, (1.3, -0.3, 0.17))]},
         focus="B", fstop=4),
    dict(at=7.61, key="steps", set="park", look="gold", cam=travel([(0, (-2.689, -7.242, 1.45), (-1.412, 0, 1.3), 42), (1, (0.226, -7.438, 1.45), (-1.355, 0, 1.3), 42)], "a test of this camera move"),
         act=dict(P=[(0, "idle", -1.55, 0, 0), (1.4, "idle", -0.18, 0, 0, 1.2), (2.94, "celebrate", -0.18, 0, 180, 0.35)],
                  B=[(0, "tired", -2.53, 0, 0), (2.6, "idle", -1.55, 0, 0, 1.2), (4.14, "point", -1.55, 0, 0, 0.35)]),
         face=dict(P=[(0, "grin"), (1.4, "laugh")], B=[(0, "worried"), (2.6, "hopeful")]),
         eyes=dict(P=[(0, "B")]),
         gest=dict(P=[(0.05, "wave")]),
         fx=[dict(k="confetti", t=3.4, at=(2.25, 0, 2.3))],
         focus="P", fstop=6.3),
    dict(at=12.61, key="leap", set="yard", look="gold", cam=hold((6.071, -5.137, 1.296), (5.162, 0.02, 1.146), 42, "a test of this camera move"),
         act=dict(P=[(0, "idle", 4.5, 0, 0), (0.8, "leap", 5.8, 0, 0, 0.6), (1.4, "landsq", 5.8, 0, 0, 0.28), (1.76, "idle", 5.8, 0, 0, 0.3), (1.9, "armsup", 5.8, 0, -90, 0.4)]),
         face=dict(P=[(0, "determined"), (0.8, "scared"), (1.9, "proud")]),
         jump=dict(P=[(0.8, 0.6, 0.46)]),
         hold={"ball": [(0, ("P", "R")), (1.6, (7.1, -0.3, 0.17), 0.7, 0.6)]},
         puff=[(1.4, 5.8, 0, 0.72, 0.5)],
         focus="P", fstop=4, hit=[1.4], hitk=.6),
    dict(at=16.11, key="hug", set="park", look="dusk", cam=pull((-1.471, -6.118, 1.25), (-2.55, 0, 1.1), 42, "a test of this camera move", to=((-2.056, -6.033, 1.25), (-3.12, 0, 1.1), 42)),
         act=dict(B=[(0, "arms", -3.4, 0, 0), (2.4, "idle", -3.4, 0, 0, 0.4)],
                  P=[(0, "idle", -1.7, 0, 180), (0.5, "idle", -2.78, 0, 180, 0.602), (1.442, "hug", -2.78, 0, 180, 0.35)]),
         face=dict(B=[(0, "happy"), (2.4, "laugh")], P=[(0, "hopeful"), (0.5, "relieved")]),
         gest=dict(B=[(2.7, "laugh")]),
         focus="B", fstop=6.3),
]
