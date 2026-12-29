"""Local eyes, the measured half. Pictures, and video as a SEQUENCE: every picture up to 15 a second is measured, key pictures are
written with their times on them (evenly spread, plus before and after the biggest changes) for the vision model.
python -I studio/local/senses/look.py <files...> [--json] [--frames DIR] [--keys 6] [--changes 2] [--offset 0..1] [--no-text]
python -I studio/local/senses/look.py <files...> --ask "question"      (hands over to ask.mjs: vision model + these facts)"""
import argparse, json, os, re, subprocess, sys, tempfile
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); NM = "not measured"; NOWIN = 0x08000000
VIDEO = (".mp4", ".mov", ".webm", ".mkv", ".avi", ".gif")


def run(a, **k): return subprocess.run(a, capture_output=True, creationflags=NOWIN, **k)
def r2(x): return round(float(x), 2)


def probe(path):
    p = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,avg_frame_rate:format=duration", "-of", "json", path])
    try:
        j = json.loads(p.stdout); s = j["streams"][0]; a, b = s["avg_frame_rate"].split("/")
        return s["width"], s["height"], (float(a) / float(b) if float(b) else 25.0), float(j["format"].get("duration", 0) or 0)
    except Exception: raise SystemExit(f"look.py: cannot read a picture stream from {path}: {p.stderr.decode(errors='replace')[-200:]}")


def still_facts(rgb):
    """facts of one picture (rgb uint8, any size)"""
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY); r, gr, b = [rgb[..., i].astype(int) for i in range(3)]
    mag = (r > 205) & (b > 205) & (gr < 55) & (abs(r - b) < 35)
    mag = cv2.morphologyEx(mag.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    lap = cv2.Laplacian(g, cv2.CV_32F)
    blur = cv2.blur(g.astype(np.float32), (9, 9)); var = cv2.blur((g.astype(np.float32) - blur) ** 2, (9, 9))
    out = dict(brightness=round(float(g.mean())), contrast=round(float(g.std())), sharpness=round(float(lap.var())),
               black_share=r2((g < 16).mean()), blown_share=r2((g > 250).mean()), flat_share=r2((var < 2).mean()), magenta_share=round(float(mag.mean()), 4))
    if mag.mean() > 0.004:
        x, y, w, h = cv2.boundingRect(mag); H, W = g.shape
        out["magenta_where"] = [r2(x / W), r2(y / H), r2((x + w) / W), r2((y + h) / H)]
    return out


def frames_of(path, fps, w, h):
    W = 192; H = max(2, round(h * W / w / 2) * 2); rate = min(fps, 30.0)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-an", "-vf", f"fps={rate},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, creationflags=NOWIN)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3), rate
    p.wait()


def spans(flag, t, rate, least):
    m = np.diff(np.concatenate([[0], np.array(flag, int), [0]]))
    return [[r2(a / rate), r2(b / rate)] for a, b in zip(np.where(m == 1)[0], np.where(m == -1)[0]) if (b - a) / rate >= least - 1e-9]


def video_facts(path):
    w, h, fps, dur = probe(path)
    L, D, F, Q, S, prev, rate = [], [0.0], [], [], [], None, 15.0
    for f, rate in frames_of(path, fps, w, h):
        g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY).astype(np.float32)
        L.append(float(g.mean())); F.append(still_facts(f))
        if prev is not None:
            d = np.abs(g - prev); D.append(float(d.mean())); Q.append(float(np.percentile(d, 99.5)))
        prev = g
    if not L: raise SystemExit(f"look.py: no pictures could be decoded from {path}")
    Q = [255.0] + Q; L = np.array(L); D = np.array(D); n = len(L); t = np.arange(n) / rate
    black = [F[i]["black_share"] > 0.95 or (L[i] < 14 and F[i]["contrast"] < 10) for i in range(n)]
    still = [i > 0 and D[i] < 0.35 and Q[i] < 6 and not black[i] for i in range(n)]
    empty = [F[i]["flat_share"] > 0.97 and not black[i] for i in range(n)]
    mag = [F[i]["magenta_share"] > 0.004 for i in range(n)]
    # flicker: brightness jumping up and down again and again within one second
    d = np.diff(L); flick = np.zeros(n, bool); W = int(rate)
    for i in range(0, max(n - W, 1), 5):
        s = d[i:i + W]; big = s[np.abs(s) > 6]
        if len(big) >= 5 and (np.diff(np.sign(big)) != 0).sum() >= 4: flick[i:i + W] = True
    cut = [i for i in range(1, n) if D[i] > max(18, 4 * np.median(D[max(i - 8, 0):i + 9]))]
    where = next((F[i].get("magenta_where") for i in range(n) if mag[i]), None)
    facts = dict(kind="video", width=w, height=h, fps=r2(fps), duration_s=r2(dur or n / rate), measured_at_fps=r2(rate),
                 brightness=round(float(L.mean())), contrast=round(float(np.median([f["contrast"] for f in F]))), sharpness=round(float(np.median([f["sharpness"] for f in F]))),
                 motion=r2(np.median(D[1:])) if n > 1 else 0, black=spans(black, t, rate, 0.05), frozen=[[r2(max(a - 1 / rate, 0)), b] for a, b in spans(still, t, rate, 1.2)],
                 empty=spans(empty, t, rate, 0.3), magenta=spans(mag, t, rate, 0.05), flicker=spans(flick, t, rate, 0.5),
                 dark=spans([L[i] < 38 and not black[i] for i in range(n)], t, rate, 1.0), cuts=[r2(i / rate) for i in cut][:80])
    if where: facts["magenta_where"] = where
    return facts, D, rate


def font(size):
    try: return ImageFont.truetype("arialbd.ttf", size)
    except Exception: return ImageFont.load_default()


def stamp(im, text, long=512):
    im = im.convert("RGB"); im.thumbnail((long, long)); d = ImageDraw.Draw(im); f = font(max(14, long // 26))
    if text: b = d.textbbox((4, 4), text, font=f); d.rectangle((b[0] - 3, b[1] - 3, b[2] + 3, b[3] + 3), fill=(0, 0, 0)); d.text((4, 4), text, font=f, fill=(255, 255, 255))
    return im


def grab(path, t):
    p = run(["ffmpeg", "-v", "error", "-ss", f"{max(t, 0):.3f}", "-i", path, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"])
    if not p.stdout: return None
    import io
    return Image.open(io.BytesIO(p.stdout)).convert("RGB")


def key_times(dur, D, rate, keys, changes, offset):
    step = dur / max(keys, 1); T = [(min(step * (i + 0.15 + 0.7 * offset), dur - 0.08), "") for i in range(keys)]
    order, got = np.argsort(D)[::-1], []
    for i in order:
        x = i / rate
        if len(got) >= changes or D[i] < 4: break
        if all(abs(x - g) > 1.0 for g in got): got.append(x); T += [(max(x - 0.2, 0), "before change"), (min(x + 0.2, dur - 0.08), "after change")]
    return sorted(T)


def ocr(paths):
    """Windows OCR; {path: [lines]} or None when it is not there"""
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f: f.write("\n".join(os.path.abspath(p) for p in paths))
    try:
        p = run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", os.path.join(HERE, "ocr.ps1"), f.name], timeout=120)
        out = {}
        for line in p.stdout.decode("utf-8", "replace").splitlines():
            if line.startswith("{"): j = json.loads(line); out[os.path.abspath(j["file"])] = [x for x in j["lines"] if "text" in x]
        return out if out else None
    except Exception: return None
    finally: os.remove(f.name)


def text_facts(pics, tmp):
    """pics: [(time or None, PIL image)] at full size. Text lines with height as share of the picture height"""
    paths = []
    for i, (_, im) in enumerate(pics):
        big = im.copy()
        if max(big.size) < 1400: k = 1600 / max(big.size); big = big.resize((round(big.width * k), round(big.height * k)), Image.LANCZOS)
        big.thumbnail((2560, 2560)); p = os.path.join(tmp, f"ocr{i}.png"); big.save(p); paths.append((p, big.size))
    got = ocr([p for p, _ in paths])
    if got is None: return dict(text=NM, why="Windows OCR did not answer")
    lines = []
    for (t, _), (p, (W, H)) in zip(pics, paths):
        for l in got.get(os.path.abspath(p), []):
            if len(re.sub(r"\W", "", l["text"])) < 3: continue
            x0, y0, x1, y1 = l["box"]; side = min(W, H * 9 / 16) if H > W else H
            lines.append(dict(t=t, text=l["text"], height_share=round(l["h"] / H, 4), of_short_side=round(l["h"] / min(W, H), 4), box=[r2(x0 / W), r2(y0 / H), r2(x1 / W), r2(y1 / H)]))
    # unreadable on a phone: letters under 2.6 % of the short side (28 px of 1080), and seen twice in a video
    small = [l for l in lines if l["of_short_side"] < 0.026 and len(re.sub(r"[^A-Za-z]", "", l["text"])) >= 6]
    if len(pics) > 1: small = [s for s in small if len(re.sub(r"[^A-Za-z]", "", s["text"])) >= 18 or sum(1 for o in small if o["text"] == s["text"]) >= 2 or sum(1 for o in small if abs(o["box"][1] - s["box"][1]) < 0.02 and o["t"] != s["t"]) >= 2]
    edge = [l for l in lines if l["box"][0] < 0.012 or l["box"][2] > 0.988]
    return dict(text_lines=lines[:40], small_text=small[:8], text_at_edge=edge[:6])


def look(path, frames_dir=None, keys=6, changes=2, offset=0.5, text=True):
    path = os.path.abspath(path); tmp = tempfile.mkdtemp(prefix="look-"); out = frames_dir or os.path.join(tmp, "k"); os.makedirs(out, exist_ok=True)
    try:
        key = []
        if path.lower().endswith(VIDEO):
            F, D, rate = video_facts(path); dur = F["duration_s"]
            for n, (t, why) in enumerate(key_times(dur, D, rate, keys, changes, offset)):
                im = grab(path, t)
                if im is None: continue
                p = os.path.join(out, f"k{n:02d}.jpg"); stamp(im, f"{t:.1f}s {why}").save(p, quality=88); key.append(dict(path=p, t=r2(t), why=why))
            if text:
                pics = [(r2(dur * k), grab(path, dur * k)) for k in (0.02, 0.2, 0.4, 0.6, 0.8, 0.95)]
                F.update(text_facts([p for p in pics if p[1] is not None], tmp))
        else:
            im = Image.open(path).convert("RGB"); small = im.copy(); small.thumbnail((640, 640))
            F = dict(kind="picture", width=im.width, height=im.height, **still_facts(np.asarray(small)))
            F["black"] = F["black_share"] > 0.95 or (F["brightness"] < 14 and F["contrast"] < 10); F["empty"] = F["flat_share"] > 0.97 and not F["black"]
            p = os.path.join(out, "k00.jpg"); stamp(im, "", 768).save(p, quality=90); key.append(dict(path=p, t=None, why=""))
            if text: F.update(text_facts([(None, im)], tmp))
        F = dict(file=path.replace("\\", "/"), **F)
        F["problems"] = problems(F)
        if frames_dir: F["keys"] = key
        return F
    finally:
        for f in os.listdir(tmp):
            q = os.path.join(tmp, f)
            if os.path.isfile(q): os.remove(q)
        if not frames_dir:
            k = os.path.join(tmp, "k")
            if os.path.isdir(k): [os.remove(os.path.join(k, f)) for f in os.listdir(k)]; os.rmdir(k)
            os.rmdir(tmp)


def scene_frames(path, out, per=3, known=None):
    """the watch copy of scene_review carries the scene number in a black box top left: a new number = a new scene. `per` pictures of every scene"""
    w, h, fps, dur = probe(path); os.makedirs(out, exist_ok=True)
    p = run(["ffmpeg", "-v", "error", "-i", path, "-vf", "fps=10,crop=120:76:4:2,format=gray", "-f", "rawvideo", "-"])
    A = np.frombuffer(p.stdout, np.uint8); A = A[: len(A) // 9120 * 9120].reshape(-1, 76, 120); B = A > 225; box = (A < 30) | B
    starts = [0]
    for i in range(1, len(A)):
        both = box[i] & box[i - 1]
        if both.sum() > 800 and (B[i] ^ B[i - 1])[both].mean() > 0.025 and i - starts[-1] >= 4: starts.append(i)
    if known: starts = [round(t * 10) for t in known]
    ends = starts[1:] + [len(A)]; scenes = []
    for n, (a, b) in enumerate(zip(starts, ends), 1):
        pics = []
        for k in range(per):
            t = (a + (b - a) * (0.12 + 0.76 * k / max(per - 1, 1))) / 10
            im = grab(path, min(t, dur - 0.08))
            if im is None: continue
            f = os.path.join(out, f"s{n:02d}_{k}.jpg"); stamp(im, "", 448).save(f, quality=86); pics.append(f)
        scenes.append(dict(n=n, start=r2(a / 10), end=r2(b / 10), pictures=pics))
    return scenes


def problems(F):
    """measured faults in words, each with its time"""
    P = []; say = lambda kind, t, what: P.append(dict(kind=kind, t=t, say=what))
    if F["kind"] == "video":
        end = F["duration_s"]
        for a, b in F["black"]:
            if not (a < 0.2 and b - a < 0.4) and not (b > end - 0.6): say("black", a, f"black picture from {a} to {b} s")
            elif a < 0.2: say("black", a, f"the video opens on black until {b} s")
        for a, b in F["frozen"]: say("frozen", a, f"nothing moves from {a} to {b} s")
        for a, b in F["magenta"]: say("magenta", a, f"pure magenta (missing texture) from {a} to {b} s, at {F.get('magenta_where')}")
        for a, b in F["flicker"]: say("flicker", a, f"brightness flickers from {a} to {b} s")
        for a, b in F["empty"]: say("empty", a, f"the picture is almost a single flat colour from {a} to {b} s")
        for a, b in F["dark"]: say("dark", a, f"very dark from {a} to {b} s")
    else:
        if F["black"]: say("black", None, "the picture is black")
        if F["magenta_share"] > 0.004: say("magenta", None, f"pure magenta (missing texture) over {F['magenta_share'] * 100:.1f} % at {F.get('magenta_where')}")
        if F["empty"]: say("empty", None, "the picture is almost a single flat colour")
        if F["brightness"] < 38 and not F["black"]: say("dark", None, f"very dark (mean brightness {F['brightness']} of 255)")
    for l in F.get("small_text", [])[:3]: say("small_text", l["t"], f"text too small for a phone: \"{l['text'][:40]}\" is {l['of_short_side'] * 1080:.0f} px high on a 1080 wide screen")
    return P


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+"); ap.add_argument("--json", action="store_true"); ap.add_argument("--frames"); ap.add_argument("--keys", type=int, default=6)
    ap.add_argument("--changes", type=int, default=2); ap.add_argument("--offset", type=float, default=0.5); ap.add_argument("--no-text", action="store_true"); ap.add_argument("--ask"); ap.add_argument("--scenes", action="store_true"); ap.add_argument("--starts")
    a = ap.parse_args(); sys.stdout.reconfigure(encoding="utf-8")
    for f in a.files:
        if not os.path.isfile(f): raise SystemExit(f"look.py: no such file: {f}")
    if a.ask:
        r = run(["node", os.path.join(HERE, "ask.mjs"), "-p", " ".join(os.path.abspath(f).replace("\\", "/") for f in a.files) + " . " + a.ask])
        sys.stdout.write(r.stdout.decode("utf-8", "replace")); sys.stderr.write(r.stderr.decode("utf-8", "replace")); sys.exit(r.returncode)
    if a.scenes: print(json.dumps(scene_frames(os.path.abspath(a.files[0]), a.frames, known=[float(v) for v in a.starts.split(",")] if a.starts else None))); return
    out = []
    for i, f in enumerate(a.files):
        out.append(look(f, os.path.join(a.frames, str(i)) if a.frames else None, a.keys, a.changes, a.offset, not a.no_text))
    if a.json: print(json.dumps(out, ensure_ascii=False))
    else:
        for F in out:
            print(F["file"], {k: F[k] for k in ("kind", "brightness", "contrast", "sharpness")})
            for p in F["problems"] or [dict(say="no measured problem")]: print("  -", p["say"])


if __name__ == "__main__": main()
