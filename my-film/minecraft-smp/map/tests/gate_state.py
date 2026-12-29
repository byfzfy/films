"""gate_state.py <worldA> <worldB>: per gate, walkable reach from the lock buttons in each world + the cells that differ."""
import sys; sys.path.insert(0, '.'); sys.path.insert(0, 'tests')
from worldbox import Box
import build_null_prison_pack as P
def passable(n):
    b = n.split("[")[0]
    return b in ("minecraft:air", "minecraft:cave_air") or any(k in b for k in ("_sign", "torch", "button", "carpet", "lever", "banner", "redstone_wire", "pressure_plate", "ladder"))
def analyse(W, g, R=12):
    k, bulb, sides = P.GATES[g]
    cx = sum(b[0] for _, b, _ in sides) // 2; cz = sum(b[2] for _, b, _ in sides) // 2
    box = Box(W, cx - R, 104, cz - R, cx + R, 120, cz + R)
    walk = lambda x, y, z: passable(box.get(x, y, z)) and passable(box.get(x, y + 1, z)) and not passable(box.get(x, y - 1, z))
    seeds = [(b[0], y, b[2]) for _, b, _ in sides for y in (109, 110, 111) if walk(b[0], y, b[2])]
    seen = set(seeds); q = list(seeds)
    while q:
        x, y, z = q.pop()
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for dy in (0, 1, -1):
                n = (x + dx, y + dy, z + dz)
                if cx - R <= n[0] <= cx + R and 105 <= n[1] <= 117 and cz - R <= n[2] <= cz + R and n not in seen and walk(*n):
                    seen.add(n); q.append(n)
    return box, seen, box.get(*bulb)
A, B = [f"C:/Users/gabri/AppData/Local/Temp/{r}/u/gametestworld" if not r.startswith("source") else r for r in sys.argv[1:3]]
for g in P.GATES:
    ba, sa, la = analyse(A, g); bb, sb, lb = analyse(B, g)
    closedW, openW, cb, ob = (ba, bb, sa, sb) if len(sa) < len(sb) else (bb, ba, sb, sa)
    newly = sorted(p for p in ob - cb)
    # cells solid in closed world but passable in open world, along the newly reachable frontier
    door = sorted({(x, y, z) for (x, y, z) in newly for yy in (y, y + 1) if not passable(closedW.get(x, yy, z)) and passable(openW.get(x, yy, z)) for _ in [0]})
    doorcells = sorted({(x, yy, z) for (x, y, z) in newly for yy in (y, y + 1) if not passable(closedW.get(x, yy, z)) and passable(openW.get(x, yy, z))})
    print(g, "reachA", len(sa), "reachB", len(sb), "bulbA", la.split('lit=')[1][:5], "bulbB", lb.split('lit=')[1][:5], "closed=", "A" if len(sa) < len(sb) else "B", "door cells:", doorcells[:6], "solid-when-closed:", closedW.get(*doorcells[0]).split('[')[0] if doorcells else None)
