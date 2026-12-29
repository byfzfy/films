"""Pick the best Chatterbox take per line, then clean it gently for the film.

  D:/studio/venvs/audio/Scripts/python -I scripts/life-voice.py
Transcribes every take (Whisper, via studio/tools/speech_check.py), keeps the best one per line in
public/voice/life-<id>.wav, and writes word timings to src/films/life/words.json for synced captions.

Cleaning (replaces the old ffmpeg chain that sounded harsh): high-pass at 60 Hz, trim silence but keep
80 ms before and 160 ms after the words, short fades, level by the loudness of the speech itself
(no per-clip loudnorm pumping), soft peak limit, 48 kHz 16-bit.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf
from scipy.signal import butter, resample_poly, sosfilt

ROOT = os.path.join(os.path.dirname(__file__), "..")
CBX = "D:/studio/voice/life/cbx"
CAST = os.path.join(ROOT, "out", "life-cast.json")
OUT = os.path.join(ROOT, "public", "voice")


def clean(src, dst):
    y, sr = sf.read(src, dtype="float32")
    if y.ndim > 1:
        y = y.mean(axis=1)
    y = sosfilt(butter(2, 60, "highpass", fs=sr, output="sos"), y)
    hop = int(sr * 0.01)
    rms = np.array([np.sqrt(np.mean(y[i:i + hop] ** 2) + 1e-12) for i in range(0, len(y), hop)])
    db = 20 * np.log10(rms + 1e-9)
    on = np.where(db > db.max() - 38)[0]
    a = max(0, on[0] * hop - int(0.08 * sr))
    b = min(len(y), (on[-1] + 1) * hop + int(0.16 * sr))
    y = y[a:b]
    f = int(0.012 * sr)
    y[:f] *= np.linspace(0, 1, f)
    y[-f:] *= np.linspace(1, 0, f)
    # level from the voiced frames only
    rv = rms[on[0]:on[-1] + 1]
    speech = np.sqrt(np.mean(rv[rv > rv.max() * 0.1] ** 2))
    y = y * (10 ** (-20 / 20) / max(speech, 1e-6))
    y = np.tanh(y * 1.12) / np.tanh(1.12) * 0.89  # soft limit, peak about -1 dBFS
    y = resample_poly(y, 2, 1) if sr == 24000 else y
    sf.write(dst, y.astype(np.float32), 48000 if sr == 24000 else sr, subtype="PCM_16")
    return len(y) / 48000, a / sr


def main():
    sys.path.insert(0, os.path.join(ROOT, "studio", "tools"))
    from speech_check import check  # noqa: E402

    lines = json.load(open(CAST, encoding="utf8"))["lines"]
    os.makedirs(OUT, exist_ok=True)
    report, words = [], {}
    for ln in lines:
        best = None
        for k in (0, 1):
            path = f"{CBX}/{ln['id']}_t{k}.wav"
            if not os.path.exists(path):
                continue
            r = check(path, ln["text"])
            cps = len(ln["text"]) / max(r["duration_s"], 0.1)
            bad = sum(1 for i in r["issues"] if i["type"] in ("missing_words", "no_speech_detected"))
            score = r["wer"] + 0.4 * bad + (0.3 if cps < 9 or cps > 22 else 0)
            if best is None or score < best[0]:
                best = (score, k, r)
            if score < 0.05:
                break  # first take is already clean
        if best is None:
            print("NO TAKE", ln["id"])
            continue
        dur, off = clean(f"{CBX}/{ln['id']}_t{best[1]}.wav", f"{OUT}/life-{ln['id']}.wav")
        words[ln["id"]] = [[round(w["start"] - off, 2), round(w["end"] - off, 2)] for w in best[2]["words"]]
        report.append({"id": ln["id"], "take": best[1], "wer": best[2]["wer"], "score": round(best[0], 3), "dur": round(dur, 2), "heard": best[2]["heard"]})
        print(f"{ln['id']} t{best[1]} score {best[0]:.2f} {dur:.2f}s", flush=True)
    json.dump(report, open(f"{CBX}/picked.json", "w", encoding="utf8"), indent=1)
    json.dump(words, open(os.path.join(ROOT, "src", "films", "life", "words.json"), "w"))
    weak = [r for r in report if r["score"] > 0.25]
    print(f"picked {len(report)} lines; {len(weak)} weak:")
    for r in weak:
        print(f"  {r['id']} score {r['score']} heard: {r['heard']}")


if __name__ == "__main__":
    main()
