"""Part a: the scenes think, come. Written by a program from src/films/zzstyleblockyflow/local/*.json (local AI on this PC)."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    dict(at=4, key="think", set="home", look="room_day", cam=hold((1.157, -2.267, 1.17), (0.358, 2.27, 1.02), 42, "a test of this camera move"),
         act=dict(B=[(0, "think", 0, 2.1, -40), (0.2, "idle", 0, 2.1, -40, 0.4), (0.95, "idle", 0.715, 2.22, 39.049, 1.151), (2.441, "idle", 0.715, 2.22, -90, 0.3), (2.781, "situp", 0.715, 2.68, -90, 0.4)]),
         face=dict(B=[(0, "confused"), (0.2, "worried"), (0.95, "sad")]),
         gest=dict(B=[(0.5, "shrug")]),
         hold={"ball": [(0, (1.3, -0.3, 0.17))]},
         focus="B", fstop=4),
    dict(at=0, key="come", set="home_eve", look="room_evening", cam=push((1.711, -7, 1.25), (-0.032, 1.114, 1.1), 41.562, "a test of this camera move", to=((1.168, -3.836, 1.17), (-0.107, 2.164, 1.02), 42)),
         act=dict(B=[(0, "situp", -0.715, 2.68, -90), (1.9, "situp", -0.715, 2.68, -90, 0.3), (2.3, "idle", -0.715, 2.22, -90, 0.33), (2.66, "carry", -0.5, 2.1, -40, 0.6), (3.6, "arms", -0.5, 2.1, -40, 0.35)],
                  P=[(0, "carry", 0.65, 0, 180), (0.3, "carry", 0.5, 2.1, 94.086, 1.4), (2.04, "give", 0.5, 2.1, -90, 0.35)]),
         face=dict(B=[(0, "bored"), (1.9, "shocked"), (2.3, "happy")], P=[(0, "happy"), (0.3, "grin")]),
         eyes=dict(B=[(0.4, "P")], P=[(0, "B")]),
         hold={"gift": [(0, ("P", "both")), (2.6, ("B", "both"), .16)]},
         focus="P", fstop=6.3),
]
