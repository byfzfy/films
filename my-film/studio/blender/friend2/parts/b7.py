"""Part b7: the scenes hook, hand. Everything in ../shots.py can be used here as it is. New names begin with b7_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *

# the part program lifts the hips of standing poses by .04: they are written .04 lower here
b7_FEET = A.APART
b7_EL = [(-.9, .4, .1), (-.7, .7, -.3)]                 # hook: the left elbow stays behind him
b7_OE = [(-.2, .8, -.2), (-.5, -.6, .4)]                # hand: elbows out, as in the plan
b7_OF = [(.06, .15, 0), (-.16, -.15, 0)]
b7_G = (.30, -.62, 168)                                 # Gold sits here: far enough away for a long arm
b7_GE = [(-.8, .5, .1), (-.15, -.2, -1.)]               # hand: Gold's elbow hangs under the arm, so it reads as one long line from above
b7_low = A.LOW.update({"b7_sit", "b7_lift", "b7_reach", "b7_reach2"})
POSES = dict(
    # hook: lift over the hook, set down on the beat, let go, look up
    b7_bring=P(hip=(0, .01, .87), lean=.10, curl=.2, nod=.40, yaw=.45, hands=[(.25, .31, .97), (.04, -.24, .80)], feet=b7_FEET, el=b7_EL, **CALM),
    b7_over=P(hip=(.0, -.02, .875), lean=.07, curl=.2, nod=.42, yaw=.52, side=-.03, hands=[(.15, .26, 1.07), (.04, -.24, .81)], feet=b7_FEET, el=b7_EL, **CALM),
    b7_on=P(hip=(-.01, -.01, .86), lean=.12, curl=.3, nod=.45, yaw=.55, hands=[(.12, .24, .955), (.04, -.24, .80)], feet=b7_FEET, el=b7_EL, **CALM),
    b7_let=P(hip=(0, .02, .875), lean=.02, nod=.06, yaw=.34, hands=[(.20, .40, .90), (.04, -.24, .80)], feet=b7_FEET, el=b7_EL, brow=.18, wide=.95),
    # hand: Blue
    b7_off0=P(hip=(-.12, 0, .82), lean=.90, curl=.3, nod=-.50, hands=[(.38, .20, .80), (.16, -.44, .85)], el=b7_OE, feet=b7_OF, brow=.45, wide=.95),
    b7_off1=P(hip=(-.11, .01, .815), lean=.95, curl=.3, nod=-.55, hands=[(.52, .12, .82), (.17, -.45, .86)], el=b7_OE, feet=b7_OF, brow=.45, wide=.95),
    b7_off2=P(hip=(-.09, 0, .805), lean=1.0, curl=.3, nod=-.58, hands=[(.57, .11, .80), (.18, -.46, .86)], el=b7_OE, feet=b7_OF, brow=.42, wide=.92),
    # hand: Gold, on the ground, back to us
    b7_sit=P(hip=(-.05, 0, .15), feet=[(.46, .20, 0), (.34, -.20, 0)], hands=[(-.16, .30, .05), (.24, -.18, .40)], el=b7_GE, lean=-.04, curl=.6, nod=-.15, brow=.45, wide=1.05),
    b7_lift=P(hip=(-.05, 0, .15), feet=[(.46, .20, 0), (.34, -.20, 0)], hands=[(-.16, .30, .05), (.25, -.21, .47)], el=b7_GE, lean=-.08, curl=.4, nod=-.25, brow=.45, wide=1.1),
    b7_reach=P(hip=(-.04, 0, .15), feet=[(.46, .20, 0), (.34, -.20, 0)], hands=[(-.16, .30, .05), (.31, -.15, .56)], el=b7_GE, lean=.02, curl=.1, nod=-.30, brow=.35, wide=1.1),
    b7_reach2=P(hip=(-.03, 0, .15), feet=[(.46, .20, 0), (.34, -.20, 0)], hands=[(-.16, .30, .05), (.335, -.145, .58)], el=b7_GE, lean=.05, curl=.1, nod=-.33, brow=.30, wide=1.1))
BUSY = {"b7_bring", "b7_over", "b7_on", "b7_let", "b7_off0", "b7_off1", "b7_off2", "b7_sit", "b7_lift", "b7_reach", "b7_reach2"}

SHOTS = [
    sh(T["hook"], "hook", "ledge", hold((-.22, -2.60, 1.16), (-.74, -.52, 1.07), 37, "the empty hook gets its lamp back"),
       dict(B=[(0, "b7_bring", *BHOOK), (.01, "b7_over", *BHOOK, .32), (.34, "b7_on", *BHOOK, .22), (.64, "b7_let", *BHOOK, .40)]), knife=(.25, -.1, -1, 0, -1, 0), hold={"beacon": [(0, ("B", "hangL"))]}, lit={"beacon": .55}, onhook=.573,
       mouth={"B": [(0, (.1, 0)), (.60, (.15, 0)), (.90, (.6, 0))]}, fingers=[F("B", "R", "knife"), F("B", "L", "lamp", [(0, 1.), (.573, 1.), (.66, 0.)])], fx=[SNSOFT]),
    # Blue's hand is there on the first beat and waits. Gold lifts his, stops, then reaches; both are still coming nearer when the film begins again
    sh(T["hand"], "hand", "ledge", push(add(CLOOP[0], (0, 0, .12)), add(CLOOP[1], (0, 0, .18)), 18, "back to the place of the camera in the first picture", to=CLOOP, hand=.12),
       dict(B=[(0, "b7_off0", *BEND), (.02, "b7_off1", *BEND, .55), (1.25, "b7_off2", *BEND, 1.0)], G=[(0, "b7_sit", *b7_G), (.50, "b7_lift", *b7_G, .45), (1.10, "b7_reach", *b7_G, .65), (1.75, "b7_reach2", *b7_G, .55)]),
       knife=(-.2, -1, -.15, -1, 0, 0), hold={"beacon": [(0, ("B", "hangL"))]}, onhook=-5., lit=LIT, mouth={"B": [(0, (.35, 0)), (1.6, (.6, 0))], "G": [(0, (.1, .1)), (1.2, (.6, .2))]}, fingers=[F("B", "R", "knife"), F("B", "L", "hand", .16), F("G", "R", "hand", [(0, .5), (.9, .4), (1.6, .16)])], fx=[SNSOFT], fstop=9.),
]
