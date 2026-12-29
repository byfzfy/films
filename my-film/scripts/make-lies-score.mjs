// Original score for "What If Every Lie Made You One Year Older?", written to the film's timeline.
//   node scripts/make-lies-score.mjs  ->  public/life/lies-score-L/-R.wav (ffmpeg joins them)
// The idea: every lie is one low D under a rising step. The lullaby (LULL) is Mia's; it is only complete once he tells the truth.
import fs from "node:fs";
import { scoreKit } from "./score-kit.mjs";
const T = JSON.parse(fs.readFileSync("src/films/lies/timeline.json", "utf8")), AG = JSON.parse(fs.readFileSync("src/films/lies/ages.json", "utf8"));
const at = (id, k = 0) => { const l = T.lines.find((x) => x.id === id); return (l.from + l.dur * k) / 30; };
const K = scoreKit(T.total / 30 + 1, 17), { P, pad, prog, low, roll, tune } = K;
const LULL = [65, 69, 72, 70, 69, 65, 67, 65], Dm = [50, 57, 62, 65], Bb = [46, 53, 58, 62], F = [41, 53, 57, 60], C = [48, 52, 55, 60], Gm = [43, 55, 58, 62], A = [45, 52, 57, 61], Fh = [53, 57, 60, 65];
const walk = (t0, t1, chs, beat, v) => { const n = Math.floor((t1 - t0) / beat), per = Math.max(1, Math.round(n / chs.length)); for (let i = 0; i < n; i++) { const c = chs[Math.min(chs.length - 1, Math.floor(i / per)) % chs.length], k = i % 4; if (k === 0) P(t0 + i * beat, c[0], v * 1.1); else if (k === 2) { P(t0 + i * beat, c[2] + 12, v * 0.8); P(t0 + i * beat + 0.012, c[3] + 12, v * 0.75); } else if (k === 3 && i % 8 === 7) P(t0 + i * beat, c[1] + 24, v * 0.7); } };
low(0.05, 0.8); prog(0, at("n105"), [Dm, Bb, Gm, A], 0.95, 0.9); tune(LULL, at("n102", 0.45), 3, 0.7, 0.3); low(at("n104"), 0.5);
prog(at("n105"), at("n111"), [F, C, Bb, F], 0.34, 1.8); walk(at("n105") + 0.2, at("n111") - 0.4, [F, Bb, C, F, Bb, F], 0.42, 0.3); tune(LULL, at("n105") + 0.4, 5, 0.6, 0.32); roll(at("b108", 0.1), [65, 69, 72], 0.26); P(at("n109", 0.55), 58, 0.3); P(at("n109", 0.75), 53, 0.3);
low(at("n111", 0.12), 0.7); prog(at("n111"), at("n119"), [Dm, Gm, Bb, C], 0.4, 1.8); walk(at("b112"), at("n119"), [Dm, Bb, Gm, C, F, C], 0.42, 0.26);
prog(at("n119"), at("n126"), [F, Bb, C, F], 0.5, 1.2); walk(at("n119") + 0.1, at("n126") - 0.3, [F, F, Bb, C, F, Bb, C, F], 0.38, 0.34); tune([65, 69, 72, 77], at("n123") + 0.2, 4, 0.5, 0.36); roll(at("n123", 0.75), [53, 65, 72], 0.32);
AG.forEach(([l, a, , x, y], i) => { if (x !== y && y > x && y < 23) P(at(l, a), [62, 64, 65, 67, 69, 70, 72, 74, 76][i % 9], 0.36); }); // every early lie climbs one step
prog(at("n126"), at("n137"), [Dm, Bb, Gm, A, Dm, Bb, Gm, A], 0.7, 1.8); [0, 0.25, 0.5, 0.75].forEach((k) => low(at("n134", k), 0.3 + k * 0.4)); roll(at("n135", 0.1), [50, 57, 62], 0.26); roll(at("n136", 0.1), [46, 58, 62], 0.24); walk(at("b127"), at("n134"), [Dm, Dm, Gm, A], 0.42, 0.24);
prog(at("n137"), at("n143"), [Dm, F, Bb, F], 0.55, 2.4); P(at("n137", 0.1), 62, 0.26); P(at("n137", 0.6), 57, 0.26); tune(LULL, at("b138") + 0.3, 4, 0.75, 0.28); tune(LULL, at("n140") + 0.3, 3, 0.8, 0.3);
prog(at("n143"), at("n147"), [Gm, Dm, Bb, A], 0.75, 1.6); low(at("n144"), 0.9); P(at("n144", 0.3), 57, 0.34); P(at("n145", 0.5), 65, 0.24);
low(at("n147"), 1); low(at("n147", 0.35), 0.8); low(at("n147", 0.7), 1); prog(at("n147"), at("n149"), [Dm, A], 1.35, 0.5); [0.05, 0.17, 0.29, 0.41, 0.53, 0.65].forEach((k, i) => P(at("n147", k), 62 + [0, 3, 5, 7, 10, 12][i], 0.34));
prog(at("n149"), at("b151"), [Dm, Bb, Gm, A], 1.15, 0.8); for (let t = at("n149"), k = 0; t < at("n150", 0.8); t += 1.35, k++) low(t, k % 2 ? 0.3 : 0.46);
prog(at("b151"), at("n154"), [Bb, Gm, Dm, A], 0.5, 2.2); tune(LULL, at("b151") + 0.3, 2, 0.8, 0.28); [["n152", 0.35, 57], ["n152", 0.7, 62], ["n153", 0.5, 53]].forEach(([l, k, m]) => P(at(l, k), m, 0.26));
prog(at("n154"), at("n156"), [Bb, F], 0.7, 2); tune(LULL, at("n154", 0.45), 3, 0.8, 0.32);
prog(at("n156"), at("b161"), [F, C, Dm, Bb, F, C], 1.1, 1.0); tune(LULL, at("n156", 0.4), 6, 0.55, 0.38); tune([72, 74, 77, 76, 72], at("n157", 0.2), 5, 0.6, 0.34); roll(at("n160") + 0.1, [53, 65, 69, 72], 0.32);
prog(at("b161"), at("n165"), [Bb, C, Dm, F], 0.75, 1.8); tune(LULL, at("b163") + 0.5, 8, 0.66, 0.4);
prog(at("n165"), at("b170"), [Bb, F, C, F], 0.8, 1.5); roll(at("n168") + 0.1, [53, 60, 65], 0.32); roll(at("b169") + 0.2, [65, 69, 72, 77], 0.3);
prog(at("b170"), at("n172", 0.5), [Bb, C], 0.55, 2); P(at("b171") + 0.4, 69, 0.28); // the wait: nothing but one held chord, then the answer
pad(at("n173"), 4, Fh, 0.9, 0.9); P(at("n173") + 0.5, 65, 0.42); P(at("n173") + 1.3, 72, 0.36); P(at("n173") + 2.1, 77, 0.3);
K.save("life", "lies-score");
