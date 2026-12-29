/** The plan of a block film: story.json + voice.json -> when every shot starts, where the camera is, who speaks. No drawing and no browser here: the engine and studio/blocky3/build.mjs both use this file, so camera.json is always the camera of the picture.
 *  Same words as the Blender block engine (studio/blender/blocky/engine.py): metres, x right, y away from the viewer, z up; facing 0 = right, -90 = to the viewer; ticks of 1/30 s that may be fractional. story.json is explained in studio/blocky3/README.txt. */
import { Matrix4, Quaternion, Vector3 } from "three";
import acting from "./acting.json";
import { bodyAt, headOf, POSES, rootAt } from "./act";
import { formOf } from "./form";
import { SPOTS } from "./ground";
import { add, clamp, dist, glide, mix, mix3, seedOf, springWeights, V3 } from "./math";
import { FXS, GESTURES, HAIRS, HATS, LOOKS, MOODS, SETS, WEARS } from "./names";

export type Look = { skin: string; hair: string; hairc: string; eyes: string; top: string; trim: string; pants: string; shoe: string; sole: string; wear: string[]; hat: string | null; build: string; [k: string]: unknown };
export type Actor = Partial<Look> & { size?: number; role?: string };
/** second, pose, x, y, facing in degrees, seconds it takes */
export type ActKey = [number, string, number, number, number, number?];
export type Aim = string | V3 | null;
export type Cam = { move: string; why?: string; pos?: V3; at?: V3; see?: { at: V3 | [number, number] | string; size?: string; side?: number; low?: number; room?: number }; lens?: number; by?: number; to?: { pos?: V3; at?: V3; lens?: number }; t?: [number, number]; ease?: [number, number]; roll?: [number, number]; hand?: number; who?: string; from?: number; till?: number; r?: number; h?: number; z?: [number, number]; off?: V3; lag?: number; lead?: number; slide?: V3; when?: number; dur?: number; d0?: number; d1?: number; keys?: [number, V3, V3, number, number?][] };
export type Fx = { k: string; t?: number; at?: V3; n?: number; size?: number; box?: V3; wind?: [number, number]; colors?: string[]; [k: string]: unknown };
export type CrowdSpec = { n: number; area?: [number, number, number, number]; place?: string; face?: number; at?: [number, number]; do?: string; mood?: string; size?: number; colors?: string[]; walk?: number; both?: boolean; seed?: number };
export type ShotSpec = { at: number | [string, string | null, number?]; key: string; set: string; setp?: Record<string, unknown>; look: string; cam: Cam; act?: Record<string, ActKey[]>; face?: Record<string, string | [number, string, number?][]>; eyes?: Record<string, [number, Aim][]>; gest?: Record<string, [number, string][]>; jump?: Record<string, [number, number, number][]>; shiver?: Record<string, number>; hit?: number[]; hitk?: number; blur?: number; fx?: Fx[]; crowd?: CrowdSpec[]; shadow?: number; idea?: string };
export type Story = { wide?: boolean; head?: number; tail?: number; gap?: Record<string, number>; length?: number; keys?: Record<string, string[]>; cast: Record<string, Actor>; lines?: { id: string; who?: string; mood?: string; text: string }[]; shots: ShotSpec[] };
export type VoiceLine = { dur: number; words: [string, number][]; env?: number[]; text?: string; mouth?: [number, string, number][] };
export type Line = { id: string; who: string; mood: string; f: number; n: number; t: string; words: [string, number][]; mouth: [number, string, number][] };
export type Shot = ShotSpec & { f0: number; f1: number; dur: number; seed: number; act: Record<string, ActKey[]> };
export type Plan = { total: number; wide: boolean; story: Story; lines: Line[]; shots: Shot[]; estimated: boolean };
export type View = { p: V3; t: V3; lens: number; roll: number };

/** speaking time of a line without a voice file: the same estimate as engine.py */
export const guessVoice = (text: string): VoiceLine => { let t = 0; const words: [string, number][] = []; for (const w of text.split(/\s+/)) { words.push([w, Math.round(t * 100) / 100]); t += 0.16 + 0.035 * w.length + (/[.!?]$/.test(w) ? 0.35 : 0); } return { dur: t, words, text }; };
/** mouth shapes from spelling, for voices without sound timing: [second, shape, strength] */
export const guessMouth = (v: VoiceLine): [number, string, number][] => {
  const o: [number, string, number][] = [];
  v.words.forEach(([w, s], i) => {
    const end = Math.min(v.words[i + 1]?.[1] ?? v.dur, s + 0.16 + 0.05 * w.length), q = (w.toLowerCase().replace(/[^a-z]/g, "").replace(/(?<=[^aeiou])e$/, "").match(/[aeiouy]+|th|sh|ch|[mbpfvlwqr]|[^aeiouymbpfvlwqr]+/g) ?? []).map((x) => (/^[ai]/.test(x) ? "AI" : /^[ey]/.test(x) ? "E" : /^o/.test(x) ? "O" : /^u/.test(x) ? "U" : /^[mbp]/.test(x) ? "MBP" : /^[fv]/.test(x) ? "FV" : x === "l" ? "L" : /^[wq]/.test(x) ? "WQ" : "etc")), W = q.map((x) => (/AI|E$|O|U/.test(x) ? 1.7 : 1)), sum = W.reduce((a, b) => a + b, 0) || 1;
    let t = s; q.forEach((x, j) => { o.push([t, x, 1]); t += ((end - s) * W[j]) / sum; });
    if ((v.words[i + 1]?.[1] ?? 9e9) - end > 0.06 || i === v.words.length - 1) o.push([end, "rest", 0]);
  });
  return o;
};
const bare = (w: string) => w.replace(/^["']|[.,!?'"]+$/g, "");
/** height of the picture in metres (for size 1), and where the middle of the head sits in it, measured from the middle of the picture */
const SIZE: Record<string, number> = { eyes: 0.42, face: 0.86, close: 1.3, medium: 2, full: 2.9, wide: 4.6, far: 8.5 }, UP: Record<string, number> = { eyes: 0, face: 0.02, close: 0.13, medium: 0.2 }, AIM: Record<string, number> = { full: 1.02, wide: 1.2, far: 1.7 };
export const MOVES = ["hold", "push", "pull", "orbit", "crane", "reveal", "track", "whip", "travel", "dollyzoom"];

export const makePlan = (story: Story, voice?: Record<string, VoiceLine> | null): Plan => {
  const lines: Line[] = [], L = story.lines ?? []; let t = story.head ?? 0.2, estimated = false;
  for (const g of L) {
    const v = voice?.[g.id] ?? ((estimated = true), guessVoice(g.text));
    if (lines.length) t += story.gap?.[g.id] ?? 0.25;
    lines.push({ id: g.id, who: g.who ?? "narrator", mood: g.mood ?? "calm", f: Math.round(t * 30), n: Math.ceil(v.dur * 30), t: v.text ?? g.text, words: v.words, mouth: v.mouth?.length ? v.mouth : guessMouth(v) }); t += v.dur;
  }
  const total = L.length ? Math.round((t + (story.tail ?? 0.3)) * 30) : Math.round((story.length ?? 5) * 30);
  /** a shot starts at a second or on a spoken word [line, word, seconds later]; word ">" = the end of the line, null = its start. Rounded like the captions, so cut and word share a frame */
  const when = (s: ShotSpec) => {
    if (typeof s.at === "number") return Math.round(s.at * 30);
    const [i, w, o] = s.at, l = lines.find((q) => q.id === i); if (!l) throw new Error(`shot "${s.key}": at: there is no line "${i}"`);
    if (w === ">") return l.f + l.n + Math.round((o ?? 0) * 30);
    const x = w ? l.words.find(([q]) => bare(q).toLowerCase() === w.toLowerCase()) ?? l.words.find(([q]) => q.toLowerCase().startsWith(w.toLowerCase())) : null; if (w && !x) throw new Error(`shot "${s.key}": at: line "${i}" has no word "${w}"`);
    return l.f + Math.round((x ? x[1] : 0) * 30) + Math.round((o ?? 0) * 30);
  };
  const F = story.shots.map(when), shots = story.shots.map((s, i): Shot => { const f1 = F[i + 1] ?? total; if (f1 - F[i] < 6) throw new Error(`shot "${s.key}" is only ${f1 - F[i]} ticks long (6 at least). It starts at tick ${F[i]}, the next thing at ${f1}`); return { ...s, act: s.act ?? {}, f0: F[i], f1, dur: (f1 - F[i]) / 30, seed: seedOf(s.key) % 9973 }; });
  if (F[0] !== 0) throw new Error(`the first shot must start at 0, not at tick ${F[0]}`);
  return { total, wide: !!story.wide, story, lines, shots, estimated };
};
export const shotAt = (P: Plan, f: number) => { let i = P.shots.length - 1; while (i > 0 && P.shots[i].f0 > f + 1e-6) i--; return P.shots[i]; };
export const sizeOf = (P: Plan, n: string) => P.story.cast[n]?.size ?? 1;

/** everything wrong with a story, in plain words, with the place where it is */
export const check = (story: Story): string[] => {
  const E: string[] = [], one = (where: string, what: string, v: unknown, list: readonly string[]) => { if (typeof v !== "string" || !list.includes(v)) E.push(`${where}: unknown ${what} "${String(v)}". Known: ${list.join(", ")}`); }, num = (v: unknown) => typeof v === "number" && Number.isFinite(v), pt = (where: string, v: unknown, n = 3) => { if (v !== undefined && !(Array.isArray(v) && v.length === n && v.every(num))) E.push(`${where}: needs ${n} numbers`); };
  if (!story.cast || !Object.keys(story.cast).length) E.push("cast: nobody is in it");
  for (const [n, c] of Object.entries(story.cast ?? {})) {
    if (c.hair) one(`cast.${n}`, "hair", c.hair, HAIRS); if (c.hat) one(`cast.${n}`, "hat", c.hat, HATS); if (c.build) one(`cast.${n}`, "build", c.build, ["kid", "teen", "adult", "small", "big", "slim", "old"]); (c.wear ?? []).forEach((w) => one(`cast.${n}`, "wear", w, WEARS));
    for (const k of ["skin", "hairc", "eyes", "top", "trim", "pants", "shoe", "sole"]) if (c[k] !== undefined && !/^#[0-9a-f]{6}$/i.test(String(c[k]))) E.push(`cast.${n}.${k}: "${String(c[k])}" is not a colour like #aabbcc`);
  }
  if (!story.shots?.length) E.push("shots: there are none");
  const seen = new Set<string>(), who = Object.keys(story.cast ?? {});
  for (const s of story.shots ?? []) {
    const W = `shot "${s.key}"`; if (!s.key || seen.has(s.key)) E.push(`${W}: every shot needs its own key`); seen.add(s.key); one(W, "set", s.set, SETS); one(W, "look", s.look, LOOKS);
    const c = s.cam; if (!c) { E.push(`${W}: no cam`); continue; }
    one(`${W}.cam`, "move", c.move, MOVES); if ((c.why ?? "").trim().split(/\s+/).length < 3) E.push(`${W}.cam: "why" must say in a few words what the viewer should feel or learn`);
    if (["orbit", "track", "dollyzoom"].includes(c.move)) { if (!c.who || !who.includes(c.who) || !s.act?.[c.who]) E.push(`${W}.cam: "who" must be somebody of this shot`); } else if (c.move === "travel") { if (!c.keys?.length) E.push(`${W}.cam: travel needs keys`); } else if (!c.see && !(c.pos && c.at)) E.push(`${W}.cam: needs "see", or "pos" and "at"`);
    if (c.see?.size) one(`${W}.cam.see`, "size", c.see.size, Object.keys(SIZE)); if (typeof c.see?.at === "string" && !s.act?.[c.see.at]) E.push(`${W}.cam.see: "${c.see.at}" is not in this shot`); pt(`${W}.cam.pos`, c.pos); pt(`${W}.cam.at`, c.at); if ((c.move === "whip" || c.move === "crane") && !c.to?.at) E.push(`${W}.cam: ${c.move} needs to: {at}`);
    for (const [n, keys] of Object.entries(s.act ?? {})) { if (!who.includes(n)) E.push(`${W}.act: "${n}" is not in the cast`); keys.forEach((k, i) => { if (!(num(k[0]) && num(k[2]) && num(k[3]) && num(k[4]))) E.push(`${W}.act.${n}[${i}]: needs [second, pose, x, y, facing]`); one(`${W}.act.${n}[${i}]`, "pose", k[1], POSES); if (i && k[0] < keys[i - 1][0]) E.push(`${W}.act.${n}[${i}]: its time is before the key above`); }); }
    for (const [n, v] of Object.entries(s.face ?? {})) (typeof v === "string" ? [v] : v.map((q) => q[1])).forEach((q) => one(`${W}.face.${n}`, "feeling", q, Object.keys(acting.feel)));
    for (const [n, v] of Object.entries(s.eyes ?? {})) v.forEach((q) => { if (typeof q[1] === "string" && q[1] !== "camera" && !s.act?.[q[1]]) E.push(`${W}.eyes.${n}: "${q[1]}" is not in this shot`); });
    for (const [n, v] of Object.entries(s.gest ?? {})) v.forEach((q) => one(`${W}.gest.${n}`, "gesture", q[1], GESTURES));
    (s.fx ?? []).forEach((q) => one(`${W}.fx`, "effect", q.k, FXS)); (s.crowd ?? []).forEach((q) => { if (q.mood) one(`${W}.crowd`, "mood", q.mood, MOODS); if (!q.area && !q.place) E.push(`${W}.crowd: needs area [x0, y0, x1, y1] or place`); if (q.do) one(`${W}.crowd`, "do", q.do, ["watch", "stand", "cheer", "walk", "run", ...POSES]); const free: string[] = SPOTS[s.set as keyof typeof SPOTS] ?? []; if (q.place && !free.includes(q.place)) E.push(`${W}.crowd: the set "${s.set}" has no place "${q.place}". It has: ${free.join(", ")}`); if (q.walk && !q.area) E.push(`${W}.crowd: walking needs area`); if (!(q.n > 0 && q.n <= 600)) E.push(`${W}.crowd: n must be 1 to 600`); });
  }
  return E;
};

// ------------------------------------------------------------------ the camera
const LAG: Record<string, number[]> = {};
/** where the camera stands, before shake: position, look point, lens (36 mm high picture), roll */
const move = (P: Plan, s: Shot, tr: number): View => {
  const c = s.cam, D = Math.max(0.05, s.dur - 1 / 60), [t0, t1] = c.t ?? [0, 1], u = (tr / D - t0) / Math.max(t1 - t0, 1e-3), roll = c.roll ?? [0, 0];
  const root = (n: string, t: number, h: number): V3 => { const b = rootAt(P, s, n, t); return [b.x, b.y, b.z + h * b.k]; };
  let pos = c.pos ?? ([0, -4, 1.4] as V3), at = c.at ?? ([0, 0, 1.2] as V3); const lens = c.lens ?? 45;
  if (c.see) { // stand so that a person fills the picture like this: face, close, medium, full, wide
    const q = c.see, b = typeof q.at === "string" ? rootAt(P, s, q.at, 0) : { x: q.at[0], y: q.at[1], z: q.at[2] ?? 0, k: 1 }, z = q.size ?? "medium", hs = typeof q.at === "string" ? formOf(P.story.cast[q.at]?.build ?? "kid").hs : 1, near = z in UP, big = SIZE[z] * b.k * (P.wide ? 0.92 : 1) * (near ? mix(1, hs, 0.8) : 1), d = (big * lens) / 36 + (near ? 0.245 * hs * b.k : 0), a = ((q.side ?? 0) * Math.PI) / 180, m = q.room ?? 0;
    at = [b.x + m * Math.cos(a), b.y + m * Math.sin(a), (near ? (1.505 + 0.27 * hs) * b.k - UP[z] * big : AIM[z] * b.k) + b.z]; pos = add(at, [Math.sin(a) * d, -Math.cos(a) * d, q.low ?? 0]);
  }
  switch (c.move) {
    case "push": case "pull": { const e = glide(u, ...(c.ease ?? [0.4, 0.5])), by = (c.by ?? 0.25) * (c.move === "pull" ? -1 : 1), p1 = c.to?.pos ?? mix3(pos, c.to?.at ?? at, by), a1 = c.to?.at ?? at; return { p: mix3(pos, p1, e), t: mix3(at, a1, e), lens: mix(lens, c.to?.lens ?? lens, e), roll: mix(roll[0], roll[1], e) }; }
    case "orbit": { const e = glide(u, ...(c.ease ?? [0.4, 0.45])), a = (mix(c.from ?? -20, c.till ?? 20, e) * Math.PI) / 180, p = root(c.who as string, tr, c.h ?? 1.2), r = c.r ?? 3, z = c.z ?? [0, 0]; return { p: add(p, [Math.sin(a) * r, -Math.cos(a) * r, mix(z[0], z[1], e)]), t: p, lens, roll: 0 }; }
    case "crane": return { p: mix3(pos, c.to?.pos ?? pos, glide(u, 0.4, 0.5)), t: mix3(at, c.to?.at ?? at, glide((u - 0.12) / 0.88, 0.4, 0.5)), lens, roll: 0 };
    case "reveal": { const e = 1 - glide((tr / D) / (c.t?.[1] ?? 0.7), 0.2, 0.7), d = c.slide ?? [-1.2, 0, 0]; return { p: add(pos, d, e), t: add(at, d, e * 0.72), lens, roll: 0 }; }
    case "track": { // behind the person by a soft spring, looking a little ahead of the walk
      const w = 2 / Math.max(c.lag ?? 0.22, 0.02), K = (LAG[w] ??= springWeights(w, 0.9, 40)), at_ = (t: number) => root(c.who as string, t, c.h ?? 1.15), spot = (t: number) => K.reduce<V3>((q, k, j) => add(q, at_(t - (j + 0.5) / 60), k), [0, 0, 0]), x = spot(tr), y = spot(tr - 0.05), v = add(x, y, -1).map((q) => q / 0.05) as V3, sp = Math.hypot(...v), d = v.map((q) => (sp > 1e-4 ? (q / sp) * (c.lead ?? 0.35) * clamp(sp / 1.2) : 0)) as V3;
      return { p: add(add(x, c.off ?? [0, -4, 0.2]), d, 0.6), t: add(x, d), lens, roll: 0 };
    }
    case "whip": { const w = c.when ?? 0.5, T = c.dur ?? 0.2, v = tr - w - T, e = glide((tr - w) / T, 0.35, 0.35) + (v > 0 ? 0.05 * Math.exp(-v * 11) * Math.sin(v * 21) : 0), b = c.to?.at ?? at, A = new Vector3(...add(at, pos, -1)), B = new Vector3(...add(b, pos, -1)), r = mix(A.length(), B.length(), clamp(e)), ax = new Vector3().crossVectors(A, B).normalize(), g = A.angleTo(B) * e; A.normalize().applyAxisAngle(ax, g).multiplyScalar(r); return { p: pos, t: add(pos, [A.x, A.y, A.z]), lens, roll: 0 }; }
    case "dollyzoom": { const e = glide(u, 0.4, 0.45), d0 = c.d0 ?? 4.5, d = mix(d0, c.d1 ?? 2, e), a = ((c.from ?? 0) * Math.PI) / 180, p = root(c.who as string, 0, c.h ?? 1.3); return { p: add(p, [Math.sin(a) * d, -Math.cos(a) * d, 0]), t: p, lens: (lens * d) / d0, roll: 0 }; }
    case "travel": { const K = c.keys as NonNullable<Cam["keys"]>; let i = 0; const v = clamp(tr / D, K[0][0], K[K.length - 1][0]); while (i < K.length - 2 && v > K[i + 1][0]) i++; const a = K[i], b = K[i + 1] ?? a, e = a === b ? 0 : glide((v - a[0]) / Math.max(b[0] - a[0], 1e-6), i ? 0.12 : 0.35, i === K.length - 2 ? 0.4 : 0.12); return { p: mix3(a[1], b[1], e), t: mix3(a[2], b[2], e), lens: mix(a[3], b[3], e), roll: mix(a[4] ?? 0, b[4] ?? 0, e) }; }
  }
  return { p: pos, t: at, lens, roll: roll[0] };
};
/** the camera of the picture at tick f (may be fractional): the move, a breath of the hand, and the jolt of a hit. All three are smooth curves, so 60 and 30 frames a second show the same movement */
export const cameraAt = (P: Plan, s: Shot, f: number): View => {
  const tr = (f - s.f0) / 30, v = move(P, s, tr), h = s.cam.hand ?? (s.cam.move === "hold" ? 0 : 0.2), t = tr + s.seed / 10, w = (a: number, b: number, c: number) => (Math.sin(t * a + b) + 0.45 * Math.sin(t * a * 1.93 + c)) * 0.011 * h, W: V3 = [w(1.3, 0, 1), w(0.9, 4, 2), w(1.6, 2, 5)];
  const b = (s.hit ?? []).reduce((q, x) => q + (tr >= x ? 0.085 * Math.exp(-(tr - x) * 8) : 0), 0) * (s.hitk ?? 1), J: V3 = [Math.sin(tr * 71) * b, 0, Math.sin(tr * 87 + 1) * b];
  return { p: add(add(v.p, W), J), t: add(add(v.t, W, 0.4), J, 0.5), lens: v.lens, roll: v.roll + J[0] * 0.12 };
};
/** row of camera.json: position and rotation in Three.js axes (y up) and the vertical angle, like all our films */
export const camRow = (v: View): number[] => {
  const p = new Vector3(v.p[0], v.p[2], -v.p[1]), t = new Vector3(v.t[0], v.t[2], -v.t[1]), q = new Quaternion().setFromRotationMatrix(new Matrix4().lookAt(p, t, new Vector3(0, 1, 0))).multiply(new Quaternion().setFromAxisAngle(new Vector3(0, 0, 1), v.roll));
  return [...p.toArray(), q.x, q.y, q.z, q.w, (2 * Math.atan(18 / v.lens) * 180) / Math.PI];
};
/** where a world point is in the picture: 0..1 from the left, 0..1 from the top, distance (negative = behind the camera) */
export const onScreen = (P: Plan, v: View, p: V3): V3 => { const r = camRow(v), q = new Vector3(p[0], p[2], -p[1]).sub(new Vector3(r[0], r[1], r[2])).applyQuaternion(new Quaternion(r[3], r[4], r[5], r[6]).invert()), k = v.lens / 36 / Math.max(1e-3, Math.abs(q.z)); return [0.5 + (q.x * k * (P.wide ? 9 / 16 : 16 / 9)), 0.5 - q.y * k, -q.z]; };

// ------------------------------------------------------------------ film.json and the checks of build.mjs
const r4 = (x: number) => Math.round(x * 1e4) / 1e4;
export const toFilm = (P: Plan) => ({
  total: P.total, shots: P.shots.map((s) => ({ k: s.key, f: s.f0, d: s.f1 - s.f0, set: s.set, look: s.look, hit: (s.hit ?? []).map((h) => s.f0 + Math.round(h * 30)) })),
  lines: P.lines.map((l) => ({ id: l.id, f: l.f, n: l.n, t: l.t, words: l.words })),
  steps: [...new Set(P.shots.flatMap((s) => Object.keys(s.act).flatMap((n) => bodyAt(P, s, n, 0).steps.map((t) => s.f0 + Math.round(t * 30)).filter((f) => f >= s.f0 && f < s.f1))))].sort((a, b) => a - b),
  fx: P.shots.flatMap((s) => (s.fx ?? []).filter((q) => q.t !== undefined).map((q) => ({ s: s.key, t: q.t, k: q.k, ...(q.at ? { p: q.at } : {}), f: s.f0 + Math.round((q.t ?? 0) * 30) }))),
});
export const toCamera = (P: Plan) => Array.from({ length: P.total * 2 }, (_, h) => camRow(cameraAt(P, shotAt(P, h / 2), h / 2)).map(r4));
/** measures what can go wrong without drawing anything: sliding feet, jumps in a movement, a camera under the floor, inside a person or without anybody in the picture */
export const audit = (P: Plan) => {
  const W: string[] = []; let slide = 0, planted = 0;
  for (const s of P.shots) {
    const N = (s.f1 - s.f0) * 2, last: Record<string, ReturnType<typeof bodyAt>> = {}; let seen = 0; const people = Object.keys(s.act), once = new Set<string>(), say = (k: string, t: string) => { if (!once.has(k)) { once.add(k); W.push(`${s.key}: ${t}`); } };
    for (let h = 0; h < N; h++) {
      const f = s.f0 + h / 2, tr = h / 60, v = cameraAt(P, s, f); if (v.p[2] < 0.06) say("low", `the camera is under the floor at ${tr.toFixed(2)} s`);
      let any = false;
      for (const n of people) {
        const b = bodyAt(P, s, n, tr), hd = headOf(b), q = onScreen(P, v, hd); any ||= q[2] > 0 && q[0] > 0.03 && q[0] < 0.97 && q[1] > 0.02 && q[1] < 0.98;
        if (dist(v.p, hd) < 0.42 * b.k) say("in" + n, `the camera is inside ${n} at ${tr.toFixed(2)} s`);
        const a = last[n];
        if (a) for (const i of [0, 1]) {
          if (a.down[i] && b.down[i]) { planted++; const d = dist(a.footW[i].slice(0, 2), b.footW[i].slice(0, 2)); slide = Math.max(slide, d); if (d > 0.011) say("slide" + n, `a foot of ${n} slides ${d.toFixed(3)} m in one frame at ${tr.toFixed(2)} s`); }
          const d = dist(a.p.hands[i], b.p.hands[i]); if (d > 0.2) say("hand" + n, `a hand of ${n} jumps ${d.toFixed(2)} m in one frame at ${tr.toFixed(2)} s`);
        }
        if (a && Math.hypot(a.x - b.x, a.y - b.y) > 0.16) say("body" + n, `${n} jumps ${Math.hypot(a.x - b.x, a.y - b.y).toFixed(2)} m in one frame at ${tr.toFixed(2)} s`);
        last[n] = b;
      }
      seen += any ? 1 : 0;
    }
    if (people.length && seen < N * 0.5) W.push(`${s.key}: no head is in the picture for ${Math.round(100 - (seen / N) * 100)}% of the shot`);
  }
  return { warnings: W, slide, planted };
};
