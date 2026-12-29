// The edit of a film made on the timeline: src/films/<film>/edit.json. No file = the video as it was made. The scenes themselves are never changed.
// view(film) gives everything the timeline and the preview need; act(film, {do, ...}) changes it. The rules are in src/studio/EditPlan.ts, the export reads the same file (studio/render/render.py, step 3b).
// Every step is kept in the table "edits": gone 0 = in use, 1 = undone (redo brings it back), 2 = undone and then replaced by something new (only history).
import { spawn } from "node:child_process"; import fs from "node:fs"; import path from "node:path"; import { ROOT, CACHE, db, q, one, run, readJson, atomic, tell, Bad } from "./core.mjs"; import { blank, change, plan, settle } from "../../../src/studio/EditPlan.ts"; import { soundOf } from "../../render/edit_plan.mjs";
db.exec("create table if not exists edits(id integer primary key, film text, at integer, what text, source text, edit text, gone integer default 0); create index if not exists edits_film on edits(film, gone, id)");
const dir = (f) => `${ROOT}/src/films/${f}`, fileOf = (f) => `${dir(f)}/edit.json`, making = new Map(), failed = new Map();
const filmOf = (f) => { if (!/^[\w-]+$/.test(f || "") || !fs.existsSync(dir(f))) throw new Bad("this video was not found", 404); const F = readJson(`${dir(f)}/film.json`); if (!F?.shots?.length) throw new Bad("The scenes of this video are not made yet, so there is nothing to cut", 409); return F; };
const text = (e) => (e ? JSON.stringify(e) : ""), top = (f) => one("select * from edits where film=? and gone=0 order by id desc limit 1", f);
/** the edit in use. When somebody changed the file by hand (or Claude did), that becomes a step of its own, so undo still works */
function now(f, F) { const p = fileOf(f); let raw = null; if (fs.existsSync(p)) { raw = readJson(p); if (!raw) throw new Bad("edit.json cannot be read. Undo the last change, or repair the file.", 409); } const t = top(f), kept = t?.edit ? JSON.parse(t.edit) : null, e = settle(raw, F), same = text(e) === text(settle(kept, F)); if (!same) { run("update edits set gone=2 where film=? and gone=1", f); run("insert into edits(film,at,what,source,edit) values(?,?,?,?,?)", f, Date.now(), raw ? "Changed outside the timeline" : "The edit was removed", "file", raw ? text(e) : ""); } return e; }
const bare = (e, F) => text(e) === text(blank(F));
function save(f, F, e) { const p = fileOf(f); if (bare(e, F)) fs.rmSync(p, { force: true }); else atomic(p, JSON.stringify(e, null, 1)); }
/** the edited sound for the preview is made in the background. The page hears about it when it is ready */
function sound(f, P, F) {
  const S = soundOf(f, P, F.total, CACHE); if (!S) return null; const o = { url: `/m/pub/${f}/edit/${S.name}.mp4`, ready: fs.existsSync(S.mp4), problem: S.stems ? failed.get(S.name) || null : "The separate voice and sound tracks of this video are missing. Mix its sound once, then cuts and volumes can be heard." };
  if (!o.ready && S.stems && !failed.has(S.name) && !making.has(S.name)) {
    fs.mkdirSync(path.dirname(S.wav), { recursive: true }); const job = `${path.dirname(S.wav)}/${S.name}.json`; fs.writeFileSync(job, JSON.stringify(S)); let err = ""; const p = spawn("D:/studio/venvs/audio/Scripts/python", ["-I", "studio/editor/edit_sound.py", job], { cwd: ROOT, windowsHide: true }); making.set(S.name, p); p.stderr.on("data", (d) => (err += d));
    const end = (bad) => { if (!making.delete(S.name)) return; if (bad) failed.set(S.name, `The edited sound could not be made: ${bad.trim().split("\n").at(-1).slice(0, 200)}`); else tidy(f, S.name); tell("edit", { film: f }); }; p.on("error", (e) => end(e.message)); p.on("close", (c) => end(c ? err || `code ${c}` : ""));
  }
  return o;
}
/** keeps the eight newest edited sounds of a film */
function tidy(f, keep) { const d = `${CACHE}/${f}/edit`, L = fs.readdirSync(d).filter((x) => /^sound-[0-9a-f]+\.wav$/.test(x)).map((x) => ({ x, at: fs.statSync(`${d}/${x}`).mtimeMs })).sort((a, b) => b.at - a.at).slice(8); for (const { x } of L) if (!x.startsWith(keep)) for (const e of [".wav", ".mp4", ".json"]) fs.rmSync(`${d}/${x.slice(0, -4)}${e}`, { force: true }); }
export function soundFile(f, x) { if (!/^[\w-]+$/.test(f || "") || !/^edit\/sound-[0-9a-f]+\.mp4$/.test(x)) throw new Bad("not found", 404); const p = `${CACHE}/${f}/${x}`; if (!fs.existsSync(p)) throw new Bad("not found", 404); return p; }
export function view(f) {
  const F = filmOf(f), e = now(f, F), P = plan(e, F), t = top(f), re = one("select what from edits where film=? and gone=1 order by id limit 1", f), n = (k) => F.shots.findIndex((s) => s.k === k) + 1;
  return { film: f, changed: P.changed, edited: !bare(e, F), total: P.total, before: F.total, edit: e, plan: P, clips: P.pieces.map((p) => ({ id: p.id, k: p.k, scene: n(p.k), from: p.from, to: p.to, start: p.out, end: p.out + p.n })), out: F.shots.filter((s) => !P.pieces.some((p) => p.k === s.k)).map((s) => s.k), made: { total: F.total, shots: F.shots.map((s) => ({ k: s.k, f: s.f, d: s.d })), lines: F.lines.map((l) => ({ id: l.id, f: l.f, n: l.n, t: l.t, words: l.words })) }, sound: sound(f, P, F), undo: t?.what || null, redo: re?.what || null, rev: `${t?.id || 0}-${re ? 1 : 0}` };
}
export function act(f, body = {}) {
  const F = filmOf(f), e = now(f, F), src = String(body.source || "website").slice(0, 40);
  if (body.do === "undo") { const t = top(f); if (!t) throw new Bad("There is nothing to undo", 409); run("update edits set gone=1 where id=?", t.id); const u = top(f); save(f, F, settle(u?.edit ? JSON.parse(u.edit) : null, F)); }
  else if (body.do === "redo") { const t = one("select * from edits where film=? and gone=1 order by id limit 1", f); if (!t) throw new Bad("There is nothing to redo", 409); run("update edits set gone=0 where id=?", t.id); save(f, F, settle(t.edit ? JSON.parse(t.edit) : null, F)); }
  else { let r; try { r = change(e, F, body); } catch (x) { throw new Bad(x.message); } if (text(r.edit) !== text(e)) { run("update edits set gone=2 where film=? and gone=1", f); run("insert into edits(film,at,what,source,edit) values(?,?,?,?,?)", f, Date.now(), r.what, src, bare(r.edit, F) ? "" : text(r.edit)); save(f, F, r.edit); } }
  tell("edit", { film: f }); return view(f);
}
export const history = (f, n = 40) => q("select id,at,what,source,gone from edits where film=? and gone<2 order by id desc limit ?", f, n);
