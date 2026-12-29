"""beatmap.py - turn the director's phonk track into a frame-accurate beat map for Remotion.

Usage (audio venv, which has librosa):
  D:/studio/venvs/audio/Scripts/python -I .claude/skills/phonk-beat-sync/beatmap.py TRACK [--fps 30]
      [--start 0] [--dur 60] [--bpm-hint 0] [--out src/films/<name>/beatmap.json]

TRACK is the MP3/WAV the director supplied (never synthesised, never downloaded).
--start/--dur pick the section of the song the Short will use (seconds in the song).
Every time in the output is relative to that section start, i.e. film time.

Output JSON: bpm, beat_s, beats_s/beats_f (every beat), bars_s/bars_f (downbeats, phase picked by
the strongest low-band kick), drops_s/drops_f (biggest energy rises, best first), breaks_s
(sudden energy falls), energy_1s (loudness curve), plus a confidence note.
Use beats_f for cuts, pops and squash; bars_f for scene changes; drops_f[0] for the big hit.
"""
import argparse, json, sys
import numpy as np
import librosa

ap = argparse.ArgumentParser()
ap.add_argument("track")
ap.add_argument("--fps", type=float, default=30)
ap.add_argument("--start", type=float, default=0.0)
ap.add_argument("--dur", type=float, default=0.0, help="0 = to the end")
ap.add_argument("--bpm-hint", type=float, default=0.0, help="phonk is often 120-160; 0 = auto")
ap.add_argument("--out", default="")
a = ap.parse_args()

SR, HOP = 22050, 256
y, sr = librosa.load(a.track, sr=SR, mono=True, offset=a.start, duration=a.dur or None)
dur = len(y) / sr
if dur < 2:
    sys.exit("section too short")

oenv = librosa.onset.onset_strength(y=y, sr=sr, hop_length=HOP)
kw = {"start_bpm": a.bpm_hint} if a.bpm_hint else {}
tempo, beats = librosa.beat.beat_track(onset_envelope=oenv, sr=sr, hop_length=HOP, units="time", **kw)
bpm = float(np.atleast_1d(tempo)[0])
beats = np.asarray(beats, float)

# Regularise: fit a straight grid (phonk is quantised) through the tracked beats.
if len(beats) >= 8:
    k = np.round((beats - beats[0]) / (60.0 / bpm))
    period, phase = np.polyfit(k, beats, 1)
    grid = phase + period * np.arange(int(np.floor(-phase / period)), int((dur - phase) / period) + 1)
    grid = grid[(grid >= -1e-3) & (grid < dur)]
    jitter_ms = float(np.median(np.abs(beats - (phase + period * k))) * 1000)
    bpm = 60.0 / period
else:
    period, grid, jitter_ms = 60.0 / bpm, beats, float("nan")

# Refine phase: librosa's tracker can sit a few frames late. Slide the grid by -half..+half a beat
# (5 ms steps) and keep the shift that lands on the most onset energy (transients = kicks/snares).
ot = librosa.frames_to_time(np.arange(len(oenv)), sr=sr, hop_length=HOP)
def grid_energy(g):
    idx = np.clip(np.searchsorted(ot, g), 0, len(oenv) - 1)
    return float(oenv[idx].sum())
shifts = np.arange(-period / 2, period / 2, 0.005)
best = shifts[int(np.argmax([grid_energy(grid + s) for s in shifts]))]
phase0 = (grid[0] + best) % period
grid = phase0 + period * np.arange(int((dur - phase0) / period) + 1)
phase_shift_ms = round(float(best) * 1000, 1)

# Downbeat phase: which of the 4 beat positions carries the most low-band (<150 Hz) kick energy.
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=HOP))
fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
low = S[fr < 150].sum(0)
lowon = np.maximum(0, np.diff(low, prepend=low[0]))
lt = librosa.frames_to_time(np.arange(len(lowon)), sr=sr, hop_length=HOP)
def kick_at(t):
    m = np.abs(lt - t) < 0.04
    return float(lowon[m].max()) if m.any() else 0.0
score = [sum(kick_at(t) for t in grid[p::4]) for p in range(4)]
p0 = int(np.argmax(score))
bars = grid[p0::4]

# Energy curve (4 Hz) for drops and breaks.
rms = librosa.feature.rms(y=y, hop_length=HOP)[0]
rt = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=HOP)
win = int(0.5 * sr / HOP)
sm = np.convolve(rms, np.ones(win) / win, "same")
step = int(0.25 * sr / HOP)
e = sm[::step]; et = rt[::step]
rise = np.diff(e) / (e.max() + 1e-9)
def snap(t):  # snap to the nearest bar if within half a beat, else nearest beat
    nb = bars[np.argmin(np.abs(bars - t))] if len(bars) else t
    return float(nb) if abs(nb - t) < period / 2 else float(grid[np.argmin(np.abs(grid - t))])
def top(idx, n=4, gap=4.0):
    picked = []
    for i in idx:
        t = snap(float(et[i + 1]))
        if all(abs(t - q) > gap for q in picked):
            picked.append(t)
        if len(picked) == n:
            break
    return picked
drops = top(np.argsort(rise)[::-1])
breaks = top(np.argsort(rise))

f = lambda ts: [int(round(t * a.fps)) for t in ts]
r = lambda ts: [round(float(t), 4) for t in ts]
out = {
    "track": a.track, "section_start_s": a.start, "section_dur_s": round(dur, 3), "fps": a.fps,
    "bpm": round(bpm, 2), "beat_s": round(period, 5), "beat_frames": round(period * a.fps, 3),
    "beats_s": r(grid), "beats_f": f(grid), "bars_s": r(bars), "bars_f": f(bars),
    "drops_s": r(drops), "drops_f": f(drops), "breaks_s": r(breaks), "breaks_f": f(breaks),
    "energy_1s": [round(float(sm[(rt >= s) & (rt < s + 1)].mean()), 4) for s in range(int(dur))],
    "beat_jitter_ms": round(jitter_ms, 1), "phase_shift_ms": phase_shift_ms,
    "note": "Grid fitted to tracked beats. Check drops_s by ear/spectrogram before locking the cut; "
            "if bpm looks halved/doubled, re-run with --bpm-hint.",
}
js = json.dumps(out, indent=1)
if a.out:
    open(a.out, "w", encoding="utf-8").write(js)
print(json.dumps({k: out[k] for k in ("bpm", "beat_s", "beat_jitter_ms", "phase_shift_ms", "drops_s", "breaks_s")}))
print("first beats:", out["beats_s"][:4], "first bars:", out["bars_s"][:3], "n_beats:", len(grid))
