"""find_iron_doors.py - find 3x3 iron-block panels (fake 'doors') in the prison. Read-only.
python -X utf8 find_iron_doors.py <world> -> out/iron_doors.json"""
import sys, json, collections
from door_probe import World
W = World(sys.argv[1])
X0, X1, Z0, Z1 = 10000560, 10001440, 9999760, 10000380
iron = set()
for cx in range(X0 >> 4, (X1 >> 4) + 1):
    for cz in range(Z0 >> 4, (Z1 >> 4) + 1):
        secs = W._chunk(cx, cz)
        for sy, (names, idx) in secs.items():
            ids = [i for i, n in enumerate(names) if n.split('[')[0] == 'minecraft:iron_block']
            if not ids: continue
            import numpy as np
            pos = np.nonzero(np.isin(idx, ids))[0]
            for p in pos:
                iron.add((cx * 16 + (p & 15), sy * 16 + (p >> 8), cz * 16 + ((p >> 4) & 15)))
        W.cache.pop((cx, cz), None)
print('iron blocks', len(iron))
# connected components (6-neighbour)
seen = set(); comps = []
for b in iron:
    if b in seen: continue
    st = [b]; seen.add(b); c = []
    while st:
        p = st.pop(); c.append(p)
        for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
            q = (p[0]+d[0], p[1]+d[1], p[2]+d[2])
            if q in iron and q not in seen: seen.add(q); st.append(q)
    comps.append(c)
out = []
for c in comps:
    xs = [p[0] for p in c]; ys = [p[1] for p in c]; zs = [p[2] for p in c]
    box = (min(xs), min(ys), min(zs), max(xs), max(ys), max(zs))
    out.append({'n': len(c), 'box': [int(v) for v in box]})
print(collections.Counter((o['box'][3]-o['box'][0]+1, o['box'][4]-o['box'][1]+1, o['box'][5]-o['box'][2]+1) for o in out).most_common(20))
json.dump(out, open('out/iron_doors.json', 'w'))
