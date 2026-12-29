// Which Claude really answered, for every run of the studio. Read from what the program wrote itself (its log, or its answer), never from our setting.
import fs from "node:fs"; import { DATA, db, q, one, run, get, set, event, tell, readJson } from "./core.mjs"; import { MODEL, bare, isOurs, nameOf } from "./model.mjs";
db.exec("create table if not exists runs(id integer primary key, what text, title text, film text, job integer unique, at integer, ended integer, asked text, models text, ok integer, odd integer default 0)");
/** since this moment every part of the studio asks for the same model. Runs from before stay as they were, they are history and no mistake */
export const SINCE = +(process.env.STUDIO_RUNS_SINCE || Date.parse("2026-12-24T06:48:00Z"));
/** the kinds of work, in the words of the page */
export const WHAT = { chat: "Chat and questions", story: "Story and script", scenes: "Animation, camera and scenes", sound: "Sound choices, captions and effects", check: "Checks and repairs", pack: "Titles, texts and covers", change: "Changes you ask for in a video", morning: "Morning research, every day at 4:00", ideas: "Finding and improving ideas", search: "Search words, titles and tags", chrome: "Reading pages in your Chrome", refs: "Studying reference videos", other: "Everything else" };
const PART = { idea: "ideas", story: "story", scenes: "scenes", plan: "scenes", join: "scenes", sound: "sound", edit: "sound", correct: "check", fix: "check", pack: "pack" }, SAY = [[/^Research(ing)? today/i, "ideas"], [/^Finding the strongest idea/, "ideas"], [/^Writing the story/, "story"], [/^(Animating|Planning all|Checking every cut|Scene animator)/, "scenes"], [/^(Choosing the sounds|Adding captions)/, "sound"], [/^(Correcting|Fixing|Repair|Sound repair)/i, "check"], [/^Writing the title/, "pack"], [/^(Change|Chat about)/, "change"]];
/** what a job was for. The step of a film is known from the tables of the productions, older jobs only have their title */
function whatOf(j, a) { if (j.kind === "ref-look") return "refs"; if (a.talk) return "chat"; let p = null; for (const t of ["crew", "make_log"]) try { p ||= one(`select part from ${t} where job=? limit 1`, j.id)?.part; } catch { /* this table is not there yet */ } if (PART[p]) return PART[p]; const t = SAY.find(([r]) => r.test(j.title || ""))?.[1]; if (t) return t; try { if (one("select 1 from asks where job=?", j.id)) return "change"; } catch { /* the same */ } return a.make || j.film ? "other" : "chat"; }
// ---- reading a log
const HEAD = 300e3, TAIL = 400e3, real = (m) => typeof m === "string" && /^claude-/.test(m);
/** adds the models of one line. Lines that are no JSON (warnings, a line cut in the middle) are left out. "<synthetic>" is the program itself, not a model */
function eat(l, S) { if (l[0] !== "{" || !(l.includes('"model"') || l.includes('"modelUsage"') || l.includes('"type":"result"'))) return; let m; try { m = JSON.parse(l); } catch { return; } if (real(m.message?.model)) S.models.add(bare(m.message.model)); if (m.type === "result") { S.end = m; for (const k of Object.keys(m.modelUsage || {})) if (real(k)) S.models.add(bare(k)); } }
const part = (fd, n, at) => { const b = Buffer.alloc(n); return b.toString("utf8", 0, fs.readSync(fd, b, 0, n, at)); };
/** the beginning and the end of a log. A finished run lists all its models in its last line, its helpers too */
export function scan(file, headOnly) { const S = { models: new Set(), end: null }; let fd; try { fd = fs.openSync(file, "r"); } catch { return null; } try { const n = fs.fstatSync(fd).size, L = part(fd, Math.min(n, HEAD), 0).split("\n"); L.forEach((l) => eat(l, S)); if (n > HEAD && !headOnly) part(fd, Math.min(n - HEAD, TAIL), Math.max(HEAD, n - TAIL)).split("\n").forEach((l) => eat(l, S)); } finally { fs.closeSync(fd); } return S; }
/** a run that was cut off has no last line, so its whole log is read, piece by piece, without holding up the website. Text inside answers has \" and never looks like this */
const RE = /"message":\{"model":"(claude-[^"]+)"/g;
const whole = (file, S) => new Promise((ok) => { let rest = ""; fs.createReadStream(file, { encoding: "utf8", highWaterMark: 1 << 18 }).on("data", (d) => { const t = rest + d; for (const m of t.matchAll(RE)) S.models.add(bare(m[1])); rest = t.slice(-200); }).on("error", ok).on("end", ok); });
// ---- keeping it
let tellOdd = null;
/** one finished run. Told only when a run from after the switch used another model than the one we asked for */
function keep(r) {
  const M = [...new Set(r.models)].filter(real).map(bare), want = bare(r.asked || MODEL), odd = r.at >= SINCE && M.some((m) => m !== want) ? 1 : 0;
  const n = run("insert or ignore into runs(what,title,film,job,at,ended,asked,models,ok,odd) values(?,?,?,?,?,?,?,?,?,?)", WHAT[r.what] ? r.what : "other", String(r.title || "").slice(0, 160), r.film || "", r.job || null, r.at, r.ended, want, JSON.stringify(M), r.ok ? 1 : 0, odd); if (!n.changes) return;
  if (odd) { const o = M.filter((m) => m !== want).map(nameOf).join(" and "), title = `${o} answered instead of ${nameOf(want)}`, text = `${WHAT[r.what] || WHAT.other}: ${r.title || "without a name"}. The studio only wants ${nameOf(want)}.`; event({ kind: "problem", area: "claude", title, detail: text, ok: false }); tellOdd?.({ kind: "bad", title, text, go: "settings/claude", k: `model|${n.lastInsertRowid}` }); }
  tell("runs", {});
}
const engineOf_ = (j) => { try { return JSON.parse(j.args || "{}").engine || ""; } catch { return ""; } };
const asks = (id) => { const A = readJson(`${DATA}/jobs/${id}.spec.json`)?.args || [], i = A.indexOf("--model"); return i < 0 ? null : A[i + 1]; };
async function record(j) { if (one("select 1 from runs where job=?", j.id)) return; const f = `${DATA}/jobs/${j.id}.log`, S = scan(f); if (S && !S.end) await whole(f, S); keep({ what: whatOf(j, JSON.parse(j.args || "{}")), title: j.title, film: j.film, job: j.id, at: j.started || j.created, ended: j.ended || Date.now(), asked: engineOf_(j) === "code:desktop" ? [...(S?.models || [])][0] || "desktop" : /^(claude|gemini)-/.test(engineOf_(j)) ? engineOf_(j) : asks(j.id), models: S ? [...S.models] : [], ok: j.state === "done" }); }
/** a run without a job of its own (sources.mjs starts it and waits): it says itself who answered */
export const direct = ({ as, title, at, models, ok }) => { try { keep({ what: as, title: title || WHAT[as] || WHAT.other, at, ended: Date.now(), asked: MODEL, models, ok }); } catch (e) { console.error("runs", e); } };
const KINDS = "('claude','ref-look')", left = () => one(`select count(*) n from jobs j where j.kind in ${KINDS} and j.state<>'running' and not exists(select 1 from runs r where r.job=j.id)`).n;
/** old jobs are read one at a time with a pause in between, newest first */
async function back() { const j = one(`select * from jobs j where j.kind in ${KINDS} and j.state<>'running' and not exists(select 1 from runs r where r.job=j.id) order by j.id desc limit 1`); if (!j) return; try { await record(j); } catch (e) { console.error("runs", j.id, e.message); keep({ what: "other", title: j.title, film: j.film, job: j.id, at: j.started || 0, ended: j.ended || 0, models: [], ok: j.state === "done" }); } setTimeout(back, 120).unref?.(); }
export function start({ onEnd, news }) { tellOdd = news; onEnd((j) => { if (["claude", "ref-look"].includes(j.kind)) setTimeout(() => record(one("select * from jobs where id=?", j.id)).catch((e) => console.error("runs", e)), 1500); }); setTimeout(back, 3000).unref?.(); }
// ---- what the pages ask for. None of this opens a log, except the first piece of a job that is still running
const names = (t) => JSON.parse(t || "[]").map(nameOf), short = (r) => !r ? null : { id: r.id, what: r.what, title: r.title, film: r.film, job: r.job, at: r.at, ended: r.ended, ok: !!r.ok, models: names(r.models), odd: !!r.odd, old: r.at < SINCE };
const early = new Map();
/** the models of some jobs: { 12: ["Opus 5.6"] }. A job that has not answered yet is not in it */
export function ofJobs(ids) { const o = {}; for (const id of [...new Set(ids.map(Number))].filter((n) => n > 0).slice(0, 80)) { const r = one("select models from runs where job=?", id); let L = r ? names(r.models) : early.get(id); if (!r && !L) { const S = one(`select 1 from jobs where id=? and kind in ${KINDS}`, id) && scan(`${DATA}/jobs/${id}.log`, true); if (S?.models.size) { early.set(id, (L = [...S.models].map(nameOf))); if (early.size > 200) early.delete(early.keys().next().value); } } if (L?.length) o[id] = L; } return o; }
/** the newest messages of the website's chat: { turn: ["Opus 5.6"] } */
export function ofChat() { try { return Object.fromEntries(q("select t.id,r.models from talks t left join asks a on a.id=t.ask join runs r on r.job=coalesce(t.job,a.job) where t.began is not null order by t.id desc limit 80").map((x) => [x.id, names(x.models)]).filter(([, L]) => L.length)); } catch { return {}; } }
export function view() {
  const P = get("plan", null), last = (w) => short(one("select * from runs where what=? and models<>'[]' order by at desc limit 1", w));
  return { model: nameOf(MODEL), id: MODEL, since: SINCE, plan: P && P.windows?.length ? { at: P.at, windows: P.windows } : null, kinds: Object.entries(WHAT).map(([k, say]) => ({ k, say, last: last(k) })), recent: q("select * from runs order by at desc limit 12").map(short), after: one("select count(*) n,coalesce(sum(odd),0) odd from runs where at>=? and models<>'[]'", SINCE), counting: left() };
}
/** the short form older pages used: { model, seen: { "Opus 5.6": time } } */
export const seen = () => ({ model: nameOf(MODEL), seen: q("select models,ended from runs where ok=1 order by ended").reduce((o, r) => (names(r.models).forEach((m) => (o[m] = r.ended)), o), {}) });
