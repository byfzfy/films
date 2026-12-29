"""Shot list of "Test of the forms" (16.135 s), Normal. Plan: src/films/zzstylenormalflow/PLAN.md. First version written by a program from src/films/zzstylenormalflow/local/*.json (local AI on this PC)."""
import math
from storykit import P, PO, sym
import motion, acting2
from cinema import *
from camera2 import *
HP = {}; TEAR = set(); SIZE = dict(mia=0.68, dad=0.68); LENGTH = 16.135
HEAD, TAIL = 0.1, 6.92; GAP = dict(p2=2.35, p3=0.42); EVENTS = []
def seat(*a): return 0
def poses(): acting2.poses2(PO, P, HP); motion.relax(PO)
SHOTS = [
    dict(at=0, key="talk", set="kitchen", look="morning", cam=push((1.115, -3.849, 0.776), (0.348, 0.501, 0.626), 42, "a test of this camera move", to=((0.981, -3.355, 0.776), (0.37, 0.111, 0.626), 42)),
         act=dict(mia=[(0, "n_slump", 0, 0.1, -140), (1.6, "n_shrug", 0, 0.1, -140, 0.4)],
                  dad=[(0, "n_stand", 0.55, 0.95, -140), (0.4, "n_stand", 0.74, 0.1, -77.4, 1.2), (1.94, "n_stand", 0.74, 0.1, 0, 0.35), (2, "n_stand", 0.56, 0.1, 180, 0.4)]),
         face=dict(mia=[(0, dict(brow=1.1, smile=-0.5, wide=0.85), 99), (1.6, dict(brow=1.1, smile=-0.3), 99)], dad=[(0, dict(), 99), (0.4, dict(brow=1.1, smile=-0.3), 99), (2, dict(brow=0.6, wide=1.12, smile=0.4), 99)]),
         eyes=dict(mia=[(1, "dad")], dad=[(0, "mia")]),
         props=dict(mug=dict(kind="mug", by="dad", hand=0)),
         touch=dict(dad={1: [(0, None), (2.4, ("mia", "shoulder0"))]}),
         focus="mia", fstop=5),
    dict(at=4, key="think", set="room", look="night", cam=hold((0.317, -1.661, 1.17), (0.029, -0.024, 1.02), 42, "a test of this camera move"),
         act=dict(dad=[(0, "n_think", 0, 0, -40), (1.3, "n_facepalm", 0, 0, -40, 0.4)]),
         face=dict(dad=[(0, dict(), 99), (1.3, dict(brow=1.1, smile=-0.5, wide=0.85), 99)]),
         focus="dad", fstop=3.2),
    dict(at=7.135, key="walk", set="town_wet", look="rain2", cam=track("dad", "a test of this camera move", off=(0.993, -5.629, 0.15), h=0.92, lens=42),
         act=dict(dad=[(0, "n_stand", -2.3, 1.2, 0), (0.2, "n_stand", 1.3, 1.2, 0, 3)],
                  mia=[(0, "n_stand", -1.3, 1.2, 0), (0.2, "n_stand", 2.3, 1.2, 0, 3)]),
         face=dict(dad=[(0, dict(smile=1, brow=0.3), 99)], mia=[(0, dict(brow=0.6, wide=1.12, smile=0.4), 99), (0.2, dict(smile=1, wide=0.95, brow=0.5), 99)]),
         eyes=dict(mia=[(1, "dad")]),
         props=dict(umbrella=dict(kind="umbrella", by=[(0, "dad"), (3.6, "mia")], hand=1)),
         focus="dad", fstop=5),
    dict(at=12.135, key="sun", set="town", look="sunny", cam=track("mia", "a test of this camera move", off=(0.446, -2.528, 0.15), h=0.92, lens=42),
         act=dict(mia=[(0, "n_stand", 1.2, 1.45, 180), (0.6, "n_stand", -1.7, 1.45, 180, 1.2), (2.14, "n_joy", -1.7, 1.45, -90, 0.35)]),
         face=dict(mia=[(0, dict(smile=1, brow=0.3), 99), (0.6, dict(smile=1, wide=0.95, brow=0.5), 99)]),
         focus="mia", fstop=3.2),
]
