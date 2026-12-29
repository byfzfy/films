"""thumb_check.py - score thumbnail candidates the way a phone shows them, and build a review sheet.

Usage:  python -X utf8 -I .claude/skills/youtube-thumbnail-system/thumb_check.py A.png B.png C.png \
            --sheet out/<film>-deliver/_thumbs/sheet.png [--json report.json]

For each candidate it measures, at real phone sizes:
  - size_ok        : exact 1280x720 (long-form) or 1080x1920 (Shorts cover), file < 2 MB
  - contrast       : RMS luminance contrast (0-1). Under 0.18 reads muddy on a phone.
  - colorfulness   : Hasler-Suesstrunk metric. Under 25 reads grey; over 60 is loud.
  - focal          : share of edge energy inside the busiest third of the frame (higher = one clear subject)
  - small_contrast : contrast after shrinking to the feed size (detail that vanishes on a phone)
  - dark_ui_zone   : mean luma under YouTube's corner overlays (timestamp bottom-right on long-form,
                     title/buttons bottom band on Shorts). Text must NOT sit there.
It also writes a sheet: every candidate at full-ish size, at feed size, and at search size, on the
dark YouTube background, so the candidates can be compared side by side by eye.
The numbers rank; the eye decides. Never pick a candidate the sheet shows to be unreadable.
"""
import argparse, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument("images", nargs="+")
ap.add_argument("--sheet", required=True)
ap.add_argument("--json", default="")
a = ap.parse_args()

BG = (15, 15, 15)  # YouTube dark mode

def luma(im):
    return np.asarray(im.convert("L"), dtype=np.float32) / 255.0

def colorfulness(im):
    x = np.asarray(im.convert("RGB"), dtype=np.float32)
    rg = x[..., 0] - x[..., 1]
    yb = 0.5 * (x[..., 0] + x[..., 1]) - x[..., 2]
    return float(np.hypot(rg.std(), yb.std()) + 0.3 * np.hypot(rg.mean(), yb.mean()))

def focal(im):
    e = np.asarray(im.convert("L").resize((240, int(240 * im.height / im.width))).filter(ImageFilter.FIND_EDGES), dtype=np.float32)
    h, w = e.shape
    tot = e.sum() + 1e-6
    best = 0.0
    for gy in range(3):
        for gx in range(3):
            # 2x2-cell window of a 3x3 grid = a "third-ish" region
            y0, x0 = gy * h // 3, gx * w // 3
            win = e[y0:min(h, y0 + 2 * h // 3), x0:min(w, x0 + 2 * w // 3)]
            best = max(best, win.sum() / tot)
    return float(best)

rows = []
for p in a.images:
    im = Image.open(p).convert("RGB")
    W, H = im.size
    vertical = H > W
    feed = (180, 320) if vertical else (357, 201)     # Shorts shelf tile / mobile home-feed width
    search = (108, 192) if vertical else (168, 94)    # smallest common placement
    L = luma(im)
    small = im.resize(feed, Image.LANCZOS)
    if vertical:   # Shorts: bottom 22% carries title/channel; right 12% carries buttons
        zone = L[int(H * 0.78):, :]
    else:          # long-form: timestamp badge bottom-right
        zone = L[int(H * 0.82):, int(W * 0.80):]
    r = {
        "file": p, "w": W, "h": H, "kb": round(os.path.getsize(p) / 1024),
        "size_ok": (W, H) in [(1280, 720), (1080, 1920)] and os.path.getsize(p) < 2 * 1024 * 1024,
        "contrast": round(float(L.std()), 3),
        "small_contrast": round(float(luma(small).std()), 3),
        "colorfulness": round(colorfulness(im), 1),
        "focal": round(focal(im), 3),
        "dark_ui_zone": round(float(zone.mean()), 3),
    }
    flags = []
    if not r["size_ok"]: flags.append("wrong size or >2MB")
    if r["contrast"] < 0.18: flags.append("low contrast")
    if r["small_contrast"] < 0.15: flags.append("muddy at feed size")
    if r["colorfulness"] < 25: flags.append("greyish")
    if r["focal"] < 0.55: flags.append("no clear focal point")
    r["flags"] = flags
    r["score"] = round(100 * (min(r["small_contrast"], 0.35) / 0.35 * 0.35 + min(r["colorfulness"], 70) / 70 * 0.25
                              + min(r["focal"], 0.8) / 0.8 * 0.4) - 15 * len(flags), 1)
    r["_im"], r["_feed"], r["_search"] = im, small, im.resize(search, Image.LANCZOS)
    rows.append(r)

# Review sheet
big_h = 540
cols = []
for r in rows:
    im = r["_im"]
    big = im.resize((int(big_h * im.width / im.height), big_h), Image.LANCZOS)
    cw = max(big.width, r["_feed"].width + r["_search"].width + 30) + 40
    cols.append((r, big, cw))
sheet = Image.new("RGB", (sum(c[2] for c in cols) + 20, big_h + 420), BG)
d = ImageDraw.Draw(sheet)
x = 20
for i, (r, big, cw) in enumerate(cols):
    sheet.paste(big, (x, 20))
    sheet.paste(r["_feed"], (x, big_h + 40))
    sheet.paste(r["_search"], (x + r["_feed"].width + 30, big_h + 40))
    d.text((x, big_h + 380), f"{chr(65+i)}  score {r['score']}  {', '.join(r['flags']) or 'no flags'}", fill=(230, 230, 230))
    x += cw
os.makedirs(os.path.dirname(os.path.abspath(a.sheet)), exist_ok=True)
sheet.save(a.sheet)

for r in rows:
    for k in ("_im", "_feed", "_search"):
        r.pop(k)
rows_sorted = sorted(rows, key=lambda r: -r["score"])
out = {"ranking": [r["file"] for r in rows_sorted], "candidates": rows, "sheet": a.sheet}
if a.json:
    open(a.json, "w", encoding="utf-8").write(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
