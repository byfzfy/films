"""The places of auto12252, unchanged. Only a pointing index finger is longer here: a cover is seen 270 pixels wide."""
import os; _w = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../auto12252/world.py")
_t = open(_w, encoding="utf8").read(); _a = "seg = .108 * ln * k / 6;"; _b = "q = ks[j] if j < 4 else ks[0] * .6;"
assert _a in _t and _b in _t
_pt = "(C is None and ks[0] < .1 and ks[1] > .9)"
_c = "[r * k * (1 - .03 * h) for h in range(7)]"; assert _c in _t
_t = _t.replace(_c, f"[r * k * (1 - .03 * h) * (1.45 if j == 0 and {_pt} else 1.) for h in range(7)]")
exec(compile(_t.replace(_b, f"q = ks[j] if j < 4 else (1. if {_pt} else ks[0] * .6);").replace(_a, f"seg = .108 * ln * k / 6 * (2.1 if j == 0 and {_pt} else 1.);"), _w, "exec"))
