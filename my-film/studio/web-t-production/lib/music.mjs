// The director's own songs, only for Stickman videos. The songs stay on this PC, outside OneDrive. What a song is made of is measured once by studio/tools/music_analyze.py; what a film uses is in src/films/<film>/music.json.
// The rules and the shape of every file: research/stick-music/CONTRACT.md. This file never imports make.mjs or live.mjs: they import it.
import fs from "node:fs"; import { createHash } from "node:crypto"; import { spawnSync } from "node:child_process";
import { ROOT, q, one, run, readJson, atomic, event, tell, Bad } from "./core.mjs"; import * as J from "./jobs.mjs"; import { styleOf } from "./limits.mjs"; import { nameOf } from "./styles.mjs";
export const HOME = (process.env.STUDIO_MUSIC || "C:/Users/gabri/studio-music").replaceAll("\\", "/"), MAX = +(process.env.STUDIO_MUSIC_MAX || 300e6), PIECE = 8 * 1024 * 1024, LEAST = 5, EXT = ["mp3", "wav", "m4a", "flac"], SYNC = ["auto", "beat", "feel", "bed"];
const PY = "D:/studio/venvs/audio/Scripts/python.exe", TOOL = process.env.STUDIO_MUSIC_TOOL || `${ROOT}/studio/tools/music_analyze.py`, FIT = process.env.STUDIO_MUSIC_FIT || `${ROOT}/studio/tools/music_fit.py`, IN = `${HOME}/.in`;
const T = () => Date.now(), stat = (p) => { try { return fs.statSync(p); } catch { return null; } }, ls = (p) => { try { return fs.readdirSync(p); } catch { return []; } }, at = (id) => `${HOME}/${id}`, okId = (id) => { if (!/^[0-9a-f]{12}$/.test(id || "") || !stat(`${at(id)}/song.json`)) throw new Bad("This song is not in your library", 404); return id; }, mb = (n) => `${Math.round(n / 1e6)} MB`;
const row = (f) => one("select title,want from makes where film=?", f), wantOf = (f) => { try { return JSON.parse(row(f)?.want || "null") || readJson(`${ROOT}/src/films/${f}/want.json`) || {}; } catch { return {}; } }, file = (f) => `${ROOT}/src/films/${f}/music.json`;

// ---- the library
const save = (id, o) => { const s = { ...readJson(`${at(id)}/song.json`, {}), ...o }; atomic(`${at(id)}/song.json`, JSON.stringify(s, null, 1)); tell("music", { id }); return s; }, seen = new Map();
/** the measured song. It is read again only when the file changed */
const measured = (id) => { const p = `${at(id)}/analysis.json`, s = stat(p); if (!s) return null; const h = seen.get(id); if (h?.t === s.mtimeMs) return h.d; const d = readJson(p); if (d) seen.set(id, { t: s.mtimeMs, d }); return d; };
/** every film that has a song, with the song: also films in the Trash, because they can come back */
const using = () => { const M = new Map(), add = (f, id, title) => id && M.set(f, { film: f, id, title: title || f }); for (const m of q("select film,title,want from makes")) try { add(m.film, JSON.parse(m.want)?.track?.id, m.title); } catch { /* no instructions */ } for (const f of ls(`${ROOT}/src/films`)) { const x = readJson(file(f)); if (x?.id) add(f, x.id, row(f)?.title || readJson(`${ROOT}/src/films/${f}/render.json`)?.title); }
  /* a project in the Trash has left both places: its choice is read in the folder it was moved to */ for (const t of q("select id,k,title,data from trash")) try { for (const i of JSON.parse(t.data).items || []) if (/\/src\/films\/[^/]+$/i.test(String(i.from).replaceAll("\\", "/"))) { const id = readJson(`${i.to}/music.json`)?.id || readJson(`${i.to}/want.json`)?.track?.id; if (id) M.set(`trash|${t.id}`, { film: t.k, id, title: `${t.title} (in the Trash)` }); } } catch { /* a broken row names no song */ }
  return [...M.values()]; };
const short = (a) => a && { dur: a.dur, bpm: a.bpm, bpm_sure: a.bpm_sure, steady: a.steady, drop: a.best_drop == null ? null : a.drops?.[a.best_drop]?.t ?? null, say: a.say || [], unsure: a.unsure || [] };
const one_ = (id, U = using()) => { const s = readJson(`${at(id)}/song.json`); return s && { id, name: s.name, ext: s.ext, bytes: s.bytes, added: s.added, state: s.state, error: s.error || "", films: U.filter((x) => x.id === id).map(({ film, title }) => ({ film, title })), ...(s.state === "ready" ? short(measured(id)) : {}) }; };
export const list = () => { const U = using(); return ls(HOME).filter((x) => /^[0-9a-f]{12}$/.test(x)).map((x) => one_(x, U)).filter(Boolean).sort((a, b) => b.added - a.added); };
/** one song with everything the picture of it needs */
export const get = (id) => { okId(id); const a = measured(id), s = one_(id); return s.state !== "ready" || !a ? s : { ...s, peaks: a.peaks, sections: a.sections, drops: a.drops, best_drop: a.best_drop, builds: a.builds, breaks: a.breaks, bars: a.bars, lufs: a.lufs }; };
export const playFile = (id) => { const p = `${at(okId(id))}/play.m4a`; if (!stat(p)) throw new Bad("This song cannot be played yet", 404); return p; };

const WRONG = "This is not a music file. Its name says so, but its content does not";
/** what the file really is, read from its first bytes. The name alone proves nothing */
const kindOf = (b) => { const s = b.toString("latin1"); if (s.startsWith("fLaC")) return "flac"; if (/^(RIFF|RF64)/.test(s) && s.slice(8, 12) === "WAVE") return "wav"; if (s.slice(4, 8) === "ftyp") return "m4a"; if (s.startsWith("ID3") || (b[0] === 0xff && (b[1] & 0xe0) === 0xe0 && (b[1] & 0x06) !== 0)) return "mp3"; return null; };
const part = (k) => { if (!/^[\w-]{8,64}$/.test(k || "")) throw new Bad("bad request"); return `${IN}/${k}.part`; }, busy = new Set();
/** how much of a file has already arrived: an upload that was cut off goes on there */
export const arrived = (k) => ({ at: stat(part(k))?.size || 0, piece: PIECE });
export const drop = (k) => { const p = part(k); if (!busy.has(p)) fs.rmSync(p, { force: true }); return {}; };
/** one piece of a file, raw bytes straight to the disk. o = {name, size, at, key}. The last piece answers with the song */
export async function take(rq, o) {
  const name = String(o.name || "").normalize("NFC").replace(/[\u0000-\u001f\\/]/g, " ").trim(), ext = (name.match(/\.(\w+)$/)?.[1] || "").toLowerCase(), size = +o.size, from = +o.at || 0, no = (m, c) => { rq.resume(); throw new Bad(m, c); }; let p; try { p = part(o.key); } catch { no("bad request"); }
  if (!EXT.includes(ext)) no("Only MP3, WAV, M4A and FLAC files can be used as music"); if (!(size > 0)) no("This file is empty"); if (size > MAX) no(`This file has ${mb(size)}. A song can have ${mb(MAX)} at most`, 413); if (busy.has(p)) no("This file is already on its way", 409);
  busy.add(p);
  try {
    fs.mkdirSync(IN, { recursive: true }); if (from === 0) { const d = fs.statfsSync(HOME); if (d.bavail * d.bsize < size * 4 + 2e9) no("There is not enough free space on this computer for another song", 507); for (const x of ls(IN)) if (T() - (stat(`${IN}/${x}`)?.mtimeMs || 0) > 864e5) fs.rmSync(`${IN}/${x}`, { force: true }); }
    const have = stat(p)?.size || 0; if (from !== have) { rq.resume(); return { at: have }; }
    let n = have, head = have ? null : Buffer.alloc(0), lost = null; const out = fs.createWriteStream(p, { flags: have ? "a" : "w" }), end = () => new Promise((r) => (out.destroyed ? r() : (out.once("close", r), out.end()))); out.on("error", (e) => (lost = e));
    /* a file that is refused is still read to the end of this piece: closing early would show the person a broken connection instead of the reason */ let bad = null; try { for await (const b of rq) { if (bad || lost) continue; n += b.length; if (n > size || n - have > PIECE * 2) { bad = new Bad("too large", 413); continue; } if (head && head.length < 12) { head = Buffer.concat([head, b.subarray(0, 16)]); if (head.length >= 12 && !kindOf(head)) { bad = new Bad(WRONG); continue; } } if (!out.write(b)) await new Promise((r) => { out.once("drain", r); out.once("close", r); }); } }
    catch { await end(); throw new Bad("The upload was cut off", 499); }
    await end(); if (bad) { fs.rmSync(p, { force: true }); throw bad; } if (lost) throw new Bad("The song could not be saved on this computer", 507); if (n < size) return { at: n }; return { at: n, song: await arrive(p, name, ext) };
  } finally { busy.delete(p); }
}
async function arrive(p, name, ext) {
  const f = await fs.promises.open(p), b = Buffer.alloc(16); await f.read(b, 0, 16, 0); await f.close(); const kind = kindOf(b); if (!kind) { fs.rmSync(p, { force: true }); throw new Bad(WRONG); } ext = kind;
  const h = createHash("sha256"); for await (const x of fs.createReadStream(p)) h.update(x); const id = h.digest("hex").slice(0, 12), old = readJson(`${at(id)}/song.json`);
  if (old && old.state !== "failed") { fs.rmSync(p, { force: true }); return { ...one_(id), again: true }; }
  fs.mkdirSync(at(id), { recursive: true }); const bytes = fs.statSync(p).size, title = name.replace(/\.\w+$/, "").trim().slice(0, 90) || "Song"; fs.renameSync(p, `${at(id)}/original.${ext}`); atomic(`${at(id)}/song.json`, JSON.stringify({ id, name: title, ext, bytes, added: T(), state: "reading", error: "", note: "" }, null, 1));
  event({ kind: "music", area: "music", title: `Song uploaded: ${title}`, detail: "It stays on this computer. Only use songs you have the right to use." }); next(); tell("music", { id }); return one_(id);
}

// ---- measuring: one song at a time, as a normal job without a window
const songOf = (j) => { try { return (typeof j.args === "string" ? JSON.parse(j.args) : j.args)?.song; } catch { return null; } };
function next() { if (one("select 1 from jobs where kind='music' and state='running'")) return; const s = ls(HOME).filter((x) => /^[0-9a-f]{12}$/.test(x)).map((x) => readJson(`${at(x)}/song.json`)).filter((x) => x?.state === "reading").sort((a, b) => a.added - b.added)[0]; if (s) J.launch({ kind: "music", title: `Measure the song "${s.name}"`, cmd: PY, args: ["-X", "utf8", "-I", TOOL, at(s.id)], env: { STUDIO_MUSIC: HOME }, extra: { song: s.id } }); }
J.onEnd((j) => { if (j.kind !== "music") return; const id = songOf(j); try { if (id && readJson(`${at(id)}/song.json`)?.state === "reading") { const a = measured(id), bad = j.state !== "done" || !a || !stat(`${at(id)}/play.m4a`), line = J.tail(j.id, 1500).trim().split("\n").pop()?.trim() || ""; save(id, bad ? { state: "failed", error: /^[A-Z][^{}\\]{8,180}$/.test(line) && !/^(STEP|Traceback)|Error:/.test(line) ? line : "This file could not be read as music. Try another file, or save it as MP3 or WAV first" } : a.dur < LEAST ? { state: "failed", error: `This song is shorter than ${LEAST} seconds` } : { state: "ready", error: "" }); } } catch (e) { console.error("music:", e); } next(); });
/** at the start of the website: a song whose measuring was lost is measured again */ export const boot = () => { try { next(); } catch (e) { console.error("music:", e); } };
export const again = (id) => { okId(id); if (readJson(`${at(id)}/song.json`).state === "failed") { save(id, { state: "reading", error: "" }); next(); } return one_(id); };
export const rename = (id, name) => { okId(id); const n = String(name || "").trim().replace(/\s+/g, " ").slice(0, 90); if (!n) throw new Bad("Write a name"); save(id, { name: n }); return one_(id); };
export function remove(id) {
  okId(id); const U = using().filter((x) => x.id === id), s = readJson(`${at(id)}/song.json`); if (U.length) throw new Bad(`This song is used by ${U.slice(0, 3).map((x) => `"${x.title}"`).join(", ")}${U.length > 3 ? ` and ${U.length - 3} more` : ""}. Choose another song there first${U.some((x) => x.title.endsWith("(in the Trash)")) ? ", or delete what is in the Trash for good" : ""}`, 409);
  for (const j of q("select id,args from jobs where kind='music' and state='running'")) if (songOf(j) === id) J.stop(j.id); seen.delete(id); fs.rmSync(at(id), { recursive: true, force: true, maxRetries: 12, retryDelay: 150 }); event({ kind: "music", area: "music", title: `Song removed from your library: ${s.name}` }); tell("music", { id }); return {};
}

// ---- the song of one film
/** the choice, checked. null = no music. Anything that does not fit is an error, never left out quietly */
export function clean(t, style) {
  if (t == null || t === "" || (typeof t === "object" && !t.id)) return null; if (typeof t !== "object") throw new Bad("bad request"); if (style !== "stick") throw new Bad(`Your own music is only for Stickman videos, not for ${nameOf(style) || "this style"}. Nothing was started.`);
  const s = one_(okId(String(t.id)), []); if (s.state !== "ready") throw new Bad(s.state === "failed" ? `The song "${s.name}" could not be read. Choose another one` : `The song "${s.name}" is still being measured. Wait a moment`, 409);
  const r = (x) => Math.round(+x * 1000) / 1000, from = t.from == null ? 0 : r(t.from), to = t.to == null ? s.dur : r(t.to), volume = t.volume == null ? 70 : Math.round(+t.volume), sync = t.sync || "auto";
  if (![from, to, volume].every(Number.isFinite) || from < 0 || to > s.dur + 0.06) throw new Bad("The start or the end is outside the song"); if (to - from < LEAST - 0.001) throw new Bad(`The part must be at least ${LEAST} seconds long`); if (volume < 0 || volume > 100) throw new Bad("The volume goes from 0 to 100"); if (!SYNC.includes(sync)) throw new Bad("This way to follow the music does not exist"); return { id: s.id, name: s.name, from, to: Math.min(to, s.dur), volume, sync };
}
export const of = (f) => readJson(file(f)), hasMusic = (f) => !!of(f);
/** writes the instructions too, so a song survives a restart, a copy and every later step */
const remember = (f, t) => { const w = wantOf(f), o = JSON.stringify(w); if (t) w.track = t; else delete w.track; if (JSON.stringify(w) === o) return; if (row(f)) run("update makes set want=? where film=?", JSON.stringify(w), f); if (stat(`${ROOT}/src/films/${f}/want.json`)) atomic(`${ROOT}/src/films/${f}/want.json`, JSON.stringify(w, null, 1)); };
/** the measured song in the time of the film: beatmap.json and MUSIC.md. null, or what went wrong (written down as a problem, never thrown) */
export function fit(f) { if (!of(f)) return null; const r = spawnSync("python", ["-X", "utf8", "-I", FIT, f], { cwd: ROOT, windowsHide: true, encoding: "utf8", timeout: 60e3, env: { ...process.env, STUDIO_MUSIC: HOME } }); if (r.status === 0) return null; const why = String(r.stderr || r.error?.message || r.stdout || "").trim().split("\n").pop().slice(0, 300) || "unknown"; event({ kind: "problem", area: f, title: "The song could not be laid under the video", detail: why, ok: false }); return why; }
export function put(f, track) {
  const d = `${ROOT}/src/films/${f}`; if (!/^[a-z][\w-]*$/.test(f || "") || !stat(d)) throw new Bad("this project was not found", 404); const t = clean(track, styleOf(f)); remember(f, t);
  if (!t) { fs.rmSync(file(f), { force: true }); /* a map made from a song goes with it; older maps stay */ if (readJson(`${d}/beatmap.json`)?.song) for (const x of ["beatmap.json", "MUSIC.md", "score.json"]) fs.rmSync(`${d}/${x}`, { force: true }); return null; }
  if (of(f)?.id && of(f).id !== t.id) fs.rmSync(`${d}/score.json`, { force: true }); atomic(file(f), JSON.stringify({ v: 1, ...t, at: T() }, null, 1)); fit(f); return of(f);
}
/** may the song of this project be changed? null, or the sentence why not */
const closed = (f) => { if (!/^[a-z][\w-]*$/.test(f || "") || !stat(`${ROOT}/src/films/${f}`)) return "This project was not found"; if (styleOf(f) !== "stick") return "Your own music is only for Stickman videos"; return [readJson(`${ROOT}/src/films/${f}/style.json`)?.style, wantOf(f).animation].includes("stick") ? null : "This is one of the older flat stick figure films. Its sound stays as it is"; };
export const view = (f) => { const no = closed(f); return { film: f, can: !no, why: no || "", track: no ? null : of(f), ...(no ? {} : { seconds: wantOf(f).seconds || null, long: wantOf(f).kind === "long" }) }; };
/** another song, part, volume or way to follow it. what: "none", "mix" (only the volume) or "sync" (the pictures have to follow). before = the choice until now */
export function change(f, track) {
  const no = closed(f); if (no) throw new Bad(no, 409); const before = of(f), t = clean(track, "stick"), k = (x, L) => JSON.stringify(L.map((y) => x?.[y] ?? null)), HOW = ["id", "from", "to", "sync"], what = k(before, HOW) !== k(t, HOW) ? "sync" : k(before, ["volume"]) !== k(t, ["volume"]) ? "mix" : "none"; if (what === "none") return { what, track: before, before };
  put(f, t); event({ kind: "music", area: f, title: t ? `Music of this video: ${t.name}` : "This video has no music now" }); tell("music", { film: f }); return { what, track: of(f), before };
}
/** for the approval page and the upload text. Nobody has checked the rights, and it never says so */
export const rights = (f) => { const t = of(f); return t ? `This video uses "${t.name}", a song you uploaded. Nobody checked its rights. If the song belongs to somebody else, YouTube can give the money of the video to the owner or block the video.` : ""; };
