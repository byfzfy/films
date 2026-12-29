// What the person writes into the big text boxes, kept on this computer while they write: the text that is in a box now, and every earlier one.
// Nothing is ever cut here. A text over the limit is stored too, it only cannot be sent. Older drafts go away only when the person removes them.
import { db, q, one, run, tell, Bad } from "./core.mjs"; import { LIMIT } from "./limits.mjs";
db.exec("create table if not exists prompt_drafts(id integer primary key, box text not null, text text not null, chars integer, made integer, at integer, used integer, film text, now integer default 0); create index if not exists prompt_drafts_box on prompt_drafts(box,at)");
/** far above the limit, so that a text that is too long is still kept and can be shortened */ export const MOST = 4e6; const SHOWN = 200;
const okBox = (b) => { b = String(b || ""); if (!b || b.length > 200 || /[\u0000-\u001f]/.test(b)) throw new Bad("This text box does not exist"); return b; }, rowOf = (id) => one("select * from prompt_drafts where id=?", +id || 0), off = (box) => run("update prompt_drafts set now=0 where box=? and now=1", box);
const words = (b) => { if (typeof b.text !== "string") throw new Bad("There is no text"); if (b.text.length > MOST) throw new Bad(`This text has ${b.text.length.toLocaleString("en")} characters. That is too much to keep.`, 413); return b.text; };
/** a big part of the old text is gone (deleted, or other words were pasted over it): then the old one stays as an entry of its own */
export function replaced(a, b) { if (a.length < 200) return false; const m = Math.min(a.length, b.length); let i = 0, j = 0; while (i < m && a[i] === b[i]) i++; while (j < m - i && a[a.length - 1 - j] === b[b.length - 1 - j]) j++; const lost = a.length - i - j; return lost >= 200 && lost > a.length / 3; }
export function list(box) {
  box = okBox(box);
  return { limit: LIMIT, now: one("select id,text,at from prompt_drafts where box=? and now=1 order by at desc limit 1", box) || null, total: one("select count(*) n from prompt_drafts where box=?", box).n, list: q("select d.id,d.at,d.made,d.chars,substr(d.text,1,600) start,d.used,d.film,m.title from prompt_drafts d left join makes m on m.film=d.film where d.box=? order by d.at desc, d.id desc limit ?", box, SHOWN).map((r) => ({ ...r, start: r.start.trim().replace(/\s+/g, " ").slice(0, 160) })) };
}
export function text(id) { const r = rowOf(id); if (!r) throw new Bad("This draft is not there any more", 404); return { id: r.id, box: r.box, text: r.text, at: r.at }; }
/** aside = keep it as an earlier text, it is not what is in the box now */
function save(b) {
  const box = okBox(b.box), t = words(b), T = Date.now(), now = b.aside ? 0 : 1; if (!t.trim()) { if (now) off(box); return { id: null, at: T, chars: t.length }; }
  let r = b.id ? rowOf(b.id) : null, split = false; if (r && (r.box !== box || r.used)) r = null;
  if (r && r.text !== t) { /* another device wrote into the same draft since this one last saw it: both texts stay */ split = b.base != null && r.at > +b.base; if (split || replaced(r.text, t)) r = null; }
  r ||= one("select * from prompt_drafts where box=? and used is null and text=? order by at desc limit 1", box, t); const at = Math.max(T, (r?.at || 0) + 1); if (now) off(box); let id = r?.id;
  if (r) run("update prompt_drafts set text=?,chars=?,at=?,now=? where id=?", t, t.length, at, now || (r.now && b.id === r.id ? 1 : 0), id); else id = Number(run("insert into prompt_drafts(box,text,chars,made,at,now) values(?,?,?,?,?,?)", box, t, t.length, T, at, now).lastInsertRowid);
  return { id, at, chars: t.length, ...(split ? { split: true } : {}) };
}
/** a video or a job was started with exactly this text */
function used(b) {
  const T = Date.now(), film = b.film ? String(b.film).slice(0, 80) : null, t = b.text == null ? null : words(b); let r = b.id ? rowOf(b.id) : null; if (t == null && !r) throw new Bad("This draft is not there any more", 404); if (r && t != null && r.text !== t) r = null;
  const box = r?.box || okBox(b.box); if (t != null) r ||= one("select * from prompt_drafts where box=? and used is null and text=? order by at desc limit 1", box, t); if (r) run("update prompt_drafts set used=?,film=?,now=0 where id=?", T, film, r.id); else if (t.trim()) run("insert into prompt_drafts(box,text,chars,made,at,used,film,now) values(?,?,?,?,?,?,?,0)", box, t, t.length, T, T, T, film); return { box };
}
const DO = { save: (b) => save(b), used, empty: (b) => (off(okBox(b.box)), {}), remove: (b) => { const r = rowOf(b.id); if (!r) throw new Bad("This draft is not there any more", 404); run("delete from prompt_drafts where id=?", r.id); return { box: r.box }; } };
export function act(b) { const f = Object.hasOwn(DO, b.do) && DO[b.do]; if (!f) throw new Bad("unknown button"); const { box, ...r } = f(b); /* every open page hears it, so the phone and the computer show the same */ tell("drafts", { box: box || String(b.box), from: String(b.from || "").slice(0, 20) }); return r; }
