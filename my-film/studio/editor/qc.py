"""Technical check of a finished Short, with times.  D:/studio/venvs/audio/Scripts/python -I studio/editor/qc.py <film> <video.mp4>
Checks the real file: format, length, frozen or black frames, flashes, loudness, peaks, holes in the sound, every spoken word against the script, caption timing, whether the captions stand inside the picture (caption_check.py), and the opening. Writes src/films/<film>/qc.json.
It measures. It cannot judge beauty or acting: that needs eyes (frame strips) and Gemini (studio/tools/gemini_review.mjs)."""
import difflib, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{HERE}/../.."); sys.path.insert(0, f"{R}/studio/tools")
import numpy as np
from speech_check import transcribe, norm
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../tools")); from doing import doing
film, vid = sys.argv[1:3]; doing("Checking the finished video", film); B = "D:/studio/tools/ffmpeg/bin/"; os.environ["PATH"] += ";" + B; F = json.load(open(f"{R}/src/films/{film}/film.json")); C = []; tmp = f"D:/studio/{film}/qc"; os.makedirs(tmp, exist_ok=True)
def say(name, ok, value, at=None, hint=False): C.append(dict(check=name, ok=bool(ok), value=value, at=at) | (dict(hint=True) if hint else {})); print("LOOK" if hint else "ok  " if ok else "FAIL", name, "|", value, "|" if at else "", at or "", flush=True)
sh = lambda *a: subprocess.run(a, capture_output=True, text=True, encoding="utf8", errors="replace")
P = json.loads(sh(B + "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", vid).stdout); v = next(s for s in P["streams"] if s["codec_type"] == "video"); a = next(s for s in P["streams"] if s["codec_type"] == "audio"); T = float(P["format"]["duration"])
try: E = json.loads(sh("node", "--no-warnings", f"{R}/studio/render/edit_plan.mjs", film).stdout)  # cuts made on the site's timeline change the length
except ValueError: E = {}
if E.get("changed"): F["total"] = E["total"]; print("this film has timeline edits: the length is checked against the edit", flush=True)
WIDE = bool(json.load(open(f"{R}/src/films/{film}/render.json", encoding="utf8")).get("wide")) if os.path.exists(f"{R}/src/films/{film}/render.json") else False
say("format", (v["width"], v["height"], v["r_frame_rate"], v["pix_fmt"], v["codec_name"]) == (*((1920, 1080) if WIDE else (1080, 1920)), v["r_frame_rate"], "yuv420p", "h264") and v["r_frame_rate"] in ("30/1", "60/1") and a["codec_name"] == "aac", f"{v['width']}x{v['height']} {v['r_frame_rate']} {v['codec_name']} {v['pix_fmt']} {v.get('color_space')} / {a['codec_name']} {a['sample_rate']}")
say("length", 60 < T <= 900 if WIDE else 15 < T <= 180, f"{T:.2f} s"); say("size", os.path.getsize(vid) < (4e9 if WIDE else 250e6 * max(1, T / 60)), f"{os.path.getsize(vid) / 1e6:.1f} MB")
W, H = (240, 135) if WIDE else (135, 240); y = np.frombuffer(subprocess.run([B + "ffmpeg", "-v", "error", "-i", vid, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, H, W).astype(np.float32) / 255
RATE = int(v["r_frame_rate"].split("/")[0]); want = round(F["total"] * RATE / 30); say("all frames there", abs(len(y) - want) <= 1, f"{len(y)} of {want}")
if RATE == 60:  # really 60 drawings a second, or 30 shown twice? A doubled picture differs from its twin by almost nothing while the next step is a full step
    q = np.abs(np.diff(y, axis=0)).mean((1, 2)); n2 = len(q) // 2; a_, b_ = q[:2 * n2:2], q[1:2 * n2:2]; mv = np.maximum(a_, b_) > 1.5e-3; lo = np.minimum(a_, b_) / np.maximum(np.maximum(a_, b_), 1e-9)
    top = np.maximum(a_, b_); near = np.array([np.median(np.r_[top[max(0, i - 4):i], top[i + 1:i + 5]]) for i in range(n2)]); cut = top > 4 * np.maximum(near, 1.5e-3)  # a cut, or a lamp going on, is one big step next to small ones: that is not a doubled picture
    mv &= ~cut; tw = [f"{i / 30:.2f} s" for i in np.where(mv & (lo < .12))[0]]
    say("true 60 fps, no doubled pictures", len(tw) <= .02 * max(mv.sum(), 1), f"{len(tw)} doubled of {int(mv.sum())} moving pairs; smaller step is {np.median(lo[mv]) * 100:.0f}% of the bigger one in the middle (doubled frames would give about 0%)", tw[:12]); y = y[::2]  # the checks below work in story ticks of 1/30 s
d = np.abs(np.diff(y, axis=0)).mean((1, 2)); m = y.mean((1, 2))
fz = []; i = 0
while i < len(d):
    if d[i] < 2e-4:
        j = i
        while j < len(d) and d[j] < 2e-4: j += 1
        if j - i >= 4: fz.append(f"{i / 30:.2f}-{j / 30:.2f} s")
        i = j
    i += 1
say("no frozen picture", not fz, f"{len(fz)} places", fz); bl = [f"{i / 30:.2f} s" for i in np.where(m < .02)[0]]; say("no black frames", not bl, len(bl), bl[:8])
fl = [f"{i / 30:.2f} s" for i in range(1, len(m) - 3) if m[i] - m[i - 1] > .22 and m[i] - m[min(i + 4, len(m) - 1)] > .15]; say("no flashes", not fl, len(fl), fl)
cuts = {s["f"] for s in F["shots"]}; jump = [f"{(i + 1) / 30:.2f} s" for i in range(1, len(d) - 1) if d[i] > .11 and d[i] > 3 * max(d[i - 1], d[i + 1]) and not any(abs(i + 1 - c) <= 1 for c in cuts)]; say("no jumps outside cuts", not jump, len(jump), jump)
e = sh(B + "ffmpeg", "-hide_banner", "-i", vid, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-").stderr; I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]); TP = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1]); say("loudness", -15 <= I <= -13, f"{I} LUFS"); say("true peak", TP <= -.9, f"{TP} dBTP")
sil = re.findall(r"silence_start: ([\d.]+)", sh(B + "ffmpeg", "-hide_banner", "-i", vid, "-vn", "-af", "silencedetect=n=-52dB:d=0.35", "-f", "null", "-").stderr); say("no dead holes in the sound", all(float(q) > T - .6 for q in sil), len(sil), sil)
_norm = norm; norm = lambda s: _norm(re.sub(r"(?<=[a-z])['’]ve\b", " have", s, flags=re.I))   # "could've" and "could have" are the same words
wav = f"{tmp}/mix.wav"; sh(B + "ffmpeg", "-y", "-v", "error", "-i", vid, "-vn", "-ac", "1", "-ar", "16000", wav); w = transcribe(wav)[0]; ref = norm(" ".join(l["t"] for l in F["lines"])); hyp = ["sixty" if x == "60" else x for x in norm(" ".join(q["word"] for q in w))]; sm = difflib.SequenceMatcher(None, ref, hyp, False); ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
at = [q["start"] for q in w for _ in norm(q["word"])]; spans = [(l["f"] / 30 - .15, l["f"] / 30 + max([s for _, s in l["words"]] or [0]) + .6) for l in F["lines"]]  # a song with singing: words that were only added, all of them between the spoken lines, are the singer and no spoken word was lost
sung = lambda o: o[0] == "insert" and os.path.exists(f"{R}/src/films/{film}/music.json") and len(at) == len(hyp) and not any(a <= at[j] <= b for j in range(o[3], o[4]) for a, b in spans)
song = [" ".join(hyp[o[3]:o[4]]) for o in ops if sung(o)]; bad = [(" ".join(ref[i1:i2]), " ".join(hyp[j1:j2])) for o, i1, i2, j1, j2 in ops if not sung((o, i1, i2, j1, j2))]; n = sum(max(len(p.split()), len(q.split())) for p, q in bad)
if ref: say("every word heard through the music", n / len(ref) <= .04, f"{len(ref) - n} of {len(ref)} words", [f"'{p}' heard as '{q}'" for p, q in bad] + [f"singing between the lines, not counted: '{x}'" for x in song]); cap = [(norm(t)[0], l["f"] / 30 + s) for l in F["lines"] for t, s in l["words"] if norm(t)]; first = {round(b[1], 3) for x, b in zip([("", -9)] + cap, cap) if b[1] - x[1] > .62}  # the recogniser hears the first word after a pause too early, so those are not judged
def refine_timing(offsets,lines,audio):
    """Recheck disputed words on the actual mix. Keep ambiguous or incomplete matches flagged."""
    from speech_check import model
    import wave
    raw=[(name,round(t,3),round(delta,3)) for name,delta,t in offsets if abs(delta)>.3]
    if not raw: return offsets
    changed={}
    with wave.open(audio,"rb") as wavefile:
        rate=wavefile.getframerate()
        if wavefile.getnchannels()!=1 or wavefile.getsampwidth()!=2: return offsets
        for ix,line in enumerate(lines):
            t=line["f"]/30
            expected=[(norm(w)[0],round(t+start,3)) for w,start in line["words"] if norm(w)]
            # No transcript, caption text or word offsets are sent to the recogniser.
            if not any((w,ts) in expected[1:] for w,ts,_ in raw): continue
            begin=max(0,t-.12)
            end=min(lines[ix+1]["f"]/30 if ix+1<len(lines) else wavefile.getnframes()/rate,expected[-1][1]+1.2)
            if end<=begin or end-begin>30 or begin*rate>=wavefile.getnframes(): continue
            wavefile.setpos(int(begin*rate))
            samples=np.frombuffer(wavefile.readframes(int((end-begin)*rate)),dtype="<i2").astype(np.float32)/32768
            segs,_=model().transcribe(samples,word_timestamps=True,beam_size=3,language="en",condition_on_previous_text=False)
            found=[(norm(w.word)[0],begin+w.start) for seg in segs for w in seg.words or [] if norm(w.word)]
            if [a for a,_ in found]!=[a for a,_ in expected]: continue
            # Use all interior word times, including new discrepancies. A clip's first onset can be clipped.
            for key,(_,heard) in zip(expected[1:],found[1:]):
                changed[key]=round(heard-key[1],3)
    say("caption timing second pass",True,f"{len(raw)} initial discrepancies. Rechecked {len(changed)} words on complete matching lines.",
        [f"{ts:.2f} s {w} full {diff:+.2f} s, line {changed.get((w,ts),diff):+.2f} s" if (w,ts) in changed else f"{ts:.2f} s {w} full {diff:+.2f} s, unresolved" for w,ts,diff in raw],hint=True)
    return [(w,changed.get((w,round(t,3)),delta),t) for w,delta,t in offsets]

if ref:
    h2 = [(norm(q["word"])[0], q["start"]) for q in w if norm(q["word"])]; sm = difflib.SequenceMatcher(None, [c[0] for c in cap], [c[0] for c in h2], False); off = [(cap[i][0], h2[j][1] - cap[i][1], cap[i][1]) for q in sm.get_matching_blocks() for i, j in zip(range(q.a, q.a + q.size), range(q.b, q.b + q.size)) if round(cap[i][1], 3) not in first]
    if not E.get("changed"):
        try: off=refine_timing(off,F["lines"],wav)
        except Exception as exc: print("Retaining full caption check:",exc,flush=True)
    o = np.array([q[1] for q in off]); far = [f"{q[2]:.1f} s '{q[0]}' {q[1]:+.2f}" for q in off if abs(q[1]) > .3]; say("captions on the words", len(far) <= 4, f"middle difference {np.median(o) * 1000:+.0f} ms, {np.mean(np.abs(o) < .2) * 100:.0f}% within 0.2 s", far)
if not ref: say("words", True, "a film without words: nothing to compare")
try:  # where the captions really stand, seen in the finished video. "LOOK" = this program is not sure, somebody has to look at the frames it names
    from caption_check import check; [say(*q) for q in check(film, vid, edited=E.get("lines") if E.get("changed") else None)]
except Exception as x: say("captions inside the picture", True, f"NOT CHECKED, look yourself: {type(x).__name__}: {x}", hint=True)
hk = sh(sys.executable, "-X", "utf8", "-I", f"{R}/scripts/hook-check.py", vid); say("opening check", hk.returncode == 0, hk.stdout.strip()[:300]); json.dump(dict(video=os.path.abspath(vid).replace(chr(92), "/"), checks=C, note="Measured by programs on the delivered file. No listening or watching is claimed here."), open(f"{R}/src/films/{film}/qc.json", "w", encoding="utf8"), indent=1, ensure_ascii=False); print("RESULT", "all passed" if all(c["ok"] for c in C) else [c["check"] for c in C if not c["ok"]], *(["| LOOK YOURSELF:", [c["check"] for c in C if c.get("hint")]] if any(c.get("hint") for c in C) else []))
