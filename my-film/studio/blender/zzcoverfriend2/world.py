"""The places, rope and things of friend2, unchanged. Only the knife can be drawn bigger (field knifek): a cover is seen 270 pixels wide."""
import os; _w = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../friend2/world.py")
_t = open(_w, encoding="utf8").read(); _a = "m = TR(at) @ Matrix((d, e.cross(d), e)).transposed().to_4x4()"; assert _a in _t
exec(compile(_t.replace(_a, _a + ' @ Matrix.Scale(s.get("knifek", 1.), 4)'), _w, "exec"))
