"""Licensed sound effects library: index, search by description (CLAP), licence check.

Run with D:/studio/venvs/tts/Scripts/python. CPU only.
  sfx.py index [--force]
  sfx.py search "heavy metal gate slam" [-n 5] [--max-dur 4] [--category impact]
  sfx.py check
"""
import argparse, hashlib, json, os, sys
from pathlib import Path

os.environ.setdefault("HF_HOME", "D:/studio/hf")
os.environ["CUDA_VISIBLE_DEVICES"] = ""   # the GPU belongs to the voice models
os.environ.setdefault("HF_HUB_OFFLINE", "1")  # weights are already cached
os.environ.setdefault("TRANSFORMERS_VERBOSITY", "error")

LIB = Path(os.environ.get("SFX_LIB", "D:/studio/assets/sfx"))
MANIFEST = Path(__file__).resolve().parent / "manifest.json"
CACHE = LIB / ".index"                    # dot folder: never treated as a sound
MODEL = "laion/clap-htsat-unfused"        # Apache-2.0
REV = "8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a"
SR = 48000
WIN = 10 * SR
AUDIO_EXT = {".mp3", ".wav", ".ogg", ".flac", ".aif", ".aiff"}
REQUIRED = ("file", "title", "source_url", "creator", "licence", "licence_url",
            "attribution_required", "attribution_text", "restrictions", "date",
            "sha256", "duration", "tags", "category")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load_manifest():
    return json.loads(MANIFEST.read_text(encoding="utf-8"))["sounds"]


def library_files():
    return sorted(p for p in LIB.rglob("*")
                  if p.is_file() and not any(x.startswith(".") for x in p.relative_to(LIB).parts))


def load_model():
    import torch
    from transformers import ClapModel, ClapProcessor, logging
    logging.disable_progress_bar()
    torch.set_num_threads(max(1, (os.cpu_count() or 4) // 2))
    return (ClapModel.from_pretrained(MODEL, revision=REV).eval(),
            ClapProcessor.from_pretrained(MODEL, revision=REV))


def unit(out):
    """Projected features as L2-normalised numpy (transformers 5 returns an output object)."""
    import torch
    t = out if torch.is_tensor(out) else out.pooler_output
    return torch.nn.functional.normalize(t, dim=-1).numpy()


def windows(y):
    """Fixed 10 s windows. CLAP's own cropping of longer clips is random, so scores would drift."""
    if len(y) <= WIN:
        return [y]
    starts = list(range(0, len(y) - WIN + 1, WIN))
    if starts[-1] + WIN < len(y):
        starts.append(len(y) - WIN)
    return [y[s:s + WIN] for s in starts]


def measure(path):
    import librosa, numpy as np, pyloudnorm
    stereo, sr = librosa.load(path, sr=None, mono=False)
    multi = np.atleast_2d(stereo)
    mono = multi.mean(axis=0)
    dur = multi.shape[1] / sr
    peak = float(np.abs(multi).max())
    db = lambda v: round(20 * float(np.log10(max(v, 1e-9))), 1)
    loud, kind = None, "LUFS"
    if dur >= 0.4:
        loud = float(pyloudnorm.Meter(sr).integrated_loudness(multi.T))
    if loud is None or not np.isfinite(loud):
        loud, kind = db(np.sqrt((multi ** 2).mean())), "RMS dBFS"
    hop = 256
    rms = librosa.feature.rms(y=mono, frame_length=1024, hop_length=hop)[0]
    cent = librosa.feature.spectral_centroid(y=mono, sr=sr, n_fft=1024, hop_length=hop)[0]
    n = min(len(rms), len(cent))
    info = dict(duration=round(dur, 3), sample_rate=sr, channels=multi.shape[0],
                loudness=round(loud, 1), loudness_kind=kind, peak_dbfs=db(peak),
                brightness_hz=int((cent[:n] * rms[:n]).sum() / max(rms[:n].sum(), 1e-9)),
                onset_s=round(float(np.argmax(rms >= 0.1 * rms.max())) * hop / sr, 3),
                peak_s=round(float(rms.argmax()) * hop / sr, 3))
    return info, librosa.resample(mono, orig_sr=sr, target_sr=SR)


def cmd_index(a):
    import numpy as np, torch
    CACHE.mkdir(parents=True, exist_ok=True)
    model = proc = None
    known, index, failed = load_manifest(), {}, 0
    for s in known:
        path = LIB / s["file"]
        if not path.exists():
            print("missing:", s["file"]); failed += 1; continue
        h = sha256(path)
        meta, emb = CACHE / f"{h}.json", CACHE / f"{h}.npy"
        if a.force or not (meta.exists() and emb.exists()):
            if model is None:
                model, proc = load_model()
            try:
                info, y = measure(path)
                vecs = []
                for w in windows(y):
                    inp = proc(audio=w, sampling_rate=SR, return_tensors="pt")
                    with torch.inference_mode():
                        vecs.append(unit(model.get_audio_features(**inp))[0])
            except Exception as e:
                print(f"failed: {s['file']}: {e}"); failed += 1; continue
            np.save(emb, np.stack(vecs))
            meta.write_text(json.dumps(info), encoding="utf-8")
            print("indexed:", s["file"], info)
        index[s["file"]] = h
    (CACHE / "index.json").write_text(json.dumps(index, indent=1), encoding="utf-8")
    print(f"{len(index)} sounds in the index, {failed} failed")
    return 1 if failed else 0


def cmd_search(a):
    import numpy as np, torch
    ipath = CACHE / "index.json"
    if not ipath.exists():
        sys.exit("no index yet: run  sfx.py index")
    index = json.loads(ipath.read_text(encoding="utf-8"))
    model, proc = load_model()
    with torch.inference_mode():
        q = unit(model.get_text_features(**proc(text=[a.description], return_tensors="pt", padding=True)))[0]
    hits, stale = [], 0
    for s in load_manifest():
        h = index.get(s["file"])
        if h is None:
            stale += 1; continue
        m = json.loads((CACHE / f"{h}.json").read_text(encoding="utf-8"))
        if a.max_dur and m["duration"] > a.max_dur:
            continue
        if a.category and a.category.lower() != s["category"].lower():
            continue
        sims = np.load(CACHE / f"{h}.npy") @ q
        best = int(sims.argmax())            # file score = its best 10 s window
        hits.append((float(sims[best]), best * 10 if len(sims) > 1 else 0, s, m))
    hits.sort(key=lambda x: -x[0])
    for score, at, s, m in hits[:a.n]:
        credit = "  CREDIT REQUIRED" if s["attribution_required"] else ""
        print(f"{score:.3f}  {s['file']}  [{s['category']}] {m['duration']:.1f}s  "
              f"{m['loudness']} {m['loudness_kind']}  onset {m['onset_s']}s"
              f"{f'  best near {at}s' if at else ''}{credit}")
    if not hits:
        print("no sound passes these filters")
    if stale:
        print(f"({stale} manifest sounds are not indexed: run  sfx.py index)")
    return 0


def cmd_check(a):
    problems, seen, hashes = [], set(), {}
    for s in load_manifest():
        name = s.get("file", "?")
        gone = [k for k in REQUIRED if k not in s]
        if gone:
            problems.append(f"{name}: missing fields {gone}")
        if not s.get("licence") or not s.get("licence_url"):
            problems.append(f"{name}: no licence")
        if s.get("attribution_required") and not s.get("attribution_text"):
            problems.append(f"{name}: credit required but no credit text")
        if name in seen:
            problems.append(f"{name}: listed twice")
        seen.add(name)
        path = LIB / name
        if not path.is_file():
            problems.append(f"{name}: file missing"); continue
        h = sha256(path)
        if h != s.get("sha256"):
            problems.append(f"{name}: hash differs from the manifest")
        if h in hashes:
            problems.append(f"{name}: same audio as {hashes[h]}")
        hashes[h] = name
    files = library_files()
    for p in files:
        rel = p.relative_to(LIB).as_posix()
        if rel not in seen:
            problems.append(f"{rel}: in the library but not in the manifest")
        if p.suffix.lower() not in AUDIO_EXT:
            problems.append(f"{rel}: not a supported audio file")
    print("\n".join(problems) if problems else "all files licensed and unchanged")
    print(f"{len(files)} files, {sum(p.stat().st_size for p in files) / 1e6:.1f} MB, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("index"); p.add_argument("--force", action="store_true"); p.set_defaults(f=cmd_index)
    p = sub.add_parser("search"); p.add_argument("description"); p.add_argument("-n", type=int, default=5)
    p.add_argument("--max-dur", type=float); p.add_argument("--category"); p.set_defaults(f=cmd_search)
    p = sub.add_parser("check"); p.set_defaults(f=cmd_check)
    args = ap.parse_args()
    sys.exit(args.f(args))
