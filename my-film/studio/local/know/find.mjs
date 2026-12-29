// Finds what the studio already knows: word search (SQLite FTS5) and meaning search (embeddings), ranked together.
//   node studio/local/know/find.mjs "<question>" [--step plan] [--kind scene] [--style stick] [--film x] [--n 6] [--max 6000]
// Prints a JSON list [{source, title, text, score}]. Notes (for example "word search only") go to stderr.
import { open, embed, unblob } from "./lib.mjs";

export const STEPS = "idea story plan scenes sound edit pack fix".split(" "), KINDS = "skill lesson scene plan script".split(" "), STYLES = ["stick", "normal", "blocky"];
const STOP = new Set("a an and are as at be but by can do does for from how i in into is it its me my of on one or our should so some someone somebody something that the their them then there they this to use was we what when where which who why with you your".split(" "));
const words = (q) => [...new Set(String(q).toLowerCase().match(/[\p{L}\p{N}]+/gu) || [])].filter((w) => w.length > 1 && !STOP.has(w)).slice(0, 24);
// words in the question that name a picture: scenes that show it rank higher
const FACETS = [[/\b(close|close[- ]?up|near)\b/i, /close-up|medium close/], [/\b(wide|far)\b/i, /wide shot/], [/\b(night|dark|evening)\b/i, /\(at night/], [/\blow (angle|camera)\b|\bfrom below\b/i, /low angle/], [/\bhigh (angle|camera)\b|\bfrom above\b/i, /high angle/],
  ...["push", "pull", "hold", "orbit", "crane", "track", "whip", "rack"].map((m) => [new RegExp(`\\b${m}(s|ing)?\\b`, "i"), new RegExp(`Camera: [^.]*\\b${m}\\b`)])];
let VEC = { t: "", m: null };
const vectors = (db) => { const t = JSON.stringify(db.prepare("SELECT count(*) n, max(rowid) m FROM vec").get()); if (VEC.t !== t) VEC = { t, m: new Map(db.prepare("SELECT vkey, v FROM vec").all().map((r) => [r.vkey, unblob(r.v)])) }; return VEC.m; };

/** o: { step, kind, style, film, n = 6, max = 6000, words: true = no embeddings }. Returns { results, mode, note } */
export async function find(question, o = {}) {
  const n = Math.max(1, Math.min(30, +o.n || 6)), max = Math.max(500, +o.max || 6000);
  for (const [k, L] of [["step", STEPS], ["kind", KINDS], ["style", STYLES]]) if (o[k] && !L.includes(o[k])) throw new Error(`--${k} must be one of: ${L.join(", ")}`);
  const W = words(question); if (!W.length) throw new Error("write a question with at least one real word");
  const db = open(); if (!db) throw new Error("there is no index yet. Run: node studio/local/know/build.mjs");
  const where = [], args = [];
  if (o.step) { where.push("d.steps LIKE ?"); args.push(`%,${o.step},%`); }
  if (o.kind) { where.push("d.kind = ?"); args.push(o.kind); }
  if (o.style) { where.push("d.style IN ('', ?)"); args.push(o.style); }
  if (o.film) { where.push("(d.film IN ('', ?))"); args.push(o.film); }
  const sql = where.length ? ` AND ${where.join(" AND ")}` : "", POOL = 60;
  const score = new Map(), add = (id, rank, w) => score.set(id, (score.get(id) || 0) + w / (30 + rank));
  db.prepare(`SELECT d.id FROM fts JOIN docs d ON d.id = fts.rowid WHERE fts MATCH ?${sql} ORDER BY bm25(fts, 3.0, 1.0) LIMIT ${POOL}`).all(W.map((w) => `"${w}"`).join(" OR "), ...args).forEach((r, i) => add(r.id, i, 1));
  let mode = "words and meaning", note = "";
  if (o.words) mode = "words only";
  else try {
    const V = vectors(db); if (!V.size) throw new Error("no vectors in the index");
    const [q] = await embed([question], "search_query", +o.timeout || 5000);
    const list = [];
    for (const r of db.prepare(`SELECT d.id, d.vkey FROM docs d WHERE 1${sql}`).iterate(...args)) { const v = V.get(r.vkey); if (!v) continue; let s = 0; for (let i = 0; i < q.length; i++) s += q[i] * v[i]; list.push([r.id, s]); }
    list.sort((a, b) => b[1] - a[1]).slice(0, POOL).forEach(([id], i) => add(id, i, 1));
  } catch (e) { mode = "words only"; note = `word search only: meaning search is off (${e.name === "TimeoutError" ? "Ollama did not answer in time" : e.cause?.code || e.message})`; }
  const get = db.prepare("SELECT source, kind, title, body, extra, film, boost FROM docs WHERE id=?");
  const want = FACETS.filter(([q]) => q.test(question)).map(([, has]) => has);
  if (want.length && (!o.kind || o.kind === "scene")) {
    // every scene that matches is a candidate, also when the word and meaning pools missed it
    const rows = db.prepare(`SELECT d.id, d.body FROM docs d WHERE d.kind = 'scene'${sql}`).all(...args).map((r) => [r.id, want.filter((w) => w.test(r.body)).length]).filter(([, k]) => k);
    const rel = new Map(); db.prepare(`SELECT d.id FROM fts JOIN docs d ON d.id = fts.rowid WHERE fts MATCH ?${sql} AND d.kind='scene' ORDER BY bm25(fts, 3.0, 1.0)`).all(W.map((w) => `"${w}"`).join(" OR "), ...args).forEach((r, i) => rel.set(r.id, i));
    rows.sort((a, b) => b[1] - a[1] || (rel.get(a[0]) ?? 1e9) - (rel.get(b[0]) ?? 1e9)).slice(0, POOL).forEach(([id, k], i) => add(id, i, k / want.length));
    for (const [id, k] of rows) if (score.has(id)) score.set(id, score.get(id) * (1 + (0.6 * k) / want.length));
  }
  const all = [...score].map(([id, s]) => { const d = get.get(id); return { ...d, s: s * d.boost }; }).sort((a, b) => b.s - a.s);
  db.close();
  // not six pieces of one file, and three scene examples should come from more than one film
  const per = {}, pick = [], rest = [];
  for (const d of all) { const k = d.source.split("#")[0], f = d.kind === "scene" ? `film:${d.film}` : k; if ((per[k] || 0) >= (d.kind === "lesson" || d.kind === "scene" ? 4 : 2) || (per[f] || 0) >= 2) { rest.push(d); continue; } per[k] = (per[k] || 0) + 1; if (f !== k) per[f] = (per[f] || 0) + 1; pick.push(d); if (pick.length === n) break; }
  pick.push(...rest.slice(0, n - pick.length));
  // share the character budget: short results give their rest to the long ones
  const full = pick.map((d) => (d.extra ? `${d.body}\n${d.extra}` : d.body).trim()), room = full.map(() => 0);
  let left = max; const order = full.map((t, i) => i).sort((a, b) => full[a].length - full[b].length);
  order.forEach((i, k) => { room[i] = Math.min(full[i].length, Math.floor(left / (order.length - k))); left -= room[i]; });
  const results = pick.map((d, i) => ({ source: d.source, title: d.title, text: full[i].length > room[i] ? `${full[i].slice(0, Math.max(0, room[i] - 4))} ...` : full[i], score: Math.round(d.s * 1000) / 1000 }));
  return { results, mode, note };
}

if (process.argv[1]?.replace(/\\/g, "/").endsWith("/know/find.mjs")) {
  const o = {}, q = []; const a = process.argv.slice(2);
  for (let i = 0; i < a.length; i++) if (a[i] === "--words") o.words = true; else if (a[i].startsWith("--")) o[a[i].slice(2)] = a[++i]; else q.push(a[i]);
  find(q.join(" "), o).then((r) => { if (r.note) console.error(`know: ${r.note}`); console.log(JSON.stringify(r.results, null, 1)); }).catch((e) => { console.error(`know find: ${e.message}`); console.log("[]"); process.exit(1); });
}
