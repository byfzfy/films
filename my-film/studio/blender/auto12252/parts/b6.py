"""Part b6: the scenes laugh, hang, open2, rebound. Everything in ../shots.py can be used here as it is. New names begin with b6_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # Red, turned to us: head back and belly out, then he folds over, one hand on his belly, the far one points at Gold, so his face stays free
    b6_ha=P(hip=(.03, 0, .90), lean=-.36, curl=-.6, nod=-.25, hands=sym(.17, .16, 1.04), feet=WIDE_, brow=.8),
    b6_point=P(hip=(-.12, 0, .81), lean=.32, curl=.4, nod=-.20, hands=[(.27, .13, .98), (.50, -.52, 1.30)], feet=WIDE_, brow=.6),
    b6_point2=P(hip=(-.14, 0, .75), lean=.50, curl=.6, nod=-.30, hands=[(.31, .13, .88), (.54, -.52, 1.16)], feet=WIDE_, brow=.7),
    # Gold: the throwing hands are still up, sink, and he turns away
    b6_stare=P(hip=(-.02, 0, .905), lean=-.06, hands=[(.14, .30, 1.20), (.36, -.29, 1.36)], feet=AP, nod=-.18, brow=1.1, wide=1.2),
    b6_sink=P(hip=(-.04, 0, .89), lean=.10, curl=.7, hands=[(.10, .22, .86), (.14, -.24, .88)], feet=AP, nod=.0, brow=1.),
    b6_away=P(hip=(-.04, 0, .885), lean=.15, curl=1., hands=sym(.08, .18, .79), nod=.14, brow=1.1),
    b6_want=P(hip=(.02, 0, .90), lean=.10, curl=.8, hands=sym(.10, .18, .80), nod=.05, brow=.9),
    # Blue in the air and landing
    b6_down=P(hip=(-.02, 0, .92), lean=.12, hands=sym(.47, .165, 1.55), feet=[(.06, .12, .06), (-.14, -.12, .16)], toe=(.5, .6), nod=-.10, brow=-.5),
    b6_land=P(hip=(-.14, 0, .62), lean=.46, hands=sym(.40, .165, .92), feet=WIDE_, nod=-.35, brow=-.4),
    b6_look=P(hip=(-.04, 0, .84), lean=.12, hands=sym(.32, .165, 1.10), feet=WIDE_, nod=-.10, brow=-.3))
b6_on = (A.AIRY.update({"b6_down"}), A.FAST.update({"b6_ha", "b6_point", "b6_point2", "b6_land"}))
b6_R = (2.0, -.95, 224)                                       # where Red stood when the ball flew over him
b6_fall = [(0, .50), *[(round(.04 + .04 * i, 2), round(.50 - 4.9 * (.04 * i) ** 2, 4)) for i in range(1, 8)], (.36, 0.)]   # Blue falls as fast as a body falls
SHOTS = [
    sh(beat(31), "laugh", "final", hold((1.12, -3.95, .98), (1.80, -.95, 1.08), 36, "low and still: he enjoys it with the whole body"),
       dict(R=[(-1, "r_laugh", *b6_R), (-.04, "b6_ha", *b6_R, .12), (.12, "r_laugh", *b6_R, .10), (.24, "b6_point", *b6_R, .16), (.42, "b6_point2", *b6_R, .10), (.54, "b6_point", *b6_R, .10), (.65, "b6_point2", *b6_R, .10)]),
       fingers=[dict(who="R", hand="R", on=None, k=[[(.22, .4), (.36, 0.)], .95, .95, .95])], mouth=dict(R=[(0, (1., 1.)), (.12, (1., .55)), (.24, (1., 1.)), (.40, (1., .6)), (.50, (1., 1.)), (.60, (1., .6)), (.70, (1., 1.))]), eyes=dict(R=[(-1, (.9, -2.4, 2.1)), (.20, (.7, -2.3, 1.5))]), focus="R", fstop=4., fx=[MIST]),
    sh(bar(8), "hang", "final", push((-.95, -1.35, 1.28), (1.35, -.23, 2.02), 23, "time stands still: the ball stays up there and he turns away from it to us", by=.07),
       dict(G=[(-1, "b6_stare", *MISS), (.05, "b6_sink", *MISS, .34), (.34, "b6_away", MISS[0], MISS[1], -95, .46)]), slow=[(0, 1.43, .6)], eyes=dict(G=[(-1, (5.9, 0, 4.3)), (.32, (-6, -1.1, 1.15))]),
       ball=[(-1, (5.88, 0, 4.33)), (0, (5.92, 0, 4.37), 2.)], ballspin=[(0, 0), (2, -.2)], focus=[(0, (5.9, 0, 4.35)), (.45, (5.9, 0, 4.35)), (.85, "G")], fstop=4., fx=[MIST, dict(k="drift", n=34, sp=.05)]),
    sh(beat(34), "open2", "final", push((-2.55, -1.53, 1.55), (-6.45, 3.92, 1.45), 38, "over his shoulder: the way out is open, and it comes nearer", by=.05),
       dict(G=[(-1, "b6_away", -3.60, -.60, 117), (.12, "b6_want", -3.67, -.47, 117, .50)]), eyes=dict(G=[(-1, (-6, 4.2, 1.3))]), focus=(-6, 4.2, 1.2), fstop=5., fx=[MIST], without=("crowd_down", "crowd_up", "stands")),   # what he sees: nobody, only the dark street. He stands nearer to the gate than at the miss, so that one looks through it
    sh(beat(35), "rebound", "final", travel([(0, (4.50, -1.75, 2.12), (5.42, 0, 2.38), 42), (.12, (4.50, -1.75, 2.10), (5.42, 0, 2.34), 42), (.62, (4.25, -2.35, 1.28), (5.02, 0, 1.20), 36), (1, (4.22, -2.40, 1.26), (4.98, 0, 1.22), 36)], "the clap brings time and sound back, and we fall with him", hand=0),
       dict(B=[(-1, "b_high", 5.55, 0, 180), (.03, "b6_down", 5.38, 0, 182, .20), (.27, "b6_land", 5.26, 0, 186, .10), (.46, "b6_look", 5.26, 0, 190, .22)]), z=dict(B=b6_fall), ball=[(-1, ("B", "both"))], fingers=F("B"), eyes=dict(B=[(-1, (5.3, 0, 3.0)), (.14, (4.6, -.2, 1.6)), (.36, (1.4, -.8, 1.5))]),
       hit=[0., .36], hitk=.5, fx=[dict(k="drops", t=.36, at=(5.2, 0, 0), n=16, size=.7), MIST], focus="B", fstop=5.6, cheer=.2),
]
