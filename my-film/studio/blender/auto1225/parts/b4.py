"""Part b4: the scenes hear, think, climb, steptwo. Everything in ../shots.py can be used here as it is. New names begin with b4_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b4_FEET = [(-.16, .13, 0), (.12, -.13, 0)]     # turned by about 36 degrees both shoes stand one behind the other on step 1 and none goes into the stone of step 2
POSES = dict(
    # ---- You on step 1: still catching the slip, then his voice, then the weight of it
    b4_catch=P(hip=(0, 0, .82), lean=.14, yaw=-.65, nod=.14, lx=-.7, lz=-.3, feet=b4_FEET, hands=[(.18, .46, .96), (.14, -.46, .96)]),
    b4_flinch=P(hip=(-.02, 0, .91), lean=-.07, yaw=-.90, nod=-.04, lx=-1., lz=-.5, feet=b4_FEET, hands=[(.18, .46, 1.02), (.14, -.46, 1.02)]),
    b4_heard=P(hip=(0, 0, .89), lean=.03, yaw=-1.34, nod=.20, lx=-1., lz=-.7, feet=b4_FEET, hands=[(.04, .36, .73), (.04, -.36, .73)]),
    b4_heavy=P(hip=(0, 0, .85), lean=.12, side=-.03, yaw=-1.34, nod=.34, lx=-.9, lz=-.8, feet=b4_FEET, hands=[(.08, .35, .65), (.08, -.35, .65)]),
    b4_stay=P(hip=(0, 0, .88), lean=.08, yaw=-1.25, nod=.22, lx=-.9, lz=-.7, feet=b4_FEET, hands=[(.06, .36, .70), (.26, -.62, 1.08)]),
    b4_go=P(hip=(.02, 0, .88), lean=.08, nod=-.06, hands=[(.06, .36, .72), (.06, -.36, .72)]),
    b4_gaze=P(hip=(0, 0, .92), lean=-.03, nod=-.32, hands=[(.02, .36, .76), (.02, -.36, .76)]),
    b4_coil=P(hip=(-.03, 0, .77), lean=.30, nod=-.16, hands=[(-.18, .38, .88), (.24, -.38, .98)]),
    # the left arm goes forward with the right leg
    b4_drive=P(hip=(.10, 0, .89), lean=.24, nod=-.14, hands=[(.30, .37, 1.04), (-.18, -.38, .86)], feet=[(-.04, .15, 0), (.44, -.15, .20)]),
    b4_drive2=P(hip=(.18, 0, .91), lean=.30, nod=-.16, hands=[(.34, .37, 1.08), (-.20, -.38, .88)], feet=[(-.04, .15, 0), (.46, -.15, .16)]),
    b4_stamp=P(hip=(.20, 0, .84), lean=.32, nod=-.10, hands=[(.26, .37, 1.00), (-.18, -.38, .86)], feet=[(-.04, .15, 0), (.44, -.15, 0)]),
    # x -.09 on step 2 is exactly the spot where the shoe of b4_stamp came down: it stays planted
    b4_on2=P(hip=(-.04, 0, .90), lean=.14, nod=-.16, hands=[(.02, .37, .88), (.18, -.38, .94)], feet=[(-.02, .15, 0), (-.09, -.15, 0)]),
    b4_on3=P(hip=(-.06, 0, .79), lean=.40, nod=-.22, hands=[(-.18, .38, .88), (.26, -.38, 1.00)], feet=[(-.02, .15, 0), (-.09, -.15, 0)]),
    # ---- the brother calls with his whole left arm, beside his face, never over it
    b4_call1=P(hip=(.05, 0, .89), lean=.12, hands=[(.66, .48, 1.44), (.35, -.20, 1.15)], nod=-.24, open=1.),
    b4_call2=P(hip=(.03, 0, .86), lean=.18, hands=[(.70, .52, 1.20), (.35, -.20, 1.13)], nod=-.16, open=1.))
SHOTS = [
    sh(("s5", "shouts", .10), "hear", look((2.20, -.8, 2.42), 6, 3.4, 52, "his voice reaches you, we wait for your face", up=.12, by=.10), dict(You=[(0, "b4_catch", X(1), YY, -30), (.16, "b4_flinch", X(1), YY, -32, .16), (.40, "b4_heard", X(1), YY, -37, .34), (.95, "b4_heavy", X(1), YY, -37, .50)]), W(sea(1)), wet=sea(2), face=dict(You=[(0, "shocked"), (.34, "worried"), (1.0, "sad")]), cheat=False, focus="You"),
    sh(("s6", "He", -.05), "think", look((1.855, -1.10, 2.10), 32, 4.4, 40, "both in one picture: you read him wrong", up=.55, by=.04), dict(You=[(0, "b4_heavy", X(1), YY, -37), (.12, "b4_stay", X(1), YY, -36, .28), (.98, "b4_go", X(1), YY, -14, .36)], Bro=bro((.22, "b4_call1", .22), (.55, "b4_call2", .20), (.88, "b4_call1", .22), (1.18, "b4_call2", .20), pose="shoutL")), W(sea(1)), wet=sea(2), gest=dict(You=[(.16, "shake")]), face=dict(You=[(0, "sad"), (1.10, "determined")], Bro="shocked"), eyes=dict(Bro=[(0, "You")]), cheat=False, focus="You", fstop=9),
    sh(("s6", "So", -.05), "climb", pull(frm((1.89, -1.03, 2.02), 28, 4.5, -.75), (1.89, -1.03, 2.02), 34, "we go up with you and he gets smaller", by=.12), dict(You=[(0, "b4_go", X(1), YY, -14), (.08, "b4_gaze", X(1), YY, -8, .28), (.44, "b4_coil", X(1), YY, -6, .24), (.76, "b4_drive", X(1), YY, -4, .28), (1.08, "b4_drive2", X(1), YY, -4, .50)], Bro=bro((.25, "b4_call1", .22), (.62, "b4_call2", .20), (1.00, "b4_call1", .22), (1.36, "b4_call2", .20), pose="b4_call2")), W(sea(1)), wet=sea(2), face=dict(You="determined", Bro="shocked"), eyes=dict(Bro=[(0, "You")]), focus="You", fstop=9),
    sh(("s7", "Two", -.05), "steptwo", still_((2.70, -.85, 1.60), 24, 2.2, 50, "still and low: the shoe on the stone is the blow", up=.16), dict(You=[(0, "b4_drive2", X(1), YY, -4), (.03, "b4_stamp", X(1), YY, -4, .20), (.42, "b4_on2", X(2), YY, -4, .38), (.84, "b4_on3", X(2), YY, -4, .30)]), W(UP(2, .25), dict(k="debris", t=.25, at=(2.74, -1.14, 1.44), n=16, power=.45, size=.035, dur=.6, cols=["#ffffff", "#bfeef6", "#7fd3e4"])), wet=sea(2), hit=[.25], hitk=.5, look="late", face=dict(You="determined"), focus=(2.74, -.95, 1.45), fstop=5.6),
]
