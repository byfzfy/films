"""The finished video once more without its song: the same pictures (copied, not drawn again), and voice, effects and background from the stems of mix.py.
  D:/studio/venvs/audio/Scripts/python -X utf8 -I studio/editor/no_music.py <film> <finished video> <new file>
A video that was cut in the editor is cut the same way here. Loudness -14 LUFS like the first version, at most 9 dB louder. Checks its own result and writes nothing when it is wrong."""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")); FF = "D:/studio/tools/ffmpeg/bin/"; HID = dict(creationflags=0x08000000, capture_output=True, text=True, encoding="utf8", errors="replace"); CACHE = os.environ.get("STUDIO_CACHE", "C:/Users/gabri/studio-cache")
film, video, to = sys.argv[1:4]; FD = f"{ROOT}/src/films/{film}"; F = json.load(open(f"{FD}/film.json"))
def run(*a):
    r = subprocess.run(a, cwd=ROOT, **HID)
    if r.returncode: sys.exit(f"{os.path.basename(a[0])}: {(r.stderr or r.stdout).strip()[-600:]}")
    return r
lufs = lambda p: float(re.findall(r"I:\s+(-?[\d.]+) LUFS", run(FF + "ffmpeg", "-hide_banner", "-i", p, "-map", "0:a", "-af", "ebur128", "-f", "null", "-").stderr)[-1])
length = lambda p, s: float(run(FF + "ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", p).stdout.split()[0].strip(","))
E = json.loads(run("node", f"{ROOT}/studio/render/edit_plan.mjs", film).stdout or "{}") if os.path.exists(f"{FD}/edit.json") else {}
J = dict(E.get("sound") or dict(film=film, cuts=[[0, F["total"]]], gain=dict(voice=0, sound=0, music=0))); d = f"{CACHE}/{film}/nomusic"; os.makedirs(d, exist_ok=True); J["gain"] = {**J["gain"], "music": -200}; J["wav"] = f"{d}/sound.wav"; J["mp4"] = f"{d}/sound.mp4"; json.dump(J, open(f"{d}/job.json", "w", encoding="utf8"))
run(sys.executable, "-I", f"{ROOT}/studio/editor/edit_sound.py", f"{d}/job.json"); g = min(9., -14 - lufs(J["wav"])); L = length(video, "v"); tmp = to + ".new.mp4"; os.makedirs(os.path.dirname(os.path.abspath(to)), exist_ok=True)
run(FF + "ffmpeg", "-y", "-v", "error", "-i", video, "-i", J["wav"], "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.72:level=false:attack=3:release=80,aresample=48000,apad", "-c:a", "aac", "-b:a", "320k", "-t", f"{L}", "-movflags", "+faststart", tmp)
# is the song really gone? the known song stem is looked for in the new sound and, as a counter-check, in the first version
def heard(p):
    w = f"{d}/look.wav"; run(FF + "ffmpeg", "-y", "-v", "error", "-i", p, "-map", "0:a", "-ac", "1", "-ar", "48000", w); y = sf.read(w)[0]; m = sf.read(f"D:/studio/{film}/stems/music.wav", always_2d=True)[0].mean(1); m = np.concatenate([m[round(a * 1600):round(b * 1600)] for a, b in J["cuts"]]); n = min(len(y), len(m)) // 24000 * 24000; best = []
    for i in range(0, n - 47999, 48000):
        b, a = m[i:i + 48000], y[i:i + 48000]
        if np.sqrt(np.mean(b ** 2)) < 1e-4: continue
        c = np.fft.irfft(np.fft.rfft(a, 96000) * np.conj(np.fft.rfft(b, 96000)))[np.r_[0:480, -480:0]]; best.append(np.abs(c).max() / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))
    return round(float(np.median(best)), 3) if best else 0.
was, now = heard(video), heard(tmp); dv, da = length(tmp, "v"), length(tmp, "a"); ok = abs(dv - L) < .05 and abs(da - L) < .1 and now < .12 and was > now * 2
R = dict(ok=ok, song_found_before=was, song_found_now=now, seconds=round(dv, 3), sound_seconds=round(da, 3), louder_db=round(g, 1), lufs=lufs(tmp), note="Measured by a program, nobody listened."); print(json.dumps(R))
if not ok: os.replace(tmp, f"{d}/wrong.mp4"); sys.exit("The version without music is not right, so it was not saved: " + json.dumps(R))
os.replace(tmp, to); print(f"{to}  {os.path.getsize(to) / 1e6:.1f} MB")
