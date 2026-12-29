// The work bench of the scene agents: every agent tests only its own part file, against the film as it is, without touching the film. See studio/tools/parts.py and part_run.py.
import { spawn, spawnSync } from "node:child_process"; import fs from "node:fs"; import os from "node:os"; import path from "node:path"; import { createHash } from "node:crypto";
import { ROOT, CACHE, FF, readJson, atomic, alive, Bad } from "./core.mjs"; import { code } from "./facts.mjs";
const stat = (p) => { try { return fs.statSync(p); } catch { return null; } }, nap = (ms) => new Promise((r) => setTimeout(r, ms)); export const SLOTS = process.env.STUDIO_SLOTS || "D:/studio/slots";
export const partFile = (f, id) => `${ROOT}/${code(f)}/parts/${id}.py`, room = (f, id) => `${CACHE}/${f}/crew/${id}`, shotsOf = (f) => `${ROOT}/${code(f)}/shots.py`;
/** runs a program without a window and gives everything it said */
export const go = (cmd, args, ms = 200e3, env = {}) => new Promise((r) => { let t = "", over = false; const p = spawn(cmd, args, { cwd: ROOT, windowsHide: true, env: { ...process.env, PYTHONIOENCODING: "utf-8", ...env } }), k = setTimeout(() => { over = true; spawnSync("taskkill", ["/pid", String(p.pid), "/t", "/f"], { windowsHide: true }); }, ms); p.stdout.on("data", (d) => (t += d)); p.stderr.on("data", (d) => (t += d)); p.on("error", (e) => { clearTimeout(k); r({ code: -1, t: e.message }); }); p.on("close", (c) => { clearTimeout(k); r({ code: over ? -2 : c, t: over ? `${t}\nstopped after ${Math.round(ms / 1000)} s` : t }); }); });
export const parts = async (...a) => { const r = await go("python", ["-X", "utf8", "studio/tools/parts.py", ...a], 30e3); return { ok: r.code === 0, t: r.t.trim().replace(/^PART /, "") }; };
/** for tests: a file that says how much room there is, so a short PC can be played without making it short */ const mock = () => (process.env.STUDIO_POWER ? readJson(process.env.STUDIO_POWER) : null);
export const vramFree = () => { const M_ = mock(); if (M_) return M_.vram ?? 7000; const r = spawnSync("nvidia-smi", ["--query-gpu=memory.free", "--format=csv,noheader,nounits"], { encoding: "utf8", windowsHide: true, timeout: 8000 }), n = +String(r.stdout || "").trim().split("\n")[0]; return Number.isFinite(n) && n > 0 ? n : null; };
/** who holds a place at the graphics card. A holder that died gives its place back by itself */
export function holders(kind = "still") { let L = []; try { L = fs.readdirSync(SLOTS).filter((x) => x.startsWith(`${kind}-`)); } catch { /* nobody yet */ } return L.map((x) => ({ x, ...(readJson(`${SLOTS}/${x}`) || {}) })).filter((h) => { if (h.pid && alive(h.pid) && Date.now() - (h.at || 0) < 6 * 60e3) return true; /* no set of pictures may take longer than 280 s, so an older one belongs to a program that died and whose number was given to another one */ const s = stat(`${SLOTS}/${h.x}`); if (s && Date.now() - s.mtimeMs > 3000) fs.rmSync(`${SLOTS}/${h.x}`, { force: true }); return false; }); }
/** test pictures: at most `max` at the same time and only while the card has room. Measured 2026-12-24: 2, 3 and 4 sets next to three others all gave 5 sets a minute, with 5 the card had 167 MB left. So 4, and who began a moment ago still takes 1 GB that the card does not show yet. The small previews of the live page (still-peek) are no place of an agent */
export const PLACES = 4; const LOG = `${CACHE}/pictures.jsonl`, note = (o) => { try { if ((stat(LOG)?.size || 0) > 4e5) fs.renameSync(LOG, `${LOG}.1`); fs.appendFileSync(LOG, `${JSON.stringify(o)}\n`); } catch { /* only a measurement */ } };
/** how long agents waited for a place lately, and how long their pictures took: measured, for the number of agents and the page about speed */
export function waits(ms = 15 * 60e3) { let t = ""; try { t = fs.readFileSync(LOG, "utf8"); } catch { /* nothing measured yet */ } const L = t.split("\n").filter(Boolean).map((x) => { try { return JSON.parse(x); } catch { return null; } }).filter((x) => x && Date.now() - x.at < ms), avg = (k) => (L.length ? Math.round(L.reduce((a, x) => a + x[k], 0) / L.length) : null); return { n: L.length, wait: avg("wait"), draw: avg("draw"), refused: L.filter((x) => x.no).length }; }
/** a real drawing of any film is at work (its lock lies in the cache). It takes up to 7.4 of the 8 GB of the card (measured 2026-12-24), so only two sets of test pictures fit next to it */
export const drawing = () => { let L = []; try { L = fs.readdirSync(CACHE); } catch { /* no film yet */ } return L.some((f) => { try { const n = +fs.readFileSync(`${CACHE}/${f}/render.lock`, "utf8"); return !!n && alive(n); } catch { return false; } }); };
export async function slot(fn, { max = PLACES, need = 1300, wait = 80e3, who = "" } = {}) {
  fs.mkdirSync(SLOTS, { recursive: true }); const t = Date.now(); let mine = null;
  while (!mine) {
    const H = holders().filter((h) => /^still-\d/.test(h.x)), young = H.filter((h) => Date.now() - (h.at || 0) < 9000).length, busy = [readJson(process.env.STUDIO_GPU_LOCK || "D:/studio/gpu.lock")].filter((l) => l?.pid && alive(l.pid)).length > 0;
    if (!busy && H.length < (H.length > 1 && drawing() ? 2 : max)) { const v = vramFree(); if (v == null || v > need + young * 1000) for (let i = 0; i < max && !mine; i++) try { fs.writeFileSync(`${SLOTS}/still-${i}.json`, JSON.stringify({ pid: process.pid, at: Date.now(), who }), { flag: "wx" }); mine = `${SLOTS}/still-${i}.json`; } catch { /* taken */ } }
    if (!mine) { if (Date.now() - t > wait) { note({ at: Date.now(), wait: Math.round((Date.now() - t) / 1000), draw: 0, no: 1, who }); throw new Bad("The graphics card is busy with other pictures. Go on with the next scene and ask for these pictures again in a minute."); } await nap(700 + Math.random() * 500); }
  }
  const t1 = Date.now(); try { return await fn(Math.round((t1 - t) / 1000)); } finally { fs.rmSync(mine, { force: true }); note({ at: Date.now(), wait: Math.round((t1 - t) / 1000), draw: Math.round((Date.now() - t1) / 1000), who }); }
}
const blender = (f, shots, keys, rest, ms) => go("blender", ["-b", "--factory-startup", "--python-exit-code", "1", "-P", "studio/tools/part_run.py", "--", code(f), shots, keys.join(","), ...rest.map(String)], ms, readJson(`${ROOT}/src/films/${f}/render.json`)?.wide ? { SH_WIDE: "1" } : {});
const crash = (t) => { const i = t.lastIndexOf("Traceback"); return (i < 0 ? t.slice(-900) : t.slice(i).split("\n").filter((l) => !/part_run\.py|frozen importlib/.test(l)).join("\n").slice(-1400)).trim(); };
/** the film as it would be with this part in it, in a place of its own */
export async function trial(f, id, want = null) { const d = room(f, id), p = partFile(f, id), to = `${d}/shots.py`; fs.mkdirSync(d, { recursive: true }); if (want) { const c = await parts("check", shotsOf(f), p, id, want.join(",")); if (!c.ok) throw new Bad(c.t); } if (!stat(p)) throw new Bad(`not written yet: ${path.relative(ROOT, p).replaceAll("\\", "/")}`); const r = await parts("join", shotsOf(f), to, p); if (!r.ok) throw new Bad(r.t); return to; }
export async function keysIn(file) { const r = await parts("keys", file); if (!r.ok) throw new Bad(r.t); return JSON.parse(r.t); }
/** does it run, and what does the movement check say about these scenes */
export async function test(f, id, want = null) { const to = await trial(f, id, want), K = (await keysIn(partFile(f, id))).map((x) => x.k), r = await blender(f, to, K, [`${room(f, id)}/data`, "data"], 120e3); if (r.code) throw new Bad(`The film does not run with this part:\n${crash(r.t)}`); return { file: to, scenes: K, moves: r.t.split("\n").filter((l) => l.startsWith("PARTMOVE")).map((l) => l.slice(9).trim()) }; }
/** does the film as it is now run at all */
export async function runs(f) { const r = await blender(f, shotsOf(f), [], [`${room(f, "film")}/data`, "data"], 600e3); if (r.code) throw new Bad(`The film does not run:\n${crash(r.t)}`); return true; }
const hashOf = async (f, id) => Object.fromEntries((await keysIn(partFile(f, id))).map((x) => [x.k, x.h])); // of a scene and of the helpers and movements it uses
export const looked = (f, id) => readJson(`${room(f, id)}/looked.json`) || {};
function sheet(P, to, cols, w = 300) { const r = spawnSync(`${FF}ffmpeg`, ["-y", "-v", "error", ...P.flatMap((p) => ["-i", p]), "-filter_complex", `${P.map((_, i) => `[${i}]scale=${w}:-2[a${i}]`).join(";")};${P.map((_, i) => `[a${i}]`).join("")}xstack=inputs=${P.length}:layout=${P.map((_, i) => `${Array(i % cols).fill("w0").join("+") || 0}_${Array(Math.floor(i / cols)).fill("h0").join("+") || 0}`).join("|")}:fill=black`, "-frames:v", "1", "-update", "1", to], { windowsHide: true, encoding: "utf8" }); if (r.status || !stat(to)) throw new Bad(`The pictures could not be put together: ${(r.stderr || "").slice(-300)}`); return to; }
const stamp = () => Date.now().toString(36), lookDir = (f) => { const d = `${CACHE}/${f}/look`; fs.mkdirSync(d, { recursive: true }); return d; };
async function draw(f, shots, keys, args, tmp) { const r = await blender(f, shots, keys, [tmp, ...args], 280e3); if (r.code && /stopped after \d+ s\s*$/.test(r.t)) throw new Bad("The graphics card is too busy with other work right now, the pictures were not finished in time. Your code is not the reason. Go on with the next scene and ask again in a few minutes."); if (r.code) throw new Bad(`The pictures could not be drawn:\n${crash(r.t)}`); return fs.readdirSync(tmp).filter((x) => /^f_\d+\.jpg$/.test(x)).sort().map((x) => `${tmp}/${x}`); }
/** scenes of a part from their first to their last moment, one row or more for each. Several scenes in one call need one start of Blender instead of several. It is written down which version was looked at */
export async function strip(f, id, k, n) {
  const to_ = await trial(f, id), K = (await keysIn(partFile(f, id))).map((x) => x.k), want = !k || k === "all" ? K : String(k).split(","); if (!want.every((x) => K.includes(x))) throw new Bad(`This part has the scenes ${K.join(", ")}`); if (want.length > 4) throw new Bad("At most 4 scenes in one call"); n = Math.min(12, Math.max(4, +n || (want.length > 1 ? 6 : 8))); const H = await hashOf(f, id), tmp = `${room(f, id)}/.${process.pid}-${stamp()}`; fs.mkdirSync(tmp, { recursive: true });
  try { return await slot(async (waited) => { const P = await draw(f, to_, want, ["shots", 34, K.filter((x) => want.includes(x)).join(","), n], tmp), L = looked(f, id), to = sheet(P, `${lookDir(f)}/now-strip-${want[0]}-${stamp()}.jpg`, want.length > 1 ? n : 4, want.length > 1 ? 250 : 300); for (const x of want) L[x] = { hash: H[x], at: Date.now() }; atomic(`${room(f, id)}/looked.json`, JSON.stringify(L)); return { path: to, n: P.length, each: n, scenes: K.filter((x) => want.includes(x)), waited }; }, { who: `${f} ${id} ${want.join(",")}` }); } finally { fs.rmSync(tmp, { recursive: true, force: true }); }
}
/** scenes nobody has looked at since the last change of the part */
export async function unseen(f, id) { const H = await hashOf(f, id), L = looked(f, id); return Object.keys(H).filter((k) => L[k]?.hash !== H[k]); }
/** every cut as a pair: the last picture of a scene, then the first picture of the next one */
export async function cuts(f, from = 1, count = 12) {
  const S = (await keysIn(shotsOf(f))).map((x) => x.k), i0 = Math.max(0, from - 1), K = S.slice(i0, i0 + Math.min(14, count) + 1); if (K.length < 2) throw new Bad(`There are ${S.length} scenes`); const tmp = `${room(f, "cuts")}/.${process.pid}-${stamp()}`; fs.mkdirSync(tmp, { recursive: true });
  try { return await slot(async () => { const P = await draw(f, shotsOf(f), K, ["shots", 26, K.join(","), 2], tmp), O = P.slice(1, -1); return { path: sheet(O, `${lookDir(f)}/now-cuts-${i0 + 1}-${stamp()}.jpg`, 6, 230), list: K.slice(1).map((k, i) => `${K[i]} > ${k}`), next: i0 + K.length < S.length ? i0 + K.length : null, of: S.length }; }, { who: `${f} cuts` }); } finally { fs.rmSync(tmp, { recursive: true, force: true }); }
}
/** what the program measures at every cut */
export async function measure(f) { const D = await blender(f, shotsOf(f), [], [`${room(f, "cuts")}/data`, "data"], 600e3); if (D.code) throw new Bad(crash(D.t)); const r = await go("python", ["-X", "utf8", "studio/tools/cuts.py", f, "--probe"], 150e3); const A = readJson(`${CACHE}/${f}/audit/cuts.json`); if (!A) throw new Bad(`The cuts could not be measured: ${r.t.slice(-400)}`); return A.findings || (Array.isArray(A) ? A : []); }
/** the scenes as they are in the film now, to notice when a person changes one while an agent works on it */
export const texts = async (f, want) => Object.fromEntries((await keysIn(shotsOf(f))).filter((x) => want.includes(x.k)).map((x) => [x.k, x.own]));
/** scenes the person changed since the part was cut: the part gets their version first, so nobody's change is ever overwritten */
export async function renew(f, b) { if (!b.base) return []; const now = await texts(f, b.scenes), L = b.scenes.filter((k) => now[k] && now[k] !== b.base[k]); if (L.length) { const r = await parts("renew", shotsOf(f), partFile(f, b.id), b.id, L.join(",")); if (!r.ok) throw new Bad(r.t); b.base = { ...b.base, ...now }; } return L; }
/** the part becomes part of the film. Only after it was proved that the film runs with it */
export async function weld(f, id, want = null, tested = null) { const t = tested || (await test(f, id, want)), to = shotsOf(f); fs.mkdirSync(`${ROOT}/${code(f)}/parts/was`, { recursive: true }); fs.copyFileSync(to, `${ROOT}/${code(f)}/parts/was/${id}-${stamp()}.txt`); atomic(to, fs.readFileSync(t.file)); return t; }
export const memory = () => mock()?.ram ?? +(os.freemem() / 2 ** 30).toFixed(1);

// A repair slot can be reused on a different set of scenes in the next round.
export async function needsCut(f,b) {
  const file=partFile(f,b.id);
  if(!fs.existsSync(file))return true;
  const keys=(await keysIn(file)).map(x=>x.k).sort();
  if(JSON.stringify(keys)===JSON.stringify([...b.scenes].sort()))return false;
  const backup=path.join(path.dirname(file),"was");
  fs.mkdirSync(backup,{recursive:true});
  fs.copyFileSync(file,path.join(backup,b.id+"-"+Date.now()+".py.bak"),fs.constants.COPYFILE_EXCL);
  return true;
}
