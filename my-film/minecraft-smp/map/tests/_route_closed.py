"""route_check.py: walkable BFS over the real map (gates and cell doors treated as openable) from the hero cell.
Prints which story points are reachable and the gate order along the path."""
import sys, collections, json; sys.path.insert(0, '.')
from worldbox import Box
import build_null_prison_pack as P
X0, X1, Y0, Y1, Z0, Z1 = 10000590, 10001000, 104, 118, 9999840, 10000260
b = Box("source/null_prison/null_prison", X0, Y0, Z0, X1, Y1, Z1)
OPENABLE = set()
for g, (k, bulb, sides) in P.GATES.items():
    d = P.DOOR_CELL[g]
    for dx in (-1, 0, 1):
        for dy in (-3, -2, -1, 0, 1, 2):
            for dz in (-4, -3, -2, -1, 0, 1, 2, 3, 4):
                p = (d[0] + dx, d[1] + dy, d[2] + dz) if g != "g5" else (d[0] + dz, d[1] + dy, d[2] + dx)
                OPENABLE.add((p, g))
GATE_OF = collections.defaultdict(set)
for p, g in OPENABLE: GATE_OF[p].add(g)
def passable(p):
    n = b.get(*p); bn = n.split("[")[0]
    if bn in ("minecraft:air", "minecraft:cave_air") or "iron_door" in bn or "_door" in bn: return True
    if any(k in bn for k in ("_sign", "torch", "button", "carpet", "lever", "banner", "redstone_wire", "pressure_plate", "ladder", "vine", "rail", "lantern", "chain", "fence_gate")): return True
    return False
def gate_pass(p):  # piston-door blocks count as passable (with the key)
    return passable(p) or (False and p in GATE_OF and b.get(*p).split("[")[0] in ("minecraft:smooth_stone", "minecraft:gray_concrete", "minecraft:polished_blackstone_bricks", "minecraft:redstone_block", "minecraft:oak_log", "minecraft:oak_leaves") )
def walk(x, y, z):
    return gate_pass((x, y, z)) and gate_pass((x, y + 1, z)) and not passable((x, y - 1, z))
start = (10000907, 110, 9999950)
if not walk(*start):
    for y in range(104, 117):
        if walk(10000907, y, 9999950): start = (10000907, y, 9999950); break
print("start", start, walk(*start))
prev = {start: None}; q = collections.deque([start])
while q:
    c = q.popleft(); x, y, z = c
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for dy in (0, 1, -1):
            n = (x + dx, y + dy, z + dz)
            if X0 <= n[0] <= X1 and Y0 + 1 <= n[1] <= Y1 - 2 and Z0 <= n[2] <= Z1 and n not in prev and walk(*n):
                prev[n] = c; q.append(n)
    # ladders / straight drops
    for dy in (1, -1):
        n = (x, y + dy, z)
        if Y0 + 1 <= n[1] <= Y1 - 2 and n not in prev and walk(*n) and ("ladder" in b.get(x, y, z) or dy < 0):
            prev[n] = c; q.append(n)
print("reachable cells", len(prev))
targets = {f"{g} lock": P.GATES[g][2][0][1] for g in P.GATES}
targets.update({"warden chest": P.KEY_CHESTS["exit"], "armory chest": (10000725, 110, 10000169), "west tunnel x<=10000620": None})
def near(t, r=2):
    best = None
    for c in prev:
        if abs(c[0] - t[0]) <= r and abs(c[2] - t[2]) <= r and abs(c[1] - t[1]) <= 3:
            best = c; break
    return best
def path_gates(c):
    seq = []
    while c:
        for g in GATE_OF.get(c, ()):
            if b.get(*c).split("[")[0] not in ("minecraft:air", "minecraft:cave_air") and (not seq or seq[-1] != g): seq.append(g)
        c = prev[c]
    return list(reversed(seq))
for n, t in targets.items():
    if t is None:
        c = min((c for c in prev), key=lambda c: c[0]); ok = c[0] <= 10000620
        print(f"{n:28s} {'YES' if ok else 'no '} westmost x={c[0]} gates-through: {path_gates(c) if ok else ''}")
    else:
        c = near(t); print(f"{n:28s} {'YES' if c else 'no '} {'gates-through: ' + str(path_gates(c)) if c else ''}")
c = min((c for c in prev), key=lambda c: c[0]); path = []
while c: path.append(c); c = prev[c]
path.reverse(); print("path length", len(path))
doors = [p for p in path if "door" in b.get(*p)]
print("iron doors on path:", doors[:20], len(doors))
for i in range(0, len(path), 15): print(i, path[i], b.get(path[i][0], path[i][1]-1, path[i][2]).replace('minecraft:','')[:30])
