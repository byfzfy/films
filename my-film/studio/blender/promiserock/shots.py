"""In This Town, Every Promise Turns Into A Rock. Story: src/films/promiserock/STORY.md"""
from cinema import *
from mathutils import Matrix
import acts
# the big hammer lies between both fists: low in front of her while she sneaks, over her head before the hit, low again when she sees the words
acts.POSES.update(hamwalk=acts.P(hip=(-.04, 0, .84), lean=.26, hands=acts.sym(.46, .13, 1.12), feet=acts.ST, nod=-.12, brow=-.6), hamup=acts.P(hip=(-.06, 0, .92), lean=-.16, hands=acts.sym(.16, .24, 1.92), feet=[(.30, .15, 0), (-.26, -.17, 0)], brow=-.7), hamlow=acts.P(hip=(-.02, 0, .92), lean=.10, hands=acts.sym(.44, .13, 1.00), feet=acts.ST, nod=-.05))
acts.HANDS.update({k: ("fist", "fist") for k in ("hamwalk", "hamup", "hamlow")})
HAM = lambda deg, up=.12: Matrix.Translation((-.05, 0, 0)) @ Matrix.Rotation(math.radians(deg), 4, "Y") @ Matrix.Translation((0, 0, up))
BODY = "classic"; WIDE = False; SIZE = dict(Bo=1., Mia=.96, Kid=.78, Ben=.88, May=1., Dad=1.06, Ga=.86, Gb=.86); HEAD, TAIL = .12, .35; VOICE = {}
GAP = dict(s2=.08, s3=.16, s4=.18, s5=.14, s6=.12, s7=.20, s8=.18, s9=.20, s10=.16, s11=.32, s12=.45, s13=.30, s14=.35, s15=.55, s16=1.0, s17=.35, s18=.20)
def sh(at, key, cam, act, **k): return dict(at=at, key=key, set=k.pop("set", "yard"), cam=cam, act=act, hold=k.pop("hold", {}), **k)
FAR = (0, 0, -40); BACK = ("Dad", "back", Matrix.Translation((-.92, 0, .38)) @ Matrix.Rotation(math.pi, 4, "Z"))
SHOTS = [
    # s1: he promises, and the rock is already falling in the first picture
    sh(0, "fall", push((.62, -4.55, 1.42), (.30, .1, 1.36), 42, "we are close enough to feel the weight arrive", by=.12),
       dict(Bo=[(0, "idle", -.15, .1, -58), (.26, "heavy", -.15, .1, -62, .12), (.95, "carry", -.15, .1, -66, .4)], Mia=[(0, "idle", 1.12, .55, -140), (.34, "idle", 1.24, .60, -130, .16)]),
       hold=dict(pay=[(0, (.05, -.30, 2.70)), (.05, ("Bo", "both"), .24)]), face=dict(Bo=[(0, "grin"), (.27, "shocked"), (1.05, "worried")], Mia=[(0, "happy"), (.32, "shocked"), (1.05, "smug")]),
       eyes=dict(Bo=[(0, "Mia"), (.3, "pay"), (1.0, "camera")], Mia=[(0, "Bo"), (.35, "pay"), (1.2, "camera")]), hit=[.29], puff=[(.32, -.2, -.35, .02, .6)], walk="slow", focus="Bo", fstop=4),
    # s2: everybody carries
    sh(("s2", None, -.04), "all", hold((.50, -4.6, 1.60), (.30, .1, 1.30), 40, "the whole street passes us, everybody has one"),
       dict(Mia=[(0, "carry", -.35, .1, -52), (.02, "carry", .35, -.25, -52, 1.55)], Kid=[(0, "carry", .85, -.45, -52), (.02, "carry", 1.35, -.85, -52, 1.55)], Bo=[(0, "carry", -1.35, .9, -52), (.02, "carry", -.65, .5, -52, 1.55)]),
       hold=dict(call=[(0, ("Mia", "both"))], peb=[(0, ("Kid", "both"))], pay=[(0, ("Bo", "both"))]), face=dict(Mia="worried", Kid="bored", Bo="worried"), eyes=dict(Kid=[(0, "camera")]), walk="slow", focus="Mia", fstop=5),
    # s3: the brother says it, then March comes and nothing has changed but the mess
    sh(("s3", None, -.06), "say", push((.30, -3.5, 1.30), (.05, .3, 1.10), 42, "he is so sure of himself", by=.10), dict(Ben=[(0, "idle", 0, .3, -84), (.45, "shrug", 0, .3, -84, .18), (1.45, "heavy", 0, .3, -84, .12)]),
       set="room", look="room_day", hold=dict(mess=[(0, (.1, 1.2, 0))], clean=[(0, (0, -.05, 3.4)), (1.24, ("Ben", "both"), .22)]), face=dict(Ben=[(0, "smug"), (.4, "grin"), (1.46, "shocked")]), eyes=dict(Ben=[(0, "camera"), (1.3, "clean")]), hit=[1.47], focus="Ben", fstop=4),
    sh(("s3", "That", -.08), "march", push((-.20, -3.3, 1.45), (.0, .3, 1.16), 42, "the same boy, the same rock, much more mess", by=.12), dict(Ben=[(0, "carry", 0, .3, -84)]),
       set="room", look="room_day", hold=dict(heap=[(0, (-.95, 1.30, 0))], mess=[(0, (.9, .1, 0, 70))], clean=[(0, ("Ben", "both"))]), face=dict(Ben="asleep"), focus="Ben", fstop=4),
    # s4: the mayor
    sh(("s4", None, -.06), "mayor", hold((.50, -5.9, 1.75), (-.42, .2, 1.36), 40, "one still picture, the pile does the talking"), dict(May=[(0, "wave", -1.15, .55, -70)]),
       hold=dict(barrow=[(0, (.25, .10, 0, -28))], peb=[(0, (.34, -.02, 1.86, -70)), (.18, (.62, -.95, .24, -80), .42, .10, 1)]), face=dict(May=[(0, "grin"), (.72, "embarrassed")]), eyes=dict(May=[(0, "camera"), (.45, "peb"), (.95, "camera")]), walk="calm", focus="May", fstop=6),
    # s5: too heavy? she throws it down, it is dust, she is light
    sh(("s5", None, -.06), "break", hold((.30, -4.4, 1.40), (.05, .1, 1.24), 42, "we stay, so that the rock can hit the ground in front of us"), dict(Mia=[(0, "heavy", 0, .2, -80), (.55, "throwup", 0, .2, -80, .30), (.88, "throwout", 0, .2, -80, .28), (1.36, "celebrate", 0, .2, -80, .42)]),
       hold=dict(call=[(0, ("Mia", "both")), (.92, (.05, -.70, .20), .16), (1.09, FAR, .001)]), face=dict(Mia=[(0, "worried"), (.60, "furious"), (1.25, "laugh")]), jump=dict(Mia=[(1.42, .45, .45)]), hit=[1.08],
       fx=[dict(k="debris", t=1.08, at=(.05, -.70, .15), cols=["#8f8a96", "#a19ca8", "#76717e"]), dict(k="smoke", t=1.08, at=(.05, -.70, .1))], puff=[(1.08, .05, -.7, .05, 1.)], walk="calm", focus="Mia", fstop=5),
    # s6: and the mayor?
    sh(("s6", None, -.06), "monday", push((.45, -5.3, 1.60), (-.10, .2, 1.28), 42, "we find him in the cloud", by=.10), dict(May=[(0, "hips", -.55, .35, -76)]),
       hold=dict(empty=[(0, (.75, .35, 0, -28))]), fx=[dict(k="dust", at=(-.2, -.1, .1), size=1.2), dict(k="smoke", t=0, at=(.7, .1, .6))], face=dict(May=[(0, "smug"), (.8, "grin")]), eyes=dict(May=[(0, "camera")]), walk="calm", focus="May", fstop=6),
    # s7: dad's rock
    sh(("s7", None, -.06), "dad", crane((.25, -4.7, .80), (.0, .5, 1.0), ((.25, -4.9, 1.45), (.0, .5, 1.50)), 32, "we look up along it, it does not end", t=(.05, .8)), dict(Dad=[(0, "heavy", .10, .35, -84)], Kid=[(0, "hips", -1.15, -.35, -60)]),
       set="kit", look="room_day", hold=dict(big=[(0, BACK)], fridge=[(0, (1.42, 1.45, 0, -90))]), face=dict(Dad=[(0, "happy"), (1.2, "grin")], Kid=[(0, "embarrassed")]), eyes=dict(Dad=[(0, "camera")], Kid=[(0, "Dad"), (1.2, "camera")]), focus="Dad", fstop=6),
    # s8: late, stuck, but there
    sh(("s8", None, -.06), "late", hold((-.6, -4.4, 1.35), (.05, 1.2, 1.30), 36, "the boy waits in front, the rock is a dot behind him"), dict(Kid=[(0, "hips", -.45, -.4, -76)], Dad=[(0, "heavy", .85, 7.2, -90), (.02, "heavy", .75, 5.4, -90, 1.6)]),
       set="race", hold=dict(big=[(0, BACK)]), face=dict(Kid="bored", Dad="worried"), eyes=dict(Kid=[(0, "camera")]), gest=dict(Kid=[(.35, "shake")]), focus="Kid", fstop=9),
    sh(("s8", "He", .0) if 0 else ("s8", "gets", -.16), "stuck", hold((.25, -4.6, 1.30), (0, .2, 1.32), 38, "he does not fit, and we do not help"), dict(Dad=[(0, "heavy", 0, -.10, -88), (.35, "pushhard", 0, -.22, -88, .25), (.75, "heavy", 0, -.08, -88, .2)]),
       set="race", hold=dict(gate=[(0, (0, .35, 0))], big=[(0, BACK)]), face=dict(Dad=[(0, "worried"), (.35, "determined"), (.75, "embarrassed")]), eyes=dict(Dad=[(0, "camera")]), shiver=dict(Dad=[(.4, .3)]) if 0 else {}, focus="Dad", fstop=6),
    sh(("s8", "But", -.10), "comes", push((.25, -4.9, 1.45), (-.12, .3, 1.40), 35, "the hall is empty, he is the only one who claps", by=.12), dict(Dad=[(0, "clap", .30, .55, -80)], Kid=[(0, "idle", -.75, -.45, 30)]),
       set="race", hold=dict(big=[(0, BACK)]), face=dict(Dad="laugh", Kid=[(0, "embarrassed"), (.7, "happy")]), eyes=dict(Dad=[(0, "Kid")], Kid=[(0, "Dad")]), focus="Dad", fstop=6),
    # s9: the race
    sh(("s9", None, -.06), "race", hold((.20, -3.9, 1.15), (0, 1.2, 1.34), 37, "low at the finish, everything runs at us"), dict(Ga=[(-.8, "idle", -.55, 6.0, -90), (-.78, "idle", -.60, -1.2, -90, 3.2)], Gb=[(-.8, "idle", .75, 7.0, -90), (-.78, "idle", .80, .0, -90, 3.2)], Dad=[(0, "heavy", .15, 7.6, -90), (.02, "heavy", .15, 6.2, -90, 1.7)]),
       set="race", hold=dict(finish=[(0, (0, .2, 0, -90))], big=[(0, BACK)]), face=dict(Ga="determined", Gb="grin", Dad="worried"), focus="Ga", fstop=9),
    sh(("s9", "After", -.10), "grandmas", push((.20, -4.3, 1.35), (.02, .1, 1.26), 40, "they won, and they show it", by=.10), dict(Ga=[(0, "celebrate", -.50, -.05, -76)], Gb=[(0, "armsup", .62, .10, -100)], Kid=[(0, "hips", 1.35, 1.7, -110)], Dad=[(0, "heavy", -.05, 4.6, -90), (.02, "heavy", -.05, 4.0, -90, 1.)]),
       set="race", hold=dict(finish=[(0, (0, .9, 0, -90))], big=[(0, BACK)]), face=dict(Ga="laugh", Gb="laugh", Kid="angry", Dad="worried"), jump=dict(Ga=[(.25, .4, .28)]), fx=[dict(k="confetti", t=0, at=(0, .2, 1.4), n=120)], focus="Ga", fstop=7),
    # s10: he shouts
    sh(("s10", None, -.06), "yell", push((.35, -2.7, 1.22), (.0, .1, 1.16), 46, "we are the one he shouts at", by=.20), dict(Kid=[(0, "hips", 0, .1, -84), (.40, "throwout", 0, .1, -84, .28)]), set="race", face=dict(Kid=[(0, "angry"), (("s10", "just", 0), "furious")]), eyes=dict(Kid=[(0, "camera")]), focus="Kid", fstop=3),
    # s11: not this one
    sh(("s11", None, -.24), "notthis", push((.30, -3.2, 1.62), (.05, .3, 1.56), 44, "his smile stays, so we look for what is behind it", by=.10), dict(Dad=[(0, "heavy", .05, .3, -82)]), set="race", hold=dict(big=[(0, BACK)]), face=dict(Dad=[(0, "sad"), (.85, "happy")]), gest=dict(Dad=[(.10, "shake")]), eyes=dict(Dad=[(0, "camera")]), focus="Dad", fstop=4),
    # s12: night
    sh(("s12", None, -.34), "hammer", hold((-.35, -5.2, 1.30), (.05, .3, 1.24), 38, "we stand still in the dark and watch him do it"), dict(Kid=[(0, "hamwalk", -1.55, -.10, 0), (.02, "hamwalk", -.72, -.10, 0, 1.5)]),
       look="night", soft=1.7, hold=dict(big=[(0, (.75, .45, 1.02, 40))], sledge=[(0, ("Kid", "both", HAM(24)))]), face=dict(Kid="determined"), eyes=dict(Kid=[(0, "big")]), walk="none", focus="Kid", fstop=6),
    # s13: he stops
    sh(("s13", None, -.24), "stops", push((.10, -4.3, 1.45), (-.10, .2, 1.32), 34, "the hammer is up, then he sees it before we do", by=.12), dict(Kid=[(0, "hamup", -.62, -.55, -24), (.75, "hamlow", -.62, -.55, -18, .4)]),
       look="night", soft=1.7, hold=dict(big=[(0, (.92, .35, 1.02, 172))], sledge=[(0, ("Kid", "both", HAM(-28, .36))), (.75, ("Kid", "both", HAM(30)), .4)]), face=dict(Kid=[(0, "furious"), (.55, "confused"), (1.0, "shocked")]), eyes=dict(Kid=[(0, "big")]), walk="none", focus="Kid", fstop=5),
    # s14: the day he was born
    sh(("s14", None, -.28), "born", push((.25, -4.2, 1.45), (.05, .3, 1.36), 40, "the warmest picture of the film: this is where the weight comes from", by=.16), dict(Dad=[(0, "carry", -.10, -.05, -80)]),
       set="hosp", look="room_day", hold=dict(baby=[(0, ("Dad", "both"))], big=[(0, (.35, 1.35, 4.2, 90)), (.62, (.35, 1.35, 1.02, 90), .26)]), face=dict(Dad=[(0, "relieved"), (.9, "happy")]), eyes=dict(Dad=[(0, "baby")]), hit=[.88], puff=[(.88, .35, 1.1, .05, 1.)], focus="Dad", fstop=6),
    # s15: the writing
    sh(("s15", None, -.30), "words", push((.10, -3.6, 1.22), (.05, .2, 1.22), 31, "nothing but his words", by=.12), dict(Kid=[(0, "idle", -1.02, -.62, 20)]), look="night", soft=1.7, hold=dict(big=[(0, (.12, .75, 1.02, -90))]), face=dict(Kid="sad"), eyes=dict(Kid=[(0, "big")]), walk="none", focus=(.1, -.2, 1.1), fstop=5),
    # s16: you just carry it
    sh(("s16", None, -.36), "sees", hold((.25, -4.4, 1.45), (-.02, .3, 1.38), 34, "they look at each other, nobody has to say it"), dict(Kid=[(0, "idle", -.75, -.35, -30), (.45, "idle", -.75, -.35, 12, .4)], Dad=[(0, "idle", .72, .25, -150)]), look="night", soft=1.7, hold=dict(sledge=[(0, (-1.15, -.75, .16))]), face=dict(Kid=[(0, "sad"), (.8, "cry")], Dad=[(0, "worried"), (.7, "happy")]), eyes=dict(Kid=[(0, "camera"), (.4, "Dad")], Dad=[(0, "Kid")]), walk="none", focus="Kid", fstop=6),
    sh(("s16", "You", -.05) if 0 else ("s16", "just", -.22), "carry", push((.15, -4.5, 1.30), (-.12, .3, 1.44), 33, "he takes it up again, and now we know why", by=.12), dict(Dad=[(0, "heavy", .15, .25, -84), (.5, "hips", .15, .25, -84, .4)], Kid=[(0, "idle", -.95, -.30, 10)]), look="night", soft=1.7, hold=dict(big=[(0, BACK)]), face=dict(Dad="happy", Kid=[(0, "sad"), (.5, "happy")]), eyes=dict(Dad=[(0, "Kid")], Kid=[(0, "Dad")]), walk="none", focus="Dad", fstop=6),
    # s17: next year
    sh(("s17", None, -.12), "push", hold((.75, -3.6, 1.45), (.22, 2.9, 1.34), 33, "we see who carries and who pushes"), dict(Dad=[(-.3, "heavy", .55, 2.9, -12), (-.28, "heavy", 1.35, 2.75, -12, 1.9)], Kid=[(-.3, "pushhard", -1.50, 3.2, -12), (-.28, "pushhard", -.70, 3.05, -12, 1.9)]), set="race", hold=dict(big=[(0, BACK)]), face=dict(Dad="laugh", Kid="determined"), eyes=dict(Kid=[(0, "big")]), focus="Dad", fstop=7),
    sh(("s17", "still", -.30), "last", hold((.15, -5.2, 1.25), (0, .9, 1.42), 36, "same finish, same place, other faces"), dict(Dad=[(0, "heavy", .30, 1.7, -90), (.02, "armsup", .30, .75, -90, .9)], Kid=[(0, "armsup", -.75, 1.2, -90), (.02, "armsup", -.75, .2, -90, .9)], Ga=[(0, "clap", 1.55, -.2, -140)], Gb=[(0, "clap", -1.75, .0, -50)]),
       set="race", hold=dict(finish=[(0, (0, 1.3, 0, -90))], big=[(0, BACK)]), face=dict(Dad="laugh", Kid="laugh", Ga="happy", Gb="happy"), fx=[dict(k="confetti", t=.05, at=(0, .4, 1.8), n=140)], focus="Kid", fstop=8),
    # s18: he promises too
    sh(("s18", None, -.08), "help", push((.20, -4.0, 1.40), (-.0, .1, 1.05), 36, "close enough for a promise, wide enough for his foot", by=.08), dict(Kid=[(0, "idle", -.48, -.20, -60), (("s18", "Ow", 0), "recoil", -.48, -.20, -70, .12)] if 0 else [(0, "idle", -.48, -.20, -60), (1.44, "recoil", -.48, -.20, -72, .14)], Dad=[(0, "hips", .62, .30, -110)]),
       set="race", hold=dict(big=[(0, BACK)], help=[(0, (-.42, -.62, 3.4)), (1.18, (-.42, -.58, .27, -84), .26)]), face=dict(Kid=[(0, "happy"), (1.44, "shocked")], Dad=[(0, "happy"), (1.55, "laugh")]), eyes=dict(Kid=[(0, "Dad"), (1.45, "help")], Dad=[(0, "Kid"), (1.45, "help")]), hit=[1.44], puff=[(1.44, -.42, -.6, .02, .5)], focus="Kid", fstop=5),
]
# ---- girl's voice: the times above were set to the boy's words. This table (second in the scene then -> now, from both recordings) moves every event to the same word of the new voice
WARP = {"fall": [[0.0, 0.0], [0.133, 0.133], [0.293, 0.333], [0.413, 0.473], [0.793, 0.953], [0.973, 1.153], [1.273, 1.453], [1.513, 1.693], [1.733, 1.933], [1.873, 2.073], [2.133, 2.533]], "all": [[0.0, 0.0], [0.373, 0.213], [0.473, 0.313], [0.713, 0.533], [0.873, 0.693], [1.073, 0.873], [1.193, 1.013], [1.333, 1.173], [1.633, 1.567]], "say": [[0.0, 0.0], [0.227, 0.267], [0.387, 0.427], [0.867, 0.927], [1.007, 1.087], [1.147, 1.247], [1.287, 1.387], [1.427, 1.547], [2.033, 2.233]], "march": [[0.0, 0.0], [0.193, 0.133], [0.333, 0.253], [0.473, 0.413], [1.133, 1.033]], "mayor": [[0.0, 0.0], [0.227, 0.267], [0.427, 0.487], [0.627, 0.667], [0.767, 0.787], [1.467, 1.567]], "break": [[0.0, 0.0], [0.227, 0.227], [0.807, 0.827], [1.127, 1.187], [1.387, 1.607], [1.587, 1.847], [1.767, 2.027], [2.3, 2.633]], "monday": [[0.0, 0.0], [0.187, 0.227], [0.347, 0.367], [0.547, 0.547], [0.727, 0.767], [0.947, 1.027], [1.6, 1.8]], "dad": [[0.0, 0.0], [0.267, 0.287], [0.447, 0.467], [0.647, 0.627], [0.827, 0.847], [1.267, 1.327], [1.387, 1.427], [1.687, 1.767], [1.807, 1.887], [2.433, 2.533]], "late": [[0.0, 0.0], [0.287, 0.267], [0.427, 0.407], [0.607, 0.627], [1.233, 1.367]], "stuck": [[0.0, 0.0], [0.153, 0.18], [0.273, 0.32], [0.523, 0.61], [0.783, 0.91], [0.933, 1.1]], "comes": [[0.0, 0.0], [0.16, 0.22], [0.32, 0.38], [0.6, 0.66], [1.3, 1.4]], "race": [[0.0, 0.0], [0.247, 0.207], [0.387, 0.347], [0.567, 0.527], [0.727, 0.727], [0.887, 0.907], [1.367, 1.487], [1.487, 1.607], [1.667, 1.807], [1.867, 2.333]], "grandmas": [[0.0, 0.0], [0.36, 0.253], [0.5, 0.393], [1.067, 1.033]], "yell": [[0.0, 0.0], [0.287, 0.307], [0.407, 0.427], [0.847, 1.047], [1.147, 1.367], [1.287, 1.507], [1.8, 2.033]], "notthis": [[0.0, 0.0], [0.233, 0.233], [0.393, 0.413], [0.553, 0.993], [0.713, 1.213], [0.893, 1.413], [1.4, 2.0]], "hammer": [[0.0, 0.0], [0.333, 0.333], [0.573, 0.553], [0.813, 0.753], [0.933, 0.953], [1.073, 1.113], [1.253, 1.233], [1.393, 1.333], [1.933, 1.967]], "stops": [[0.0, 0.0], [0.233, 0.233], [0.393, 0.393], [0.513, 0.513], [0.673, 0.693], [0.813, 0.833], [0.933, 0.953], [1.073, 1.113], [1.253, 1.293], [1.567, 1.733]], "born": [[0.0, 0.0], [0.267, 0.267], [0.427, 0.407], [0.687, 0.647], [0.807, 0.767], [0.927, 0.887], [1.067, 1.007], [1.187, 1.107], [1.933, 1.933]], "words": [[0.0, 0.0], [0.3, 0.3], [0.46, 0.54], [0.66, 0.78], [0.84, 0.98], [1.833, 2.1]], "sees": [[0.0, 0.0], [0.367, 0.367], [0.507, 0.527], [0.747, 0.927], [1.087, 1.107], [1.3, 1.333]], "carry": [[0.0, 0.0], [0.227, 0.233], [0.367, 0.353], [0.587, 0.573], [1.133, 1.1]], "push": [[0.0, 0.0], [0.133, 0.133], [0.393, 0.433], [0.573, 0.593], [0.753, 0.753], [0.933, 1.167]], "last": [[0.0, 0.0], [0.22, 0.147], [0.46, 0.467], [0.64, 0.627], [1.067, 1.333]], "help": [[0.0, 0.0], [0.227, 0.227], [0.567, 0.347], [0.687, 0.527], [0.847, 0.727], [1.007, 0.907], [1.147, 1.247], [1.507, 1.607], [2.1, 2.433]]}
def _retime(s):
    P = WARP[s["key"]]; r = P[-1][1] / P[-1][0]
    def w(t):
        if not isinstance(t, (int, float)) or t <= 0: return t
        if t >= P[-1][0]: return P[-1][1] + t - P[-1][0]
        i = max(j for j, p in enumerate(P) if p[0] <= t); (a, b), (c, d) = P[i], P[i + 1]; return round(b + (t - a) * (d - b) / (c - a), 3)
    lands = {round(e[0] + e[2], 2): round(w(e[0]) + e[2], 3) for L in s["hold"].values() for e in L if len(e) > 2 and isinstance(e[0], (int, float)) and isinstance(e[2], (int, float))}
    def hit(t): q = [v for k, v in lands.items() if abs(k - t) < .035]; return q[0] if q else w(t)
    for n, L in s["act"].items(): s["act"][n] = [(w(e[0]), *e[1:5], *((round(e[5] * r, 3) if e[5] > 1 else e[5],) if len(e) > 5 else ())) for e in L]
    for f in ("hold", "face", "eyes", "gest", "jump"):
        for n, L in s.get(f, {}).items():
            if isinstance(L, list): s[f][n] = [(hit(e[0]) if len(e) > 1 and e[1] == FAR else w(e[0]), *e[1:]) for e in L]
    if "hit" in s: s["hit"] = [hit(t) for t in s["hit"]]
    if "puff" in s: s["puff"] = [(hit(e[0]), *e[1:]) for e in s["puff"]]
    if "fx" in s: s["fx"] = [dict(e, t=hit(e["t"])) if e.get("t") else e for e in s["fx"]]
for _s in SHOTS: _retime(_s)
