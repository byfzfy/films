"""slice_img.py <world> x0 z0 x1 z1 y [y2 ...] --out file.png : top-down slices (one block = 4 px), redstone parts coloured."""
import sys, argparse, zlib
from PIL import Image, ImageDraw
from worldbox import Box
COL = {"iron_door": (255, 60, 60), "lever": (255, 200, 0), "hopper": (120, 120, 140), "dropper": (200, 120, 255), "comparator": (255, 120, 160),
       "repeater": (255, 90, 120), "redstone_wire": (200, 0, 0), "piston": (200, 170, 90), "observer": (90, 90, 90), "banner": (255, 255, 255),
       "button": (0, 255, 255), "iron_bars": (170, 170, 190), "bed": (180, 40, 40), "chest": (170, 110, 40), "lava": (255, 110, 0), "water": (40, 90, 230),
       "pressure_plate": (0, 200, 120), "redstone_block": (255, 0, 0), "trapdoor": (110, 80, 50), "glass": (150, 220, 255), "torch": (255, 160, 60), "lantern": (255, 220, 120)}
def colour(n):
    b = n.split("[")[0].replace("minecraft:", "")
    if b.endswith("air"): return None
    for k, v in COL.items():
        if k in b: return v
    h = zlib.crc32(b.encode()); return (60 + (h & 63), 60 + ((h >> 6) & 63), 60 + ((h >> 12) & 63))
ap = argparse.ArgumentParser(); ap.add_argument("world"); ap.add_argument("x0", type=int); ap.add_argument("z0", type=int); ap.add_argument("x1", type=int); ap.add_argument("z1", type=int)
ap.add_argument("ys", type=int, nargs="+"); ap.add_argument("--out", required=True); ap.add_argument("--px", type=int, default=4); a = ap.parse_args()
bx = Box(a.world, a.x0, min(a.ys), a.z0, a.x1, max(a.ys), a.z1); P = a.px
W, H = (a.x1 - a.x0 + 1) * P, (a.z1 - a.z0 + 1) * P
img = Image.new("RGB", (W * len(a.ys) + 10 * (len(a.ys) - 1), H + 14), (0, 0, 0)); d = ImageDraw.Draw(img)
for k, y in enumerate(a.ys):
    ox = k * (W + 10); d.text((ox + 2, 1), f"y={y}  x{a.x0}.. z{a.z0}..", fill=(255, 255, 255))
    for x in range(a.x0, a.x1 + 1):
        for z in range(a.z0, a.z1 + 1):
            c = colour(bx.get(x, y, z))
            if c: d.rectangle([ox + (x - a.x0) * P, 14 + (z - a.z0) * P, ox + (x - a.x0) * P + P - 1, 14 + (z - a.z0) * P + P - 1], fill=c)
img.save(a.out); print(a.out, img.size)
