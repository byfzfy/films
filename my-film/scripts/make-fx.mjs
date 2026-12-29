// Soft effects kit (2026-12-22). Replaces the bright, repeated sounds the director called annoying.
//   node scripts/make-fx.mjs   ->  public/fx/*.wav
// Rules: little energy above 2 kHz, soft attacks, several takes of every sound (round robin), and anything
// with a pitch is tuned to A minor pentatonic so repeated events sound like music instead of alarms.
import { SR, TAU, createNoise, createWriter, lowpass, biquad, make, mix, gain, fade, place, reverb, midi } from "./audio-lib.mjs";

const { write: raw } = createWriter("fx");
const write = (n, d, o) => raw(n + ".wav", d, { shape: 0.5, edge: 0.003, trim: 0.004, ...o });
const noise = (dur, seed) => { const N = createNoise(seed); return make(dur, () => N()); };
const band = (dur, seed, lo, hi) => biquad(biquad(biquad(noise(dur, seed), "hp", lo), "lp", hi), "lp", hi);
const shape = (a, f) => a.map((x, i) => x * f(i / SR));
const hit = (t, atk, tau) => Math.min(1, t / atk) * Math.exp(-t / tau);
// pitched body: a sine whose pitch falls quickly, like something soft being struck
const body = (dur, f0, f1, drop, tau, atk = 0.003) => { let p = 0; return make(dur, (t) => { p += (TAU * (f1 + (f0 - f1) * Math.exp(-t / drop))) / SR; return Math.sin(p) * hit(t, atk, tau); }); };

// ball struck by a boot: low thump + short leather "pock"
for (let k = 0; k < 6; k++) {
  const v = 1 + (k - 2.5) * 0.045;
  write(`kick${k}`, mix(body(0.3, 165 * v, 62 * v, 0.022, 0.07), gain(body(0.12, 420 * v, 260 * v, 0.02, 0.022), 0.4), gain(shape(band(0.08, 11 + k, 300, 1500), (t) => hit(t, 0.001, 0.014)), 0.55)), { peak: 0.8 });
}
// ball into the net: a soft cloth rustle
for (let k = 0; k < 4; k++) write(`net${k}`, shape(band(0.45, 31 + k * 7, 350, 1700 - k * 90), (t) => hit(t, 0.02, 0.1) * (0.75 + 0.25 * Math.sin(TAU * (17 + k * 2) * t))), { peak: 0.6 });
// keeper's gloves
for (let k = 0; k < 4; k++) write(`catch${k}`, mix(body(0.2, 210 + k * 12, 110, 0.018, 0.04), gain(shape(band(0.12, 61 + k, 250, 1300), (t) => hit(t, 0.002, 0.022)), 0.9)), { peak: 0.7 });
// goalpost: a muted, woody knock with a short low ring
for (let k = 0; k < 2; k++) write(`post${k}`, mix(...[[196, 1, 0.16], [392 * 1.01, 0.35, 0.09], [523, 0.16, 0.05]].map(([f, g, tau]) => make(0.6, (t) => g * Math.sin(TAU * f * (1 + k * 0.03) * t) * hit(t, 0.003, tau)))), { peak: 0.6 });
// falling onto a rug: body weight + cloth
for (let k = 0; k < 6; k++) {
  const v = 1 + (k - 2.5) * 0.06;
  write(`fall${k}`, mix(body(0.4, 110 * v, 48 * v, 0.03, 0.085, 0.006), gain(shape(band(0.25, 91 + k * 3, 200, 900), (t) => hit(t, 0.006, 0.05)), 1.3), gain(body(0.2, 260 * v, 150 * v, 0.02, 0.035), 0.5), gain(place(new Float32Array(Math.round(0.4 * SR)), body(0.2, 90 * v, 55, 0.02, 0.04, 0.005), 0.09 + k * 0.008), 0.35)), { peak: 0.8 });
}
// movement between shots: air, no hiss
for (let k = 0; k < 4; k++) {
  const d = 0.42 + k * 0.05;
  write(`move${k}`, fade(shape(band(d, 121 + k * 5, 140, 850 + k * 60), (t) => Math.sin(Math.PI * Math.min(1, t / d)) ** 2), 0.05, 0.12), { peak: 0.55 });
}
// the one big moment: deep, round, with a warm tail
write("hit", reverb(mix(body(0.9, 120, 40, 0.05, 0.26, 0.004), gain(shape(band(0.2, 151, 150, 900), (t) => hit(t, 0.003, 0.06)), 1.1), gain(body(0.4, 240, 130, 0.03, 0.09), 0.6)), 0.16, 1.1, 0.72, 900), { peak: 0.9 });
// mellow marimba, A minor pentatonic, rising: one note per point scored
[57, 60, 62, 64, 67, 69, 72, 74, 76, 79].forEach((m, k) => {
  const f = midi(m);
  write(`note${k}`, reverb(mix(make(0.7, (t) => Math.sin(TAU * f * t) * hit(t, 0.004, 0.2)), make(0.3, (t) => 0.22 * Math.sin(TAU * f * 3.93 * t) * hit(t, 0.002, 0.03)), make(0.5, (t) => 0.2 * Math.sin(TAU * f * 0.5 * t) * hit(t, 0.006, 0.16))), 0.12, 0.6, 0.66, 1600), { peak: 0.6 });
});
// a warm chord for the win or a tender moment
write("warm", reverb(mix(...[45, 57, 60, 64, 69].map((m, i) => place(new Float32Array(Math.round(2.2 * SR)), make(2, (t) => (i ? 0.5 : 0.8) * Math.sin(TAU * midi(m) * t) * hit(t, 0.012, 0.7)), i * 0.035))), 0.2, 1.4, 0.78, 1500), { peak: 0.7 });
// crowd: many voices breathing out "ohh", formant noise, no hiss
for (const [name, dur, rise, seed] of [["crowd", 3.2, 0.5, 201], ["crowd-small", 1.6, 0.25, 231]]) {
  const parts = [[260, 520, 1], [480, 900, 0.8], [850, 1350, 0.35]].map(([lo, hi, g], i) => gain(band(dur, seed + i * 9, lo, hi), g));
  write(name, shape(lowpass(mix(...parts), 1500), (t) => Math.min(1, t / rise) ** 1.5 * Math.exp(-Math.max(0, t - rise) / (dur * 0.34)) * (0.86 + 0.14 * Math.sin(TAU * 3.1 * t + Math.sin(t * 5)))), { peak: 0.6 });
}
// heartbeat, rounder than before
write("heart", mix(gain(body(0.2, 170, 110, 0.02, 0.035), 0.35), body(0.55, 74, 44, 0.03, 0.09, 0.008), gain(place(new Float32Array(Math.round(0.6 * SR)), body(0.3, 66, 40, 0.03, 0.08, 0.008), 0.2), 0.7)), { peak: 0.85 });
// tension under the last kick: a low swell that stops on the hit
write("swell", fade(make(2, (t) => { const u = t / 2; return u * u * (Math.sin(TAU * (55 + 12 * u) * t) + 0.45 * Math.sin(TAU * (82.4 + 18 * u) * t)); }), 0.05, 0.05), { peak: 0.6 });
// chain links, stone tiles, small ticks for the Trap room
for (let k = 0; k < 4; k++) {
  write(`chain${k}`, mix(...[720, 1080, 1430].map((f, i) => make(0.14, (t) => (0.6 / (i + 1)) * Math.sin(TAU * f * (1 + k * 0.05) * t) * hit(t, 0.002, 0.02 - i * 0.004))), body(0.1, 260, 170, 0.01, 0.02)), { peak: 0.5 });
  const r = createNoise(301 + k); let out = new Float32Array(Math.round(0.9 * SR));
  for (let j = 0; j < 9; j++) place(out, gain(shape(band(0.12, 311 + k * 20 + j, 160, 750 + 120 * (j % 4)), (t) => hit(t, 0.002, 0.03)), 0.35 + 0.6 * Math.abs(r())), 0.05 * j + 0.03 * Math.abs(r()));
  write(`stone${k}`, mix(gain(out, 1.6), gain(body(0.4, 130, 52, 0.03, 0.1), 0.5)), { peak: 0.7 });
}
for (let k = 0; k < 3; k++) write(`tick${k}`, mix(body(0.05, 520 + k * 30, 380, 0.006, 0.009, 0.001), gain(shape(band(0.03, 401 + k, 300, 1400), (t) => hit(t, 0.001, 0.005)), 0.4)), { peak: 0.5 });
