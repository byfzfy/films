"""Covers: Blender picture + Bangers lettering, put together in PhotoCraft.  python -X utf8 studio/covers/make.py <film> <outdir> [id ...]
Reads src/films/<film>/covers.json. Writes Cover-<id>.png (1080x1920), Wide-<id>.png (1280x720) and the layered originals (.psd) in <outdir>/layers.
spec: tall/wide = {"base": picture, "crop": [zoom, dx, dy], "shade": [["top"|"bottom"|"left"|"right", 0..1], ...], "text": [[words, size, x, y, rotation, "white"|"yellow"|"red"|"blue"], ...]}   x, y = middle of the words"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageEnhance, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../tools")); from doing import doing
film, out, only = sys.argv[1], sys.argv[2], sys.argv[3:]; doing("Making covers", film); J = json.load(open(f"src/films/{film}/covers.json", encoding="utf8")); T = f"D:/studio/covers/{film}"; B = f"{T}/bundle"; os.makedirs(f"{out}/layers", exist_ok=True); os.makedirs(T, exist_ok=True)
PC = os.environ["LOCALAPPDATA"] + "/Programs/ArtCraft/PhotoCraft/photocraft-cli.exe"; COL = {"white": ("#ffffff", "#ffe7bd"), "yellow": ("#fff27a", "#ffb400"), "red": ("#ff8a70", "#f0202c"), "blue": ("#dffbff", "#41b8ff")}
def run(c, **k):
    r = subprocess.run(c, capture_output=True, text=True, encoding="utf8", errors="replace", **k)
    if r.returncode: sys.exit(f"{c[:4]}\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    return r.stdout
npx = lambda *a: run(["cmd", "/c", "npx", "remotion", *a])
if not os.path.exists(f"{B}/index.html") or os.path.getmtime("studio/covers/entry.tsx") > os.path.getmtime(f"{B}/index.html"): npx("bundle", "studio/covers/entry.tsx", f"--out-dir={B}", "--public-dir=D:/studio/covers/empty")
def line(q):
    name = f"{T}/t_" + "".join(c if c.isalnum() else "_" for c in f"{q[0]}_{q[1]}_{q[4]}_{q[5]}") + ".png"
    if not os.path.exists(name):
        p = name[:-4] + ".json"; a, b = COL[q[5]]; json.dump(dict(text=q[0], size=q[1], top=a, bottom=b, rot=q[4]), open(p, "w", encoding="utf8")); npx("still", B, "Line", name, f"--props={p}", "--image-format=png")
        im = Image.open(name).convert("RGBA"); im.crop(im.getbbox()).save(name)
    return name
def make(job):
    it, kind, (W, H), pre = job
    s = it[kind]; im = Image.open(s["base"]).convert("RGB"); z, dx, dy = s.get("crop", [1, 0, 0]); k = max(W / im.width, H / im.height) * z; im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); x = round((im.width - W) / 2 - dx); y = round((im.height - H) / 2 - dy); x = max(0, min(im.width - W, x)); y = max(0, min(im.height - H, y)); base = f"{T}/{pre}-{it['id']}-base.png"; im.crop((x, y, x + W, y + H)).save(base)
    c = [PC, "run", base]; add = lambda i, **p: c.extend(["--cmd", i, "--params", json.dumps(p)])
    add("layer.newAdjustmentLayer.vibrance", vibrance=34, saturation=6); add("layer.newAdjustmentLayer.curves", points=[[0, 0], [60, 52], [140, 152], [255, 255]])
    for side, o in s.get("shade", []):
        A = dict(top=-90, bottom=90, left=0, right=180)[side]; add("layer.newFillLayer.gradient", **{"from": "#07050f", "to": "#07050f"}, angle=A, transparency=[[0, 100 * o], [.42, 0], [1, 0]])
    for q in s["text"]:
        e = q[1]; add("file.placeEmbedded", path=line(q).replace("/", "\\"), scale=100, center=[q[2], q[3]]); add("layer.layerStyle.stroke", size=round(e * .075), position="outside", color="#120a1c"); add("layer.layerStyle.dropShadow", color="#000000", opacity=85, angle=110, distance=round(e * .07), size=round(e * .10), spread=30)
    stem = f"{pre}-{it['id']}"; run(c + ["--out", f"{out}/{stem}.png"]); run(c + ["--out", f"{out}/layers/{stem}.psd"]); print(stem, Image.open(f"{out}/{stem}.png").size, os.path.getsize(f"{out}/{stem}.png") // 1024, "KB")
jobs = [(it, k, z, p) for it in J["items"] if not only or it["id"] in only for k, z, p in (("tall", (1080, 1920), "Cover"), ("wide", (1280, 720), "Wide")) if k in it]
for q in {tuple(q) for it, k, *_ in jobs for q in it[k]["text"]}: line(q)   # lettering first, so two covers never write the same file
with ThreadPoolExecutor(3) as ex: list(ex.map(make, jobs))
