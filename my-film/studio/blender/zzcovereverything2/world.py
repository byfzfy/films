"""The places and things of everything2, unchanged but for two things: under the window of clear ice the black water lies deeper, so a huge hand is not cut off by it, and the open hand has longer, spread fingers with round tips."""
import os; _w = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../everything2/world.py"); _t = open(_w, encoding="utf8").read()
_o = _t[_t.index('        O = [("geo", *tube('):_t.index('        C = [("geo", *tube([(.050 * q')]
for _a, _b in (('g.box((62, 66, .02), (15, 16, -.17), "#050d16", "water", .001, n=1)', 'plate(g, (-16, 46, -17, 49), [W], -.16, "#050d16", "water"); g.box((7, 5, .02), (.15, -3.55, -1.0), "#050d16", "water", .001, n=1)'),
               ('for z in (.0, -.20) for x, y in p]', 'for z in (.0, -.40 if k == "W" else -.20) for x, y in p]'),
               (_o, '        O = [("geo", *fingr((.050 * q, HY - .050, HZ), (.108 * q, HY - (.185 - .030 * abs(q)), HZ), .027)) for q in (-1, -.36, .30, .95)] + [("geo", *fingr((.045, HY - .005, HZ), (.165, HY - .085, HZ), .029))]\n'),
               ('_marks = SP.Stick.marks\n', 'def fingr(a, b, r):\n    a, b = Vector(a), Vector(b); K = [(0, 1), (.35, 1), (.70, .96), (.84, .90), (.93, .70), (.98, .42), (1., .12)]; return tube([a.lerp(b, u) for u, _ in K], [r * q for _, q in K], 16)\n_marks = SP.Stick.marks\n')): assert _t.count(_a) == 1, _a; _t = _t.replace(_a, _b)
exec(compile(_t, _w, "exec"))
