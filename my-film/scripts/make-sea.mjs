// Two soft water sounds for the quicksand Short: a slow surf bed and a small splash.  node scripts/make-sea.mjs -> public/fx/sea.wav, splash0-1.wav
import { SR, TAU, createNoise, createWriter, lowpass, make } from "./audio-lib.mjs";
const n = createNoise(7), { write } = createWriter("fx");
const D = 28;
write("sea.wav", lowpass(lowpass(make(D, (t) => n() * (0.35 + 0.4 * (0.5 + 0.5 * Math.sin(TAU * (3 / D) * t)) ** 2 + 0.25 * (0.5 + 0.5 * Math.sin(TAU * (5 / D) * t + 1)) ** 2) * Math.min(1, t / 0.3, (D - t) / 0.3)), 300), 480), { peak: 0.6 });
[0, 1].forEach((k) => write(`splash${k}.wav`, lowpass(make(0.7, (t) => n() * Math.exp(-t / 0.13) * Math.min(1, t / 0.02) * (0.7 + 0.3 * Math.sin(TAU * (9 + k * 4) * t))), 1100 - k * 250), { peak: 0.6 }));
