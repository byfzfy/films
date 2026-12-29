from storykit import P, PO, sym
from cinema import *
"""Shot list of "The Wall That Bounces Back" (22.028 s). Plan: src/films/auto12284/PLAN.md. First version written by a program from local.json (local AI on this PC)."""
import math
from cinema import hold, push, pull, travel, track, orbit, crane, portrait, cuts
from storykit import PO
from stick_beats import *
import stick_acts as A
P, Q, sym, two = A.P, A.Q, A.sym, A.two
import stick_acts as SA_, stick_motion as SM_
FEEL = dict(fear=(1.3, 1.35), surprise=(0.9, 1.35), sorrow=(1, 0.75), anger=(-0.9, 1.05), effort=(-0.7, 0.7), determined=(-0.45, 1), relief=(0.5, 0.85), joy=(0.45, 1.2), tired=(0.5, 0.5))   # brows and eyes: every movement also exists with every feeling, for example "slipping_fear"
for f_, (b_, w_) in FEEL.items():
    for n_ in [k for k in (*SA_.POSES, *SA_.CLIPS) if "_" not in k]:
        if n_ in SA_.CLIPS: c_ = SA_.CLIPS[n_]; SA_.CLIPS[f"{n_}_{f_}"] = (c_[0], c_[1], [(k[0], dict(k[1], brow=b_, wide=w_), *k[2:]) for k in c_[2]], *c_[3:])
        else: SA_.POSES[f"{n_}_{f_}"] = dict(SA_.POSES[n_], brow=b_, wide=w_)
        [s_.add(f"{n_}_{f_}") for s_ in (SA_.AIRY, SA_.LOW, SA_.FREE, SA_.FAST, SM_.HEAVY, SM_.BUSY) if n_ in s_]
FINISH = "round"
CAST = dict(R=dict(trait="You", name="RED", col="#ff4a4a", markc="#9e2e2e", face=True), B=dict(trait="Fear", name="BLUE", col="#4f9dff", markc="#31619e", face=True))
VOICE, EVENTS, SIZE = {}, [], {}
LENGTH = 22.028
HEAD = 0.1; GAP = dict(s2=4.188, s3=1.355, s4=0.952, s5=1.063)
HUD = []
GROUND = {   # height under the feet
    "ownempty": lambda x, y=0.: max([0.] + [c + (a + b * x) * (1. if ya is None else (y - ya) / (yb - ya)) for x0, x1, y0, y1, c, a, b, ya, yb in ((-0.1, 3.825, 0.3, 0.87, 0, -0.1, 0.8, 0.3, 0.85), (3, 4.2, 0.86, 1.45, 2.78, 2.04, 0, 0.86, 1.4), (-0.5, 5.3, 1.4, 3.3, 4.82, 0, 0, None, None),) if x0 <= x <= x1 and y0 <= y <= y1]),
}
def poses(): pass
SHOTS = [
    dict(at=0, key="s1", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "the face shows what this does to them", size="medium", side=23.5, low=0.02, by=0.1, floor=0)),
                   (1.72, push((-0.295, -5.36, 3.56), (-0.295, 2, 3.21), 35, "Start medium to center both figures clearly, push in on impact to fill the frame and prevent edge cropping, hold to let the bounce register, end close on Red's", to=((-0.295, -5.36, 3.56), (-0.295, 2, 3.21), 35))),
                   (4.22, portrait("R", "the face shows what this does to them", size="close", side=23.5, low=0.02, by=0.1, floor=0))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "pushhard_tired", -1.22, 2, 0), (0, "hit_tired", -1.22, 2, 0, 0.25), (0.55, "crouched_tired", -1.22, 2, 0, 0.35), (1.02, "pushhard_tired", -1.22, 2, 0, 0.4), (1.5, "hit_tired", -1.22, 2, 0, 0.3), (1.72, "fall_tired", -1.64, 2, 0, 0.3), (2.02, "knees_tired", -1.64, 2, 0, 0.5), (2.52, "crouched_tired", -1.64, 2, 0, 0.5)],
                  B=[(-0.5, "scared_tired", 1.05, 2, 180), (1.5, "cower_tired", 1.05, 2, 180, 0.3), (2.12, "calm_tired", 1.05, 2, 180, 0.5), (3.32, "lookdown_tired", 1.05, 2, 180, 0.5), (4.42, "breathe_tired", 1.05, 2, 180, 0.5)]),
         hold={"bag": [(0, ("R", "back")), (1.02, ("R", "back")), (2.52, ("R", "back"))]}, size={"bag": 0.3},
         eyes=dict(R=[(0, (1.465, 0.661, 1.5)), (1.72, (4.36, 2, 1.5)), (4.02, (1.045, 0.661, 1.5))]),
         hit=[0, 1.5], hitk=1.253, stop=[(0, 0.1), (1.5, 0.1)], slow=[(0.1, 0.5, 1.24), (1.6, 2.0, 1.24)],
         fx=[dict(k="dust", t=1.5, at=(-1.22, 2, 0.1)), dict(k="dust", t=2.02, at=(-1.22, 2, 0.1)), dict(k="sparks", t=1.5, at=(-1.22, 2, 0.2))]),
    dict(at=6.008, key="s2", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=23.5, low=0.12, by=0, floor=0)),
                   (1.5, portrait("R", "the face shows what this does to them", size="medium", side=-18.5, low=0.42, by=0.1, floor=0))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "crouched_fear", -1.22, 2, 0), (0.8, "pushhard_fear", -1.22, 2, 0, 0.6), (1.383, "recoil_fear", -2.12, 2, 0, 0.917), (2.2, "ko_fear", -1.64, 2, 0, 1), (3.2, "lieback_fear", -0.8, 0, 0, 0.8)],
                  B=[(-0.5, "shaky_fear", 0.05, 2, 180), (1.2, "crouch_fear", 0.05, 2, 180, 0.3), (1.5, "headhold_fear", 0.05, 2, 180, 2.6)]),
         hold={"bag": [(0, ("R", "back"))]}, size={"bag": 0.5},
         eyes=dict(R=[(0, (1.465, 0.661, 2.4)), (1.3, (-0.54, -0.791, 1.3))], B=[(0, "R")]),
         hit=[1.5], hitk=1.8,
         fx=[dict(k="dust", t=1.5, at=(-0.25, 0.15, 0.25))]),
    dict(at=10.013, key="s3", set="ownempty", look="citynight", cam=portrait("R", "we see the whole movement of the body", size="full", side=47, low=0.12, by=0, floor=0),
         act=dict(R=[(-0.5, "getup_fear", -0.8, 0, 0), (0.4, "stand_determined", -0.25, 0.15, 0, 0.1), (0.5, "pulling_tired", -0.25, 0.15, 0, 1.5)],
                  B=[(-0.5, "hunch_fear", 0.05, 2, 180), (0.1, "backoff_fear", 0.05, 2, 180, 0.4), (0.85, "shaky_fear", 0.05, 2, 180, 0.5)]),
         eyes=dict(R=[(0, (2.746, -0.007, 2.4))], B=[(0, "R")])),
    dict(at=12.015, key="s4", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "the face shows what this does to them", size="close", side=47, low=0.02, by=0.1, floor=0)),
                   (0.85, portrait("R", "the decision is read in the eyes", size="close", side=5, low=0.02, by=0.25, floor=0))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "stand_tired", -0.2, 0.15, 0), (0.15, "lookdown_relief", -0.23, 0.15, 0, 0.01), (0.38, "stand_relief", -0.25, 0.15, 0, 0.01), (0.99, "calm_relief", -0.25, 0.15, 0, 0.5)],
                  B=[(-0.5, "fidget_relief", 0.07, 2, 180), (0.2, "cower_relief", 0.05, 2, 180, 0.1), (0.3, "stand_relief", 0.05, 2, 180, 1.5)]),
         eyes=dict(R=[(0, (2.746, -0.007, 2.4)), (0.65, (1.871, -1.971, 2.4))], B=[(0, "R"), (0.5, "R"), (1.1, "R")])),
    dict(at=14.018, key="s5", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=38, low=0.12, by=0, floor=0.356)),
                   (1.5, portrait("R", "close to the effort of the hands and the back", size="close", side=-4, low=0.02, by=0.1, floor=1.076)),
                   (2.5, portrait("B", "the face shows what this does to them", size="close", side=-47, low=-0.16, by=0.1, floor=4.82))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "lookup_fear", -0.15, 0.15, 0), (0.5, "climb_fear", 0.57, 0.85, 90, 0.58), (1.08, "climb_fear", 1.02, 0.85, 90, 0.58), (1.66, "climb_fear", 1.47, 0.85, 90, 0.58), (2.24, "climb_fear", 1.92, 0.85, 90, 0.58), (2.82, "climb_fear", 2.37, 0.85, 90, 0.58), (3.4, "climb_fear", 2.82, 0.85, 90, 0.6)],
                  B=[(-0.5, "lookdown_fear", 0.15, 2, 180), (0.16, "scared_fear", 0.25, 2, 180, 0.18), (0.34, "lookdown_fear", 0.35, 2, 180, 0.28), (0.62, "stand_fear", 0.35, 2, 180, 0.18), (1.4, "breathe_fear", 0.35, 2, 180, 0.5)]),
         eyes=dict(R=[(1.3, (-0.614, -1.308, 2.576)), (2.5, (1.92, 6.85, 2.936))])),
    dict(at=18.023, key="s6", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=38, low=0.12, by=0, floor=2.42)),
                   (2, push((3.95, -3.432, 6.12), (3.95, 2, 6.02), 50, "Starts close on R's effort, pulls back as help is offered, holds still at the end to let the image of shared success land. Side locked to 0 to prevent left/swap", by=.12))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "climb_tired", 2.7, 0.85, 90), (0.3, "climb_tired", 3.15, 0.85, 90, 0.95), (1.25, "climb_tired", 3.6, 0.85, 90, 0.65), (1.9, "knees_tired", 3.6, 1.9, -40, 0.8), (2.5, "offer_relief", 3.6, 1.9, -40, 0.4), (2.9, "pulling_relief", 3.6, 1.9, -40, 1.105)],
                  B=[(-0.5, "cower_tired", 0.05, 2, -40), (0, "stand_tired", 0.05, 2, -40, 0.5), (0.729, "stand_tired", 4.3, 2.1, -40, 1.771), (2.53, "knees_tired", 4.3, 2.1, -40, 0.35), (3, "stand_relief", 4.3, 2.1, -40, 1.005)]),
         eyes=dict(R=[(0, "B"), (2.7, "B")], B=[(0, "R"), (2.7, "R")])),
]
import stick_body; stick_body.on(globals())
