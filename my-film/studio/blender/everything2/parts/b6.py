"""Part b6: the scenes nerves, fridge, late, mark, hides. Everything in ../shots.py can be used here as it is. New names begin with b6_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b6_SIT = dict(hip=(0, 0, .56), feet=A.SEAT)
b6_HANG = [(-.95, .25, -.3), (-.2, .8, -1.)]                                                         # left elbow behind, right elbow straight down: with the forearm across the body the palm looks up
b6_POSES = dict(
    # nerves: she reads, he lifts
    b6_r0=P(**b6_SIT, lean=.14, curl=.5, nod=.34, hands=two((.50, .33, 1.02), (.50, -.33, 1.02))),
    b6_r1=P(**b6_SIT, lean=.20, curl=.6, nod=.46, hands=two((.50, .33, 1.02), (.50, -.33, 1.02))),
    b6_hug=P(hip=(-.16, 0, .66), lean=.80, curl=.3, nod=-.15, hands=sym(.42, .22, .62), feet=A.APART),
    b6_hug2=P(hip=(-.18, 0, .58), lean=.88, curl=.5, nod=-.10, hands=sym(.42, .22, .54), feet=A.APART),
    b6_heave=P(hip=(-.08, 0, .84), lean=.12, nod=-.20, hands=sym(.40, .23, 1.22), feet=A.APART),
    b6_dip=P(hip=(-.03, 0, .84), lean=.02, nod=.05, hands=sym(.04, .24, 1.84), feet=A.APART),
    # fridge
    b6_f0=P(lean=-.02, nod=-.05, hands=sym(.04, .24, 1.90), feet=A.APART),
    b6_f1=P(hip=(0, .025, .91), lean=.0, side=.03, nod=.02, hands=two((.06, .26, 1.89), (.06, -.22, 1.89)), feet=A.APART),
    b6_flook=P(hip=(0, 0, .92), lean=.02, nod=.38, hands=sym(.05, .24, 1.89), feet=A.APART),              # who is knocking at my foot?
    b6_ffoot=P(hip=(0, .06, .92), lean=-.02, side=.05, nod=.30, hands=two((.05, .27, 1.89), (.05, -.21, 1.89)), feet=two((.02, .13, 0), (.10, -.19, .30))),
    b6_sw0=P(lean=.20, curl=.6, nod=.26, hands=two((.30, .12, 1.20), (.40, -.06, .92)), feet=A.STEP),
    b6_sw1=P(lean=.26, curl=.6, nod=.28, hands=two((.41, .10, 1.19), (.51, -.08, .91)), feet=A.STEP),
    b6_tap=P(lean=.30, curl=.5, nod=.24, hands=two((.50, .10, 1.19), (.60, -.08, .91)), feet=A.STEP),
    b6_under=P(hip=(.04, 0, .89), lean=.34, curl=.6, nod=.30, hands=two((.60, .10, 1.18), (.70, -.08, .90)), feet=A.STEP),
    # late
    b6_flex=P(lean=-.06, curl=-.3, nod=.05, hands=two((.05, .19, .80), (.44, -.17, 1.46)), el=[(-.95, .25, -.3), (.5, .2, -.9)], feet=A.APART),
    b6_flex2=P(lean=-.10, curl=-.5, nod=.0, hands=two((.05, .19, .80), (.40, -.17, 1.50)), el=[(-.95, .25, -.3), (.5, .2, -.9)], feet=A.APART),
    b6_seearm=P(lean=.06, curl=.5, nod=.42, yaw=-.45, hands=two((.05, .19, .80), (.44, -.16, 1.26)), el=[(-.95, .25, -.3), (.4, .2, -.9)], feet=A.APART),
    b6_seearm2=P(lean=.08, curl=.6, nod=.48, yaw=-.45, hands=two((.22, .0, 1.16), (.43, -.17, 1.23)), el=[(-.6, .6, -.4), (.4, .2, -.9)], feet=A.APART),
    b6_pinch=P(al=(1.22, 1), lean=.12, curl=.2, nod=.24, hands=two((.58, .20, 1.36), (.20, -.20, .98)), feet=A.APART),
    b6_no0=P(lean=.02, nod=.12, yaw=.38, hands=two((.33, .12, 1.03), (.35, -.08, 1.08)), feet=A.APART),
    b6_no1=P(lean=.02, nod=.12, yaw=-.38, hands=two((.33, .12, 1.03), (.35, -.08, 1.08)), feet=A.APART),
    b6_n0=P(lean=.06, curl=.4, nod=.42, hands=two((.33, .12, 1.03), (.36, -.05, 1.10)), feet=A.APART),
    b6_n1=P(lean=.07, curl=.4, nod=.45, hands=two((.33, .12, 1.03), (.33, -.11, 1.08)), feet=A.APART),
    # mark, hides
    b6_palm=P(lean=.03, curl=.2, nod=.34, yaw=.85, tw=-.25, hands=two((-.02, .24, .80), (.21, .24, 1.04)), el=[(-.95, .25, -.3), (-.2, .8, -1.)], feet=A.APART),
    b6_palm2=P(lean=.04, curl=.2, nod=.37, yaw=.85, tw=-.25, hands=two((-.02, .24, .80), (.20, .22, 1.065)), el=[(-.95, .25, -.3), (-.2, .8, -1.)], feet=A.APART),
    b6_trace=P(wr=(None, (0, 0, -.9)), lean=.18, curl=.4, nod=.42, hands=two((.12, .22, .86), (.56, .04, 1.22)), feet=A.APART),
    b6_pull=P(hip=(-.03, 0, .90), lean=-.04, nod=.05, yaw=.35, hands=two((.08, .20, .84), (.18, -.14, 1.06)), el=b6_HANG, feet=A.APART),
    b6_hide=P(lean=-.03, nod=.0, yaw=.45, hands=two((.05, .19, .80), (-.22, -.08, .94)), el=[(-.95, .25, -.3), (-.5, .9, 0)], feet=A.APART),
    b6_hidey=P(lean=-.01, nod=.14, yaw=.45, tilt=.10, hands=two((.24, .30, 1.00), (-.22, -.06, .95)), el=[(-.95, .25, -.3), (-.5, .9, 0)], feet=A.APART),          # it is nothing: the left hand waves it away
    b6_ask=P(lean=.04, nod=-.05, hands=two((.12, .22, .86), (.30, -.10, 1.06)), feet=A.APART),
    b6_alone=P(lean=.05, curl=.5, nod=.46, yaw=.15, tw=-.25, hands=two((-.02, .22, .80), (.27, .17, 1.08)), el=b6_HANG, feet=A.APART),
    b6_alone2=P(lean=.08, curl=.6, nod=.52, yaw=.15, tw=-.25, hands=two((-.02, .22, .81), (.26, .16, 1.13)), el=b6_HANG, feet=A.APART),
    b6_check=P(lean=.02, curl=.3, nod=.10, yaw=.95, tw=-.15, hands=two((.02, .22, .82), (.20, .12, 1.02)), el=b6_HANG, feet=A.APART),                     # is she looking?
    b6_hold=P(lean=.09, curl=.7, nod=.54, yaw=.15, tw=-.25, hands=two((.24, .24, 1.00), (.27, .15, 1.11)), el=b6_HANG, feet=A.APART))                     # the left hand comes under it
b6_two = lambda a, b, d: ("loop", d, [(0, b6_POSES[a], "s"), (d / 2, b6_POSES[b], "s"), (d, b6_POSES[a], "s")])       # there and back again. Loops, not many keys: every key of a standing person makes the engine three times slower
b6_CLIPS = dict(b6_read=b6_two("b6_r0", "b6_r1", 1.5), b6_note=b6_two("b6_n0", "b6_n1", .46), b6_no=b6_two("b6_no0", "b6_no1", .48), b6_shiver=b6_two("b6_palm", "b6_palm2", .20), b6_strong=b6_two("b6_flex", "b6_flex2", .66), b6_sweep=b6_two("b6_sw0", "b6_sw1", .90), b6_below=b6_two("b6_sw1", "b6_under", .76), b6_watch=b6_two("b6_alone", "b6_alone2", 1.6),
    b6_taps=("once", .72, [(0, b6_POSES["b6_sw0"], "s"), (.14, b6_POSES["b6_tap"], "s"), (.32, b6_POSES["b6_sw1"], "s"), (.48, b6_POSES["b6_tap"], "s"), (.72, b6_POSES["b6_sw1"], "s")]))
b6_reg = [A.POSES.update(b6_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b6_CLIPS.items()}), A.CLIPS.update(b6_CLIPS), SMO.BUSY.update({*b6_POSES, *b6_CLIPS})]
b6_BOOK = TR((.10, 0, .10)) @ RY(-.62)
b6_BROOM = TR((.04, 0, -.27)) @ RY(-.35)
b6_YK, b6_JK = (-.36, .10, -95), (.24, .08, 180)                                                     # where the two stand at the window in mark and hides
b6_LINE = [(-.062, -.008, .802), (-.074, -.002, .803), (-.086, .005, .804), (-.098, .012, .805), (-.110, .020, .806)]   # the way of her wrist while the finger goes along the line
SHOTS = [
    sh(word("s12", None, -.1), "nerves", "kitchen", rack((-.55, -.90, 1.18), (-2.55, .76, 1.05), 60, "in front she reads how it works, behind her it happens", 2.5, 3.45, 2.45, .45),
       dict(JK=[st("b6_read", *SEATL)],
            YK=[st("stand", -2.80, 1.72, 180), (.45, "b6_hug", -2.80, 1.72, 180, .50), (1.10, "b6_hug2", -2.80, 1.72, 180, .28), (1.42, "b6_heave", -2.80, 1.72, 180, .42), (1.88, "k_fridge", -2.80, 1.72, 180, .42), (2.38, "b6_dip", -2.80, 1.72, 180, .18), (2.62, "b6_f0", -2.80, 1.72, 180, .35), (3.1, "b6_f1", -2.80, 1.72, 180, .5)]),
       look="kitmorn", z=dict(JK=ZKJ), without=("fridge",), hold=dict(book=[(0, ("JK", "both", b6_BOOK))]),
       lay=dict(fridge=[(0, (-3.45, 1.80, 0)), (1.42, (-3.45, 1.80, 0)), (1.86, (-3.46, 1.77, .62)), (2.02, (-3.46, 1.76, .84)), (2.14, (-3.40, 1.75, 1.10)), (2.24, (-3.20, 1.74, 1.30)), (2.40, (-2.83, 1.72, 1.31)), (2.54, (-2.83, 1.72, 1.255)), (2.92, (-2.83, 1.72, 1.29)), (3.6, (-2.84, 1.72, 1.285))]), fstop=1.4),
    sh(word("s12", "The", -.1), "fridge", "kitchen", push((-.02, -4.2, 1.20), (.22, -.35, 1.40), 44, "the smallest arms in the house and the heaviest thing", by=.07),
       dict(YK=[st("b6_f0", -.15, -.35, 0), (.05, "b6_f1", -.15, -.35, 0, .75), (.85, "b6_f0", -.15, -.35, 0, .70), (1.80, "b6_flook", -.15, -.35, 0, .28), (2.32, "b6_ffoot", -.15, -.35, 0, .32)],
            G=[st("b6_sweep", 1.0, -.45, 180), (1.52, "b6_taps", 1.0, -.45, 180, .15), (2.45, "b6_below", 1.0, -.45, 180, .20)]),
       look="kitmorn", without=("fridge",), hold=dict(fridge=[(0, ("YK", "both", TR((0, 0, .06))))], broom=[(0, ("G", "both", b6_BROOM))])),
    sh(word("s13", None, -.1), "late", "kitchen", push((.02, -2.30, 1.06), (-.04, -.34, .93), 66, "she looks for a muscle and finds none", by=.07),
       dict(YK=[st("b6_strong", -.40, -.30, -12), (1.35, "b6_seearm", -.40, -.30, -12, .45), (2.15, "b6_seearm2", -.40, -.30, -12, .45), (2.85, "b6_seearm", -.40, -.30, -12, .5)],
            JK=[st("b6_pinch", .25, -.30, 180), (1.10, "b6_n0", .40, -.30, 180, .42), (1.55, "b6_no", .40, -.30, 180, .20), (2.30, "b6_note", .40, -.30, 180, .28)]),
       look="kitmorn", cling=dict(JK=[(-1, .30, "L", (-.27, -.45, .85)), (.42, 1.02, "L", (-.285, -.44, .865))]),
       hold=dict(nbclosed=[(0, ("JK", "hangR", RX(.3))), (1.34, AWAY)], nbblank=[(0, AWAY), (1.34, ("JK", "both", NB))], pencil=[(0, AWAY), (1.34, ("JK", "R", PENCIL))]), size=dict(nbclosed=KID, nbblank=KID)),
    sh(word("s14", None, -.1), "mark", "kitchen", push((-.05, -.95, 1.56), (-.12, .04, .80), 58, "the one mark that stays", to=((-.12, -.46, 1.46), (-.15, -.02, .74), 84), t=(.0, .50)),
       dict(YK=[st("b6_palm", *b6_YK), (2.92, "b6_shiver", *b6_YK, .06), (3.30, "b6_palm", *b6_YK, .15)], JK=[st("b6_trace", *b6_JK)]),
       look="kitthin", cling=dict(JK=[(-1, .80, "R", b6_LINE[0]), (1.05, 1.35, "R", b6_LINE[1]), (1.55, 1.85, "R", b6_LINE[2]), (2.05, 2.35, "R", b6_LINE[3]), (2.55, 9, "R", b6_LINE[4])]),
       ache=[(0, .22), (2.7, .25), (3.05, .75), (3.5, .4)], fingers=dict(YK="open", JK="open"), hold=dict(nbclosed=[(0, ("JK", "hangL", RX(.3)))]), size=dict(nbclosed=KID)),
    sh(word("s14", "You", -.1), "hides", "kitchen", push((-.02, -2.30, 1.30), (0, .08, .80), 60, "he hides it from her and shows it to us", to=((-.08, -1.28, 1.66), (-.06, .05, .84), 60), t=(.30, .75)),
       dict(YK=[st("b6_palm", *b6_YK), (.18, "b6_pull", *b6_YK, .20), (.38, "b6_hide", *b6_YK, .34), (.80, "b6_hidey", *b6_YK, .28), (1.25, "b6_hide", *b6_YK, .30), (1.85, "b6_watch", *b6_YK, .50), (3.45, "b6_check", *b6_YK, .32), (4.05, "b6_hold", *b6_YK, .45), (4.85, "b6_alone2", *b6_YK, .6)],
            JK=[st("b6_trace", *b6_JK), (.25, "b6_ask", *b6_JK, .30), (1.05, "b6_note", .42, .10, 15, .60)]),
       look="kitthin", cling=dict(JK=[(-1, .22, "R", b6_LINE[4])]), ache=[(0, .2), (.3, .05), (1.8, .1), (2.4, .7), (2.9, .35), (3.3, .75), (4.0, .4), (4.8, .7)], fingers=dict(YK=[(0, "open"), (.28, "grip"), (1.98, "open")], JK=[(0, "open"), (1.3, "grip")]),
       hold=dict(nbclosed=[(0, ("JK", "hangL", RX(.3))), (1.34, AWAY)], nbblank=[(0, AWAY), (1.34, ("JK", "both", NB))], pencil=[(0, AWAY), (1.34, ("JK", "R", PENCIL))]), size=dict(nbclosed=KID, nbblank=KID)),
]
