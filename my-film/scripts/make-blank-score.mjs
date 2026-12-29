// Score of "What If You Had No Shadow?", written to the cut.  node scripts/make-blank-score.mjs
// Five notes belong to the little shadow. They hide in the bass in the day, stop at the fire, and only finish when it takes your hand.
import fs from "node:fs";
import { scoreKit } from "./score-kit.mjs";
import { SR, TAU, createWriter, make } from "./audio-lib.mjs";
const D = JSON.parse(fs.readFileSync("src/films/blank/film.json", "utf8")), K = scoreKit(D.total / 30 + 0.4, 77), { P, pad, prog, low, roll, tune } = K;
const at = (k) => { const s = D.shots.find((q) => q.k === k); if (!s) throw new Error(k); return s.f / 30; }, END = D.total / 30;
const Am = [45, 52, 57, 60], F = [41, 53, 57, 60], Dm = [50, 57, 62, 65], E = [40, 52, 56, 59], C = [48, 55, 60, 64], G = [43, 55, 59, 62];
const THEME = [64, 67, 72, 71, 67], FULL = [64, 67, 72, 71, 67, 69, 72, 76];
// low walking pulse: root on the beat, fifth and octave between
const drive = (a, b, chs, beat, v) => { const n = Math.floor((b - a) / beat); for (let i = 0; i < n; i++) { const c = chs[Math.floor(i / 8) % chs.length], t = a + i * beat; P(t, [c[0], c[1], c[0] + 12, c[1]][i % 4], v * (i % 4 ? 0.7 : 1)); if (i % 8 === 0) low(t, 0.5); } };
let a = 0, b = at("none");
low(0, 0.8); prog(0, b, [Am, F, Dm], 0.5, 0.3); drive(0.05, b - 0.1, [Am, F, Dm], 0.3, 0.42);
a = b; b = at("lamps"); pad(a, b - a, Dm, 0.4, 0.4); tune(THEME.map((x) => x - 12), a + 0.3, 5, 0.7, 0.3);
a = b; b = at("bump"); prog(a, b, [F, Am, Dm], 0.75, 0.9); tune(THEME, a + 0.5, 5, 0.75, 0.32); tune(THEME.slice(0, 3), at("once") + 0.6, 3, 0.9, 0.3);
a = b; b = at("clock"); prog(a, b, [Am, E], 0.4, 0.5); drive(a, at("stand") - 0.2, [Am, E], 0.4, 0.3); low(at("stand") + 0.1, 0.9); pad(at("stand"), 3, [33, 45, 52], 0.8, 0.5); drive(at("stupid"), b - 0.1, [Am, F], 0.36, 0.36);
a = b; b = at("hawaii"); pad(a, b - a, E, 0.6, 0.3); for (let t = a; t < b - 0.3; t += 0.5) P(t, 76, 0.2);
a = b; b = at("today"); prog(a, b, [F, C], 0.8, 0.6); for (let i = 0, t = a; t < b - 0.3; t += 0.42, i++) P(t, [65, 69, 72, 76, 72, 69][i % 6], 0.27);
a = b; b = at("bell"); prog(a, b, [Am, F, Dm, E], 0.55, 0.4); drive(a, at("left"), [Am, F, Dm, E], 0.38, 0.42); drive(at("left"), b - 0.25, [E], 0.3, 0.42);
a = at("bell") + 1.05; b = at("night"); low(a, 0.9); prog(a, b, [C, G, F, C], 0.9, 0.3); drive(at("swing"), b - 0.3, [C, G, F, C], 0.42, 0.34); tune([72, 76, 79, 76], at("shrink") + 0.4, 4, 0.5, 0.36);
a = b; b = at("eyes"); prog(a, b, [Am, [33, 45, 51, 57]], 0.8, 0.8); for (let t = a + 0.5; t < b; t += 1.05) low(t, 0.55);
a = at("small"); b = at("gatefalls"); prog(a, b, [F, C, Dm, Am], 0.7, 1.4); tune(THEME, a + 0.4, 5, 0.85, 0.32); tune(THEME, at("where") + 0.6, 4, 0.95, 0.3);
a = b; b = at("stood"); prog(a, b, [Dm, E], 0.7, 0.4); drive(a, a + 1.4, [Dm], 0.36, 0.4); low(a + 1.45, 1); tune([64, 62, 60, 59], a + 2.4, 4, 0.9, 0.3);
a = b; b = at("ivy"); prog(a, b, [F, C], 0.9, 1.0); tune(THEME, a + 0.4, 5, 0.8, 0.36);
a = b; b = at("again"); pad(a, b - a, Dm, 0.45, 0.9); P(a + 0.9, 76, 0.26);
a = b; b = at("grow"); prog(a, b, [Am, F], 0.6, 0.6); drive(a, b - 0.1, [Am, F], 0.36, 0.34);
a = b; b = at("whatareyou"); prog(a, b, [C, G], 1.3, 0.8); low(a + 0.3, 0.9); drive(a, b - 0.1, [C, G], 0.38, 0.42); tune([72, 76, 79, 84], a + 0.5, 4, 0.55, 0.42);
a = at("letsgo") - 0.2; prog(a, END + 1, [F, C, G, C], 0.95, 1.2); tune(FULL, a + 0.5, 8, 0.82, 0.38); roll(at("busy") + 1.6, [60, 64, 67, 72, 76], 0.3);
K.save("life", "blank-score");
// the noon bell: a struck bronze tone, two strokes
const { write } = createWriter("life"), bell = (t) => t < 0 ? 0 : [[0.5, 0.5, 0.5], [1, 1, 0.8], [1.19, 0.7, 1.1], [1.5, 0.4, 1.4], [2, 0.55, 1.6], [2.74, 0.25, 2.6], [3.76, 0.14, 4]].reduce((s, [r, v, d]) => s + v * Math.sin(TAU * 220 * r * t) * Math.exp(-t * d), 0) * Math.min(1, t / 0.003);
write("bell-noon.wav", make(4, (t) => (bell(t) + 0.7 * bell(t - 1.3)) * Math.min(1, (4 - t) / 0.8)), { peak: 0.8, shape: 0.6 });
