// What the studio has learned. One file is the source: studio/knowledge/lessons.json. The pages, the learn command and every production step read it here.
// status: viewers = real viewer numbers stand behind it, checked = seen in our own pictures, measured or won a blind test, untested = seen elsewhere or a rule without proof.
import * as SO from "./song.mjs"; import fs from "node:fs"; import { ROOT, CACHE, sha, atomic, readJson, Bad } from "./core.mjs"; import { save } from "./watch.mjs"; import { isStyle, nameOf, KEYS } from "./styles.mjs"; import { styleOf } from "./limits.mjs";
const P = "studio/knowledge/lessons.json", OWN = process.env.STUDIO_LESSONS, FILE = OWN || `${ROOT}/${P}`, today = () => new Date().toLocaleDateString("sv"), plain = (t) => String(t || "").trim().replace(/\s+/g, " ");
export const STATUS = { viewers: "From viewer numbers", checked: "Checked by us", untested: "Still trying out" }, PARTS = ["story", "voice", "scenes", "sound", "edit", "render", "check", "pack"];
let C = { t: 0, d: null };
export function all() { let t = 0; try { t = fs.statSync(FILE).mtimeMs; } catch { /* no file yet */ } if (!C.d || C.t !== t) C = { t, d: { films: {}, lessons: [], ...readJson(FILE, {}) } }; return C.d; }
/** reads the newest file, changes it, writes it. The old version is kept in the history */
function change(fn, source) { let old = null; try { old = fs.readFileSync(FILE); } catch { /* first time */ } const J = { films: {}, lessons: [], ...(old ? JSON.parse(old) : {}) }, r = fn(J), t = JSON.stringify(J, null, 1); if (OWN) atomic(FILE, Buffer.from(t)); else save(P, t, old ? sha(old) : null, source); C.d = null; return r; }

// ---- adding
const WORDS = (t) => new Set(plain(t).toLowerCase().match(/[a-zà-ÿ0-9]{4,}/g) || []), same = (a, b) => { const A = WORDS(a), B = WORDS(b); if (!A.size || !B.size) return 0; let n = 0; for (const x of A) if (B.has(x)) n++; return n / (A.size + B.size - n); };
const PART_OF = { animation: ["scenes"], acting: ["scenes", "voice"], environments: ["scenes"], composition: ["scenes"], strategy: ["story", "pack"], psychology: ["story"], niche: ["story"], search: ["pack"], efficiency: ["render", "scenes"], characters: ["scenes"], camera: ["scenes"], lighting: ["scenes"], effects: ["scenes"], editing: ["edit", "scenes"], sound: ["sound"], voice: ["voice"], thumbnails: ["pack"], story: ["story"], swipe: ["story", "scenes"], research: ["story"], retention: ["story", "check"], rendering: ["render"], checking: ["check"], mistakes: ["scenes", "check"], experiments: ["scenes"], preferences: PARTS };
/** style: a lesson may belong to one animation style (normal, stick, blocky). Without one it counts for every style, like all older lessons. */
const mine = (l, s) => !l.style || !s || l.style === s;
/** o: { evidence, status, film, parts, weak, style }. Without evidence a lesson is always "untested"; "viewers" needs a number in the evidence */
/*  add({ cat, text, source, evidence, parts, formats, status }) gives back only the id; a lesson that is already there is not added twice */
export function add(cat, text, source = "website", o = {}) {
  if (cat && typeof cat === "object") { const { cat: c, text: t, source: s = "website", ...r } = cat; return add(PART_OF[c] ? c : "experiments", t, s, { ...r, source: s }).id; }
  text = plain(text); if (text.length < 8) throw new Bad("write the lesson first"); const ev = plain(o.evidence), st = !ev ? "untested" : o.status === "viewers" && /\d/.test(ev) ? "viewers" : o.status === "untested" ? "untested" : "checked", film = plain(o.film), look = plain(o.style).toLowerCase(); if (look && !isStyle(look)) throw new Bad(`A lesson can belong to one of these styles: ${KEYS.join(", ")}. Leave it out when it counts for all.`);
  return change((J) => {
    /* never one lesson for two styles: the same sentence can be right for stick figures and wrong for drawn people. A lesson for all covers the new one */ const near = J.lessons.filter((l) => same(l.text, text) > 0.72), twin = near.find((l) => (l.style || "") === look) || near.find((l) => !l.style), rank = { untested: 0, checked: 1, viewers: 2 };
    if (twin) { twin.updated = today(); if (ev && !twin.evidence.includes(ev)) twin.evidence = plain(`${twin.evidence} ${today()}: ${ev}`); if (rank[st] > rank[twin.status]) twin.status = st; if (film && !twin.films.includes(film)) twin.films.push(film); return { id: twin.id, known: true, status: twin.status }; }
    let id = text.toLowerCase().normalize("NFD").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").split("-").slice(0, 6).join("-") || "lesson"; for (let n = 2, b = id; J.lessons.some((l) => l.id === id); n++) id = `${b}-${n}`;
    J.lessons.unshift({ id, cat, text, status: st, evidence: ev || "Nothing was written down as proof.", source: /^(https?:\/\/|[\w.-]+\/)/.test(o.source || "") ? o.source : source, date: today(), parts: ((P_) => (P_.length ? P_ : PART_OF[cat] || ["scenes"]))((o.parts || []).filter((p) => PARTS.includes(p))), formats: o.formats || ["all"], ...(look ? { style: look } : {}), films: film ? [film] : [], skill: [], mistake: cat === "mistakes", rule: cat === "preferences", weak: plain(o.weak), updated: today() }); return { id, known: false, status: st };
  }, source);
}

// ---- before a step
const kind = (w) => { const t = (typeof w === "string" ? w : [w?.format, w?.kind, w?.show, w?.series, w?.what].filter(Boolean).join(" ")).toLowerCase(), f = new Set(); if (/mommy|bunny/.test(t)) f.add("mommy").add("short"); if (/long|custom|16:9|wide/.test(t) || w?.long || w?.wide) f.add("long"); if (/lane|battle|versus|\bvs\b/.test(t)) f.add("lanes"); if (!f.has("long")) f.add("short"); return f; };
/** the lessons that fit one step best, at most `max`. Fixed rules first, then what viewers and our own checks support, newest mistakes before older ones; the last few are experiments.
    The list can be used as text too: `${forStep("scenes", want, film)}` gives lines for a prompt. */
export function forStep(part, want = "", film = "", max = 14) {
  const own = (typeof want === "object" && want?.animation) || (/^[\w-]+$/.test(film) && fs.existsSync(`${ROOT}/src/films/${film}`) ? styleOf(film) : ""), F = kind(want), W = WORDS(typeof want === "string" ? want : JSON.stringify(want || "")), now = Date.now(), cat = {};
  const L = all().lessons.filter((l) => l.parts.includes(part) && l.formats.some((f) => f === "all" || F.has(f)) && mine(l, own)).map((l) => { const age = Math.max(0, (now - Date.parse(l.updated || l.date)) / 864e5); let s = l.rule ? 100 : { viewers: 60, checked: 40, untested: 10 }[l.status]; if (l.mistake) s += 14 * Math.exp(-age / 45); s += 6 * Math.exp(-age / 90); if (film && l.films.includes(film)) s += 12; if (l.parts[0] === part) s += 5; let hit = 0; for (const x of WORDS(l.text)) if (W.has(x)) hit++; return { l, s: s + Math.min(18, hit * 6) }; }).sort((a, b) => b.s - a.s);
  const sure = [], trial = []; for (const x of L) { const l = x.l, n = (cat[l.cat] ||= { a: 0, b: 0 }); if (l.rule || l.status !== "untested") { if (sure.length < max - 3 && (l.rule || n.a < 4)) { n.a++; sure.push(l); } } else if (trial.length < 4 && n.b < 2) { n.b++; trial.push(l); } }
  const O = [...sure, ...trial].slice(0, max); Object.defineProperty(O, "toString", { value: () => lines(O) }); return O;
}
const TAG = { viewers: "worked with viewers", checked: "checked by us", untested: "try only if it fits" };
export const lines = (L) => (L.length ? `WHAT WE LEARNED FOR THIS STEP (from ${P}, best fitting first)\n${L.map((l) => `- ${l.text} [${l.rule ? "fixed rule" : TAG[l.status]}${l.style ? `, only for ${nameOf(l.style)}` : ""}]`).join("\n")}\nUse what fits this video. Do not force a technique in because it is on this list.` : "");

// ---- after a film
export const TECH = {
  hold: ["Camera stands still", ["cinematic-camera"]], push: ["Push in", ["cinematic-camera"]], pull: ["Pull back", ["cinematic-camera"]], track: ["Follow sideways", ["cinematic-camera"]], orbit: ["Turn around the person", ["cinematic-camera"]], crane: ["Rise or sink", ["cinematic-camera"]], whip: ["Fast swing", ["cinematic-camera"]], dollyzoom: ["Dolly zoom", ["cinematic-camera"]], turn: ["Turn the camera in place", ["cinematic-camera"]], rack: ["Move the focus", ["cinematic-camera"]], reveal: ["Reveal", ["cinematic-camera"]],
  hit: ["Hits with a jolt", ["cinematic-vfx", "advanced-character-animation"]], over: ["Voice runs over the cut", ["shorts-editing", "remotion-editing"]], ahead: ["Sound before its picture", ["professional-sound-design", "shorts-editing"]], sounds: ["Recorded sounds", ["professional-sound-design"]], beds: ["Quiet background sound", ["professional-sound-design"]], nomusic: ["No music", ["professional-sound-design"]], hooks: ["Openings compared", ["hook-lab", "viral-story-formula"]], looks: ["Different light moods", ["cinematic-lighting", "environment-design"]], places: ["Places", ["environment-design", "scene-continuity"]],
};
const rot = (q, v) => { const [x, y, z, w] = q, [a, b, c] = v, t = [2 * (y * c - z * b), 2 * (z * a - x * c), 2 * (x * b - y * a)]; return [a + w * t[0] + y * t[2] - z * t[1], b + w * t[1] + z * t[0] - x * t[2], c + w * t[2] + x * t[1] - y * t[0]]; }, dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], deg = (a, b) => (Math.acos(Math.max(-1, Math.min(1, dot(a, b)))) * 180) / Math.PI;
/** names the camera move of one scene from the path the renderer used: [x, y, z, turn x, y, z, w, angle of view] per picture */
export function move(path, fps) {
  const n = path.length; if (n < 6) return "hold"; const k = Math.max(1, Math.round(fps / 10)), mean = (A) => A[0].map((_, i) => A.reduce((s, r) => s + r[i], 0) / A.length), a = mean(path.slice(0, k)), b = mean(path.slice(-k)), f0 = rot(a.slice(3, 7), [0, 0, -1]), f1 = rot(b.slice(3, 7), [0, 0, -1]), r0 = rot(a.slice(3, 7), [1, 0, 0]), d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], go = dot(d, f0), side = Math.abs(dot(d, r0)), up = Math.abs(d[2]), len = Math.hypot(...d), turn = deg(f0, f1), zoom = Math.tan((b[7] * Math.PI) / 360) / Math.tan((a[7] * Math.PI) / 360);
  let fast = 0; const w = Math.max(2, Math.round(fps / 6)); for (let i = 0; i + w < n; i += 2) fast = Math.max(fast, deg(rot(path[i].slice(3, 7), [0, 0, -1]), rot(path[i + w].slice(3, 7), [0, 0, -1])));
  if (fast > 25) return "whip"; if (len < 0.12 && turn < 2 && Math.abs(zoom - 1) < 0.05) return "hold"; if (Math.abs(go) > 0.4 && ((go > 0 && zoom > 1.12) || (go < 0 && zoom < 0.88))) return "dollyzoom";
  if (side > Math.abs(go) && side >= up && side > 0.12) return turn > 6 ? "orbit" : "track"; if (up > Math.abs(go) && up > 0.15) return "crane"; if (go > 0.12 || zoom < 0.95) return "push"; if (go < -0.12 || zoom > 1.05) return "pull"; return turn >= 2 ? "turn" : "hold";
}
/** what a finished film really did. Only from its own files: the scene list, the camera path, the sound list, the openings. Never from the wish. null = this film left no such files */
export function used(film) {
  if (!/^[\w-]+$/.test(film)) throw new Bad("no such film", 404); const d = `${ROOT}/src/films/${film}`, F = readJson(`${d}/film.json`), cam = readJson(`${d}/camera.json`), S = readJson(`${d}/sound.json`), H = readJson(`${d}/hooks.json`), pl = readJson(`${CACHE}/${film}/plan.json`), own0 = readJson(`${d}/plan.json`); if (!F?.shots?.length) return null;
  const own = Object.fromEntries((pl?.shots || []).map((s) => [s.k, s])); for (const s of own0?.shots || []) own[s.k] = { ...own[s.k], move: s.move, why: s.why }; const per = cam?.length ? cam.length / F.total : 0, T = {}, put = (t, k, why) => { const x = (T[t] ||= { n: 0, scenes: [] }); x.n++; if (k && x.scenes.length < 6) x.scenes.push(why ? { k, why } : { k }); };
  for (const s of F.shots) { const o = { ...own[s.k], ...s }, M = o.moves || o.move, W = plain(o.why); if (M) for (const m of [].concat(M)) put(typeof m === "string" ? m : m.name || m.move, s.k, W || plain(m.why)); else if (per) put(move(cam.slice(Math.round(s.f * per), Math.round((s.f + s.d) * per)), 30 * per), s.k, W); for (const _ of s.hit || []) put("hit", s.k); }
  const cuts = F.shots.slice(1).map((s) => s.f), fx = S?.sfx || []; for (const c of cuts) if ((F.lines || []).some((l) => l.f + 3 < c && l.f + l.n - 3 > c)) put("over"); for (const x of fx) if ((x.t || 0) < 0) put("ahead", x.s);
  if (fx.length) T.sounds = { n: fx.length, scenes: [] }; if (S?.amb?.length) T.beds = { n: S.amb.length, scenes: [] }; if (S && S.music == null && !SO.songOf(film)) T.nomusic = { n: 1, scenes: [] }; if (H?.hooks?.length) T.hooks = { n: H.hooks.length, scenes: [] }; T.looks = { n: new Set(F.shots.map((s) => s.look)).size, scenes: [] }; T.places = { n: new Set(F.shots.map((s) => s.set)).size, scenes: [] };
  const LEN = F.shots.map((s) => s.d / 30).sort((a, b) => a - b), R = readJson(`${d}/render.json`), sc = readJson(`${d}/script.json`); return { film, title: plain(R?.title || sc?.title) || null, seconds: +(F.total / 30).toFixed(1), scenes: F.shots.length, middle: +LEN[LEN.length >> 1].toFixed(1), tech: T, from: ["film.json", per && "camera.json", S && "sound.json", H && "hooks.json"].filter(Boolean) };
}
/** writes down what a finished film did and which problems are still open. The Create page calls it once at the end */
export async function after(film, source = "website") {
  const U = used(film); if (!U) return null; let open = []; try { const N = await import("./checks.mjs"), m = {}; for (const x of N.problems(film)) { const k = `${x.by === "Gemini" ? x.kind || "seen" : x.no}`; (m[k] ||= { say: plain(x.say).slice(0, 200), n: 0, scenes: [] }).n++; if (m[k].scenes.length < 4) m[k].scenes.push(x.k); } open = Object.values(m).sort((a, b) => b.n - a.n).slice(0, 8); } catch { open = null; }
  return change((J) => { const old = J.films[film], known = J.lessons.filter((l) => l.films.includes(film)).map((l) => l.id); J.films[film] = { ...U, open, lessons: known, at: today(), first: old?.first || today() }; return J.films[film]; }, source);
}

// ---- pages
/** the plain sentence, the topic and the state of every skill. Counts come from the lessons and from finished films */
export function skillFacts() { const J = all(), O = {}, of = (s) => (O[s] ||= { n: { viewers: 0, checked: 0, untested: 0 }, films: {}, weak: 0 }); for (const l of J.lessons) for (const s of l.skill || []) { const o = of(s); o.n[l.status]++; if (l.weak) o.weak++; for (const f of l.films) (o.films[f] ||= []); } for (const [f, x] of Object.entries(J.films)) for (const [t, v] of Object.entries(x.tech || {})) for (const s of TECH[t]?.[1] || []) (of(s).films[f] ||= []).push([TECH[t][0], v.n]); return O; }
export const stateOf = (o) => (!o ? "none" : o.n.viewers ? "viewers" : o.n.checked ? "checked" : o.n.untested ? "untested" : "none");
/** the parts of a SKILL.md, for the page */
export function sections(t) { const O = {}; let k = null; for (const l of t.replace(/^---[\s\S]*?\n---\r?\n/, "").split(/\r?\n/)) { const m = l.match(/^##\s+(.+?)\s*$/); if (m) { k = m[1]; O[k] = []; } else if (k) O[k].push(l); } for (const x of Object.keys(O)) O[x] = O[x].join("\n").trim(); return O; }
export const sourcesOf = (t) => { const s = Object.entries(sections(t)).find(([k]) => /^(sources|verified references)/i.test(k))?.[1] || ""; return s.split("\n").filter((l) => /^\s*[-*] /.test(l)).map((l) => plain(l.replace(/^\s*[-*] /, ""))); };

/** an older skill names its better successor in its first line: > **Replaced by `name`** */
export const replacedBy = (t) => t.replace(/^---[\s\S]*?\n---\r?\n/, "").match(/^\s*> \*\*Replaced by ([^*]+)\*\*/)?.[1].match(/[a-z][\w-]+/g)?.filter((x) => x !== "and" && x !== "or") || null;
