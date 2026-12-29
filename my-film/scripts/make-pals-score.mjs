// Scores for the friend Shorts, written to each cut.  node scripts/make-pals-score.mjs <lunch|note|bday>
// Fake friend: a dry, bouncy minor walk. Real friend: the same five notes in major, warm and slow. Your own moment: almost nothing, then the full tune.
import fs from "node:fs";
import { scoreKit } from "./score-kit.mjs";
const film = process.argv[2], D = JSON.parse(fs.readFileSync(`src/films/pals/${film}.json`, "utf8")), K = scoreKit(D.total / 30 + 0.6, { lunch: 21, note: 33, bday: 45 }[film]), { P, pad, prog, low, roll, tune } = K, up = { lunch: 0, note: 2, bday: -3 }[film], m = (a) => a.map((x) => x + up);
const Am = m([45, 52, 57, 60]), Dm = m([50, 57, 62, 65]), E = m([40, 52, 56, 59]), F = m([41, 53, 57, 60]), C = m([48, 55, 60, 64]), G = m([43, 55, 59, 62]), REAL = m([64, 67, 72, 71, 67, 69, 72]), FAKE = m([64, 63, 64, 60, 57]);
const bounce = (a, b, chs, beat, v) => { const n = Math.floor((b - a) / beat); for (let i = 0; i < n; i++) { const c = chs[Math.floor(i / 4) % chs.length]; if (i % 2 === 0) P(a + i * beat, c[0], v); else { P(a + i * beat, c[2] + 12, v * 0.7); P(a + i * beat + 0.01, c[3] + 12, v * 0.62); } } };
D.shots.forEach((s, i) => {
  const a = s.f / 30, b = (s.f + s.d) / 30, last = i === D.shots.length - 1, sad = film === "bday" && (i === 1 || i === 2);
  if (sad) { prog(a, b, [Am, F], 0.6, 1.2); tune(m([64, 60, 62, 57]), a + 0.6, 4, 0.95, 0.32); }
  else if (s.label === "F") { low(a, 0.55); prog(a, b, [Am, Dm], 0.35, 0.5); bounce(a + 0.1, b - 0.1, [Am, Dm, Am, E], film === "bday" && i === 0 ? 0.27 : 0.33, 0.36); if (!last) tune(FAKE, a + 0.35, 5, 0.33, 0.3); }
  else if (s.label === "R") { prog(a, b, last ? [F, C] : [F, C, G], 0.95, 0.7); tune(REAL, a + 0.4, last ? 7 : 6, 0.5, 0.4); roll(b - 0.9, C.slice(1), 0.28); }
  else { low(a, 0.6); pad(a, 3.2, Am, 0.5, 0.8); [1.6, 2.4].forEach((t) => P(a + t, m([57])[0], 0.3)); prog(a + 3.4, b, [F, C], 1.05, 0.8); tune(REAL, a + 3.8, 7, 0.46, 0.42); }
});
K.save("life", `pal-${film}-score`);
