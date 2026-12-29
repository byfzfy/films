// What every local specialist knows, did and got wrong. One folder per agent on disk, so it survives restarts and any outage. Only node:fs: studio/local/agent.mjs loads this file while a video is made.
//   forStep(step, film)       a short text for a prompt: only skills that passed their exercise and the regression check, in a real run
//   remember(agent, event)    agent = id or step. One line is added to a file, several agents may write at the same moment. It never throws and never stops a video
// <HOME>/<agent>/events.jsonl      what happened in productions        <HOME>/<agent>/history.jsonl   trainings, versions, rollbacks
// <HOME>/<agent>/skills/<skill>/v1.json, v2.json ...   never changed again        <HOME>/<agent>/active.json   which version counts, { skill: version }
// <HOME>/shared.jsonl    skills other agents can take an exercise for        <HOME>/runs/<id>.json   every training with all its answers
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(HERE, "../../.."); export const LIVE = "D:/studio/web-data/agents", place = () => home(), home = () => (process.env.STUDIO_AGENTS || LIVE).replaceAll("\\", "/");
export const json = (p, d = null) => { try { return JSON.parse(fs.readFileSync(p, "utf8")); } catch { return d; } }, nap = (ms) => Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, ms);
export function put(p, v) { fs.mkdirSync(path.dirname(p), { recursive: true }); const t = `${p}.${process.pid}.${Date.now()}.tmp`; fs.writeFileSync(t, `${JSON.stringify(v, null, 1)}\n`); for (let i = 0; ; i++) try { fs.renameSync(t, p); return; } catch (e) { if (i > 8) { fs.rmSync(t, { force: true }); throw e; } nap(40); } }
const add = (p, o) => { fs.mkdirSync(path.dirname(p), { recursive: true }); fs.appendFileSync(p, `${JSON.stringify(o)}\n`); };
/** the last lines of a growing file, newest last. A line that was cut off is left out */ const tail = (p, max = 600e3) => { try { const f = fs.openSync(p, "r"), s = fs.fstatSync(f).size, b = Buffer.alloc(Math.min(max, s)); fs.readSync(f, b, 0, b.length, s - b.length); fs.closeSync(f); return b.toString("utf8").split("\n").map((l) => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean); } catch { return []; } };
export const plain = (t, n = 400) => { const s = String(t ?? "").replace(/\s+/g, " ").trim(); return s.length > n ? `${s.slice(0, n - 2)} …` : s; }, slug = (t) => plain(t, 80).toLowerCase().normalize("NFD").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").split("-").slice(0, 8).join("-") || "skill";
export const agents = () => json(`${HERE}/agents.json`, { agents: [] }).agents, agentOf = (x) => agents().find((a) => a.id === x || a.steps.includes(x)) || null, dir = (id) => { if (!/^[a-z]+$/.test(id)) throw new Error("unknown agent"); return `${home()}/${id}`; };
/** results of a fake model never reach the real memory */ export const guard = (fake) => { if (fake && path.resolve(home()).toLowerCase() === path.resolve(LIVE).toLowerCase()) throw new Error("A fake model may not write into the real memory of the agents. Set STUDIO_AGENTS to a test folder."); };

// ---- skills with versions
const versions = (id, s) => { try { return fs.readdirSync(`${dir(id)}/skills/${s}`).map((f) => +(/^v(\d+)\.json$/.exec(f)?.[1] || 0)).filter(Boolean).sort((a, b) => a - b); } catch { return []; } }, skill = (id, s, v) => json(`${dir(id)}/skills/${s}/v${v}.json`);
/** every skill of an agent that ever passed, with all its versions. now = the version that counts, 0 = switched off */
export function skills(id) { const A = json(`${dir(id)}/active.json`, {}); let L = []; try { L = fs.readdirSync(`${dir(id)}/skills`); } catch { /* none yet */ } return L.map((s) => { const V = versions(id, s), now = V.includes(A[s]) ? A[s] : 0; return { id: s, now, versions: V, ...(skill(id, s, now || V.at(-1)) || {}) }; }).filter((x) => x.versions.length); }
export const active = (id) => skills(id).filter((x) => x.now);
/** a new version counts only with the proof of a passed exercise and a passed regression check */
export function learn(id, s, { fake = false, ...o }) {
  guard(fake); const e = o.evidence; if (!e?.exam?.passed || !e?.tests?.passed) throw new Error("This skill has no passed exercise and no passed regression check"); const d = `${dir(id)}/skills/${s}`; fs.mkdirSync(d, { recursive: true }); let v = (versions(id, s).at(-1) || 0) + 1;
  for (; ; v++) try { fs.writeFileSync(`${d}/v${v}.json`, `${JSON.stringify({ skill: s, v, at: Date.now(), ...(fake ? { fake: true } : {}), ...o }, null, 1)}\n`, { flag: "wx" }); break; } catch (x) { if (x.code !== "EEXIST") throw x; }
  point(id, s, v, { type: "learned", why: o.why || "The exercise and the regression check were passed", run: o.run, fake }); add(`${home()}/shared.jsonl`, { at: Date.now(), agent: id, skill: s, v, name: o.name, topics: o.topics || [], ...(fake ? { fake } : {}) }); return v;
}
function point(id, s, v, h) { const f = `${dir(id)}/active.json`, A = json(f, {}), from = A[s] || 0; A[s] = v; put(f, A); history(id, { skill: s, from, v, ...h }); }
export const history = (id, o) => { guard(o.fake); if (o.fake === false) delete o.fake; add(`${dir(id)}/history.jsonl`, { at: Date.now(), ...o }); };
/** back to an older version, or 0 = the skill does not count any more. Nothing is deleted, so it can be taken back too */
export function rollback(id, s, to, why = "Chosen by hand") { const V = versions(id, s), now = json(`${dir(id)}/active.json`, {})[s] || 0; if (!V.length) throw new Error("This agent does not have this skill"); const v = to == null ? V.filter((x) => x < (now || Infinity)).at(-1) || 0 : +to; if (v && !V.includes(v)) throw new Error("This version does not exist"); if (v === now) throw new Error("This version counts already"); point(id, s, v, { type: v && v > now ? "switched on" : "rolled back", why: plain(why) }); return v; }

// ---- for the productions
export const line = (k) => `- ${k.name}: ${k.rule}${k.watch?.length ? ` Watch out: ${k.watch.join("; ")}` : ""}`;
/** the same choice in the exercise and in a real production, so what was tested is what is used: newest proof first, as many as fit */
export const text = (L, max = 1300) => { const O = []; let n = 0; for (const k of [...L].sort((a, b) => (b.at || 0) - (a.at || 0))) { const t = line(k); if (O.length >= 5 || (O.length && n + t.length > max)) continue; O.push(t); n += t.length; } return O.length ? `WHAT YOU LEARNED AND SHOWED IN AN EXERCISE (use it where it fits; the task and the fixed rules win)\n${O.join("\n")}` : ""; };
const wantOf = (film) => (/^[\w-]+$/.test(film || "") ? json(`${process.env.STUDIO_FILMS || `${ROOT}/src/films`}/${film}/want.json`, {}) : {});
const usable = (id, film) => { const long = wantOf(film).kind === "long"; return active(id).filter((k) => !k.fake && (!long || k.formats?.includes("long"))); };
export function forStep(step, film = "") { try { const a = agentOf(step); return a ? text(usable(a.id, film)) : ""; } catch { return ""; } }
/** event: { type: "refused" | "done" | "failed" | "note", film, step, text, rounds, model }. refused = a check of the studio said no */
export function remember(agent, event = {}) { try { const a = agentOf(agent); if (!a) return false; const e = { at: Date.now(), type: ["refused", "done", "failed", "note"].includes(event.type) ? event.type : "note", step: event.step || (a.steps.includes(agent) ? agent : a.steps[0]) }; for (const k of ["film", "text", "model"]) if (event[k]) e[k] = plain(event[k], k === "text" ? 400 : 80); if (Number.isFinite(event.rounds)) e.rounds = event.rounds; if (e.type === "done") e.skills = usable(a.id, event.film).map((s) => `${s.id}@${s.now}`); add(`${dir(a.id)}/events.jsonl`, e); return true; } catch { return false; } }

// ---- for the training and the website
const key = (t) => plain(t, 300).toLowerCase().replace(/"[^"]*"|'[^']*'|\d+([.,]\d+)?/g, "#").replace(/[^a-z# ]+/g, " ").split(" ").filter(Boolean).slice(0, 12).join(" ");
/** the same objection in different words of one film is one mistake. films = in how many videos it came */
export function mistakes(id) { const M = new Map(); for (const e of tail(`${dir(id)}/events.jsonl`)) { if (!["refused", "failed"].includes(e.type) || !e.text) continue; const k = key(e.text), x = M.get(k) || { text: "", n: 0, films: new Set(), last: 0 }; x.n++; x.text = e.text; x.last = e.at; if (e.film) x.films.add(e.film); M.set(k, x); } return [...M.values()].map((x) => ({ ...x, films: [...x.films] })).sort((a, b) => b.films.length - a.films.length || b.n - a.n); }
/** everything one agent remembers */
export function memory(id) { const E = tail(`${dir(id)}/events.jsonl`), done = E.filter((e) => e.type === "done"); return { skills: skills(id).filter((k) => !k.fake), mistakes: mistakes(id).slice(0, 12), projects: [...new Set(done.map((e) => e.film).filter(Boolean))], steps_done: done.length, refused: E.filter((e) => e.type === "refused").length, history: tail(`${dir(id)}/history.jsonl`).filter((h) => !h.fake) }; }
export const shared = () => tail(`${home()}/shared.jsonl`).filter((x) => !x.fake);
// ---- the list of trainings
const RUN = (id) => { if (!/^t\d+[a-z0-9]*$/.test(id || "")) throw new Error("This training does not exist"); return `${home()}/runs/${id}.json`; };
export const saveRun = (r) => { guard(r.fake); put(RUN(r.id), { ...r, updated: Date.now() }); }, loadRun = (id) => json(RUN(id)), dropRun = (id) => fs.rmSync(RUN(id), { force: true });
export const runs = () => { try { return fs.readdirSync(`${home()}/runs`).filter((f) => /^t\w+\.json$/.test(f)).map((f) => json(`${home()}/runs/${f}`)).filter(Boolean).sort((a, b) => a.at - b.at); } catch { return []; } };
export const newRun = (material, o = {}) => { const r = { id: `t${Date.now()}${Math.random().toString(36).slice(2, 5)}`, at: Date.now(), state: "waiting", why: "Not started yet", step: "Waiting for the card", material, ...o }; saveRun(r); return r; };
