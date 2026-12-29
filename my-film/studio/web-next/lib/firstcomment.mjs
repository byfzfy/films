// The first comment of the channel under its own video. The person says yes to the exact words in the upload window; they are kept here as they were then and posted once, as soon as the video is public.
// YouTube's API can write a comment but its documents (read 2026-12-24) show no way to pin one, so Claude presses Pin in the person's own Chrome (asked for by the director on 2026-12-24). "pinned" is what the page itself showed after loading it again, or what the person said.
import { db, one, q, run, get, event, tell, Bad } from "./core.mjs"; import * as Y from "./youtube.mjs"; import * as N from "./news.mjs"; import * as X from "./sources.mjs";
db.exec("create table if not exists own_comments(upload integer primary key, yt text, text text, state text, comment text, tries integer default 0, why text, made integer, at integer, next integer default 0, pinned integer default 0)"); for (const c of ["ptries integer default 0", "pnext integer default 0", "pwhy text"]) try { db.exec(`alter table own_comments add column ${c}`); } catch { /* it is there already */ }
const PINS = 3, DAY = 864e5;
const up = (id, o) => { const k = Object.keys(o); run(`update own_comments set ${k.map((x) => `${x}=?`).join(",")},at=? where upload=?`, ...Object.values(o), Date.now(), id); };
/** called by the upload itself, with the words the person saw in the window. Videos made for kids have no comments on YouTube */
export function plan(upload, d) { const text = String(d.pinned || "").trim(); if (!text || d.kids) return false; run("insert or ignore into own_comments(upload,text,state,made,at) values(?,?,'waiting',?,?)", upload, text, Date.now(), Date.now()); return true; }
export const of = () => Object.fromEntries(q("select upload,yt,text,state,comment,why,pinned,at,ptries,pwhy from own_comments").map((c) => [c.upload, { ...c, pinning: pin_ === c.upload, byself: c.state === "posted" && !c.pinned && c.ptries < PINS, pinned: !!c.pinned, link: c.comment ? `https://www.youtube.com/watch?v=${c.yt}&lc=${c.comment}` : null }]));
/** YouTube sends its reasons as a small web page */ const plain = (t) => String(t).replace(/<[^>]*>/g, "").replace(/\s+/g, " ").trim().slice(0, 200);
const same = (t) => String(t || "").replace(/\s+/g, " ").trim();
/** a comment of the channel itself with these words. It is always looked for first, so nothing is ever posted twice */
async function there(yt, text) { const me = get("yt_channel")?.id; if (!me) throw new Bad("The channel is not known yet"); Y.units(1); const x = await Y.call("GET", `/youtube/v3/commentThreads?part=snippet&maxResults=100&order=time&textFormat=plainText&videoId=${yt}`); return (x.items || []).find((i) => { const s = i.snippet?.topLevelComment?.snippet || {}; return s.authorChannelId?.value === me && same(s.textOriginal || s.textDisplay) === same(text); })?.id || null; }
/** YouTube's list of comments lags behind and can leave a fresh one out (seen 2026-12-26), so the comment is also asked for by its own number */
async function still(c) { if (await there(c.yt, c.text)) return true; if (!c.comment) return false; Y.units(1); return !!(await Y.call("GET", `/youtube/v3/comments?part=snippet&textFormat=plainText&id=${encodeURIComponent(c.comment)}`)).items?.length; }
async function post(c) {
  up(c.upload, { state: "posting", yt: c.yt, tries: c.tries + 1 }); try {
    let id = await there(c.yt, c.text); if (!id) { Y.units(50); id = (await Y.call("POST", "/youtube/v3/commentThreads?part=snippet", { snippet: { videoId: c.yt, topLevelComment: { snippet: { textOriginal: c.text } } } })).id; } if (!id) throw new Error("YouTube did not confirm the comment");
    up(c.upload, { state: "posted", comment: id, why: null, pnext: Date.now() + 90e3 }); event({ kind: "upload", area: "youtube", title: "Your comment was posted", detail: `youtu.be/${c.yt}: ${c.text}` });
  } catch (e) {
    /* a lost answer may still have posted it: the next round looks first. A clear no from YouTube is final */ const s = e.extra?.status, again = e.extra?.connect || !s || s >= 500 || s === 429 || s === 401 || /quota/i.test(e.message); if (again && c.tries < 12) return up(c.upload, { state: "posting", why: plain(e.message), next: Date.now() + Math.min(60, 2 ** c.tries) * 60e3 });
    up(c.upload, { state: "failed", why: plain(e.message) }); event({ kind: "problem", area: "youtube", title: "The comment could not be posted", detail: plain(e.message), ok: false });
  }
}
const news = (o) => { const m = N.add(o); if (m) tell("news", m); };
let pin_ = 0; /** pins the next comment that waits for it, one at a time. Chrome closed or the Claude limit reached: it waits and costs no try. After three tries the person is asked to press it */
export async function pinNext() {
  if (pin_) return 0; const c = one("select c.*,u.video from own_comments c join uploads u on u.id=c.upload where c.state='posted' and c.pinned=0 and c.ptries<? and c.pnext<=? order by c.made limit 1", PINS, Date.now()); if (!c) return 0;
  pin_ = c.upload; tell("uploads", Y.uploads()); let told = null; const go = `videos/${c.video}/publish`, link = `https://www.youtube.com/watch?v=${c.yt}&lc=${c.comment}`;
  try {
    if (!(await still(c))) { up(c.upload, { ptries: c.ptries + 1, pnext: Date.now() + 10 * 60e3, pwhy: "YouTube does not show the comment yet" }); return 0; }
    const r = await X.pinComment(link, c.text); if (!r.pinned && !(await still(c))) { up(c.upload, { ptries: PINS, pwhy: "The comment is not under the video any more" }); event({ kind: "problem", area: "youtube", title: "The comment is gone after the try to pin it", detail: link, ok: false }); return 0; }
    if (one("select pinned p from own_comments where upload=?", c.upload).p) return 1; if (r.pinned) { up(c.upload, { pinned: 1, pwhy: null }); event({ kind: "upload", area: "youtube", title: "Your comment was pinned", detail: `youtu.be/${c.yt}: ${c.text}` }); told = { kind: "ready", title: "Your comment is up and pinned", text: c.text }; return 1; }
    up(c.upload, { ptries: c.ptries + 1, pnext: Date.now() + 10 * 60e3, pwhy: r.why || "The page did not show it as pinned" });
  } catch (e) { const later = e.extra && (e.extra.later || e.extra.signin || e.extra.limit || e.extra.connect); up(c.upload, { ...(later ? {} : { ptries: c.ptries + 1 }), pnext: Date.now() + (later ? 5 : 10) * 60e3, pwhy: plain(e.message) }); if (later && Date.now() - c.at > DAY) up(c.upload, { ptries: PINS }); }
  finally { pin_ = 0; const n = one("select * from own_comments where upload=?", c.upload); if (!n.pinned && n.ptries >= PINS) told = { kind: "bad", title: "Please pin your comment", text: `It could not be pinned by itself. ${n.pwhy || ""}` }; if (told) news({ ...told, go, k: `comment|${c.upload}|${told.kind}` }); tell("uploads", Y.uploads()); }
  return 0;
}
let on = null; /** asks YouTube which waiting videos are public by now: one free read for all of them. A video that stays private for days is asked for less often */
export function sweep() {
  return (on ||= (async () => {
    const L = q("select c.*,u.youtube_id id,u.video,u.state up,u.updated from own_comments c join uploads u on u.id=c.upload where c.state in ('waiting','posting') and c.next<=? and u.youtube_id is not null and (u.state in ('processing','done') or (u.state='failed' and u.publish_at is not null))", Date.now()); if (!L.length || !Y.state().connected) return 0;
    let n = 0; for (let i = 0; i < L.length; i += 50) { const P = L.slice(i, i + 50); Y.units(1); const S = new Map((await Y.call("GET", `/youtube/v3/videos?part=status&maxResults=50&id=${P.map((c) => c.id).join(",")}`)).items?.map((v) => [v.id, v.status]) || []);
      for (const c of P) { const s = S.get(c.id); if (s && c.up === "failed" && !Y.mend(c.upload, s)) continue; if (!s) { up(c.upload, c.why === "missing" ? { state: "gone", why: null, yt: c.id } : { why: "missing", yt: c.id }); continue; } if (s.madeForKids) { up(c.upload, { state: "failed", yt: c.id, why: "YouTube allows no comments on videos made for kids" }); continue; } if (s.privacyStatus !== "public") { up(c.upload, { yt: c.id, why: null, next: Date.now() - c.made > 2 * 864e5 ? Date.now() + 30 * 60e3 : 0 }); continue; } await post({ ...c, yt: c.id }); n++; } } if (n) tell("uploads", Y.uploads()); return n;
  })().finally(() => (on = null)));
}
/** the person's own presses: try once more after a no, take back what is still waiting, or say that it is pinned */
export function act(b) { const c = one("select * from own_comments where upload=?", +b.id); if (!c) throw new Bad("There is no comment for this upload", 404);
  if (b.do === "again" && c.state === "failed") { up(c.upload, { state: "waiting", tries: 0, next: 0, why: null }); sweep().catch(() => {}); } else if (b.do === "off" && c.state === "waiting") up(c.upload, { state: "off" }); else if (b.do === "pin" && c.state === "posted" && !c.pinned) { up(c.upload, { ptries: 0, pnext: 0, pwhy: null }); pinNext().catch(() => {}); } else if (b.do === "pinned" && c.state === "posted") up(c.upload, { pinned: b.on === false ? 0 : 1 }); else throw new Bad("This is not possible right now", 409); tell("uploads", Y.uploads()); return {}; }
