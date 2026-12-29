"""contact sheet: python scripts/sheet.py out.jpg <cols> <cell width> files..."""
import sys, os
from PIL import Image, ImageDraw
o, c, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); F = sys.argv[4:]; im = [Image.open(f).convert("RGB") for f in F]; h = round(im[0].height * w / im[0].width); r = -(-len(F) // c); S = Image.new("RGB", (c * w, r * h)); d = ImageDraw.Draw(S)
for i, (q, f) in enumerate(zip(im, F)): x, y = i % c * w, i // c * h; S.paste(q.resize((w, h), Image.LANCZOS), (x, y)); d.rectangle((x, y, x + 60, y + 14), fill=(0, 0, 0)); d.text((x + 3, y + 1), os.path.basename(f)[:-4], fill=(255, 255, 0))
S.save(o, quality=90)
