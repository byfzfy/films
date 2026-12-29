// Shared audio-synthesis helpers (same house style as make-sfx.mjs).
// Everything is maths: oscillators, filtered noise, envelopes, delay taps. Seeded noise => deterministic output.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

export const SR = 44100;
export const TAU = Math.PI * 2;
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");

// ---------- noise / random ----------
export const createNoise = (seed) => {
  let s = seed >>> 0;
  return () => {
    s = (Math.imul(s, 1664525) + 1013904223) >>> 0;
    return (s / 4294967296) * 2 - 1;
  };
};
export const rand01 = (noise) => () => (noise() + 1) / 2;
export const strSeed = (str) => {
  let h = 2166136261;
  for (let i = 0; i < str.length; i++) h = Math.imul(h ^ str.charCodeAt(i), 16777619);
  return h >>> 0;
};

// ---------- buffers ----------
export const make = (dur, fn) => {
  const n = Math.floor(dur * SR);
  const a = new Float32Array(n);
  for (let i = 0; i < n; i++) a[i] = fn(i / SR, i, dur);
  return a;
};
export const mix = (...arrs) => {
  let n = 0;
  for (const a of arrs) n = Math.max(n, a.length);
  const out = new Float32Array(n);
  for (const a of arrs) for (let i = 0; i < a.length; i++) out[i] += a[i];
  return out;
};
export const gain = (arr, g) => arr.map((x) => x * g);
export const fade = (arr, inS, outS) =>
  arr.map((x, i) => {
    const t = i / SR;
    const d = arr.length / SR;
    return x * Math.min(1, t / Math.max(inS, 1e-4)) * Math.min(1, (d - t) / Math.max(outS, 1e-4));
  });
// Add `src` into `dst` starting at startS seconds.
export const place = (dst, src, startS, g = 1) => {
  const o = Math.round(startS * SR);
  for (let i = 0; i < src.length; i++) {
    const j = o + i;
    if (j >= 0 && j < dst.length) dst[j] += src[i] * g;
  }
  return dst;
};
export const sliceSec = (arr, a, b) => arr.slice(Math.round(a * SR), Math.round(b * SR));
// Force exact length (pad with silence / cut).
export const fit = (arr, durS) => {
  const n = Math.round(durS * SR);
  const out = new Float32Array(n);
  out.set(arr.subarray(0, Math.min(n, arr.length)));
  return out;
};
// Make a buffer loop: the tail is cross-faded into the head.
export const loopify = (arr, xfS) => {
  const xf = Math.round(xfS * SR);
  const n = arr.length - xf;
  const out = new Float32Array(n);
  for (let i = 0; i < n; i++) out[i] = arr[i];
  for (let i = 0; i < xf; i++) {
    const w = i / xf;
    out[i] = arr[i] * w + arr[n + i] * (1 - w);
  }
  return out;
};

// ---------- filters ----------
export const lowpass = (arr, cutoff) => {
  const a = 1 - Math.exp((-TAU * cutoff) / SR);
  let y = 0;
  return arr.map((x) => (y += a * (x - y)));
};
export const highpass = (arr, cutoff) => {
  const lp = lowpass(arr, cutoff);
  return arr.map((x, i) => x - lp[i]);
};
// RBJ biquad: type "lp" | "hp" | "bp" (bp = constant 0 dB peak)
export const biquad = (arr, type, f, q = 0.707) => {
  f = Math.min(f, SR * 0.45);
  const w0 = (TAU * f) / SR;
  const cs = Math.cos(w0);
  const alpha = Math.sin(w0) / (2 * q);
  let b0, b1, b2;
  if (type === "lp") {
    b0 = (1 - cs) / 2;
    b1 = 1 - cs;
    b2 = b0;
  } else if (type === "hp") {
    b0 = (1 + cs) / 2;
    b1 = -(1 + cs);
    b2 = b0;
  } else {
    b0 = alpha;
    b1 = 0;
    b2 = -alpha;
  }
  const a0 = 1 + alpha;
  const a1 = (-2 * cs) / a0;
  const a2 = (1 - alpha) / a0;
  b0 /= a0;
  b1 /= a0;
  b2 /= a0;
  const out = new Float32Array(arr.length);
  let x1 = 0,
    x2 = 0,
    y1 = 0,
    y2 = 0;
  for (let i = 0; i < arr.length; i++) {
    const x = arr[i];
    const y = b0 * x + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2;
    x2 = x1;
    x1 = x;
    y2 = y1;
    y1 = y;
    out[i] = y;
  }
  return out;
};
// State-variable filter with a time-varying cutoff. mode: "lp" | "bp" | "hp"
export const svf = (arr, cut, q = 1, mode = "bp") => {
  const out = new Float32Array(arr.length);
  const k = 1 / q;
  let ic1 = 0,
    ic2 = 0;
  for (let i = 0; i < arr.length; i++) {
    const fc = Math.min(typeof cut === "function" ? cut(i / SR) : cut, SR * 0.45);
    const g = Math.tan((Math.PI * fc) / SR);
    const a1 = 1 / (1 + g * (g + k));
    const a2 = g * a1;
    const a3 = g * a2;
    const x = arr[i];
    const v3 = x - ic2;
    const v1 = a1 * ic1 + a2 * v3;
    const v2 = ic2 + a2 * ic1 + a3 * v3;
    ic1 = 2 * v1 - ic1;
    ic2 = 2 * v2 - ic2;
    out[i] = mode === "lp" ? v2 : mode === "bp" ? v1 * k : x - k * v1 - v2;
  }
  return out;
};

// ---------- space ----------
// taps: [[delaySec, gain, lowpassHz?], ...]  (dry + delayed, darkened copies). Extends the buffer for the tail.
export const delayTaps = (arr, taps, dry = 1) => {
  const maxD = Math.max(...taps.map((t) => t[0]));
  const out = new Float32Array(arr.length + Math.round(maxD * SR) + 1);
  for (let i = 0; i < arr.length; i++) out[i] += arr[i] * dry;
  for (const [d, g, lp] of taps) {
    const src = lp ? lowpass(arr, lp) : arr;
    place(out, src, d, g);
  }
  return out;
};
// Feedback echo with a darkening filter in the loop. Extends the buffer by tailS.
export const feedbackDelay = (arr, timeS, fb, wet, tailS = 1.5, lpHz = 3000) => {
  const n = arr.length + Math.round(tailS * SR);
  const d = Math.round(timeS * SR);
  const buf = new Float32Array(d);
  const a = 1 - Math.exp((-TAU * lpHz) / SR);
  const out = new Float32Array(n);
  let lp = 0;
  let w = 0;
  for (let i = 0; i < n; i++) {
    const x = i < arr.length ? arr[i] : 0;
    const delayed = buf[w];
    lp += a * (delayed - lp);
    buf[w] = x + lp * fb;
    w = (w + 1) % d;
    out[i] = x + lp * wet;
  }
  return out;
};
// Small Schroeder reverb (4 combs + 2 allpass), mono. Extends by tailS.
export const reverb = (arr, wet = 0.25, tailS = 2.5, decay = 0.82, damp = 3500) => {
  const n = arr.length + Math.round(tailS * SR);
  const input = new Float32Array(n);
  input.set(arr);
  const combT = [0.0297, 0.0371, 0.0411, 0.0437].map((t) => Math.round(t * SR));
  const wetSig = new Float32Array(n);
  const da = 1 - Math.exp((-TAU * damp) / SR);
  for (const d of combT) {
    const buf = new Float32Array(d);
    let w = 0;
    let lp = 0;
    for (let i = 0; i < n; i++) {
      const y = buf[w];
      lp += da * (y - lp);
      buf[w] = input[i] + lp * decay;
      w = (w + 1) % d;
      wetSig[i] += y * 0.25;
    }
  }
  let sig = wetSig;
  for (const [t, g] of [
    [0.005, 0.7],
    [0.0017, 0.7],
  ]) {
    const d = Math.round(t * SR);
    const buf = new Float32Array(d);
    let w = 0;
    const o = new Float32Array(n);
    for (let i = 0; i < n; i++) {
      const bufOut = buf[w];
      const v = sig[i] + bufOut * g;
      o[i] = bufOut - v * g;
      buf[w] = v;
      w = (w + 1) % d;
    }
    sig = o;
  }
  const out = new Float32Array(n);
  for (let i = 0; i < n; i++) out[i] = input[i] + sig[i] * wet * 3;
  return out;
};

// ---------- distortion ----------
export const bitcrush = (arr, hold = 4, bits = 6) => {
  const lv = 2 ** (bits - 1);
  const out = new Float32Array(arr.length);
  let h = 0;
  for (let i = 0; i < arr.length; i++) {
    if (i % hold === 0) h = Math.round(arr[i] * lv) / lv;
    out[i] = h;
  }
  return out;
};

// ---------- oscillators ----------
export const tri = (p) => 4 * Math.abs(p - Math.floor(p + 0.5)) - 1; // p in cycles
export const saw = (p) => 2 * (p - Math.floor(p + 0.5));
export const sqr = (p, duty = 0.5) => (p - Math.floor(p) < duty ? 1 : -1);
export const midi = (m) => 440 * 2 ** ((m - 69) / 12);
// Sine with time-varying frequency.
export const sweep = (dur, freqFn, ampFn) => {
  let phase = 0;
  return make(dur, (t) => {
    phase += (TAU * freqFn(t)) / SR;
    return Math.sin(phase) * ampFn(t);
  });
};
// Generic oscillator with time-varying frequency; shape(phaseInCycles) -> sample
export const osc = (dur, freqFn, ampFn, shape = (p) => Math.sin(TAU * p)) => {
  let ph = 0;
  return make(dur, (t) => {
    ph += freqFn(t) / SR;
    return shape(ph) * ampFn(t);
  });
};
// Common envelopes
export const env = (t, atk, tau) => Math.min(1, t / Math.max(atk, 1e-4)) * Math.exp(-t / tau);
export const smooth = (x) => {
  const c = Math.max(0, Math.min(1, x));
  return c * c * (3 - 2 * c);
};

// ---------- output ----------
export const createWriter = (...subdir) => {
  const dir = path.join(ROOT, "public", ...subdir);
  fs.mkdirSync(dir, { recursive: true });
  const durations = {};
  const write = (name, data, opts = {}) => {
    const { peak = 0.85, shape = 0.9, edge = 0.004, trim = 0, quiet = false } = opts;
    let n = data.length;
    // optional: trim trailing silence (threshold relative to the max)
    let max0 = 0;
    for (let i = 0; i < data.length; i++) {
      const v = Math.abs(data[i]);
      if (Number.isNaN(data[i])) throw new Error(name + ": NaN at sample " + i);
      if (v > max0) max0 = v;
    }
    if (max0 === 0) throw new Error(name + ": silent");
    if (trim > 0) {
      const th = max0 * trim;
      while (n > 1 && Math.abs(data[n - 1]) < th) n--;
      n = Math.min(data.length, n + Math.round(0.05 * SR));
    }
    const e = Math.round(edge * SR);
    const out = new Float32Array(n);
    let max = 0;
    for (let i = 0; i < n; i++) {
      let x = data[i];
      if (i < e) x *= i / e;
      if (n - 1 - i < e) x *= (n - 1 - i) / e;
      out[i] = x;
      if (Math.abs(x) > max) max = Math.abs(x);
    }
    const g = 1 / max;
    const ts = Math.tanh(shape);
    const buf = Buffer.alloc(44 + n * 2);
    buf.write("RIFF", 0);
    buf.writeUInt32LE(36 + n * 2, 4);
    buf.write("WAVEfmt ", 8);
    buf.writeUInt32LE(16, 16);
    buf.writeUInt16LE(1, 20);
    buf.writeUInt16LE(1, 22);
    buf.writeUInt32LE(SR, 24);
    buf.writeUInt32LE(SR * 2, 28);
    buf.writeUInt16LE(2, 32);
    buf.writeUInt16LE(16, 34);
    buf.write("data", 36);
    buf.writeUInt32LE(n * 2, 40);
    let sumsq = 0;
    let fpeak = 0;
    for (let i = 0; i < n; i++) {
      const v = (Math.tanh(out[i] * g * shape) / ts) * peak;
      sumsq += v * v;
      fpeak = Math.max(fpeak, Math.abs(v));
      buf.writeInt16LE(Math.round(Math.max(-1, Math.min(1, v)) * 32767), 44 + i * 2);
    }
    fs.writeFileSync(path.join(dir, name), buf);
    const dur = n / SR;
    durations[name.replace(/\.wav$/, "")] = Math.round(dur * 100) / 100;
    const rms = Math.sqrt(sumsq / n);
    if (!quiet) console.log(`wrote ${name.padEnd(18)} ${dur.toFixed(2).padStart(6)}s  peak ${fpeak.toFixed(3)}  rms ${rms.toFixed(3)}`);
    return { dur, peak: fpeak, rms };
  };
  const writeDurations = (file = "durations.json") => {
    fs.writeFileSync(path.join(dir, file), JSON.stringify(durations, null, 2) + "\n");
    console.log("wrote", path.join("public", ...subdir, file));
  };
  return { write, writeDurations, durations, dir };
};
