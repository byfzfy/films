// Gemini listens to the best takes of every line and says which one is acted best.  node studio/voice/cast_listen.mjs <film> [line,line]
// Four takes per line (two of each way of recording, the ones most like the character). Answers in D:/studio/voice/<film>/listen/<line>.json. Claude cannot hear: this is the only listener.
import { spawn } from "node:child_process"; import { existsSync, mkdirSync, readFileSync } from "node:fs";
const [film, only] = process.argv.slice(2), D = `D:/studio/voice/${film}`, S = JSON.parse(readFileSync(`src/films/${film}/script.json`)), R = JSON.parse(readFileSync(`${D}/takes.json`)); mkdirSync(`${D}/listen`, { recursive: true });
const L = S.segments.filter((g) => g.who !== "narrator" && (only ? only.split(",").includes(g.id) : !existsSync(`${D}/listen/${g.id}.json`)));
const one = (g) => new Promise((ok) => {
  const T = Object.entries(R).filter(([, r]) => r.line === g.id && !(r.wer > 0.01)), top = (k) => T.filter(([f]) => f.includes(`-${k}`)).sort((a, b) => (b[1].like ?? 0) - (a[1].like ?? 0)).slice(0, 2).map(([f]) => `${D}/${f}`);
  const ASK = `They are takes of one line in ${S.about || "a family-friendly cartoon comedy"}. The character is ${{ mommy: "a tired, warm rabbit mother", tater: "a six year old bunny boy who is completely serious", crumb: "a tiny proud hamster who runs a restaurant" }[g.who] || S.cast_notes?.[g.who] || g.who}. The line: "${g.lines.join(" ")}". How it should be played: ${g.act} Judge which take plays exactly that, sounds like a real person acting, and has the best comic timing. Punish robotic sound, loud breaths, wrong emphasis and strange endings.`;
  const p = spawn(process.execPath, ["studio/tools/listen.mjs", `${D}/listen/${g.id}.json`, "1", ...top("d"), ...top("c")], { windowsHide: true, env: { ...process.env, ASK, FILM: film } }); let o = ""; p.stdout.on("data", (d) => (o += d)); p.on("close", () => { console.log(`== ${g.id} ${g.lines.join(" ")}\n${o}`); ok(); });
});
await Promise.all([0, 1, 2].map(async () => { while (L.length) await one(L.shift()); }));
