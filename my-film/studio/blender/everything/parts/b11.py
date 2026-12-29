"""Part b11: the scenes nobird, lampknow, toast, oh. Everything in ../shots.py can be used here as it is. New names begin with b11_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b11_EL = [(-.35, 1., 0)] * 2                                  # elbows out: hands on the hips
b11_X = 8.0                                                   # here he stops above the lamp
b11_DOOR = 11.05                                              # the open door of the standing bus
b11_TOAST = dict(toast=[(0, ("Y", "hangR", TR((.03, -.03, .05)) @ RZ(.85)))])    # broad side to a camera beside him
b11_TOASTF = dict(toast=[(0, ("Y", "hangR", TR((.02, 0, .02))))])                  # broad side to a camera in front of him
b11_in = lambda **k: P_(**{**dict(feet=A.APART), **k})
b11_busy = SMO.BUSY.update({"b11_jog", "b11_atdoor", "b11_step", "b11_munch", "b11_chew", "b11_see", "b11_mine", "b11_huh"})      # these keep their hands
POSES = dict(
    # above the lamp: he brakes, then he looks for something and does not know what
    b11_brake=P_(hip=(-.10, 0, .83), lean=-.10, curl=.3, nod=.10, hands=two((.22, .26, .98), (.20, -.28, 1.00)), feet=A.STEP),
    b11_back=P_(lean=-.03, curl=-.1, tw=-.30, yaw=-1.05, nod=.0, brow=.4, wide=1.2, hands=sym(.02, .16, .98), el=b11_EL, feet=A.APART),
    b11_kerb=P_(hip=(-.07, 0, .87), lean=.40, curl=.5, nod=.16, yaw=.25, brow=.5, wide=1.2, hands=sym(.04, .17, .92), el=b11_EL, feet=A.APART),
    b11_other=P_(lean=-.02, curl=-.1, yaw=.95, nod=-.06, tilt=.05, brow=.6, wide=1.2, hands=sym(.02, .16, .98), el=b11_EL, feet=A.APART),
    b11_huh=P_(hip=(-.02, .03, .90), lean=-.07, curl=.1, side=.06, tilt=.24, yaw=-.10, nod=.0, brow=.8, wide=1.1, hands=sym(.02, .16, .98), el=b11_EL, feet=A.APART),
    # beside the bus
    b11_jog=P_(lean=.05, curl=-.2, nod=-.04, brow=-.2, hands=two((-.06, .22, .98), (.50, -.20, 1.20))),
    b11_atdoor=P_(hip=(.0, 0, .89), lean=.06, curl=.1, nod=-.10, brow=-.2, hands=two((.20, .26, 1.00), (.16, -.44, 1.26)), feet=A.APART),
    b11_step=P_(hip=(.10, .02, .90), lean=.20, curl=.1, nod=-.12, brow=-.3, hands=two((.40, .24, 1.20), (.10, -.50, 1.22)), feet=two((-.10, .10, 0), (.46, -.10, .49)), toe=(.4, 0)),
    # in the bus
    b11_munch=b11_in(lean=.02, curl=.2, nod=.10, brow=-.3, wide=.6, hands=two((.06, .22, .84), (.29, -.09, 1.33))),
    b11_chew=b11_in(lean=.0, curl=.1, nod=.0, tilt=.06, brow=-.1, wide=.9, hands=two((.06, .22, .84), (.32, -.30, 1.16))),
    b11_see=b11_in(lean=.10, curl=.2, nod=.12, tilt=-.10, brow=.8, wide=1.3, hands=two((.06, .22, .84), (.32, -.32, 1.10))),
    b11_mine=b11_in(lean=.04, curl=.4, nod=.16, yaw=-.35, tilt=.14, brow=.9, wide=1.1, hands=two((.06, .22, .84), (.32, -.34, 1.16))))
SHOTS = [
    sh(sec(164.2), "nobird", "hill", push(up(4.1, -3.7, 1.25), up(8.35, .1, 1.05), 52, "far above he notices that something is missing", by=.10),
       dict(Y=[(-.8, "b8_proud", 5.6, 0, 0), (-.7, "b8_proud", b11_X, 0, 0, 1.2), (.52, "b11_brake", b11_X, 0, 0, .22), (.95, "b11_back", b11_X, 0, 0, .50), (1.90, "b11_kerb", b11_X, 0, -105, .60), (2.95, "b11_other", b11_X, 0, -105, .50), (3.75, "b11_huh", b11_X, 0, -105, .45)]),
       look="hillclear", feet=USED, eyes=dict(Y=[(0, None), (1.95, up(7.9, -1.65, .1)), (2.85, None)]), fx=[breath(every=.8), dict(k="leaves", t=0, n=30, at=up(8, .5, .6), box=(5, 2, 1.6)), dict(k="dust", t=.55, at=up(8.15, -.1), size=.3)]),
    sh(word("s18", "The", -.2), "lampknow", "hill", push(up(-2.1, -1.2, 3.05), (.75, .68, 2.75), 42, "the lamp is the only witness, so it gets the picture", by=.07),
       dict(Y=[(-1, "b11_huh", b11_X, 0, -105), (1.05, "ready", b11_X, 0, 0, .45), (1.55, "b8_proud", 14.5, 0, 0, 2.6)]), look="hillclear", feet=USED, focus=(-.80, .95, 2.4), fstop=2.8,
       fx=[dict(k="leaves", t=0, n=36, at=(-.4, .8, 1.9), box=(2.4, .9, 1.6))]),
    sh(sec(172.5), "toast", "busstop", ride("Y", (1.9, -4.1, 1.25), (1.1, 0, 1.15), 32, "the same picture as the evening of the eleven steps, now it is easy", to=((.9, -3.1, 1.25), (.35, .3, 1.18))),
       dict(Y=[(-.85, "b11_jog", 1.1, -.2, 0), (-.8, "b11_jog", b11_DOOR - .1, .15, 0, 4.0), (3.22, "b11_atdoor", b11_DOOR, .48, 80, .50), (3.76, "b11_step", b11_DOOR, .48, 80, .34)]),
       look="busmorn", feet=USED, belt=dict(Y=0), hold=b11_TOAST, size=dict(toast=1.8), smile=dict(Y=.6), gait=dict(Y="run"), eyes=dict(Y=[(0, None), (3.2, (11.05, 1.6, 1.9))]),
       go=dict(bus=[(0, 3.6, 2.1, 0), (2.9, 8.2, 2.1, 0, (0., .6))]), busdoor=[(0, 0), (2.5, 0), (3.1, 1)], fx=[breath(every=.8)]),
    sh(sec(177), "oh", "busstop", push((3.35, 2.05, 1.72), (5.0, 1.95, 1.66), 40, "the child remembers him, that is the whole joke", by=.10),
       dict(Y=[(-1, "b11_munch", 5.75, 1.45, 180), (.25, "b11_chew", 5.75, 1.45, 180, .35), (.75, "b11_munch", 5.75, 1.45, 180, .30), (1.55, "b11_see", 5.75, 1.45, 180, .30), (2.45, "b11_mine", 5.75, 1.45, 180, .45)]), look="busmorn", z=dict(Y=.48), noblob=1,
       eyes=dict(Y=[(0, (3.4, 1.0, 1.9)), (1.45, (4.6, 2.4, 1.6)), (2.45, (5.42, 1.79, 1.70)), (3.05, (4.6, 2.4, 1.6)), (3.45, (5.42, 1.79, 1.70))]), hold=b11_TOASTF, size=dict(toast=1.35), go=dict(bus=[(0, 8.2, 2.1, 0)]), kid=[(0, 0), (.95, 0), (1.25, 1)], focus=(5.0, 2.0, 1.6), fstop=8.),
]
