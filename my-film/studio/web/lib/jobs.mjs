// Work that takes time: renders, checks, Claude runs. Each job is its own process with its log on disk, so it survives a restart of the website.
import * as SH from "./shelf.mjs"; import { spawn, spawnSync } from "node:child_process"; import fs from "node:fs"; import os from "node:os"; import path from "node:path"; import { fileURLToPath } from "node:url";
import { fresh } from "./quick.mjs"; import { ROOT, DATA, CACHE, FF, q, one, run, readJson, event, tell, alive, Bad, per } from "./core.mjs"; import { styleBad, silent, HERE } from "./limits.mjs";
const RUNNER = path.join(path.dirname(fileURLToPath(import.meta.url)), "runner.mjs"), PY = "D:/studio/venvs/audio/Scripts/python.exe"; export const live = new Map();
export const films = () => fs.readdirSync(`${ROOT}/src/films`).filter((f) => fs.existsSync(`${ROOT}/src/films/${f}/render.json`));
const film = (f) => { if (!films().includes(f)) throw new Bad("this film is not connected to the render engine", 404); return f; };
const story = (f) => { if (!/^[a-z][\w-]*$/.test(f || "") || !fs.existsSync(`${ROOT}/src/films/${f}/script.json`)) throw new Bad("this film has no script yet", 404); return f; };
const SONGS = () => (process.env.STUDIO_MUSIC ? { STUDIO_MUSIC: process.env.STUDIO_MUSIC } : {});
/** the only things the website can start. Nothing here takes free text as a command. */
export const KINDS = {
  render: (a) => { const p = ["preview", "production", "max"].includes(a.preset) ? a.preset : "preview", shots = (a.shots || []).filter((s) => /^\w+$/.test(s)); return { title: `Render ${film(a.film)} (${p})`, cmd: "python", args: ["-X", "utf8", "studio/render/render.py", a.film, p, "--out", /^(C:\/Users\/gabri\/studio-cache|out)\/[\w./-]+\.mp4$/.test(a.out || "") && !a.out.includes("..") ? a.out : `${CACHE}/${a.film}/${a.film}-${p}${shots.length ? "-part" : ""}.mp4`, ...(shots.length ? ["--shots", shots.join(",")] : [])] }; },
  qc: (a) => ({ title: `Technical check of ${film(a.film)}`, cmd: PY, args: ["-X", "utf8", "-I", "studio/editor/qc.py", a.film, a.video] }),
  leave: (a) => ({ title: `Where people could leave ${film(a.film)}`, cmd: PY, args: ["-X", "utf8", "-I", "studio/tools/retention.py", a.film, a.video, "--json", `src/films/${a.film}/weak.json`] }),
  retention: (a) => ({ title: `Retention estimate of ${film(a.film)}`, cmd: PY, args: ["-X", "utf8", "-I", "studio/tools/retention.py", a.film, a.video] }),
  /* the passages of the person's song for this story, joined and laid under the film */ arrange: (a) => ({ title: `Arrange the song for ${story(a.film)}`, cmd: PY, args: ["-X", "utf8", "-I", "studio/tools/music_arrange.py", a.film, "--all"], env: SONGS() }),
  /* a listener (Gemini) hears the finished mix. It never stops a film: when nobody could listen, the file says so */ hear: (a) => ({ title: `Listen to the music of ${film(a.film)}`, cmd: "node", args: ["studio/tools/music_listen.mjs", a.film, "--ok"] }),
  mix: (a) => ({ title: `Sound mix of ${film(a.film)}`, cmd: PY, args: ["-X", "utf8", "-I", "studio/editor/mix.py", a.film] }),
  voice: (a) => { if (readJson(`${ROOT}/src/films/${story(a.film)}/script.json`)?.segments?.some((g) => g.who)) return { title: `Record the voices of ${a.film}`, cmd: "python", args: ["-X", "utf8", "studio/voice/cast_record.py", a.film] }; return { title: `Record the voice of ${a.film}`, cmd: "python", args: ["-X", "utf8", "studio/voice/narrate.py", a.film] }; },
  data: (a) => ({ title: `Check the movement of ${film(a.film)}`, cmd: "blender", args: ["-b", "--factory-startup", "--python-exit-code", "1", "-P", readJson(`${ROOT}/src/films/${a.film}/render.json`).blender, "--", `${CACHE}/${a.film}/data`, "data"] }),
  review: (a) => ({ title: `Gemini reviews ${film(a.film)}`, cmd: "node", args: ["studio/tools/review_rounds.mjs", `D:/studio/${a.film}/review`, "1", `${a.film}=${CACHE}/${a.film}/${a.film}-preview.mp4`] }),
  inspect: (a) => ({ title: `Check every scene of ${film(a.film)}`, cmd: "node", args: ["studio/tools/inspect.mjs", a.film, ...(a.quick ? ["--quick"] : [])] }),
  watch: (a) => ({ title: `Gemini watches ${film(a.film)} again`, cmd: "node", args: ["studio/tools/scene_review.mjs", a.film, "--force"] }),
  collect: (a) => { if (!/^[a-z][\w-]*$/.test(a.film || "") || !fs.existsSync(`${ROOT}/src/films/${a.film}`)) throw new Bad("this film was not found", 404); return { title: a.what === "words" ? `Research titles and tags of ${a.film}` : `Read the research sources for ${a.film}`, cmd: "node", args: ["--no-warnings", `${HERE}/collect.mjs`, a.film, a.what === "words" ? "words" : "sources"] }; },
  nomusic: (a) => { if (!/^out\/[\w./-]+_NO_MUSIC\.mp4$/.test(a.to || "") || a.to.includes("..")) throw new Bad("this file name is not allowed"); return { title: `Version of ${film(a.film)} without music`, cmd: PY, args: ["-X", "utf8", "-I", "studio/editor/no_music.py", a.film, `${CACHE}/${a.film}/${a.film}-production.mp4`, a.to] }; },
  covers: (a) => ({ title: `Covers of ${film(a.film)}`, cmd: "python", args: ["-X", "utf8", "studio/covers/make.py", a.film, `out/${a.film}-covers`] }),
};
export const log = (id) => `${DATA}/jobs/${id}.log`, result = (id) => `${DATA}/jobs/${id}.json`;
export function launch({ kind, title, film: f = "", cmd, args, input, env, cwd, source = "website", extra = {} }) {
  SH.free(f);
  const id = Number(run("insert into jobs(kind,film,title,args,state,source,created,started) values(?,?,?,?,?,?,?,?)", kind, f, title, JSON.stringify(extra), "running", source, Date.now(), Date.now()).lastInsertRowid);
  const spec = `${DATA}/jobs/${id}.spec.json`; fs.writeFileSync(spec, JSON.stringify({ cmd, args, input, cwd: cwd || ROOT, env, log: log(id), result: result(id) }));
  const p = spawn(process.execPath, [RUNNER, spec], { detached: true, stdio: "ignore", windowsHide: true, cwd: ROOT }); p.unref(); run("update jobs set pid=? where id=?", p.pid, id); follow(id); event({ source, kind: "job", area: kind, title: `Started: ${title}` }); tell("jobs", jobs()); return id;
}
/** providers.mjs puts in who looks and listens when Gemini cannot: the environment for the review programs */ export const senses = { env: () => ({}) };
/** side = true: a parallel production knows itself what may run side by side, so only the same kind of work is refused */
export function begin(kind, a, source = "website", side = false) {
  const k = KINDS[kind]; if (!k) throw new Bad("unknown job"); if ((side ? one("select 1 from jobs where state='running' and kind=? and film=?", kind, a.film || "") : null) || (!side && one("select 1 from jobs where state='running' and kind in ('render','qc','covers','voice','data','mix','review','inspect','watch','collect') and film=?", a.film || "")) || (kind === "render" && renders().some((r) => r.running && r.film === a.film))) throw new Bad("this film is already being worked on. Wait until it is finished.", 409);
  if (kind === "voice" && silent(a.film)) throw new Bad("This film was chosen without a voice. Nothing was recorded.", 409);
  /* nothing is drawn with the engine of another style */ const wrong = ["render", "data", "inspect"].includes(kind) && a.film ? styleBad(a.film) : null; if (wrong) throw new Bad(`Nothing was drawn: ${wrong}.`, 409);
  const s = k(a), E_ = senses.env(); if (E_.STUDIO_EAR && s.title) s.title = s.title.replace(/^Gemini\b/, "Local AI"); if (kind === "voice") newTakes(a.film); return launch({ kind, film: a.film, ...s, source, env: { ...E_, ...(s.env || {}), STUDIO_SOURCE: source }, extra: E_.STUDIO_EAR ? { ...a, senses: "local" } : a });
}
/** the recorder keeps finished takes. When the words changed, the old takes are put aside first, so the new words are really spoken */
function newTakes(f) { const d = `D:/studio/voice/${f}/whole`, V = readJson(`${ROOT}/src/films/${f}/voice.json`), G = readJson(`${ROOT}/src/films/${f}/script.json`)?.segments || [], w = (x) => String(x || "").toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ""); if (V && fs.existsSync(d) && G.some((g) => w(V[g.id]?.text) !== w((g.lines || [g.text]).join(" ")))) fs.renameSync(d, `${d}-${new Date().toLocaleString("sv").replace(/[: ]/g, "-")}`); }
export function stop(id) { const j = one("select * from jobs where id=? and state='running'", id); if (!j) throw new Bad("this job is not running", 404); const own = readJson(`${DATA}/jobs/${id}.spec.json`); if (j.pid && own) spawnSync("taskkill", ["/pid", String(j.pid), "/t", "/f"], { windowsHide: true }); finish(id, { code: null, stopped: true }); }
const ends = new Set(); export const onEnd = (f) => ends.add(f);
function finish(id, r) { const j = one("select * from jobs where id=?", id); if (!j || j.state !== "running") return; fresh(); const s = live.get(id); if (s) { clearInterval(s); live.delete(id); } const state = r.stopped || r.code === 76 ? "stopped" : r.code === 75 ? "paused" : r.code === 0 ? "done" : "failed"; run("update jobs set state=?,ended=?,result=? where id=?", state, Date.now(), JSON.stringify(r), id); event({ source: j.source, kind: state === "failed" ? "problem" : "job", area: j.kind, title: `${{ done: "Finished", failed: "Failed", stopped: "Stopped", paused: "Paused" }[state]}: ${j.title}`, detail: state === "failed" ? tail(id, 500) : "", ok: state !== "failed" }); ends.forEach((f) => f({ ...j, state })); tell("jobs", jobs()); }
function follow(id) { live.set(id, setInterval(() => { const r = readJson(result(id)), j = one("select pid from jobs where id=?", id); if (r) finish(id, r); else if (j?.pid && !alive(j.pid)) finish(id, readJson(result(id)) || { code: null, lost: true }); }, 300)); }
export const resume = () => q("select id from jobs where state='running'").forEach((j) => follow(j.id));
export const tail = (id, n = 4000) => { try { const s = fs.statSync(log(id)).size, f = fs.openSync(log(id), "r"), b = Buffer.alloc(Math.min(n, s)); fs.readSync(f, b, 0, b.length, s - b.length); fs.closeSync(f); return b.toString("utf8"); } catch { return ""; } };
export const jobs = (n = 40) => q("select id,kind,film,title,state,source,created,started,ended,args from jobs order by id desc limit ?", n).map((j) => ({ ...j, args: JSON.parse(j.args || "{}") }));
/** renders of every film, also the ones started by Claude Code in a terminal: read from the engine's own files */
const jobCache = new Map(), pace = new Map();
/** how many pictures of a drawing exist, and the newest one. The folders are read, not every single picture: 16,000 questions to the disk several times a second kept the whole website busy (2026-12-24) */
function count(run) {
  let S = jobCache.get(run); if (!S) { const D = new Map(); for (const c of readJson(`${run}/job0.json`)?.chunks || []) { const w = D.get(c.dir) || new Set(); for (const i of c.pictures) w.add(`${String(i).padStart(5, "0")}.jpg`); D.set(c.dir, w); } if (!D.size) return { n: 0, file: null }; S = { D, n: 0, t: 0, file: null, at: 0 }; jobCache.clear(); jobCache.set(run, S); }
  if (Date.now() - S.at < 400) return S; S.at = Date.now(); for (const [dir, w] of S.D) { if (!w.size) { S.D.delete(dir); continue; } let L = []; try { L = fs.readdirSync(dir); } catch { continue; /* not begun */ } for (const x of L) if (w.has(x)) try { const m = fs.statSync(`${dir}/${x}`).mtimeMs; if (S.at - m < 250) continue; /* perhaps still being written */ w.delete(x); S.n++; if (m > S.t) { S.t = m; S.file = `${dir}/${x}`; } } catch { /* gone again */ } } return S;
}
export const renders = () => per("renders", renders_).slice(); function renders_() {
  return films().flatMap((f) => {
    const C = `${CACHE}/${f}`, s = readJson(`${C}/status.json`); if (!s) return []; const running = !s.end && alive(s.pid), o = { film: f, preset: s.preset, stage: s.end ? s.stage : running ? s.stage : "stopped (the process is gone)", running, paused: !running && !!s.paused, by: s.by, started: s.started * 1000, ended: s.end ? s.end * 1000 : null, ok: s.ok, out: s.out, shots: s.shots };
    if (s.draw && s.run) {
      const d = running && s.stage === "drawing" ? count(s.run) : null, n = d ? d.n : s.draw, new_ = d?.file; o.drawn = n; o.draw = s.draw; if (new_) o.preview = new_;
    }
    if (s.compose) { const c = readJson(`${C}/compose.progress.json`); o.compose = s.compose; o.composed = s.stage === "captions and effects" ? (c && c.at > s.started * 1000 && c.total === s.compose ? c.done : 0) : s.compose; }
    if (running) { const [a, b, k] = s.stage === "drawing" ? [o.drawn, o.draw, "d"] : s.stage === "captions and effects" ? [o.composed, o.compose, "c"] : [0, 0, ""]; if (b) { o.percent = Math.round((a / b) * 100); const id = `${s.pid}${k}`; if (!pace.has(id)) { pace.clear(); pace.set(id, { t: Date.now(), n: a }); } const p = pace.get(id), v = (a - p.n) / ((Date.now() - p.t) / 1000); if (a - p.n >= 12 && v > 0) { o.speed = +v.toFixed(2); o.left = Math.round((b - a) / v); } } }
    return [o];
  });
}
let cpu = null; const cpus = () => os.cpus().reduce((a, c) => { const t = Object.values(c.times).reduce((x, y) => x + y); return [a[0] + t - c.times.idle, a[1] + t]; }, [0, 0]);
export async function machine() {
  const now = cpus(), use = cpu ? Math.round((100 * (now[0] - cpu[0])) / Math.max(1, now[1] - cpu[1])) : null; cpu = now; const o = { at: Date.now(), name: os.hostname(), online: true, cpu: use, ram: [+((os.totalmem() - os.freemem()) / 2 ** 30).toFixed(1), +(os.totalmem() / 2 ** 30).toFixed(1)] };
  await new Promise((ok) => { let t = ""; const p = spawn("nvidia-smi", ["--query-gpu=utilization.gpu,memory.used,memory.total,temperature.gpu", "--format=csv,noheader,nounits"], { windowsHide: true }); p.stdout.on("data", (d) => (t += d)); p.on("error", ok); p.on("close", () => { const [g, u, m, c] = t.trim().split(",").map(Number); if (m) Object.assign(o, { gpu: g, vram: [+(u / 1024).toFixed(1), +(m / 1024).toFixed(1)], temp: c }); ok(); }); });
  for (const d of ["C:/", "D:/"]) try { const s = fs.statfsSync(d); (o.disk ||= {})[d[0]] = Math.round((s.bavail * s.bsize) / 2 ** 30); } catch { /* no such drive */ }
  return o;
}
export const probe = (f) => { const r = spawnSync(`${FF}ffprobe`, ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "json", f], { encoding: "utf8", windowsHide: true, timeout: 20000 }); try { const j = JSON.parse(r.stdout), s = j.streams[0], [a, b] = s.r_frame_rate.split("/"); return { w: s.width, h: s.height, fps: Math.round(a / b), length: +(+j.format.duration).toFixed(2) }; } catch { return {}; } };
