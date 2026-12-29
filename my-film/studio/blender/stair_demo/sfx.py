"""Synthesised SFX for the stair demo (pure maths, deterministic). Usage: python sfx.py out.wav"""
import sys, math, wave, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events as E
SR = 44100
rng = np.random.default_rng(5)
N = int(E.N_FRAMES / E.FPS * SR)
L = np.zeros(N); R = np.zeros(N)

def mix(*a):
    n = max(len(x) for x in a); o = np.zeros(n)
    for x in a: o[:len(x)] += x
    return o

def add(t0, sig, vol=1.0, pan=0.0):
    i = int(t0 * SR); j = min(N, i + len(sig))
    if i >= N or i < 0: return
    s = sig[: j - i] * vol
    L[i:j] += s * (1 - max(0, pan)); R[i:j] += s * (1 + min(0, pan))

def t_(d): return np.arange(int(d * SR)) / SR
def lp(x, k):
    c = np.cumsum(np.insert(x, 0, 0)); return (c[k:] - c[:-k]) / k if k > 1 else x
def env(d, a, dec): t = t_(d); return np.minimum(t / a, 1) * np.exp(-t / dec)

def thud(d=0.18, f=70): t = t_(d); return np.sin(2*np.pi*(f+60*np.exp(-t*30))*t) * env(d, .002, .06)
def noise_hit(d, k, dec): return lp(rng.standard_normal(int(d*SR)+k), k)[: int(d*SR)] * env(d, .001, dec) * 4
def boom(d=1.6, f=45): t = t_(d); return (np.sin(2*np.pi*(f+80*np.exp(-t*6))*t) + 0.5*lp(rng.standard_normal(len(t)+40), 40)[:len(t)]*3) * env(d, .003, .45)
def crack(d=0.9): n = rng.standard_normal(int(d*SR)); return n * env(d, .0005, .06) + 0.5 * n * env(d, .003, .4) * 0.3
def whoosh(d, f0, f1):
    n = rng.standard_normal(int(d*SR)); t = t_(d); fc = f0 + (f1 - f0) * (t / d)
    out = np.zeros_like(n); y = 0.0
    for i in range(len(n)):
        a = min(0.95, 2*math.pi*fc[i]/SR); y += a*(n[i]-y); out[i] = y
    return out * np.sin(np.pi * t / d) ** 2 * 3

# stepping: hero and rival footfalls from the same paths
def steps(path, vol, t_from, t_to, pan):
    last = None
    for f in range(t_from, t_to):
        x = path(f)
        k = math.floor(x * 2)
        if last is not None and k != last and 0 < (path(f) - path(f - 1)) * 30 < 30:
            add(f / E.FPS, mix(thud(0.12, 95), noise_hit(0.06, 6, 0.02) * 0.5), vol, pan)
        last = k
steps(E.hero_x, 0.40, 2, E.N_FRAMES, -0.2)
steps(E.rival_x, 0.34, 2, E.CRUSH_DOWN[0][0], 0.2)

# boulder rumble
d = (E.BOULDER[1] - E.BOULDER[0]) / E.FPS
t = t_(d); rum = lp(rng.standard_normal(len(t) + 200), 200)[:len(t)] * 14 * (0.7 + 0.3*np.sin(2*np.pi*3*t))
add(E.BOULDER[0] / E.FPS, rum * np.sin(np.pi * t / d) ** 0.7, 0.8)
for f in range(E.BOULDER[0], E.BOULDER[1], 4):
    add(f / E.FPS, thud(0.2, 50), 0.35)
# jumps
for jf in (E.RIVAL_JUMP[0], E.HERO_JUMP[0]): add(jf / E.FPS, whoosh(0.3, 400, 1800), 0.4)
# crusher: servo whine rise + slams
for (s, l), (u, tt) in zip(E.CRUSH_DOWN, E.CRUSH_UP):
    add((s - 6) / E.FPS, whoosh((l - s + 6) / E.FPS, 300, 2400), 0.55)
    add(l / E.FPS, mix(boom(1.6) * 1.1, crack(0.5) * 0.6), 0.95)
    add(u / E.FPS, lp(rng.standard_normal(int(0.5*SR)+30), 30)[:int(0.5*SR)] * env(0.5, .05, .25) * 3, 0.4)
# rival squish
add(E.CRUSH_DOWN[0][1] / E.FPS, noise_hit(0.35, 10, 0.1) * 2, 0.7)
# clock portal: pad + ticks
t = t_(E.N_FRAMES / E.FPS)
pad = (np.sin(2*np.pi*110*t) + 0.6*np.sin(2*np.pi*165.5*t) + 0.4*np.sin(2*np.pi*220.7*t)) * 0.05 * np.minimum(t/1.2, 1)
add(0, pad, 1.0)
for i in range(int(E.N_FRAMES/E.FPS*2)):
    add(i * 0.5, noise_hit(0.03, 3, 0.008) * 0.6, 0.12, 0.4)
# lightning: crack + thunder + zap
add((E.LIGHTNING - 1) / E.FPS, crack(1.0), 1.0)
add(E.LIGHTNING / E.FPS, boom(2.4, 38), 1.0)
tz = t_(1.0); add(E.LIGHTNING / E.FPS, np.sin(2*np.pi*(1500+800*np.sin(2*np.pi*40*tz))*tz) * env(1.0, .001, .25) * 0.3, 0.5)
# victory: bell chord
for k, f in enumerate((523.25, 659.25, 783.99, 1046.5)):
    tt = t_(2.5); add((E.VICTORY + k * 2) / E.FPS, (np.sin(2*np.pi*f*tt) + 0.3*np.sin(2*np.pi*f*2.01*tt)) * env(2.5, .005, 0.9), 0.22, (k - 1.5) * 0.3)
add((E.VICTORY - 20) / E.FPS, whoosh(0.7, 200, 3500), 0.35)
# gentle master: soft clip + normalise to -1 dBFS
m = np.maximum(np.abs(L).max(), np.abs(R).max()); L /= m; R /= m
L = np.tanh(L * 1.4) / np.tanh(1.4); R = np.tanh(R * 1.4) / np.tanh(1.4)
L *= 0.89; R *= 0.89
pcm = (np.stack([L, R], 1) * 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("wrote", sys.argv[1], round(N / SR, 2), "s")
