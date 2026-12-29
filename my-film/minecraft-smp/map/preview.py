"""preview.py - top-down map + floor plans of the generated prison (verification images, no game needed)."""
import sys, pathlib, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build_prison as bp

COL = {"grass_block": (78, 120, 52), "podzol": (92, 66, 40), "coarse_dirt": (110, 80, 56), "snow_block": (236, 240, 245), "stone": (118, 116, 120),
       "gravel": (128, 122, 118), "water": (40, 80, 170), "spruce_leaves": (40, 78, 40), "deepslate_bricks": (60, 60, 68), "cracked_deepslate_bricks": (55, 55, 62),
       "deepslate_tiles": (48, 48, 54), "polished_blackstone_bricks": (40, 34, 42), "polished_blackstone_wall": (40, 34, 42), "glass": (170, 210, 230),
       "polished_deepslate": (75, 75, 82), "iron_bars": (170, 170, 180), "iron_door": (210, 210, 220), "smooth_stone": (160, 160, 160), "stone_bricks": (125, 125, 125),
       "polished_andesite": (135, 138, 136), "dark_oak_planks": (66, 44, 22), "red_carpet": (160, 30, 30), "mossy_stone_bricks": (100, 120, 90), "obsidian": (25, 18, 38),
       "gold_block": (240, 200, 50), "iron_block": (220, 220, 225), "spruce_log": (70, 50, 30), "sea_lantern": (200, 230, 230), "redstone_block": (230, 30, 30), "dirt_path": (150, 125, 80)}

def color(name):
    n = name.split(":")[1].split("[")[0]
    if n in COL: return COL[n]
    h = abs(hash(n)) % 997
    return (80 + h % 120, 80 + (h // 7) % 120, 80 + (h // 49) % 120)

def topdown(cv, x0, z0, x1, z1, scale, ymax=200):
    sub = cv.a[x0 - cv.x0:x1 - cv.x0, :ymax - cv.y0, z0 - cv.z0:z1 - cv.z0]
    nz = sub != 0
    top = sub.shape[1] - 1 - np.argmax(nz[:, ::-1, :], axis=1)
    ids = np.take_along_axis(sub, top[:, None, :], 1)[:, 0, :]
    lut = np.array([color(p) for p in cv.palette], dtype=np.float32)
    img = lut[ids]
    shade = np.clip(0.55 + (top + cv.y0 - 40) / 220, 0.4, 1.25)[..., None]
    gy = np.gradient(top.astype(float), axis=1)
    img = np.clip(img * shade * (1 + np.clip(-gy, -1, 1)[..., None] * 0.12), 0, 255).astype(np.uint8)
    im = Image.fromarray(np.transpose(img, (1, 0, 2)))
    return im.resize((im.width * scale, im.height * scale), Image.NEAREST)

def plan(cv, y, x0, z0, x1, z1, scale):
    sl = cv.a[x0 - cv.x0:x1 - cv.x0, y - cv.y0, z0 - cv.z0:z1 - cv.z0]
    below = cv.a[x0 - cv.x0:x1 - cv.x0, y - 1 - cv.y0, z0 - cv.z0:z1 - cv.z0]
    lut = np.array([color(p) for p in cv.palette], dtype=np.float32)
    img = np.where((sl != 0)[..., None], lut[sl], lut[below] * 0.45 + 20)
    im = Image.fromarray(np.transpose(img.astype(np.uint8), (1, 0, 2)))
    return im.resize((im.width * scale, im.height * scale), Image.NEAREST)

if __name__ == "__main__":
    cv, H = bp.build()
    out = pathlib.Path(__file__).parent / "out"; out.mkdir(exist_ok=True)
    topdown(cv, -192, -192, 192, 192, 2).save(out / "preview_area.png")
    im = topdown(cv, -72, -72, 72, 80, 5); d = ImageDraw.Draw(im)
    for c in bp.CAMS:
        px, pz = (c["x"] + 72) * 5, (c["z"] + 72) * 5
        if 0 <= px < im.width and 0 <= pz < im.height:
            d.ellipse([px - 6, pz - 6, px + 6, pz + 6], outline=(255, 230, 0), width=2); d.text((px + 8, pz - 6), c["name"], fill=(255, 255, 0))
    im.save(out / "preview_prison.png")
    for y, name in ((65, "ground"), (71, "tier2"), (72, "upper"), (52, "sewer_solitary"), (45, "vault")):
        plan(cv, y, -72, -72, 110, 80, 4).save(out / f"plan_y{y}_{name}.png")
    print("ok")
