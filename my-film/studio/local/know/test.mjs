// 20 real questions with the file that should answer them: how often is it in the first 5? Also card checks, speed and word-only fallback.
import { find } from "./find.mjs"; import { json, open, HERE } from "./lib.mjs"; import { checkCards } from "./cards_check.mjs"; import { spawnSync } from "node:child_process";
const Q = json(`${HERE}/questions.json`);
let failed = 0; const ok = (c, m) => { if (!c) { failed++; console.log(`FAIL ${m}`); } };
async function run(words) {
  let hit = 0, first = 0, strict = 0, mode = ""; const miss = [], strictMiss = [], times = [], got = [];
  for (const q of Q) {
    const t = Date.now(), r = await find(q.q, { n: 5, step: q.step, style: q.style, kind: q.kind, words }); times.push(Date.now() - t); mode = r.mode;
    const at = r.results.findIndex((d) => q.expect.some((e) => d.source.toLowerCase().includes(e.toLowerCase())));
    if (at >= 0) hit++; else miss.push(q.q); if (at === 0) first++;
    if (r.results.some((d) => q.best.split("|").some((e) => d.source.toLowerCase().includes(e.toLowerCase())))) strict++; else strictMiss.push(q.best);
    got.push(`${at < 0 ? "-" : at + 1} ${q.q.slice(0, 40)} | ${at < 0 ? "" : r.results[at].source.replace(/^(studio|src|\.claude)\//, "")}`);
  }
  return { mode, inFirst5: `${hit}/${Q.length}`, first: `${first}/${Q.length}`, strictFirst5: `${strict}/${Q.length}`, slowestMs: Math.max(...times), middleMs: times.sort((a, b) => a - b)[times.length >> 1], miss, strictMiss, got };
}
const both = await run(false), words = await run(true);
if (process.argv.includes("--show")) console.log(both.got.join("\n"));
delete both.got; delete words.got;
console.log("words and meaning", JSON.stringify(both)); console.log("words only      ", JSON.stringify(words));
ok(both.mode === "words and meaning", "meaning search is off: is Ollama running?");
ok(+both.inFirst5.split("/")[0] >= 16, "fewer than 16 of 20 with words and meaning"); ok(+words.inFirst5.split("/")[0] >= 14, "fewer than 14 of 20 with words only"); ok(both.slowestMs < 2000, "a search took 2 s or more");
// one command line call, cold, and one with Ollama not there
const call = (env, ...a) => { const t = Date.now(), r = spawnSync("node", [`${HERE}/find.mjs`, ...a], { encoding: "utf8", env: { ...process.env, ...env } }); return { ms: Date.now() - t, out: JSON.parse(r.stdout || "null"), err: r.stderr }; };
const cold = call({}, "someone climbs, close camera, at night", "--kind", "scene", "--n", "3");
const off = call({ STUDIO_OLLAMA: "http://127.0.0.1:9" }, "someone climbs at night", "--kind", "scene");
const fits = (t) => /climb/i.test(t) && t.includes("(at night") && /close-up|medium close/.test(t);
const db = open(), there = db.prepare("SELECT body FROM docs WHERE kind='scene'").all().filter((r) => fits(r.body)).length; db.close();
ok(!there || cold.out?.some((x) => fits(x.text)), `${there} scenes are climbing, close and at night, but none came back`); console.log(`scenes that are climb + close + night: ${there}`);
ok(cold.out?.length === 3 && cold.out.every((x) => x.text.includes("CODE (")), "three scene examples with code");
ok(cold.out.reduce((s, x) => s + x.text.length, 0) <= 6000, "--max is not kept");
ok(off.out?.length > 0 && /word search only/.test(off.err), "without Ollama it must still answer and say so");
const bad = call({}, "x", "--step", "nonsense"); ok(Array.isArray(bad.out) && !bad.out.length && /--step must be/.test(bad.err), "a wrong option gives a clear error and []");
console.log(`command line: ${cold.ms} ms, without Ollama ${off.ms} ms; examples: ${cold.out?.map((x) => x.source.split("blender/")[1]).join(", ")}`);
const c = checkCards(); ok(!c.bad.length, `cards: ${c.bad.join("; ")}`); console.log(`cards: ${c.cards}, longest ${Math.max(...Object.values(c.words))} words`);
console.log(failed ? `${failed} checks FAILED` : "all checks passed"); process.exit(failed ? 1 : 0);
