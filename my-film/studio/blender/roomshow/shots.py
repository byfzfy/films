import os, math
from storykit import P, PO
import motion
from cinema import *
ROOMS_ = dict(studio=["dark"], lab=["dark"], underground=["under"], graph=["dark"], bedroom=["night", "day"], living=["evening", "night"], kitchen=["night", "day"], classroom=["day", "evening"], hallway=["clean", "night"], hospital=["clean", "night"], office=["night", "evening"], warehouse=["dark", "night"], street=["night", "evening"], city=["night"], forest=["night", "evening"], arena=["dark"], cutaway=["evening"], deep=["xray"])
ONLY = [r for r in os.environ.get("ROOMS", "").split(",") if r] or list(ROOMS_)
LH, RH = (.05, .335, .80), (.05, -.335, .80); HP = {}; TEAR = set(); SIZE = dict(Y=.95); GAP = {}; HEAD, TAIL = 0, 0; EVENTS = []
def seat(*a): return 0
def poses(): PO.update(stand=P(hands=[LH, (.12, -.33, .88)], lean=-.02, brow=.2, smile=.2), show=P(hands=[LH, (.34, -.40, 1.22)], lean=-.05, brow=.6, smile=.5, open=.2)); motion.relax(PO)
SHOTS = []; D = 1.2
for r in ONLY:
    for l in ROOMS_[r]:
        Z = {'deep': -3.2}.get(r, 0); C = {'cutaway': push((.2, -9.5, 2.9), (.05, .9, 2.55), 40, 'shows the whole room', by=.05), 'deep': push((.35, -6.5, -1.6), (.05, .7, -2.0), 38, 'shows the whole room', by=.05)}.get(r)
        SHOTS.append(dict(at=len(SHOTS) * D, key=f"{r}_{l}", set=r, look=l, cam=C or push((.35, -5.0, 1.55), (.05, .7, 1.12), 38, "shows the whole room", by=.05), z=dict(Y=[(0, Z)]), act=dict(Y=[(0, "stand", -.15, 0, -35), (.3, "show", -.15, 0, -35, .3)]), eyes=dict(Y=[(0, "camera")]), focus="Y", fstop=2.8, nogs=("Y",) if r == "deep" else (), later="other room", parts=dict(bar0=.35, bar1=.6, bar2=1., line=1., score0=.8, score1=.45, score2=.6, shutter=.45, fridge=(.6 if l == "night" else 0), machine=.1)))
LENGTH = len(SHOTS) * D
