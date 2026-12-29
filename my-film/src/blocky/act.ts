/** Acting of the block people: where somebody is, their footsteps, pose, face, eyes and mouth at any moment of a shot.
 *  The rules are those of studio/blender/motion.py and blocky/acts.py (planted feet, weight, breath, beats on stressed words, anticipation), and the numbers come from there too (acting.json).
 *  One thing is different: motion.py steps springs forward picture by picture, here the same follow-through is a weighted look back (springWeights), so every moment can be worked out alone. */
import acting from "./acting.json";
import { groundOf } from "./ground";
import { clamp, dist, mix, norm, PI, rng, seedOf, springWeights, ss, V3 } from "./math";
import { ActKey, cameraAt, Plan, Shot, sizeOf } from "./plan";

export type Pose = { hip: V3; hands: [V3, V3]; feet: [V3, V3]; lean: number; side: number; yaw: number; nod: number; tilt: number; tw: number; brow: number; wide: number; smile: number; lid: number; mw: number; round: number; blush: number; one: number; teeth: number; open: number; tear: number; sweat: number; lx: number; lz: number; toe: [number, number]; fy: [number, number]; el: [V3, V3]; curl: [V3, V3] };
export type Body = { x: number; y: number; z: number; k: number; fa: number; p: Pose; down: [boolean, boolean]; footW: [V3, V3]; steps: number[]; pose: string; t: number };
type Raw = Partial<{ hip: number[]; hands: number[][]; feet: number[][]; lean: number; side: number; yaw: number; nod: number; brow: number; open: number; wide: number; smile: number; lx: number; lz: number }>;
const PO = acting.poses as Record<string, Raw>, IDLE = PO.idle as Required<Raw>, FEEL = acting.feel as Record<string, Record<string, number>>, VIS = acting.vis as unknown as Record<string, number[]>, AIR = new Set(acting.air), BUSY = new Set(acting.busy);
export const POSES = [...Object.keys(PO), "run"];
const G = <K extends keyof Raw>(nm: string, k: K) => (PO[nm]?.[k] ?? IDLE[k]) as NonNullable<Raw[K]>;
/** hand shapes: how far fingers, first finger and thumb are bent */
const CURL: Record<string, V3> = { relax: [0.55, 0.42, 0.35], fist: [1.75, 1.75, 1], grip: [1.35, 1.35, 0.95], open: [0.05, 0, -0.55], point: [1.7, 0.02, 0.8], claw: [0.75, 0.6, 0.2], flat: [0, 0, 0.1] };
const HANDS = acting.hands as Record<string, string[]>, ELB = acting.elbows as unknown as Record<string, V3>;
const elbow = (h: number[]): V3 => { const t = Math.max(ss((h[2] - 0.92) / 0.4), ss((h[0] - 0.1) / 0.3)); return [mix(-0.95, -0.25, t), mix(0.2, 0.5, t), mix(-0.3, -0.8, t)]; };

// ------------------------------------------------------------------ path and footsteps (motion.Plan)
type Step = { a: number; b: number; to: number[]; lift: number; walk: boolean };
type Walk = { T: number[]; S: number[]; D: number; hd: number; run: boolean; d: number };
class Path {
  steps: [Step[], Step[]] = [[], []]; walks: Record<number, Walk> = {}; init: number[][];
  constructor(readonly keys: ActKey[], readonly k: number, readonly gr: (x: number, y: number) => number) {
    this.init = [this.stand(0, 0), this.stand(0, 1)]; let alt = 0;
    for (let i = 1; i < keys.length; i++) {
      const a = keys[i - 1], b = keys[i], tr = b[5] ?? 0.3, D = Math.hypot(b[2] - a[2], b[3] - a[3]); let t0 = b[0];
      if (D > 0.5 && !AIR.has(b[1]) && !AIR.has(a[1])) {
        const hd = Math.atan2(b[3] - a[3], b[2] - a[2]), run = b[1] === "run" || D / tr / k > 3, n = Math.max(1, Math.round(D / ((run ? 0.86 : 0.62) * k))), d = D / n, w = [0.8, ...Array(n - 1).fill(1), 0.8] as number[], sum = w.reduce((p, q) => p + q, 0), T = [t0];
        w.forEach((q) => T.push(T[T.length - 1] + (tr * q) / sum)); this.walks[i] = { T, S: [0, ...Array.from({ length: n }, (_, j) => (j + 0.5) * d), D], D, hd, run, d };
        if (!run) { for (let j = 0; j <= n; j++) { const f = (alt + j) % 2, q = Math.min(j + 1, n) * d, sy = 0.13 * k * (f ? -1 : 1), L = T[j + 1] - T[j]; this.steps[f].push({ a: T[j] + 0.08 * L, b: T[j + 1] - 0.02 * L, to: this.at(a[2] + Math.cos(hd) * q - Math.sin(hd) * sy, a[3] + Math.sin(hd) * q + Math.cos(hd) * sy, hd), lift: 0.11 * k, walk: true }); } alt = (alt + n + 1) % 2; }
        t0 += tr;
        if (run) [0, 1].forEach((f) => this.steps[f].push({ a: t0 - 0.02, b: t0 - 0.01, to: this.stand(i, f), lift: 0, walk: false }));
      }
      if (AIR.has(b[1])) continue;
      const tg = [this.stand(i, 0), this.stand(i, 1)], pv = [0, 1].map((f) => (this.steps[f].length ? this.steps[f][this.steps[f].length - 1].to : this.init[f])); let t1 = t0 + 0.02;
      [0, 1].sort((p, q) => dist(tg[q].slice(0, 3), pv[q].slice(0, 3)) - dist(tg[p].slice(0, 3), pv[p].slice(0, 3))).forEach((f) => { if (dist(tg[f].slice(0, 3), pv[f].slice(0, 3)) > 0.05 || Math.abs(norm(tg[f][3] - pv[f][3])) > 0.35) { this.steps[f].push({ a: t1, b: t1 + 0.2, to: tg[f], lift: 0.07 * k, walk: false }); t1 += 0.13; } });
    }
  }
  private at(x: number, y: number, a: number) { return [x, y, this.gr(x, y), a]; }
  private stand(i: number, f: number) { const [, nm, x, y, deg] = this.keys[i], a = (deg * PI) / 180, [fx, fy, fz] = G(nm, "feet")[f]; const X = x + (Math.cos(a) * fx - Math.sin(a) * fy) * this.k, Y = y + (Math.sin(a) * fx + Math.cos(a) * fy) * this.k; return [X, Y, fz * this.k + this.gr(X, Y), a]; }
  /** height of the body: the floor under it, smoothed over a step so that a kerb is no jump */
  floor(x: number, y: number) { let s = 0; for (let i = -4; i <= 4; i++) s += this.gr(x + i * 0.07, y) + this.gr(x, y + i * 0.07); return s / 18; }
  /** seconds of all footfalls: the end of every walking step, and in a run each time another step length is covered */
  falls() { const o = this.steps.flat().filter((q) => q.walk).map((q) => q.b); for (const [i, w] of Object.entries(this.walks)) if (w.run) for (let j = 1; j * w.d < w.D - 1e-3; j++) { let a = w.T[0] - 0.1, b = w.T[w.T.length - 1] + 0.1; for (let q = 0; q < 24; q++) { const m = (a + b) / 2; if (this.gone(+i, m) < j * w.d) a = m; else b = m; } o.push(b); } return o; }
  idx(t: number) { let i = 0; this.keys.forEach((k, j) => { if (k[0] <= t) i = j; }); return i; }
  gone(i: number, t: number) { const { T, S, D } = this.walks[i], at = (q: number) => { if (q <= T[0]) return 0; if (q >= T[T.length - 1]) return D; let j = 0; while (T[j + 1] <= q) j++; return mix(S[j], S[j + 1], (q - T[j]) / (T[j + 1] - T[j])); }; return [-0.066, -0.033, 0, 0.033, 0.066].reduce((s, o) => s + at(t + o), 0) / 5; }
  /** x, y, facing, how much of a walk it is (0..1) */
  root(t: number): [number, number, number, number] {
    const i = this.idx(t), q = this.keys[i], a = (q[4] * PI) / 180; if (!i) return [q[2], q[3], a, 0];
    const p = this.keys[i - 1], a0 = (p[4] * PI) / 180, w = this.walks[i], tr = q[5] ?? 0.3;
    if (w) { const d = this.gone(i, t) / w.D, e = w.T[w.T.length - 1]; let fa = a0 + norm(w.hd - a0) * ss((t - q[0]) / 0.25); fa += norm(a - fa) * ss((t - e + 0.1) / 0.34); return [mix(p[2], q[2], d), mix(p[3], q[3], d), fa, Math.min(ss((t - w.T[0]) / 0.18), 1 - ss((t - e + 0.16) / 0.2))]; }
    const u = clamp((t - q[0]) / Math.max(tr, 0.01)), e = AIR.has(q[1]) ? u : ss(u); return [mix(p[2], q[2], e), mix(p[3], q[3], e), a0 + norm(a - a0) * ss((t - q[0]) / Math.max(tr, 0.3)), 0];
  }
  foot(f: number, t: number): { w: number[]; tilt: number; down: boolean } {
    let p = this.init[f];
    for (const s of this.steps[f]) { if (t >= s.b) { p = s.to; continue; } if (t <= s.a) break; const u = (t - s.a) / (s.b - s.a), e = ss(u); return { w: [mix(p[0], s.to[0], e), mix(p[1], s.to[1], e), mix(p[2], s.to[2], e) + s.lift * Math.sin(PI * u) ** 0.8, p[3] + norm(s.to[3] - p[3]) * e], tilt: s.walk ? 0.55 * (1 - ss(u / 0.45)) - 0.38 * ss((u - 0.45) / 0.4) * (1 - ss((u - 0.9) / 0.1)) : 0.25 * Math.sin(PI * u) * (1 - u), down: false }; }
    return { w: p, tilt: 0, down: true };
  }
}
/** steps of somebody who keeps walking or running at one speed: a foot on the ground stays where it is. gone: metres walked, L: half a stride, i: which foot -> [how far in front of the hips, height, tilt of the toes, on the ground] */
export const gait = (gone: number, L: number, i: number, run = false): [number, number, number, boolean] => {
  const c = run ? 0.36 : 0.6, s = gone / (2 * L) + 0.5 * i, u = s - Math.floor(s);
  if (u < c) return [2 * L * (c / 2 - u), 0, run ? 0.5 * ss((u / c - 0.6) / 0.4) : 0.4 * ss((u / c - 0.72) / 0.28), true];
  const v = (u - c) / (1 - c); return [2 * L * (mix(-c / 2, c / 2, ss(v))), (run ? 0.34 : 0.11) * Math.sin(PI * v) ** 1.1, run ? mix(0.9, -0.3, ss(v)) : mix(0.45, -0.3, ss(v * 1.3)) * (1 - ss((v - 0.85) / 0.15)), false];
};
const PATHS = new WeakMap<Shot, Record<string, Path>>();
const pathOf = (P: Plan, s: Shot, n: string) => { let m = PATHS.get(s); if (!m) PATHS.set(s, (m = {})); return (m[n] ??= new Path(s.act[n], sizeOf(P, n), groundOf(s.set))); };
/** only the place of somebody, cheap */
export const rootAt = (P: Plan, s: Shot, n: string, t: number) => { const q = pathOf(P, s, n), [x, y, fa] = q.root(t); return { x, y, z: q.floor(x, y), fa, k: sizeOf(P, n) }; };

// ------------------------------------------------------------------ speech
const beatsOf = (l: { f: number; words: [string, number][] }) => { const o: number[] = []; l.words.forEach(([w, s], i) => { const f = l.f + s * 30; if ((w.replace(/[^a-z]/gi, "").length >= 4 || i === l.words.length - 1 || !i) && (!o.length || f - o[o.length - 1] >= 11)) o.push(f); }); return o; };
const pulse = (d: number, up = 5, down = 12) => (d < 0 ? ss((d + up) / up) : 1 - ss(d / down));
/** open, round, wide, teeth and how much the voice moves the mouth now */
const speech = (P: Plan, who: string, f: number): [number[], number] => {
  for (const l of P.lines) {
    const t = (f - l.f) / 30 + 0.03, n = l.n / 30; if (l.who !== who || t < -0.08 || t > n + 0.14) continue;
    const M = l.mouth; let i = M.length - 1; while (i >= 0 && M[i][0] > t) i--;
    const a = i >= 0 ? M[i] : ([t - 0.1, "rest", 0] as [number, string, number]), b = M[i + 1] ?? ([n + 0.1, "rest", 0] as [number, string, number]), c = Math.min(0.075, (b[0] - a[0]) * 0.6), u = c > 0 ? ss((t - (b[0] - c)) / c) : 1, get = (m: [number, string, number]) => (VIS[m[1]] ?? VIS.etc).map((q, j) => (j ? q : q * m[2])), A = get(a), B = get(b);
    return [A.map((x, j) => mix(x, B[j], u)), ss((t + 0.08) / 0.08) * (1 - ss((t - n - 0.04) / 0.1))];
  }
  return [[0, 0, 1, 1], 0];
};

// ------------------------------------------------------------------ blinking
const BLINKS = new WeakMap<Shot, Record<string, number[]>>();
const blinkTimes = (s: Shot, n: string) => {
  let m = BLINKS.get(s); if (!m) BLINKS.set(s, (m = {}));
  return (m[n] ??= (() => { const r = rng(seedOf(n) + s.seed), o = (s.eyes?.[n] ?? []).filter((q) => q[0] > 0.3).map((q) => q[0] - 0.02); let t = 0.45 + r() * 1.3; while (t < s.dur + 1) { if (o.every((q) => Math.abs(q - t) > 0.6)) o.push(t); t += r() < 0.14 ? 0.32 : 1.9 + r() * 2.5; } return o.sort((a, b) => a - b); })());
};
/** a blink: quickly down, a short hold, slower up. d = seconds since it began */
export const blinkCurve = (d: number) => (d <= 0 || d >= 0.26 ? 0 : d < 0.07 ? ss(d / 0.07) : 1 - ss((d - 0.1) / 0.16));

// ------------------------------------------------------------------ the target pose as a row of numbers, then the soft springs on top
const C = { hip: 0, hL: 3, hR: 6, lean: 9, side: 10, yaw: 11, nod: 12, tilt: 13, tw: 14, brow: 15, wide: 16, smile: 17, lid: 18, mw: 19, round: 20, blush: 21, one: 22, teeth: 23, open: 24, elL: 25, elR: 28, cL: 31, cR: 34, gy: 37, gz: 38, n: 39 };
const NK = 36, DT = 1 / 60, LEAD = 0.075, K = { hip: springWeights(25, 0.8, NK), hand: springWeights(18, 0.64, NK), spine: springWeights(12, 0.72, NK), head: springWeights(14, 0.76, NK), face: springWeights(26, 0.92, NK), eye: springWeights(48, 0.95, NK) };
const KER = Array.from({ length: C.n }, (_, i) => (i < 3 ? K.hip : i < 9 || (i >= C.elL && i < C.gy) ? K.hand : i === C.lean || i === C.side || i === C.tw ? K.spine : i < C.brow ? K.head : i >= C.gy ? K.eye : K.face));

const raw = (P: Plan, s: Shot, n: string, t: number, cam: V3, o: Float64Array) => {
  const pl = pathOf(P, s, n), k = pl.k, [x, y, fa, ww] = pl.root(t), i = pl.idx(t), key = pl.keys[i], prev = pl.keys[Math.max(0, i - 1)], w = i ? pl.walks[i] : undefined, f = s.f0 + t * 30, seed = (seedOf(n) % 997) / 10;
  // which pose, and how far the change is
  const nm = key[1] === "run" ? "idle" : key[1], pm = prev[1] === "run" ? "idle" : prev[1], u = !i ? 1 : w ? ss((t - w.T[w.T.length - 1] + 0.22) / 0.3) : ss((t - key[0]) / Math.max(0.1, (key[5] ?? 0.3) * 0.62)), now = u > 0.4 ? nm : pm, m1 = (key_: "lean" | "side" | "yaw" | "nod" | "brow" | "open" | "wide" | "smile") => mix(G(pm, key_) as number, G(nm, key_) as number, u);
  const hip = [0, 1, 2].map((j) => mix(G(pm, "hip")[j], G(nm, "hip")[j], u)), hands = [0, 1].map((h) => [0, 1, 2].map((j) => mix(G(pm, "hands")[h][j], G(nm, "hands")[h][j], u))), busy = BUSY.has(now), seated = hip[2] > 0.4 && hip[2] < 0.72 && !["crouchx", "landsq", "squat", "kneel"].includes(now);
  let lean = m1("lean"), side = m1("side"), yaw = m1("yaw"), nod = m1("nod"), tw = 0; const q: Record<string, number> = { brow: m1("brow"), wide: m1("wide"), smile: m1("smile"), open: m1("open"), lid: 0, mw: 1, round: 0, blush: 0, one: 0, teeth: 1 };
  // anticipation: before a fast change the body first goes a little the other way
  const nx = pl.keys[i + 1]; if (nx && (nx[5] ?? 0.3) <= 0.3 && nx[1] !== key[1] && !pl.walks[i + 1]) { const e = ss((t - nx[0] + 0.16) / 0.12) * 0.2; if (e > 0) { const nn = nx[1] === "run" ? "idle" : nx[1]; lean -= (G(nn, "lean") - lean) * e; hip[2] -= (G(nn, "hip")[2] - hip[2]) * e + 0.02 * e; hands.forEach((h, a) => h.forEach((v, b) => { h[b] = v - (G(nn, "hands")[a][b] - v) * e; })); } }
  // alive while holding still: weight from foot to foot, breath, small drift of the head
  const T = 2 * PI * (t + seed), sh = Math.sin(T / 3.3) * (1 - ww); hip[1] += (seated ? 0.01 : 0.03) * sh; side -= 0.03 * sh; lean += 0.014 * Math.sin(T / 2.6 + 1); yaw += 0.05 * Math.sin(T / 3.9 + 2); nod += 0.02 * Math.sin(T / 2.3 + 3); const br = Math.sin(T / 2.2 + 4); hip[2] += 0.006 * br; hands.forEach((h) => (h[2] += 0.01 * br));
  // feelings
  const F = s.face?.[n]; (typeof F === "string" ? ([[-9, F]] as [number, string, number?][]) : F ?? []).forEach(([t0, name, len]) => { const e = ss((t - t0) / 0.12) * (1 - ss((t - t0 - (len ?? 99)) / 0.25)); if (e > 0) { const L: Record<string, number> = { lid: 0, mw: 1, round: 0, blush: 0, one: 0, ...FEEL[name] }; for (const c of Object.keys(L)) if (c in q) q[c] = mix(q[c], L[c], e); } });
  // talking: the head nods and the hands come up on stressed words. Listeners look at who speaks
  let gaze: [number, number] | null = null; const me = P.story.cast[n]?.role ?? n, hz = pl.floor(x, y) + (hip[2] + 0.84) * k, aim = (g: V3): [number, number] => [norm(Math.atan2(g[1] - y, g[0] - x) - fa), Math.atan2(g[2] - hz, Math.max(0.2, Math.hypot(g[0] - x, g[1] - y)))], headH = (h: string): V3 => { const r = rootAt(P, s, h, t), kk = s.act[h], j = pathOf(P, s, h).idx(t), nn = kk[j][1]; return [r.x, r.y, r.z + (G(nn === "run" ? "idle" : nn, "hip")[2] + 0.84) * r.k]; };
  for (const l of P.lines) {
    const j = f - l.f, on = ss((j + 4) / 6) * (1 - ss((j - l.n - 2) / 9)); if (on <= 0 || l.f > s.f1) continue; const B = beatsOf(l);
    if (l.who === me) {
      const pb = Math.max(0, ...B.map((b) => pulse(f - b))), ga = ({ sad: 0.35, calm: 0.6, warm: 0.65, fear: 0.55 } as Record<string, number>)[l.mood] ?? 0.9; nod += (0.13 * pb - 0.03) * on; q.brow += 0.3 * pb * on * (q.brow >= 0 ? 1 : -0.6); lean += 0.035 * pb * on; hip[2] -= 0.012 * pb * on;
      if (!busy) hands.forEach((h, a) => { const sy = 1 - 2 * a, pp = Math.max(0, ...B.filter((_, b) => ga > 0.9 || b % 2 !== a).map((b) => pulse(f - b, 6, 13))); if (h[2] < 1.12) { const g = [0.33, sy * 0.36, seated ? 0.92 : 1], e = on * ga * (0.55 + 0.45 * pp) * (1 - 0.8 * ww); h.forEach((v, b) => { h[b] = mix(v, g[b], e); }); } h[0] += 0.05 * pp * ga * on; h[2] += 0.17 * pp * ga * on; h[1] += sy * 0.05 * pp * ga * on; });
    } else { const w_ = Object.keys(s.act).find((h) => h !== n && (P.story.cast[h]?.role ?? h) === l.who); if (w_ && on > 0.5) gaze = aim(headH(w_)); nod += 0.05 * on * Math.max(0, ...B.map((b) => pulse(f - b - 7, 4, 9))) * (w_ ? 1 : 0); }
  }
  // eyes: a person, a point or the viewer
  const E = (s.eyes?.[n] ?? []).filter((e) => e[0] <= t), last = E[E.length - 1]; if (last) gaze = last[1] === null ? null : aim(typeof last[1] === "string" ? (last[1] === "camera" ? cam : headH(last[1])) : last[1]);
  let gy = yaw, gz = -nod; if (gaze) { yaw = clamp(gaze[0], -1.5, 1.5) * 0.66 + 0.2 * yaw; nod = 0.4 * nod - clamp(gaze[1], -0.7, 0.7) * 0.5; gy = clamp(gaze[0], -2, 2); gz = gaze[1]; } else { const c = Math.floor((t + seed) / 1.15), r = rng(c * 131 + seedOf(n)), a = r(); gy += (a < 0.3 ? -1 : a > 0.7 ? 1 : 0) * (0.15 + 0.25 * r()); gz += (r() - 0.5) * 0.18; }
  // the head never turns so far away that we lose the face; the eyes do the rest
  const ca = norm(Math.atan2(cam[1] - y, cam[0] - x) - fa), away = norm(ca - yaw), lim = gaze ? 1.05 : 0.8; if (Math.abs(ca) < 2.35 && Math.abs(away) > lim) yaw = clamp(yaw + Math.sign(away) * Math.min(Math.abs(away) - lim, 0.75), -1.3, 1.3);
  // walking: arms swing against the legs, the shoulders turn, the weight goes over the foot on the ground
  if (ww > 0 && w) {
    const c = Math.cos(fa), sn = Math.sin(fa), g = pl.gone(i, t), feet = [0, 1].map((h) => { if (w.run) { const v = gait(g / k, w.d / k, h, true); return [v[0], v[1]]; } const v = pl.foot(h, t).w; return [(c * (v[0] - x) + sn * (v[1] - y)) / k, v[2] / k]; }), df = (feet[1][0] - feet[0][0]) * 0.5, run = w.run;
    tw = -0.55 * df * ww; lean += (run ? 0.24 : 0.05) * ww; nod -= (run ? 0.12 : 0.03) * ww; hip[1] += (run ? 0 : 0.03) * (feet[0][1] < feet[1][1] ? 1 : -1) * ww; if (run) hip[2] += (0.05 * Math.abs(Math.sin((2 * PI * g) / (2 * w.d) + 0.6)) - 0.05) * ww;
    if (!busy) hands.forEach((h, a) => { const v = 0.95 * df * (1 - 2 * a), gg = run ? [0.12 + v, (1 - 2 * a) * 0.3, 1.02 + 0.5 * v] : [0.05 + v * 1.05, (1 - 2 * a) * 0.33, 0.81 + 0.22 * Math.max(0, v)]; h.forEach((r, b) => { h[b] = mix(r, gg[b], ww); }); });
  }
  o.set(hip, C.hip); o.set(hands[0], C.hL); o.set(hands[1], C.hR); o[C.lean] = lean; o[C.side] = side; o[C.yaw] = yaw; o[C.nod] = nod; o[C.tilt] = 0.5 * side; o[C.tw] = tw + 0.05 * sh;
  for (const c of ["brow", "wide", "smile", "lid", "mw", "round", "blush", "one", "teeth", "open"] as const) o[C[c]] = q[c];
  const hs = HANDS[now] ?? ["relax", "relax"], run = ww > 0.5 && w?.run; [0, 1].forEach((a) => { o.set(ELB[now] ?? elbow(hands[a]), a ? C.elR : C.elL); o.set(CURL[run ? "fist" : hs[a]] ?? CURL.relax, a ? C.cR : C.cL); }); o[C.gy] = gy; o[C.gz] = gz;
};
const BUF = new Float64Array(C.n), SUM = new Float64Array(C.n);

/** everything about one person at second t of a shot */
export const bodyAt = (P: Plan, s: Shot, n: string, t: number): Body => {
  const pl = pathOf(P, s, n), k = pl.k, [x, y, fa, ww] = pl.root(t), cam = cameraAt(P, s, s.f0 + t * 30).p, i = pl.idx(t), w = i ? pl.walks[i] : undefined; SUM.fill(0);
  for (let j = 0; j < NK; j++) { raw(P, s, n, t + LEAD - (j + 0.5) * DT, cam, BUF); for (let c = 0; c < C.n; c++) SUM[c] += BUF[c] * KER[c][j]; }
  const v3 = (c: number): V3 => [SUM[c], SUM[c + 1], SUM[c + 2]], g = (c: number) => SUM[c];
  const p: Pose = { hip: v3(C.hip), hands: [v3(C.hL), v3(C.hR)], feet: [[0, 0, 0], [0, 0, 0]], lean: g(C.lean), side: g(C.side), yaw: g(C.yaw), nod: g(C.nod), tilt: g(C.tilt), tw: g(C.tw), brow: g(C.brow), wide: g(C.wide), smile: g(C.smile), lid: g(C.lid), mw: g(C.mw), round: g(C.round), blush: g(C.blush), one: g(C.one), teeth: g(C.teeth), open: g(C.open), tear: 0, sweat: 0, lx: clamp((g(C.gy) - g(C.yaw)) * 1.7, -1.1, 1.1), lz: clamp((g(C.gz) + g(C.nod)) * 1.7, -1, 1), toe: [0, 0], fy: [0, 0], el: [v3(C.elL), v3(C.elR)], curl: [v3(C.cL), v3(C.cR)] };
  const F = s.face?.[n]; (typeof F === "string" ? ([[-9, F]] as [number, string, number?][]) : F ?? []).forEach(([t0, name, len]) => { const on = t >= t0 + 0.1 && t < t0 + (len ?? 99); if (on || t >= t0 + 0.1) { p.tear = on ? FEEL[name].tear ?? 0 : 0; p.sweat = on ? FEEL[name].sweat ?? 0 : 0; } });
  // feet: exactly where the step plan puts them, never through the springs
  const down: [boolean, boolean] = [true, true], z0 = pl.floor(x, y), c = Math.cos(fa), sn = Math.sin(fa);
  for (const h of [0, 1]) {
    if (AIR.has(pl.keys[i][1])) { p.feet[h] = [...(G(pl.keys[i][1], "feet")[h] as V3)] as V3; down[h] = false; p.toe[h] = 0.35; continue; }
    if (w?.run && ww > 0) { const v = gait(pl.gone(i, t) / k, w.d / k, h, true), b = G("idle", "feet")[h]; p.feet[h] = [mix(b[0], v[0], ww), (1 - 2 * h) * mix(0.15, 0.1, ww), v[1] * ww]; p.toe[h] = v[2] * ww; down[h] = v[3] && ww > 0.98; continue; }
    const q = pl.foot(h, t), dx = q.w[0] - x, dy = q.w[1] - y; const lx = (c * dx + sn * dy) / k; let lz = (q.w[2] - z0) / k, tl = q.tilt; const ly = (-sn * dx + c * dy) / k;
    if (ww > 0.2 && q.down && lx < -0.14) { const e = ss((-lx - 0.14) / 0.16) * ss((ww - 0.2) / 0.3); lz += 0.06 * e; tl = 0.45 * e; } // the heel leaves the ground late in the step
    p.feet[h] = [lx, ly, lz]; p.toe[h] = tl; down[h] = q.down; p.fy[h] = clamp(norm(q.w[3] - fa), -1.2, 1.2);
  }
  let z = z0; for (const [t0, len, hgt] of s.jump?.[n] ?? []) { const j = jump(p, t - t0, len, hgt * k); z += j; if (t > t0 && t < t0 + len) down[0] = down[1] = false; }
  for (const [t0, kind] of s.gest?.[n] ?? []) gesture(p, t - t0, kind);
  if (s.shiver?.[n]) { const a = s.shiver[n]; p.hands.forEach((h, a_) => h.forEach((v, b) => { h[b] = v + a * Math.sin(t * 63 + a_ * 1.7 + b * 2.3); })); p.lean += a * 0.8 * Math.sin(t * 51); }
  const [m, on] = speech(P, P.story.cast[n]?.role ?? n, s.f0 + t * 30); if (on > 0) { p.open = mix(p.open, m[0], on); p.round = mix(p.round, m[1], on); p.mw = mix(p.mw, m[2], on); p.teeth = mix(p.teeth, m[3], on); }
  p.lid = Math.max(p.lid, ...blinkTimes(s, n).map((b) => blinkCurve(t - b))); p.wide = Math.max(0.1, p.wide);
  // legs decide how high the hips can be: nobody floats and no knee is pulled straight
  if (p.hip[2] > 0.6) for (const q of p.feet) if (q[2] < 0.1) p.hip[2] = Math.min(p.hip[2], q[2] + 0.13 + Math.sqrt(Math.max(0.2, 0.802 ** 2 - (q[0] - p.hip[0]) ** 2 - (Math.abs(q[1] - p.hip[1]) - 0.11) ** 2)));
  const W = (q: V3): V3 => [x + (c * q[0] - sn * q[1]) * k, y + (sn * q[0] + c * q[1]) * k, z + q[2] * k];
  return { x, y, z, k, fa, p, down, footW: [W(p.feet[0]), W(p.feet[1])], steps: pl.falls(), pose: pl.keys[i][1], t };
};
export const headOf = (b: Body): V3 => { const l = [b.p.hip[0] + Math.sin(b.p.lean) * 0.84, b.p.hip[1] + Math.sin(b.p.side) * 0.84, b.p.hip[2] + Math.cos(b.p.lean) * 0.84], c = Math.cos(b.fa), s = Math.sin(b.fa); return [b.x + (c * l[0] - s * l[1]) * b.k, b.y + (s * l[0] + c * l[1]) * b.k, b.z + l[2] * b.k]; };

/** crouch, flight and landing (acts.py jump). t: seconds since the feet left the ground; gives back how high the whole body is */
export const jump = (p: Pose, t: number, dur: number, h: number) => {
  if (t < -0.26 || t > dur + 0.45) return 0;
  const c = ss((t + 0.26) / 0.17) * (1 - ss((t + 0.07) / 0.09)), l = t < dur ? 0 : ss((t - dur) / 0.07) * (1 - ss((t - dur - 0.1) / 0.3)), b = Math.max(c, l * Math.min(1, 0.55 + h * 0.6)), S = (i: number, x: number, y: number, z: number, w: number) => { const q = [x, (1 - 2 * i) * y, z]; p.hands[i] = p.hands[i].map((v, j) => mix(v, q[j], w)) as V3; };
  p.hip = [p.hip[0] - 0.1 * b, p.hip[1], p.hip[2] - 0.26 * b]; p.lean += 0.34 * b; p.nod -= 0.22 * b; if (b > 0) [0, 1].forEach((i) => (c > l ? S(i, -0.24, 0.42, 0.84, 0.75 * c) : S(i, 0.24, 0.5, 0.92, 0.35 * l)));
  if (t <= 0 || t >= dur) return 0;
  const u = t / dur, k = Math.sin(PI * u), up = ss(u / 0.22) * (1 - ss((u - 0.62) / 0.38)), tk = Math.min(0.3, 0.16 + h * 0.16) * k; [0, 1].forEach((i) => { S(i, 0.2, 0.56, 1.62, 0.7 * up); const f = p.feet[i]; p.feet[i] = [f[0] - (0.1 + 0.05 * i) * k, f[1], f[2] + tk * (i ? 1 : 0.72)]; p.toe[i] += 0.55 * k * (1 - 0.8 * u); }); return 4 * h * u * (1 - u);
};
const LONG: Record<string, number> = { nod: 0.95, shake: 1, shrug: 1.15, wave: 1.6, clap: 1.5, laugh: 1.6, tremble: 1.2, bow: 1.3 };
/** small gestures on top of any pose (acts.py gesture) */
export const gesture = (p: Pose, t: number, kind: string) => {
  const D = LONG[kind] ?? 1; if (t <= 0 || t >= D) return;
  const e = ss(t / 0.16) * (1 - ss((t - D + 0.26) / 0.26)), S = (i: number, x: number, y: number, z: number) => { const q = [x, (1 - 2 * i) * y, z]; p.hands[i] = p.hands[i].map((v, j) => mix(v, q[j], e)) as V3; }, H = (i: number, c: string) => { p.curl[i] = p.curl[i].map((v, j) => mix(v, CURL[c][j], e)) as V3; };
  if (kind === "nod") p.nod += (0.24 * Math.sin(2 * PI * t * 2.15 - 0.4) + 0.05) * e;
  if (kind === "shake") { p.yaw += 0.42 * Math.sin(2 * PI * t * 1.9) * e; p.tilt += 0.05 * Math.sin(2 * PI * t * 1.9 + 0.6) * e; }
  if (kind === "shrug") { [0, 1].forEach((i) => { S(i, 0.2, 0.52, 1.16); H(i, "open"); }); p.tilt += 0.2 * e; p.brow += 0.7 * e; p.hip[2] -= 0.02 * e; }
  if (kind === "wave") { S(1, 0.18, 0.6 + 0.13 * Math.sin(2 * PI * t * 2.6), 1.74 - 0.03 * Math.cos(4 * PI * t * 2.6)); H(1, "open"); p.el[1] = p.el[1].map((v, j) => mix(v, [-0.1, 0.7, -0.7][j], e)) as V3; p.tilt -= 0.08 * e; }
  if (kind === "clap") { const y = 0.055 + 0.17 * Math.abs(Math.cos(PI * t * 3.1)) ** 0.8; [0, 1].forEach((i) => { S(i, 0.42, y, 1.26); H(i, "flat"); }); }
  if (kind === "laugh") { const b = Math.abs(Math.sin(PI * t * 3.6)); p.hip[2] -= 0.035 * b * e; p.lean += (-0.1 + 0.06 * b) * e; p.nod += (-0.14 + 0.08 * b) * e; }
  if (kind === "tremble") { p.lean += 0.018 * Math.sin(t * 61) * e; p.tilt += 0.02 * Math.sin(t * 53) * e; }
  if (kind === "bow") { const k = Math.sin((PI * t) / D); p.lean += 0.7 * k * e; p.nod += 0.25 * k * e; p.hip[0] -= 0.1 * k * e; }
};
/** a plain pose without a story, for the crowd */
export const plainPose = (nm: string, feel: string): Pose => { const f = { lid: 0, mw: 1, round: 0, blush: 0, one: 0, tear: 0, sweat: 0, brow: 0, wide: 1, smile: 0, open: 0, ...FEEL[feel] }, h = G(nm, "hands") as [V3, V3], c = HANDS[nm] ?? ["relax", "relax"]; return { hip: [...(G(nm, "hip") as V3)] as V3, hands: [[...h[0]] as V3, [...h[1]] as V3], feet: (G(nm, "feet") as V3[]).map((q) => [...q]) as [V3, V3], lean: G(nm, "lean"), side: G(nm, "side"), yaw: 0, nod: G(nm, "nod"), tilt: 0, tw: 0, teeth: 1, ...f, lx: 0, lz: 0, toe: [0, 0], fy: [0, 0], el: [ELB[nm] ?? elbow(h[0]), ELB[nm] ?? elbow(h[1])], curl: [CURL[c[0]], CURL[c[1]]] }; };
