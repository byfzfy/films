"""Part r1a: the scenes start, jump, steptwo. Everything in ../shots.py can be used here as it is. New names begin with r1a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # ---- the brother in jump: the whole body stays behind the bars, only his left arm goes out, slanting through the wide gap
    r1a_reach=P(hip=(.0, 0, .94), lean=.03, hands=[(.40, .60, 1.60), (.34, -.21, 1.16)], nod=-.16, open=.6),
    r1a_feel=P(hip=(-.02, 0, .93), lean=.02, hands=[(.40, .60, 1.10), (.34, -.21, 1.16)], nod=.34, open=.4),
    r1a_flinch=P(hip=(-.10, 0, .98), lean=-.10, hands=[(.36, .62, 1.38), (.34, -.23, 1.24)], nod=-.10, open=.6),
    # ---- You in steptwo: the shoe comes down on the back half of the step and the shin stays steep, so the next stone is free
    r1a_drive=P(hip=(.10, 0, .93), lean=.28, nod=-.16, hands=[(.34, .37, 1.08), (-.20, -.38, .88)], feet=[(-.08, .15, 0), (.38, -.15, .16)]),
    r1a_stamp=P(hip=(.08, 0, .93), lean=.30, nod=-.10, hands=[(.26, .37, 1.00), (-.18, -.38, .86)], feet=[(-.08, .15, 0), (.37, -.15, 0)]),
    # x -.16 on step 2 is the spot where the shoe of r1a_stamp came down
    r1a_on2=P(hip=(-.14, 0, .935), lean=.12, nod=-.16, hands=[(.02, .37, .88), (.18, -.38, .94)], feet=[(-.15, .15, 0), (-.16, -.15, 0)]),
    r1a_on3=P(hip=(-.24, 0, .885), lean=.34, nod=-.22, hands=[(-.18, .38, .88), (.22, -.38, 1.00)], feet=[(-.15, .15, 0), (-.16, -.15, 0)]))
FAST = {"r1a_flinch"}
def r1a_bro(*keys): """the brother straight behind the bars, a little further back than in the wide picture"""; return [(0, "r1a_reach", BX, .23, -90), *[(t, p, BX, .23, -90, d) for t, p, d in keys]]
SHOTS = [
    sh(0, "start", push(frm((1.25, -.3, 1.60), 32, 7.1, .45), (1.25, -.3, 1.60), 48, "you and him in one picture: your step takes you away from him", to=(frm((1.40, -.3, 1.64), 31, 7.6, .45), (1.40, -.3, 1.64)), t=(.04, .75), _n="pull"),
       dict(You=[(0, "b1_foot", X(0), YY, -40), (.01, "b1_land", X(0), YY, -40, .08), (.16, "b1_up", X(1), YY, -42, .34), (.60, "b1_recoil", X(1), YY, -42, .16), (.90, "b1_toward", X(1), YY, -44, .32)],
            Bro=bro((.06, "b1_lifted", .20), (.52, "b1_low", .26), (.95, "reachL", .28), pose="b1_low")),
       W([(0, .38), (.17, .64), (.36, .53), (.54, .575), (.72, .56)], b1_ring(-.07, .42, .45, .30), b1_ring(.08, .60, .56, .80, .10, 27), b1_ring(.10, .60, .68, .85, .06, 23), b1_drops(-.06, (.0, -.45, .42), 34, .62, .06), b1_drops(.10, (-.1, -.40, .58), 18, .45, .05)),
       hit=[.07], hitk=.95, face=dict(You=[(0, "shocked"), (.62, "scared")], Bro="shocked"), eyes=dict(Bro=[(0, "You")]), cheat=False, focus="You", fstop=9),
    sh(("s1", "So", -.05), "jump", look((.11, 0, 1.10), 24, 3.2, 54, "we go to the one who pays for your step", by=.10),
       dict(Bro=r1a_bro((.14, "r1a_feel", .24), (.56, "r1a_flinch", .16), (.90, "r1a_reach", .28))),
       b1_W([(0, .56), (.30, .53), (.62, .60), (.95, .55), (1.3, .56)], [dict(t=0, frm=(0, -1.75), dir=90, speed=3., h=.11, length=.5, wide=3.2, dur=.75, grow=.15)], b1_drops(.54, (-.02, -.20, .60), 24, .40)),
       face=dict(Bro=[(0, "shocked"), (.24, "worried"), (.58, "scared")]), eyes=dict(Bro=[(0, b1_YOU), (.14, (.1, -.6, .5)), (.88, b1_YOU)]), focus="Bro"),
    sh(("s7", "Two", -.05), "steptwo", still_((2.62, -.85, 1.42), 24, 3.3, 50, "still and low: the shoe hits the stone and the water jumps in the same picture", up=.16),
       dict(You=[(0, "r1a_drive", X(1), YY, -4), (.03, "r1a_stamp", X(1), YY, -4, .20), (.42, "r1a_on2", X(2), YY, -4, .30), (.84, "r1a_on3", X(2), YY, -4, .30)]),
       # the splash belongs to the water: it jumps up along the wall under the shoe, not out of the trousers
       W(UP(2, .25), b1_drops(.29, (2.30, -1.46, .80), 16, .42, .05), b1_drops(.31, (2.78, -1.46, .80), 18, .46, .05)),
       wet=sea(2), hit=[.25], hitk=.5, look=("gold", "late", .15, .95), face=dict(You="determined"), focus=(2.74, -.95, 1.45), fstop=5.6),
]
