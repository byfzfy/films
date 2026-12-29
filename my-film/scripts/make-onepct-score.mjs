// Original score for "What If You Got 1% Stronger Every Day?", composed to the film's timeline. Pure synthesis, stereo.
//   node scripts/make-onepct-score.mjs   ->  public/life/onepct-score-L/-R.wav (ffmpeg joins them)
// Soft piano and warm pads only (they reviewed best), long reverb, no busy notes. The theme starts as one note and
// gains notes as he gets stronger; it plays in full only once, at the hug, and the film ends on the single note again.
// Tried and dropped: plucked string model and fast ostinatos (sounded like MIDI, fought the narrator).
import fs from "node:fs";
import { SR, TAU, createNoise, createWriter, lowpass, biquad, make, midi, reverb } from "./audio-lib.mjs";
const T = JSON.parse(fs.readFileSync("src/films/onepct/timeline.json", "utf8"));
const at = (id, k = 0) => { const l = T.lines.find((x) => x.id === id); return (l.from + l.dur * k) / 30; };
const LEN = T.total / 30 + 1, N = Math.round((LEN + 6) * SR), HN = createNoise(99), J = createNoise(41);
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
const THEME = [64, 67, 69, 72, 71, 67, 69, 76];
const theme = (t, n, gap = 0.62, v = 0.34) => { let u = t; for (let i = 0; i < n; i++) { P(u, THEME[i], v * (0.85 + 0.25 * Math.sin((Math.PI * (i + 1)) / (n + 1)))); u += gap * (1 + 0.05 * J()) * (i === n - 2 ? 1.12 : 1); } };
const roll = (t, ch, v = 0.26) => ch.forEach((m, i) => P(t + i * 0.05 * (1 + 0.3 * J()), m, v * (i ? 0.8 : 1)));
const C = [48, 55, 60, 64], G = [43, 55, 59, 62], Am = [45, 57, 60, 64], F = [41, 53, 57, 60], Dm = [50, 57, 62, 65], Em = [52, 55, 59, 64], E = [40, 52, 56, 59];

{ const b = at("n004"); low(0.05, 0.9); prog(0, b, [Am, F, Am, E], 1.15, 0.7); [at("n002"), at("n003")].forEach((t) => low(t, 0.6)); [0.15, 0.6].forEach((k) => roll(at("n002", k), [45, 52], 0.24)); roll(at("n003", 0.55), [57, 60, 64], 0.24); }
theme(at("n004") + 0.6, 1, 1, 0.42); prog(at("n004") + 1.6, at("n010"), [C, F, C, G], 0.62, 2.4);
[["b005", 0.2, 60], ["n006", 0.1, 64], ["n006", 0.45, 62], ["n006", 0.8, 55], ["n007", 0.1, 60], ["n007", 0.6, 67]].forEach(([l, k, m]) => P(at(l, k), m, 0.24)); theme(at("b009") + 0.4, 2, 0.8, 0.32);
prog(at("n010"), at("n014"), [Am, F, C, G], 0.6, 2); [["n010", 0.1, 57], ["n010", 0.55, 60], ["b012", 0.1, 64], ["b012", 0.6, 62], ["n013", 0.2, 57]].forEach(([l, k, m]) => P(at(l, k), m, 0.24));
prog(at("n014"), at("n019"), [Am, F, C, Em, Am, F], 0.72, 1.8); theme(at("n014") + 0.3, 2, 0.8, 0.3); roll(at("n015") + 0.1, [45, 52, 57], 0.26); theme(at("n017") + 0.3, 3, 0.7, 0.3); [0.05, 0.35, 0.65].forEach((k, i) => roll(at("n018", k), [[45, 60], [41, 60], [43, 62]][i], 0.27));
prog(at("n019"), at("n021"), [F, C, G, Am], 0.95, 1.2); theme(at("n019") + 0.2, 4, 0.6, 0.38); theme(at("n020") + 0.6, 4, 0.8, 0.3);
prog(at("n021"), at("n025"), [C, G, F, C], 0.8, 1.3); theme(at("n021") + 0.2, 5, 0.56, 0.36); [0.1, 0.4].forEach((k, i) => roll(at("n023", k), [[48, 64], [53, 65]][i], 0.26));
{ const a = at("n025"), b = at("n026"); low(a, 0.6); prog(a, b, [F, G, C], 1.25, 0.6); theme(a + 0.15, 6, 0.55, 0.42); low(at("n025", 0.78), 0.6); }
prog(at("n026"), at("n034"), [Dm, Am, F, E, Dm, Am, F, Am], 0.68, 2.2); [["n026", 0.1, 69], ["n026", 0.55, 65], ["n027", 0.1, 62], ["n028", 0.1, 64], ["n028", 0.6, 60], ["n030", 0.1, 57], ["n030", 0.6, 62], ["n031", 0.1, 60], ["n031", 0.6, 57], ["n033", 0.4, 52]].forEach(([l, k, m]) => P(at(l, k), m, 0.27));
{ const a = at("n034"), b = at("n041"); prog(a, at("n035", 0.1), [Am, E], 0.95, 0.9); low(at("n035", 0.12), 1); prog(at("n035", 0.1), at("n037"), [Am, F, Dm, E], 1.3, 0.5); for (let t = at("n035", 0.3), k = 0; t < at("n040"); t += 1.45, k++) low(t, k % 2 ? 0.34 : 0.5); prog(at("n037"), at("n040"), [F, Am, G], 1.1, 0.8); theme(at("n038") + 0.3, 5, 0.6, 0.34); low(at("n040", 0.05), 0.8); low(at("n040", 0.45), 0.8); prog(at("n040"), b, [F, G], 1.4, 0.5); low(b, 0.7); pad(b, at("n042") - b, [48, 55, 60, 64, 67], 1.4, 0.4); theme(b + 0.1, 6, 0.55, 0.42); }
prog(at("n042"), at("n051"), [Am, F, Am, Dm, F, Am], 0.55, 2.4); [["n042", 0.55, 57], ["n043", 0.2, 64], ["b044", 0.4, 60], ["n045", 0.1, 62], ["n045", 0.6, 57], ["b046", 0.4, 60], ["n047", 0.1, 57], ["n047", 0.4, 64], ["n047", 0.75, 62]].forEach(([l, k, m]) => P(at(l, k), m, 0.24));
low(at("n051"), 0.45); pad(at("n051"), at("n052") - at("n051"), [41, 53, 57], 0.6, 1.8);
{ const a = at("n052"), b = at("n054"); prog(a, b, [F, G, Am, [41, 53, 60, 64, 69]], 1.35, 1.4); theme(a + 0.4, 8, 0.72, 0.42); }
prog(at("n054"), at("n057"), [C, F, C, G], 0.62, 1.8); [["n054", 0.1, 60], ["n054", 0.4, 64], ["n054", 0.7, 57]].forEach(([l, k, m]) => P(at(l, k), m, 0.24)); theme(at("n055") + 0.3, 3, 0.75, 0.3); pad(at("n057"), 2.4, C, 0.7, 1.2); P(at("n057") + 0.3, 64, 0.44);

const { write } = createWriter("life");
const outs = bus.map((b, s) => { const r = reverb(b, 0.42, 4, s ? 0.862 : 0.868, s ? 2500 : 2650); return biquad(r.slice(0, Math.round(LEN * SR)), "lp", 5200, 0.6); });
let mx = 0; outs.forEach((o) => o.forEach((v) => { mx = Math.max(mx, Math.abs(v)); }));
outs.forEach((o, s) => write(`onepct-score-${s ? "R" : "L"}.wav`, Float32Array.from(o, (v) => v / mx), { peak: 0.9, shape: 0.6 }));
