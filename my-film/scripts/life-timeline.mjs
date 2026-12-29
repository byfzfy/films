// Builds src/films/life/timeline.json from scenes.json and the measured voice files in public/voice/life-*.wav.
//   node scripts/life-timeline.mjs
import fs from "node:fs";
import path from "node:path";

const ROOT = path.join(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Z]:)/, "$1")), "..");
const scenes = JSON.parse(fs.readFileSync(path.join(ROOT, "src/films/life/scenes.json"), "utf8"));
const FPS = 30;

const wavSec = (f) => {
  const b = fs.readFileSync(f);
  let o = 12, rate = 0, dataLen = 0;
  while (o < b.length - 8) {
    const id = b.toString("ascii", o, o + 4);
    const len = b.readUInt32LE(o + 4);
    if (id === "fmt ") rate = b.readUInt32LE(o + 16); // byte rate at +8 in chunk body
    if (id === "data") { dataLen = len; break; }
    o += 8 + len + (len % 2);
  }
  return dataLen / rate;
};
// per-frame loudness (0..1) of a 16-bit PCM wav, for lip-sync
const envelope = (f) => {
  const b = fs.readFileSync(f);
  let o = 12, rate = 0, ch = 1, bits = 16, start = 0, len = 0;
  while (o < b.length - 8) {
    const id = b.toString("ascii", o, o + 4);
    const l = b.readUInt32LE(o + 4);
    if (id === "fmt ") { ch = b.readUInt16LE(o + 10); rate = b.readUInt32LE(o + 12); bits = b.readUInt16LE(o + 22); }
    if (id === "data") { start = o + 8; len = l; break; }
    o += 8 + l + (l % 2);
  }
  if (bits !== 16) return [];
  const n = len / 2 / ch, per = rate / FPS, out = [];
  for (let fr = 0; fr * per < n; fr++) {
    let acc = 0, c = 0;
    for (let i = Math.floor(fr * per); i < Math.min(n, (fr + 1) * per); i++) { const v = b.readInt16LE(start + i * 2 * ch) / 32768; acc += v * v; c++; }
    out.push(Math.sqrt(acc / Math.max(1, c)));
  }
  const mx = Math.max(...out, 1e-6);
  return out.map((v) => Math.round(Math.min(1, (v / mx) * 1.25) * 100) / 100);
};
// sound world: ambience per set, music per stretch of story
const AMB = (s) => {
  const day = ["dawn", "sunrise", "day", "morning"].includes(s.tod);
  switch (s.s) {
    case "stadium": return ["life/amb-stadium.wav", s.fx === "heartbeat" ? 0.08 : 0.15];
    case "void": return ["life/amb-void.wav", 0.22];
    case "hospital": case "clinic": return ["life/amb-hospital.wav", 0.22];
    case "street": return [day ? "life/amb-street-day.wav" : "life/amb-street-night.wav", 0.26];
    case "track": case "field": case "bench": return [day || !s.tod ? "life/amb-outdoor.wav" : "life/amb-outdoor-night.wav", 0.26];
    case "classroom": return ["life/amb-class.wav", 0.2];
    case "kitchen": return ["life/amb-kitchen.wav", 0.2];
    case "party": return ["life/amb-party.wav", 0.3];
    case "bus": return ["life/amb-bus.wav", 0.28];
    case "gym": return ["life/amb-gym.wav", 0.24];
    case "hall": return ["life/amb-stadium-low.wav", 0.18];
    case "studio": return ["life/amb-room-day.wav", 0.14];
    default: return [day ? "life/amb-room-day.wav" : "life/amb-room-night.wav", 0.2];
  }
};
const MUSIC_BY_CH = { 0: "tension", 1: "wonder", 2: "struggle", 3: "struggle", 4: "sad", 5: "tension", 6: "sad", 7: "sad", 8: "tension", 9: "wonder" };
const musicFor = (i, ch) => {
  if (ch === 8 && i >= 119 && i <= 126) return null; // the race: silence, heartbeat, breath
  if (ch === 8 && i >= 127) return "triumph";
  if (ch === 9 && i >= scenes.length - 6) return "triumph";
  return MUSIC_BY_CH[ch] ?? "wonder";
};
const WORDS_F = path.join(ROOT, "src/films/life/words.json");
const WORDS = fs.existsSync(WORDS_F) ? JSON.parse(fs.readFileSync(WORDS_F, "utf8")) : {};
let missing = 0;
const voice = (id, text = "") => {
  const f = path.join(ROOT, "public/voice", `life-${id}.wav`);
  if (!fs.existsSync(f)) {
    if (!process.argv.includes("--estimate")) throw new Error("missing " + f);
    missing++;
    return Math.ceil((text.split(/\s+/).length / 3.3 + 0.3) * FPS);
  }
  return Math.ceil(wavSec(f) * FPS);
};

// caption chunks: split on punctuation, then into pieces of at most 7 words
const chunks = (text) => {
  const parts = text.match(/[^.,!?;:]+[.,!?;:]*/g) ?? [text];
  const out = [];
  for (const p of parts) {
    const w = p.trim().split(/\s+/).filter(Boolean);
    if (!w.length) continue;
    const n = Math.ceil(w.length / 7);
    const size = Math.ceil(w.length / n);
    for (let i = 0; i < w.length; i += size) out.push(w.slice(i, i + size).join(" "));
  }
  // merge tiny trailing pieces into the previous one when it stays short
  const merged = [];
  for (const c of out) {
    const prev = merged[merged.length - 1];
    if (prev && c.split(" ").length <= 2 && prev.split(" ").length + c.split(" ").length <= 8) merged[merged.length - 1] = prev + " " + c;
    else merged.push(c);
  }
  return merged;
};

let f = 0;
let curCh = 0;
const spans = []; // [kind, key, from, to]
const span = (kind, key, from, to) => {
  const last = [...spans].reverse().find((x) => x[0] === kind);
  if (last && last[1] === key && last[3] === from) last[3] = to;
  else spans.push([kind, key, from, to]);
};
const voiced = []; // [from, to] frames where a voice is speaking
let prevSet = null;
const items = [];
const audio = [];
const chapters = [];
scenes.forEach((s, i) => {
  const k = String(i).padStart(3, "0");
  if (s.ch) {
    const vd = voice(`c${k}`, s.ch[1] + ' chapter');
    const dur = 18 + vd + 30;
    items.push({ kind: "chapter", from: f, dur, num: s.ch[0], title: s.ch[1] });
    audio.push({ from: f + 4, file: "sfx/whoosh.wav", vol: 0.45 });
    audio.push({ from: f + 14, file: `voice/life-c${k}.wav`, vol: 0.95 });
    voiced.push([f + 14, f + 14 + vd]);
    curCh = Number(s.ch[0]);
    span("music", musicFor(i, curCh), f, f + dur);
    prevSet = null;
    chapters.push({ from: f, title: s.ch[1], num: s.ch[0] });
    f += dur;
  }
  const lead = 6;
  const nd = voice(`n${k}`, s.t);
  let dur = lead + nd;
  const caps = [];
  const cs = chunks(s.t);
  const total = cs.reduce((a, c) => a + c.length, 0);
  let acc = 0;
  const ww = WORDS[`n${k}`];
  const nText = s.t.split(/\s+/).filter(Boolean).length;
  let wAcc = 0;
  for (const c of cs) {
    let from = lead + Math.round((acc / total) * nd);
    if (ww && ww.length) {
      // caption appears when its first word is actually spoken (Whisper word timings)
      const wi = Math.min(ww.length - 1, Math.round((wAcc / nText) * ww.length));
      from = lead + Math.max(0, Math.floor(ww[wi][0] * FPS) - 2);
    }
    caps.push({ from, to: 0, text: c });
    acc += c.length;
    wAcc += c.split(/\s+/).length;
  }
  caps.forEach((c, j) => (c.to = j + 1 < caps.length ? caps[j + 1].from : lead + nd));
  audio.push({ from: f + lead, file: `voice/life-n${k}.wav`, vol: 0.95 });
  voiced.push([f + lead, f + lead + nd]);
  let talk = null;
  let bubbleAt = null;
  if (s.b) {
    bubbleAt = dur + 4;
    if (s.b[2]) {
      const bd = voice(`b${k}`, s.b[1]);
      audio.push({ from: f + bubbleAt + 4, file: `voice/life-b${k}.wav`, vol: 0.9 });
      voiced.push([f + bubbleAt + 4, f + bubbleAt + 4 + bd]);
      const vf = path.join(ROOT, "public/voice", `life-b${k}.wav`);
      if (fs.existsSync(vf)) talk = { at: bubbleAt + 4, env: envelope(vf) };
      dur = bubbleAt + 4 + bd + 10;
    } else dur = bubbleAt + 50;
  }
  dur += s.end ? 36 : 22; // a breath between lines
  dur = Math.max(dur, 84);
  if (s.fx) audio.push({ from: f + (s.fx === "cheer" ? Math.max(3, lead + nd - 8) : 3), file: `sfx/${s.fx}.wav`, vol: ["impact", "crack"].includes(s.fx) ? 0.8 : s.fx === "cheer" ? 0.22 : 0.45 });
  items.push({ kind: "scene", from: f, dur, i, caps, bubbleAt, talk });
  const [amb, avol] = AMB(s);
  span("amb", `${amb}|${avol}`, f, f + dur);
  span("music", musicFor(i, curCh), f, f + dur);
  if (prevSet && prevSet !== s.s) audio.push({ from: f, file: "life/swish.wav", vol: 0.16 });
  prevSet = s.s;
  // footsteps on the walk / run cycle of the first mover (same maths as poseOf in folk.tsx)
  const movers = (s.a ?? []).map((a, ai) => ({ a, ai })).filter(({ a }) => a[2] === "walk" || a[2] === "run");
  for (const { a, ai } of movers.slice(0, 1)) {
    const run = a[2] === "run", w = run ? 0.42 : 0.2;
    const seed = ai * 1.7 + a[3] * 0.01;
    let last = null, n = 0;
    for (let L = 0; L < dur; L++) {
      const k2 = Math.floor((w * (f + L + ai * 11) + seed) / Math.PI);
      if (last !== null && k2 !== last) audio.push({ from: f + L, file: `life/${run ? "run" : "step"}${n++ % 4}.wav`, vol: (run ? 0.3 : 0.26) * (0.85 + 0.15 * Math.sin(L * 1.7)) });
      last = k2;
    }
  }
  f += dur;
});
const TITLE = 300;
items.push({ kind: "title", from: f, dur: TITLE });
audio.push({ from: f, file: "sfx/sting.wav", vol: 0.6 });
span("music", "triumph", f, f + TITLE);
f += TITLE;
const MUSIC_VOL = { wonder: 0.16, struggle: 0.15, sad: 0.16, tension: 0.15, triumph: 0.13 };
const loops = spans.filter((x) => x[1]).map(([kind, key, from, to]) => kind === "amb"
  ? { from, dur: to - from, file: key.split("|")[0], vol: Number(key.split("|")[1]), fade: 12 }
  : { from, dur: to - from, file: `life/mus-${key}.wav`, vol: MUSIC_VOL[key], fade: 36, music: true });

fs.writeFileSync(path.join(ROOT, "src/films/life/timeline.json"), JSON.stringify({ total: f, items, audio, chapters, loops, voiced }));
const mmss = (fr) => `${Math.floor(fr / FPS / 60)}:${String(Math.floor((fr / FPS) % 60)).padStart(2, "0")}`;
console.log(`total ${f} frames = ${mmss(f)}  (${items.length} items, ${audio.length} audio cues)`);
if (missing) console.log(`ESTIMATED: ${missing} voice files missing`);
console.log("0:00 Prologue");
for (const c of chapters) console.log(`${mmss(c.from)} Chapter ${c.num}: ${c.title}`);
