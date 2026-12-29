"""side.py <world> x|z <fixed> a0 a1 y0 y1  - side cut, prints short block names"""
import sys
from worldbox import Box
w, ax, f, a0, a1, y0, y1 = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:8])
bx = Box(w, f, y0, a0, f, y1, a1) if ax == "x" else Box(w, a0, y0, f, a1, y1, f)
ab = {}
def s(n):
    b = n.split("[")[0].split(":")[1]
    if b == "air": return " "
    if b not in ab: ab[b] = chr(ord('A') + len(ab)) if len(ab) < 26 else chr(ord('a') + len(ab) - 26)
    return ab[b]
for y in range(y1, y0 - 1, -1):
    row = "".join(s(bx.get(f, y, a) if ax == "x" else bx.get(a, y, f)) for a in range(a0, a1 + 1))
    print(f"{y:4d} {row}")
print({v: k for k, v in ab.items()})
