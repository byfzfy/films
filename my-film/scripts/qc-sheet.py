# QC helper: tile PNG stills into one labelled contact sheet. Usage: python qc-sheet.py out.png in1.png in2.png ...
import sys
from PIL import Image, ImageDraw
out, files = sys.argv[1], sys.argv[2:]
ims = [Image.open(f).convert("RGB") for f in files]
w, h = ims[0].size
cols = 4
rows = (len(ims) + cols - 1) // cols
tw, th = w // 2, h // 2
sheet = Image.new("RGB", (cols * tw, rows * th), (30, 30, 30))
d = ImageDraw.Draw(sheet)
for i, (im, f) in enumerate(zip(ims, files)):
    x, y = (i % cols) * tw, (i // cols) * th
    sheet.paste(im.resize((tw, th)), (x, y))
    d.rectangle([x, y, x + 70, y + 22], fill=(0, 0, 0))
    d.text((x + 4, y + 4), f.split("f")[-1].split(".")[0], fill=(255, 255, 0))
sheet.save(out)
