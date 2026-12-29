// The vision model WITHOUT measurements: does it see planted faults, and does its score tell good from damaged?
// STUDIO_EYES=qwen3.5:9b node studio/local/senses/tests/model_only.mjs      (run tests/run.py first)
import { see, close, setDeadline, MODEL, used } from "../vlm.mjs"; import { spawnSync } from "node:child_process"; import fs from "node:fs";
const O = process.env.SENSES_TESTS || "C:/Users/gabri/studio-cache/senses-tests"; setDeadline(Date.now() + 2400e3);
const frame = (n) => { const f = `${O}/mo_${n}.jpg`; spawnSync("ffmpeg", ["-v", "error", "-y", ...(n.startsWith("good") ? ["-ss", "2"] : []), "-i", `${O}/${n.length === 1 ? `${n}.png` : `${n}.mp4`}`, "-frames:v", "1", "-vf", "scale=-2:768", f]); return f; };
const still = (n, ss) => { const f = `${O}/mo_${n}_${ss}.jpg`; spawnSync("ffmpeg", ["-v", "error", "-y", "-ss", String(ss), "-i", `${O}/${n}`, "-frames:v", "1", "-vf", "scale=-2:768", f]); return f; };
const Q = "This is one frame of a cartoon. Is something technically broken in it: a missing texture in pure pink, a black picture, text too small to read on a phone? Ordinary large captions and the art style are not faults. Say what, then score the technical quality 1-10.";
const S = { type: "object", properties: { what: { type: "string" }, broken: { type: "boolean" }, score: { type: "integer", minimum: 1, maximum: 10 } }, required: ["what", "broken", "score"] };
const CASES = [["magenta", true, `${O}/m.png`], ["black", true, `${O}/k.png`], ["tiny text", true, `${O}/t.png`], ...[0, 1, 2, 3, 4, 5].map((i) => [`good${i}`, false, still(`good${i}.mp4`, 2)]), ["magenta2", true, still("magenta.mp4", 3)], ["tiny2", true, still("tiny.mp4", 3.6)], ["empty", true, still("empty.mp4", 3.3)]];
let right = 0; const sec = [], score = { true: [], false: [] };
for (const [n, bad, f] of CASES) { const t = Date.now(), j = await see(Q, [f], S, { seed: 1, temp: 0.1 }); sec.push((Date.now() - t) / 1000); right += j.broken === bad; score[bad].push(j.score); console.log(j.broken === bad ? "ok  " : "MISS", n, j.broken, j.score, j.what.slice(0, 90)); }
await close(); const avg = (a) => (a.reduce((x, y) => x + y, 0) / a.length).toFixed(1);
console.log(`${used || MODEL}: ${right} of ${CASES.length} right; mean score good ${avg(score.false)}, damaged ${avg(score.true)}; first ${sec[0].toFixed(0)} s, then ${avg(sec.slice(1))} s a picture`);
