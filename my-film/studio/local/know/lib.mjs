// Shared parts of the knowledge base: where it lives, the database, embeddings on the CPU through Ollama.
import fs from "node:fs"; import path from "node:path"; import { createHash } from "node:crypto"; import { fileURLToPath } from "node:url";
const warn = process.emitWarning; process.emitWarning = (w, ...a) => (String(w).includes("SQLite") ? undefined : warn.call(process, w, ...a));
const { DatabaseSync } = await import("node:sqlite");
export { DatabaseSync };
export const HERE = path.dirname(fileURLToPath(import.meta.url)).replace(/\\/g, "/"), ROOT = path.resolve(HERE, "../../..").replace(/\\/g, "/");
export const DIR = process.env.STUDIO_KNOW || "C:/Users/gabri/studio-cache/know", DB = `${DIR}/know.db`, STUDIO_DB = process.env.STUDIO_DB || "D:/studio/web-data/studio.db";
export const OLLAMA = process.env.STUDIO_OLLAMA || "http://127.0.0.1:11434", MODEL = "nomic-embed-text";
export const sha = (s) => createHash("sha1").update(s).digest("hex");
export const read = (f) => { try { return fs.readFileSync(f, "utf8").replace(/^﻿/, "").replace(/\r\n/g, "\n"); } catch { return null; } };
export const json = (f, d = null) => { const t = read(f); if (t == null) return d; try { return JSON.parse(t); } catch { return d; } };

export function open(write = false) {
  if (!write && !fs.existsSync(DB)) return null;
  if (write) fs.mkdirSync(DIR, { recursive: true });
  const db = new DatabaseSync(DB, write ? {} : { readOnly: true }); db.exec("PRAGMA busy_timeout=4000");
  if (write) db.exec(`CREATE TABLE IF NOT EXISTS units(id TEXT PRIMARY KEY, hash TEXT);
    CREATE TABLE IF NOT EXISTS docs(id INTEGER PRIMARY KEY, unit TEXT, source TEXT, kind TEXT, title TEXT, body TEXT, extra TEXT, steps TEXT, style TEXT, film TEXT, boost REAL, vkey TEXT);
    CREATE INDEX IF NOT EXISTS docs_unit ON docs(unit);
    CREATE VIRTUAL TABLE IF NOT EXISTS fts USING fts5(title, body, tokenize='porter unicode61');
    CREATE TABLE IF NOT EXISTS vec(vkey TEXT PRIMARY KEY, v BLOB);`);
  return db;
}

/** unit vectors for a list of texts, on the CPU (num_gpu 0): the card stays free for Blender. Throws when Ollama is not there. */
export async function embed(texts, kind = "search_document", ms = 120000) {
  const r = await fetch(`${OLLAMA}/api/embed`, { method: "POST", signal: AbortSignal.timeout(ms), body: JSON.stringify({ model: MODEL, input: texts.map((t) => `${kind}: ${t.slice(0, 3500)}`), truncate: true, keep_alive: "30m", options: { num_gpu: 0 } }) });
  if (!r.ok) throw new Error(`Ollama answered ${r.status}: ${(await r.text()).slice(0, 200)}`);
  return (await r.json()).embeddings.map((e) => { const v = Float32Array.from(e), n = Math.hypot(...e) || 1; for (let i = 0; i < v.length; i++) v[i] /= n; return v; });
}
export const blob = (v) => Buffer.from(v.buffer, v.byteOffset, v.byteLength);
export const unblob = (b) => new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength));
