"""Part b1: the scenes hand, wrong, mirror, where. Everything in ../shots.py can be used here as it is. New names begin with b1_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
def b1_feet(w): return [(0, w, 0), (0, -w, 0)]      # close together under the water, where nobody sees them: so he turns on the spot without a sliding foot
POSES = dict(
    b1_hand=P(hip=(0, 0, .11), lean=1.50, nod=.30, feet=sym(-.88, .10, -.10), toe=(1.4, 1.4), hands=two((.50, .24, -.42), (.645, -.13, .515)), el=[(-.5, .5, -.3), (-.78, 0, .47)]),      # Juno under the ice: body deep, forearm and open palm flat against the ice from below
    b1_high=P(**_HO, lean=-.20, nod=.05, hands=sym(.02, .16, 1.93)),                                                              # both fists as far back as they go, before the blow
    b1_feel=P(hip=(-.02, 0, .84), lean=.60, curl=.5, nod=.28, hands=two((.42, .30, .95), (.74, -.14, .96)), feet=b1_feet(.12)),        # flat hand on the ice, head bent: is there anything?
    b1_feel2=P(hip=(-.01, 0, .83), lean=.70, curl=.6, nod=.40, hands=two((.42, .30, .95), (.76, -.10, .96)), feet=b1_feet(.07)),
    b1_seek=P(hip=(.02, 0, .90), lean=.24, nod=.06, hands=two((.28, .40, 1.02), (.32, -.40, 1.06)), feet=b1_feet(.05)),                # searching: chest forward, arms away from the body
    b1_lost=P(hip=(0, 0, .91), feet=b1_feet(.05), lean=-.02, curl=.2, nod=.04, hands=two((.12, .44, 1.00), (.14, -.44, 1.02))),
    b1_fist=P(hip=(0, 0, .91), feet=b1_feet(.05), lean=.04, nod=.15, hands=two((.50, .22, .93), (.12, -.26, 1.90))),
    b1_look=P(hip=(-.05, 0, .89), lean=.34, curl=.6, nod=.46, hands=two((.34, .36, .72), (.46, -.26, .76)), feet=A.APART),        # bent over the water
    b1_touch=P(hip=(-.05, 0, .88), lean=.42, curl=.7, nod=.52, hands=two((.34, .36, .72), (.56, -.24, .66)), feet=A.APART),       # the gloved fingers go into the water
    b1_sunk=P(hip=(-.05, 0, .89), lean=.30, curl=1.0, nod=.62, hands=two((.30, .36, .74), (.36, -.30, .78)), feet=A.APART))
b1_fire, b1_catch = word("s2", "fire") - word("s2", None, -.1), word("s2", "catch") - word("s2", None, -.1)       # seconds inside "mirror"
def b1_seen(p, a, b, lie, off=0.):
    """a thing in the mirror: it comes up through the black water at second a and sinks back at b. Between them it trembles like every picture on water"""
    x, y, z, rx, ry, rz = p; low = (x, y, z - .75, rx, ry, rz); K = [(0, low), (a, low)]; t = a + .28; i = 0
    while t < b: K.append((round(t, 3), (x + .008 * math.sin(i * 2.1 + off), y + .006 * math.sin(i * 1.7 + off), z, rx, ry + 2.2 * math.sin(i * 1.9 + off), rz + 1.6 * math.sin(i * 2.6 + off)))); t += .26; i += 1
    return [*K, (b, K[-1][1]), (b + .30, low), (b + .34, AWAY + (0, 0, 0))]
b1_B = Matrix.Translation((.88, -.12, -.14)) @ RZ(math.radians(14)) @ RY(math.radians(-106))                     # the house upside down for his eyes: its foot far away, its roof toward us
def b1_on(o): v = b1_B @ Vector(o); return (v.x, v.y, v.z, 0, -106, 14)
SHOTS = [
    sh(0, "hand", "lake", push((.0, -4.25, .95), (.0, -2.25, -.13), 26, "her hand is so near that we could touch it, and he, far behind, has his back to it: only we see it. The camera goes along with her because the water does", to=((.92, -4.25, .95), (.84, -2.25, -.13), 26), ease=(.12, .15), hand=.12),
       dict(Y=[st("h_up", 0, .30, 90), (.04, "b1_high", 0, .30, 90, .30), (.38, "h_down", 0, .30, 90, .15), (.98, "h_up", 0, .30, 90, .50), (1.55, "b1_high", 0, .30, 90, .32), (1.90, "h_down", 0, .30, 90, .15)],
            J=[(-1, "b1_hand", -2.177, -3.40, 12), (-.5, "u_hand", 26.323, -3.40, 12, 30.)]),        # the current carries her evenly (.95 m/s), without steps; twice her palm holds on to the ice and is torn off
       z=dict(Y=INW, J=-1.072), scale=dict(J=1.90), jump=dict(J=[(-1., 1000., 0.)]), cling=dict(J=[(.56, .64, "R", (.11, -3.38, -.145)), (1.34, 1.42, "R", (.85, -3.37, -.145))]), fingers=dict(J="open"), hatoff=dict(J=1), hit=[.52, 2.04], hitk=.22,
       fx=[snow(60), dict(k="splash", t=.52, at=(0, 1.0, 0), size=.7), dict(k="shards", t=.52, at=(0, 1.05, .05), n=12, size=1.3, col="#d4ecf8", v=(0, .3, 3.0)), dict(k="splash", t=2.04, at=(0, 1.0, 0), size=.8), dict(k="shards", t=2.04, at=(0, 1.05, .05), n=14, size=1.4, col="#d4ecf8", v=(0, .3, 3.2))], focus=1.25, fstop=9),
    sh(word("s1", "And", -.1), "wrong", "lake", push((1.9, -3.2, .72), (.48, 0, .30), 52, "he feels the ice and looks everywhere, and we already know that she is behind his back", by=.12),
       dict(Y=[st("h_down", .30, 0, 0), (.22, "b1_feel", .30, 0, 0, .38), (.95, "b1_feel2", .30, 0, 0, .55), (1.75, "b1_seek", .28, 0, -30, .42), (2.95, "b1_seek", .28, 0, 54, .50), (3.75, "b1_lost", .28, 0, 70, .60)]),
       z=dict(Y=INW), fx=[snow(80), dict(k="splash", t=0, at=(1.0, -.05, -.10), size=.34, n=16), breath("Y")]),
    sh(word("s2", None, -.1), "mirror", "lake", hold((-1.25, -.95, 1.60), (.50, -.46, -.16), 65, "in the black water he sees everything he can do, and none of it helps"),
       dict(Y=[st("b1_look", -.55, .05, 0), (.08, "b1_touch", -.55, .05, 0, .30), (.55, "b1_look", -.55, .05, 0, .45), (2.75, "b1_sunk", -.55, .05, 0, .50)]), z=dict(Y=INW),
       lay=dict(crate=b1_seen(b1_on((0, 0, 0)), b1_fire - .45, b1_catch - .35, 0), roof=b1_seen(b1_on((-.32, -.286, .44)), b1_fire - .45, b1_catch - .35, 0),
                crane=b1_seen((.28, .28, -.12, -90, 0, 110), b1_catch - .10, 2.88, 0, 1.), glove=b1_seen((.54, -.20, -.11, 0, -90, 14), b1_catch - .16, 2.88, 0, 2.), pencil=b1_seen((.92, -.105, -.12, 0, -90, 14), b1_catch - .16, 2.88, 0, 2.)),
       size=dict(crate=.55, roof=.13, crane=.075, glove=.85, pencil=4.0),
       fx=[dict(k="ring", flat=1, t=.30, at=(.01, -.19, -.17), size=.40, dur=1.5, col="#35587a"), dict(k="flames", t=b1_fire - .25, at=(.44, -.23, .13), n=11, w=.24, size=-.34, dur=b1_catch - .30 - b1_fire + .25), dict(k="ring", flat=1, t=b1_catch - .25, at=(.45, -.25, -.17), size=.42, dur=1.2, col="#35587a"), dict(k="ring", flat=1, t=2.86, at=(.45, -.25, -.17), size=.5, dur=1.4, col="#35587a")]),
    sh(word("s2", "None"), "where", "lake", push((0, -4.2, 7.6), (0, .75, 0), 48, "from above there is only white and one small person", to=((0, -3.8, 12.4), (0, 2.5, 0), 44)),
       dict(Y=[st("b1_seek", 0, 0, 215), (.10, "b1_seek", 0, 0, 130, .80), (1.05, "b1_lost", 0, 0, 55, .75), (1.95, "b1_seek", 0, 0, 0, .55), (2.75, "b1_fist", 0, 0, 0, .50)]), z=dict(Y=INW), fx=[snow(90)]),
]
