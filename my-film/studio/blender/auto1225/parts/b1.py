"""Part b1: the scenes start, jump, trap. Everything in ../shots.py can be used here as it is. New names begin with b1_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # ---- You: the foot is a finger's width over the stone, the look is already back at him
    b1_foot=P(hip=(.13, 0, .92), lean=.14, yaw=-1.15, nod=.10, lx=-.9, lz=-.6, hands=[(.24, .40, 1.02), (-.06, -.44, .98)], feet=[(-.04, .15, 0), (.49, -.15, .05)]),
    b1_land=P(hip=(.17, 0, .90), lean=.12, yaw=-1.15, nod=.12, lx=-.9, lz=-.6, hands=[(.24, .42, .96), (-.04, -.46, .94)], feet=[(-.04, .15, 0), (.50, -.15, 0)]),
    b1_up=P(hip=(.02, 0, .91), lean=.03, yaw=-1.15, nod=.12, lx=-.9, lz=-.7, hands=[(.08, .37, .86), (.02, -.42, .90)]),
    b1_recoil=P(hip=(-.05, 0, .88), lean=-.10, yaw=-1.12, nod=.12, lx=-.9, lz=-.7, hands=[(.16, .42, 1.04), (.10, -.52, 1.10)]),
    b1_toward=P(hip=(.0, 0, .91), lean=.05, side=-.09, yaw=-1.18, nod=.18, lx=-.9, lz=-.7, hands=[(.10, .33, .80), (.12, -.74, 1.14)]),
    # ---- the brother. L = his left arm, our right, through the wide gap
    b1_low=P(hip=(.0, 0, .92), lean=.06, hands=[(.62, .40, 1.32), (.34, -.20, 1.16)], nod=-.06, open=.6),
    b1_lifted=P(hip=(-.02, 0, 1.0), lean=-.05, hands=[(.58, .52, 1.58), (.32, -.22, 1.24)], nod=-.20, open=1.),
    b1_feel=P(hip=(-.02, 0, .93), lean=.04, hands=[(.58, .44, 1.08), (.34, -.20, 1.16)], nod=.34, open=.4),
    b1_flinch=P(hip=(-.10, 0, .98), lean=-.12, hands=[(.54, .46, 1.36), (.34, -.22, 1.24)], nod=-.10, open=.6),
    # ---- the gate: he swings back on his arms and throws himself forward. The face stays behind the bars, the hips do the way
    b1_wind=P(hip=(-.40, 0, .84), lean=-.28, side=.10, hands=[(.36, .30, 1.14), (.36, -.28, 1.14)], feet=[(.06, .16, 0), (-.40, -.17, 0)], nod=.16),
    b1_ram=P(hip=(-.10, 0, .82), lean=.32, side=.16, hands=[(.42, .29, 1.10), (.42, -.27, 1.10)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.04),
    b1_bounce=P(hip=(-.24, 0, .92), lean=-.10, hands=[(.38, .30, 1.20), (.38, -.28, 1.20)], feet=[(.06, .16, 0), (-.34, -.17, 0)], nod=.10),
    b1_ram2=P(hip=(-.06, 0, .82), lean=.38, side=.18, hands=[(.60, .29, 1.08), (.48, -.27, 1.08)], feet=[(.06, .16, 0), (-.40, -.17, 0)], nod=-.10),
    b1_strain=P(hip=(-.03, 0, .86), lean=.27, side=-.04, hands=[(.60, .29, 1.12), (.48, -.27, 1.12)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.14))
FAST = {"b1_ram", "b1_ram2", "b1_recoil", "b1_flinch"}
def b1_W(level, wave, *more): w = W(level)[0]; return [dict(w, wave=wave, spray=26), *more]
def b1_drops(t, at, n=22, k=.4, size=.045): return dict(k="debris", t=t, at=at, n=n, power=k, size=size, dur=.70, cols=["#ffffff", "#bfeef6", "#7fd3e4"])
def b1_ring(t, z, k, dur, size=.075, n=64): return dict(k="ring", t=t, at=(-.05, -.42, z), power=k, size=size, n=n, dur=dur, cols=["#ffffff", "#e8fbff"])
b1_YOU = (2.3, -.6, 2.7)
SHOTS = [
    # the foot lands at .07: in the same moment the water jumps
    sh(0, "start", push(frm((1.25, -.3, 1.60), 32, 7.1, .45), (1.25, -.3, 1.60), 48, "you and him in one picture: your step takes you away from him", to=(frm((1.40, -.3, 1.64), 31, 7.6, .45), (1.40, -.3, 1.64)), t=(.04, .75), _n="pull"),
       dict(You=[(0, "b1_foot", X(0), YY, -40), (.01, "b1_land", X(0), YY, -40, .08), (.16, "b1_up", X(1), YY, -42, .34), (.60, "b1_recoil", X(1), YY, -42, .16), (.90, "b1_toward", X(1), YY, -44, .32)],
            Bro=bro((.06, "b1_lifted", .20), (.52, "b1_low", .26), (.95, "reachL", .28), pose="b1_low")),
       W([(0, .38), (.17, .64), (.36, .53), (.54, .575), (.72, .56)], b1_ring(-.07, .42, .45, .30), b1_ring(.08, .60, .56, .80, .10, 27), b1_ring(.10, .60, .68, .85, .06, 23), b1_drops(-.06, (.0, -.45, .42), 34, .62, .06), b1_drops(.10, (-.1, -.40, .58), 18, .45, .05)),
       hit=[.07], hitk=.35, face=dict(You="shocked", Bro="shocked"), eyes=dict(Bro=[(0, "You")]), cheat=False, focus="You", fstop=9),
    # a second wave slaps his chest on "water"
    sh(("s1", "So", -.05), "jump", look((.11, 0, 1.10), 24, 3.2, 54, "we go to the one who pays for your step", by=.10),
       dict(Bro=bro((.14, "b1_feel", .24), (.56, "b1_flinch", .16), (.90, "reachL", .28), pose="reachL")),
       b1_W([(0, .56), (.30, .53), (.62, .60), (.95, .55), (1.3, .56)], [dict(t=0, frm=(0, -1.75), dir=90, speed=3., h=.11, length=.5, wide=3.2, dur=.75, grow=.15)], b1_drops(.54, (-.02, -.20, .60), 24, .40)),
       face=dict(Bro=[(0, "shocked"), (.24, "worried"), (.58, "scared")]), eyes=dict(Bro=[(0, b1_YOU), (.14, (.1, -.6, .5)), (.88, b1_YOU)]), focus="Bro"),
    # first throw: only a rattle. second throw on "trapped": a hand's width
    sh(("s2", "Your", -.05), "trap", look((.13, 0, .94), 21, 4.3, 50, "we see the whole gate: he cannot get out", by=.08),
       dict(Bro=bro((.14, "b1_wind", .22), (.40, "b1_ram", .12), (.60, "b1_bounce", .22), (.92, "b1_wind", .24), (1.22, "b1_ram2", .13), (1.55, "b1_strain", .35), pose="gateback")),
       b1_W([(0, .56), (.45, .56), (.60, .585), (.85, .55), (1.25, .555), (1.42, .60), (1.75, .55), (2.1, .56)], [dict(t=1.30, frm=(0, -.15), dir=-90, speed=2.3, h=.055, length=.22, wide=1.6, dur=.12, grow=.12)],
            b1_drops(.49, (-.35, -.25, .57), 10, .42, .04), b1_drops(.50, (.35, -.25, .57), 10, .42, .04), b1_drops(1.32, (-.40, -.35, .57), 16, .52), b1_drops(1.33, (.45, -.40, .57), 18, .52)),
       parts=G_((0, 0), (.47, 0), (.53, .018), (.62, 0), (1.29, 0), (1.42, .11), (1.60, .080), (1.9, .095), (2.15, .09)), hit=[.50, 1.33], hitk=.4,
       face=dict(Bro=[(0, "scared"), (.24, "determined"), (.74, "worried"), (1.10, "determined")]), focus="Bro"),
]
