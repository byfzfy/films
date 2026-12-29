"""Part b24: the scenes greyday, pick, carry, again0. Everything in ../shots.py can be used here as it is. New names begin with b24_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b24_busy = SMO.BUSY.update({"b24_carry", "b24_rim", "b24_reach", "b24_down", "b24_tug", "b24_floor0", "b24_floor1", "b24_floor2"})      # these keep their hands while he walks and while the voice speaks
b24_low = A.LOW.update({"b24_floor0", "b24_floor1", "b24_floor2", "b24_perch0", "b24_perch1", "b24_perch2"})
b24_HIM = (1.38, .22, 200)            # on the floor, his back against the bed
b24_PERCH = (2.36, 1.32, 228)         # the shadow sits cross-legged on his bed, above him and beside the window
b24_LAY = (.30, .25, .022, 180)       # the shoes on the rug: exactly under the hand of b24_down
b24_PH = (-.02, 2.46, 1.005, 72)      # the phone lies on the window sill, as in the first scenes
b24_00 = (NR[0] + .585, NR[1] + .02, 0)      # a second pair of zeros inside the 100: only they carry the cracks
def b24_num(lum, dx=0.):
    """the cracked grey 100 that stands in the room since the zero. dx: a little to the left where it would hide the window"""
    return [dict(t="100", at=(NR[0] + dx, *NR[1:]), size=2.35, lum=lum, grey=.74), dict(t="00", at=(b24_00[0] + dx, *b24_00[1:]), size=2.35, lum=lum, grey=.74, light=0, crack=1)]
def b24_brolly(t, a, b, d, y=3.35, z=.62): return [(0, (a, y, z)), (t, (b, y, z), d, .035)]      # an umbrella that walks past the window
b24_S = dict(hip=(0, 0, .15), feet=two((.24, -.10, .02), (.28, .12, .03)), el=[(-.2, 1, -.2)] * 2)      # cross-legged
POSES = dict(
    b24_floor0=Q("sitfloor", lean=.06, curl=.9, nod=.30, hands=two((.30, .16, .48), (.24, -.17, .44)), brow=1.1, wide=.8),
    b24_floor1=Q("sitfloor", lean=.14, curl=1.3, nod=.52, hands=two((.30, .16, .45), (.22, -.18, .40)), brow=1.2, wide=.6),
    b24_floor2=Q("sitfloor", lean=.20, curl=1.5, nod=.66, hands=two((.31, .16, .42), (.10, -.28, .10)), brow=1.3, wide=.45),
    b24_perch0=P_(**b24_S, lean=.04, curl=.4, nod=.15, hands=sym(.24, .28, .28)),
    b24_perch1=P_(**b24_S, lean=.32, curl=.9, nod=.20, hands=sym(.32, .28, .28)),
    b24_perch2=P_(**b24_S, lean=.50, curl=1.1, nod=.15, hands=sym(.38, .28, .28)),
    b24_reach=P_(hip=(-.14, 0, .68), lean=.80, curl=.8, nod=.20, hands=two((.14, .20, .58), (.38, -.12, .52)), feet=A.APART, brow=1.),
    b24_down=P_(hip=(-.20, 0, .63), lean=.98, curl=.9, nod=.05, hands=two((.14, .20, .52), (.41, -.11, .265)), feet=A.APART, brow=1.),
    b24_tug=P_(hip=(-.20, 0, .66), lean=.96, curl=1.0, nod=.22, hands=two((.14, .20, .54), (.41, -.12, .30)), feet=A.APART, brow=1.2),
    b24_carry=P_(hip=(-.03, 0, .845), lean=.24, curl=1.3, nod=.36, hands=two((.02, .19, .75), (.25, -.22, .97)), brow=1.),
    b24_rim=P_(**{**_OV, "lean": .15, "nod": .40, "hands": two((-.03, .20, .79), (.52, -.06, 1.16))}))
b24_BURST = 1.55
SHOTS = [
    sh(word("s41", None, -.3), "greyday", "room", hold((2.80, -2.45, .92), (1.10, .62, 1.06), 37, "the day goes by, he does not"),
       dict(Y=[(-1, "b24_floor0", *b24_HIM), (1.9, "b24_floor1", *b24_HIM, 1.6), (4.3, "b24_floor2", *b24_HIM, 1.5)], S=[(-1, "b24_perch0", *b24_PERCH), (.5, "b24_perch1", *b24_PERCH, 2.6), (3.9, "b24_perch2", *b24_PERCH, 2.4)]),
       look=("roomgrey", "roomblue", 4.2, 6.3), scale=dict(S=1.5), z=dict(S=.49), noblob=1, noant=1, grey=dict(Y=.70), drain=[(0, .7), (4., .6), (6.2, .35)], num=b24_num([(0, 1.4), (3.8, 1.2), (6.2, .55)], -1.05), without=("chair",),
       hold=dict(wpair=[(0, b24_LAY)], sphone=[(0, b24_PH)], umbrella=b24_brolly(.05, -1.5, 1.6, 1.9, 3.35, .90), umbrella2=b24_brolly(1.5, 1.7, -1.7, 2.0, 3.75, .98), umbrella3=b24_brolly(3.1, -1.7, 1.6, 2.0, 3.45, .88),
                 tape2=[(0, (2.4, 6.8, 5.6)), (.01, (-2.4, 6.8, 3.6), 5.8, .01)]), size=dict(tape2=.01), lit=dict(tape2=[(0, 60), (3.4, 110), (4.9, 80), (6.1, 0)]),      # the sun behind the house: its window light walks over the floor and over him
       phone=[(0, "0")], vio=dict(S=[(0, .7), (4, .8), (6.2, 1.8)]), smile=dict(S=[(0, .1), (4.2, .1), (5.8, .5)]), eyes=dict(S=[(0, "Y")]), fx=[dict(b1_RAIN, n=110), GREYM], focus="Y", fstop=5.6),
    sh(word("s42", None, -.2), "pick", "room", push((-.80, -.95, .30), (.33, .22, .50), 31, "we wait on the floor for the hand, and go up with the shoes because they are heavy", to=((-.95, -1.25, .62), (.42, .20, .84), 32), t=(.30, 1.), ease=(.45, .35), hand=.1),
       dict(Y=[(-1, "b24_reach", .75, .15, 180), (-.05, "b24_down", .75, .15, 180, .52), (.62, "b24_tug", .75, .15, 180, .30), (.86, "b24_carry", .75, .15, 180, .85)]), look="roomcold", grey=dict(Y=.55), drain=.45, num=b24_num(.95),
       hold=dict(wpair=[(0, b24_LAY), (.50, ("Y", "hangR", GRIP), .14)], sphone=[(0, b24_PH)]), phone=[(0, "0")], fingers=dict(Y=("R", [(0, .15), (.40, .2), (.60, 1)])), eyes=dict(Y=[(0, b24_LAY[:3]), (1.15, (-1.85, .30, .55))]), focus="Y", fstop=5.6, fx=[GREYM]),
    sh(word("s42", "And", -.1), "carry", "room", hold((-2.75, -1.40, .50), (-.75, .50, 1.02), 26, "the bin does not have to do anything, he comes to it by himself"),
       dict(Y=[(-1.3, "b24_carry", .75, .15, 180), (-1.2, "b24_carry", *BINAT, 2.80), (1.60, "b24_rim", *BINAT, .65)]), gait=dict(Y="heavy"), look="roomcold", grey=dict(Y=.5), drain=.40, hold=SHOES, fingers=dict(Y=("R", 1)), num=b24_num(.95), eyes=dict(Y=[(0, (-1.85, .30, .45))]), focus="Y", fstop=5.6, fx=[GREYM]),
    sh(sec(382.6), "again0", "room", push((-3.90, -3.30, .75), (-.85, .60, 3.05), 25, "we know this picture, but now we stand on the other side and come down to him", to=((-3.20, -2.70, .95), (-1.05, .45, 1.95), 28), t=(.10, 1.)),
       dict(Y=[(-1, "b24_rim", *BINAT), (-.15, "b5_over", *BINAT, .7), (b24_BURST, "e_flinch", *BINAT, .22), (b24_BURST + .45, "b5_sag", *BINAT, .75)], S=[(-1, "b4_loom", *b1_SH), (b24_BURST - .1, "b1_over", *b1_SH, 1.3)]),
       look=("roomgold", "roomcold", b24_BURST + .1, b24_BURST + 1.2), scale=dict(S=1.45), grey=dict(Y=.45), drain=.15, count=dict(at=(-.62, 1.35, 4.62), size=2.05, burst=b24_BURST, dim=.68), gold=[(0, .8), (b24_BURST, .8), (b24_BURST + .8, 0)], hold=SHOES, fingers=dict(Y=("R", 1)), smile=dict(S=.2), eyes=dict(S=[(0, "Y")]), focus="Y", fstop=5.6,
       fx=[dict(k="goldfall", t=.3, n=70, at=(-.9, .6, 0), box=(2.6, 1.2, 4.2)), b1_RAIN, MOTES], shadowres=.7),
]
