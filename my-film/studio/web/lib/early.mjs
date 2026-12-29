// Finished scenes are drawn in final quality while others are still being animated (studio/render/render.py --early). One quiet worker: it stands still when the animators draw test pictures, and ends when a voice or a real render begins.
// The final render finds these pictures and draws only the rest. When a scene is changed later, its fingerprint changes and its pictures are simply drawn again: nothing old can get into the film.
import { spawn } from "node:child_process"; import { createHash } from "node:crypto"; import fs from "node:fs"; import os from "node:os";
import { ROOT, CACHE, q, one, get, set, readJson, atomic, alive, tell } from "./core.mjs"; import * as J from "./jobs.mjs"; import * as V from "./live.mjs"; import * as B from "./bench.mjs";
const stat = (p) => { try { return fs.statSync(p); } catch { return null; } }, ENGINE = process.env.STUDIO_RENDER || "studio/render/render.py", MOCK = process.env.STUDIO_EARLY_CMD || null, home = (f) => `${CACHE}/${f}`;
let known = null; /** an older render program without this mode is never asked for it */ const can = () => { if (MOCK) return true; const p = `${ROOT}/${ENGINE}`, t = stat(p)?.mtimeMs || 0; if (known?.t !== t) known = { t, ok: !!t && fs.readFileSync(p, "utf8").includes('"--early"') }; return known.ok; };
const now = (f) => { const S = readJson(`${home(f)}/early-status.json`); return S && !S.end && alive(S.pid) ? S : null; };
/** steps that write the code of scenes or places: what is drawn next to them would be out of date at once */ const WRITES = ["join", "fix", "correct"];
/** scenes that are finished and part of the film */
export function finished(f) { const S = get(`batches:${f}:scenes`, null); if (!S) return []; const all = (readJson(`${ROOT}/src/films/${f}/storyboard.json`)?.scenes || []).map((x) => x.k), ok = new Set(S.batches.filter((b) => b.state === "done").flatMap((b) => b.scenes)); return all.filter((k) => ok.has(k)); }
const heavy = () => J.renders().some((r) => r.running) || !!one("select 1 from jobs where state='running' and kind in ('render','voice','covers','inspect')");
const sig = (f, K) => createHash("sha1").update(`${V.codeAt(f)}|${K.join()}`).digest("hex").slice(0, 14), tried = new Map(); let child = null;
export const pause = (f) => atomic(`${home(f)}/early-control.json`, JSON.stringify({ do: "pause" }));
/** called every ten seconds */
export function tick() {
  const F = q("select film,until from makes where state='running'").filter((m) => ["finish", "approve"].includes(m.until || "finish")), busy = heavy();
  for (const m of F) if (now(m.film)) { if (busy || get("early", true) === false || writing(m.film)) pause(m.film); return "drawing"; }
  if (child || busy || get("early", true) === false || !can()) return ""; if (!MOCK && (os.freemem() < 6 * 2 ** 30 || (B.vramFree() ?? 9999) < 2600)) return "no room";
  for (const m of F) { const f = m.film, K = finished(f); if (!K.length || writing(f) || Date.now() - V.codeAt(f) < 20e3) continue; const s = sig(f, K), t = tried.get(f); if (get(`early:${f}`) === s || (t && t.s === s && Date.now() - t.at < 60e3)) continue; begin(f, K, s); return "began"; }
  return "";
}
const writing = (f) => !!one(`select 1 from crew where film=? and state='run' and part in (${WRITES.map(() => "?").join()})`, f, ...WRITES);
function begin(f, K, s) {
  fs.mkdirSync(home(f), { recursive: true }); tried.set(f, { s, at: Date.now() }); const log = fs.openSync(`${home(f)}/early.log`, "w"), p = MOCK ? spawn(process.execPath, ["--no-warnings", MOCK, f, K.join(",")], { cwd: ROOT, windowsHide: true, stdio: ["ignore", log, log] }) : spawn("python", ["-X", "utf8", ENGINE, f, "production", "--early", "--shots", K.join(",")], { cwd: ROOT, windowsHide: true, detached: true, stdio: ["ignore", log, log], env: { ...process.env, STUDIO_SOURCE: "website, early" } }); fs.closeSync(log); p.unref(); child = p;
  p.on("error", () => (child = null)); p.on("close", (c) => { child = null; if (c === 0) set(`early:${f}`, s); else if (c !== 75 && c !== 76) { set(`early:${f}`, s); set(`earlyfail:${f}`, { at: Date.now(), why: fs.readFileSync(`${home(f)}/early.log`, "utf8").trim().split("\n").slice(-3).join(" ").slice(-400) }); } /* 75: it made room and goes on later */ tell("make", { film: f }); });
}
/** for the live page: how many final pictures exist already. Counted on disk */
const seen = new Map(); export function state(f) { const P = readJson(`${home(f)}/early-plan.json`); if (!P) return null; const S = now(f), c = seen.get(f); if (c && Date.now() - c.t < 4000) return { ...c.o, on: !!S, rest: S?.stage === "making room" }; let n = 0; for (const x of P.shots) { let L = []; try { L = fs.readdirSync(x.dir); } catch { /* not begun */ } n += Math.min(x.n, L.filter((y) => /^\d{5}\.jpg$/.test(y)).length); } const o = { drawn: n, total: P.total }; seen.set(f, { t: Date.now(), o }); return { ...o, on: !!S, rest: S?.stage === "making room" }; }
