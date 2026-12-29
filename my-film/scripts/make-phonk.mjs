// Original phonk instrumental, synthesised with maths (no samples, no downloads, deterministic).
// 120 BPM, F minor, 15 bars = 30.0 s = 720 frames at 24 fps (12 frames per beat).
// Structure follows src/films/gojo-sukuna/SHOTLIST.md (beat in bar 5, drop bar 13, loopable seam).
// Usage: node scripts/make-phonk.mjs [outDir]   -> phonk_full.wav + stems (stereo, 48 kHz, 24-bit)
import fs from "node:fs";
import path from "node:path";

const SR = 48000;
const BPM = 120;
const BEAT = 60 / BPM; // 0.5 s
const BAR = BEAT * 4; // 2 s
const DUR = 30.0;
const N = Math.round(DUR * SR);
const TAU = Math.PI * 2;
const OUT = process.argv[2] || "D:/studio/audio/gojo-sukuna";

// ---------- deterministic noise ----------
let seed = 12345;
const rnd = () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296) * 2 - 1;

// ---------- stereo buses ----------
const bus = () => [new Float32Array(N), new Float32Array(N)];
const B = { drums: bus(), bass: bus(), bell: bus(), pad: bus(), fx: bus(), lead: bus() };
const add = (b, startS, mono, g = 1, pan = 0) => {
  const s0 = Math.round(startS * SR);
  const gl = g * Math.cos(((pan + 1) * Math.PI) / 4) * Math.SQRT2;
  const gr = g * Math.sin(((pan + 1) * Math.PI) / 4) * Math.SQRT2;
  for (let i = 0; i < mono.length; i++) {
    const j = s0 + i;
    if (j < 0 || j >= N) continue;
    b[0][j] += mono[i] * gl;
    b[1][j] += mono[i] * gr;
  }
};
const gen = (dur, fn) => {
  const a = new Float32Array(Math.round(dur * SR));
  for (let i = 0; i < a.length; i++) a[i] = fn(i / SR, i);
  return a;
};
const midi = (m) => 440 * 2 ** ((m - 69) / 12);
const drive = (x, k) => Math.tanh(x * k) / Math.tanh(k);

// state-variable filter, cutoff may vary per sample (fn of time)
const svf = (a, cutFn, q = 0.7, mode = "lp") => {
  const o = new Float32Array(a.length);
  let lo = 0, bp = 0;
  for (let i = 0; i < a.length; i++) {
    const fc = typeof cutFn === "function" ? cutFn(i / SR) : cutFn;
    // Chamberlin SVF is only stable for f < 2 - 1/q: clamp with margin
    const f = Math.min(2 * Math.sin((Math.PI * Math.min(fc, SR / 6)) / SR), 0.9 * (2 - 1 / q));
    const hi = a[i] - lo - bp / q;
    bp += f * hi;
    lo += f * bp;
    o[i] = mode === "lp" ? lo : mode === "bp" ? bp : hi;
  }
  return o;
};

// ---------- instruments ----------
const kick = () =>
  gen(0.55, (t) => {
    const f = 46 + 120 * Math.exp(-t / 0.028);
    const ph = 46 * t + (120 * 0.028) * (1 - Math.exp(-t / 0.028));
    const body = Math.sin(TAU * ph) * Math.exp(-t / 0.32);
    const click = rnd() * Math.exp(-t / 0.002) * 0.5;
    return drive(body + click, 2.2) * (f > 0 ? 1 : 0);
  });

// 808: sine with downward slide into the note + harmonics from saturation (audible on phones)
const b808 = (note, len, slideFrom = null, dist = 3.0) => {
  const f1 = midi(note);
  const f0 = slideFrom == null ? f1 * 1.9 : midi(slideFrom);
  let ph = 0;
  return gen(len, (t) => {
    const f = f1 + (f0 - f1) * Math.exp(-t / (slideFrom == null ? 0.018 : 0.07));
    ph += f / SR;
    const amp = Math.min(1, t / 0.003) * Math.exp(-t / (len * 0.9)) * (t > len - 0.03 ? (len - t) / 0.03 : 1);
    const s = Math.sin(TAU * ph);
    return drive(s * 1.0, dist) * amp;
  });
};
// mid "growl" layer of the 808 so the bass line reads on phone speakers
const b808growl = (note, len, slideFrom, dist) => {
  const clean = b808(note, len, slideFrom, dist * 2.5);
  const mid = svf(clean.map((x) => drive(x * 2, 3)), 260, 0.7, "hp");
  return svf(mid, 3500, 0.7, "lp");
};

// 808-style cowbell: two detuned squares through a band-pass, pitch follows the melody
const cowbell = (note, len = 0.32) => {
  const f = midi(note);
  let p1 = 0, p2 = 0;
  let p3 = 0, p4 = 0;
  const raw = gen(len, (t) => {
    p1 += f / SR;
    p2 += (f * 1.4823) / SR;
    p3 += (f * 1.004) / SR; // +7 cent twin = thickness
    p4 += (f * 0.5) / SR; // soft sub-octave body
    const sq = (p) => (p - Math.floor(p) < 0.5 ? 1 : -1);
    const e = Math.exp(-t / 0.05) * 0.55 + Math.exp(-t / 0.22) * 0.45;
    return (sq(p1) * 0.45 + sq(p3) * 0.3 + sq(p2) * 0.35 + Math.sin(TAU * p4) * 0.35) * e;
  });
  const bp = svf(raw, f * 1.6, 1.4, "bp");
  const sat = bp.map((x, i) => drive(x * 1.8 + raw[i] * 0.25, 2.2));
  return svf(svf(sat, 5500, 0.7, "lp"), 180, 0.7, "hp");
};

const clap = () => {
  const noise = gen(0.3, (t) => {
    const bursts = [0, 0.009, 0.018].reduce((s, o) => s + (t >= o ? Math.exp(-(t - o) / 0.006) : 0), 0);
    return rnd() * (bursts * 0.5 + Math.exp(-t / 0.09));
  });
  const body = gen(0.3, (t) => Math.sin(TAU * 190 * t) * Math.exp(-t / 0.04) * 0.5);
  const n = svf(noise, 1600, 0.9, "bp");
  return n.map((x, i) => drive(x * 2.2 + body[i], 1.6));
};

const hat = (open = false) => {
  const len = open ? 0.26 : 0.06;
  const raw = gen(len, (t) => rnd() * Math.exp(-t / (open ? 0.09 : 0.014)));
  return svf(raw, 7000, 0.8, "hp").map((x) => x * 1.5);
};

// dark pad: detuned saws, low-passed, slow attack
const pad = (notes, len, cut = 900) => {
  const ph = notes.flatMap(() => [0, 0, 0]);
  const det = [-0.11, 0, 0.13];
  const raw = gen(len, (t) => {
    let s = 0, k = 0;
    for (const n of notes)
      for (const d of det) {
        ph[k] += midi(n + d) / SR;
        s += 2 * (ph[k] - Math.floor(ph[k] + 0.5));
        k++;
      }
    const env = Math.min(1, t / 0.9) * Math.min(1, (len - t) / 0.6);
    return (s / (notes.length * 3)) * env;
  });
  return svf(raw, cut, 0.8, "lp");
};

const drone = (len, f = midi(29)) =>
  svf(
    gen(len, (t) => {
      const trem = 0.8 + 0.2 * Math.sin(TAU * 0.25 * t);
      return (Math.sin(TAU * f * t) * 0.7 + Math.sin(TAU * f * 2.003 * t) * 0.25 + rnd() * 0.04) * trem;
    }),
    300,
    0.7,
    "lp",
  );

// noise riser with rising band-pass + rising tone
const riserPitched = (len) => {
  const ph = [0, 0, 0];
  const raw = gen(len, (t) => {
    const x = t / len;
    let s = 0;
    [0, 7, 12].forEach((iv, k) => {
      ph[k] += midi(41 + iv + 12 * x * x) / SR;
      s += 2 * (ph[k] - Math.floor(ph[k] + 0.5));
    });
    return (s / 3) * x * x;
  });
  return svf(raw, (t) => 300 + 5000 * (t / len) ** 2, 1.6, "lp").map((v) => drive(v * 1.4, 1.5));
};
const riser = (len) => {
  const n = gen(len, () => rnd());
  const f = svf(n, (t) => 140 * 2 ** ((t / len) * 3.6), 3.0, "bp");
  let ph = 0;
  return f.map((x, i) => {
    const t = i / SR;
    ph += (55 * 2 ** ((t / len) * 2)) / SR;
    const e = (t / len) ** 2;
    return drive(x * 0.7 + (Math.sin(TAU * ph) + 0.5 * Math.sin(TAU * ph * 1.01)) * 0.35, 1.5) * e;
  });
};

const impact = () => {
  const sub = gen(2.0, (t) => Math.sin(TAU * (32 + 60 * Math.exp(-t / 0.08)) * t) * Math.exp(-t / 0.7));
  const n = svf(gen(2.0, (t) => rnd() * Math.exp(-t / 0.35)), 2500, 0.7, "lp");
  return sub.map((x, i) => drive(x + n[i] * 0.6, 1.8));
};

const metalHit = () => {
  const ratios = [1, 1.47, 2.09, 2.83, 3.71];
  const raw = gen(1.6, (t) => ratios.reduce((s, r) => s + Math.sin(TAU * 210 * r * t + r), 0) / ratios.length * Math.exp(-t / 0.35));
  return svf(raw, 4000, 0.7, "lp").map((x) => drive(x * 1.5, 1.4));
};
const crash = () => svf(gen(2.2, (t) => rnd() * Math.exp(-t / 0.6)), 5000, 0.7, "hp");
const reverse = (a) => Float32Array.from(a).reverse();

// simple stereo reverb (comb + allpass, different delays per side)
const reverb = (b, wet = 0.25, decay = 0.78) => {
  const out = bus();
  const combs = [[1557, 1617], [1491, 1422], [1277, 1356], [1116, 1188]];
  for (let ch = 0; ch < 2; ch++) {
    const x = b[ch];
    const acc = new Float32Array(N);
    for (const c of combs) {
      const d = c[ch];
      const buf = new Float32Array(d);
      let k = 0, lp = 0;
      for (let i = 0; i < N; i++) {
        const y = buf[k];
        lp = y * 0.6 + lp * 0.4;
        buf[k] = x[i] + lp * decay;
        acc[i] += y;
        k = (k + 1) % d;
      }
    }
    for (let i = 0; i < N; i++) out[ch][i] = x[i] + (acc[i] / combs.length) * wet;
  }
  return out;
};

// ---------- arrangement ----------
const bar = (n) => (n - 1) * BAR; // 1-based bar -> seconds
const SWING = 0.055 * BEAT; // late 2nd and 4th 16ths
const swing = (s16) => (s16 % 2 === 1 ? SWING : 0);
const kicks = [];

// Intro (bars 1-4): drone + pad, reversed cowbell swell, sparse echoed bells, riser into bar 5
add(B.pad, 0, drone(8.2), 0.55);
add(B.pad, 0.0, pad([53, 56, 60], 8.0, 700), 0.32); // Fm
add(B.fx, bar(3) - 0.2, reverse(cowbell(77, 0.9)), 0.35, -0.3);
add(B.bell, bar(3), cowbell(77), 0.22, 0.25);
add(B.bell, bar(3) + 0.75, cowbell(80), 0.16, -0.25);
add(B.bell, bar(4), cowbell(75), 0.2, 0.25);
add(B.fx, bar(3), riser(4.0), 0.25);
add(B.fx, bar(3), riserPitched(4.0), 0.35);
add(B.fx, 6.5, impact().slice(0, Math.round(1.2 * SR)), 0.45); // frame 156: Six Eyes ignite

// Patterns
// 808 bass line (per bar, beats): F minor - Ab - Db - C
const bassBars = [
  [[0, 29, 1.5], [1.5, 29, 0.5], [2, 32, 1.0], [3.5, 36, 0.5, 29]], // Fm
  [[0, 25, 1.5], [1.5, 25, 0.5], [2, 29, 1.0], [3.5, 32, 0.5, 25]], // Db
  [[0, 27, 1.5], [1.5, 27, 0.5], [2, 31, 1.0], [3.5, 34, 0.5, 27]], // Eb
  [[0, 24, 1.5], [1.5, 24, 0.5], [2, 28, 1.25], [3.5, 31, 0.5, 24]], // C (leading back to Fm)
];
// cowbell riff (16th grid, F minor phonk motif)
const riffA = [[0, 77], [3, 80], [6, 77], [8, 84], [10, 82], [12, 80], [14, 79]];
const riffB = [[0, 77], [3, 80], [6, 84], [8, 85], [10, 84], [11, 82], [12, 80], [14, 77]];
const riffC = [[0, 79], [3, 82], [6, 87], [8, 86], [10, 84], [12, 82], [14, 79]]; // over Eb
const riffD = [[0, 76], [2, 79], [4, 84], [6, 83], [8, 79], [10, 76], [12, 77], [14, 79]]; // over C, leads home
const riffFor = (b) => [riffA, riffB, riffC, riffD][(b - 1) % 4];

const drumBar = (b, level) => {
  const t0 = bar(b);
  // kick: beat 1 and the "and" of 2, plus beat 4 variations
  const kp = level >= 2 ? [0, 1.5, 2.75] : [0, 2.5];
  for (const k of kp) {
    add(B.drums, t0 + k * BEAT, kick(), 0.95);
    kicks.push(t0 + k * BEAT);
  }
  // clap on 2 and 4
  for (const c of [1, 3]) add(B.drums, t0 + c * BEAT, clap(), 0.75, 0.05);
  // hats: 8ths (level 1), 16ths (level 2+), with a 32nd roll at the end of every other bar
  const step = level >= 2 ? 0.25 : 0.5;
  for (let s = 0; s < 4; s += step) {
    const vel = ((s * 4) % 2 === 0 ? 0.3 : 0.18) * (0.8 + 0.25 * Math.abs(rnd()));
    add(B.drums, t0 + s * BEAT + swing(Math.round(s * 4)) + rnd() * 0.004, hat(), vel, 0.35);
  }
  if (b % 2 === 0)
    for (let r = 0; r < 8; r++) add(B.drums, t0 + (3.5 + r * 0.0625) * BEAT, hat(), 0.12 + r * 0.02, -0.3);
  if (level >= 2) for (const o of [0.5, 2.5]) add(B.drums, t0 + o * BEAT, hat(true), 0.18, -0.35);
};
const bassBar = (b, dist) => {
  const t0 = bar(b);
  for (const [beat, note, lenB, slide] of bassBars[(b - 1) % 4])
  {
    add(B.bass, t0 + beat * BEAT, b808(note, lenB * BEAT, slide ?? null, dist), 0.42);
    add(B.bass, t0 + beat * BEAT, b808growl(note, lenB * BEAT, slide ?? null, dist), 1.05);
  }
};
const bellBar = (b, riff, g = 0.36, oct = false) => {
  const t0 = bar(b);
  for (const [s, n] of riff) {
    const v = s % 4 === 0 ? 1 : 0.78 + 0.15 * Math.abs(rnd());
    add(B.bell, t0 + (s / 4) * BEAT + swing(s) + rnd() * 0.003, cowbell(n), g * v, s % 4 === 0 ? 0.2 : -0.2);
    if (oct) add(B.bell, t0 + (s / 4) * BEAT, cowbell(n + 12, 0.2), g * 0.35, 0.4);
  }
};

// Beat in (bars 5-8), bells from bar 7
for (let b = 5; b <= 8; b++) {
  drumBar(b, 1);
  bassBar(b, 2.6);
  if (b >= 7) bellBar(b, riffFor(b), 0.32);
}
add(B.pad, bar(5), pad([53, 56, 60], 8.0, 1100), 0.2);
add(B.fx, bar(5), impact(), 0.55); // frame 192 smash cut

// Full drums (bars 9-11)
for (let b = 9; b <= 11; b++) {
  drumBar(b, 2);
  bassBar(b, 3.2);
  bellBar(b, riffFor(b), 0.36);
}
add(B.pad, bar(9), pad([49, 53, 56], 6.0, 1300), 0.2); // Db
add(B.fx, bar(9), impact().slice(0, Math.round(1.0 * SR)), 0.35); // frame 384 first clash
add(B.fx, 19.5, impact().slice(0, Math.round(1.0 * SR)), 0.4); // frame 468 main clash

const shaker = () => svf(gen(0.09, (t) => rnd() * Math.min(1, t / 0.012) * Math.exp(-t / 0.03)), 5500, 1.0, "bp");
for (let b = 9; b <= 14; b++) {
  if (b === 12) continue;
  for (let s16 = 0; s16 < 16; s16++) add(B.drums, bar(b) + (s16 / 4) * BEAT + swing(s16), shaker(), s16 % 4 === 2 ? 0.22 : 0.12, -0.45);
}
const tom = (f) => gen(0.35, (t) => drive(Math.sin(TAU * (f + 60 * Math.exp(-t / 0.03)) * t) * Math.exp(-t / 0.18), 1.6));
[[3.0, 140], [3.25, 120], [3.5, 100], [3.75, 82]].forEach(([bt, f]) => add(B.drums, bar(8) + bt * BEAT, tom(f), 0.6, (f - 110) / 120));
// snare roll accelerating through the break (8ths -> 16ths -> 32nds), rising level
for (const [from, to, step] of [[0, 2, 0.5], [2, 3, 0.25], [3, 3.5, 0.125]])
  for (let bt = from; bt < to; bt += step) add(B.drums, bar(12) + bt * BEAT, clap(), 0.18 + 0.12 * (bt / 3.5), 0.05);

// Break (bar 12): drone + riser only, 0.25 s silence before the drop
add(B.pad, bar(12), drone(1.75), 0.45);
add(B.fx, bar(12), riser(1.75), 0.3);
add(B.fx, bar(12), riserPitched(1.75), 0.5);
add(B.fx, bar(12), reverse(crash()).slice(-Math.round(1.75 * SR)), 0.35);
add(B.fx, bar(12) + 0.5, reverse(cowbell(84, 1.2)), 0.3, 0.2);

// DROP (bars 13-14): everything, harder 808, octave bells
for (let b = 13; b <= 14; b++) {
  drumBar(b, 2);
  bassBar(b, 4.5);
  bellBar(b, riffFor(b), 0.4, true);
}
add(B.fx, bar(13), impact(), 0.8); // frame 576 DROP
add(B.fx, 26.0, impact().slice(0, Math.round(1.5 * SR)), 0.55); // frame 624 climax impact
add(B.pad, bar(13), pad([53, 56, 60, 65], 4.0, 1600), 0.22);

// Memphis-style dark saw counter-motif in the drop (low register, under the bells)
const lead = (note, len) => {
  let p1 = 0, p2 = 0;
  const raw = gen(len, (t) => {
    p1 += midi(note - 0.08) / SR;
    p2 += midi(note + 0.08) / SR;
    const sw = (p) => 2 * (p - Math.floor(p + 0.5));
    return (sw(p1) + sw(p2)) * 0.5 * Math.min(1, t / 0.01) * Math.exp(-t / (len * 1.2));
  });
  return svf(raw.map((x) => drive(x, 2.0)), (t) => 600 + 2200 * Math.exp(-t / 0.15), 1.2, "lp");
};
const counter = [[0, 65, 1], [1.5, 68, 0.5], [2, 67, 1], [3, 63, 1]];
for (let b = 13; b <= 14; b++) for (const [bt, n, l] of counter) add(B.lead, bar(b) + bt * BEAT, lead(n, l * BEAT), 0.45, -0.25);
for (const t of [bar(5), bar(9), bar(13)]) add(B.fx, t, metalHit(), 0.4, 0.1);
for (const t of [bar(9), bar(13), 26.0]) add(B.drums, t, crash(), 0.25, -0.2);
// harder 808 glides in the drop: extra slide notes
for (const b of [13, 14]) add(B.bass, bar(b) + 3.75 * BEAT, b808(41, 0.25 * BEAT, 29, 4.5), 0.6);

// Outro (bar 15): last kick + 808, then drone tail that matches the bar-1 drone (loop seam)
add(B.drums, bar(15), kick(), 0.9);
add(B.fx, bar(15), impact(), 0.5);
add(B.fx, bar(15), metalHit(), 0.3, -0.1);
kicks.push(bar(15));
add(B.bass, bar(15), b808(29, 1.6, null, 3.0), 0.7);
bellBar(15, riffA.slice(0, 4), 0.25);
add(B.pad, bar(15), drone(2.0), 0.55);

// ---------- mix ----------
// sidechain: duck pad, bells and fx tails under each kick (the phonk "pump")
const duck = new Float32Array(N).fill(1);
for (const k of kicks) {
  const s0 = Math.round(k * SR);
  for (let i = 0; i < 0.3 * SR && s0 + i < N; i++) {
    const t = i / SR;
    const depth = k >= bar(13) && k < bar(15) ? 0.7 : 0.55;
    duck[s0 + i] = Math.min(duck[s0 + i], 1 - depth * Math.exp(-t / 0.09));
  }
}
for (const name of ["pad", "bell", "lead"]) for (const ch of [0, 1]) for (let i = 0; i < N; i++) B[name][ch][i] *= duck[i];

{
  // dotted-8th ping-pong delay on the bells, then the shared dark reverb
  const d = Math.round(BEAT * 0.75 * SR);
  for (let i = d; i < N; i++) {
    B.bell[0][i] += B.bell[1][i - d] * 0.28;
    B.bell[1][i] += B.bell[0][i - d] * 0.28;
  }
}
B.bell = reverb(B.bell, 0.45, 0.82);
B.lead = reverb(B.lead, 0.4, 0.8);
{
  const d = Math.round(0.012 * SR), s0 = Math.round(bar(13) * SR), s1 = Math.round(bar(15) * SR);
  for (const name of ["bell", "lead"]) for (let i = s1 - 1; i >= s0 + d; i--) B[name][1][i] = 0.6 * B[name][1][i] + 0.4 * B[name][1][i - d];
}
B.drums = reverb(B.drums, 0.08, 0.6);
B.fx = reverb(B.fx, 0.3, 0.82);

// outro low-pass sweep on the whole mix (bar 15) is applied on the master
const master = bus();
const levels = { drums: 0.95, bass: 0.46, bell: 1.0, pad: 0.8, fx: 0.65, lead: 0.6 };
for (const ch of [0, 1]) B.bass[ch] = svf(B.bass[ch], 38, 0.7, "hp");
for (const [name, g] of Object.entries(levels))
  for (const ch of [0, 1]) for (let i = 0; i < N; i++) master[ch][i] += B[name][ch][i] * g;

for (const ch of [0, 1]) {
  master[ch] = svf(master[ch], 32, 0.7, "hp");
  {
    // outro low-pass sweep only on bar 15 (filtering the whole mix at a high cutoff only adds error)
    const s0 = Math.round(bar(15) * SR);
    const tail = svf(master[ch].subarray(s0), (t) => 6000 * 2 ** (-t * 3.0), 0.7, "lp");
    const xf = Math.round(0.05 * SR);
    for (let i = 0; i < tail.length; i++) {
      const w = Math.min(1, i / xf);
      master[ch][s0 + i] = master[ch][s0 + i] * (1 - w) + tail[i] * w;
    }
  }
}
// seam crossfades: 15 ms fade in at the start, 40 ms fade out at the end
const fadeIn = Math.round(0.015 * SR), fadeOut = Math.round(0.04 * SR);
for (const ch of [0, 1]) {
  for (let i = 0; i < fadeIn; i++) master[ch][i] *= i / fadeIn;
  for (let i = 0; i < fadeOut; i++) master[ch][N - 1 - i] *= i / fadeOut;
}
// bus glue: slow RMS compressor + soft clip, then peak normalise to -1.5 dBFS
const comp = (m) => {
  let env = 0;
  const a = Math.exp(-1 / (0.01 * SR)), r = Math.exp(-1 / (0.15 * SR));
  for (let i = 0; i < N; i++) {
    const lvl = Math.max(Math.abs(m[0][i]), Math.abs(m[1][i]));
    env = lvl > env ? a * env + (1 - a) * lvl : r * env + (1 - r) * lvl;
    const thr = 0.7;
    const g = env > thr ? (thr + (env - thr) / 3) / env : 1;
    m[0][i] = drive(m[0][i] * g, 1.05);
    m[1][i] = drive(m[1][i] * g, 1.05);
  }
};
comp(master);
const normalise = (m, peakDb = -1.5) => {
  let pk = 0;
  for (const ch of m) for (const x of ch) pk = Math.max(pk, Math.abs(x));
  const g = 10 ** (peakDb / 20) / pk;
  for (const ch of m) for (let i = 0; i < N; i++) ch[i] *= g;
};
const truePeak = (m) => {
  let pk = 0;
  for (const ch of m)
    for (let i = 1; i < ch.length - 2; i++) {
      const [y0, y1, y2, y3] = [ch[i - 1], ch[i], ch[i + 1], ch[i + 2]];
      for (let k = 0; k < 4; k++) {
        const t = k / 4;
        const v = y1 + 0.5 * t * (y2 - y0 + t * (2 * y0 - 5 * y1 + 4 * y2 - y3 + t * (3 * (y1 - y2) + y3 - y0)));
        pk = Math.max(pk, Math.abs(v));
      }
    }
  return pk;
};
{
  const g = 10 ** (-3.5 / 20) / truePeak(master); // estimator reads ~1.5 dB low vs ffmpeg ebur128
  for (const ch of master) for (let i = 0; i < N; i++) ch[i] *= g;
}

// ---------- write 24-bit stereo WAV ----------
const writeWav = (file, st) => {
  const n = st[0].length;
  const buf = Buffer.alloc(44 + n * 6);
  buf.write("RIFF", 0); buf.writeUInt32LE(36 + n * 6, 4); buf.write("WAVE", 8);
  buf.write("fmt ", 12); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22);
  buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 6, 28); buf.writeUInt16LE(6, 32); buf.writeUInt16LE(24, 34);
  buf.write("data", 36); buf.writeUInt32LE(n * 6, 40);
  let o = 44;
  for (let i = 0; i < n; i++)
    for (const ch of [0, 1]) {
      const v = Math.max(-8388608, Math.min(8388607, Math.round(Math.max(-1, Math.min(1, st[ch][i])) * 8388607)));
      buf.writeIntLE(v, o, 3);
      o += 3;
    }
  fs.writeFileSync(file, buf);
};
fs.mkdirSync(OUT, { recursive: true });
writeWav(path.join(OUT, "phonk_full.wav"), master);
for (const name of Object.keys(B)) {
  const s = [Float32Array.from(B[name][0]), Float32Array.from(B[name][1])];
  normalise(s, -3);
  writeWav(path.join(OUT, `stem_${name}.wav`), s);
}
console.log(JSON.stringify({ out: OUT, seconds: DUR, bpm: BPM, kicks: kicks.length }));
