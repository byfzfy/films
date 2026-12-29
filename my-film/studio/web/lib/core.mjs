// Paths, database, events and small helpers shared by the website server and the command line tool.
// The studio's files are the truth. The database only holds the index, history, tasks, jobs and logins. It lives outside OneDrive.
import { DatabaseSync } from "node:sqlite"; import { createHash, randomBytes } from "node:crypto"; import fs from "node:fs"; import path from "node:path"; import os from "node:os"; import { fileURLToPath } from "node:url";
export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../.."), DATA = process.env.STUDIO_WEB_DATA || "D:/studio/web-data", CACHE = process.env.STUDIO_CACHE || "C:/Users/gabri/studio-cache", HOME = os.homedir(), FF = "D:/studio/tools/ffmpeg/bin/", PORT = +(process.env.STUDIO_WEB_PORT || 4860);
fs.mkdirSync(`${DATA}/blobs`, { recursive: true }); fs.mkdirSync(`${DATA}/jobs`, { recursive: true });
export const db = new DatabaseSync(`${DATA}/studio.db`); db.exec(`PRAGMA journal_mode=WAL; PRAGMA busy_timeout=5000;
create table if not exists settings(k text primary key, v text);
create table if not exists logins(hash text primary key, created integer, seen integer, device text);
create table if not exists files(path text primary key, hash text, size integer, mtime integer, area text);
create table if not exists versions(id integer primary key, path text, hash text, at integer, source text, size integer);
create table if not exists events(id integer primary key, at integer, source text, kind text, area text, path text, title text, detail text, ok integer, before text, after text);
create table if not exists jobs(id integer primary key, kind text, film text, title text, args text, state text, source text, created integer, started integer, ended integer, pid integer, result text);
create table if not exists tasks(id integer primary key, film text, title text, state text, source text, note text, created integer, updated integer);
create table if not exists drafts(video text primary key, data text, updated integer, rev integer);
create table if not exists uploads(id integer primary key, video text, sha text, youtube_id text, state text, privacy text, publish_at text, sent integer, size integer, session text, error text, created integer, updated integer, detail text);
create table if not exists research(id integer primary key, tool text, topic text, data text, at integer, source text);
create table if not exists curves(video text, source text, at integer, data text, primary key(video, source));
create table if not exists chats(id text primary key, file text, project text, cwd text, title text, first integer, last integer, n integer, offset integer, size integer);
create table if not exists msg(id integer primary key, chat text, role text, at integer, text text);
create index if not exists msg_chat on msg(chat, id);
create virtual table if not exists msg_fts using fts5(text, content='msg', content_rowid='id');
create table if not exists skill_use(name text, at integer, chat text, ok integer);
create index if not exists ev_at on events(at); create index if not exists ver_path on versions(path); create index if not exists su on skill_use(name);`);
// a question to the database is prepared once and used again. A change of the tables (exec) forgets them all
const ST = new Map(), exec_ = db.exec.bind(db); db.exec = (s) => { ST.clear(); return exec_(s); }; const st = (sql) => { let s = ST.get(sql); if (!s) { if (ST.size > 600) ST.clear(); ST.set(sql, (s = db.prepare(sql))); } return s; };
// one answer asks for the same lists many times. pass(f): while f runs without waiting, each list is made once. Every write forgets them, and nothing lives longer than f
let P = null; export const pass = (f) => { if (P) return f(); P = new Map(); try { return f(); } finally { P = null; } }, per = (k, f) => { if (!P) return f(); if (P.has(k)) return P.get(k); const v = f(); P?.set(k, v); return v; }, stir = () => P?.clear();
export const q = (sql, ...a) => st(sql).all(...a), one = (sql, ...a) => st(sql).get(...a), run = (sql, ...a) => { stir(); return st(sql).run(...a); };
export const get = (k, d = null) => { const r = one("select v from settings where k=?", k); return r ? JSON.parse(r.v) : d; }, set = (k, v) => run("insert into settings values(?,?) on conflict(k) do update set v=excluded.v", k, JSON.stringify(v));
export const sha = (b) => createHash("sha256").update(b).digest("hex"), token = (n = 24) => randomBytes(n).toString("base64url"), rel = (p) => { const r = path.relative(ROOT, p).replaceAll("\\", "/"); return r.startsWith("..") || path.isAbsolute(r) ? p.replaceAll("\\", "/") : r; }, abs = (p) => path.isAbsolute(p) ? p : path.join(ROOT, p);
export const readJson = (p, d = null) => { try { return JSON.parse(fs.readFileSync(p, "utf8")); } catch { return d; } };
/** write next to the file, then swap: nobody ever reads half a file */
export function atomic(p, data) { const t = `${p}.${process.pid}.${Date.now()}.tmp`; fs.mkdirSync(path.dirname(p), { recursive: true }); fs.writeFileSync(t, data); for (let i = 0; ; i++) try { fs.renameSync(t, p); return; } catch (e) { if (i > 8) { fs.rmSync(t, { force: true }); throw e; } Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 40 * (i + 1)); } }
const heard = new Set(); export const onEvent = (f) => heard.add(f), tell = (type, data) => heard.forEach((f) => f(type, data));
export function event(e) { const r = run("insert into events(at,source,kind,area,path,title,detail,ok,before,after) values(?,?,?,?,?,?,?,?,?,?)", Date.now(), e.source || "website", e.kind, e.area || "", e.path || "", e.title || "", e.detail || "", e.ok === false ? 0 : 1, e.before || null, e.after || null); const v = { id: Number(r.lastInsertRowid), at: Date.now(), ...e }; tell("event", v); return v; }
export const alive = (pid) => { if (!pid) return false; try { process.kill(pid, 0); return true; } catch (e) { return e.code === "EPERM"; } };
export class Bad extends Error { constructor(m, code = 400, extra = {}) { super(m); this.code = code; this.extra = extra; } }
