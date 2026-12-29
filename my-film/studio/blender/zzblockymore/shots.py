from storykit import P, PO, sym
"""Test of blocky/more.py"""
from cinema import *
BODY = "classic"; WIDE = False; SIZE = dict(Max=1., Bo=1.0, Pip=.78); HEAD, TAIL = 44, .1; VOICE = dict(Pip="pip")
def sh(at, key, cam, act, **k): return dict(at=at, key=key, set=k.pop("set", "yard"), cam=cam, act=act, hold=k.pop("hold", {}), **k)
W = lambda **k: [dict(k="water", level=1.35, area=(50, 40), at=(0, 8), **k)]
SHOTS = [
    sh(0, "crawl", track("Bo", "we swim beside him", off=(1.6, -4.4, 1.7), h=1.0, lens=36), dict(Bo=[(0, "swim", -2.4, 0, 0), (.02, "swim", 2.4, 0, 0, 2.4)]), fx=W(), walk="none", focus="Bo", fstop=8),
    sh(2.5, "breast", hold((2.6, -4.2, 2.6), (0, 0, 1.3), 34, "her arms open the water"), dict(Pip=[(0, "swimb", -1.4, .4, -20), (.02, "swimb", 1.3, -.4, -20, 2.4)]), fx=W(), walk="none", focus="Pip", fstop=8),
    sh(5, "swept", hold((0, -6.6, 2.7), (0, .2, 1.2), 34, "the water decides"), dict(Bo=[(0, "swept", -2.8, .3, -40), (.02, "swept", 2.6, .1, -40, 2.4)], Pip=[(0, "tread", 1.0, 1.4, -100)]), fx=W(flow=(2.2, 0)), walk="none", focus="Bo", fstop=8),
    sh(7.5, "poses1", hold((0, -6.2, 1.5), (0, .1, 1.05), 36, "three ways to show it"), dict(Bo=[(0, "idle", -.75, .1, -78), (.4, "facepalm", -.75, .1, -78, .35)], Pip=[(0, "idle", .8, .1, -100), (.4, "facehide", .8, .1, -100, .35)]), focus="Bo", fstop=8, walk="calm"),
    sh(9.5, "armsup", hold((0, -6.6, 1.5), (0, .1, 1.25), 36, "joy has two arms"), dict(Bo=[(0, "idle", -.8, .1, -78), (.3, "armsup", -.8, .1, -78, .25)], Pip=[(0, "idle", .8, .1, -100), (.45, "armsup", .8, .1, -100, .25)]), focus="Bo", fstop=8, walk="hurry"),
    sh(11.5, "flop", hold((.4, -5.6, 1.9), (.2, .1, .6), 36, "he gives up with the whole body"), dict(Bo=[(0, "idle", -1.0, .3, -10), (.5, "flop", -1.0, .3, -10, .5)]), focus="Bo", fstop=8, walk=[(0, "calm"), (1.0, "stop")], stare="Bo"),
    sh(13.5, "sprawl", hold((.3, -4.6, 3.6), (0, .2, .3), 36, "the ground is the only friend"), dict(Bo=[(0, "shock", .9, .5, 0), (.4, "sprawl", .9, .5, 0, .5)], Pip=[(0, "lie", 1.1, -.7, 0)]), focus="Bo", fstop=8, walk="calm"),
    sh(15.5, "fall", hold((0, -5.8, 1.6), (0, .1, .95), 36, "the rule takes him apart"), dict(Bo=[(0, "shock", -.5, .1, -80)], Pip=[(0, "scared", .9, .1, -120)]), focus="Bo", fstop=8, fx=[dict(k="dissolve", who="Bo", t=.5, dur=1.1)], walk="calm"),
    sh(17.8, "rise", hold((0, -5.8, 1.6), (0, .1, 1.2), 36, "she becomes light"), dict(Pip=[(0, "sad", 0, .1, -80)]), focus="Pip", fstop=8, fx=[dict(k="dissolve", who="Pip", t=.3, dur=1.2, mode="rise")]),
    sh(20, "burst", hold((0, -6.2, 1.7), (0, .1, 1.0), 36, "it happens at once"), dict(Bo=[(0, "scared", 0, .1, -80)]), focus="Bo", fstop=8, fx=[dict(k="dissolve", who="Bo", t=.4, mode="burst")]),
    sh(22, "back", hold((0, -5.8, 1.6), (0, .1, .95), 36, "he comes back"), dict(Bo=[(0, "idle", 0, .1, -80), (1.9, "armsup", 0, .1, -80, .25)]), focus="Bo", fstop=8, fx=[dict(k="dissolve", who="Bo", t=0, dur=1.2, back=True)]),
    sh(24.6, "crowd", hold((0, -7.0, 2.2), (0, 3, 1.1), 30, "the street lives on"), dict(Bo=[(0, "idle", 0, .1, -80)]), focus="Bo", fstop=8, walk=[(0, "calm"), (1.3, "panic")]),
    sh(27.2, "house", push((0, -14.5, 3.6), (0, 1, 3.75), 37, "we see all rooms at once", by=.08), dict(Bo=[(0, "idle", -1.6, 1.2, -80), (.6, "armsup", -1.6, 1.2, -80, .25)], Pip=[(0, "facehide", .55, 1.1, -95)]), z=dict(Pip=3), set="home", focus=(0, 1, 3), fstop=11),
    sh(29, "room", hold((1.6, -4.2, 4.6), (1.6, 1.4, 4.2), 32, "she is alone up there"), dict(Pip=[(0, "facehide", 1.5, 1.1, -95)]), z=dict(Pip=3), set="home", focus="Pip", fstop=8),
    sh(30.5, "house3", hold((0, -14, 3.8), (0, 1, 3.9), 36, "the whole family at home"), dict(Bo=[(0, "idle", -3.2, 1.1, -80)], Pip=[(0, "cheer", 0, .9, -95)]), z=dict(Pip=3), set="home3", focus=(0, 1, 3), fstop=11),
    sh(32, "dive", hold((.4, -5.6, 1.0), (.2, .1, 1.25), 34, "we go under with him"), dict(Bo=[(0, "swim", -2.4, .1, 0), (.02, "swim", 2.0, .1, 0, 2.4)]), deep=dict(Bo=[(0, 0), (1.6, 1.3)]), fx=[dict(k="water", level=2.3, area=(50, 40), at=(0, 8))], walk="none", focus="Bo", fstop=8),
    sh(34.4, "float", hold((.6, -4.4, 3.4), (0, .1, 1.4), 34, "she lets herself drift"), dict(Pip=[(0, "tread", -.6, .2, -50), (.9, "floatback", -.4, .2, -50, .5), (1.4, "floatback", .5, .2, -50, 1.)]), fx=W(flow=(.8, 0)), walk="none", focus="Pip", fstop=8),
    sh(36.8, "wave", hold((.4, -7.2, 2.6), (0, .6, 1.6), 34, "the wave lifts both of them"), dict(Bo=[(0, "tread", -1.0, .3, -80)], Pip=[(0, "swimb", 1.0, .4, -100)]), fx=W(wave=[dict(t=-1., frm=(0, 9), dir=-90, speed=4.2, h=1.3, length=2.4)]), walk="none", focus="Bo", fstop=8),
    sh(39.2, "map", hold((0, -9, 25), (0, .4, 0), 38, "two sides and one border"), {}, set="map", focus=(0, 0, 0), fstop=16, parts=dict(glow=[(0, 0), (.6, 0), (1., 1)])),
    sh(41, "mapt", hold((0, -10, 34), (0, .6, 0), 38, "two sides and one border"), {}, set="mapt", focus=(0, 0, 0), fstop=16),
    sh(42.5, "pack", hold((0, -5.8, 1.6), (0, .1, .95), 36, "his bag breaks up too"), dict(Max=[(0, "scared", 0, .1, 130)]), focus="Max", fstop=8, fx=[dict(k="dissolve", who="Max", t=.4, dur=1.1, wind=(.6, 0))], walk="none"),
    sh(44.5, "end", hold((0, -7.0, 2.2), (0, 3, 1.1), 30, "end of the test"), dict(Bo=[(0, "idle", 0, .1, -80)]), focus="Bo", fstop=8, walk="none"),
]
