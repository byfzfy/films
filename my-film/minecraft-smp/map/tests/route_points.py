import sys, collections, json; sys.path.insert(0, '.'); sys.path.insert(0, 'tests')
import route_keys as R
import build_null_prison_pack as P
def bfs(open_gates, start):
    ok = lambda p: (R.COL[p] in open_gates) if p in R.COL else R.passable(p)
    solid = lambda p: (R.COL[p] not in open_gates) if p in R.COL else (not R.passable(p) and R.b.get(*p).split("[")[0] not in ("minecraft:lava", "minecraft:water", "minecraft:fire", "minecraft:magma_block"))
    walk = lambda x, y, z: ok((x, y, z)) and ok((x, y + 1, z)) and solid((x, y - 1, z))
    prev = {start: None}; q = collections.deque([start])
    while q:
        x, y, z = q.popleft()
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for dy in (0, 1, -1):
                n = (x + dx, y + dy, z + dz)
                if R.X0 <= n[0] <= R.X1 and R.Y0 + 1 <= n[1] <= R.Y1 - 2 and R.Z0 <= n[2] <= R.Z1 and n not in prev and walk(*n):
                    prev[n] = (x, y, z); q.append(n)
    return prev
def path_to(prev, t, r=2):
    c = min((c for c in prev if abs(c[0]-t[0]) <= r and abs(c[2]-t[2]) <= r and abs(c[1]-t[1]) <= 3), key=lambda c: abs(c[0]-t[0])+abs(c[2]-t[2]), default=None)
    out = []
    while c: out.append(c); c = prev[c]
    return out[::-1]
start = (10000907, 110, 9999950)
p0 = bfs(set(), start)
pg3 = path_to(p0, P.GATES["g3"][2][0][1])
print("cell->G3 len", len(pg3), "end", pg3[-1]); print("  60%:", pg3[int(len(pg3)*0.6)], " 30%:", pg3[int(len(pg3)*0.3)])
p1 = bfs({"g3"}, start); pc = path_to(p1, P.KEY_CHESTS["exit"]); print("cell->warden chest end", pc[-1], "len", len(pc))
pg5 = path_to(p0, P.GATES["g5"][2][0][1]); print("cell->G5 end", pg5[-1], "len", len(pg5))
p2 = bfs({"g5"}, start); pw = path_to(p2, (10000625, 110, 10000065), r=6); print("cell->west end", pw[-1], "len", len(pw))
after = [c for c in pw if c[0] < 10000722]; print("first point past G5:", after[0] if after else None, " point 40 past:", after[min(40, len(after)-1)])
json.dump({"g3_path": pg3, "chest": pc[-1], "g5": pg5[-1], "west": pw}, open("tests/route_points.json", "w"))
