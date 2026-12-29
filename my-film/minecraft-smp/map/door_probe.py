"""door_probe.py - find doors that open onto nothing (a wall, the void, or a 1-block dead end).
  python -X utf8 door_probe.py <world> [--out out/door_probe.json]
Read-only."""
import io, json, math, os, struct, sys, zlib, collections
import numpy as np, nbtlib
from scan_world import unpack, state_str

class World:
    def __init__(s, w):
        s.rd = os.path.join(w, "region"); s.cache = {}; s.files = {}
    def _chunk(s, cx, cz):
        k = (cx, cz)
        if k in s.cache: return s.cache[k]
        rx, rz = cx >> 5, cz >> 5
        if (rx, rz) not in s.files:
            p = os.path.join(s.rd, f"r.{rx}.{rz}.mca")
            s.files[(rx, rz)] = open(p, "rb").read() if os.path.exists(p) else None
        b = s.files[(rx, rz)]; secs = {}
        if b:
            i = (cx & 31) + (cz & 31) * 32
            off = struct.unpack(">I", b[4*i:4*i+4])[0]
            if off:
                st = (off >> 8) * 4096; ln = struct.unpack(">I", b[st:st+4])[0]
                c = nbtlib.File.parse(io.BytesIO(zlib.decompress(b[st+5:st+4+ln])))
                for sec in c.get("sections", []):
                    if "block_states" not in sec: continue
                    bs = sec["block_states"]; names = [state_str(p) for p in bs["palette"]]
                    if len(names) == 1 and names[0].endswith(":air"): continue
                    idx = np.zeros(4096, dtype=np.int32) if len(names) == 1 else unpack(bs["data"], 4096, max(4, math.ceil(math.log2(len(names)))))
                    secs[int(sec["Y"])] = (names, idx)
        if len(s.cache) > 4000: s.cache.clear()
        s.cache[k] = secs; return secs
    def get(s, x, y, z):
        secs = s._chunk(x >> 4, z >> 4); sec = secs.get(y >> 4)
        if not sec: return "minecraft:air"
        names, idx = sec; return names[idx[(x & 15) + ((z & 15) << 4) + ((y & 15) << 8)]]

PASS = ("air", "door", "trapdoor", "torch", "lantern", "sign", "banner", "button", "lever", "carpet", "pressure_plate",
        "redstone_wire", "rail", "ladder", "vine", "water", "light", "cobweb", "flower", "grass", "fern", "frame", "candle", "chain", "bars", "pane")
def passable(n):
    b = n.split("[")[0].split(":")[1]
    return any(b == p or b.endswith(p) or b.startswith(p) for p in PASS) and b not in ("iron_bars",)
def solid_floor(n):
    b = n.split("[")[0].split(":")[1]
    return b != "air" and not b.endswith("water") and b not in ("light", "cave_air", "void_air")

DIR = {"north": (0, -1), "south": (0, 1), "east": (1, 0), "west": (-1, 0)}

def probe(W, x, y, z, dx, dz):
    """walk from the door outward; returns (kind, steps) kind in wall|void|dead|ok"""
    if not (passable(W.get(x+dx, y, z+dz)) and passable(W.get(x+dx, y+1, z+dz))):
        return "wall", 0
    # flood fill walkable space (2 high, with a floor within 3 below) up to 60 cells, from the cell in front
    seen = {(x+dx, z+dz)}; q = collections.deque([(x+dx, y, z+dz)]); voidish = 0; n = 0
    while q and n < 60:
        cx, cy, cz = q.popleft(); n += 1
        fl = next((d for d in range(1, 5) if solid_floor(W.get(cx, cy-d, cz))), None)
        if fl is None:
            voidish += 1; continue
        for ex, ez in DIR.values():
            nx, nz = cx+ex, cz+ez
            if (nx, nz) in seen or (nx, nz) == (x, z): continue
            if passable(W.get(nx, cy, nz)) and passable(W.get(nx, cy+1, nz)):
                seen.add((nx, nz)); q.append((nx, cy, nz))
    if voidish >= 3 and n - voidish < 6: return "void", n
    if n < 4: return "dead", n
    return "ok", n

def main():
    w = sys.argv[1]; out = sys.argv[sys.argv.index("--out")+1] if "--out" in sys.argv else "out/door_probe.json"
    inv = json.load(open("out/scan_null_prison/inventory.json"))
    doors = [d for d in inv if "_door" in d.get("block", d.get("state", "")) and "trapdoor" not in d.get("block", d.get("state", "")) and "half=lower" in d.get("state", d.get("block", ""))]
    print("doors", len(doors), "sample", doors[:1])
    W = World(w); res = []
    for i, d in enumerate(doors):
        x, y, z = d["x"], d["y"], d["z"]; st = d.get("state", d.get("block"))
        fac = st.split("facing=")[1].split(",")[0].rstrip("]")
        dx, dz = DIR[fac]
        a = probe(W, x, y, z, dx, dz); b = probe(W, x, y, z, -dx, -dz)
        res.append({"x": x, "y": y, "z": z, "block": st.split("[")[0], "facing": fac, "front": a, "back": b})
        if i % 1000 == 0: print(i, flush=True)
    json.dump(res, open(out, "w"))
    bad = [r for r in res if r["front"][0] != "ok" or r["back"][0] != "ok"]
    print("bad", len(bad), collections.Counter((r["front"][0], r["back"][0]) for r in bad).most_common())
if __name__ == "__main__":
    main()
