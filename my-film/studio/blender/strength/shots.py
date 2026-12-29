"""Shot list of "What If You Had Superhuman Strength but Your Bones Stayed Normal?".  Times inside a shot are seconds from its first frame.
sh(at, key, set, look, cam, act, **extra)   at = 0 or (segment, word it starts on, offset)   cam = [(progress 0..1, position, target, lens, roll)]
act = {actor: [(t, pose, x, y, facing deg[, transition])]}; facing 0 = right (toward the car), 180 = left, -90 = to the camera.
The car: back wheel at x = 2.35, front bumper at x = 0, width y -.66 .. .66.  Camera in front (-y), a little to the left."""
import math
from storykit import P, PO, sym
import motion
HP = {}; TEAR = set()
def poses():
    N = dict(
     # holding the car over the head (grip "under")
     liftup=P(hands=sym(.22, .27, 1.80), feet=sym(0, .22, 0), hip=(0, 0, .86), lean=-.04, nod=-.2, brow=-.6, smile=1, wide=1.1),
     liftshk=P(hands=sym(.22, .27, 1.78), feet=sym(0, .24, 0), hip=(-.02, 0, .82), lean=-.06, nod=-.25, brow=1.1, wide=1.25, smile=1, open=.2),
     # the first picture: both hands on the front of the bumper, arms nearly straight, the chest leans back so the face stays clear of the headlight
     # used with grab weight .8: a fifth of these hand points pulls the fists out of the metal, onto its surface, and the near one toward us
     holdup=P(hands=[(.32, .20, 1.30), (.14, -.78, 1.36)], feet=[(.12, .22, 0), (-.18, -.22, 0)], hip=(.02, 0, .86), lean=-.20, nod=-.06, brow=-.6, smile=1, wide=1.05),
     holdshk=P(hands=[(.32, .20, 1.27), (.14, -.78, 1.33)], feet=[(.12, .22, 0), (-.18, -.22, 0)], hip=(.01, 0, .83), lean=-.22, nod=-.14, brow=1.1, wide=1.2, smile=1, open=.2),
     # scene 2 goes on from there: the far fist stays exactly where it was on the bumper, the near one lets go and flexes beside the head (he steps back a little and turns 62 degrees to us)
     onerel=P(hands=[(.32, .20, 1.30), (.44, -.37, 1.45)], feet=[(.12, .22, 0), (-.18, -.22, 0)], hip=(.02, 0, .86), lean=-.20, nod=-.06, brow=-.6, smile=1, wide=1.05),
     oneflex=P(hands=[(.05, .53, 1.30), (.04, -.52, 1.36)], feet=sym(0, .22, 0), hip=(0, 0, .86), lean=-.06, yaw=-.95, lx=-.9, lz=-.2, brow=-.7, smile=1, wide=.85),
     oneflex2=P(hands=[(.05, .53, 1.30), (-.02, -.60, 1.52)], feet=sym(0, .22, 0), hip=(0, 0, .85), lean=-.11, nod=.04, yaw=-1.10, lx=-1, lz=-.1, brow=-1.0, smile=1, wide=.6, tilt=-.06),
     # scene 28: the same feet and the same grip from the squat to the last picture; he hangs back on straight arms, so the face never comes near the bumper
     backsquat=P(hands=[(.10, .20, .92), (.10, -.78, .98)], feet=[(.12, .22, 0), (-.18, -.22, 0)], hip=(-.24, 0, .55), lean=-.02, nod=-.10, brow=-1.1, wide=1.05),
     backdeep=P(hands=[(.07, .20, .86), (.07, -.78, .92)], feet=[(.12, .22, 0), (-.18, -.22, 0)], hip=(-.26, 0, .48), lean=-.02, nod=-.14, brow=-1.4, wide=.3, open=.5),
     backstand=P(hands=[(.24, .20, 1.17), (.24, -.78, 1.23)], feet=[(.12, .22, 0), (-.18, -.22, 0)], hip=(-.08, 0, .77), lean=-.14, nod=-.12, brow=-1.3, wide=.6, open=.4),
     flex1=P(hands=[(.22, .27, 1.80), (.08, -.55, 1.30)], feet=sym(0, .22, 0), hip=(0, 0, .86), lean=-.06, brow=-.8, smile=1, wide=.8),
     flex1b=P(hands=[(.22, .27, 1.80), (-.04, -.42, 1.58)], feet=sym(0, .22, 0), hip=(0, 0, .86), lean=-.14, nod=-.08, brow=-1.0, smile=1, wide=.55, tilt=.08),
     buckle=P(hands=sym(.24, .27, 1.45), feet=sym(.05, .26, 0), hip=(-.04, 0, .58), lean=.1, nod=-.2, brow=1.35, wide=1.35, open=1.0),
     sitfall=P(hip=(-.16, 0, .21), lean=-.30, feet=[(.44, .18, .02), (.40, -.18, .02)], hands=[(-.42, .34, .05), (-.40, -.34, .05)], brow=1.3, wide=1.3, open=.6),
     sitlook=P(hip=(-.16, 0, .21), lean=-.22, feet=[(.46, .18, .02), (.36, -.18, .02)], hands=[(-.38, .34, .06), (-.36, -.34, .06)], nod=-.05, brow=1.35, wide=1.35, open=1.0),
     # getting up from the road without kneeling: lean in with the hands on the knees, feet pulled in, then a deep squat
     situp=P(hip=(-.16, 0, .21), lean=.10, nod=.10, feet=[(.30, .18, .02), (.26, -.18, .02)], hands=sym(.16, .24, .40), brow=1.25, wide=1.25, open=.4),
     squatup=P(hip=(-.04, 0, .44), lean=.45, nod=.20, feet=sym(.06, .20, 0), hands=sym(.26, .24, .50), brow=1.2, wide=1.25, open=.35),
     # falling: knees first, then hands, then the belly; never flat in the air
     fours=P(hip=(-.12, 0, .48), lean=1.05, nod=-.30, hands=sym(.42, .26, .04), feet=[(-.62, .15, .05), (-.62, -.15, .05)], brow=1.3, wide=1.3, open=.8),
     # the hands on the bumper with the head well behind the headlight
     grabset=P(hip=(-.10, 0, .45), lean=.22, nod=-.10, hands=sym(.40, .25, .50), feet=[(.28, .20, 0), (.10, -.20, 0)], brow=-1.1, wide=1.0),
     # holding the raised nose from a step back: the chest leans in, the arms reach, the head stays clear of the headlight
     holdfwd=P(hip=(-.02, 0, .62), lean=.35, nod=-.25, hands=sym(.45, .27, 1.05), feet=[(.10, .24, 0), (-.18, -.24, 0)], brow=-1.3, wide=.4, open=.5),
     holdlook=P(hip=(-.02, 0, .62), lean=.36, nod=-.10, yaw=-.6, lx=-.9, hands=sym(.45, .27, 1.05), feet=[(.10, .24, 0), (-.18, -.24, 0)], brow=1.1, wide=1.3, open=.3),
     holdstand=P(hip=(0, 0, .80), lean=.30, nod=-.20, hands=sym(.50, .27, 1.25), feet=[(.10, .22, 0), (-.20, -.22, 0)], brow=1.0, wide=1.2, open=.3),
     # the jack has the car: he lets go, both open hands pulled back to his chest, clear of the bumper; feet as in holdfwd
     jrel=P(hip=(-.06, 0, .78), lean=-.12, nod=.04, yaw=-.25, lx=.5, lz=-.4, hands=[(.06, .44, 1.12), (.00, -.48, 1.02)], feet=[(.10, .24, 0), (-.18, -.24, 0)], brow=1.1, wide=1.25, open=.45),
     jrel2=P(hip=(-.06, 0, .84), lean=-.10, nod=.10, yaw=-.30, lx=.5, lz=-.6, hands=[(.05, .48, 1.06), (.00, -.52, .98)], feet=[(.10, .24, 0), (-.18, -.24, 0)], brow=1.0, wide=1.15, open=.2, tilt=.06),
     # kneeling: hands down to the kitten, then the kitten held at the chest
     kneelreach=P(hip=(0, 0, .46), lean=.55, nod=.40, lz=-.8, feet=[(.30, .16, 0), (-.42, -.16, .02)], hands=sym(.45, .13, .26), brow=1.0, smile=1, wide=1.15),
     kneelhug=P(hip=(0, 0, .46), lean=.25, nod=.30, lz=.8, feet=[(.30, .16, 0), (-.42, -.16, .02)], hands=sym(.28, .14, .62), brow=.9, smile=1, wide=1.15),
     # the body is normal
     noodle=P(hands=sym(.18, .26, .42), hip=(0, 0, .84), lean=.28, nod=.25, brow=1.25, wide=1.2, open=.4),
     noodle2=P(hands=[(.26, .20, .50), (.10, -.34, .38)], hip=(0, 0, .84), lean=.34, nod=.32, brow=1.3, wide=1.25, open=.5, tilt=.1),
     knock=P(hands=sym(.12, .30, .72), feet=[(0, .07, 0), (.02, -.07, 0)], hip=(0, 0, .84), lean=.06, brow=1.2, wide=1.3, open=.3),
     knock2=P(hands=sym(.14, .28, .76), feet=[(0, .05, 0), (.02, -.05, 0)], hip=(-.02, 0, .82), lean=.1, brow=1.3, wide=1.3, open=.5, side=.05),
     kneel=P(hip=(-.05, 0, .46), lean=.30, nod=.30, hands=sym(.34, .22, .30), feet=[(.30, .16, 0), (-.42, -.16, .02)], brow=1.2, wide=1.3, open=.3),
     peek=P(hip=(-.40, 0, .22), lean=1.30, nod=-.50, hands=sym(.22, .30, .05), feet=[(-1.0, .14, .05), (-1.0, -.14, .06)], brow=1.2, wide=1.3, open=.3),
     peek2=P(hip=(-.40, 0, .22), lean=1.30, nod=-.62, hands=[(.26, .28, .05), (.20, -.32, .05)], feet=[(-1.0, .14, .12), (-1.0, -.14, .05)], brow=1.35, wide=1.35, open=.6, tilt=.12),
     # scenes "normal" and "looks": calm eyes with a lid and a big iris that look at the car or the kitten, never at us
     # the mouth stays shut and worried in all three, only the body sways and the knees knock
     nnoodle=P(hands=sym(.18, .26, .42), hip=(0, 0, .84), lean=.24, nod=.18, yaw=-.75, brow=.9, wide=1.0, lx=.9, lz=-.5),
     nknock=P(hands=[(.10, .36, .66), (.16, -.28, .76)], feet=[(0, .07, 0), (.02, -.07, 0)], hip=(.02, .02, .85), lean=.02, yaw=-.75, brow=.9, wide=1.02, lx=.9, lz=-.3, side=-.07),
     nknock2=P(hands=[(.18, .28, .78), (.10, -.38, .66)], feet=[(0, .05, 0), (.02, -.05, 0)], hip=(-.04, -.02, .80), lean=.16, nod=.08, yaw=-.75, brow=1.0, wide=1.0, lx=.9, lz=-.4, side=.09),
     lkneel=P(hip=(-.05, 0, .46), lean=.30, nod=.22, yaw=-.95, hands=sym(.34, .22, .30), feet=[(.30, .16, 0), (-.42, -.16, .02)], brow=.9, wide=1.0, lx=1, lz=-.7, open=.1),
     lpeek=P(hip=(-.40, 0, .22), lean=1.12, nod=-.12, yaw=-.95, hands=sym(.22, .30, .09), feet=[(-1.0, .14, .05), (-1.0, -.14, .06)], brow=.8, wide=1.02, lx=1, lz=-.6, open=.1),
     lpeek2=P(hip=(-.40, 0, .22), lean=1.12, nod=-.06, yaw=-.95, hands=[(.26, .28, .09), (.20, -.32, .09)], feet=[(-1.0, .14, .12), (-1.0, -.14, .05)], brow=1.0, wide=1.06, lx=1, lz=-.7, open=.3, tilt=.10),
     # bumper, hood
     grablow=P(hip=(-.04, 0, .55), lean=.7, nod=-.1, hands=sym(.46, .25, .48), feet=[(.1, .2, 0), (-.24, -.2, 0)], brow=-1, wide=1.1),
     pullb=P(hip=(-.10, 0, .45), lean=.22, nod=-.15, hands=sym(.40, .25, .50), feet=[(.28, .20, 0), (.10, -.20, 0)], brow=-1.35, wide=.4, open=.5),
     pullb2=P(hip=(-.13, 0, .43), lean=.16, nod=-.30, hands=sym(.42, .25, .50), feet=[(.28, .20, 0), (.10, -.20, 0)], brow=-1.4, wide=.15, open=.8, side=.05),
     # right hand behind the head so the elbow points up and out; the left hand rubs that elbow; he winces at it
     # right forearm across the chest so the elbow sticks out; the left hand cups and rubs that elbow; he winces down at it
     elbowlk=P(hands=[(.30, -.27, 1.24), (.30, .14, 1.32)], lean=.06, nod=.28, yaw=-.45, lz=-.8, lx=-.7, brow=1.1, wide=.8, open=.25, smile=-.5),
     elbowlk2=P(hands=[(.27, -.31, 1.29), (.30, .12, 1.36)], lean=.08, nod=.32, yaw=-.50, lz=-.9, lx=-.8, brow=1.3, wide=.55, open=.45, smile=-.7, tilt=.08),
     elbowcam=P(hands=[(.29, -.28, 1.24), (.30, .14, 1.32)], lean=.0, nod=.05, yaw=.2, brow=.35, wide=.55, smile=-.3),
     pushp=P(hip=(0, 0, .80), lean=.5, nod=-.15, hands=sym(.60, .24, .78), feet=[(-.12, .17, 0), (-.44, -.17, 0)], brow=-1.3, wide=.5, open=.4),
     pushp2=P(hip=(-.02, 0, .78), lean=.55, nod=-.25, hands=sym(.60, .24, .78), feet=[(-.14, .17, 0), (-.46, -.17, 0)], brow=-1.4, wide=.2, open=.7, side=.04),
     pushslide=P(hip=(-.08, 0, .58), lean=1.0, nod=-.35, hands=sym(.84, .26, .58), feet=[(-.30, .17, .03), (-.80, -.17, 0)], brow=1.35, wide=1.35, open=.9),
     flop2=P(hip=(-.30, 0, .24), lean=1.35, nod=-.15, hands=[(.30, .40, .08), (.18, -.38, .10)], feet=[(-.95, .15, .14), (-.95, -.15, .06)], brow=1.1, wide=.3, open=.2, smile=-.6, lx=.7, lz=.4),
     flop=P(hip=(-.30, 0, .24), lean=1.35, nod=-.2, hands=sym(.25, .36, .10), feet=[(-.95, .15, .06), (-.95, -.15, .08)], brow=1.3, wide=1.3, open=.8, lx=-.5, lz=.6),
     flexs=P(hands=sym(.0, .56, 1.46), feet=sym(0, .22, 0), hip=(0, 0, .86), lean=-.06, brow=-.9, smile=1, wide=.8),
     flexs2=P(hands=sym(-.02, .52, 1.56), feet=sym(0, .22, 0), hip=(0, 0, .86), lean=-.12, nod=-.10, brow=-1.1, smile=1, wide=.5, tilt=-.08),
     rockl=P(hip=(0, .06, .88), side=.06, feet=[(0, .19, 0), (.02, -.19, 0)], hands=[(.14, .50, .88), (.08, -.34, .82)], brow=.6, wide=1.1, nod=.25, lz=-.6),
     rockr=P(hip=(0, -.06, .88), side=-.06, feet=[(0, .19, 0), (.02, -.19, 0)], hands=[(.14, .50, .88), (.08, -.34, .82)], brow=.8, wide=1.15, nod=.28, lz=-.7),
     shrug=P(hands=[(.10, .52, 1.10), (.10, -.52, 1.10)], lean=-.04, nod=.10, tilt=.15, brow=.9, wide=.6, smile=-.4),
     # under the bumper (grip "bump")
     crouchw=P(hip=(-.10, 0, .42), lean=.26, nod=-.12, hands=sym(.40, .25, .48), feet=[(.20, .22, 0), (.02, -.22, 0)], brow=-1.1, wide=1.0),
     crouchup=P(hip=(-.06, 0, .55), lean=.2, nod=-.3, hands=sym(.25, .27, 1.30), feet=sym(.02, .24, 0), brow=-1.1, wide=1.1),
     crouchdeep=P(hip=(-.10, 0, .42), lean=.02, nod=-.12, hands=sym(.38, .27, .90), feet=sym(.06, .25, 0), brow=-1.4, wide=.3, open=.5),
     standup=P(hip=(0, 0, .82), lean=0, nod=-.3, hands=sym(.24, .27, 1.6), feet=sym(0, .24, 0), brow=-1.3, wide=.6, open=.4),
     strainu=P(hip=(-.02, 0, .76), lean=.04, nod=-.2, hands=sym(.24, .27, 1.55), feet=sym(0, .26, 0), brow=1.2, wide=1.25, open=.6, side=.05),
     strainu2=P(hip=(-.03, 0, .70), lean=.08, nod=-.12, hands=sym(.24, .27, 1.50), feet=sym(0, .27, 0), brow=1.35, wide=.25, open=.7, side=-.05),
     # scene "spine": the weight arrives in the back, the knees, the feet; every time he is pushed lower
     loada=P(hip=(-.06, 0, .69), lean=-.09, nod=.04, hands=sym(.34, .27, 1.40), feet=sym(0, .26, 0), brow=1.4, wide=1.0, open=.75, side=-.06),
     loadb=P(hip=(-.09, 0, .64), lean=-.05, nod=-.06, hands=sym(.34, .27, 1.34), feet=sym(0, .26, 0), brow=1.4, wide=1.05, open=.8, side=.06),
     loadc=P(hip=(-.10, 0, .60), lean=-.02, nod=.06, hands=sym(.34, .27, 1.30), feet=sym(0, .26, 0), brow=1.4, wide=.95, open=.9, side=-.06),
     # the girl
     crouchlook=P(hip=(-.06, 0, .55), lean=.18, nod=-.1, yaw=-.6, lx=-.9, hands=sym(.25, .27, 1.30), feet=sym(.02, .24, 0), brow=1.1, wide=1.3, open=.3),
     gpush=P(hands=[(.04, .30, .95), (.40, -.14, 1.10)], lean=.22, smile=1, brow=-.4, wide=.8),
     gpump2=P(hands=[(.04, .30, .95), (.34, -.14, .90)], hip=(0, 0, .82), lean=.30, smile=1, brow=-.5, wide=.6, nod=.1),
     letgo=P(hands=[(.18, .48, .88), (.18, -.48, .88)], lean=-.08, yaw=-.5, lx=-.8, brow=1.2, wide=1.3, open=.5),
     kneelw=P(hip=(0, 0, .46), lean=.20, nod=.30, lz=-.6, feet=[(.30, .16, 0), (-.42, -.16, .02)], hands=[(.30, .22, .62), (.42, -.18, .70)], brow=1.0, smile=1, wide=1.15),
     gnod=P(smile=1, brow=-.6, lean=-.04, nod=.25, wide=.5, hands=[(.04, .30, .95), (.25, -.25, 1.0)], tilt=.1),
     gwalk=P(smile=1, brow=-.3, hands=sym(.05, .33, .82)), gpump=P(hands=[(.04, .30, .95), (.34, -.14, 1.15)], lean=.16, smile=1, brow=-.5, wide=.8),
     gsmug=P(smile=1, brow=-.5, lean=-.06, wide=.75, hands=[(.04, .30, .95), (.25, -.25, 1.0)]),
     # the end
     # one hand holds the car where we can see it, the other arm flexes, and he admires his own muscle
     show1=P(hands=[(.10, .30, 1.80), (.06, -.50, 1.36)], feet=sym(0, .22, 0), hip=(0, 0, .86), lean=-.04, yaw=-1.15, lx=-1, lz=-.2, brow=-.7, smile=1, wide=.85),
     show2=P(hands=[(.10, .30, 1.80), (-.02, -.60, 1.50)], feet=sym(0, .22, 0), hip=(0, 0, .85), lean=-.10, nod=.04, yaw=-1.30, lx=-1, lz=-.1, brow=-1.0, smile=1, wide=.6, tilt=-.08),
     thanks=P(hands=[(.10, .34, .84), (.24, -.12, 1.10)], lean=.10, nod=.18, yaw=-.55, lx=-.8, lz=-.4, brow=.7, smile=1, wide=1.0),
     headcat2=P(nod=-.22, lz=.9, smile=1, brow=1.0, wide=1.15, tilt=.14, hands=[(.08, .36, .84), (.10, -.40, .92)], hip=(0, .03, .86), side=.05),
     gshrug=P(hands=[(.12, .40, 1.12), (.25, -.25, 1.0)], tilt=-.12, smile=1, brow=.4, wide=.7, lean=-.04),
     hugk=P(nod=.18, lz=.8, smile=1, brow=.8, wide=1.15, hands=[(.25, .15, .98), (.25, -.15, .98)]), hugk2=P(nod=.05, lz=.8, smile=1, brow=.9, wide=1.2, tilt=.12, hands=[(.25, .15, 1.03), (.25, -.15, 1.03)]), relief=P(hands=sym(.1, .35, .85), brow=1, smile=1, wide=1.1, lean=-.04), headcat=P(nod=-.15, lz=.7, smile=1, brow=.8, wide=1.25, hands=sym(.05, .34, .82)),
     # scene "drop": out of the flex, one hand still on the bumper, the knees go
     onebuckle=P(hands=[(.05, .53, 1.10), (.16, -.50, 1.00)], feet=sym(0, .24, 0), hip=(-.04, 0, .60), lean=.04, nod=-.05, yaw=-.4, brow=1.35, wide=1.35, open=1.0),
     # scenes "under", "stand", "spine": he hangs back on straight arms, the face stays clear of the bumper and the headlight
     crouchw2=P(hip=(-.08, 0, .46), lean=.02, nod=-.10, hands=sym(.40, .25, .90), feet=[(.20, .22, 0), (.02, -.22, 0)], brow=-1.3, wide=.6, open=.3),
     standb=P(hip=(-.04, 0, .80), lean=-.14, nod=-.10, hands=sym(.34, .27, 1.45), feet=sym(0, .24, 0), brow=-1.3, wide=.6, open=.4),
     strainb=P(hip=(-.05, 0, .75), lean=-.13, nod=-.06, hands=sym(.34, .27, 1.42), feet=sym(0, .26, 0), brow=1.2, wide=1.25, open=.6, side=.04),
     # the elbow: the near arm is bent up and out, the other hand reaches across and holds that elbow from below
     elhold=P(hands=[(.15, -.32, 1.07), (.36, -.38, 1.30)], lean=.05, nod=.24, yaw=-.35, lz=-.8, lx=-.8, brow=1.1, wide=.85, open=.25, smile=-.5),
     elhold2=P(hands=[(.17, -.32, 1.10), (.38, -.40, 1.35)], lean=.09, nod=.28, yaw=-.40, lz=-.9, lx=-.9, brow=1.3, wide=.55, open=.45, smile=-.7, tilt=.08),
     elholdcam=P(hands=[(.13, -.32, 1.07), (.34, -.38, 1.29)], lean=.0, nod=.05, yaw=.0, brow=.35, wide=.55, smile=-.3),
     # the girl keeps both hands on the red grip and acts with her face
     gtwo=P(smile=1, brow=-.5, lean=.10, wide=.75, hands=[(.18, -.05, .95), (.40, -.14, .92)]),
     gtwoup=P(smile=1, brow=.8, lean=.06, nod=-.10, wide=1.1, tilt=-.10, lx=.6, hands=[(.18, -.05, .95), (.40, -.14, .92)]),
     gtwonod=P(smile=1, brow=-.25, lean=.14, nod=.24, wide=.85, tilt=.10, hands=[(.18, -.05, .95), (.40, -.14, .92)]),
     # scene "pull": feet and hips stay back from the car, so both straight arms run free in front of the knees and never cross a thigh
     heaveset=P(hip=(-.24, 0, .47), lean=.68, nod=-.14, hands=sym(.49, .28, .37), feet=[(-.10, .20, 0), (-.28, -.20, 0)], brow=-1.1, wide=1.0),
     heave=P(hip=(-.24, 0, .47), lean=.68, nod=-.16, hands=sym(.49, .28, .37), feet=[(-.10, .20, 0), (-.28, -.20, 0)], brow=-1.35, wide=.4, open=.5),
     heave2=P(hip=(-.27, 0, .43), lean=.60, nod=-.30, hands=sym(.49, .28, .37), feet=[(-.10, .20, 0), (-.28, -.20, 0)], brow=-1.4, wide=.15, open=.8, side=.05),
     # scenes "under", "stand": low, both hands under the lip of the bumper; then hips and car go up together, the feet stay where they are
     walkup=P(hands=sym(.08, .32, .80), hip=(0, 0, .84), lean=.06, nod=.05, brow=-.7, wide=.9),
     underset=P(hip=(-.04, 0, .39), lean=.36, nod=-.08, hands=sym(.56, .26, .35), feet=[(.012, .22, 0), (-.128, -.22, 0)], brow=-1.1, wide=.9),
     underdeep=P(hip=(-.05, 0, .35), lean=.36, nod=-.14, hands=sym(.56, .26, .40), feet=[(.012, .22, 0), (-.128, -.22, 0)], brow=-1.4, wide=.45, open=.45),
     understand=P(hip=(0, 0, .80), lean=.15, nod=-.12, hands=sym(.49, .26, 1.40), feet=[(-.336, .22, 0), (-.476, -.22, 0)], brow=-1.3, wide=.6, open=.4),
     understrain=P(hip=(-.02, 0, .75), lean=.14, nod=-.08, hands=sym(.49, .26, 1.38), feet=[(-.336, .22, 0), (-.476, -.22, 0)], brow=1.2, wide=1.25, open=.6, side=.04),
     # scene "slip": belly, thighs and shoes lie on the road, only the chest is propped on the forearms
     belly=P(hip=(-.30, 0, .135), lean=.86, nod=-.04, hands=[(.44, .30, .06), (.36, -.32, .06)], feet=[(-1.10, .10, 0), (-1.10, -.08, 0)], brow=1.3, wide=1.3, open=.8, lx=-.5, lz=.6),
     belly2=P(hip=(-.30, 0, .135), lean=.92, nod=.06, hands=[(.44, .30, .06), (.36, -.32, .06)], feet=[(-1.10, .10, 0), (-1.10, -.08, 0)], brow=1.1, wide=.3, open=.2, smile=-.6, lx=.7, lz=.4),
     # scene "looks": on hands and knees, the chest low, the head in line with the back
     lpeek3=P(hip=(-.40, 0, .37), lean=1.0, nod=.02, yaw=-.75, hands=sym(.16, .26, .05), feet=[(-1.0, .14, .05), (-1.0, -.14, .05)], brow=.8, wide=1.02, lx=1, lz=-.6, open=.12),
     lpeek4=P(hip=(-.40, 0, .35), lean=1.04, nod=.08, yaw=-.75, hands=[(.20, .26, .05), (.12, -.28, .05)], feet=[(-1.0, .14, .05), (-1.0, -.14, .05)], brow=1.0, wide=1.06, lx=1, lz=-.7, open=.3, tilt=.06),
     # scene "elbowlook": the near fist is up and out to the side, the other forearm runs low across the belly to that elbow: the arms never cross
     elh=P(hands=[(.22, -.27, 1.08), (.06, -.50, 1.44)], lean=.05, nod=.24, yaw=-.35, lz=-.8, lx=-.8, brow=1.1, wide=.85, open=.25, smile=-.5),
     elh2=P(hands=[(.23, -.27, 1.12), (.07, -.52, 1.48)], lean=.09, nod=.28, yaw=-.40, lz=-.9, lx=-.9, brow=1.3, wide=.55, open=.45, smile=-.7, tilt=.08),
     elhcam=P(hands=[(.22, -.27, 1.08), (.06, -.50, 1.43)], lean=.0, nod=.05, yaw=.0, brow=.35, wide=.55, smile=-.3),
     # scene "end": one hand under the kitten, the other arm wraps around the front of it, so it is really held
     cradlek=P(hip=(0, 0, .46), lean=.18, nod=.26, lz=.6, feet=[(.30, .16, 0), (-.42, -.16, .02)], hands=[(.08, .05, .60), (.56, -.02, .68)], brow=.9, smile=1, wide=1.15),
     cradle=P(nod=.20, lz=-.5, smile=1, brow=.8, wide=1.1, hands=[(.08, .05, .98), (.54, -.02, 1.07)]),
     cradle2=P(nod=.05, lz=.4, smile=1, brow=.9, wide=1.15, tilt=.12, hands=[(.08, .05, 1.02), (.54, -.02, 1.11)]),
     # scenes "looks", "grab": down on one knee, turned half to us, both hands on the front knee; then he leans over and tilts his head to see under the bumper
     lk1=P(hip=(-.05, 0, .47), lean=.14, nod=.12, feet=[(.30, .16, 0), (-.42, -.16, .02)], hands=[(.27, .19, .52), (.16, -.24, .56)], brow=.9, wide=1.0, lx=1, lz=-.7, open=.1),
     lk2=P(hip=(-.05, 0, .47), lean=.30, nod=.24, tilt=.26, feet=[(.30, .16, 0), (-.42, -.16, .02)], hands=[(.27, .19, .52), (.20, -.24, .50)], brow=.8, wide=1.02, lx=1, lz=-.7, open=.12),
     lk3=P(hip=(-.04, 0, .46), lean=.36, nod=.30, tilt=.40, feet=[(.30, .16, 0), (-.42, -.16, .02)], hands=[(.27, .19, .52), (.22, -.24, .48)], brow=1.0, wide=1.06, lx=1, lz=-.8, open=.3),
     # scene "soles": pushing himself up off the road, knees and palms on the surface (keep the hip under .50: motion.relax moves the hands of poses between .5 and .6 to the lap)
     fours2=P(hip=(-.12, 0, .495), lean=1.10, nod=-.30, hands=sym(.42, .26, .10), feet=[(-.60, .15, .06), (-.60, -.15, .06)], brow=1.1, wide=1.1, open=.4),
     # scene "drop": he lets go and tips over backwards, the hands already on their way down to the road
     tumble=P(hip=(-.12, 0, .44), lean=-.10, nod=.05, hands=sym(-.16, .46, .58), feet=[(.16, .20, 0), (.10, -.20, 0)], brow=1.35, wide=1.35, open=1.0),
     # scene "back": the push goes through the whole body, down into the knees and up again; hands and feet stay
     pushlow=P(hip=(-.10, 0, .66), lean=.66, nod=-.10, hands=sym(.60, .24, .78), feet=[(-.12, .17, 0), (-.44, -.17, 0)], brow=-1.4, wide=.15, open=.8, side=.05),
     pushhigh=P(hip=(.03, 0, .84), lean=.44, nod=-.28, hands=sym(.60, .24, .78), feet=[(-.12, .17, 0), (-.44, -.17, 0)], brow=-1.1, wide=.7, open=.25, side=-.05),
     # scenes "free", "end": both hands go down beside the kitten, lift it, and hold it in front of the chest; the kitten follows with its own keys
     pick=P(hip=(0, 0, .44), lean=.92, nod=-.10, lz=-.7, feet=[(.30, .16, 0), (-.42, -.16, .02)], hands=sym(.47, .10, .13), brow=.9, smile=1, wide=1.1),
     hold0=P(hip=(0, 0, .46), lean=.20, nod=.26, lz=-.7, feet=[(.30, .16, 0), (-.42, -.16, .02)], hands=sym(.46, .080, .66), brow=.9, smile=1, wide=1.05),
     hold1=P(nod=.24, lz=-.9, smile=1, brow=.7, wide=.9, hands=sym(.41, .080, 1.02)),
     hold2=P(nod=.04, yaw=-.55, lx=-.9, lz=-.4, smile=1, brow=.9, wide=.95, tilt=.10, hands=sym(.41, .080, 1.02)),
     # scene "loop": the girl leaves and pulls the jack behind her; later his knees give for a moment under the car
     gpull=P(smile=1, brow=.1, wide=.95, hands=[(-.12, .33, .82), (.05, -.33, .82)]),
     holddip=P(hands=[(.32, .20, 1.24), (.14, -.78, 1.30)], feet=[(.12, .22, 0), (-.18, -.22, 0)], hip=(-.04, 0, .70), lean=-.20, nod=-.04, brow=1.35, wide=1.35, open=.7),
     # scene "stand": the hips come up right over the feet, chest nearly upright, arms almost straight to the bumper; then the knees give a little
     upstand=P(hip=(.04, 0, .76), lean=.16, nod=-.12, hands=sym(.60, .26, 1.32), feet=[(.012, .22, 0), (-.128, -.22, 0)], brow=-1.3, wide=.7, open=.4),
     upstrain=P(hip=(.02, 0, .71), lean=.14, nod=-.08, hands=sym(.60, .26, 1.30), feet=[(.012, .22, 0), (-.128, -.22, 0)], brow=1.2, wide=1.1, open=.6, side=.04),
     # scene "elbowlook": one bent arm goes up and he looks at that elbow; the other arm just hangs, nothing crosses the chest
     elone=P(hands=[(.05, .34, .80), (.06, -.50, 1.44)], lean=.03, nod=.20, yaw=-.40, lz=-.7, lx=-.8, brow=1.1, wide=.80, open=.15, smile=-.5),
     elone2=P(hands=[(.05, .34, .80), (.14, -.60, 1.30)], lean=.06, nod=.26, yaw=-.45, lz=-.8, lx=-.9, brow=1.3, wide=.74, open=.30, smile=-.7, tilt=.08),
     elonecam=P(hands=[(.05, .34, .80), (.06, -.50, 1.43)], lean=.0, nod=.05, yaw=.0, brow=.35, wide=.60, smile=-.3),
     # scene "loop", first second: both hands lie on the red grip by themselves, because only one hand is held there while she pulls the jack away
     gtwogrip=P(smile=1, brow=.8, lean=.06, nod=-.10, wide=1.1, tilt=-.10, lx=.6, hands=[(.18, -.05, .95), (.54, -.165, 1.07)]),
     # scene "back": braced, hips low and still; he only leans harder into it and shakes
     # the palms lie on the slope of the hood, above the headlights; the hips drive forward and give way again, and once the back shoe slips
     brace=P(hip=(-.04, 0, .77), lean=.54, nod=-.18, hands=sym(.78, .20, .93), feet=[(-.14, .17, 0), (-.46, -.17, 0)], brow=-1.4, wide=.45, open=.5),
     brace2=P(hip=(-.05, 0, .70), lean=.60, nod=-.24, hands=sym(.78, .20, .93), feet=[(-.14, .17, 0), (-.46, -.17, 0)], brow=-1.4, wide=.35, open=.8, side=.03),
     brace3=P(hip=(-.12, 0, .68), lean=.62, nod=-.16, hands=sym(.78, .20, .93), feet=[(-.14, .17, 0), (-.66, -.17, 0)], brow=-1.2, wide=.6, open=.8, side=.03),
     # scene "pull": he stands a little toward us, so the near hand closes around the visible end of the bumper; low first, then hips, chest and car come up together
     tug0=P(hip=(-.20, 0, .49), lean=.75, nod=-.22, hands=[(.47, -.12, .47), (.55, -.85, .47)], feet=[(-.05, .20, 0), (-.28, -.20, 0)], brow=-1.1, wide=1.0),
     tug1=P(hip=(-.20, 0, .66), lean=.60, nod=-.30, hands=[(.47, -.12, .60), (.55, -.85, .60)], feet=[(-.05, .20, 0), (-.28, -.20, 0)], brow=-1.4, wide=.3, open=.8),
     # scenes "free", "end": he kneels upright with both hands held out low, the kitten hops into them by itself
     scoop=P(hip=(0, 0, .46), lean=.24, nod=.30, lz=-.7, feet=[(.30, .16, 0), (-.42, -.16, .02)], hands=sym(.46, .085, .44), brow=.9, smile=1, wide=1.1),
     # scene "loop": he only bends a little and the kitten jumps down out of his hands
     letdown=P(hip=(-.04, 0, .74), lean=.16, nod=.24, yaw=-.30, lx=-.6, lz=-.8, smile=1, brow=.8, wide=1.0, hands=sym(.44, .09, .84)),
     # scene "pump": the whole small body goes up and down with the long handle
     pumpup=P(smile=1, brow=.2, lean=.04, nod=-.08, wide=.9, hip=(0, 0, .88), hands=[(.04, .30, .95), (.30, -.14, 1.36)]),
     pumpdn=P(smile=1, brow=-.5, lean=.52, nod=.05, wide=.6, hip=(-.10, 0, .70), hands=[(.04, .30, .80), (.20, -.14, .78)]),
     # scene "grab": he stays low and shuffles from the knee into the squat at the bumper
     lowgo=P(hip=(-.12, 0, .46), lean=.44, nod=.0, hands=sym(.30, .26, .46), feet=[(.02, .20, 0), (-.16, -.20, 0)], brow=-.6, wide=1.0),
     gwalk0=P(smile=.2, brow=.5, wide=1.1, hands=sym(.05, .33, .82)), gwalk2=P(smile=1, brow=-.8, wide=.55, tilt=.10, hands=sym(.05, .33, .82)),
    )
    PO.update(N); motion.relax(PO)
    motion.BUSY |= set(N) - {"gwalk", "gwalk0", "gwalk2", "relief"}; motion.FAST |= {"buckle", "onebuckle","sitfall", "flop", "pullb2"}
    for k in ("situp", "squatup", "fours", "kneelreach"): HP[k] = ("open", "open")
    for k in ("holdup", "holdshk", "onerel", "oneflex", "oneflex2", "backsquat", "backdeep", "backstand"): HP[k] = ("fist", "fist")
    for k in ("liftup", "liftshk", "buckle", "grablow", "grabset", "holdfwd", "holdlook", "holdstand", "pullb", "pullb2", "crouchw", "crouchup", "crouchdeep", "standup", "strainu", "strainu2", "loada", "loadb", "loadc", "crouchlook"): HP[k] = ("grip", "grip")
    for k in ("kneel", "pushp", "pushp2", "pushslide", "flop2", "noodle", "noodle2", "sitfall", "sitlook", "flop", "peek", "peek2", "knock", "knock2"): HP[k] = ("open", "open")
    for k in ("nnoodle", "nknock", "nknock2", "lkneel", "lpeek", "lpeek2"): HP[k] = ("open", "open")
    for k in ("crouchw2", "standb", "strainb", "gtwo", "gtwoup", "gtwonod"): HP[k] = ("grip", "grip")
    for k in ("heaveset", "heave", "heave2", "underset", "underdeep", "understand", "understrain"): HP[k] = ("grip", "grip")
    for k in ("belly", "belly2", "lpeek3", "lpeek4"): HP[k] = ("open", "open")
    for k in ("elh", "elh2", "elhcam"): HP[k] = ("grip", "fist")
    HP["onerel"] = HP["oneflex"] = HP["oneflex2"] = ("open", "fist")   # the holding hand is an open palm under the bumper, only the other one is a fist
    HP["onebuckle"] = ("open", "open"); HP["elhold"] = HP["elhold2"] = HP["elholdcam"] = ("grip", "fist"); HP["gwalk0"] = HP["gwalk2"] = ("relax", "grip")
    for k in ("lk1", "lk2", "lk3", "fours2", "tumble", "pushlow", "pushhigh"): HP[k] = ("open", "open")
    for k in ("upstand", "upstrain", "gtwogrip"): HP[k] = ("grip", "grip")
    for k in ("elone", "elone2", "elonecam"): HP[k] = ("relax", "fist")
    for k in ("brace", "brace2", "brace3", "lowgo", "scoop", "letdown"): HP[k] = ("open", "open")
    for k in ("tug0", "tug1"): HP[k] = ("grip", "grip")
    HP["pumpup"] = HP["pumpdn"] = ("relax", "grip")
    HP["holddip"] = ("fist", "fist"); HP["gpull"] = ("grip", "relax"); motion.FAST |= {"tumble"}
    HP["flex1"] = HP["flex1b"] = ("grip", "fist"); HP["flexs"] = HP["flexs2"] = ("fist", "fist"); HP["elbowlk"] = HP["elbowlk2"] = HP["elbowcam"] = ("open", "relax"); HP["gpump"] = HP["gpump2"] = HP["gpush"] = HP["gwalk"] = ("relax", "grip"); HP["shrug"] = HP["jrel"] = HP["jrel2"] = HP["letgo"] = HP["kneelw"] = ("open", "open"); HP["gsmug"] = HP["gnod"] = ("relax", "grip"); HP["gshrug"] = ("open", "grip"); HP["show1"] = HP["show2"] = ("grip", "fist"); HP["thanks"] = ("relax", "open")
def sh(at, key, st, look, cam, act, **k): return dict(at=at, key=key, set=st, look=look, cam=cam, act=act, **k)
GAP = dict(s2=.30, s3=.35, s4=.25, s5=.30, s6=.30, s7=.25, s8=.25, s9=.30, s10=.35, s11=.25, s12=.40, s13=.25, s14=.40); HEAD, TAIL = .10, 1.60; A = -.08
UP = dict(a=.80, sh=.010)   # the car held overhead
HOLDCAM = [(0, (-1.58, -4.2, 1.00), (.48, 0, 1.50), 34, .03), (1, (-1.46, -3.75, 1.02), (.40, 0, 1.48), 35, .0)]   # first picture = last picture
LABA = dict(a=[(0, -.05), (2, .05)], pull=[(0, .4), (1, .8)], hot=0)
SHOTS = [
 # ---- s1: you can lift a car
 # frame 0 is already the problem: the car is up, it trembles, your knees shake; slow push in
 sh(0, "hold", "street", "gold", HOLDCAM, dict(Y=[(0, "holdup", -.13, 0, 0), (.45, "holdshk", -.13, 0, 0, .35), (.95, "holdup", -.13, 0, 0, .35)]), car=dict(a=[(0, .50), (.5, .48), (1.0, .505)], sh=[(0, .008), (.5, .012), (1.0, .007)]), grab=dict(Y=(.8, "bump")), shiver=dict(Y=.010), sweat=("Y", .35, 3), hand=1.1),
 # close: one hand lets go and flexes; the bicep pumps twice, the car wobbles on the other hand
 sh(("s1", "lift", A), "flexface", "street", "gold", [(0, (-1.24, -3.25, 1.12), (-.04, 0, 1.50), 37, -.01), (1, (-1.22, -3.05, 1.15), (-.17, 0, 1.52), 37, .02)], dict(Y=[(0, "onerel", -.06, 0, 0), (.06, "oneflex", -.25, 0, -62, .26), (.45, "oneflex2", -.25, 0, -66, .2), (.78, "oneflex", -.25, 0, -62, .2), (1.08, "oneflex2", -.25, 0, -66, .2)]), car=dict(a=[(0, .505), (.3, .485), (.7, .505), (1.1, .49)], sh=[(0, .007), (.3, .014), (.7, .008), (1.1, .014)]), grab=dict(Y=(1., ("bump", "under", -50, 50), (0,))), focus="Y", fstop=2.4, noant=1),
 # ---- s2: the rest of you is normal
 # knees give, you hop back, the car slams down where you stood: hit-stop, dust, the car bounces once
 sh(("s2", "only", A), "drop", "street", "gold", [(0, (-1.05, -4.7, .85), (.10, 0, 1.20), 31, .02), (.5, (-1.05, -4.6, .70), (-.02, 0, 1.00), 31, -.02), (1, (-1.05, -4.4, .62), (-.10, 0, .90), 31, -.02)], dict(Y=[(0, "oneflex2", -.25, 0, -66), (.06, "onebuckle", -.31, 0, -50, .20), (.27, "tumble", -.55, 0, -28, .18), (.44, "sitfall", -.79, 0, 0, .20), (.78, "sitlook", -.79, 0, 0, .25)]), car=dict(a=[(0, .49), (.26, .42), (.62, 0), (.72, .05), (.84, 0)], sq=[(.60, 0), (.65, .07), (.80, 0)]), grab=dict(Y=([(0, 1), (.26, 1), (.34, 0)], ("bump", "under", -50, 50), (0,))), hit=[.62], hitk=1.5, stop=[(.62, 3)], puff=[(.62, .5, -.7, .05, 1.0), (.62, 1.6, -.7, .05, .9), (.62, .2, .5, .05, .8)], raw=1, blur=.5),
 # you get up and your arms just hang and wobble like noodles
 sh(("s2", "The", A), "noodle", "street", "gold", [(0, (-1.45, -3.4, .95), (-.60, 0, 1.00), 36, .02), (1, (-1.35, -3.0, 1.0), (-.65, 0, 1.10), 38, -.02)], dict(Y=[(0, "sitlook", -.8, 0, 30), (.12, "situp", -.8, 0, 18, .27), (.38, "squatup", -.8, 0, 3, .28), (.66, "noodle", -.8, 0, -10, .3), (.92, "noodle2", -.6, 0, -15, .27), (1.18, "noodle", -.8, 0, -10, .27)]), shiver=dict(Y=.035), raw=1, noant=1),
 # the whole of you: a normal person whose knees knock together
 sh(("s2", "completely", A), "normal", "street", "gold", [(0, (-1.75, -4.1, .75), (-1.10, 0, 1.0), 35, .0), (1, (-1.60, -3.7, .78), (-1.02, 0, 1.0), 36, .02)], dict(Y=[(0, "nnoodle", -.8, 0, -40), (.18, "nknock", -.8, 0, -40, .18), (.40, "nknock2", -.8, 0, -40, .14), (.60, "nknock", -.8, 0, -40, .14), (.80, "nknock2", -.8, 0, -40, .14), (1.00, "nknock", -.8, 0, -40, .14), (1.25, "nknock2", -.8, 0, -40, .16)]), shiver=dict(Y=.012), sweat=("Y", .4, 3)),   # no kitten yet: the next scene shows it for the first time
 # ---- s3: a kitten
 # low under the bumper: a kitten blinks, looks around, tilts its head; slow push in
 # director note 1: close and low under the car; the kitten's worried face fills the middle, it blinks and looks up at the car, the wheel only at the edge
 sh(("s3", None, A), "kitten", "street", "gold", [(0, (-1.00, -.80, .11), (.50, -.30, .140), 78, .03), (1, (-.72, -.70, .10), (.50, -.30, .135), 84, -.02)], {}, car=dict(a=.015), kit=dict(p=(.50, -.30, -.006), a=-1.20, k=.46, look=[(0, -.25), (.6, .30), (1.2, -.10), (1.9, .20)], tilt=[(0, .22), (.8, -.20), (1.5, .30)]), fstop=2.4),   # seen from the front, under the bumper: the car is a low roof over the kitten and the wheels stand behind it
 # you crouch and peek under the bumper; the kitten looks back at you
 sh(("s3", "stuck", A), "looks", "street", "gold", [(0, (-2.3, -3.6, .95), (-.55, 0, .85), 31, .02), (.45, (-1.9, -3.1, .60), (-.55, 0, .58), 31, .0), (1, (-1.6, -2.8, .45), (-.50, 0, .48), 31, -.02)], dict(Y=[(0, "nknock", -.8, 0, -24), (.12, "lk1", -1.0, 0, -46, .3), (.52, "lk2", -1.0, 0, -46, .35), (1.05, "lk3", -1.0, 0, -46, .3)]), kit=dict(p=(.24, -.20, 0), k=.53, look=[(0, .1), (.6, -.6)], tilt=[(.8, 0), (1.2, .3)])),
 # ---- s4: grab and pull
 # you straighten up, then bend and close both hands on the bumper, brows down
 sh(("s4", None, A), "grab", "street", "gold", [(0, (-.42, -4.1, 1.05), (-.42, 0, .92), 33, -.02), (1, (-.40, -3.1, .62), (-.24, 0, .72), 35, .02)], dict(Y=[(0, "lk3", -1.0, 0, -46), (.12, "lk1", -1.0, 0, -30, .22), (.40, "lowgo", -.80, -.20, 0, .32), (.75, "tug0", -.56, -.40, 0, .35)]), grab=dict(Y=([(0, 0), (.85, 0), (1.15, .5)], "bump")), kit=dict(p=(.24, -.20, 0), k=.53, look=[(0, -.5), (.8, -.2), (1.6, -.6)], tilt=[(0, .1), (.9, -.2), (1.8, .15)])),
 # one big heave: hips, chest and the nose of the car come up together, tremble, and the car drops back on its wheels
 sh(("s4", "pull", A), "pull", "street", "gold", [(0, (-.95, -3.6, .60), (-.32, 0, .78), 36, .03), (1, (-.85, -3.3, .55), (-.30, 0, .82), 37, -.03)], dict(Y=[(0, "tug0", -.56, -.40, 0), (.06, "tug1", -.56, -.40, 0, .34), (.56, "tug0", -.56, -.40, 0, .20)]), car=dict(a=[(0, 0), (.08, 0), (.34, .058), (.54, .050), (.66, 0)], sh=[(0, 0), (.2, .006), (.6, .006), (.7, 0)]), grab=dict(Y=(.5, "bump")), sweat=("Y", .15, 3), shiver=dict(Y=.012), hit=[.66], hitk=.5, noant=1, kit=dict(p=(.24, -.20, 0), k=.53, look=[(0, -.5), (.8, -.2), (1.6, -.6)], tilt=[(0, .1), (.9, -.2), (1.8, .15)])),
 # ---- s5, s6: the lever in your arm
 # the blue lab: one big drawn arm holds a tiny car on a rope; the forearm dips, the muscle swells and pulls the tendon
 sh(("s5", None, A), "lab", "lab", ("dusk", "lab", -1000, 1000),[(0, (.26, -5.2, 1.42), (.18, 0, 1.42), 32, .025), (.55, (.14, -4.7, 1.32), (.08, 0, 1.40), 35, -.005), (1, (.22, -4.45, 1.22), (.13, 0, 1.34), 36, -.025)], {}, lab=dict(a=[(0, .10), (.45, .34), (1.15, .16), (2.0, .34)], pull=[(0, .15), (.45, .92), (1.15, .55), (2.0, .95)], hot=[(0, .05), (1.0, .30), (2.0, .62)])),
 # close on the elbow: the tendon tugs right beside the joint, which glows hot with every tug
 # the light comes a little more from the side here: straight from above it made grainy shadow under the joint
 sh(("s5", "joint", A), "joint", "lab", ("dusk", "lab", -1000, 1000),[(0, (-.36, -2.95, 1.25), (-.60, 0, 1.28), 46, .02), (1, (-.36, -2.65, 1.22), (-.56, 0, 1.24), 47, -.01)], {}, lab=dict(a=[(0, .30), (.18, .18), (.38, .34), (.6, .20)], pull=[(0, .92), (.18, .42), (.38, 1.0), (.6, .50)], hot=[(0, .40), (.18, 1.0), (.38, .45), (.6, 1.0)], sh=2.0), arrows=[("you", [(0, .22), (.16, .46), (.6, .50)], (-.375, -.34, 1.26), (0, 1), .85)]),   # the arrow starts above the place where the tendon ends on the bone: joint, bone and tendon stay in plain view, and the car is outside the picture
 # a big red arrow crushes down on the elbow, a small green one at the hand
 sh(("s5", "elbow", A), "lab2", "lab", ("dusk", "lab", -1000, 1000),[(0, (.32, -5.1, 1.46), (.14, 0, 1.46), 31, -.02), (.5, (.24, -4.95, 1.40), (.20, 0, 1.42), 32, .02), (1, (.20, -4.75, 1.32), (.22, 0, 1.38), 32, -.01)], {}, lab=dict(a=[(0, .32), (.5, .16), (1.0, .30), (1.6, .18)], pull=[(0, .85), (.5, 1.0), (1.0, .55), (1.4, .92)], hot=[(0, .6), (.5, 1.0), (1.0, .75), (1.4, 1.0)], sh=2.2), arrows=[("big", [(0, .30), (.5, .98)], (-.62, -.35, 2.15), (0, -1), 1.1), ("small", [(.7, 0), (1.0, .36)], [(.5, (.86, -.35, 1.80)), (1.0, (.84, -.35, 1.98)), (1.6, (.88, -.35, 1.80))], (0, -1), .75)], hit=[.5, 1.0], hitk=.6),
 # back on the street: you lift your arm, poke your own elbow, then look at us, deadpan
 sh(("s6", None, A), "elbowlook", "street", "gold", [(0, (-1.55, -3.1, 1.30), (-.70, 0, 1.40), 38, .02), (1, (-1.45, -2.7, 1.32), (-.72, 0, 1.42), 42, -.01)], dict(Y=[(0, "nknock", -.80, 0, -40), (.20, "elone", -.80, 0, -64, .45), (.80, "elone2", -.80, 0, -64, .40), (1.40, "elonecam", -.80, 0, -66, .60)]), raw=1, focus="Y", fstop=2.4),
 # ---- s7, s8: push
 # you set your feet and throw both hands on the hood: thump
 sh(("s7", None, A), "push", "street", "gold", [(0, (-2.0, -3.9, 1.0), (-.30, 0, .95), 33, .03), (1, (-1.8, -3.5, .95), (-.25, 0, .90), 36, -.02)], dict(Y=[(0, "elonecam", -.80, 0, -60), (.15, "brace", -.58, 0, 0, .22), (.65, "brace2", -.58, 0, 0, .25)]), grab=dict(Y=(0., "hood")), hit=[.38], hitk=.6, raw=1, kit=dict(p=(.24, -.20, 0), k=.53, look=[(0, -.5), (.8, -.2), (1.6, -.6)], tilt=[(0, .1), (.9, -.2), (1.8, .15)])),
 # two glowing arrows the same size: yours into the car, the car's back into you; you strain, nothing wins
 sh(("s8", None, A), "back", "street", "gold", [(0, (-1.2, -4.6, 1.15), (-.15, 0, 1.05), 31, .0), (1, (-1.0, -4.2, 1.15), (-.15, 0, 1.05), 33, .02)], dict(Y=[(0, "brace2", -.58, 0, 0), (.45, "brace", -.58, 0, 0, .40), (1.00, "brace2", -.58, 0, 0, .30), (1.60, "brace3", -.58, 0, 0, .22), (2.05, "brace", -.58, 0, 0, .40), (2.60, "brace2", -.58, 0, 0, .30), (3.10, "brace", -.58, 0, 0, .40)]), grab=dict(Y=(0., "hood")), car=dict(a=0, sh=[(0, .002), (.5, .009), (.95, .002), (1.5, .009), (2.0, .002), (2.55, .009), (3.2, .003)]), shiver=dict(Y=.010), sweat=("Y", 1.2, 4), arrows=[("you", [(.1, 0), (.5, .56), (1.2, .64), (1.9, .54), (2.6, .64), (3.3, .56)], (-1.46, -.60, 1.00), (1, 0), 1.0), ("car", [(.7, 0), (1.1, .56), (1.5, .52), (2.2, .64), (2.9, .54), (3.4, .62)], (.76, -.85, .98), (-1, 0), 1.0)], raw=1, kit=dict(p=(.24, -.20, 0), k=.53, look=[(0, -.5), (.8, -.2), (1.6, -.6)], tilt=[(0, .1), (.9, -.2), (1.8, .15)])),
 # your shoes skid backwards, you stretch out flat and belly-flop onto the road: dust
 sh(("s8", "shoes", A), "slip", "street", "gold", [(0, (-2.0, -3.5, .65), (-.50, 0, .85), 32, .02), (.4, (-1.45, -3.3, .50), (-1.05, 0, .55), 32, .0), (1, (-1.35, -3.2, .60), (-1.36, 0, .42), 33, -.03)], dict(Y=[(0, "brace", -.58, 0, 0), (.12, "pushslide", -1.02, 0, 0, .3), (.40, "kneel", -1.14, 0, 0, .14), (.54, "fours", -1.28, 0, 0, .12), (.68, "belly", -1.46, 0, 0, .12), (1.0, "belly2", -1.46, 0, 0, .3), (1.35, "belly", -1.46, 0, 0, .4)]), ldir=dict(Y=(.25, .35)), grab=dict(Y=(0., "hood")), hit=[.68], hitk=1.0, stop=[(.68, 2)], puff=[(.68, -1.25, -.1, .03, .8), (.30, -1.62, .0, .02, .45)], sweat=("Y", 0, .5), slide=1, raw=1, noant=1, blur=.45, kit=dict(p=(.24, -.20, 0), k=.53, look=[(0, -.5), (.8, -.2), (1.6, -.6)], tilt=[(0, .1), (.9, -.2), (1.8, .15)])),
 # ---- s9: grip is weight and shoes
 # low on your shoes: you rock from foot to foot; a yellow arrow presses straight down on them (your weight)
 sh(("s9", None, A), "soles", "street", "gold", [(0, (-2.75, -2.9, .50), (-1.35, 0, .44), 31, .02), (.30, (-2.15, -2.1, .38), (-1.15, 0, .44), 31, .0), (1, (-1.60, -1.40, .28), (-1.10, 0, .34), 32, -.02)], dict(Y=[(0, "fours2", -1.40, 0, 0), (.18, "squatup", -1.20, 0, -15, .28), (.54, "rockl", -1.10, 0, -50, .32), (1.15, "rockr", -1.10, 0, -50, .4), (1.65, "rockl", -1.10, 0, -50, .4), (2.15, "rockr", -1.10, 0, -50, .4)]), arrows=[("down", [(.95, 0), (1.25, .40), (1.8, .32), (2.4, .42)], (-1.18, -.34, .62), (0, -1), .62)], fstop=2.4, raw=1, noant=1),   # he is still down where the fall left him and gets up while the camera comes down to his shoes; the drawn shadow falls away from us, so it never crosses a sole
 # you flex both arms, proud, while your shoes glide slowly backwards and you do not notice
 sh(("s9", "Not", A), "flex", "street", "gold", [(0, (-1.95, -3.0, .75), (-1.15, 0, 1.12), 34, .0), (1, (-2.3, -2.8, .75), (-1.45, 0, 1.10), 35, .02)], dict(Y=[(0, "rockl", -1.10, 0, -50), (.18, "flexs", -1.10, 0, -92, .25), (.55, "flexs2", -1.23, 0, -92, .3), (.95, "flexs", -1.37, 0, -92, .3), (1.35, "flexs2", -1.50, 0, -92, .3)]), slide=1, raw=1),
 # ---- s10, s11: under it
 # "Fine." you shrug, walk back to the car, squat at the bumper and lift its nose a little
 sh(("s10", None, A), "under", "street", "gold", [(0, (-2.45, -4.4, .95), (-.80, 0, .95), 31, .02), (1, (-.95, -4.0, .75), (-.10, 0, .85), 33, -.02)], dict(Y=[(0, "flexs2", -1.50, 0, -92), (.12, "shrug", -1.50, 0, -50, .28), (.62, "walkup", -.56, 0, 0, .68), (1.30, "underset", -.56, 0, 0, .30), (1.75, "underdeep", -.56, 0, 0, .30)]), car=dict(a=[(0, 0), (1.80, 0), (2.20, .06)], sh=[(1.70, 0), (1.90, .006)]), grab=dict(Y=([(0, 0), (1.42, 0), (1.65, 1)], ("bump", "under", -287, 713))), sweat=("Y", 1.7, 3), kit=dict(p=(.24, -.20, 0), k=.53, look=[(0, -.5), (.8, -.2), (1.6, -.6)], tilt=[(0, .1), (.9, -.2), (1.8, .15)])),
 # MUSIC DROP: you stand up in one push and the car's nose swings high over you; dust jumps off the road
 sh(("s10", "stand", A), "stand", "street", "gold", [(0, (-.60, -3.9, .55), (-.10, 0, 1.05), 30, .04), (1, (-.50, -4.4, .50), (.05, 0, 1.30), 30, -.02)], dict(Y=[(0, "underdeep", -.56, 0, 0), (.10, "upstand", -.56, 0, 0, .48), (.85, "upstrain", -.56, 0, 0, .30)]), car=dict(a=[(0, .06), (.12, .05), (.6, .47), (.75, .44), (.95, .45)], sh=[(.6, 0), (.8, .006)]), grab=dict(Y=([(0, 1), (.2, 1), (.55, .85)], ("bump", "under", -287, 713))), hit=[.15], hitk=1.1, puff=[(.15, -.25, -.1, .03, .7)], noant=1, kit=dict(p=(.24, -.20, 0), k=.53, look=[(0, -.5), (.8, -.2), (1.6, -.6)], tilt=[(0, .1), (.9, -.2), (1.8, .15)])),
 # the weight runs down through you: five small lights along the back, then the knees, then the feet; each time your back is squeezed shorter and you sink
 sh(("s11", None, A), "spine", "street", "gold", [(0, (-.62, -3.7, 1.10), (-.10, 0, 1.15), 34, .02), (.5, (-.58, -3.4, .85), (-.10, 0, .92), 35, .0), (1, (-.55, -3.2, .55), (-.10, 0, .62), 36, -.02)], dict(Y=[(0, "strainb", -.08, 0, 0), (.42, "loada", -.08, 0, 0, .28), (1.22, "loadb", -.08, 0, 0, .28), (2.22, "loadc", -.08, 0, 0, .28), (2.95, "loada", -.08, 0, 0, .5)]), car=dict(a=[(0, .45), (.42, .45), (.66, .425), (1.22, .43), (1.46, .40), (2.22, .405), (2.46, .385), (2.8, .40)], sh=.007), grab=dict(Y=(1., "bump")), load=dict(press=[(0, 0), (.42, 0), (.62, .28), (.90, .16), (1.22, .17), (1.42, .30), (1.75, .19), (2.22, .20), (2.42, .33), (2.8, .22), (2.95, .22), (3.45, .04)], spine=.45, knee=1.25, foot=2.25), sweat=("Y", 0, 5), shiver=dict(Y=.008), kit=dict(p=(.24, -.20, 0), k=.53, look=[(0, -.5), (.8, -.2), (1.6, -.6)], tilt=[(0, .1), (.9, -.2), (1.8, .15)])),
 # low: two small shoes under half a car; the kitten sits right beside them and looks up
 sh(("s11", "two", A), "feet", "street", "gold", [(0, (-.75, -1.9, .28), (.10, 0, .27), 42, .02), (1, (-.56, -1.68, .26), (.16, 0, .26), 42, -.02)], dict(Y=[(0, "loada", -.08, 0, 0), (.5, "strainb", -.08, 0, 0, .4)]), car=dict(a=.40, sh=.007), grab=dict(Y=(1., "bump")), load=dict(press=.04, spine=-9, knee=-9, foot=-9), kit=dict(p=(.28, -.36, 0), a=-.30, k=.53, look=[(0, .3), (.5, -.35), (1.2, .1)], tilt=[(0, 0), (.7, -.3)]), shiver=dict(Y=.008), fstop=2.4),
 # ---- s12, s13: the girl and the jack
 # you sag under the car; a little girl in yellow strolls in from the left, pulling a blue jack by its long handle
 sh(("s12", None, A), "girl", "street", "gold", [(0, (-2.5, -5.3, 2.75), (-1.20, 0, .62), 30, .0), (1, (-2.2, -4.9, 2.65), (-1.05, 0, .60), 31, .02)], dict(Y=[(0, "strainb", -.08, 0, 0), (.4, "crouchlook", -.40, 0, 0, .6), (1.1, "holdfwd", -.62, .12, 0, .5)], G=[(0, "gwalk0", -3.18, -.24, 0), (.02, "gwalk2", -2.12, -.24,0, 1.45), (1.75, "gsmug", -2.12, -.24,0, .3)]), car=dict(a=[(0, .40), (1.3, .24)], sh=.006), grab=dict(Y=(1., "bump"), G=(1., "handle", (1,))), jack=dict(x=[(0, -1.70), (.02, -1.70), (1.47, -.64)], y=-.46, h=.42, len=1.32, on=0, pad=.17), sweat=("Y", 0, 3), kit=dict(p=(.26, .15, 0), k=.53, look=[(0, -.5), (.9, -.1), (1.8, -.6)], tilt=[(0, .1), (1.0, -.2)])),
 # she rolls the jack under the car's nose; the pad touches (.60), the car stops trembling and rises (.74): the jack has it, and you let go
 sh(("s12", "car", A), "jack", "street", "gold", [(0, (-1.68, -4.5, 1.75), (-.91, -.1, .80), 32, .03), (1, (-1.30, -4.1, 1.45), (-.62, -.1, .74), 32, -.01)], dict(Y=[(0, "holdfwd", -.62, .12, 6), (.66, "jrel", -.62, .12, -6, .24)], G=[(0, "gsmug", -2.12, -.24,0), (.05, "gpush", -1.62, -.24,0, .37), (.44, "gpump2", -1.62, -.24, 0, .10), (.54, "gpump", -1.62, -.24, 0, .10), (.64, "gpump2", -1.62, -.24, 0, .12), (.80, "gpump", -1.62, -.24, 0, .16)]), car=dict(a=[(0, .24), (.60, .24), (.74, .255)], sh=[(0, .006), (.60, .006), (.70, 0)]), grab=dict(Y=([(0, 1), (.66, 1), (.80, 0)], "bump"), G=(1., "handle", (1,))), jack=dict(x=[(0, -.64), (.05, -.64), (.42, -.14)], y=-.46, h=[(0, .42), (.42, .42), (.52, .30), (.62, .42), (.74, .30), (.94, .42)], len=1.32, on=0, pad=[(0, .17), (.40, .17), (.60, .748), (.74, .781)]), hit=[.62], hitk=.35, kit=dict(p=(.26, .55, 0), k=.53, look=[(0, -.5), (.9, -.1), (1.8, -.6)], tilt=[(0, .1), (1.0, -.2)])),
 # one hand on the long handle, she pumps, bored; click by click the car rises on the jack alone; your open hands stay well clear of the bumper
 sh(("s13", None, A), "pump", "street", "gold", [(0, (-1.00, -4.3, 1.15), (-.62, 0, .90), 30, .0), (1, (-.90, -3.9, 1.10), (-.60, 0, .80), 31, .02)], dict(Y=[(0, "jrel", -.62, .12, -6), (.20, "jrel2", -.62, .12, -12, .35), (.80, "letgo", -.50, .60, -30, .38)], G=[(0, "gpump", -1.62, -.24, 0), (.14, "pumpdn", -1.62, -.24,0, .22), (.38, "pumpup", -1.62, -.24,0, .22), (.60, "pumpdn", -1.62, -.24,0, .22), (.88, "gpump", -1.62, -.24,0, .26)]), car=dict(a=[(0, .255), (.28, .255), (.50, .292), (.74, .292), (.96, .33)]), grab=dict(G=(1., "handle", (1,))), jack=dict(x=-.14, y=-.46, len=1.32, h=[(0, .42), (.24, .60), (.50, .25), (.72, .60), (.96, .25), (1.24, .42)]), kit=dict(p=(.26, .55, 0), k=.53, look=[(0, -.5), (.9, -.1), (1.8, -.6)], tilt=[(0, .1), (1.0, -.2)])),
 # the kitten trots out from under the raised car, behind the jack, to you; you step back behind the handle, kneel and reach for it: nothing touches the handle
 sh(("s13", "works", A), "free", "street", "gold", [(0, (-2.20, -4.1, 2.25), (-.62, .10, .58), 30, .02), (1, (-2.00, -3.6, 1.95), (-.50, .30, .50), 31, -.02)], dict(Y=[(0, "letgo", -.50, .60, -30), (.12, "kneelw", -.20, 1.0, -111, .50), (.95, "scoop", -.20, 1.0, -111, .35)], G=[(0, "gtwo", -1.62, -.28,-10), (.40, "gtwoup", -1.62, -.28,-14, .3), (1.0, "gtwonod", -1.62, -.28, -14, .4)]), car=dict(a=.33), jack=dict(x=-.14, y=-.46, h=[(0, .42), (.35, .52)], len=1.32), grab=dict(G=(1., "handle")), kit=dict(p=[(0, (.26, .55, 0)), (.06, (.26, .55, 0)), (.50, (-.04, .42, 0)), (1.0, (-.44, .40, 0))], a=[(0, -.6), (.12, -1.17), (.45, -1.17), (.60, -2.0), (.92, -2.0), (1.2, -.3)], walk=[(0, 0), (.12, 1), (.95, 1), (1.1, 0)], k=.53, look=[(0, .3), (1.0, -.2), (1.4, .1)])),   # from the high left the arm and the handle of the jack open like a V, and the whole way of the kitten lies inside it
 # ---- s14: you'd need more superpowers
 # kneeling, you pick the kitten up and stand, worn out, holding it; the girl gives a smug little nod beside her jack
 sh(("s14", None, A), "end", "street", "gold", [(0, (-1.95, -3.8, 1.45), (-.72, 0, .95), 31, .02), (.35, (-1.90, -3.6, 1.45), (-.68, 0, 1.12), 32, .0), (1, (-1.88, -3.45, 1.45), (-.76, 0, 1.18), 33, -.01)], dict(Y=[(0, "scoop", -.20, 1.0, -111), (.28, "hold0", -.20, 1.0, -111, .30), (.58, "hold1", -.20, 1.0, -111, .45), (1.15, "hold2", -.20, 1.0, -111, .35), (1.80, "hold1", -.20, 1.0, -111, .35), (2.30, "hold2", -.20, 1.0, -111, .35)], G=[(0, "gtwo", -1.62, -.28,-14), (.5, "gtwoup", -1.62, -.28,-14, .3), (1.2, "gtwonod", -1.62, -.28,-10, .3), (1.8, "gtwo", -1.62, -.28,-14, .35), (2.3, "gtwoup", -1.62, -.28,-14, .3)]), car=dict(a=.33), jack=dict(x=-.14, y=-.46, h=.52, len=1.32), grab=dict(G=(1., "handle")), kit=dict(p=[(0, (-.44, .40, 0)), (.04, (-.44, .40, 0)), (.17, (-.40, .49, .46)), (.28, (-.352, .605, .395)), (.32, (-.352, .605, .395)), (.56, (-.326, .67, .60)), (.60, (-.326, .67, .60)), (1.03, (-.312, .708, .94))], a=-.3, k=.53, look=[(0, .2), (.7, -.6), (1.5, .5), (2.2, -.4), (3, .3)], tilt=[(0, 0), (.8, .3), (1.6, -.3), (2.4, .2), (3.2, -.2)])),
 # goes on from the last picture of "end" without a jump (same camera, places and poses): you set the kitten down, it trots off, you walk to the bumper and take the car,
 # the girl rolls the jack away to the left, and you lift the nose up into the very first picture
 sh(("s14", "superpowers", A), "loop", "street", "gold", [(0, (-1.88, -3.45, 1.45), (-.76, 0, 1.18), 33, -.01), (.36, (-1.95, -4.2, 2.45), (-.52, 0, .80), 31, .0), (1, *HOLDCAM[0][1:])], dict(Y=[(0, "hold2", -.20, 1.0, -111), (.04, "letdown", -.20, 1.0, -111, .24), (.42, "walkup", -.52, .42, -40, .56), (1.00, "backstand", -.20, .10, 0, .30), (1.62, "backsquat", -.13, 0, 0, .34), (2.00, "backstand", -.13, 0, 0, .35), (2.38, "holdup", -.13, 0, 0, .45), (2.90, "holdshk", -.13, 0, 0, .3), (3.25, "holdup", -.13, 0, 0, .35)], G=[(0, "gtwogrip", -1.62, -.28, -14), (1.06, "gpull", -1.66, -.28, 180, .30), (1.42, "gpull", -4.10, -.28, 180, 1.38)]), car=dict(a=[(0, .33), (1.32, .33), (1.50, .315), (1.70, .315), (1.98, .29), (2.45, .43), (2.85, .50), (3.10, .485), (3.45, .50)], sh=[(0, 0), (1.18, 0), (1.40, .008), (3.0, .010), (3.5, .008)]), grab=dict(Y=([(0, 0), (1.06, 0), (1.26, .9), (2.4, .8)], ("under", "bump", -.05, 2.45)), G=(1., "handle", (0,))), jack=dict(x=[(0, -.14), (1.36, -.14), (2.74, -2.60)], y=-.46, h=[(0, .52), (1.28, .52), (1.46, .42)], len=1.32, on=0, pad=[(0, .938), (1.28, .938), (1.42, .17)]), kit=dict(p=[(0, (-.312, .708, .94)), (.04, (-.312, .708, .94)), (.22, (-.336, .628, .75)), (.34, (-.60, .56, .80)), (.50, (-.92, .54, 0)), (.56, (-.96, .54, 0)), (1.80, (-2.80, .54, 0))], a=[(0, -.3), (.10, -.3), (.30, -1.57)], walk=[(0, 0), (.22, 0), (.34, 1)], look=[(0, .1), (.5, 0)], k=.53), sweat=("Y", 1.9, 3.1), shiver=dict(Y=.010), hand=1.1),
]
def ev(s, t, k, **o): return dict(s=s, t=t, k=k, **o)
EVENTS = [ev("drop", .62, "slam", p=(.6, 0, .1)), ev("push", .38, "thump", p=(0, -.2, .75)), ev("slip", .68, "slam", p=(-1.0, 0, .1)), ev("stand", 0, "drop"), ev("stand", .15, "whoosh"), ev("spine", .45, "ring"), ev("spine", 1.25, "ring"), ev("spine", 2.25, "ring"),
          ev("jack", .60, "click"), ev("pump", .32, "click"), ev("pump", .78, "click"), ev("free", .2, "meow"), ev("loop", 2.0, "whoosh")]
