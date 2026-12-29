// Drop-in for agy.exe: node ask.mjs [--add-dir D] -p "<prompt with file paths>"  -> plain text on stdout, exit 0.
// It really opens the files. Pictures and video: measured facts (look.py) + a local vision model (vlm.mjs).
// Sound: measured facts only (hear.py), put into words by code. Nothing here ever claims to have heard a thing.
// Exit 2 = could not answer (stderr says why, stdout stays empty). STUDIO_ASK_SECONDS = own time limit (230).
import { spawn, spawnSync } from "node:child_process"; import fs from "node:fs"; import os from "node:os"; import path from "node:path"; import { fileURLToPath } from "node:url";
import { see, close, setDeadline, timeLeft, used, MODEL } from "./vlm.mjs";
const HERE = path.dirname(fileURLToPath(import.meta.url)), PY = process.env.STUDIO_PYTHON || "python", NM = "not measured";
const PIC = /\.(png|jpe?g|webp|bmp)$/i, VID = /\.(mp4|mov|webm|mkv|avi)$/i, SND = /\.(wav|mp3|flac|ogg|m4a|aac)$/i;
const EYES = () => `local vision model ${used || MODEL} looked at sampled pictures; faults in measured[] come from pixel measurements (studio/local/senses)`;
const EARS = "measured from the real audio by hear.py (signal measurements, faster-whisper words, CLAP sound tags); no model judged it by ear";

// ---- arguments, as the callers pass them to agy
const argv = process.argv.slice(2), dirs = []; let prompt = "";
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (a === "-p" || a === "--print" || a === "--prompt") prompt = argv[++i] ?? "";
  else if (a === "--add-dir") dirs.push(argv[++i]);
  else if (["--model", "--settings", "--output-format", "--effort", "--cwd"].includes(a)) i++;
}
setDeadline(Date.now() + 1000 * +(process.env.STUDIO_ASK_SECONDS || 230));

function findFiles() {
  const found = [], seen = new Set();
  const add = (s) => { for (const d of ["", ...dirs, process.cwd()]) { const p = d ? path.resolve(d, s) : s; if (path.isAbsolute(p) && fs.existsSync(p) && fs.statSync(p).isFile()) { const n = path.resolve(p).replaceAll("\\", "/"); if (!seen.has(n)) { seen.add(n); found.push(n); } return true; } } return false; };
  const ext = "\\.(?:png|jpe?g|webp|bmp|mp4|mov|webm|mkv|avi|wav|mp3|flac|ogg|m4a|aac)(?![\\w])";
  // absolute paths first (they may hold spaces), then bare names
  for (const m of prompt.matchAll(new RegExp(`[A-Za-z]:[\\\\/](?:(?![A-Za-z]:[\\\\/])[^"'<>|*?\\n])*?${ext}`, "gi"))) add(m[0]);
  if (!found.length) for (const m of prompt.matchAll(new RegExp(`[^\\s,"'@:]+${ext}`, "gi"))) add(m[0]);
  return found;
}

const work = fs.mkdtempSync(path.join(os.tmpdir(), "ask-"));
const py = (script, args) => new Promise((ok, no) => {
  const p = spawn(PY, ["-I", path.join(HERE, script), ...args], { windowsHide: true }); let o = "", e = ""; const t = setTimeout(() => p.kill(), Math.max(timeLeft(), 20e3));
  p.stdout.on("data", (x) => (o += x)); p.stderr.on("data", (x) => (e += x)); p.on("error", (x) => no(new Error(`cannot start ${PY}: ${x.message}`)));
  p.on("close", (c) => { clearTimeout(t); try { if (c) throw 0; ok(JSON.parse(o.slice(o.search(/^[\[{]/m)))); } catch { no(new Error(`${script} failed: ${e.trim().split("\n").slice(-2).join(" ").slice(0, 300) || `exit ${c}`}`)); } });
});
let nLook = 0;
const look = async (file, extra = []) => (await py("look.py", [file, "--json", "--frames", path.join(work, `l${++nLook}`), "--offset", Math.random().toFixed(2), ...extra]))[0];
const hear = (file, ...a) => py("hear.py", [file, "--json", ...a]);
const clamp = (x) => Math.max(1, Math.min(10, Math.round(x)));
const words = (s, n) => String(s || "").replace(/[|\n\r]+/g, " ").replace(/\s+/g, " ").trim().split(" ").slice(0, n).join(" ");
const S = (props, req = Object.keys(props)) => ({ type: "object", properties: props, required: req });
const INT = { type: "integer", minimum: 1, maximum: 10 }, STR = { type: "string" };
const noNum = (s, n) => words(String(s || "").replace(/(\s*\b(at|from|around)\b)?\s*\[?\d+([.:]\d+)*\s*(s\b|sec\w*)?\]?/gi, "").replace(/\d+/g, ""), n);   // the callers take the first number they find as a score
const factLine = (F) => F.problems.length ? F.problems.map((p) => p.say).join("; ") : "no fault found by measurement";
const PREFACE = "You are a strict reviewer of an animated cartoon. Pictures of one video are in time order, the time is written top left. Judge only what is visible; never say anything about sound.";

// ---- what the sound facts allow to be said
const clear = (H) => (H.mean_word_sure == null ? NM : clamp(H.mean_word_sure * 10 - (H.voice_level?.voice_above_background_db < 8 ? 3 : 0) - (H.clipped_runs ? 2 : 0)));
function soundProblems(H) {
  const P = [], add = (t, say, fix, big) => P.push({ t, say, fix, big });
  if (H.clipped_runs) add(H.at[0] ?? null, `the signal clips (${H.clipped_runs} flat runs, at ${H.at.slice(0, 4).join(", ")} s)`, "lower the gain before the limiter", 3);
  for (const [a, b] of H.silences || []) if (b - a >= 1) add(a, `silence for ${(b - a).toFixed(1)} s from ${a} s`, "fill with room sound or cut the gap", 2);
  const v = H.voice_level?.voice_above_background_db; if (typeof v === "number" && v < 8) add(null, `speech sits only ${v} dB above the background`, "duck music and effects under the voice", 2);
  if (H.hum?.hum) add(null, `a steady hum at ${H.hum.base_hz} Hz in the quiet parts`, "high-pass or notch filter", 2);
  if (typeof H.true_peak_dbfs === "number" && H.true_peak_dbfs > -0.5) add(null, `true peak ${H.true_peak_dbfs} dBFS`, "limit to -1 dBTP", 1);
  if (typeof H.lufs === "number" && Math.abs(H.lufs + 14) > 3) add(null, `loudness ${H.lufs} LUFS, far from -14`, "normalise to -14 LUFS", 1);
  return P;
}
const soundNotes = (H) => [`loudness ${H.lufs} LUFS, true peak ${H.true_peak_dbfs} dBFS`, H.speaking?.words_per_s !== NM && H.speaking ? `speech (${H.language}) at ${H.speaking.words_per_s} words a second, mean word certainty ${H.mean_word_sure}` : "no speech found", H.pitch?.range_semitones ? `pitch ${H.pitch.median_hz} Hz, range ${H.pitch.range_semitones} semitones${H.pitch.monotone ? " (monotone)" : ""}` : `silences: ${(H.silences || []).length}`];

// ---- one handler for every kind of question
async function receipt(f) {
  if (/tone=/i.test(prompt)) { const t = (await hear(f, "--tone")).tones[0]; const H = await hear(f, "--no-words"); return t ? `RECEIVED; duration=${H.duration_s}; tone=${t.at}` : "CANNOT_HEAR (no test tone was found in the signal)"; }
  const H = await hear(f);
  if (/words=/i.test(prompt)) return `RECEIVED; duration=${H.duration_s}; words=${H.text || ""}`;
  return `RECEIVED; duration=${H.duration_s}; first_sound=${H.words?.length ? `speech: ${H.words.slice(0, 4).map((w) => w.w).join(" ")}` : "no speech, sound only"}`;
}
async function musicWhere(f) { const m = (await hear(f, "--music")).music_spans; return m.length ? `MUSIC; start=${m[0][0]}; end=${m.at(-1)[1]}` : "NO_MUSIC"; }
async function whichStumbles(f) {
  const L = (await hear(f, "--no-words")).duration_s, half = (L - 1.2) / 2, J = [];
  for (const [i, ss] of [[0, 0], [1, half + 1.2]]) {
    const c = path.join(work, `h${i}.wav`); await new Promise((ok) => spawn("ffmpeg", ["-v", "error", "-y", "-ss", String(ss), "-t", String(half), "-i", f, c], { windowsHide: true }).on("close", ok));
    J.push((await hear(c, "--stumble")).beat_jump);
  }
  console.error(`beat-grid jumps: ${J.join(" and ")}`);
  if (J.some((x) => x === NM)) return "0";
  return Math.max(...J) > 0.2 && Math.abs(J[0] - J[1]) > 0.12 ? (J[0] > J[1] ? "1" : "2") : "0";
}
async function listenArray(files) {
  const R = [];
  for (const [i, f] of files.entries()) {
    const H = await hear(f), st = H.pitch?.std_semitones, e = st == null ? NM : clamp(2 + st * 1.8), c = clear(H);
    R.push({ clip: +(path.basename(f).match(/clip(\d+)/)?.[1] ?? i + 1), human: NM, expressive: e, clear: c, note: words(`measured: pitch spread ${st ?? "?"} st, ${H.speaking?.words_per_s ?? "?"} words/s, certainty ${H.mean_word_sure ?? "?"}`, 14), how: EARS + ". expressive = pitch spread, clear = speech recognition certainty, human cannot be measured" });
  }
  return JSON.stringify(R.sort((a, b) => (+b.expressive || 0) + (+b.clear || 0) - (+a.expressive || 0) - (+a.clear || 0)));
}
async function soundReview(f) {
  const H = await hear(f, "--tags"), keys = [...(prompt.match(/"scores"\s*:\s*\{([\s\S]*?)\}/)?.[1] || "").matchAll(/"([^"]+)"\s*:/g)].map((m) => m[1]);
  const scores = Object.fromEntries(keys.map((k) => [k, NM]));
  const heard = [...soundNotes(H), !H.music_spans ? "music: not measured" : H.music_spans.length ? `music found from ${H.music_spans[0][0]} to ${H.music_spans.at(-1)[1]} s` : "no music found"];
  return JSON.stringify({ scores, heard: heard.slice(-3), problems: soundProblems(H), how: EARS });
}
async function soundText(files) {
  const out = [];
  for (const f of files) { const H = await hear(f, "--tags"); out.push(`MEASUREMENTS of ${path.basename(f)} (nobody listened; taste, acting and naturalness are not measured)`, ...soundNotes(H).map((x) => `- ${x}`), H.text ? `- words heard: ${H.text}` : "- no words", `- music: ${!H.music_spans ? NM : H.music_spans.length ? H.music_spans.map((s) => s.join("-")).join(", ") + " s" : "none found"}`, ...soundProblems(H).map((p) => `- [${p.t ?? "whole"}] ${p.say} -> ${p.fix}`)); }
  return out.join("\n") + `\nhow: ${EARS}`;
}
async function rankPictures(files) {
  const R = [];
  for (const [i, f] of files.entries()) {
    const F = await look(f), j = await see("This picture is a cover for an animated YouTube Short, shown small on a phone. How strongly would a teenager want to tap it? Judge clear subject, emotion on faces, contrast, readable big text, a question it raises. Use the whole scale 1-10. reason: under 20 words, naming what you see.", [F.keys[0].path], S({ reason: STR, tap: INT, visible_words: STR }));
    R.push({ letter: path.basename(f).match(/^([A-H])\./)?.[1] || "ABCDEFGH"[i], v: j.tap + Math.min(F.contrast, 80) / 200 - F.problems.length * 1.5, why: words(j.reason, 24), text: F.text_lines?.length ? F.text_lines.map((l) => l.text).join(" ") : words(j.visible_words, 12) });
  }
  R.sort((a, b) => b.v - a.v);
  return JSON.stringify({ order: R.map((r) => r.letter), text: Object.fromEntries(R.map((r) => [r.letter, r.text])), why_first: noNum(R[0].why, 24), why_last: noNum(R.at(-1).why, 24), how: EYES() + "; each cover judged alone, then sorted. This order is a weak opinion" });
}
async function pairTest(files) {
  const q = prompt.split(/two takes of the same moment\.?/i)[1]?.split(/Do not run/i)[0] || "", R = [];
  for (const f of files.slice(0, 2)) {
    const F = VID.test(f) ? await look(f) : null; if (!F) throw new Error(`a video was expected: ${f}`);
    const j = await see(`${PREFACE}\nQuestion about this take: ${q}\nDescribe what you see (seen, under 20 words).`, F.keys.map((k) => k.path), S({ seen: STR }), { temp: 0.15 });
    R.push({ ...j, measured: F.problems.length, fault: F.problems[0]?.say });
  }
  const [A, B] = R, better = A.measured === B.measured ? "tie" : A.measured < B.measured ? "A" : "B";   // only measurements decide: the model preferred nothing it could be trusted with
  return JSON.stringify({ better, defect_in_A: A.measured > 0, defect_in_B: B.measured > 0, why: words([["A", A], ["B", B]].map(([n, x]) => (x.fault ? `${n} measured: ${words(x.fault, 9)}.` : `${n} seen: ${words(x.seen, 9)}.`)).join(" "), 25), how: "measured faults decide; a tie means the measurements see no difference. The descriptions are from the local vision model" });
}
const KINDS = ["stiff", "face", "broken", "floating", "clipping", "light", "shadow", "boring", "continuity", "unclear"];
// scene_review writes <cache>/<film>/audit/review/watch-*.mp4 from <cache>/<film>/draft-plan.json (or plan.json): scene n starts at shots[n-1].f / 30
function planTimes(f) {
  if (!/\/audit\/review\/[^/]+$/.test(f)) return null;
  const len = +spawnSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], { windowsHide: true, encoding: "utf8" }).stdout;
  for (const n of ["draft-plan.json", "plan.json"]) try { const s = JSON.parse(fs.readFileSync(path.resolve(f, "../../..", n), "utf8")).shots, end = (s.at(-1).f + s.at(-1).d) / 30; if (Math.abs(end - len) < 0.5 && s.every((x, i) => !i || x.f > s[i - 1].f)) return s.map((x) => (x.f / 30).toFixed(3)); } catch { /* not this one */ }
  return null;
}
async function sceneFaults(f) {
  const known = planTimes(f), scenes = await py("look.py", [f, "--scenes", "--frames", path.join(work, "sc"), ...(known ? ["--starts", known.join(",")] : [])]), [F, H] = [await look(f, ["--no-text"]), await hear(f, "--no-words")];
  const at = (t) => (scenes.find((s) => t >= s.start && t < s.end) || scenes.at(-1)).n, out = [], done = new Set();
  const KIND = { black: "broken", frozen: "boring", magenta: "broken", flicker: "light", empty: "broken", dark: "light" };
  for (const p of F.problems) if (p.t != null && KIND[p.kind]) out.push(`SCENE ${at(p.t + 0.05)} | ${KIND[p.kind]} | measured: ${words(p.say, 25)} | 10`);
  for (const p of soundProblems(H)) if (p.t != null) out.push(`SCENE ${at(p.t)} | sound | measured: ${words(p.say, 20)} | 9`);
  const order = scenes.map((_, i) => i), start = Math.floor(Math.random() * 3); order.push(...order.splice(0, start)); let slow = 0, until = 0; const budget = 1000 * +(process.env.STUDIO_SCENE_SECONDS || 200);
  for (let i = 0; i < order.length && timeLeft() > Math.max(slow * 1.4, 25e3) && (!until || Date.now() + slow < until); i += 3) {
    const part = order.slice(i, i + 3).map((k) => scenes[k]), t = Date.now(), list = part.map((s, k) => `pictures ${k * 3 + 1}-${k * 3 + 3} = scene ${s.n}`).join("; ");
    try {
      const j = await see(`${PREFACE} It is a small rough draft, so do not judge sharpness, captions or music. Three pictures per scene in time order: ${list}. List only faults you clearly see (limbs through bodies, floating, broken or missing things, blank faces, nothing changing, unreadable picture). sure = 1-10. An empty list is a good answer.`, part.flatMap((s) => s.pictures), S({ faults: { type: "array", maxItems: 6, items: S({ scene: { type: "integer", enum: part.map((s) => s.n) }, kind: { type: "string", enum: KINDS }, what: STR, sure: INT }) } }));
      for (const x of j.faults) if (x.sure >= 3) out.push(`SCENE ${x.scene} | ${x.kind} | ${words(x.what, 30)} | ${Math.min(x.sure, 5)}`); part.forEach((s) => done.add(s.n));
    } catch (e) { console.error(e.message); if (!done.size && !out.length) throw e; break; }
    slow = Date.now() - t; until ||= Date.now() + budget;   /* counted from the first answer: waiting for the card does not count, and a second round still gets its turn */
  }
  const left = scenes.filter((s) => !done.has(s.n)).map((s) => s.n);
  return [...out.slice(0, 16), ...(known ? [] : ["NOTE: no plan was found beside the video, scene numbers were counted from the picture and may be off"]), ...(left.length ? [`NOT LOOKED AT by the local model (time ran out): scenes ${left.join(", ")}`] : []), `VOICE | ${NM} | no local model can judge how human a voice sounds`].join("\n") + `\n`;
}
async function designLines(f) {
  const F = await look(f, ["--no-text"]), K = ["PLACES", "PROPS", "SURFACES", "PEOPLE", "LIGHT"];
  const j = await see(`${prompt.split(/Answer with exactly/i)[0].replace(/[A-Za-z]:[\\/]\S+/g, "")}\nFor each of PLACES, PROPS, SURFACES (colours and materials), PEOPLE (character design) and LIGHT name the biggest weakness you see (under 25 words). No scores.`, [F.keys[0].path], S(Object.fromEntries(K.map((k) => [k, STR]))));
  return K.map((k) => `${k} | ${NM} | model opinion: ${noNum(j[k], 25)}`).join("\n");
}
async function scoreSheet(f) {
  const F = await look(f, ["--keys", "8", "--changes", "2"]), H = await hear(f, "--tags");
  const K = ["character design", "character consistency", "animation movement", "facial acting", "body language", "camera", "lighting", "effects", "story clarity", "emotional impact", "editing and pace", "captions"];
  const j = await see(`${PREFACE} For each item say what you see (under 14 words). No scores. Then the worst visible problems with fixes, the best moments and where a viewer would leave.\nMeasured facts: ${factLine(F)}. Cuts at ${F.cuts?.slice(0, 20).join(", ") || "none"} s.`, F.keys.map((k) => k.path), S({ notes: S(Object.fromEntries(K.map((k) => [k, STR]))), problems: { type: "array", maxItems: 6, items: S({ at: STR, wrong: STR, fix: STR }) }, best: STR, swipe: STR }), { tokens: 1600 });
  const P = [...F.problems.map((p) => `[${p.t ?? 0} s] measured: ${p.say}`), ...soundProblems(H).map((p) => `[${p.t ?? 0} s] measured: ${p.say} -> ${p.fix}`), ...j.problems.map((p) => `[${p.at}] model opinion: ${noNum(p.wrong, 25)} -> ${noNum(p.fix, 20)}`)];
  const text = ["SCORES: none. No local model can score a film.", ...K.map((k) => `${k}: ${NM} - model opinion: ${noNum(j.notes[k], 14)}`), `voice: ${NM}`, `music and sound: ${NM}`, `OVERALL: ${NM}`, "WORST PROBLEMS:", ...P.slice(0, 8), "BEST MOMENTS:", /[a-z]{4}/i.test(j.best) ? noNum(j.best, 30) : "none named", "SWIPE RISK:", noNum(j.swipe, 30), `how: ${EYES()}; voice and music are not judged, only measured: ${soundNotes(H).join("; ")}`].join("\n");
  // no line may read like a score to review_rounds.mjs: put space between a score's name and any number that follows it
  return [...K, "voice", "music and sound", "overall"].reduce((t, k) => t.replace(new RegExp(`(${k})(?=[^0-9\\n]{0,12}\\d)`, "gi"), "$1 (no score here)"), text);
}
async function general(files) {
  const pics = [], facts = [];
  for (const f of files) {
    if (SND.test(f)) { const H = await hear(f); facts.push(`${path.basename(f)} (sound, measured): ${soundNotes(H).join("; ")}${H.text ? `; words: ${H.text}` : ""}`); continue; }
    const F = await look(f, files.length > 2 ? ["--keys", "3", "--changes", "0"] : []); pics.push(...F.keys.map((k) => k.path));
    facts.push(`${path.basename(f)} (${F.kind}, pictures ${pics.length - F.keys.length + 1}-${pics.length}): ${factLine(F)}${F.text_lines?.length ? `; text read: ${[...new Set(F.text_lines.map((l) => l.text))].slice(0, 8).join(" / ")}` : ""}`);
    if (VID.test(f)) { const H = await hear(f).catch(() => null); if (H) facts.push(`sound, measured only: ${soundNotes(H).join("; ")}; ${soundProblems(H).map((p) => p.say).join("; ")}`); }
  }
  const json = /\b(JSON)\b/.test(prompt), q = `${prompt.replace(/@?[A-Za-z]:[\\/]\S+/g, "(file)")}\n\nGive no numeric scores, only what you see.\nYou cannot hear: about sound, only repeat the measured facts below and never claim to have listened.\nMeasured facts:\n${facts.join("\n")}`;
  if (json) { const j = await see(q, pics.slice(0, 16), /array/i.test(prompt) ? { type: "array", items: { type: "object" } } : { type: "object" }, { tokens: 1500 }); if (Array.isArray(j)) j.forEach((x) => (x.how = EYES())); else j.how = EYES(); return JSON.stringify(j); }
  return `${await see(q, pics.slice(0, 16), null, { tokens: 1100 })}\n\nMeasured:\n${facts.join("\n")}\nhow: ${EYES()}`;
}

let code = 0, text = "";
try {
  if (!prompt.trim()) throw new Error('usage: node ask.mjs [--add-dir DIR] -p "question with file paths"');
  const files = findFiles(); if (!files.length) throw new Error("no existing picture, video or sound file is named in the prompt");
  const allSound = files.every((f) => SND.test(f)), f = files[0];
  if (/RECEIVED;\s*duration=/i.test(prompt)) text = await receipt(f);
  else if (/MUSIC;\s*start=/i.test(prompt)) text = await musicWhere(f);
  else if (/exactly one character: 1, 2, or 0/i.test(prompt)) text = await whichStumbles(f);
  else if (/JSON array/i.test(prompt) && /one object per clip/i.test(prompt)) text = await listenArray(files);
  else if (/"scores"\s*:\s*\{/.test(prompt) && !files.some((x) => PIC.test(x))) text = await soundReview(f);
  else if (/"better"\s*:/.test(prompt) && files.length >= 2) text = await pairTest(files);
  else if (/"order"\s*:\s*\[letters/.test(prompt)) text = await rankPictures(files);
  else if (/SCENE number \| KIND/.test(prompt) && VID.test(f)) text = await sceneFaults(f);
  else if (/PLACES \| score/.test(prompt)) text = await designLines(f);
  else if (/SCORES \(each 1 to 10/.test(prompt) && VID.test(f)) text = await scoreSheet(f);
  else if (allSound) text = await soundText(files);
  else text = await general(files);
  console.error(`answered by ${used ? `local model ${used} + measurements` : "local measurements (no language model)"} (studio/local/senses)`);
} catch (e) { code = 2; console.error(`LOCAL SENSES could not answer: ${e.message}`); }
await close();
try { fs.rmSync(work, { recursive: true, force: true }); } catch { /* a temp folder stays behind */ }
if (!code) process.stdout.write(text + "\n");
process.exitCode = code;
