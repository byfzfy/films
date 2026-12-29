// Sound world of the life film, all synthesised from maths (no samples, no downloads):
//   ambience beds per set (seamless loops), original quiet music beds per mood, and extra foley.
// Run: node scripts/make-life-audio.mjs   -> public/life/*.wav
import { SR, TAU, createNoise, make, mix, gain, fade, loopify, lowpass, highpass, svf, reverb, midi, env, createWriter } from "./audio-lib.mjs";

const { write: writeRaw } = createWriter("life");
const write = (n, d, o) => writeRaw(n + ".wav", d, o);
const N = createNoise(424242);
const r = () => (N() + 1) / 2;

// ---------------------------------------------------------------- building blocks
const white = (dur) => make(dur, () => N());
const brown = (dur, k = 0.02) => {
  let y = 0;
  return make(dur, () => {
    y = (y + k * N()) * 0.998;
    return y * 8;
  });
};
// slow random LFO 0..1 with smooth interpolation, `rate` changes per second
const lfo = (dur, rate, seed = 1) => {
  const n = Math.ceil(dur * rate) + 3;
  const pts = Array.from({ length: n }, (_, i) => (Math.sin(i * 12.9898 * seed + seed * 78.233) * 43758.5453) % 1).map((v) => Math.abs(v));
  return (t) => {
    const x = t * rate;
    const i = Math.floor(x);
    const u = x - i;
    const s = u * u * (3 - 2 * u);
    return pts[i] * (1 - s) + pts[i + 1] * s;
  };
};
const scatter = (dur, perSec, fn, seed = 1) => {
  const out = new Float32Array(Math.round(dur * SR));
  const g = createNoise(seed);
  let t = 0.3 * ((g() + 1) / 2);
  while (t < dur - 0.5) {
    const ev = fn((g() + 1) / 2);
    const s0 = Math.round(t * SR);
    for (let i = 0; i < ev.length && s0 + i < out.length; i++) out[s0 + i] += ev[i];
    t += (-Math.log(1 - 0.98 * ((g() + 1) / 2)) / perSec);
  }
  return out;
};
const tone = (dur, f, decay, amp = 1) => make(dur, (t) => amp * Math.sin(TAU * f * t) * env(t, 0.003, decay));
const chirp = (u) => {
  const f0 = 2600 + u * 2200, len = 0.05 + u * 0.08;
  return make(len + 0.02, (t) => 0.5 * Math.sin(TAU * (f0 * t + 900 * Math.sin(TAU * 18 * t) * t)) * Math.sin(Math.PI * Math.min(1, t / len)));
};
const birds = (dur, rate) => scatter(dur, rate, (u) => {
  const n = 2 + Math.floor(u * 4);
  const one = chirp(u);
  const out = new Float32Array(Math.round((n * 0.11 + 0.2) * SR));
  for (let k = 0; k < n; k++) for (let i = 0; i < one.length; i++) out[Math.round(k * 0.11 * SR) + i] += one[i] * (1 - k * 0.12);
  return out;
}, 7);
const crickets = (dur) => make(dur, (t) => {
  const pulse = Math.max(0, Math.sin(TAU * 32 * t)) ** 6 * (Math.sin(TAU * 0.55 * t) > -0.2 ? 1 : 0);
  return 0.25 * pulse * Math.sin(TAU * 4700 * t);
});
const car = (u) => {
  const len = 3 + u * 3;
  const w = white(len);
  const lp = lowpass(w, 500 + u * 500);
  return make(len, (t) => lp[Math.min(lp.length - 1, Math.round(t * SR))] * Math.sin(Math.PI * t / len) ** 2 * 1.4);
};
const tick = (amp = 1) => make(0.05, (t) => amp * (Math.sin(TAU * 3200 * t) * 0.6 + N() * 0.4) * Math.exp(-t * 160));

// crowd murmur: many band-limited voices whose loudness wanders
const crowd = (dur, size = 1) => {
  const layers = [260, 420, 640, 900, 1300, 1900].map((fc, i) => {
    const bp = svf(white(dur), fc, 2.5, "bp");
    const l = lfo(dur, 1.6 + i * 0.4, i + 3);
    return make(dur, (t) => bp[Math.round(t * SR) % bp.length] * (0.35 + 0.9 * l(t)));
  });
  const swell = lfo(dur, 0.12, 9);
  const m = mix(...layers);
  return make(dur, (t) => m[Math.min(m.length - 1, Math.round(t * SR))] * size * (0.7 + 0.5 * swell(t)));
};

const bed = (name, dur, parts, opts = {}) => write(name, loopify(mix(...parts), 2.5), { peak: opts.peak ?? 0.7, edge: 0.01 });

// ---------------------------------------------------------------- ambience beds (40 s loops)
const D = 42;
const roomTone = () => gain(lowpass(brown(D), 220), 0.5);
bed("amb-room-night", D, [roomTone(), gain(crickets(D), 0.12), make(D, (t) => { const p = t % 1; return p < 0.04 ? 0.05 * (Math.sin(TAU * 3200 * t) * 0.6) * Math.exp(-p * 160) : 0; }), gain(scatter(D, 0.05, car, 11), 0.25)]);
bed("amb-room-day", D, [roomTone(), gain(birds(D, 0.25), 0.18), gain(scatter(D, 0.07, car, 12), 0.2)]);
bed("amb-hospital", D, [gain(roomTone(), 0.8), gain(svf(white(D), 2500, 0.8, "bp"), 0.05), make(D, (t) => { const p = t % 1.1; return p < 0.09 ? 0.12 * Math.sin(TAU * 960 * t) * Math.min(1, p / 0.005) * Math.min(1, (0.09 - p) / 0.01) : 0; })]);
bed("amb-street-night", D, [gain(lowpass(brown(D), 160), 0.8), gain(scatter(D, 0.22, car, 21), 0.7), gain(crickets(D), 0.18)]);
bed("amb-street-day", D, [gain(lowpass(brown(D), 180), 0.7), gain(scatter(D, 0.3, car, 22), 0.6), gain(birds(D, 0.5), 0.3)]);
bed("amb-outdoor", D, [make(D, ((w, l) => (t) => w[Math.round(t * SR) % w.length] * (0.3 + 0.7 * l(t)))(lowpass(white(D), 420), lfo(D, 0.18, 5))), gain(birds(D, 0.35), 0.22)]);
bed("amb-outdoor-night", D, [make(D, ((w, l) => (t) => w[Math.round(t * SR) % w.length] * (0.3 + 0.7 * l(t)))(lowpass(white(D), 380), lfo(D, 0.15, 6))), gain(crickets(D), 0.35)]);
bed("amb-stadium", D, [crowd(D, 1), gain(lowpass(brown(D), 120), 0.6)], { peak: 0.8 });
bed("amb-stadium-low", D, [lowpass(crowd(D, 1), 900)], { peak: 0.6 });
bed("amb-gym", D, [roomTone(), gain(scatter(D, 0.18, (u) => make(0.6, (t) => 0.4 * (Math.sin(TAU * (180 + u * 90) * t) + 0.5 * Math.sin(TAU * (530 + u * 200) * t)) * Math.exp(-t * 9)), 31), 0.35)]);
bed("amb-void", D, [make(D, (t) => 0.4 * Math.sin(TAU * 55 * t) + 0.18 * Math.sin(TAU * 82.6 * t + Math.sin(TAU * 0.07 * t) * 2) + 0.08 * Math.sin(TAU * 220.4 * t) * (0.5 + 0.5 * Math.sin(TAU * 0.11 * t)))]);
bed("amb-party", D, [lowpass(make(D, (t) => { const b = (t * 116 / 60) % 1; return 0.9 * Math.sin(TAU * 50 * t) * Math.exp(-b * 9) + 0.2 * N() * Math.exp(-((b + 0.5) % 1) * 30); }), 300), gain(lowpass(crowd(D, 1), 1400), 0.5)]);
bed("amb-bus", D, [lowpass(make(D, (t) => 0.6 * ((t * 38) % 1 - 0.5) + 0.3 * N()), 180), gain(scatter(D, 1.4, (u) => make(0.08, (t) => 0.2 * N() * Math.exp(-t * 60)), 41), 0.4)]);
bed("amb-kitchen", D, [roomTone(), make(D, (t) => 0.05 * Math.sin(TAU * 60 * t) + 0.025 * Math.sin(TAU * 120 * t)), gain(birds(D, 0.12), 0.1)]);
bed("amb-class", D, [roomTone(), gain(lowpass(crowd(D, 0.5), 1100), 0.35)]);

// ---------------------------------------------------------------- foley
for (let k = 0; k < 4; k++) {
  const g = createNoise(500 + k);
  const hp = lowpass(make(0.25, () => g()), 1800 + k * 300);
  write(`step${k}`, make(0.25, (t) => (0.9 * Math.sin(TAU * (85 + k * 9) * t) * Math.exp(-t * 38) + 0.5 * hp[Math.round(t * SR)] * Math.exp(-t * 55)) * Math.min(1, t / 0.002)), { peak: 0.8 });
  const hr = highpass(make(0.18, () => g()), 900);
  write(`run${k}`, make(0.18, (t) => (0.7 * Math.sin(TAU * (110 + k * 11) * t) * Math.exp(-t * 50) + 0.7 * hr[Math.round(t * SR)] * Math.exp(-t * 70)) * Math.min(1, t / 0.001)), { peak: 0.8 });
}
{
  const w = white(0.7);
  const lo = svf(w, 700, 0.9, "bp"), hi = svf(w, 2600, 0.9, "bp");
  write("swish", make(0.7, (t) => { const u = t / 0.7; const a = Math.sin(Math.PI * u) ** 2; const i = Math.round(t * SR); return a * (lo[i] * (1 - u) + hi[i] * u); }), { peak: 0.7 });
  const air = svf(white(2.4), 3000, 0.7, "bp");
  write("riser", make(2.4, (t) => { const u = t / 2.4; const i = Math.min(air.length - 1, Math.round(t * SR)); return u ** 2 * (0.5 * Math.sin(TAU * (110 + 330 * u * u) * t) + 0.5 * air[i]) * (u > 0.97 ? (1 - u) / 0.03 : 1); }), { peak: 0.7 });
  write("boom", make(2.2, (t) => (Math.sin(TAU * (48 - 14 * t) * t) * Math.exp(-t * 1.6) + 0.4 * N() * Math.exp(-t * 18)) * Math.min(1, t / 0.004)), { peak: 0.9 });
}

// ---------------------------------------------------------------- original music beds (quiet, under the voice)
// warm piano: three slightly detuned strings, inharmonic partials, brightness follows velocity, felt hammer thump
const HN = createNoise(99);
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

const song = (name, { bpm, chords, barsPer = 2, arp = [0, 1, 2, 1], arpVel = 0.35, bass = true, padLevel = 1, pulse = 0, bright = 0 }) => {
  const J = createNoise(name.length * 31 + bpm);
  const jit = () => (J() * 0.5);
  const beat = 60 / bpm;
  const chordLen = beat * 4 * barsPer;
  const total = chordLen * chords.length;
  const out = new Float32Array(Math.round((total + 5) * SR));
  const add = (src, at, g = 1) => { const s0 = Math.max(0, Math.round(at * SR)); for (let i = 0; i < src.length && s0 + i < out.length; i++) out[s0 + i] += src[i] * g; };
  chords.forEach((ch, ci) => {
    const t0 = ci * chordLen;
    const phrase = 0.8 + 0.25 * Math.sin((ci / chords.length) * TAU - 1.2); // dynamics over the loop
    for (const m of ch) add(padVoice(midi(m), chordLen + 2.2), t0 - 0.4, padLevel);
    if (bass) { add(cello(midi(ch[0] - 12), chordLen + 1.0), t0); add(piano(midi(ch[0] - 12), chordLen, 0.42 * phrase), t0 + jit() * 0.02); }
    const steps = barsPer * 4 * (arp.length > 4 ? 2 : 1);
    const stepLen = chordLen / steps;
    for (let k = 0; k < steps; k++) {
      const idx = arp[k % arp.length];
      if (idx < 0) continue;
      if (k % 4 !== 0 && J() > 0.82) continue; // breathe: an occasional note left out
      const m = ch[idx % ch.length] + 12 * (Math.floor(idx / ch.length) + 1) + bright;
      const vel = arpVel * phrase * (k % 4 === 0 ? 1 : 0.7) * (0.85 + 0.3 * (J() + 1) / 2);
      add(piano(midi(m), 3.2, vel), t0 + k * stepLen + jit() * 0.024 + (k % 2 ? 0.012 : 0)); // human timing, a hint of swing
    }
    if (pulse) for (let k = 0; k < barsPer * 4; k++) add(lowpass(make(0.4, (t) => pulse * Math.sin(TAU * (58 - 26 * t) * t) * Math.exp(-t * 10)), 200), t0 + k * beat);
  });
  const wet = reverb(out, 0.38, 3.6, 0.86, 2800);
  write(name, loopify(wet.slice(0, Math.round((total + 3) * SR)), 3), { peak: 0.75, edge: 0.01 });
  console.log(name, total.toFixed(1) + "s");
};
// A minor family. Chords as MIDI triads (C4 = 60).
const Am = [57, 60, 64], F = [53, 57, 60], C = [48, 55, 64], G = [55, 59, 62], Dm = [50, 57, 62], Em = [52, 55, 59], E = [52, 56, 59], Bb = [46, 53, 58];
song("mus-wonder", { bpm: 72, chords: [C, G, Am, F, C, G, F, F], arp: [0, 1, 2, 3, 2, 1, 0, -1], arpVel: 0.3 });
song("mus-struggle", { bpm: 68, chords: [Am, F, C, G, Am, F, Dm, E], arp: [0, -1, 2, -1, 1, -1, 2, -1], arpVel: 0.3 });
song("mus-sad", { bpm: 60, chords: [Dm, Bb, F, C, Dm, Bb, Am, Am], barsPer: 2, arp: [2, -1, -1, -1, 1, -1, -1, -1], arpVel: 0.26, padLevel: 1.25 });
song("mus-tension", { bpm: 84, chords: [Am, Am, F, F, Dm, Dm, E, E], barsPer: 1, arp: [0, 0, 3, 0, 0, 3, 0, 2], arpVel: 0.22, pulse: 0.55, padLevel: 0.8 });
song("mus-triumph", { bpm: 80, chords: [F, C, G, Am, F, C, G, G], arp: [0, 1, 2, 3, 4, 3, 2, 1], arpVel: 0.34, bright: 0 });
