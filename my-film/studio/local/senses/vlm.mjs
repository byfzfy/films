// The one door to a local vision model. llama-server on 8791 when the studio already runs it (the lead holds the card then);
// otherwise Ollama, with the card lock D:/studio/gpu.lock held by THIS process (same file format and dead-owner rule as studio/tools/models.py)
// and the model unloaded before the lock is given back.
import fs from "node:fs"; import { spawnSync } from "node:child_process";
const LOCK = process.env.STUDIO_GPU_LOCK || "D:/studio/gpu.lock", OLLAMA = "http://127.0.0.1:11434", LLAMA = "http://127.0.0.1:8791";
export const MODEL = process.env.STUDIO_EYES || "qwen3.5:4b";
const NEED_MB = +(process.env.STUDIO_EYES_MB || (MODEL.includes("9b") ? 5200 : 3500));
const nap = (ms) => new Promise((ok) => setTimeout(ok, ms)), alive = (pid) => { try { process.kill(pid, 0); return true; } catch (e) { return e.code === "EPERM"; } };
const call = async (url, body, ms) => { const r = await fetch(url, { method: body ? "POST" : "GET", headers: { "content-type": "application/json" }, body: body && JSON.stringify(body), signal: AbortSignal.timeout(Math.max(ms, 1000)) }); const j = await r.json().catch(() => null); if (!r.ok || !j) throw new Error(`${url} answered ${r.status} ${JSON.stringify(j)?.slice(0, 160)}`); return j; };
let back = null, mine = false, deadline = Date.now() + 230e3;
export const setDeadline = (t) => { deadline = t; };
export const timeLeft = () => deadline - Date.now();
export let used = "";

const release = () => { if (mine) { mine = false; try { if (JSON.parse(fs.readFileSync(LOCK, "utf8")).pid === process.pid) fs.unlinkSync(LOCK); } catch { /* already gone */ } } };
process.on("exit", release); for (const s of ["SIGINT", "SIGTERM"]) process.on(s, () => process.exit(130));

async function lock() {
  let who = "somebody";
  while (true) {
    try { fs.writeFileSync(LOCK, JSON.stringify({ pid: process.pid, model: `senses ${MODEL}` }), { flag: "wx" }); mine = true; return; } catch (e) { if (e.code !== "EEXIST") throw new Error(`cannot write the card lock ${LOCK}: ${e.message}`); }
    try { const q = JSON.parse(fs.readFileSync(LOCK, "utf8")); who = `${q.model} (process ${q.pid})`; if (!alive(q.pid)) { fs.unlinkSync(LOCK); continue; } } catch { /* being written this moment */ }
    if (timeLeft() < 30e3) throw new Error(`the graphics card is held by ${who}; nothing was looked at. Try again later or raise STUDIO_ASK_SECONDS.`);
    await nap(2000 + Math.random() * 1500);
  }
}
const freeMB = () => { const r = spawnSync("nvidia-smi", ["--query-gpu=memory.free", "--format=csv,noheader,nounits"], { windowsHide: true, encoding: "utf8" }); return r.status === 0 ? +r.stdout.split("\n")[0] : Infinity; };

async function open() {
  if (back) return back;
  try { await call(`${LLAMA}/health`, null, 1500); const p = await call(`${LLAMA}/props`, null, 1500); if (p.modalities?.vision) { used = `llama-server ${String(p.model_path || "").split(/[\\/]/).pop()}`; return (back = "llama"); } } catch { /* not running */ }
  await lock();
  try {
    const ps = await call(`${OLLAMA}/api/ps`, null, 4000);
    if (!ps.models?.some((m) => m.name === MODEL)) while (freeMB() < NEED_MB) { if (timeLeft() < 60e3) throw new Error(`only ${freeMB()} MB of graphics memory are free, ${MODEL} needs ${NEED_MB}: a render is probably running`); await nap(3000); }
  } catch (e) { release(); throw /fetch failed/.test(e.message) ? new Error(`Ollama does not answer on ${OLLAMA}. Start it (ollama serve).`) : e; }
  used = `Ollama ${MODEL}`; return (back = "ollama");
}

/** unload and give the card back. Safe to call when nothing was opened */
export async function close() {
  if (back === "ollama") {
    try { await call(`${OLLAMA}/api/generate`, { model: MODEL, keep_alive: 0 }, 20e3); for (let i = 0; i < 20; i++) { if (!(await call(`${OLLAMA}/api/ps`, null, 3000)).models?.some((m) => m.name === MODEL)) break; await nap(500); } } catch { /* Ollama drops it by itself after keep_alive */ }
  }
  back = null; release();
}

/** one question with pictures. schema = JSON schema (answer is the parsed object) or null (answer is text). check(obj) may throw to ask again */
export async function see(text, pictures = [], schema = null, { seed = Math.floor(Math.random() * 1e6), check, tokens = 900, temp = 0.3 } = {}) {
  const b = await open(), img = pictures.map((p) => fs.readFileSync(p).toString("base64")); let last = "";
  let b_ = b;
  for (let i = 0; i < 3; i++) {
    const left = timeLeft(); if (left < 8000) break;
    try {
      if (!back) b_ = await open();          // the server went away between two tries: look again who can answer
      let out;
      if (b_ === "llama") out = (await call(`${LLAMA}/v1/chat/completions`, { messages: [{ role: "user", content: [...img.map((u) => ({ type: "image_url", image_url: { url: `data:image/jpeg;base64,${u}` } })), { type: "text", text }] }], temperature: temp, seed: seed + i, max_tokens: tokens, chat_template_kwargs: { enable_thinking: false }, ...(schema ? { response_format: { type: "json_schema", json_schema: { name: "a", schema, strict: true } } } : {}) }, left)).choices[0].message.content;
      else { const r = await call(`${OLLAMA}/api/chat`, { model: MODEL, stream: false, think: false, ...(schema ? { format: schema } : {}), keep_alive: "40s", options: { num_ctx: 8192, temperature: temp, seed: seed + i, num_predict: tokens }, messages: [{ role: "user", content: text, images: img }] }, left); if (r.prompt_eval_count >= 8192 - tokens) throw new Error("too many pictures for one question: the model would not see all of them"); out = r.message.content; }
      if (!schema) { if (out.trim()) return out.trim(); throw new Error("empty answer"); }
      const j = JSON.parse(out.match(/[\[{][\s\S]*[\]}]/)[0]); for (const k of schema.required || []) if (!(k in j)) throw new Error(`missing "${k}"`); check?.(j); return j;
    } catch (e) { last = e.message; if (b_ === "llama" && /fetch failed|answered 5/.test(e.message)) { back = null; await nap(3000); } }
  }
  throw new Error(`${used || MODEL} gave no usable answer: ${last || "no time left"}`);
}
