"""route_keys.py: which story points the hero can walk to from the cell, for a given set of OPEN gates
(all other gates forced closed: their whole piston-door column is treated as solid)."""
import sys, collections, itertools; sys.path.insert(0, '.')
from worldbox import Box
import build_null_prison_pack as P
X0, X1, Y0, Y1, Z0, Z1 = 10000590, 10001000, 104, 118, 9999840, 10000260
b = Box("source/null_prison/null_prison", X0, Y0, Z0, X1, Y1, Z1)
COL = {}
for g in P.GATES:
    d = P.DOOR_CELL[g]
    for dy in (-2, -1, 0, 1):
        for dz in range(-3, 4):
            p = (d[0], d[1] + dy, d[2] + dz) if g != "g5" else (d[0] + dz, d[1] + dy, d[2])
            COL[p] = g
def passable(p):
    bn = b.get(*p).split("[")[0]
    return bn in ("minecraft:air", "minecraft:cave_air") or "door" in bn or any(k in bn for k in ("_sign", "torch", "button", "carpet", "lever", "banner", "redstone_wire", "pressure_plate", "ladder", "vine", "rail", "lantern", "chain"))
def reach(open_gates):
    def ok(p):
        g = COL.get(p)
        if g is not None:
            return g in open_gates
        return passable(p)
    def solid(p):
        g = COL.get(p)
        if g is not None: return g not in open_gates
        return not passable(p) and b.get(*p).split("[")[0] not in ("minecraft:lava", "minecraft:water", "minecraft:fire", "minecraft:magma_block")
    walk = lambda x, y, z: ok((x, y, z)) and ok((x, y + 1, z)) and solid((x, y - 1, z))
    s = (10000907, 110, 9999950); seen = {s}; q = collections.deque([s])
    while q:
        x, y, z = q.popleft()
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for dy in (0, 1, -1):
                n = (x + dx, y + dy, z + dz)
                if X0 <= n[0] <= X1 and Y0 + 1 <= n[1] <= Y1 - 2 and Z0 <= n[2] <= Z1 and n not in seen and walk(*n):
                    seen.add(n); q.append(n)
    return seen
T = {f"{g}": P.GATES[g][2][0][1] for g in P.GATES}
T.update({"WARDEN_CHEST": P.KEY_CHESTS["exit"], "ARMORY": (10000725, 110, 10000169)})
def hits(seen):
    out = [n for n, t in T.items() if any(abs(c[0] - t[0]) <= 2 and abs(c[2] - t[2]) <= 2 for c in seen)]
    if min(c[0] for c in seen) <= 10000620: out.append("WEST_TUNNEL")
    return out
base = reach(set()); print("all closed:", hits(base))
for g in P.GATES:
    print("open", g, "->", sorted(set(hits(reach({g}))) - set(hits(base))))
print("all open:", hits(reach(set(P.GATES))))
for combo in (("g7", "g8"), ("g3", "g7"), ("g3", "g1"), ("g4", "g6"), ("g3", "g5"), ("g8",)):
    print("open", combo, "->", sorted(set(hits(reach(set(combo)))) - set(hits(base))))
s = reach(set()); print("closed-reach x range", min(c[0] for c in s), max(c[0] for c in s), "z", min(c[2] for c in s), max(c[2] for c in s))
