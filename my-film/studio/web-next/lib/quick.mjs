// The disk is asked once, then Windows tells us what changed. OneDrive answers slowly, and the pages ask about the same files thousands of times.
// Only the website's server switches this on. Answers live at most 4 s, are dropped the moment a file changes, and are never used across the end of a job (fresh()).
import fs from "node:fs"; import os from "node:os"; import path from "node:path"; import { ROOT, CACHE, stir } from "./core.mjs";
const DIRS = ["src", "studio", "out", "public", ".claude/skills"].map((d) => `${ROOT}/${d}`).concat(CACHE, `${os.homedir()}/.claude/skills`), key = (p) => p.replaceAll("\\", "/").replace(/\/+$/, "").toLowerCase(), PRE = DIRS.map((d) => `${key(d)}/`);
const S = new Map(), D = new Map(), T = new Map(), ears = new Set(), LIFE = 4000, real = {}; let on = false;
const mine = (p) => typeof p === "string" && PRE.some((d) => p.startsWith(d)), up = (k) => k.slice(0, k.lastIndexOf("/"));
/** forget everything: a program just finished, so the real answers count */
export function fresh() { S.clear(); D.clear(); T.clear(); stir(); }
export const onChange = (f) => ears.add(f);
function drop(k) { stir(); S.delete(k); T.delete(k); const u = up(k); for (const x of [k, u]) { D.delete(x); D.delete(`${x}|`); } S.delete(u); }
const once = (M, k, make) => { const h = M.get(k), now = Date.now(); if (h && now - h.t < LIFE) { if (h.e) throw h.e; return h.v; } if (M.size > 40000) M.clear(); try { const v = make(); M.set(k, { t: now, v }); return v; } catch (e) { M.set(k, { t: now, e }); throw e; } };
export function enable() {
  if (on) return; on = true; for (const n of ["statSync", "existsSync", "readdirSync", "readFileSync", "writeFileSync", "copyFileSync", "renameSync", "rmSync", "unlinkSync", "mkdirSync", "appendFileSync", "openSync"]) real[n] = fs[n];
  const K = new Map(), ask = (p) => { if (typeof p !== "string") return null; let k = K.get(p); if (k === undefined) { if (K.size > 60000) K.clear(); k = key(p); if (!mine(k)) k = null; K.set(p, k); } return k; };
  fs.statSync = (p, o) => { const k = o === undefined && ask(p); return k ? once(S, k, () => real.statSync(p)) : real.statSync(p, o); };
  fs.existsSync = (p) => { const k = ask(p); if (!k) return real.existsSync(p); try { once(S, k, () => real.statSync(p)); return true; } catch { return false; } };
  fs.readdirSync = (p, o) => { const full = o?.withFileTypes && Object.keys(o).length === 1, k = (o === undefined || full) && ask(p); return k ? once(D, full ? `${k}|` : k, () => real.readdirSync(p, o)).slice() : real.readdirSync(p, o); };
  fs.readFileSync = (p, o) => { const k = o === "utf8" && ask(p); if (!k) return real.readFileSync(p, o); const s = fs.statSync(p), h = T.get(k); if (h && h.m === s.mtimeMs && h.n === s.size) return h.v; const v = real.readFileSync(p, o); if (s.size < 2e6) { if (T.size > 1500) T.clear(); T.set(k, { m: s.mtimeMs, n: s.size, v }); } return v; };
  for (const n of ["writeFileSync", "appendFileSync", "mkdirSync", "unlinkSync"]) fs[n] = (p, ...a) => { try { return real[n](p, ...a); } finally { const k = ask(p); if (k) n === "mkdirSync" ? fresh() : drop(k); } };
  fs.openSync = (p, f, ...a) => { try { return real.openSync(p, f, ...a); } finally { const k = f && f !== "r" && ask(p); if (k) drop(k); } };
  fs.rmSync = (p, o) => { try { return real.rmSync(p, o); } finally { if (ask(p)) fresh(); } };
  for (const n of ["copyFileSync", "renameSync"]) fs[n] = (a, b, ...c) => { try { return real[n](a, b, ...c); } finally { for (const p of [a, b]) { const k = ask(p); if (k) drop(k); } let dir = false; try { dir = n === "renameSync" && real.statSync(b).isDirectory(); } catch { /* gone */ } if (dir) fresh(); } };
  for (const d of DIRS) try { fs.watch(d, { recursive: true }, (_, name) => { if (!name) fresh(); else { const k = `${key(d)}/${key(String(name))}`; drop(k); ears.forEach((f) => f(k)); return; } ears.forEach((f) => f("")); }).on("error", () => { /* the 4 second limit still holds */ }); } catch { /* this folder is not there */ }
}
export const real_ = real;
