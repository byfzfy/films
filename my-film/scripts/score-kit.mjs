// Shared score instruments: soft piano, warm pads, low cello, long reverb. Pure synthesis, stereo.
//   const K = scoreKit(seconds); K.P(t, midi, vel); K.prog(t0, t1, chords, level); K.save("life", "film-score")  -> <name>-L.wav / -R.wav
import { SR, TAU, createNoise, createWriter, lowpass, biquad, make, midi, reverb } from "./audio-lib.mjs";
export const scoreKit = (LEN, seed = 99) => {
const N = Math.round((LEN + 6) * SR), HN = createNoise(seed), J = createNoise(41 + seed);
const bus = [new Float32Array(N), new Float32Array(N)];
// warm piano: three slightly detuned strings, inharmonic partials, brightness follows velocity, felt hammer thump
const piano = (f, dur = 3.5, vel = 0.6) => {
  const bright = 0.5 + vel;
  const ham = lowpass(make(0.05, () => HN()), 900);
  return make(dur, (t) => {
    let s = 0;
    for (const det of [-0.0009, 0, 0.0011]) {
      for (let n = 1; n <= 7; n++) {
        const fn = f * (1 + det) * n * Math.sqrt(1 + 0.00035 * n * n);
        const amp = (1 / n ** (2.1 - bright * 0.7)) * (n === 1 ? 1 : 0.9);
        const dec = (0.55 + n * 0.45) * (f > 500 ? 1.5 : 1);
        s += amp * Math.sin(TAU * fn * t + n * det * 900) * (0.65 * Math.exp(-t * dec * 2.2) + 0.35 * Math.exp(-t * dec * 0.45));
      }
    }
    const h = t < 0.05 ? ham[Math.round(t * SR)] * 0.6 * (1 - t / 0.05) : 0;
    return vel * (s / 3 + h) * Math.min(1, t / 0.005) * (t > dur - 0.4 ? (dur - t) / 0.4 : 1);
  });
};
// warm pad: detuned band-limited saws through a low-pass, slow breathing swell
const padVoice = (f, dur, atk = 1.8) => {
  const raw = make(dur, (t) => {
    const a = Math.min(1, t / atk) ** 1.6 * Math.min(1, (dur - t) / 1.8) * (0.85 + 0.15 * Math.sin(TAU * 0.13 * t));
    let s = 0;
    for (const d of [-0.006, -0.002, 0.0025, 0.0062]) for (let n = 1; n <= 6; n++) s += Math.sin(TAU * f * (1 + d) * n * t + d * 400 * n) / n;
    return a * s * 0.07;
  });
  return lowpass(lowpass(raw, 1100), 1400);
};
// strings-like low swell for the bass note
const cello = (f, dur) => lowpass(make(dur, (t) => {
  const a = Math.min(1, t / 0.9) * Math.min(1, (dur - t) / 1.2);
  const vib = 1 + 0.003 * Math.sin(TAU * 5.2 * t) * Math.min(1, t / 1.5);
  let s = 0;
  for (let n = 1; n <= 8; n++) s += Math.sin(TAU * f * vib * n * t) / n ** 1.2;
  return a * s * 0.16;
}), 900);


const put = (a, t, l, r) => { const o = Math.round(t * SR); for (let i = 0; i < a.length; i++) { const j = o + i; if (j >= 0 && j < N) { bus[0][j] += a[i] * l; bus[1][j] += a[i] * r; } } };
const tones = new Map();
const P = (t, m, v = 0.32) => { const k = m + "|" + Math.round(v * 12); if (!tones.has(k)) tones.set(k, lowpass(piano(midi(m), 4.6, v), 2300)); const p = (m - 62) / 70; put(tones.get(k), t + J() * 0.018, 0.85 - p, 0.85 + p); };
// two different pads left and right make the section wide; a low cello note holds the floor
const pad = (t, d, ch, lev = 1, atk = 1.8) => { ch.forEach((m, i) => { put(padVoice(midi(m) * 1.0008, d + 2.4, atk), t - 0.5, lev, lev * 0.25); put(padVoice(midi(m) * 0.9991, d + 2.4, atk * 1.1), t - 0.45, lev * 0.25, lev); if (!i) put(cello(midi(m - (m > 50 ? 12 : 0)), d + 1.2), t - 0.2, lev * 0.75, lev * 0.75); }); };
const prog = (t0, t1, chs, lev, atk) => { const d = (t1 - t0) / chs.length; chs.forEach((c, i) => pad(t0 + i * d, d, c, lev, atk)); };
const low = (t, v = 0.5) => { let p = 0; put(lowpass(make(1.6, (x) => { p += (TAU * (44 + 30 * Math.exp(-x / 0.04))) / SR; return Math.sin(p) * Math.exp(-x / 0.45) * Math.min(1, x / 0.012); }), 160), t, v, v); };

const roll = (t, ch, v = 0.26) => ch.forEach((m, i) => P(t + i * 0.05 * (1 + 0.3 * J()), m, v * (i ? 0.8 : 1)));
const tune = (notes, t, n = notes.length, gap = 0.62, v = 0.34) => { let u = t; for (let i = 0; i < n; i++) { P(u, notes[i], v * (0.85 + 0.25 * Math.sin((Math.PI * (i + 1)) / (n + 1)))); u += gap * (1 + 0.05 * J()) * (i === n - 2 ? 1.12 : 1); } };
const save = (dir, name) => {
  const { write } = createWriter(dir);
  const outs = bus.map((b, s) => { const r = reverb(b, 0.42, 4, s ? 0.862 : 0.868, s ? 2500 : 2650); return biquad(r.slice(0, Math.round(LEN * SR)), "lp", 5200, 0.6); });
  let mx = 0; outs.forEach((o) => o.forEach((v) => { mx = Math.max(mx, Math.abs(v)); }));
  outs.forEach((o, s) => write(`${name}-${s ? "R" : "L"}.wav`, Float32Array.from(o, (v) => v / mx), { peak: 0.9, shape: 0.6 }));
};
return { P, pad, prog, low, roll, tune, save };
};
