// What the person should know: a preview is ready, something needs them, a video is finished. Written only when it really happened, once, and kept over a restart.
import { db, q, one, run, get, set } from "./core.mjs"; import * as M from "./make.mjs"; import * as J from "./jobs.mjs";
db.exec("create table if not exists news(id integer primary key, at integer, film text, kind text, title text, text text, go text, k text unique)");
const clean = (t) => String(t || "").replace(/\s+/g, " ").trim();
/** kind: ready | done | bad | up. k makes sure the same thing is never told twice */
export function add({ film = "", kind, title, text = "", go = "", k }) { const r = run("insert or ignore into news(at,film,kind,title,text,go,k) values(?,?,?,?,?,?,?)", Date.now(), film, kind, clean(title), clean(text).slice(0, 300), go, k); if (!r.changes) return null; run("delete from news where id <= (select max(id) from news) - 200"); return one("select * from news where id=?", Number(r.lastInsertRowid)); }
export const list = () => { const L = q("select id,at,film,kind,title,text,go from news order by id desc limit 40"), seen = get("news_seen", 0); return { list: L, seen, fresh: L.filter((n) => n.id > seen).length }; };
export const read = () => { const m = one("select max(id) m from news")?.m || 0; set("news_seen", m); return { seen: m }; };
/** compares the videos with a moment ago. The first look only takes stock */
export function look() {
  const was = get("news_was"), now = {}, out = [], put = (n) => { const r = add(n); if (r) out.push(r); };
  for (const m of q("select film,title,state,note,updated from makes")) now[m.film] = m.state;
  if (was) for (const m of q("select film,title,state,note,until,updated from makes")) {
    const a = was[m.film], b = m.state; if (a === b || !a) continue; const name = clean(m.title) || m.film, go = `live/${m.film}`, k = `${m.film}|${b}|${m.updated}`;
    if (b === "ready") put({ film: m.film, kind: "ready", ...(m.until === "approve" ? { title: "A video waits for your yes", go: `create/approve/${m.film}` } : { title: "A preview is ready to watch", go }), text: name, k });
    else if (b === "failed") put({ film: m.film, kind: "bad", title: "A video needs your attention", text: `${name}. ${m.note || ""}`, go, k });
    else if (b === "idle" && ["running", "waiting"].includes(a) && M.state(m.film).final) put({ film: m.film, kind: "done", title: "A video is finished", text: name, go, k });
  }
  if (JSON.stringify(now) !== JSON.stringify(was)) set("news_was", now);
  const R = get("news_renders"), r = {}; for (const x of J.renders()) r[x.film] = x.running ? `on|${x.started}` : `${x.ok ? "ok" : x.paused ? "paused" : "no"}|${x.started}|${x.preset}`;
  if (R) for (const f in r) { if (!R[f]?.startsWith("on|") || r[f].startsWith("on|") || R[f].split("|")[1] !== r[f].split("|")[1]) continue; const [s, at, preset] = r[f].split("|"); if (["running", "pausing", "stopping", "waiting"].includes(now[f]) || !["preview", "production", "max"].includes(preset) || s === "paused") continue; const name = clean(one("select title from makes where film=?", f)?.title) || f; if (s === "ok") put({ film: f, kind: "ready", title: preset === "preview" ? "New preview pictures are ready" : "The full quality pictures are ready", text: name, go: `live/${f}`, k: `r|${f}|${at}` }); }
  if (JSON.stringify(r) !== JSON.stringify(R)) set("news_renders", r);
  return out;
}
/** one event of the website itself, when it is something the person must act on */
export function from(e) { return !e.ok && e.kind === "youtube" ? add({ kind: "bad", title: e.title, text: e.detail, go: "settings/youtube", k: `e|${e.title}|${Math.floor(e.at / 36e5)}` }) : null; }
