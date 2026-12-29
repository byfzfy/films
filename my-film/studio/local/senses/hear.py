"""Local ears. Measured facts about a sound file or a video's sound. No outside service, CPU only.
python -I studio/local/senses/hear.py <file> [--json] [--script "text"|file.txt] [--lang en|es] [--events 1.2,3.4]
       [--model small|medium] [--no-words] [--tags] [--stumble] [--tone]
Every number is measured. What could not be measured says "not measured" and why."""
import argparse, difflib, json, os, re, subprocess, sys, unicodedata
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.join(HERE, "../../tools")
sys.path.append(os.path.join(HERE, "../../voice"))
NM = "not measured"; NOWIN = 0x08000000; SR = 48000
os.environ.setdefault("HF_HUB_OFFLINE", "1")


def run(a): return subprocess.run(a, capture_output=True, creationflags=NOWIN)
def db(x): return round(float(20 * np.log10(max(float(x), 1e-6))), 1)
def r2(x): return round(float(x), 2)


def decode(path, sr=SR):
    p = run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"])
    x = np.frombuffer(p.stdout, np.float32)
    if not len(x): raise SystemExit(f"hear.py: no sound could be read from {path}: {p.stderr.decode(errors='replace')[-200:].strip() or 'no audio stream'}")
    return x.reshape(-1, 2)


def spans(mask, step, least):
    """[start, end] in seconds where mask is true for at least `least` seconds"""
    m = np.diff(np.concatenate([[0], mask.astype(int), [0]]))
    return [[r2(a * step), r2(b * step)] for a, b in zip(np.where(m == 1)[0], np.where(m == -1)[0]) if (b - a) * step >= least - 1e-9]


def rms(x, hop):
    n = len(x) // hop
    return np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)


def loudness(path):
    s = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr.decode(errors="replace")
    s = s[s.rfind("Summary:"):]
    g = lambda k: (lambda m: float(m.group(1)) if m and m.group(1) != "-inf" else NM)(re.search(k + r":\s*(-?[\d.]+|-inf)", s))
    return dict(lufs=g("I"), lra=g("LRA"), true_peak_dbfs=g("Peak"))


def clipping(st):
    """runs of 3+ samples at full scale, or 4+ identical samples at the file's own ceiling (clipped, then turned down)"""
    peak = float(np.abs(st).max()); hits = []
    for c in range(2):
        x = st[:, c]; a = np.abs(x)
        for m, need in ((a >= 0.995, 3), ((a >= peak * 0.995) & (peak > 0.2) & np.concatenate([[False], np.abs(np.diff(x)) < 2e-5]), 3)):
            d = np.diff(np.concatenate([[0], m.astype(np.int8), [0]])); i, j = np.where(d == 1)[0], np.where(d == -1)[0]
            hits += list(i[(j - i) >= need])
    hits = sorted(hits); times = []
    for h in hits:
        if not times or h / SR - times[-1] > 0.5: times.append(r2(h / SR))
    return dict(peak_dbfs=db(peak), clipped_runs=len(hits), at=times[:12])


def hum(x, q):
    """mains hum: a steady line at 50/60 Hz and harmonics inside the quiet parts"""
    hop = SR // 50; idx = np.where(q)[0]
    if len(idx) * 0.02 < 0.6: return dict(hum=NM, why="no quiet part long enough to separate hum from the sound")
    y = np.concatenate([x[i * hop:(i + 1) * hop] for i in idx]); N = min(16384, len(y))
    S = np.mean([np.abs(np.fft.rfft(y[i:i + N] * np.hanning(N))) ** 2 for i in range(0, len(y) - N + 1, N // 2)], 0) * (2 / np.hanning(N).sum()) ** 2
    f = np.fft.rfftfreq(N, 1 / SR); best = None
    for base in (50, 60):
        found = []
        for h in (base, base * 2, base * 3):
            near = (abs(f - h) <= 3); ring = (abs(f - h) <= 30) & (abs(f - h) > 7)
            pk = S[near].max(); prom = 10 * np.log10(pk / (np.median(S[ring]) + 1e-20) + 1e-20); lvl = 10 * np.log10(pk + 1e-20)
            if prom > 22 and lvl > -62: found.append((h, round(float(lvl), 1), round(float(prom), 1)))
        if found and (not best or max(v[1] for v in found) > max(v[1] for v in best[1])): best = (base, found)
    return dict(hum=bool(best), base_hz=best[0] if best else None, lines=best[1] if best else [])


def pitch(mono16, words):
    W, H, sr = 640, 160, 16000
    keep = []
    for w in words:
        a, b = int(w["start"] * sr), int(w["end"] * sr)
        keep += list(range(a, max(a, b - W), H))
    if len(keep) < 20: return dict(median_hz=NM, why="too little speech")
    F = np.stack([mono16[i:i + W] for i in keep if i + W <= len(mono16)]); F = F - F.mean(1, keepdims=True)
    S = np.fft.rfft(F, 2 * W); A = np.fft.irfft(S * np.conj(S))[:, :W]
    A = A / (A[:, :1] + 1e-9) * (W / (W - np.arange(W)))
    lo, hi = sr // 450, sr // 65; seg = A[:, lo:hi]; top = seg.max(1)
    first = np.argmax(seg >= top[:, None] * 0.9, 1)          # first strong peak, to avoid the octave below
    lag = np.array([lo + k + int(np.argmax(seg[n, k:k + 20])) for n, k in enumerate(first)])
    v = (top > 0.55) & (np.sqrt((F ** 2).mean(1)) > 0.008)
    f0 = sr / lag[v]
    if len(f0) < 20: return dict(median_hz=NM, why="no clear voiced speech")
    st = 12 * np.log2(f0 / np.median(f0)); st = st[np.abs(st) < 12]
    lo_, hi_ = np.percentile(st, [10, 90])
    return dict(median_hz=round(float(np.median(f0))), range_semitones=r2(hi_ - lo_), std_semitones=r2(st.std()), monotone=bool(hi_ - lo_ < 3.0))


def norm(text, lang):
    t = text
    if lang == "en":
        try:
            from spoken import spoken; t = spoken(t)
        except Exception: pass
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]+", " ", t.replace("'", "").replace("’", "")).split()


def against_script(words, script, lang):
    heard, idx = [], []
    for i, w in enumerate(words):
        for t in norm(w["w"], lang): heard.append(t); idx.append(i)
    want = norm(script, lang); wrong, missing, extra = [], [], []
    at = lambda j: words[idx[min(j, len(idx) - 1)]]["start"] if idx else None
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=want, b=heard, autojunk=False).get_opcodes():
        if op == "equal": continue
        a, b = want[i1:i2], heard[j1:j2]
        if "".join(a) == "".join(b): continue                  # same letters, only split differently
        if op == "replace": wrong.append(dict(script=" ".join(a), heard=" ".join(b), t=at(j1)))
        elif op == "delete": missing.append(dict(script=" ".join(a), t=at(j1)))
        else: extra.append(dict(heard=" ".join(b), t=at(j1)))
    n = sum(max(len(x["script"].split()), 1) for x in wrong) + sum(len(x["script"].split()) for x in missing) + sum(len(x["heard"].split()) for x in extra)
    return dict(words_in_script=len(want), error_rate=r2(n / max(len(want), 1)), wrong=wrong, missing=missing, extra=extra)


_w = {}
def transcribe(path, model="small", lang=None):
    from faster_whisper import WhisperModel
    if model not in _w:
        local = f"C:/Users/gabri/studio-models/faster-whisper-{model}"
        _w[model] = WhisperModel(local if os.path.isdir(local) else model, device="cpu", compute_type="int8", cpu_threads=8, local_files_only=True)
    y = decode(path, 16000).mean(1)
    seg, info = _w[model].transcribe(y, language=lang, word_timestamps=True, vad_filter=True, condition_on_previous_text=False, beam_size=5)
    words = [dict(w=w.word.strip(), start=r2(w.start), end=r2(w.end), sure=r2(w.probability)) for s in seg for w in (s.words or [])]
    return words, info.language, r2(info.language_probability), y


# ---- sound events: CLAP (laion/clap-htsat-unfused, Apache-2.0), already on D:
LABELS = dict(music="music playing", speech="a person speaking", effects="a sound effect, a thud or a whoosh", weather="rain or wind noise", quiet="silence")
def tags(st, win=2.5, hop=1.0):
    os.environ["HF_HOME"] = "D:/studio/hf"
    import torch
    from transformers import ClapModel, ClapProcessor
    if "clap" not in _w:
        m = "laion/clap-htsat-unfused"
        _w["clap"] = (ClapModel.from_pretrained(m, local_files_only=True, cache_dir="D:/studio/hf/hub").eval(), ClapProcessor.from_pretrained(m, local_files_only=True, cache_dir="D:/studio/hf/hub"))
    model, proc = _w["clap"]; y = st.mean(1); L = len(y) / SR
    starts = [float(s) for s in np.arange(0, max(L - win, 0) + 1e-9, hop)] or [0.0]
    if L - (starts[-1] + win) > 0.3: starts.append(L - win)
    out = []
    for i in range(0, len(starts), 16):
        clips = [y[int(s * SR):int((s + win) * SR)] for s in starts[i:i + 16]]
        inp = proc(text=list(LABELS.values()), audio=clips, sampling_rate=SR, return_tensors="pt", padding=True)
        with torch.no_grad(): p = model(**inp).logits_per_audio.softmax(-1).numpy()
        for s, c, q in zip(starts[i:i + 16], clips, p):
            lv = float(np.sqrt((c ** 2).mean() + 1e-12))
            q_ = dict(zip(LABELS, [r2(v) for v in q])) if lv > 0.003 else dict(quiet=1.0)
            out.append(dict(t=r2(s), **q_))
    return out, win, L


def music_spans(st):
    T, win, L = tags(st, 3.0, 1.5 if len(st) / SR > 30 else 0.5)
    m = [x.get("music", 0) > 0.45 for x in T]
    seg = []
    for x, on in zip(T, m):
        if not on: continue
        a, b = x["t"], x["t"] + win
        if seg and a <= seg[-1][1] + 0.6: seg[-1][1] = b
        else: seg.append([a, b])
    return [[r2(a + (0.5 if a > 0 else 0)), r2(min(b - (0.5 if b < L - 0.1 else 0), L))] for a, b in seg if b - a >= 3.0]


def find_tone(st):
    """a pure high test tone laid over the mix: one narrow band holding most of the energy"""
    y = st.mean(1); N, H = 4096, 2048; f = np.fft.rfftfreq(N, 1 / SR); best = []
    frames = np.lib.stride_tricks.sliding_window_view(y, N)[::H]
    S = np.abs(np.fft.rfft(frames * np.hanning(N))) ** 2
    band = (f > 700); k = np.argmax(S * band, 1); frac = np.array([S[i, max(j - 3, 0):j + 4].sum() for i, j in enumerate(k)]) / (S.sum(1) + 1e-12)
    on = (frac > 0.3) & (np.sqrt((frames ** 2).mean(1)) > 0.01)
    for a, b in spans(on, H / SR, 0.6):
        ks = f[k[int(a * SR / H):int(b * SR / H)]]
        if np.std(ks) < 30: best.append(dict(at=a, to=b, hz=round(float(np.median(ks)))))
    return best


def stumble(path):
    """the biggest jump of the beat grid inside one clip, in beats (0 = steady, 0.5 = fully off)"""
    import librosa
    y = decode(path, 22050).mean(1); env = librosa.onset.onset_strength(y=y, sr=22050, hop_length=256); fps = 22050 / 256
    env = env - env.mean(); ac = librosa.autocorrelate(env, max_size=int(fps * 1.2)); lo = int(fps * 0.3)
    if len(ac) <= lo + 2 or ac[lo:].max() < ac[0] * 0.08: return dict(beat_jump=NM, why="no steady beat found")
    k = lo + int(np.argmax(ac[lo:])); d = (ac[k - 1] - ac[k + 1]) / (2 * (ac[k - 1] - 2 * ac[k] + ac[k + 1]) - 1e-9); P = k + float(np.clip(d, -0.5, 0.5))
    z = np.maximum(env, 0) * np.exp(-2j * np.pi * np.arange(len(env)) / P); W = int(fps * 2.2); best, at = 0.0, None
    for s in range(W, len(env) - W, 4):
        a, b = z[s - W:s].sum(), z[s:s + W].sum(); ma, mb = abs(a) / (np.maximum(env[s - W:s], 0).sum() + 1e-9), abs(b) / (np.maximum(env[s:s + W], 0).sum() + 1e-9)
        j = abs(np.angle(b * np.conj(a))) / (2 * np.pi) * min(ma, mb, 0.5) * 2
        if j > best: best, at = j, s / fps
    return dict(beat_jump=r2(best), at=r2(at) if at else None, beat_s=r2(P / fps))


def tempo(mono22):
    import librosa
    t, b = librosa.beat.beat_track(y=mono22, sr=22050, units="time")
    if len(b) < 8: return dict(bpm=NM, why="no beat found")
    iv = np.diff(b); reg = float(iv.std() / iv.mean())
    if reg > 0.12: return dict(bpm=NM, why="beat not steady enough to name a tempo")
    return dict(bpm=round(float(np.atleast_1d(t)[0]), 1), beats=len(b), first_beats=[r2(v) for v in b[:8]])


def offsets(mono22, events):
    import librosa
    on = librosa.onset.onset_detect(y=mono22, sr=22050, units="time", hop_length=256, backtrack=True, delta=0.15)
    out = []
    for e in events:
        near = [o for o in on if abs(o - e) <= 1.0]
        if not near: out.append(dict(event=e, offset_s=NM, why="no sound starts within 1 s of this time")); continue
        o = min(near, key=lambda v: abs(v - e)); out.append(dict(event=e, sound_at=r2(o), offset_s=r2(o - e)))
    return out


SPK = "C:/Users/gabri/studio-models/wespeaker/voxceleb_resnet34_LM.onnx"    # Wespeaker ResNet34-LM, CC-BY-4.0 (credit Wespeaker)
def speakers(y16, words):
    """how many different voices: an embedding for every stretch of speech of 1.2 s or more, then grouped by likeness"""
    if not os.path.isfile(SPK): return dict(count=NM, why="speaker model not downloaded")
    import onnxruntime as ort, torch, torchaudio.compliance.kaldi as K
    runs = []
    for w in words:
        if runs and w["start"] - runs[-1][1] < 0.3 and w["end"] - runs[-1][0] < 6: runs[-1][1] = w["end"]
        else: runs.append([w["start"], w["end"]])
    runs = [r for r in runs if r[1] - r[0] >= 1.2]
    if not runs: return dict(count=NM, why="no stretch of speech of 1.2 s or more")
    S = ort.InferenceSession(SPK, providers=["CPUExecutionProvider"]); E = []
    for a, b in runs:
        f = K.fbank(torch.from_numpy(y16[int(a * 16000):int(b * 16000)].copy())[None] * 32768, num_mel_bins=80, frame_length=25, frame_shift=10, sample_frequency=16000, window_type="hamming", dither=0.0)
        v = S.run(None, {S.get_inputs()[0].name: (f - f.mean(0))[None].numpy()})[0][0]; E.append(v / np.linalg.norm(v))
    groups = [[i] for i in range(len(E))]; like = lambda p, q: float(np.mean([E[i] @ E[j] for i in p for j in q]))
    while len(groups) > 1:
        s, i, j = max((like(groups[i], groups[j]), i, j) for i in range(len(groups)) for j in range(i + 1, len(groups)))
        if s < 0.32: break
        groups[i] += groups.pop(j)
    groups.sort(key=min)
    return dict(count=len(groups), speakers=[[[r2(runs[i][0]), r2(runs[i][1])] for i in sorted(g)] for g in groups], note="an estimate; voices heard only in pieces under 1.2 s are not counted")


def measure(path, script=None, lang=None, model="small", words_on=True, events=None, tags_on=False):
    st = decode(path); mono = st.mean(1); L = len(st) / SR
    F = dict(file=os.path.abspath(path).replace("\\", "/"), duration_s=r2(L), **loudness(path), **clipping(st))
    hop = SR // 50; e = rms(mono, hop); edb = 20 * np.log10(e)
    sil = spans(edb < -50, 0.02, 0.6)
    F["silences"] = [s for s in sil if s[0] > 0.05 and s[1] < L - 0.05]
    F["silence_at_start_s"] = next((s[1] for s in sil if s[0] <= 0.05), 0.0); F["silence_at_end_s"] = next((r2(L - s[0]) for s in sil if s[1] >= L - 0.05), 0.0)
    q = (edb < np.percentile(edb, 10) + 6) & (edb < -34)
    F["noise_floor_dbfs"] = db(np.median(e[q])) if q.sum() >= 10 else NM
    F["hum"] = hum(mono, q)
    import librosa
    m22 = librosa.resample(mono, orig_sr=SR, target_sr=22050)
    words = []
    if words_on:
        words, lg, lp, y16 = transcribe(path, model, lang)
        F["speech_model"] = f"faster-whisper {model} (CPU)"
        if not words:
            F.update(words=[], language=NM, speaking=dict(words_per_s=NM, why="no speech found"), pitch=dict(median_hz=NM, why="no speech found"), voice_level=dict(voice_above_background_db=NM, why="no speech found"))
        else:
            F.update(words=words, language=lg, language_sure=lp, text=" ".join(w["w"] for w in words))
            talk = sum(w["end"] - w["start"] for w in words)
            gaps = [[words[i]["end"], words[i + 1]["start"]] for i in range(len(words) - 1) if words[i + 1]["start"] - words[i]["end"] >= 0.25]
            F["speaking"] = dict(words=len(words), words_per_s=r2(len(words) / max(words[-1]["end"] - words[0]["start"], 0.1)), words_per_s_without_pauses=r2(len(words) / max(talk, 0.1)))
            F["pauses"] = dict(count=len(gaps), longest_s=r2(max([b - a for a, b in gaps], default=0)), over_1s=[[r2(a), r2(b)] for a, b in gaps if b - a > 1.0])
            F["unsure_words"] = [dict(w=w["w"], t=w["start"], sure=w["sure"]) for w in words if w["sure"] < 0.5]
            F["mean_word_sure"] = r2(np.mean([w["sure"] for w in words]))
            F["pitch"] = pitch(y16, words)
            mask = np.zeros(len(e), bool)
            for w in words: mask[max(int((w["start"] - 0.15) * 50), 0):int((w["end"] + 0.25) * 50)] = True
            bg = ~mask; vo = mask & (edb > -55)          # silent gaps count too: there the voice stands free
            if bg.sum() >= 15 and vo.sum() >= 15:
                v, b = db(np.percentile(e[vo], 75)), db(np.median(e[bg]))
                F["voice_level"] = dict(voice_dbfs=v, between_words_dbfs=b, voice_above_background_db=r2(v - b))
            else: F["voice_level"] = dict(voice_above_background_db=NM, why="no gap between words to compare with")
    else: F["words"] = NM
    if script is not None:
        F["script_check"] = against_script(words, script, F.get("language") if F.get("language") != NM else "en") if words_on else NM
    talk = sum(w["end"] - w["start"] for w in words)
    F["tempo"] = dict(bpm=NM, why="mostly speech: a beat found under talk would mean nothing") if talk > 0.45 * L else tempo(m22)
    if events: F["sync"] = offsets(m22, events)
    if tags_on:
        try:
            T, win, _ = tags(st)
            F["sound_events"] = {k: [[x["t"], r2(x["t"] + win)] for x in T if x.get(k, 0) > 0.55][:10] for k in LABELS if k != "quiet"}
            F["music_spans"] = music_spans(st)
        except Exception as ex: F["sound_events"] = NM; F["sound_events_why"] = str(ex)[:160]
    F["emotion"] = NM + " (no emotion model installed)"
    try: F["speaker_count"] = speakers(y16, words) if words else NM + " (no words)"
    except Exception as ex: F["speaker_count"] = NM + f" ({str(ex)[:120]})"
    return F


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file"); ap.add_argument("--json", action="store_true"); ap.add_argument("--script"); ap.add_argument("--lang"); ap.add_argument("--events")
    ap.add_argument("--model", default=os.environ.get("STUDIO_WHISPER", "small")); ap.add_argument("--no-words", action="store_true"); ap.add_argument("--tags", action="store_true")
    ap.add_argument("--stumble", action="store_true"); ap.add_argument("--tone", action="store_true"); ap.add_argument("--music", action="store_true")
    a = ap.parse_args(); sys.stdout.reconfigure(encoding="utf-8")
    if not os.path.isfile(a.file): raise SystemExit(f"hear.py: no such file: {a.file}")
    if a.stumble: F = stumble(a.file)
    elif a.tone: F = dict(tones=find_tone(decode(a.file)))
    elif a.music: F = dict(music_spans=music_spans(decode(a.file)))
    else:
        s = a.script
        if s and os.path.isfile(s): s = open(s, encoding="utf8").read()
        F = measure(a.file, s, a.lang, a.model, not a.no_words, [float(v) for v in a.events.split(",")] if a.events else None, a.tags)
    if a.json or a.stumble or a.tone or a.music: print(json.dumps(F, ensure_ascii=False))
    else:
        for k, v in F.items():
            if k != "words": print(f"{k}: {json.dumps(v, ensure_ascii=False)}")


if __name__ == "__main__": main()
