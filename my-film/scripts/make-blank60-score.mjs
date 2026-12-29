// Score of the one-minute cut "What If Shadows Could Fight?", written to the cut.  node scripts/make-blank60-score.mjs
// Five notes belong to the little shadow. They hide in the bass in the day, stop at the fire, and only finish when it takes your hand.
import fs from "node:fs";
import { scoreKit } from "./score-kit.mjs";
const D = JSON.parse(fs.readFileSync("src/films/blank60/film.json", "utf8")), K = scoreKit(D.total / 30 + 0.4, 77), { P, pad, prog, low, tune } = K;
const at = (k) => { const s = D.shots.find((q) => q.k === k); if (!s) throw new Error(k); return s.f / 30; }, END = D.total / 30;
const Am = [45, 52, 57, 60], F = [41, 53, 57, 60], Dm = [50, 57, 62, 65], E = [40, 52, 56, 59], C = [48, 55, 60, 64], G = [43, 55, 59, 62];
const THEME = [64, 67, 72, 71, 67], FULL = [64, 67, 72, 71, 67, 69, 72, 76];
// low walking pulse: root on the beat, fifth and octave between
const drive = (a, b, chs, beat, v) => { const n = Math.floor((b - a) / beat); for (let i = 0; i < n; i++) { const c = chs[Math.floor(i / 8) % chs.length], t = a + i * beat; P(t, [c[0], c[1], c[0] + 12, c[1]][i % 4], v * (i % 4 ? 0.7 : 1)); if (i % 8 === 0) low(t, 0.5); } };
let a = 0, b = at("firenight");
low(0, 0.95); prog(0, b, [Am, F], 0.55, 0.3); drive(0.04, b - 0.1, [Am, F], 0.3, 0.44);
// the plant: their tune, broken off when the gate falls
a = b; b = at("stand"); prog(a, b, [F, E], 0.6, 0.4); tune(THEME, a + 0.1, 3, 0.45, 0.34); low(at("gatefalls") + 0.4, 1);
a = b; b = at("noonrule"); prog(a, b, [Am, F], 0.6, 0.35); drive(a, b - 0.1, [Am, F], 0.32, 0.4);
a = b; b = at("bell"); prog(a, b, [Dm, E], 0.55, 0.4); drive(a, at("left"), [Dm, E], 0.36, 0.42); drive(at("left"), b - 0.2, [E], 0.3, 0.44);
a = at("bell") + 1.05; b = at("night"); low(a, 0.9); prog(a, b, [C, G], 0.85, 0.3); tune([72, 76, 79, 76], at("shrink") + 0.4, 4, 0.5, 0.36);
a = b; b = at("eyes"); prog(a, b, [Am, [33, 45, 51, 57]], 0.8, 0.8); for (let t = a + 0.5; t < b; t += 1.05) low(t, 0.55);
a = at("small"); b = at("again"); prog(a, b, [F, C, Am, G], 0.7, 1.2); tune(THEME, a + 0.4, 5, 0.85, 0.32); tune([64, 67, 72], at("two") + 0.1, 3, 0.6, 0.34);
a = b; b = at("giantface"); prog(a, b, [Am, F], 0.6, 0.6); low(a, 0.8); drive(a, b - 0.1, [Am, F], 0.36, 0.36);
a = b; b = at("letsgo"); prog(a, b, [C, G], 1.3, 0.5); low(a, 0.95); drive(a, b - 0.1, [C, G], 0.38, 0.44); tune([72, 76, 79, 84], a + 0.2, 4, 0.45, 0.42);
a = at("letsgo") - 0.1; prog(a, END + 1, [F, C, G, C], 0.95, 1.0); tune(FULL, a + 0.3, 8, 0.56, 0.38);
K.save("life", "blank60-score");
