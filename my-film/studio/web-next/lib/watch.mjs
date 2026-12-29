// Watches the studio's own files. Every change is hashed, checked, saved as a version (for rollback) and shown on the website.
import fs from "node:fs"; import path from "node:path"; import { spawnSync } from "node:child_process"; import { transformSync } from "esbuild";
import { ROOT, DATA, HOME, q, one, run, sha, rel, abs, atomic, event, tell, Bad } from "./core.mjs";
const EXT = /\.(md|json|py|mjs|js|ts|tsx|css|txt|sh|ya?ml|html)$/i, SKIP = /(^|[\\/])(node_modules|__pycache__|\.git|backups|RETENTION_TMP)([\\/]|$)|[\\/]skills[\\/]synced[\\/]|\.tmp$|_report\.json$|camera\.json$/;
const ROOTS = [["CLAUDE.md", 0], ["PRODUCTION_STATE.md", 0], ["TASKS.md", 0], ["VOICE_LIBRARY.json", 0], ["CHARACTER_BIBLE.md", 0], ["QUALITY_STANDARDS.md", 0], [".claude", 1], ["studio", 1], ["src", 1], ["scripts", 1], [`${HOME}/.claude/skills`, 1], [`${HOME}/.claude/commands`, 1]];
export const area = (p) => /skills(-off)?\//.test(p) ? "skill" : /\.claude\/(commands|settings|launch)/.test(p) ? "claude settings" : /studio\/knowledge|CLAUDE\.md|PRODUCTION_STATE|QUALITY_ST|TASKS/.test(p) ? "knowledge" : /studio\/render/.test(p) ? "rendering" : /studio\/voice|VOICE_LIB/.test(p) ? "voice" : /studio\/sound/.test(p) ? "sound" : /studio\/covers/.test(p) ? "thumbnails" : /studio\/(editor|effectcraft)|src\/studio/.test(p) ? "editing" : /studio\/web/.test(p) ? "website" : /studio\/tools\/models/.test(p) ? "models" : /studio\/tools|^scripts/.test(p) ? "tools" : /studio\/blender|CHARACTER/.test(p) ? "animation" : /src\/films/.test(p) ? "video project" : "code";
const expected = new Map(); // hash the website is about to write -> who asked
export let owner = () => null; export const setOwner = (f) => (owner = f);
/** null when the file is fine, otherwise what is wrong with it */
export function check(p, buf) {
  try {
    const t = buf.toString("utf8");
    if (/\.json$/i.test(p)) JSON.parse(t);
    else if (/\.(mjs|js|ts|tsx)$/i.test(p)) transformSync(t, { loader: p.endsWith("tsx") ? "tsx" : p.endsWith("ts") ? "ts" : "js", format: "esm" });
    else if (/\.py$/i.test(p)) { const r = spawnSync("python", ["-I", "-X", "utf8", "-c", "import ast,sys;ast.parse(sys.stdin.buffer.read())"], { input: buf, encoding: "utf8", timeout: 15000, windowsHide: true }); if (r.status) return r.stderr.trim().split("\n").slice(-2).join(" "); }
    else if (/SKILL\.md$/.test(p)) { const m = t.match(/^---\r?\n([\s\S]*?)\r?\n---/); if (!m) return "SKILL.md has no header (--- name, description ---)"; if (!/^name:/m.test(m[1]) || !/^description:/m.test(m[1])) return "SKILL.md needs a name and a description"; }
    return null;
  } catch (e) { return String(e.message || e).split("\n").slice(0, 3).join(" ").slice(0, 300); }
}
const blob = (h) => `${DATA}/blobs/${h.slice(0, 2)}/${h}`;
function keep(p, buf, h, source) { const b = blob(h); if (!fs.existsSync(b)) { fs.mkdirSync(path.dirname(b), { recursive: true }); fs.writeFileSync(b, buf); } run("insert into versions(path,hash,at,source,size) values(?,?,?,?,?)", p, h, Date.now(), source, buf.length); }
export const readVersion = (h) => { if (!/^[0-9a-f]{64}$/.test(h)) throw new Bad("unknown version"); try { return fs.readFileSync(blob(h)); } catch { throw new Bad("this version is no longer stored", 404); } };
/** looks at one file and records what changed. first = the very first scan, when everything is new */
export function look(full, { first = false, source } = {}) {
  const p = rel(full), old = one("select * from files where path=?", p); let st, buf;
  try { st = fs.statSync(full); if (!st.isFile() || st.size > 2e6) return null; if (old && old.mtime === Math.round(st.mtimeMs) && old.size === st.size) return null; buf = fs.readFileSync(full); }
  catch (e) { if (e.code !== "ENOENT") throw e; if (!old) return null; run("delete from files where path=?", p); return event({ source: source || "this PC", kind: "removed", area: area(p), path: p, title: `Removed ${path.basename(p)}`, before: old.hash }); }
  const h = sha(buf); run("insert into files values(?,?,?,?,?) on conflict(path) do update set hash=excluded.hash,size=excluded.size,mtime=excluded.mtime,area=excluded.area", p, h, st.size, Math.round(st.mtimeMs), area(p));
  if (old?.hash === h) return null; const who = source || expected.get(p + h) || owner() || "this PC"; expected.delete(p + h); keep(p, buf, h, first ? "first scan" : who); if (first) return null;
  const bad = check(p, buf), a = area(p), nu = !old, busy = one("select id from jobs where kind='render' and state='running'");
  const name = a === "skill" ? (p.match(/skills(?:-off)?\/([^/]+)/) || [])[1] : path.basename(p);
  return event({ source: who, kind: bad ? "problem" : nu ? "added" : "changed", area: a, path: p, title: `${nu ? "New" : "Updated"} ${a}: ${name}`, detail: bad || (busy && /rendering|animation|video project|editing/.test(a) ? "A render is running. It keeps the version it started with; this one is used from the next render." : ""), ok: !bad, before: old?.hash, after: h });
}
function walk(dir, f) { let L; try { L = fs.readdirSync(dir, { withFileTypes: true }); } catch { return; } for (const e of L) { const p = path.join(dir, e.name); if (SKIP.test(p)) continue; if (e.isDirectory()) walk(p, f); else if (EXT.test(e.name)) f(p); } }
export function scan(first) { const seen = new Set(), f = (p) => { seen.add(rel(p)); look(p, { first, source: first ? undefined : "this PC, while the website was off" }); }; run("begin immediate"); /* waits its turn: a plain begin gives up at once when another program writes in between (the research at 5:00 did) */ try { for (const [r, d] of ROOTS) { const p = abs(r); d ? walk(p, f) : fs.existsSync(p) && f(p); } if (!first) for (const { path: p } of q("select path from files")) if (!seen.has(p)) look(abs(p), { source: "this PC, while the website was off" }); run("commit"); } catch (e) { run("rollback"); throw e; } return seen.size; }
export function start() {
  const first = !one("select 1 from files limit 1"), n = scan(first), wait = new Map();
  const hit = (p) => { if (SKIP.test(p) || !EXT.test(p)) return; clearTimeout(wait.get(p)); wait.set(p, setTimeout(() => { wait.delete(p); try { look(p); } catch (e) { event({ source: "website", kind: "sync failed", path: rel(p), title: `Could not read ${path.basename(p)}`, detail: e.message, ok: false }); } }, 350)); };
  const dirs = [[ROOT, false], ...ROOTS.filter((r) => r[1]).map((r) => [abs(r[0]), true])];
  for (const [d, deep] of dirs) if (fs.existsSync(d)) { const w = fs.watch(d, { recursive: deep }, (_, name) => { if (!name) return; if (!deep && !ROOTS.some((r) => !r[1] && r[0] === name)) return; const p = path.join(d, name); hit(p); if (deep && !path.extname(p)) setTimeout(() => { try { if (fs.statSync(p).isDirectory() && !SKIP.test(p)) walk(p, hit); } catch { for (const { path: f } of q("select path from files where path like ?", rel(p) + "/%")) hit(abs(f)); } }, 400); }); w.on("error", (e) => event({ source: "website", kind: "sync failed", title: `Stopped watching ${d}`, detail: e.message, ok: false })); }
  setInterval(() => { try { scan(false); } catch { /* next round */ } }, 10 * 60e3).unref(); // safety net for events Windows drops
  return { files: n, first };
}
/** may the website write here? Only files we already watch. */
export function writable(p) { const f = path.resolve(abs(p)), r = rel(f); if (SKIP.test(f) || !EXT.test(f) || !ROOTS.some(([x, d]) => { const b = path.resolve(abs(x)); return d ? f.startsWith(b + path.sep) : f === b; })) throw new Bad("this file cannot be changed from the website", 403); if (r.startsWith("studio/web/")) throw new Bad("the website does not edit its own code", 403); return f; }
/** base = the version the person was looking at. If the file changed since, nothing is written. */
export function save(p, text, base, source = "website") {
  const f = writable(p), buf = Buffer.isBuffer(text) ? text : Buffer.from(text, "utf8"), now = fs.existsSync(f) ? sha(fs.readFileSync(f)) : null;
  if ((base || null) !== now) throw new Bad("This file was changed somewhere else after you opened it. Nothing was overwritten.", 409, { now, text: now ? fs.readFileSync(f, "utf8") : null });
  const bad = check(p, buf); if (bad) throw new Bad(`Not saved, the file would be broken: ${bad}`, 422);
  look(f); const h = sha(buf); expected.set(rel(f) + h, source); atomic(f, buf); const e = look(f); tell("file", { path: rel(f), hash: h }); return { hash: h, event: e };
}
export const restore = (p, h, base) => { const f = writable(p); look(f); return save(p, readVersion(h), base ?? (fs.existsSync(f) ? sha(fs.readFileSync(f)) : null), "website, went back to an older version"); };
