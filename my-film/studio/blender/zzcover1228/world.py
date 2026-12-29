"""The place of auto1228, unchanged."""
import os; _w = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../auto1228/world.py")
_t = open(_w, encoding="utf8").read(); _a = 'g.make("ledges", ink=0)'; assert _a in _t
exec(compile(_t.replace(_a, "n and " + _a), _w, "exec"))   # without ledges there is nothing to build
@place("ice0")
def ice0(): ice(0)
