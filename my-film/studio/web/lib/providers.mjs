// Who does the thinking. One place knows every AI of the studio, sees when one cannot work (limit reached, signed out, not there, silent), and says who takes the next step.
//   Outside: Claude Pro (desktop app), ChatGPT (Codex), Claude models and Gemini through Antigravity, the Claude command line. On this PC: the local AI.
// Rules: a change of provider happens only between two steps, is written down where everybody sees it, and never loses a file. Nothing here signs in, buys anything or gets around a limit: a provider that says no is left alone until its time is over.
// The local AI works only after the person pressed "Activate Local AI", and that is only possible while no outside provider can work.
import fs from "node:fs"; import path from "node:path"; import { spawn, execFile } from "node:child_process"; import { fileURLToPath } from "node:url";
import { ROOT, HOME, CACHE, q, one, get, set, event, tell, alive, readJson, Bad } from "./core.mjs"; import * as J from "./jobs.mjs"; import * as DT from "./desktop.mjs"; import * as CX from "./codex.mjs"; import * as AG from "./antigravity.mjs"; import * as L_ from "./pause.mjs"; import { models, nativeId, isDesktop, CHATGPT, LOCAL, defaultEngine } from "./engines.mjs";
const T = () => Date.now(), MIN = 60e3, clock = (t) => new Date(t).toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit" }), GRACE = +(process.env.STUDIO_GRACE || 6 * MIN);
export const LIST = [
  { id: "claude", name: "Claude Pro", how: "Claude desktop app", engine: "code:desktop" },
  { id: "chatgpt", name: "ChatGPT", how: "Codex", engine: CHATGPT },
  { id: "antigravity", name: "Antigravity", how: "Claude models through Antigravity", engine: "claude-opus-5-5-high" },
  { id: "gemini", name: "Gemini", how: "Gemini models through Antigravity", engine: "gemini-4-neon-high" },
  { id: "claudecli", name: "Claude command line", how: "claude, in a terminal", engine: "code:claude-opus-5-6" },
];
const P = Object.fromEntries(LIST.map((p) => [p.id, p])), order = () => { const o = get("providers:order", []); return [...o.filter((x) => P[x]), ...LIST.map((p) => p.id).filter((x) => !o.includes(x))]; };
/** which provider an engine belongs to */ export const idOf = (e) => (!e || isDesktop(e) ? "claude" : e === LOCAL ? "local" : e === CHATGPT ? "chatgpt" : nativeId(e) ? "claudecli" : Object.hasOwn(models, e) ? (e.startsWith("gemini") ? "gemini" : "antigravity") : "");
export const nameOf = (id) => (id === "local" ? "Local AI" : P[id]?.name || id), auto = () => get("providers:auto", true) !== false, isOff = (id) => !!get(`provider:${id}:off`, false);
const markOf = (id) => get(`provider:${id}:mark`, null), put = (id, m) => { set(`provider:${id}:mark`, m); tell("providers", {}); };
// ---- what is known about each one
const signed = {}; /** for test/providers.mjs only */ export const inside = { signed }; /** who is signed in is asked now and then, by the own status command of each program */
async function askSigned() { const say = (id, ok, why) => { signed[id] = { ok, why, at: T() }; };
  const c = await CX.signedIn(); say("chatgpt", c.ok, c.why);
  const X = [`${process.env.APPDATA}/npm/node_modules/@anthropic-ai/claude-code/bin/claude.exe`, `${HOME}/.local/bin/claude.exe`].find((f) => fs.existsSync(f)); if (!X) return say("claudecli", false, "The Claude command line is not on this PC");
  const e = {}; for (const [k, v] of Object.entries(process.env)) if (!/^(CLAUDE|ANTHROPIC)/i.test(k)) e[k] = v; await new Promise((ok) => execFile(X, ["auth", "status"], { env: e, windowsHide: true, timeout: 20000 }, (_, out) => { try { const j = JSON.parse(out); say("claudecli", !!j.loggedIn, j.loggedIn ? "" : "The Claude command line is not signed in"); } catch { say("claudecli", false, "The Claude command line did not say whether it is signed in"); } ok(); })); }
let seen = 0; const present = () => { const n = DT.workers().length; if (n && T() - seen > 20e3) { seen = T(); set("provider:claude:seen", seen); } else if (n) seen = T(); return n; };
/** { ok, state, why, until }. state: ready, off, limit, signedout, missing, away, down, checking */
export function status(id) {
  const no = (state, why, until = 0) => ({ ok: false, state, why, until }); if (isOff(id)) return no("off", "Turned off by you");
  const m = markOf(id), w = id === "claude" || id === "claudecli" ? get("claudewait", 0) : 0; if (w > T()) return no("limit", `Its usage limit is reached. It works again at ${clock(w)}`, w); if (m && id === "claude" && m.kind === "down" && DT.fresh()) put(id, null); else if (m && m.until > T()) return no(m.kind === "auth" ? "signedout" : m.kind, m.why, m.until);
  if (id === "claude") { const n = present(); if (n) return { ok: true, state: "ready", why: `${n} ${n === 1 ? "session of the desktop app is" : "sessions of the desktop app are"} connected`, until: 0 }; const last = Math.max(seen, get("provider:claude:seen", 0)); return T() - last < GRACE ? { ok: true, state: "ready", why: "The desktop session is between two tasks", until: 0 } : no("away", "No session of the Claude desktop app is connected. Open one in the my-film folder and type /studiocraft-worker"); }
  if (["antigravity", "gemini"].includes(id) && !fs.existsSync(AG.exe)) return no("missing", "Antigravity is not installed on this PC"); if (id === "chatgpt" && !CX.there()) return no("missing", "Codex is not installed on this PC");
  if (["chatgpt", "claudecli"].includes(id)) { const s = signed[id]; if (!s) return no("checking", "Being checked now"); if (!s.ok) return no("signedout", s.why); }
  if (m) return no("checking", "Its waiting time is over. A small test question finds out whether it works again"); return { ok: true, state: "ready", why: "", until: 0 };
}
export const outside = () => LIST.map((p) => ({ ...p, ...status(p.id) })), anyOutside = () => outside().some((p) => p.ok);
// ---- the local AI
export const local = () => get("localmode", null), localOn = () => local()?.state === "on" || local()?.state === "starting"; const BR = () => import("../../local/brain.mjs");
// ---- who takes this step
/** wanted = the engine the person chose. fixed = this video may only be made by that one. Gives { engine, id, from?, why?, blocked? } */
export function route(wanted, { fixed = false, only = null } = {}) {
  wanted = wanted && wanted !== LOCAL ? wanted : get("studio-models")?.engine || defaultEngine; if (wanted === LOCAL) wanted = defaultEngine; const id = idOf(wanted), s = status(id);
  if (s.ok || (s.state === "checking" && !markOf(id))) return { engine: wanted, id }; /* nobody has asked yet whether it is signed in: the run itself will say */ if (fixed) return { engine: wanted, id, blocked: s };
  if (localOn()) return { engine: LOCAL, id: "local", from: id, why: s.why };
  if (auto()) for (const x of order()) if (x !== id && (!only || only.includes(x)) && status(x).ok) return { engine: P[x].engine, id: x, from: id, why: s.why }; return { engine: wanted, id, blocked: s };
}
/** can anybody work at all? Then nothing has to wait for the limit of one provider */ const anybody = () => localOn() || (auto() && anyOutside()); L_.others(anybody);
/** the change of provider, said once for a video and pair */ const told = new Map();
export function announce(film, R) { if (!R.from) return; const k = `${film}|${R.from}|${R.id}`; if (T() - (told.get(k) || 0) < 30 * MIN) return; told.set(k, T()); event({ source: "Studio", kind: "job", area: film || "studio", title: `${nameOf(R.id)} takes over from ${nameOf(R.from)}`, detail: `${nameOf(R.from)}: ${R.why}. Everything finished so far is kept.` }); }
/** nobody can work: what a step is told. The step waits and is tried again by itself */
export const blocked = (R) => { const u = outside().map((p) => p.until).filter((t) => t > T()), until = u.length ? Math.min(...u) : T() + 5 * MIN; return new Bad(`${nameOf(R.id)} cannot work now. ${R.blocked.why}. No other AI is available either, so this waits. You can press "Activate Local AI".`, 409, { limit: until }); };
// ---- when a job did not work because of its provider
const problem = (job) => { try { const L = J.tail(job, 2e5).split("\n").filter((l) => l.includes('"type":"result"')); return JSON.parse(L.at(-1)); } catch { return null; } };
/** milliseconds until a limit ends, when the message says so */
export function resets(t) { const m = /\b(?:in|after)\s+(?=\d)(?:(\d+)\s*d(?:ays?)?)?[\s,]*(?:(\d+)\s*h(?:ours?|rs?)?)?[\s,]*(?:(\d+)\s*m(?:in(?:utes?)?)?)?/i.exec(t || ""), ms = m ? ((+m[1] || 0) * 1440 + (+m[2] || 0) * 60 + (+m[3] || 0)) * MIN : 0; return ms > 0 ? Math.min(ms, 8 * 1440 * MIN) : 0; }
/** a provider cannot work for a while. The time grows when it happens again */
export function mark(id, kind, why, ms = 0) { const old = markOf(id), n = (old?.n || 0) + 1, wait = ms || Math.min(4 * 60, { limit: 30, auth: 30, down: 5 }[kind] * 2 ** (n - 1)) * MIN; put(id, { kind, why, n, at: T(), until: T() + wait }); event({ source: nameOf(id), kind: "problem", area: "providers", title: `${nameOf(id)} cannot work now`, detail: `${why}. It is tried again at ${clock(T() + wait)}.`, ok: false }); }
/** looks at a job that ended badly. "" = the task itself was the problem. Otherwise the reason, and nobody loses a try */
export function failed(j, why) {
  if (!j || j.state === "done" || j.state === "stopped") return ""; const a = JSON.parse(j.args || "{}"), id = idOf(a.engine); if (id === "claude") { const r = problem(j.id); if (r?.problem !== "down") return ""; mark(id, "down", String(r.result).slice(0, 200), 15 * MIN); return "Claude Pro: it stopped answering"; } if (id === "local" || id === "claudecli") return ""; const r = problem(j.id), kind = r ? r.problem : "down"; if (!kind) return "";
  const text = String(r?.result || why || "It stopped without an answer").slice(0, 240), said = { limit: "Its usage limit is reached", auth: "It is signed out", down: "It did not answer" }[kind]; mark(id, kind, `${said}. ${text}`.replace(/\.+$/, ""), kind === "limit" ? resets(text) : 0); if (id === "chatgpt" && kind === "auth") delete signed.chatgpt; return `${nameOf(id)}: ${said.toLowerCase()}`;
}
/** a job of this provider ended well: old marks are history */ export function worked(j) { const id = idOf(JSON.parse(j.args || "{}").engine); if (markOf(id)) put(id, null); if (id !== "local") set(`provider:${id}:last`, T()); }
/** what the next provider is told about a step somebody else began */ export const GOON = (who) => `${who} began this step and could not go on. What it finished is in the files already. Look at it first, keep what is good, and finish the step.`;
/** a job is silent for too long */ export function silent(j) { const id = idOf(JSON.parse(j?.args || "{}").engine); if (!["local", "claude"].includes(id) && id) mark(id, "down", "It did not move for a long time", 15 * MIN); }
// ---- a small test question, only for a provider that failed before and whose time is over
const probing = new Set(); export async function test(id) {
  if (probing.has(id)) return; probing.add(id); try { let r; const dir = `${CACHE}/provider-test`; fs.mkdirSync(dir, { recursive: true });
    if (id === "chatgpt") { await askSigned(); if (!signed.chatgpt.ok) return; r = await CX.run({ prompt: "Answer with the word OK. Use no tools.", cwd: dir, write: false, wait: 90e3 }); } else if (id === "antigravity" || id === "gemini") { try { await AG.invoke(id === "gemini" ? "gemini-4-neon-low" : P[id].engine, "Answer with the word OK."); r = {}; } catch (e) { r = { is_error: true, problem: e.kind || "down", result: e.message }; } } else return put(id, null);
    if (r.is_error) mark(id, r.problem || "down", String(r.result).slice(0, 200), r.problem === "limit" ? resets(r.result) : 0); else { put(id, null); set(`provider:${id}:last`, T()); event({ source: nameOf(id), kind: "job", area: "providers", title: `${nameOf(id)} works again` }); }
  } finally { probing.delete(id); tell("providers", {}); } }
// ---- the button
const LJ = () => q("select * from jobs where state='running' and kind='claude'").filter((j) => idOf(JSON.parse(j.args || "{}").engine) === "local");
export async function activate() {
  if (localOn()) return view(); const on = outside().filter((p) => p.ok); if (on.length) throw new Bad(`${on.map((p) => p.name).join(" and ")} can work, so the local AI is not needed now.`, 409); if (outside().some((p) => p.state === "checking")) throw new Bad("One provider is being checked right now. Try again in a moment.", 409);
  const B = await BR(), m = B.best(); if (!m) throw new Bad("No local language model is on this PC yet.", 409); set("localmode", { state: "starting", at: T(), model: m, say: "Getting the graphics card" }); event({ kind: "job", area: "providers", title: "Local AI activated", detail: `${B.MODELS[m].name} takes over all steps. Interrupted videos go on from their last finished step.` }); tell("providers", {}); warm(m); revive(); return view();
}
/** loads the model once so the person sees that it works. A drawing that has the card is never pushed away: then the first step loads it */
async function warm(m) { const B = await BR(), say = (t, state) => { const l = local(); if (l && l.state !== "off") { set("localmode", { ...l, state: state || l.state, say: t }); tell("providers", {}); } }; if (J.renders().some((r) => r.running)) return say("Ready. A drawing uses the graphics card now, so the model is loaded for its first step", "on");
  const t0 = T(), p = spawn(process.execPath, ["studio/local/brain.mjs", "start", m], { cwd: ROOT, windowsHide: true, stdio: ["ignore", "pipe", "pipe"] }); let err = ""; p.stdout.on("data", (d) => { const l = String(d).trim().split("\n").at(-1); if (/^[A-Z][^{}]*$/.test(l)) say(l.slice(0, 160)); }); p.stderr.on("data", (d) => (err = (err + d).slice(-400))); p.on("close", (c) => (c === 0 ? say(`Loaded in ${Math.round((T() - t0) / 1000)} seconds`, "on") : say(`The model could not be loaded: ${err.trim().slice(0, 200)}. It is tried again with the next step`, "on"))); }
/** videos that stopped only because nobody could work go on */
function revive() { for (const m of q("select film,note from makes where state='failed'")) if (/cannot work now|is unavailable|usage limit|No Claude desktop session|out of quota/i.test(m.note || "")) hooks.again?.(m.film); }
/** how = "person" or "back" (an outside provider works again). A step that runs is finished first when we hand back */
export async function deactivate(how = "person") { const l = local(); if (!l || l.state === "off") return view(); if (how === "person") for (const j of LJ()) hooks.leave?.(j); set("localmode", { ...l, state: "off", ended: T() }); await (await BR()).stop(); event({ kind: "job", area: "providers", title: how === "back" ? "The outside AI works again, so the local AI hands over" : "Local AI turned off", detail: "Its model was taken out of memory. Everything finished so far is kept." }); tell("providers", {}); return view(); }
/** pictures and sound are judged by Gemini. When it cannot work (off, limit, signed out, missing), the programs on this PC measure instead, and every report says so. A person who set STUDIO_EAR keeps that */ export const ears = () => { const g = status("gemini"); return process.env.STUDIO_EAR || g.ok || g.state === "checking" ? {} : { STUDIO_EAR: process.execPath, STUDIO_EAR_ARGS: JSON.stringify([`${ROOT}/studio/local/senses/ask.mjs`]) }; }; J.senses.env = ears;
/** make.mjs and crew.mjs put in: again(film), leave(job) stops one job so that another provider takes the step */ export const hooks = {};
// ---- once every few seconds
let turning = false, signedAt = 0, idle = 0; export async function tick() {
  if (turning) return; turning = true; try {
    if (T() - signedAt > 5 * MIN) { signedAt = T(); askSigned().then(() => tell("providers", {})).catch(() => {}); } present();
    for (const p of LIST) { const m = markOf(p.id); if (m && m.until <= T() && !isOff(p.id) && !["claude", "claudecli"].includes(p.id)) test(p.id).catch(() => {}); else if (m && m.until <= T()) put(p.id, null); }
    /* a step that waits for a Claude session nobody opened: another provider takes it */ for (const j of q("select * from jobs where state='running' and kind='claude' and started<?", T() - GRACE)) { const a = JSON.parse(j.args || "{}"); if (!isDesktop(a.engine) || !a.make || DT.working().some((w) => w.pid === j.pid) || !DT.waiting().some((w) => w.pid === j.pid)) continue; const w = readJson(`${ROOT}/x`) || {}, R = route(a.engine, { fixed: hooks.fixed?.(j.film) || w.fixed }); if (R.id !== "claude" && !R.blocked) hooks.leave?.(j); }
    const l = local(); if (l && l.state !== "off") { if (anyOutside() && l.state !== "back") { set("localmode", { ...l, state: "back", say: "An outside AI works again. The running step is finished first" }); tell("providers", {}); } else if (l.state === "back" && !anyOutside()) set("localmode", { ...l, state: "on", say: "" }); else if (l.state === "back" && !LJ().length) await deactivate("back");
      else if (l.state === "on" && !LJ().length) { idle ||= T(); if (T() - idle > 3 * MIN && (await (await BR()).state()).on) { await (await BR()).stop(); set("localmode", { ...local(), say: "Ready. The model is loaded again for the next step" }); } } else idle = 0; }
  } catch (e) { console.error("providers:", e.message); } finally { turning = false; }
}
// ---- what the pages show
export function view() { const L = outside(), O = order(), l = local(), on = !!l && l.state !== "off", any = L.some((p) => p.ok), wait = L.some((p) => p.state === "checking"); return { auto: auto(), list: O.map((id) => { const p = L.find((x) => x.id === id); return { id, name: p.name, how: p.how, ok: p.ok, state: p.state, why: p.why, until: p.until || null, last: get(`provider:${id}:last`, null), off: isOff(id) }; }), local: { on, state: l?.state || "off", say: l?.say || "", since: on ? l.at : null, can: !on && !any && !wait, why: on ? "" : any ? `${L.filter((p) => p.ok).map((p) => p.name).join(", ")} can work now` : wait ? "A provider is being checked" : "No outside AI can work now" } }; }
export function change({ id, off, order: o, auto: a }) { if (id !== undefined) { if (!P[id]) throw new Bad("This provider does not exist"); set(`provider:${id}:off`, !!off); if (!off) put(id, null); event({ kind: "job", area: "providers", title: `${P[id].name} turned ${off ? "off" : "on"}` }); } if (Array.isArray(o)) set("providers:order", o.filter((x) => P[x])); if (typeof a === "boolean") set("providers:auto", a); tell("providers", {}); return view(); }
