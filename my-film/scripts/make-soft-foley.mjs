// Soft action sounds, nothing above about 2.5 kHz.  node scripts/make-soft-foley.mjs -> public/fx/{bubble0-3,snow0-3,dribble,ignite,puff,ping,paper}.wav
import { SR, TAU, createNoise, createWriter, lowpass, highpass, make } from "./audio-lib.mjs";
const n = createNoise(23), { write } = createWriter("fx");
const tone = (dur, f0, f1, dec) => { let p = 0; return make(dur, (t) => { p += (TAU * (f0 + (f1 - f0) * (t / dur))) / SR; return Math.sin(p) * Math.exp(-t / dec) * Math.min(1, t / 0.008); }); };
const add = (a, b, at) => { const o = Math.round(at * SR), r = Float32Array.from({ length: Math.max(a.length, o + b.length) }, (_, i) => (a[i] ?? 0) + (i >= o ? b[i - o] ?? 0 : 0)); return r; };
[[170, 330], [210, 420], [140, 290], [240, 470]].forEach(([a, b], k) => write(`bubble${k}.wav`, add(add(tone(0.16, a, b, 0.07), tone(0.13, a * 1.2, b * 1.25, 0.05), 0.11 + k * 0.02), tone(0.1, a * 0.9, b * 1.1, 0.04).map((x) => x * 0.6), 0.25), { peak: 0.6 }));
[0, 1, 2, 3].forEach((k) => write(`snow${k}.wav`, lowpass(highpass(make(0.24, (t) => n() * (0.6 + 0.4 * Math.sin(TAU * (34 + k * 5) * t)) * Math.min(1, t / 0.05) * Math.exp(-Math.max(0, t - 0.06) / 0.05)), 250), 1500), { peak: 0.5 }));
write("dribble.wav", lowpass(add(tone(0.2, 130, 70, 0.05), tone(0.2, 120, 66, 0.045).map((x) => x * 0.8), 0.34), 700), { peak: 0.6 });
write("ignite.wav", lowpass(make(0.6, (t) => n() * Math.min(1, t / 0.09) * Math.exp(-Math.max(0, t - 0.09) / 0.12)), 900), { peak: 0.5 });
write("puff.wav", lowpass(make(0.55, (t) => n() * Math.min(1, t / 0.06) * Math.exp(-Math.max(0, t - 0.1) / 0.1)), 1300), { peak: 0.5 });
write("ping.wav", add(tone(0.5, 784, 784, 0.12), tone(0.6, 1046, 1046, 0.16), 0.11), { peak: 0.45 });
write("paper.wav", lowpass(highpass(make(0.4, (t) => n() * (0.3 + 0.7 * Math.abs(Math.sin(TAU * 7 * t))) * Math.min(1, t / 0.03) * Math.exp(-t / 0.16)), 400), 2200), { peak: 0.4 });
