"""Build the sound of a film from a cue sheet: four stems (dialogue, music, ambience, effects), ducking, light voice treatment, limiter.
  D:/studio/venvs/audio/Scripts/python -I studio/editor/mix.py <film>
Reads src/films/<film>/{film.json, sound.json, script.json}, public/voice/<prefix>-<id>.wav and the licensed library D:/studio/assets/sfx.
Writes D:/studio/<film>/stems/*.wav, public/audio/<film>-mix.wav and src/films/<film>/mix_report.json.
sound.json:
  music  null for a story (voice and effects only). For a trait battle {file, parts: [{at: [shot, sec], src: seconds in the track | null = carry on, db, lp: low-pass Hz or 0, x: half crossfade in s (default .012 = hard cut on the beat)}], to: [shot, sec] = where it ends, in / out: seconds of fade, duck: dB lower under the voice (5.5)}
         A story in which the director wants songs only in some moments: a list of these, one per moment. Between them there is no music
  amb    [{file, from: [shot, sec], to: [shot, sec], db, skip, in / out: seconds of fade (.15 / .3)}]
  behind {line id: hz}   a voice behind something (a door, a blanket): everything above this pitch is taken away
  sfx    [{s: shot, t: sec, file, db, pan -1..1, skip, len, on: 1 = put the attack of the sound exactly on t, rev: 0..1 room, rate, lp / hp: take away everything above / below this pitch in Hz}]  (amb knows lp and hp too)
src/films/<film>/music.json (Stickman only): the song the director uploaded. Then `music` in sound.json is not read; the song lies where beatmap.json says, lower under every sentence and back up in between.
db is relative to one common loudness: every file is first brought to the same level (loudest 0.3 s = -20 dBFS RMS), so quiet and loud recordings need no guessing."""
import json, os, sys, functools
import numpy as np, soundfile as sf, librosa, pyloudnorm as pyln
from scipy.signal import butter, sosfiltfilt, fftconvolve
from scipy.ndimage import uniform_filter1d, maximum_filter1d
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../..")); SR = 48000; LIB = "D:/studio/assets/sfx/"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../tools")); from doing import doing; from mixsig import made_from, track
film = sys.argv[1]; doing("Mixing the sound", film); FD = f"{ROOT}/src/films/{film}"; F = json.load(open(f"{FD}/film.json")); Q = json.load(open(f"{FD}/sound.json", encoding="utf8")); PRE = json.load(open(f"{FD}/script.json", encoding="utf8"))["prefix"]; N = int((F["total"] / 30 + .02) * SR); SHOT = {s["k"]: s for s in F["shots"]}; db = lambda x: 10 ** (x / 20)
def when(a): return a if isinstance(a, (int, float)) else SHOT[a[0]]["f"] / 30 + a[1]
@functools.lru_cache(None)
def load(p):
    y, sr = librosa.load(p if os.path.exists(p) else LIB + p, sr=SR, mono=False); return np.vstack([y, y]) if y.ndim == 1 else y[:2]
def filt(y, kind, hz, order=2): return sosfiltfilt(butter(order, hz, kind, fs=SR, output="sos"), y, axis=-1)
def envf(y, ms): return np.sqrt(np.maximum(uniform_filter1d(np.mean(y.astype(np.float64) ** 2, 0), max(1, int(SR * ms / 1000)), mode="constant"), 0) + 1e-12)
def norm(y): return y * db(-20) / max(envf(y, 300).max(), 1e-5)
def smooth(t, pts):
    """piecewise curve through (time, value) with 0.12 s ramps"""
    o = np.full(len(t), float(pts[0][1]))
    for a, v in pts[1:]: u = np.clip((t - a + .06) / .12, 0, 1); o += (v - o) * (u * u * (3 - 2 * u)) * (t >= a - .06)
    return o
def add(bus, y, at, gain=1.):
    i = int(round(at * SR)); a, b = max(i, 0), min(i + y.shape[1], N)
    if b > a: bus[:, a:b] += y[:, a - i:b - i] * gain
def fade(y, i=.004, o=.03): a, b = min(int(i * SR), y.shape[1] // 2), min(int(o * SR), y.shape[1] // 2); y = y.copy(); y[:, :a] *= np.linspace(0, 1, a); y[:, -b:] *= np.linspace(1, 0, b) ** 1.5 if b else 1; return y
rng = np.random.default_rng(7); T = np.arange(int(1.3 * SR)) / SR; IR = rng.standard_normal((2, len(T))) * np.exp(-T * 5.2); IR = filt(IR, "lowpass", 4200); IR = filt(IR, "highpass", 180); IR /= np.sqrt((IR ** 2).sum(1, keepdims=True))
dlg, mus, amb, sfx = (np.zeros((2, N)) for _ in range(4)); report = dict(film=film, voices=[], sfx=[], note="Levels and timings are measured by this script. It does not listen.")
# ---- dialogue: high-pass, gentle compression, de-esser. No heavy processing: raw takes beat mastered ones in the earlier blind test
for l in F["lines"]:
    y = load(f"{ROOT}/public/voice/{PRE}-{l['id']}.wav"); y = filt(y, "highpass", 75); e = 20 * np.log10(envf(y, 12)); g = -np.maximum(0, e + 15) * (1 - 1 / 1.6); g = uniform_filter1d(g, 960); y = y * db(g)
    s = filt(y, "bandpass", [5200, 9800]); r = envf(s, 6) / (envf(y, 30) + 1e-6); y = y - s * np.clip((r - .42) * 1.4, 0, .4); lp = Q.get("behind", {}).get(l["id"]); y = filt(y, "lowpass", lp) if lp else y; add(dlg, y, l["f"] / 30)
L = pyln.Meter(SR).integrated_loudness(dlg.T); dlg *= db(-16.5 - L) if F["lines"] else 1.; talk = envf(dlg, 60); duck = np.clip((20 * np.log10(talk + 1e-9) + 46) / 16, 0, 1); k = int(.09 * SR); duck = np.clip(fftconvolve(duck, np.hanning(2 * k) / np.hanning(2 * k).sum(), "same"), 0, 1)
# ---- music: supplied track, placed so its drops land on story beats
TR = track(FD); MS = [] if TR else [m for m in (Q["music"] if isinstance(Q.get("music"), list) else [Q.get("music")]) if m]  # stories have none (director, 2026-12-23) unless the director asks for a song in some moments: then one cue per moment
def cue(M):
    mus = np.zeros((2, N))
    y = load(M["file"]); y = y / max(envf(y, 3000).max(), 1e-5) * db(-17); t = np.arange(N) / SR; P = [dict(p, a=when(p["at"])) for p in M["parts"]]; src = 0
    for i, p in enumerate(P):
        b = P[i + 1]["a"] if i + 1 < len(P) else N / SR; src = p["src"] if p.get("src") is not None else src; x = p.get("x", .012); xo = P[i + 1].get("x", .012) if i + 1 < len(P) else x; i0 = int((src - x) * SR); n = int((b - p["a"] + x + xo) * SR); seg = y[:, max(0, i0):max(0, i0) + n]
        if i0 < 0: seg = np.hstack([np.zeros((2, -i0)), seg])[:, :n]
        add(mus, fade(seg, 2 * x, 2 * xo), p["a"] - x); src += b - p["a"]
        if i + 1 < len(P) and P[i + 1].get("tail"): q = seg[:, -int(.35 * SR):]; q = fade(q, .05, .01); add(mus, np.vstack([fftconvolve(c, i_) for c, i_ in zip(q, IR)]), b - .35, P[i + 1]["tail"] * db(p["db"] - P[i + 1]["db"]))  # the room rings on after a cut
    lows = {hz: filt(mus, "lowpass", hz) for hz in {p.get("lp", 0) for p in P} if hz}; out = np.zeros_like(mus)
    for hz in {p.get("lp", 0) for p in P}: out += (lows[hz] if hz else mus) * smooth(t, [(p["a"], 1. if p.get("lp", 0) == hz else 0.) for p in P])
    mus = out * db(smooth(t, [(p["a"], p["db"]) for p in P])) * db(-M.get("duck", 5.5) * duck); mus -= filt(mus, "bandpass", [900, 4500], 1) * M.get("pocket", .5) * duck; end = int(M.get("out", .5) * SR); z = min(N, int(when(M["to"]) * SR)) if M.get("to") else N; mus[:, z:] = 0; mus[:, max(0, z - end):z] *= np.linspace(1, 0, z - max(0, z - end)) ** 1.2
    if M.get("in"): a = max(0, int((P[0]["a"] - P[0].get("x", .012)) * SR)); n = int(M["in"] * SR); mus[:, a:a + n] *= np.linspace(0, 1, n)[:mus[:, a:a + n].shape[1]] ** 1.2
    return mus
for M in MS: mus += cue(M)
# ---- ambience and effects
for q in Q["amb"]:
    a, b = when(q["from"]), when(q["to"]); y = load(q["file"]); y = filt(y, "lowpass", q["lp"]) if q.get("lp") else y; y = filt(y, "highpass", q["hp"]) if q.get("hp") else y; y = norm(y)[:, int(q.get("skip", 0) * SR):]; xi, xo = q.get("in", .15), q.get("out", .3); n = int((b - a + .15 + xo / 2) * SR); y = np.tile(y, (1, 1 + n // y.shape[1]))[:, :n]; add(amb, fade(y, xi, xo), a - .15, db(q["db"]))
for q in Q["sfx"]:
    y = load(q["file"])[:, int(q.get("skip", 0) * SR):]; y = y[:, :int(q["len"] * SR)] if q.get("len") else y; y = filt(y, "lowpass", q["lp"]) if q.get("lp") else y; y = filt(y, "highpass", q["hp"]) if q.get("hp") else y; y = norm(y)
    if q.get("rate", 1) != 1: n = int(y.shape[1] / q["rate"]); y = np.vstack([np.interp(np.arange(n) * q["rate"], np.arange(y.shape[1]), c) for c in y])
    at = when([q["s"], q["t"]])
    if q.get("on", 1): e = envf(y, 4); at -= int(np.argmax(e > e.max() * .30)) / SR
    y = fade(y, q.get("in", .004), q.get("out", .12)); p = q.get("pan", 0); y = y * np.array([[np.cos((p + 1) * np.pi / 4)], [np.sin((p + 1) * np.pi / 4)]]) * 1.414
    if q.get("rev"): w = np.vstack([fftconvolve(c, i) for c, i in zip(y, IR)]) * q["rev"]; w[:, :y.shape[1]] += y; y = w
    add(sfx, y, at, db(q["db"])); report["sfx"].append(dict(file=q["file"], shot=q["s"], at_s=round(when([q["s"], q["t"]]), 2), db=q["db"]))
def song(TR):
    """the song of the director under a Stickman film. Everything is decided in dB: how loud the song is, how loud the voice is, and how far apart they have to be"""
    import music_fit
    BM = music_fit.fresh(FD); p_ = f"{music_fit.HOME()}/{TR['id']}/song.flac"; y, sr_ = sf.read(p_, always_2d=True); y = y.T; assert sr_ == SR, "song.flac must be 48 kHz"; E = F["total"] / 30; P = [p for p in BM["parts"] if p["at"] < E]; bus = np.zeros((2, N)); hard = bool(BM["bars_s"]); S = TR["sync"]; V = float(TR["volume"])
    used = max(envf(y[:, int(p["play"] * SR):int((p["play"] + (P[i + 1]["at"] if i + 1 < len(P) else E) - p["at"]) * SR)], 3000).max() for i, p in enumerate(P)); vol = 40 * np.log10(max(V, .5) / 70) if V > 0 else -120.; base = dict(auto=0., beat=1., feel=-1., bed=-6.).get(S, 0.) + vol; y = y / max(used, 1e-5) * db(-17 + base)
    own = any(k in p for p in P for k in ("db", "lp", "hp", "x", "tail", "on", "hush"))      # an arranged song: every part may have its own sound
    def one(i, p, a, b):
        """one passage: quieter, muffled, a soft change, or the passage before rings on. Where the song just goes on, both sounds are the same music, so they are mixed evenly and not as two strangers"""
        nx = P[i + 1] if i + 1 < len(P) else {}; edge = lambda q: min(1.2, q.get("x") or .28) / 2 if q.get("on") else min(.6, q["x"]) / 2 if q.get("x") else None
        def side(q): e = edge(q); return (.05, -.002) if q.get("on") and not q.get("x") else (e, e) if e else ((.012, -.002) if hard else (.25, .25))
        x0 = side(p)[0] if i else 0.; x1 = side(nx)[1] if nx else 0.; ring = float(nx.get("tail") or 0); at_ = lambda t: int(round(t * SR)); i0 = at_(p["play"]) - at_(x0); n = at_(b) - at_(a) + at_(x0) + at_(x1); s = y[:, max(0, i0):max(0, i0) + n + at_(ring)]; s = np.pad(s, ((0, 0), (max(0, -i0), 0))); s = np.pad(s, ((0, 0), (0, max(0, n + at_(ring) - s.shape[1]))))[:, :n + at_(ring)].copy()
        if p.get("lp"): s = filt(s, "lowpass", float(p["lp"]), 2)
        if p.get("hp"): s = filt(s, "highpass", float(p["hp"]), 2)
        s *= db(float(p.get("db") or 0)); up = lambda w: np.linspace(0, 1, w)
        if i: w = max(2, at_(sum(side(p)))); s[:, :w] *= up(w) if p.get("on") else np.sin(up(w) * np.pi / 2)
        if nx:
            if ring: s[:, n:] = filt(s, "lowpass", 1800, 1)[:, n:] * (np.cos(up(at_(ring)) * np.pi / 2) ** 2 * .5); w = at_(.012); s[:, n - w:n] *= np.linspace(1, .5, w)
            else: w = max(2, at_(sum(side(nx)))); s[:, n - w:n] *= 1 - up(w) if nx.get("on") else np.cos(up(w) * np.pi / 2)
        i1 = at_(a) - at_(x0); q0 = max(0, -i1); q1 = min(s.shape[1], N - i1); q1 > q0 and np.add(bus[:, i1 + q0:i1 + q1], s[:, q0:q1], out=bus[:, i1 + q0:i1 + q1])
    for i, p in enumerate(P):       # on a bar the change is finished 2 ms before the beat, so the attack stays whole; without bars a slow crossfade
        a, b = p["at"], P[i + 1]["at"] if i + 1 < len(P) else N / SR; pre, post = (.012, -.002) if hard else (.25, .25); x0 = pre if i else 0.; x1 = post if i + 1 < len(P) else 0.; i0 = int(round(p["play"] * SR)) - int(round(x0 * SR)); n = int(round(b * SR)) - int(round(a * SR)) + int(round(x0 * SR)) + int(round(x1 * SR)); s = y[:, max(0, i0):i0 + n]; s = np.pad(s, ((0, 0), (max(0, -i0), 0)))[:, :n].copy(); w = int((pre + post) * SR)
        if own: one(i, p, a, b); continue
        if i: s[:, :w] *= np.sin(np.linspace(0, np.pi / 2, w))
        if i + 1 < len(P) and s.shape[1] > w: k = max(0, n - w); s[:, k:] *= np.cos(np.linspace(0, np.pi / 2, n - k))[:s.shape[1] - k]
        i1 = int(round(a * SR)) - int(round(x0 * SR)); q0 = max(0, -i1); q1 = min(s.shape[1], N - i1); q1 > q0 and np.add(bus[:, i1 + q0:i1 + q1], s[:, q0:q1], out=bus[:, i1 + q0:i1 + q1])
    for p in P if own else []:      # a breath before a drop: the song nearly stops, and the drop itself stays whole
        if p.get("hush"): a, b = p["at"] - float(p["hush"]), p["at"] - .012; t = np.arange(N) / SR; bus *= db(-32 * np.clip(np.minimum((t - a) / .06, (b - t) / .012), 0, 1))
    # where somebody speaks. Short pauses stay low, so the song does not pump; before a drop it comes back in time
    t = np.arange(N) / SR; I = []
    for l in sorted(F["lines"], key=lambda l: l["f"]):
        a, b = l["f"] / 30, (l["f"] + l["n"]) / 30
        if I and (a - I[-1][1] < .9 or own and a - I[-1][1] < 2.2 and not any(I[-1][1] - .1 < d["t"] < a for d in BM["drops"])): I[-1][1] = max(b, I[-1][1])      # an arranged song also stays down in the pause of a conversation
        else: I.append([a, b])
    low = np.zeros(N); sm = lambda u: (lambda c: c * c * (3 - 2 * c))(np.clip(u, 0, 1)); rel = dict(auto=.5, beat=.3, feel=.9, bed=1.).get(S, .5); big = [d["t"] for d in BM["drops"]] + [h["t"] for h in BM["hits"] if h["k"] > .85]
    for a, b in I:
        d = [x for x in big if b - .05 < x < b + .06 + rel]; e1 = min(d) if d else b + .06 + rel; e0 = max(b - .02, e1 - rel) if d else b + .06; low = np.maximum(low, sm((t - a + .18) / .16) * (1 - sm((t - e0) / max(.04, e1 - e0))))
    if F["lines"]:
        gap = dict(auto=13., beat=12., feel=14., bed=16.).get(S, 13.); want = -16.5 - gap + .35 * vol; lev = 20 * np.log10(envf(bus, 1500) + 1e-9); down = low * np.clip(lev - want, 3, 22); bus *= db(-down); bus -= filt(bus, "bandpass", [900, 4500], 1) * .5 * low
    else: down = np.zeros(N)
    # effects against the song: a real hit pushes it down a little for a moment; soft effects are lifted while nobody speaks, and the background sound steps back
    on_ = V > 0; k = np.clip((20 * np.log10(envf(sfx, 30) + 1e-9) + 36) / 12, 0, 1); h_ = np.hanning(int(.12 * SR)); dip = np.clip(fftconvolve(maximum_filter1d(k, int(.05 * SR)), h_ / h_.sum(), "same"), 0, 1) * (2.5 if on_ else 0); bus *= db(-dip); sfx[:] *= db((4. if S != "bed" else 1.5) * (1 - low)) if on_ else 1.; amb[:] *= db(-4. if S != "bed" else -1.5) if on_ else 1.
    # the end: nothing is faded when the film stops where the song begins again
    e = int(round(E * SR)); loop = min((abs(E - x) for x in BM["loop_ends"]), default=9) < .04; fo = .005 if loop else dict(auto=.6, beat=.4).get(S, 1.5); w = min(int(fo * SR), e); bus[:, e - w:e] *= np.cos(np.linspace(0, np.pi / 2, w)); bus[:, e:] = 0
    # measured on the finished stem: does it lie where the map says
    off = None; free = np.where((low < .01) & (envf(bus, 200) > db(-45)))[0]
    if len(free):
        p = [p for p in P if p["at"] <= free[0] / SR][-1]; a = max(int(free[0]), int(p["at"] * SR) + 2400); n = min(4 * SR, N - a, len(y[0])); g = int((p["play"] - p["at"]) * SR) + a; o_ = bus[:, a:a + n].mean(0); r_ = y[:, max(0, g - 2400):g + n + 2400].mean(0)
        if n > SR // 2 and len(r_) > n: c = fftconvolve(r_, o_[::-1], "valid"); off = round(1000 * (min(g, 2400) - int(np.argmax(np.abs(c)))) / SR, 2)
    rms = lambda w: float(10 * np.log10(np.mean(bus[:, w] ** 2) + 1e-12)) if w.any() else None; talk_, free_ = low > .98, (low < .02) & (t < E); vo = float(10 * np.log10(np.mean(dlg[:, talk_] ** 2) + 1e-12)) if talk_.any() else None
    rnd = lambda x: None if x is None else round(x, 1); report["music"] = dict(id=TR["id"], name=TR.get("name"), sync=S, **{"from": TR["from"]}, to=TR["to"], parts=P, volume=V, under_voice_db=rnd(vo - rms(talk_)) if vo is not None and V else None, action_db=rnd(rms(free_) - rms(talk_)) if vo is not None and V and free_.any() else None, lowered_most_db=rnd(float(down.max())), offset_ms=off, loops=loop, note="under_voice_db: how far the song lies under the voice while somebody speaks. action_db: how much louder it is in between.")
    return bus
if TR: mus = song(TR)
amb *= db(-3 * duck); sfx *= db(-Q.get("sfx_duck", 4.5) * duck)
S = dict(dialogue=dlg, music=mus, ambience=amb, sfx=sfx); mix = sum(S.values()); nf = 96 if TR else 480; mix[:, :nf] *= np.linspace(0, 1, nf); m = pyln.Meter(SR); g = db(-14.6 - m.integrated_loudness(mix.T)); mix *= g
# limiter with 3 ms look-ahead
pk = np.abs(mix).max(0); h = int(.003 * SR); from_ = maximum_filter1d(pk, 2 * h + 1); r = np.minimum(1, db(-1.6) / np.maximum(from_, 1e-6)); r = np.minimum(r, np.convolve(np.pad(r, h, mode="edge"), np.ones(2 * h + 1) / (2 * h + 1), "valid")); mix *= r
os.makedirs(f"D:/studio/{film}/stems", exist_ok=True); os.makedirs(f"{ROOT}/public/audio", exist_ok=True)
for k_, v in S.items(): sf.write(f"D:/studio/{film}/stems/{k_}.wav", (v * g).T.astype(np.float32), SR, subtype="PCM_24")
sf.write(f"{ROOT}/public/audio/{film}-mix.wav", mix.T.astype(np.float32), SR, subtype="PCM_24")
on = duck > .6 if F["lines"] else duck >= 0; lv = {k_: round(float(20 * np.log10(np.sqrt(np.mean(v[:, on] ** 2)) + 1e-9) + 20 * np.log10(g)), 1) for k_, v in S.items()}; report.update(made_from=made_from(FD), loudness_lufs=round(float(m.integrated_loudness(mix.T)), 1), peak_db=round(float(20 * np.log10(np.abs(mix).max())), 2), most_limiting_db=round(float(20 * np.log10(r.min())), 1), rms_while_talking_db=lv, voice_over_everything_db=round(lv["dialogue"] - 10 * np.log10(sum(10 ** (lv[k_] / 10) for k_ in lv if k_ != "dialogue")), 1)); json.dump(report, open(f"{FD}/mix_report.json", "w"), indent=1); print({k_: v for k_, v in report.items() if k_ not in ("sfx", "voices")})
