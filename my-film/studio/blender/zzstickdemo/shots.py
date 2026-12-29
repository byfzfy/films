"""Picture sheet of all places (test film, not a story)."""
from cinema import hold, see
CAST = dict(D="Discipline", L="Laziness")
W = "one look at the whole place"
P = dict(bedroom=((-1.1, -5.4, 1.9), (.1, 1.2, 1.15), 30), gym=((-1.6, -5.6, 1.7), (.2, 1.2, 1.25), 30), street=((-1.8, -6.4, 1.6), (.3, 1.2, 1.55), 30), track=((-2.6, -6.2, 1.5), (.4, 2, 1.5), 30), mountain=((-3.2, -7.0, 1.4), (.9, 1.4, 1.5), 30), hall=((-1.4, -7.4, 1.5), (0, 1.0, 1.7), 30), office=((-1.4, -5.6, 1.9), (.2, 1.2, 1.2), 30), pit=((-2.2, -6.8, 2.2), (.4, 1.4, .9), 30))
LENGTH = 1.0 * len(P)
SHOTS = [dict(at=i, key=k, set=k, cam=hold(*c, W), act=dict(D=[(0, "chest", -.35, .1, -50)], L=[(0, "slump", .75, .3, 230)]), fx=[dict(k="rain")] if k == "street" else [dict(k="embers")] if k == "pit" else []) for i, (k, c) in enumerate(P.items())]
import stick_body; stick_body.on(globals())   # always the last line: arms, shoulders, knees and heads that cannot turn the wrong way, and the joint check in  data
