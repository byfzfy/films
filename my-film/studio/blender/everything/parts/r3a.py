"""Part r3a: the scenes lampknow, w97. Everything in ../shots.py can be used here as it is. New names begin with r3a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # b22_reach, but the right elbow points down to the quilt, half way to b22_press: so it turns slowly instead of flipping while the hand lies on the pillow, and stays off his face
    r3a_reach=P_(**{**b22_L, "el": [_LIE["el"][0], (1., -.35, .10)]}, yaw=-.70, nod=.25, hands=two((-.02, .18, .14), (-.70, -.44, .30))))
SHOTS = [
    sh(word("s18", "The", -.2), "lampknow", "hill", hold(up(-2.0, -1.13, 3.0), (.75, .68, 2.75), 42, "the lamp is the only witness, so it gets the picture and we keep still"),
       dict(Y=[(-1, "b11_huh", b11_X, 0, -105), (1.05, "ready", b11_X, 0, 0, .45), (1.55, "b8_proud", 14.5, 0, 0, 2.6)]), look="hillclear", feet=USED, focus=(-.80, .95, 2.4), fstop=2.8,
       fx=[dict(k="leaves", n=44, at=(1.4, .8, 1.5), box=(3.0, 1.5, 2.6)), dict(k="leaves", t=0, n=36, at=(-.4, .8, 1.9), box=(2.4, .9, 1.6))]),   # the wind of the last scenes is in the air from the first picture on
    b22_bed(sec(343.2), "w97", "from above he hides from the light", [(-1, "e_awake", *LIE), (.08, "r3a_reach", *LIE, .28), (.42, "b22_press", *LIE, .28), (.92, "b22_away", *LIE, .35)], "97", 1.6, 1.3, ("roomblue", "roomgold", -600., 600.), hold=dict(rag=[(0, b22_PILLOW), (.42, b22_FACE, .28, .12)])),
]
