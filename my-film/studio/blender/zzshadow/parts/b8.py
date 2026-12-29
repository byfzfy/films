"""Part b8: the scenes climb, stride, climb2, lamp, past, day1, ridge, land. Everything in ../shots.py can be used here as it is. New names begin with b8_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b8_FT = dict(feet=[(-.20, .11, .03), (-.20, -.11, .03)], toe=(1.4, 1.4))     # his legs lie still: only head, chest and one hand move
POSES = dict(
    b8_drive=P_(lean=.17, curl=.35, nod=-.08),                               # uphill at full speed: the chest leads
    b8_proud=P_(lean=.04, curl=-.35, nod=-.05),                              # the same speed, open chest: it costs him nothing any more
    b8_down=dict(A.DOWN),
    b8_hear=P_(hip=(.60, 0, .14), lean=1.36, curl=-.2, nod=-.62, yaw=.45, hands=two((1.08, .30, .04), (1.10, -.32, .04)), **b8_FT),
    b8_rise=P_(hip=(.60, 0, .15), lean=.98, curl=-.6, nod=-.92, yaw=.95, tw=.12, wide=1.35, brow=.8, hands=two((1.12, .30, .05), (1.10, -.28, .04)), **b8_FT),
    b8_after=P_(hip=(.60, 0, .15), lean=.92, curl=-.7, nod=-.98, yaw=.55, tw=.05, wide=1.35, brow=.8, hands=two((1.42, .24, .46), (1.10, -.28, .04)), **b8_FT))
def b8_run(T, X, y, nm): return [(k[0], nm, *k[2:]) for k in run(T, X, y=y)]     # the feet are worked out by run(), then the body gets its own pose
def b8_wet(t, x, size, **k): return dict(k="splash", t=round(t, 3), at=up(x, 0), size=size, crown="#33467c", col="#b9cbf2", **k)     # water in the night, darker than on the lit street
b8_GHOST = {**GO, "wear": dict(Y="worn", P="new")}
b8_HALO = dict(k="halo", at=("P", "head"), dz=-.10, r=.95, a=.30, col="#a9c4ff")
b8_SUN = {**GO, "shine": dict(Y=.22), "soft": .35}                           # in the sun his own light steps back, or he turns pale
b8_HIT = H("ridge", 45.74)
SHOTS = [
    sh(AT, "climb", "hill", track("Y", "low on the wet road in front of him: the hill that broke him drops away behind", off=(1.95, -1.42, -.10), h=1.05, lens=24, lag=.10), Y(*b8_run(0., -17.0, y=0, nm="b8_drive")), **GO, blur=.4,
       fx=[dict(k="trail", who="Y", t=0), dict(k="breath", who="Y", t=0), b8_wet(.02, -17.0, .42, n=22), b8_wet(B / 2, -15.76, .46, n=22, seed=3)]),
    sh(AT, "stride", "hill", track("Y", "one planted foot carries him up the steep wet road", off=(-.55, -1.48, -.24), h=.30, lens=39, lag=.04, lead=.07), Y(*b8_run(round(B, 3), -10.2, y=0, nm="b8_drive")), **GO, blur=.6, hit=[round(B, 3)], hitk=.5,
       fx=[b8_wet(B, -10.12, .62, n=40, lean=(-.35, .10)), dict(k="sparks", t=round(B, 3), at=up(-10.15, 0, .04), n=16, size=.7)]),
    sh(AT, "climb2", "hill", track("Y", "from behind we see the lamp come nearer", off=(-2.5, .55, -.90), h=1.25, lens=28, lead=.7), Y(*b8_run(0., -7.5, y=0, nm="b8_drive")), **GO, fx=[dict(k="trail", who="Y", t=0, a=.4)]),
    sh(AT, "lamp", "hill", hold(*LAMPCAM, "exactly the picture of Day 1: we have been here"), dict(P=[(-3, "b8_down", *FALL), (.42, "b8_hear", *FALL, .5)], Y=b8_run(round(2 * B, 3), -.10, y=.68, nm="b8_drive")), **b8_GHOST, ghost=dict(P=[(0, 0), (.35, .52)]),
       fx=[dict(b8_HALO, t=0, dur=.4), dict(k="breath", who="P", t=.25), dict(k="trail", who="Y", t=.4, a=.4)]),
    sh(AT, "past", "hill", push((2.70, -1.35, 1.40), (.12, .50, 1.12), 26, "for one breath both of them are here, and one looks up at the other", by=.06),
       dict(P=[(-1, "b8_hear", *FALL), (-.04, "b8_rise", *FALL, .17), (.15, "b8_after", *FALL, .15)], Y=b8_run(.0, -.30, y=.68, nm="b8_proud")), **b8_GHOST, ghost=dict(P=.52), slow=[(0, .86, .20)], fstop=5.6,
       fx=[dict(b8_HALO, t=-1, dur=.1), dict(k="trail", who="Y", t=0, a=.4), dict(k="motes", n=60)]),
    sh(AT, "day1", "hill", track("Y", "the number is small again, he is not", off=(1.6, -4.5, -.25), h=1.55, lens=32, lead=.1, lag=.06), Y(*b8_run(0., 3.6, y=.1, nm="b8_proud")), **b8_SUN, look=("hilldark", "hillgold", 0, 3.2),
       day=dict(n=1, at=(-.55, 1.35, 3.0), size=1.5, follow="Y", t=round(B, 3)), fx=[dict(k="trail", who="Y", t=0, a=.4), dict(k="motes", n=50)]),
    sh(AT, "ridge", "hill", orbit("Y", "we go round him until the light on the summit stands before him", 62, -1, r=2.45, h=1.35, z=(-.22, -.80), lens=22, t=(0., .72)), Y(*b8_run(b8_HIT, 20.0, y=0, nm="b8_proud")), **{**b8_SUN, "soft": .12, "shine": dict(Y=[(0, .05), (b8_HIT, .08), (b8_HIT + .2, .3)])}, look=("hilldark", "hillgold", -50, 30), hit=[b8_HIT], hitk=.7, blur=.3,
       fx=[dict(k="trail", who="Y", t=0), dict(k="wave", t=b8_HIT, at=up(20.0, 0), size=.72, dur=.6, slope=HILLSLOPE), dict(k="sparks", t=b8_HIT, at=up(20.0, 0, .05), n=34, size=1.3), dict(k="motes", n=60)]),
    sh(AT, "land", "hill", push(up(27.0, -.75, .26), up(25.6, 0, .60), 24, "the last step comes at us and breaks into the first picture", by=.08), Y(*b8_run(round(B - .26 * .55, 3), 25.6, y=0, nm="b8_drive")), **{**b8_SUN, "soft": .10, "shine": dict(Y=.04)}, look=("hilldark", "hillgold", -65, 35), slow=[(round(B - .26, 3), round(B, 3), .45), (round(B, 3), 1.1, .15)], hit=[round(B, 3)], hitk=1.3, blur=.5,
       fx=[dict(k="goldfly", t=round(B, 3), at=up(25.7, 0, .12), dur=.56, n=170, size=.62), dict(k="goldfly", t=round(B + .12, 3), at=up(25.7, 0, .15), dur=.50, n=120, size=.60, seed=5), dict(k="wave", t=round(B, 3), at=up(25.6, 0), size=1.2, dur=.6, slope=HILLSLOPE), dict(k="sparks", t=round(B, 3), at=up(25.6, 0, .05), n=40, size=1.3)]),
]
