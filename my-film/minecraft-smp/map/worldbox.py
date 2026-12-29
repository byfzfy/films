"""worldbox.py - load a box of an existing world into memory and print/inspect it.

  python -X utf8 worldbox.py <world> x0 y0 z0 x1 y1 z1 [--layers] [--find text]
As a library: Box(world, x0,y0,z0, x1,y1,z1) -> .get(x,y,z) state string, .be(x,y,z) block entity dict.
Read-only.
"""
import io, math, os, struct, sys, zlib, argparse
import numpy as np, nbtlib
from scan_world import unpack, state_str


class Box:
    def __init__(self, world, x0, y0, z0, x1, y1, z1):
        self.lo = (min(x0, x1), min(y0, y1), min(z0, z1)); self.hi = (max(x0, x1), max(y0, y1), max(z0, z1))
        self.blocks = {}; self.bes = {}
        rd = os.path.join(world, "region")
        for rx in range(self.lo[0] >> 9, (self.hi[0] >> 9) + 1):
            for rz in range(self.lo[2] >> 9, (self.hi[2] >> 9) + 1):
                p = os.path.join(rd, f"r.{rx}.{rz}.mca")
                if not os.path.exists(p):
                    continue
                b = open(p, "rb").read()
                for cx in range(max(self.lo[0] >> 4, rx * 32), min(self.hi[0] >> 4, rx * 32 + 31) + 1):
                    for cz in range(max(self.lo[2] >> 4, rz * 32), min(self.hi[2] >> 4, rz * 32 + 31) + 1):
                        i = (cx & 31) + (cz & 31) * 32
                        off = struct.unpack(">I", b[4 * i:4 * i + 4])[0]
                        if not off:
                            continue
                        s = (off >> 8) * 4096; ln = struct.unpack(">I", b[s:s + 4])[0]
                        c = nbtlib.File.parse(io.BytesIO(zlib.decompress(b[s + 5:s + 4 + ln])))
                        for be in c.get("block_entities", []):
                            k = (int(be["x"]), int(be["y"]), int(be["z"]))
                            if self.inside(*k):
                                self.bes[k] = be
                        for sec in c.get("sections", []):
                            sy = int(sec["Y"])
                            if sy * 16 + 15 < self.lo[1] or sy * 16 > self.hi[1] or "block_states" not in sec:
                                continue
                            bs = sec["block_states"]; names = [state_str(p) for p in bs["palette"]]
                            idx = np.zeros(4096, dtype=np.int32) if len(names) == 1 else unpack(bs["data"], 4096, max(4, math.ceil(math.log2(len(names)))))
                            for j in range(4096):
                                x = cx * 16 + (j & 15); z = cz * 16 + ((j >> 4) & 15); y = sy * 16 + (j >> 8)
                                if self.inside(x, y, z):
                                    self.blocks[(x, y, z)] = names[idx[j]]

    def inside(self, x, y, z):
        return all(self.lo[i] <= v <= self.hi[i] for i, v in enumerate((x, y, z)))

    def get(self, x, y, z):
        return self.blocks.get((x, y, z), "minecraft:air")

    def be(self, x, y, z):
        return self.bes.get((x, y, z))


SYM = {"air": " ", "iron_door": "D", "lever": "L", "hopper": "H", "comparator": "C", "repeater": "R", "redstone_wire": "+",
       "redstone_torch": "t", "redstone_wall_torch": "t", "piston": "P", "sticky_piston": "S", "observer": "O", "dropper": "d",
       "dispenser": "x", "chest": "c", "barrel": "b", "wall_banner": "F", "banner": "F", "iron_bars": "#", "redstone_block": "*",
       "stone_button": "o", "pressure_plate": "_", "target": "T", "note_block": "N", "water": "~", "lava": "%", "trapdoor": "=", "bed": "B", "sign": "s"}


def sym(n):
    b = n.split("[")[0].replace("minecraft:", "")
    for k, v in SYM.items():
        if b == k or b.endswith("_" + k) or (k in ("trapdoor", "pressure_plate", "bed", "sign", "button", "wall_banner", "banner") and b.endswith(k)):
            return v
    if b.endswith("_button"):
        return "o"
    return "." if b else " "


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("world"); ap.add_argument("c", nargs=6, type=int)
    ap.add_argument("--layers", action="store_true"); ap.add_argument("--list", action="store_true"); a = ap.parse_args()
    bx = Box(a.world, *a.c)
    if a.layers:
        for y in range(bx.lo[1], bx.hi[1] + 1):
            print(f"--- y={y}  (x {bx.lo[0]}->{bx.hi[0]} across, z {bx.lo[2]} down)")
            for z in range(bx.lo[2], bx.hi[2] + 1):
                print("".join(sym(bx.get(x, y, z)) for x in range(bx.lo[0], bx.hi[0] + 1)))
    if a.list:
        for (x, y, z), n in sorted(bx.blocks.items(), key=lambda t: (t[0][1], t[0][2], t[0][0])):
            if sym(n) not in (" ", "."):
                extra = ""
                be = bx.be(x, y, z)
                if be is not None and "Items" in be:
                    extra = " items=" + ",".join(f'{int(i.get("count", 1))}x{str(i["id"]).replace("minecraft:", "")}' + (f'@slot{int(i["Slot"])}' if "Slot" in i else "") + ("{" + ",".join(k.replace("minecraft:", "") for k in i["components"].keys()) + "}" if "components" in i else "") for i in be["Items"])
                if be is not None and "CustomName" in be:
                    extra += f" name={be['CustomName']}"
                print(x, y, z, n.replace("minecraft:", ""), extra)
