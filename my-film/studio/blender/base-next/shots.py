"""Shots of the example film for the new Normal style: one scene in every place, each one shows a tool. Change everything here.
sh(at, key, set, look, cam, act, **extra)  as in base/shots.py. New keys: still, touch, ride, gone (acting2.py), props (props2.py), life (0..1.5 how much a body moves by itself)"""
from storykit import P, PO, sym
import motion, acting2
from cinema import *
from camera2 import *
HP = {}; TEAR = set(); SIZE = dict(Y=.68, D=1., T=1.); GAP = {}; HEAD, TAIL, LENGTH = .2, .3, 9.6; EVENTS = []
def seat(*a): return 0
def poses(): acting2.poses2(PO, P, HP); motion.relax(PO)
def sh(at, key, st, look, cam, act, **k): return dict(at=at, key=key, set=st, look=look, cam=cam, act=act, **k)
SHOTS = [
    sh(0, "breakfast", "kitchen", "morning", push((.05, -4.4, 1.42), (.10, .8, 1.10), 40, "a warm morning, we come in like a guest", by=.10), dict(D=[(0, "n_stand", -.42, .45, -40), (1.1, "n_offer", -.42, .45, -5, .35)], Y=[(0, "n_tiptoe", .62, .40, -140), (1.3, "n_joy", .62, .40, -150, .25)]),
        props=dict(mug=dict(kind="mug", by="D", hand=1, c="#e8574a")), eyes=dict(D=[(0, "Y")], Y=[(0, "D")]), focus="Y", fstop=2.8),
    sh(3.2, "street", "town", "sunny", shift(track("D", "we walk with them, the town goes by", off=(0, -4.7, .1), h=1.22, lens=42), (.3, 0, 0)), dict(D=[(0, "n_stand", -1.6, 1.3, 0), (.15, "n_stand", 1.2, 1.3, 0, 2.6)], Y=[(0, "n_stand", -1.06, 1.18, 0), (.15, "n_stand", 1.74, 1.18, 0, 2.6)]),
        touch=dict(D={1: [(0, ("Y", "shoulder0"))]}), eyes=dict(Y=[(.8, "D")], D=[(1., "Y")]), focus="D", fstop=3.2),
    sh(6.4, "class", "school", "afternoon", over((.62, -.9), (-.35, .9), "her place in the room: small in front of him", lens=38, back=2.1), dict(Y=[(0, "n_shrug", .62, -.75, 125)], T=[(0, "n_hips", -.35, .9, -50), (1.2, "n_point", -.35, .9, -48, .25)]), still=("Y",), eyes=dict(T=[(0, "Y")], Y=[(0, "T")]), focus="T", fstop=2.4),
]
