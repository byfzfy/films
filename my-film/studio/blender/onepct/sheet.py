import glob, sys
from PIL import Image, ImageDraw
d = sys.argv[1]; fs = sorted(glob.glob(d + "/s_*.png")); W, H = 390, 219
for k in range(0, len(fs), 35):
    b = fs[k:k + 35]; im = Image.new("RGB", (5 * W, -(-len(b) // 5) * H))
    for i, f in enumerate(b): t = Image.open(f).convert("RGB").resize((W, H)); ImageDraw.Draw(t).text((5, 4), f[-7:-4], fill=(255, 0, 90)); im.paste(t, ((i % 5) * W, (i // 5) * H))
    im.save(f"{d}/../sheet{k // 35}.png")
