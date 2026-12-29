// Claude in the desktop app works for StudioCraft. Two sides share one folder of small files:
//   the website starts   node lib/desktop.mjs run      one job: it waits in the queue, then passes on what the session really does
//   a desktop session runs   node studio/web/desktop.mjs next | check | done | fail      (skill studiocraft-worker)
// No sign-in, key or token is read, copied or passed on. The session works with its own sign-in, inside the app, within the plan.
// What a job shows (tools, texts, models) comes from the transcript the session writes itself, never from what the session claims about itself.
import fs from "node:fs"; import os from "node:os"; import path from "node:path"; import { randomUUID } from "node:crypto"; import { fileURLToPath } from "node:url";
export const adapter = fileURLToPath(import.meta.url), DESKTOP = "desktop", NAME = "Claude (desktop app)";
export const DIR = process.env.STUDIO_DESKTOP || `${process.env.STUDIO_CACHE || "C:/Users/gabri/studio-cache"}/desktop`;
const at = (d, f = "") => `${DIR}/${d}${f ? `/${f}` : ""}`, nap = (ms) => new Promise((ok) => setTimeout(ok, ms)), json = (p) => { try { return JSON.parse(fs.readFileSync(p, "utf8")); } catch { return null; } };
for (const d of ["wait", "work", "done", "workers", "answers"]) fs.mkdirSync(at(d), { recursive: true });
const put = (p, o) => { const t = `${p}.${process.pid}.tmp`; fs.writeFileSync(t, JSON.stringify(o, null, 1)); fs.renameSync(t, p); };
const alive = (pid) => { if (!pid) return false; try { process.kill(pid, 0); return true; } catch (e) { return e.code === "EPERM"; } };
const list = (d) => { try { return fs.readdirSync(at(d)).filter((f) => f.endsWith(".json")).map((f) => json(at(d, f))).filter(Boolean); } catch { return []; } };
/** jobs in the queue whose starter still runs, oldest first */ export const waiting = () => list("wait").filter((r) => alive(r.pid)).sort((a, b) => a.at - b.at);
export const working = () => list("work").filter((r) => alive(r.pid));
/** the sessions that are there right now: one that waits for a job says so every few seconds, one that works has a job */
export function workers() { const busy = working(), L = list("workers").filter((w) => (Date.now() - w.beat < 20e3 && alive(w.pid)) || busy.some((b) => b.session === w.session)); return L.map((w) => ({ session: w.session, busy: busy.find((b) => b.session === w.session)?.id || null })); }
export const state = () => ({ workers: workers().length, busy: working().length, waiting: waiting().length, hint: "In the Claude desktop app, open a session in the my-film folder and type /studiocraft-worker" });

// ---- the side of the website
/** the transcript of a session, written by the app itself */
export function transcript(session) { if (!/^[\w-]{8,64}$/.test(session || "")) return null; const P = `${os.homedir()}/.claude/projects`; try { for (const d of fs.readdirSync(P)) { const f = `${P}/${d}/${session}.jsonl`; if (fs.existsSync(f)) return f; } } catch { /* none */ } return null; }
/** minutes since the session (or a helper it started) last wrote anything. A session that was closed or ran out keeps its job, but writes nothing any more */
export function quiet(session, since = Date.now()) { const f = transcript(session); if (!f) return (Date.now() - since) / 60e3; let t = fs.statSync(f).mtimeMs; const d = `${f.slice(0, -6)}/subagents`; try { for (const x of fs.readdirSync(d)) t = Math.max(t, fs.statSync(`${d}/${x}`).mtimeMs); } catch { /* no helpers */ } return (Date.now() - t) / 60e3; }
export const GONE = "The Claude desktop session stopped answering"; const SILENT = +(process.env.STUDIO_DESKTOP_SILENT || 20);
/** a session that waits for work right now */ export const fresh = () => list("workers").some((w) => Date.now() - w.beat < 20e3 && alive(w.pid));
const LIMIT = /usage limit|limit reached|hit your .*limit|out of (extra )?usage/i;
async function serve() {
  let text = ""; process.stdin.setEncoding("utf8"); for await (const c of process.stdin) text += c;
  const say = (o) => process.stdout.write(`${JSON.stringify(o)}\n`), r = JSON.parse(text), id = randomUUID().slice(0, 8), t0 = Date.now(), w = at("wait", `${id}.json`), k = at("work", `${id}.json`), d = at("done", `${id}.json`);
  const end = (o, code) => { for (const f of [w, k, d]) fs.rmSync(f, { force: true }); process.stdout.write(`${JSON.stringify({ type: "result", duration_ms: Date.now() - t0, ...o })}\n`, () => process.exit(code)); return new Promise(() => {}); };
  put(w, { ...r, id, pid: process.pid, at: t0 }); say({ type: "system", subtype: "desktop", state: "waiting", id });
  let beat = Date.now(); while (!fs.existsSync(k)) { await nap(400); if (r.patience && Date.now() - t0 > r.patience) return end({ is_error: true, result: "No Claude desktop session took this job. Nothing was sent to another provider." }, 1); if (Date.now() - beat > 60e3) { beat = Date.now(); say({ type: "system", subtype: "desktop", state: "waiting", id }); } }
  let c = null; while (!(c = json(k))?.session) await nap(100); say({ type: "system", subtype: "desktop", state: "claimed", id, session: c.session });
  let file = null, off = 0, turns = 0, seen = 0; const M = new Map();
  /** everything the session wrote since it took the job. false = nothing new */
  const follow = () => {
    file ||= transcript(c.session); if (!file) return; const n = fs.statSync(file).size; if (n < off) off = 0; if (n === off) return; const f = fs.openSync(file, "r"), b = Buffer.alloc(Math.min(n - off, 16e6)); fs.readSync(f, b, 0, b.length, off); fs.closeSync(f); const cut = b.lastIndexOf(10) + 1; off += cut;
    for (const l of b.subarray(0, cut).toString("utf8").split("\n")) { let j; try { j = JSON.parse(l); } catch { continue; } if (!["assistant", "user"].includes(j.type) || !j.message || Date.parse(j.timestamp) < c.took || (j.type === "user" && !Array.isArray(j.message.content))) continue;
      if (j.isApiErrorMessage) { const s = [j.message.content].flat().map((x) => x?.text || "").join(" "); if (LIMIT.test(s)) return s; }
      const C = [j.message.content].flat().filter((x) => (j.type === "assistant" ? ["text", "tool_use"] : ["tool_result"]).includes(x?.type)).map((x) => (x.type === "tool_result" ? { ...x, content: typeof x.content === "string" ? x.content.slice(0, 4000) : "" } : x)); if (j.type === "assistant" && /^claude-/.test(j.message.model || "")) { M.set(j.message.model, (M.get(j.message.model) || 0) + 1); turns++; } if (C.length) { seen++; say({ type: j.type, message: { role: j.type, ...(j.message.model ? { model: j.message.model } : {}), content: C } }); } }
  };
  for (let n = 0; ; n++) { const lim = follow(), x = json(d); if (lim) return end({ is_error: true, result: lim.slice(0, 400) }, 1); if (!x && n % 40 === 39 && Date.now() - c.took > SILENT * 60e3 && quiet(c.session, c.took) > SILENT) return end({ is_error: true, problem: "down", result: `${GONE}. It wrote nothing for ${Math.round(quiet(c.session, c.took))} minutes.` }, 1);
    if (x) { for (let i = 0; i < 8 && !M.size; i++) { await nap(500); follow(); } if (!M.size && x.ok) return end({ is_error: true, result: "The desktop session answered, but its transcript does not show which model did the work, so the answer is not used." }, 1); return end({ is_error: !x.ok, result: x.text || "", num_turns: turns, provider: DESKTOP, session: c.session, modelUsage: Object.fromEntries([...M].map(([m, n]) => [m, { messages: n }])), ...(x.data === undefined ? {} : { structured_output: x.data }) }, x.ok ? 0 : 1); }
    await nap(700); }
}
if (process.argv[1] && path.resolve(process.argv[1]) === adapter && process.argv[2] === "run") await serve();
