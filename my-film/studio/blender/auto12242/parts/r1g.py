"""Part r1g: the scenes lamp, past, day1. Everything in ../shots.py can be used here as it is. New names begin with r1g_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1g_X, r1g_Y = .45, .62      # the landing on the cut from lamp to past: he is level with his past self, so nobody changes sides
POSES = dict(r1g_day1=P_(lean=.04, curl=-.35, nod=-.03, yaw=-.45, brow=-.08),   # b8_proud with the face half to us
    r1g_rise=P_(hip=(.60, 0, .15), lean=.98, curl=-.6, nod=-.86, yaw=.62, tw=.12, wide=1.45, brow=.9, hands=two((1.12, .30, .05), (1.10, -.28, .04)), **b8_FT),   # b8_rise and b8_after, the head less turned away from us
    r1g_after=P_(hip=(.60, 0, .15), lean=.92, curl=-.7, nod=-.88, yaw=.30, tw=.05, wide=1.45, brow=.9, hands=two((1.42, .24, .46), (1.10, -.28, .04)), **b8_FT))
def r1g_run(T, X, y): return [(k[0], "r1g_day1", *k[2:]) for k in run(T, X, y=y)]
SHOTS = [
    sh(AT, "lamp", "hill", hold(*LAMPCAM, "exactly the picture of Day 1: we have been here"), dict(P=[(-3, "b8_down", *FALL), (.42, "b8_hear", *FALL, .5)], Y=b8_run(round(2 * B, 3), r1g_X, y=r1g_Y, nm="b8_drive")), **b8_GHOST, ghost=dict(P=[(0, 0), (.35, .52)]),
       fx=[dict(b8_HALO, t=0, dur=.4), dict(k="breath", who="P", t=.25), dict(k="trail", who="Y", t=.4, a=.4)]),
    sh(AT, "past", "hill", push((3.10, -1.70, 1.52), (.48, .50, 1.14), 27.5, "for one breath both of them are here, and one looks up at the other", by=.05),
       dict(P=[(-1, "b8_hear", *FALL), (-.04, "r1g_rise", *FALL, .17), (.15, "r1g_after", *FALL, .15)], Y=b8_run(.0, r1g_X, y=r1g_Y, nm="b8_proud")), **b8_GHOST, ghost=dict(P=.52), slow=[(0, .93, .18)], fstop=5.6, blur=.4,
       fx=[dict(b8_HALO, t=-1, dur=.1), dict(k="trail", who="Y", t=0, a=.4), dict(k="motes", n=60)]),
    sh(AT, "day1", "hill", track("Y", "the number is small again, he is not", off=(1.6, -4.5, -.25), h=1.55, lens=32, lead=.1, lag=.06), Y(*r1g_run(0., 1.85, .35)), **b8_SUN, look=("night", "hillgold", .05, 2.5),   # "night" is the light of lamp and past, so the sun really comes up in this scene
       day=dict(n=1, at=(-.55, 1.35, 3.0), size=1.5, follow="Y", t=round(B, 3)), fx=[dict(k="trail", who="Y", t=0, a=.4), dict(k="motes", n=50)]),
]
