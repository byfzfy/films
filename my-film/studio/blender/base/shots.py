"""Shots of the template: a boy hears something behind his door. Also the test scene for old against new (PLAIN=1 uses old=[...]).
sh(at, key, set, look, cam, act, **extra)
  at     second, or (line, word, offset) of the voice
  cam    a move from cinema.py, always with why=
  act    {person: [(second, pose, x, y, facing in degrees, how long the change takes)]}   0 = looks to the right, 180 = left, -90 = to the camera
  eyes   {person: [(second, person | point | "camera" | None)]}     face  {person: [(second, dict(brow, wide, smile, open), how long)]}
  lamps, parts   of the room;  focus person or [(second, person)];  fstop;  blur 0..1;  hit [seconds];  later="a day later" when time passes at the cut;  holds={person: "lamp"} for things carried across cuts"""
import copy, math
from storykit import P, PO, sym
import motion
from cinema import *
LH, RH = (.05, .335, .80), (.05, -.335, .80); HP = {}; TEAR = set()
SIZE = dict(Y=.95); GAP = {}; HEAD, TAIL, LENGTH = .2, .3, 9.2; EVENTS = []
def seat(*a): return 0
def poses():
    PO.update(
        listen=P(hands=[LH, (.10, -.33, .86)], lean=-.03, brow=.5, wide=1.1, nod=.02), freeze=P(hands=[(.14, .34, .92), (.20, -.30, 1.02)], lean=-.12, hip=(-.03, 0, .86), brow=1.2, wide=1.14, open=.2, smile=-.5),
        creep=P(hands=[(.10, .32, .95), (.22, -.28, 1.05)], lean=.16, hip=(0, 0, .84), brow=.9, wide=1.1), reach=P(hands=[(.54, .34, 1.04), (.05, -.33, .90)], lean=.12, hip=(.02, 0, .86), brow=1.0, wide=1.12, feet=[(.14, .15, 0), (-.18, -.14, 0)]),
        shrink=P(hands=[(.20, .20, 1.18), (.22, -.18, 1.24)], lean=-.20, hip=(-.08, 0, .82), brow=1.35, wide=1.17, open=.5, smile=-1, feet=[(.12, .16, 0), (-.20, -.16, 0)]))
    motion.relax(PO)
DOOR = (1.18, 2.1, .15)
def sh(at, key, st, look, cam, act, **k): return dict(at=at, key=key, set=st, look=look, cam=cam, act=act, **k)
SHOTS = [
    sh(0, "still", "room", "night", hold((-.10, -4.3, 1.30), (.22, .5, 1.02), 44, "nothing moves but him, so we listen with him"), dict(Y=[(0, "listen", -.25, .1, -50), (1.15, "freeze", -.25, .1, 20, .22)]),
        eyes=dict(Y=[(.80, DOOR)]), focus="Y", fstop=2.0, lamps=dict(door=1), old=[(0, (-.15, -5.2, 1.25), (.10, .6, 1.12), 41), (1, (-.10, -4.8, 1.25), (.10, .6, 1.12), 42)]),
    sh(2.3, "face", "room", "night", push(*see((-.25, .1), "close", side=14, low=-.05, room=.10, k=.95), 45, "we come into his head while he understands it", by=.20), dict(Y=[(0, "freeze", -.25, .1, 20)]),
        eyes=dict(Y=[(0, DOOR), (1.05, "camera"), (1.45, DOOR)]), face=dict(Y=[(.55, dict(wide=1.18, brow=1.45, open=.3), .35)]), focus="Y", fstop=1.4, lamps=dict(door=[(.35, 1), (.50, .15), (.95, .15), (1.10, 1)]), old=[(0, (.05, -1.5, 1.20), (-.18, .1, 1.24), 45), (1, (.02, -1.25, 1.20), (-.18, .1, 1.24), 45)]),
    sh(4.3, "walk", "room", "night", track("Y", "we go with him, half a step behind", off=(.95, -2.35, .10), h=1.08, lens=35), dict(Y=[(0, "freeze", -.25, .1, 20), (.12, "creep", .80, 1.04, 40, 1.7), (2.05, "reach", .84, 1.10, 62, .3)]),
        eyes=dict(Y=[(0, DOOR), (1.7, (1.0, 2.1, 1.0))]), focus="Y", fstop=1.8, old=[(0, (-.5, -3.3, 1.12), (-.25, .1, 1.02), 38), (1, (.55, -2.4, 1.12), (.8, .95, 1.02), 38)]),
    sh(6.9, "dark", "room", "night", dollyzoom("Y", "the room falls away from him when the light goes out", 3.0, 1.5, 54, h=1.34, side=-24, t=(.15, .9)), dict(Y=[(0, "reach", .84, 1.10, 62), (.52, "shrink", .84, 1.05, -20, .20)]),
        eyes=dict(Y=[(0, (1.0, 2.1, 1.0)), (.75, "camera")]), face=dict(Y=[(.50, dict(wide=1.18, brow=1.5), .5)]), focus="Y", fstop=2.0, lamps=dict(door=[(.44, 1), (.50, 0)], desk=[(.44, 1), (.50, 0)]), parts=dict(handle=[(.10, 0), (.40, 1), (1.4, 1), (1.6, 0)]), old=[(0, (.3, -2.4, 1.22), (.84, 1.0, 1.22), 58), (1, (.45, -1.6, 1.22), (.84, 1.0, 1.22), 58)]),
]
