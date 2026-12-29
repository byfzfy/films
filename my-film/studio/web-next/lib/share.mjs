// Two videos at the same time. This file decides who gets what: how many videos are made side by side, whose agent starts next, and who may use the graphics card.
// Rules: every video that wants an agent gets its fair part, what one does not need goes to the other. Only one heavy job is on the card at a time. The shortest one goes first, and a long drawing makes room for a much shorter job of the other video: it pauses the way the Pause button does, keeps every picture, and goes on by itself.
// When the PC gets short of memory, room on the card or the Claude plan, nothing new begins until there is room again. Nothing that runs is ended for that, and nothing is ever drawn smaller or checked less.
import { spawn } from "node:child_process"; import os from "node:os";
import { q, one, get, set, readJson, event, tell } from "./core.mjs"; import * as J from "./jobs.mjs"; import * as B from "./bench.mjs"; import * as L_ from "./pause.mjs";
const T = () => Date.now(), MIN = () => +(process.env.STUDIO_YIELD_MIN || 6 * 60e3), LEFT = () => +(process.env.STUDIO_YIELD_LEFT || 12 * 60e3), FRESH = +(process.env.STUDIO_WANT || 5000);
/** how many videos are made at the same time. One word in the settings brings the old way back: films:max = 1 */
export const most = () => { const n = +get("films:max", 2); return n >= 1 && n <= 3 ? Math.floor(n) : 2; };
// ---- the computer, measured every ten seconds while videos are made
let P = { at: 0, cpu: [], vram: null, gpu: null, ram: null }, was = null, looking = false;
const times = () => os.cpus().reduce((a, c) => { const t = Object.values(c.times).reduce((x, y) => x + y); return [a[0] + t - c.times.idle, a[1] + t]; }, [0, 0]);
const smi = () => new Promise((ok) => { let t = ""; const p = spawn("nvidia-smi", ["--query-gpu=utilization.gpu,memory.free", "--format=csv,noheader,nounits"], { windowsHide: true, timeout: 8000 }); p.stdout.on("data", (d) => (t += d)); p.on("error", () => ok([null, null])); p.on("close", () => { const L = t.trim().split("\n")[0].split(",").map(Number); ok(L.length === 2 && L.every(Number.isFinite) ? L : [null, null]); }); });
export async function look() {
  if (looking || T() - P.at < 9000) return; looking = true; try { const now = times(), cpu = was ? Math.round((100 * (now[0] - was[0])) / Math.max(1, now[1] - was[1])) : null; was = now; const mock = process.env.STUDIO_POWER ? readJson(process.env.STUDIO_POWER) : null, [gpu, vram] = mock ? [mock.gpu ?? 0, mock.vram ?? 7000] : await smi(), c = mock ? mock.cpu ?? 20 : cpu; P = { at: T(), cpu: [...P.cpu, c].filter((x) => x != null).slice(-6), gpu, vram, ram: B.memory() }; said(); } finally { looking = false; }
}
const avg = (L) => (L.length ? Math.round(L.reduce((a, b) => a + b, 0) / L.length) : null);
/** what is short right now, in plain words, or "" */
export function tight() {
  const ram = B.memory(), low = get("share:tight", null), more = low ? 1.5 : 0; // it must be clearly better again, so it does not switch on and off all the time
  if (ram < 3.5 + more) return `only ${ram} GB of memory are free`; if (P.cpu.length >= 4 && avg(P.cpu) >= 96 - (low ? 6 : 0)) return "the processor is fully busy"; return "";
}
/** written down once when it changes, not every second */
function said() { const now = tight(), old = get("share:tight", null); if (!!now === !!old) return; set("share:tight", now || null); if (q("select 1 from makes where state='running'").length) event({ kind: "job", area: "studio", title: now ? "The PC is short of room, so no more work starts at the same time" : "There is room again, more work can run at the same time", detail: now ? `${now[0].toUpperCase()}${now.slice(1)}. Everything that runs goes on.` : "" }); }
/** may a second video begin now? "" or the reason */
export function second() { const ram = B.memory(); return tight() || (ram < 5 ? `only ${ram} GB of memory are free` : ""); }
export const power = () => ({ cpu: avg(P.cpu), gpu: P.gpu, vram: P.vram, ram: P.ram ?? B.memory(), tight: tight(), at: P.at });
// ---- agents
/** programs and small helpers: they are no agent of the Claude plan */ const NONE = ["collect", "words", "voice", "arrange", "hear", "hear2", "data", "mix", "inspect", "preview", "look", "watch", "covers", "render", "check", "deliver", "nomusic"];
/** these agents look at many test pictures, so they need the graphics card too. The others only think and write */ const EYES = ["scenes", "correct", "critic"];
const agents = () => q(`select film,part from crew where state='run' and part not in (${NONE.map(() => "?")})`, ...NONE), wants = new Map(), served = new Map(), held = [], drawing = () => J.renders().some((r) => r.running);
export const running = () => agents().length;
/** more than one video is being made: then agents that only write may be added to the ones that need pictures */
const extra = (lim) => { if (lim.now < lim.max || +get("crewmax", 0) || q("select 1 from makes where state='running'").length < 2 || tight() || B.memory() < 7) return 0; const p = get("plan", null); return p && p.until > T() && p.used >= 0.7 ? 0 : 2; };
/** how many agents that need pictures fit at once. While a real drawing runs there is little room on the card for test pictures */
export const eyes = (lim) => (drawing() ? Math.min(lim.now, 3) : lim.now);
/** a place for one agent, or null. It is held until free() is called, so two videos can never take the same one */
export function seat(f, part, lim) {
  const R = [...agents(), ...held], n = (g) => R.filter((r) => r.film === g).length, k = EYES.includes(part), room = R.length < lim.now + extra(lim) && (!k || R.filter((r) => EYES.includes(r.part)).length < eyes(lim)), now = T(); wants.set(f, { at: now, part });
  if (!room) return null; for (const [g, w] of wants) { if (g === f || now - w.at > FRESH) continue; /* the other one cannot use this place anyway */ if (EYES.includes(w.part) && !k && R.filter((r) => EYES.includes(r.part)).length >= eyes(lim)) continue; const a = n(g) - n(f); if (a < 0 || (a === 0 && ((served.get(g) || 0) < (served.get(f) || 0) || ((served.get(g) || 0) === (served.get(f) || 0) && g < f)))) return null; }
  const h = { film: f, part }; held.push(h); wants.delete(f); served.set(f, now); return () => { const i = held.indexOf(h); if (i >= 0) held.splice(i, 1); };
}
// ---- the graphics card
/** without an earlier time: what such a step takes about, in milliseconds */ const USUAL = { voice: 6e5, inspect: 5e5, covers: 2e5, preview: 18e5, render: 72e5 }, line = new Map();
export const busy = () => drawing() || !!one("select 1 from jobs where state='running' and kind in ('render','voice','covers','inspect')");
/** a request keeps its place for a while: closing a long step can take longer than a few seconds, and on 2026-12-24 a voice of two minutes lost its place to a check of fifteen that way */ const STAYS = FRESH * 9;
/** the check of all scenes mostly counts and hardly draws (8 % of the card, 0.9 GB, measured 2026-12-24). A voice may be recorded next to it when the card and the memory have room */
const beside = () => { const R = q("select kind from jobs where state='running' and kind in ('render','voice','covers','inspect')"); return R.length > 0 && R.every((r) => r.kind === "inspect") && !drawing() && T() - P.at < 30e3 && P.vram >= 5500 && B.memory() >= 8 && !tight(); };
/** true = this step may use the card now. pause(film) lets the drawing of another video make room */
export function card(f, k, ms, pause) {
  const now = T(), est = ms || USUAL[k] || 6e5; line.set(f, { k, est, at: now }); if (k === "voice" && beside()) { line.delete(f); return true; } if (busy()) { if (room(f, k, est)) pause?.(line.get(f).from); return false; }
  for (const [g, x] of line) if (g !== f && now - x.at < STAYS && (one("select state from makes where film=?", g)?.state === "running" || get(`follow:${g}`, null)) && (x.est < est || (x.est === est && g < f))) return false; line.delete(f); return true;
}
/** does a drawing of another video make room for this job? Only when it still takes long and has run for a while since it began, so it is not cut into small pieces */
function room(f, k, est) {
  if (get("share:yield", true) === false) return false; const R = J.renders().filter((r) => r.running), r = R[0]; if (R.length !== 1 || r.film === f || r.stage !== "drawing" || !r.left) return false;
  const row = one("select id,note from crew where film=? and state='run' and part in ('preview','render')", r.film), left = r.left * 1000; if (!row || row.note || one("select state from makes where film=?", r.film)?.state !== "running") return false; if (T() - r.started < MIN() || left < LEFT() || est * 3 > left) return false; line.get(f).from = r.film; return true;
}
/** who has the card and who waits for it, for the page */
export function cardNow() { const r = J.renders().find((x) => x.running), j = r ? null : one("select film,kind from jobs where state='running' and kind in ('voice','covers','inspect') order by id limit 1"); return { by: r?.film || j?.film || null, for: r ? "render" : j?.kind || null, next: [...line].filter(([, x]) => T() - x.at < FRESH).sort((a, b) => a[1].est - b[1].est).map(([film, x]) => ({ film, step: x.k })) }; }
/** time the other video adds: its shorter heavy steps go first. heavy = [ms] that are left there */
export const adds = (mine, others) => { const long = Math.max(0, ...mine); return long ? others.filter((x) => x < long).reduce((a, b) => a + b, 0) : 0; };
// ---- files
/** what an agent of this film may never write: every other video that is being made, and the engine, the sets and the programs all films share. 118 runs of agents were read on 2026-12-24: none ever needed to */
const SHARED = ["studio/blender/*.py", "studio/blender/rooms/**", "studio/blender/base/**", "studio/blender/base-next/**", "studio/blender/blank/**", "studio/blender/stick/**", "studio/blender/blocky/**", "studio/blender/peek/**", "studio/render/**", "studio/tools/**", "studio/editor/**", "studio/voice/**", "studio/covers/**", "studio/sound/**", "src/studio/**", "scripts/**"];
export const closed = (f, code) => { const F = q("select film from makes where film<>? and prio>=0 and state in ('running','waiting','pausing','paused','stopping','stopped','failed','ready')", f).map((m) => m.film).slice(0, 40); return [...new Set([...SHARED, ...F.flatMap((g) => [`src/films/${g}/**`, `${code(g)}/**`])])].filter((p) => !p.startsWith(`${code(f)}/`)); };
/** files outside its own film that an agent changed all the same. Said to the person, never hidden */
export function strayed(f, files, code) { const own = [`src/films/${f}/`, `${code(f)}/`, `out/${f}`]; return files.map((p) => String(p).replaceAll("\\", "/").replace(/^.*\/my-film\//, "")).filter((p) => !/^[A-Za-z]:\//.test(p) && p !== "src/Root.tsx" && !own.some((o) => p.startsWith(o)) && /^(src|studio|scripts)\//.test(p)); }
export const held_ = () => held.length;
