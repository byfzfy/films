"""python studio/roblox/sheet.py <folder of take.py> <out.jpg> [first last]  : three pictures per scene in rows of twelve"""
import sys, os
from PIL import Image
D, O = sys.argv[1:3]; a, b = (int(x) for x in sys.argv[3:5]) if len(sys.argv) > 4 else (0, 72); W = Image.new("RGB", (12 * 160, -(-(b - a) // 12) * 285))
for k in range(a, b):
    f = f"{D}/{k:05d}.jpg"
    if os.path.exists(f): W.paste(Image.open(f).resize((158, 281)), ((k - a) % 12 * 160, (k - a) // 12 * 285))
W.save(O, quality=92)
