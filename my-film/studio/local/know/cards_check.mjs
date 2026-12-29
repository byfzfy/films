// Every card: at most 700 words, every rule line has a source, every named file, lesson and CLAUDE.md section exists.
import fs from "node:fs"; import { ROOT, HERE, json, read } from "./lib.mjs";
export function checkCards() {
  const ids = new Set(json(`${ROOT}/studio/knowledge/lessons.json`, { lessons: [] }).lessons.map((l) => l.id)), rules = read(`${ROOT}/CLAUDE.md`) || "", bad = [], words = {};
  for (const f of fs.readdirSync(`${HERE}/skillcards`)) {
    const t = read(`${HERE}/skillcards/${f}`); words[f] = t.split(/\s+/).filter(Boolean).length;
    if (words[f] > 700) bad.push(`${f}: ${words[f]} words`);
    for (const [, s] of t.matchAll(/\[([^\]]+)\]/g)) {
      if (s.startsWith("lesson:")) { if (!ids.has(s.slice(7))) bad.push(`${f}: no lesson ${s.slice(7)}`); continue; }
      const [file, sec] = s.split(" §"); if (/[\/.]/.test(file)) { if (!fs.existsSync(`${ROOT}/${file}`)) bad.push(`${f}: no file ${file}`); }
      if (sec && !new RegExp(`^## ${sec}\\.`, "m").test(rules)) bad.push(`${f}: no section ${s}`);
    }
    // bullets need a source on the line (or on the line that closes their list)
    const L = t.split("\n"); L.forEach((l, i) => { if (/^(- |\d\. )/.test(l) && !/\[[^\]]+\]\s*$/.test(l)) { const end = L.slice(i + 1).find((x) => !/^(- |\d\. )/.test(x)); if (!/^\[[^\]]+\]/.test(end || "")) bad.push(`${f}:${i + 1} no source`); } });
  }
  return { cards: Object.keys(words).length, words, bad };
}
if (process.argv[1]?.replace(/\\/g, "/").endsWith("/cards_check.mjs")) { const r = checkCards(); console.log(JSON.stringify(r)); process.exit(r.bad.length ? 1 : 0); }
