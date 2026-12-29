// THE FLOOR IS LAVA: every racer as a list of segments (factories shared with Discipline Adapts).
import { CharId, DIM, Expr, Pose, STAND_H, Vec } from "../discipline/rig";
import { LAVA, STOMPS, TOP, groundAt } from "./course";

type Ctx = { f: number; lf: number; t: number; dur: number };
type Seg = { f0: number; f1: number; pose: (c: Ctx) => Pose };
type Num = number | ((c: Ctx) => number);
const val = (v: Num | undefined, c: Ctx, d = 0) => (v === undefined ? d : typeof v === "number" ? v : v(c));

const clamp = (v: number, a: number, b: number) => Math.max(a, Math.min(b, v));
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const smooth = (t: number) => t * t * (3 - 2 * t);
const easeIn = (t: number) => t * t;
const easeOut = (t: number) => 1 - (1 - t) * (1 - t);
const rot = (v: Vec, a: number): Vec => [v[0] * Math.cos(a) - v[1] * Math.sin(a), v[0] * Math.sin(a) + v[1] * Math.cos(a)];
const addv = (a: Vec, b: Vec): Vec => [a[0] + b[0], a[1] + b[1]];

export const EXPR: Record<CharId, Expr> = {
  talent: { brow: 0, mouth: "smirk", eyes: "dot" },
  lust: { brow: 0.6, mouth: "smile", eyes: "dot" },
  anger: { brow: -1, mouth: "grit", eyes: "dot" },
  ego: { brow: -0.3, mouth: "smirk", eyes: "dot" },
  discipline: { brow: -0.4, mouth: "flat", eyes: "focus" },
};

// ---------- arms -------------------------------------------------------------------------
type Arms =
  | "relax" | "up" | "out" | "windmill" | "behindHead" | "fists" | "wave" | "bow" | "chin"
  | "ready" | "flail" | "hips" | "kiss" | "jump" | "flex" | "pump";

const shoulderOf = (hip: Vec, lean: number, face: number): Vec => [
  hip[0] + Math.sin(lean) * face * (DIM.spine - 6),
  hip[1] - Math.cos(lean) * (DIM.spine - 6),
];

const handsFor = (arms: Arms, hip: Vec, lean: number, face: 1 | -1, f: number, swing = 0, reach?: Vec): [Vec, Vec] => {
  const sh = shoulderOf(hip, lean, face);
  const at = (dx: number, dy: number): Vec => [sh[0] + dx * face, sh[1] + dy];
  const w = Math.sin(f * 0.25);
  let hands: [Vec, Vec];
  switch (arms) {
    case "up":
      hands = [at(-30 + w * 8, -90), at(30 - w * 8, -92)];
      break;
    case "out":
      hands = [at(-92, 4 + w * 10), at(92, 4 - w * 10)];
      break;
    case "windmill": {
      const a = f * 0.55;
      hands = [addv(sh, [Math.cos(a) * 92, Math.sin(a) * 92]), addv(sh, [Math.cos(a + Math.PI) * 92, Math.sin(a + Math.PI) * 92])];
      break;
    }
    case "behindHead":
      hands = [at(-22, -58), at(-6, -64)];
      break;
    case "fists":
      hands = [at(36, 22 + w * 6), at(56, -14 - w * 6)];
      break;
    case "wave":
      hands = [at(-14, 88), at(40 + Math.sin(f * 0.4) * 22, -82)];
      break;
    case "bow":
      hands = [at(-60, 70), at(10, 46)];
      break;
    case "chin":
      hands = [at(-10, 86), at(28, -30)];
      break;
    case "ready":
      hands = [at(-62, 48), at(-30, 64)];
      break;
    case "flail":
      hands = [addv(sh, [Math.cos(f * 0.7) * 88, Math.sin(f * 0.9) * 88 - 20]), addv(sh, [Math.cos(f * 0.8 + 2) * 88, Math.sin(f * 0.6 + 1) * 88 - 20])];
      break;
    case "hips":
      hands = [at(-26, 68), at(26, 68)];
      break;
    case "kiss":
      hands = [at(-12, 86), lerpV(at(26, -36), at(95, -40), clamp((Math.sin(f * 0.12) + 1) / 2, 0, 1))];
      break;
    case "jump":
      hands = [at(-60, -70), at(55, -78)];
      break;
    case "flex":
      hands = [at(-58, -40 + w * 6), at(58, -40 - w * 6)];
      break;
    case "pump":
      hands = [at(-14, 86), at(30, -96 - Math.abs(Math.sin(f * 0.3)) * 14)];
      break;
    default: {
      // relax / running swing
      const a = swing * 0.95;
      hands = [
        addv(sh, [Math.sin(-a) * 84 * face - face * 6, Math.cos(a) * 84 - 10]),
        addv(sh, [Math.sin(a) * 84 * face + face * 6, Math.cos(a) * 84 - 10]),
      ];
    }
  }
  if (reach) hands[1] = reach;
  return hands;
};
const lerpV = (a: Vec, b: Vec, t: number): Vec => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];

// ---------- segment factories --------------------------------------------------------------
type IdleOpts = {
  x?: Num;
  face?: 1 | -1;
  crouch?: Num;
  stance?: number;
  lean?: Num;
  arms?: Arms;
  expr?: Partial<Expr> | ((c: Ctx) => Partial<Expr>);
  lookAt?: (f: number) => Vec;
  land?: boolean;
  shift?: Num;
  reach?: (c: Ctx) => Vec;
  stomp?: boolean;
  bounce?: boolean;
};

const lookVec = (from: Vec, to: Vec | undefined, face: number): Vec | undefined => {
  if (!to) return undefined;
  const dx = (to[0] - from[0]) * face;
  const dy = to[1] - from[1];
  return [clamp(dx / 260, -1, 1), clamp(dy / 220, -1, 1)];
};

const mkExpr = (id: CharId, e: IdleOpts["expr"], c: Ctx): Expr => ({ ...EXPR[id], ...(typeof e === "function" ? e(c) : e ?? {}) });

const idle = (id: CharId, f0: number, f1: number, x0: number, o: IdleOpts = {}): Seg => ({
  f0,
  f1,
  pose: (c) => {
    const face = o.face ?? 1;
    const x = o.x !== undefined ? val(o.x, c) : x0;
    const stance = o.stance ?? 40;
    let crouch = val(o.crouch, c, 0);
    let sq = 1;
    if (o.land) {
      crouch += 0.75 * Math.exp(-c.lf / 5);
      sq = 1 - 0.16 * Math.exp(-c.lf / 4);
    }
    const fb: Vec = [x - (face * stance) / 2, 0];
    const ff: Vec = [x + (face * stance) / 2, 0];
    let lift = 0;
    let slam = 0;
    if (o.stomp) {
      for (const s of STOMPS) {
        const d = s.f - c.f;
        if (d > 0 && d <= 12) lift = Math.sin(((12 - d) / 12) * Math.PI * 0.5) * 48 * (0.6 + s.a);
        const a = c.f - s.f;
        if (a >= 0 && a < 10) slam = Math.exp(-a / 3) * s.a;
      }
      crouch += slam * 1.2;
      sq *= 1 - slam * 0.35;
    }
    fb[1] = groundAt(fb[0], c.f);
    ff[1] = groundAt(ff[0], c.f) - lift;
    const breath = Math.sin(c.f * 0.075 + x * 0.01) * 1.6;
    const bounce = o.bounce ? -Math.abs(Math.sin(c.f * 0.11)) * 8 : 0;
    const shift = val(o.shift, c, 0);
    const hip: Vec = [x + shift, (fb[1] + ff[1] + lift) / 2 - (STAND_H - crouch * 50) + breath + bounce];
    const lean = val(o.lean, c, 0.04 + crouch * 0.35);
    const head: Vec = [hip[0], hip[1] - 120];
    return {
      hip,
      face,
      lean,
      feet: [fb, ff],
      hands: handsFor(o.arms ?? "relax", hip, lean, face, c.f, Math.sin(c.f * 0.06) * 0.08, o.reach?.(c)),
      expr: mkExpr(id, o.expr, c),
      look: lookVec(head, o.lookAt?.(c.f), face),
      squash: sq,
    };
  },
});

type RunOpts = { ease?: "in" | "out" | "inout" | "none"; crouch?: Num; arms?: Arms; expr?: IdleOpts["expr"]; land?: boolean; lookAt?: (f: number) => Vec };
const run = (id: CharId, f0: number, f1: number, x0: number, x1: number, o: RunOpts = {}): Seg => ({
  f0,
  f1,
  pose: (c) => {
    const face: 1 | -1 = x1 >= x0 ? 1 : -1;
    const e = o.ease ?? "none";
    const k = e === "in" ? easeIn(c.t) : e === "out" ? easeOut(c.t) : e === "inout" ? smooth(c.t) : c.t;
    const x = lerp(x0, x1, k);
    // instantaneous speed
    const dt = 1 / Math.max(1, c.dur);
    const k2 = e === "in" ? easeIn(Math.min(1, c.t + dt)) : e === "out" ? easeOut(Math.min(1, c.t + dt)) : e === "inout" ? smooth(Math.min(1, c.t + dt)) : Math.min(1, c.t + dt);
    const v = Math.abs(lerp(x0, x1, k2) - x) || Math.abs(x1 - x0) / c.dur;
    const L = clamp(v * 12, 22, 104);
    const dist = Math.abs(x - x0);
    const p = (dist / (2 * L)) % 1;
    const crouch = val(o.crouch, c, 0);
    const lift = clamp(v * 4.2, 8, 34);
    const foot = (ph: number): Vec => {
      const pi = (p + ph) % 1;
      let rel: number;
      let up = 0;
      if (pi < 0.5) rel = L / 2 - pi * 2 * L;
      else {
        rel = -L / 2 + (pi - 0.5) * 2 * L;
        up = Math.sin((pi - 0.5) * 2 * Math.PI) * lift;
      }
      const fx = x + rel * face;
      return [fx, groundAt(fx, c.f) - up];
    };
    const ff = foot(0);
    const fb = foot(0.5);
    let crouchAll = crouch;
    let sq = 1;
    if (o.land) {
      crouchAll += 0.6 * Math.exp(-c.lf / 5);
      sq = 1 - 0.14 * Math.exp(-c.lf / 4);
    }
    const g = groundAt(x, c.f);
    const hip: Vec = [x, g - (STAND_H - 4 - crouchAll * 52) + Math.cos(4 * Math.PI * p) * clamp(v * 0.7, 1.5, 6)];
    const lean = 0.08 + Math.min(0.28, v * 0.026) + crouchAll * 0.75;
    const head: Vec = [hip[0], hip[1] - 120];
    return {
      hip,
      face,
      lean,
      feet: [fb, ff],
      hands: handsFor(o.arms ?? "relax", hip, lean, face, c.f, Math.sin(2 * Math.PI * p) * clamp(v / 9, 0.3, 1)),
      expr: mkExpr(id, o.expr, c),
      look: lookVec(head, o.lookAt?.(c.f), face),
      squash: sq,
    };
  },
});

type JumpOpts = { h?: number; y1?: number; dur?: number; expr?: IdleOpts["expr"]; arms?: Arms };
const jump = (id: CharId, f0: number, f1: number, x0: number, x1: number, o: JumpOpts = {}): Seg => ({
  f0,
  f1,
  pose: (c) => {
    const dur = o.dur ?? c.dur;
    const t = clamp(c.lf / dur, 0, 1);
    const face: 1 | -1 = x1 >= x0 ? 1 : -1;
    const y0 = groundAt(x0, f0) - STAND_H + 6;
    const y1 = (o.y1 ?? groundAt(x1, f0 + dur)) - STAND_H + 6;
    const h = o.h ?? 80;
    const x = lerp(x0, x1, t);
    const hip: Vec = [x, lerp(y0, y1, t) - 4 * h * t * (1 - t)];
    // legs: push-off -> tuck -> reach for the landing
    const tuck = Math.sin(clamp(t, 0, 1) * Math.PI);
    const ffr: Vec = [lerp(10, 26, tuck) * face, lerp(104, 64, tuck)];
    const fbr: Vec = [lerp(-34, -6, tuck) * face, lerp(96, 70, tuck)];
    const lean = lerp(0.3, 0.05, t) + tuck * 0.12;
    return {
      hip,
      face,
      lean,
      feet: [addv(hip, fbr), addv(hip, ffr)],
      hands: handsFor(o.arms ?? "jump", hip, lean, face, c.f),
      expr: mkExpr(id, o.expr ?? { mouth: id === "discipline" ? "grit" : EXPR[id].mouth }, c),
      squash: t < 0.25 ? 1 + 0.1 * (1 - t / 0.25) : 1,
    };
  },
});

const custom = (f0: number, f1: number, pose: (c: Ctx) => Pose): Seg => ({ f0, f1, pose });

// ---------- special performances ------------------------------------------------------------
/** A body tumbling from `from` (hip) to a target hip, limbs flailing, rotating by `spin`. */
const tumble = (id: CharId, f0: number, f1: number, from: Vec, to: Vec, o: { h?: number; spin?: number; face?: 1 | -1; expr?: Partial<Expr>; ease?: boolean } = {}): Seg =>
  custom(f0, f1, (c) => {
    const t = c.t;
    const face = o.face ?? 1;
    const tx = o.ease ? easeOut(t) : t;
    const hip: Vec = [lerp(from[0], to[0], tx), lerp(from[1], to[1], t * t) - 4 * (o.h ?? 60) * t * (1 - t)];
    const a = (o.spin ?? 0) * t;
    const lean = a;
    const k = c.f * 0.5;
    const fb = addv(hip, rot([-30 * face + Math.sin(k) * 18, 98], a * face));
    const ff = addv(hip, rot([34 * face + Math.cos(k * 1.2) * 18, 92], a * face));
    return {
      hip,
      face,
      lean,
      feet: [fb, ff],
      hands: handsFor("flail", hip, lean, face, c.f),
      expr: { ...EXPR[id], eyes: "wide", mouth: "shout", brow: 1, ...(o.expr ?? {}) },
      squash: 1,
    };
  });

// ---------- the cast ------------------------------------------------------------------------
const H = (x: number): Vec => [x, TOP - 70];

/** Sinking into the lava after a fall: hip goes down, limbs flail. */
const sinkIn = (id: CharId, f0: number, f1: number, x: number, y0: number): Seg =>
  custom(f0, f1, (c) => {
    const hip: Vec = [x, y0 + Math.min(1, c.lf / 24) * 320];
    const lean = 0.2;
    return {
      hip,
      face: 1,
      lean,
      feet: [addv(hip, [-30, 96]), addv(hip, [30, 96])],
      hands: handsFor("up", hip, lean, 1, c.f),
      expr: { ...EXPR[id], eyes: "wide", mouth: "shout", brow: 1 },
      squash: 1,
    };
  });

// DISCIPLINE: watches every pillar first, moves only on solid ground and on the window.
const D = "discipline";
const discipline: Seg[] = [
  idle(D, 0, 90, 90, { lookAt: () => [600, 1200], expr: { mouth: "flat" } }),
  run(D, 90, 104, 90, 240, { ease: "in" }),
  jump(D, 104, 124, 240, 470, { h: 90 }),
  idle(D, 124, 380, 470, { land: true, lookAt: () => H(890) }),
  run(D, 380, 388, 470, 610, { ease: "in" }),
  jump(D, 388, 410, 610, 1190, { h: 150 }),
  idle(D, 410, 665, 1190, { land: true, lookAt: (f) => (f < 470 ? [1400, 980] : H(1580)) }),
  run(D, 665, 671, 1190, 1300, { ease: "in" }),
  jump(D, 671, 693, 1300, 1880, { h: 150 }),
  idle(D, 693, 925, 1880, { land: true, lookAt: (f) => (f > 700 && f < 870 && Math.floor(f / 60) % 2 ? H(2260) : [2580, 1080]), crouch: (c) => (c.f > 900 ? 0.5 : 0) }),
  run(D, 925, 931, 1880, 1990, { ease: "in" }),
  jump(D, 931, 951, 1990, 2560, { h: 130 }),
  idle(D, 951, 966, 2560, { land: true, crouch: 0.3 }),
  jump(D, 966, 990, 2560, 2950, { h: 110 }),
  run(D, 990, 1032, 2950, 3230, { ease: "out", land: true }),
  idle(D, 1032, 1140, 3230, { face: -1, arms: "hips", expr: { mouth: "smile", brow: -0.2 } }),
];

// TALENT: effortless, then naps on a cracked pillar.
const T = "talent";
const lieOn = (x: number) =>
  custom(180, 1140, (c) => {
    const y = groundAt(x, c.f);
    const awake = c.f >= 335;
    const lean = -1.42;
    const hip: Vec = [x - 30, y - 18];
    const sh = shoulderOf(hip, lean, 1);
    const k = c.f * 0.6;
    return {
      hip,
      face: 1,
      lean,
      feet: awake ? [[x + 40 + Math.sin(k) * 20, y - 40], [x + 70, y - 60 + Math.cos(k) * 20]] : [[x + 60, y - 4], [x + 92, y - 22]],
      hands: awake ? handsFor("flail", hip, lean, 1, c.f) : [addv(sh, [-14, -20]), addv(sh, [6, -26])],
      expr: awake ? { brow: 1, mouth: "shout", eyes: "wide" } : { brow: 0.2, mouth: "smile", eyes: "closed" },
      squash: 1,
    };
  });
const talent: Seg[] = [
  idle(T, 0, 90, -250, { arms: "behindHead" }),
  run(T, 90, 112, -250, 240, { arms: "behindHead" }),
  jump(T, 112, 130, 240, 530, { h: 80, arms: "behindHead" }),
  idle(T, 130, 138, 530, { land: true, arms: "behindHead" }),
  jump(T, 138, 158, 530, 900, { h: 70, arms: "behindHead" }),
  idle(T, 158, 180, 900, { land: true, arms: "behindHead" }),
  lieOn(900),
];

// LUST: follows a floating heart off the edge.
const L_ = "lust";
export const heartAt = (f: number): Vec => [1405 + Math.sin(f * 0.08) * 26 + Math.max(0, f - 440) * 1.2, 900 + Math.sin(f * 0.13) * 14 - Math.max(0, f - 440) * 2.5];
export const HEART = { from: 392, to: 520 };
const lust: Seg[] = [
  idle(L_, 0, 90, -360, { arms: "kiss" }),
  run(L_, 90, 118, -360, 240),
  jump(L_, 118, 138, 240, 600, { h: 80 }),
  idle(L_, 138, 150, 600, { land: true }),
  jump(L_, 150, 170, 600, 830, { h: 70 }),
  idle(L_, 170, 185, 830, { land: true }),
  jump(L_, 185, 207, 830, 1250, { h: 110 }),
  idle(L_, 207, 430, 1250, { land: true, arms: "kiss", lookAt: (f) => (f > 395 ? heartAt(f) : undefined) as Vec, expr: (c) => (c.f > 405 ? { eyes: "heart", mouth: "smile" } : {}) }),
  run(L_, 430, 446, 1250, 1325, { lookAt: heartAt, expr: { eyes: "heart", mouth: "o" } }),
  tumble(L_, 446, 498, [1325, TOP - STAND_H], [1400, LAVA + 40], { h: 70, spin: 1.0, expr: { eyes: "wide" } }),
  sinkIn(L_, 498, 1140, 1400, LAVA + 40),
];

// ANGER: fights the pillar instead of moving.
const A_ = "anger";
const anger: Seg[] = [
  idle(A_, 0, 90, -140, { arms: "fists" }),
  run(A_, 90, 116, -140, 240),
  jump(A_, 116, 136, 240, 625, { h: 80 }),
  idle(A_, 136, 144, 625, { land: true, arms: "fists" }),
  jump(A_, 144, 164, 625, 950, { h: 70 }),
  idle(A_, 164, 176, 950, { land: true, arms: "fists" }),
  jump(A_, 176, 198, 950, 1170, { h: 80 }),
  idle(A_, 198, 240, 1170, { land: true, arms: "fists" }),
  jump(A_, 240, 262, 1180, 1560, { h: 110 }),
  idle(A_, 262, 515, 1560, { land: true, arms: "fists", lookAt: () => H(1900) }),
  idle(A_, 515, 625, 1560, { stomp: true, arms: "fists", expr: { mouth: "shout", brow: -1 } }),
  idle(A_, 625, 760, 1560, { arms: "flail", expr: { eyes: "wide", mouth: "shout", brow: 1 } }),
];

// EGO: takes the shiny VIP pillar, poses for the camera, never looks down.
const E_ = "ego";
const ego: Seg[] = [
  idle(E_, 0, 90, -40, { arms: "hips", expr: { mouth: "smirk" } }),
  run(E_, 90, 122, -40, 240),
  jump(E_, 122, 142, 240, 545, { h: 90 }),
  idle(E_, 142, 226, 545, { land: true, arms: "hips" }),
  jump(E_, 226, 252, 545, 1200, { h: 170 }),
  idle(E_, 252, 300, 1200, { land: true, arms: "hips" }),
  jump(E_, 300, 322, 1200, 1630, { h: 100 }),
  idle(E_, 322, 360, 1630, { land: true, arms: "hips" }),
  jump(E_, 360, 384, 1630, 1900, { h: 90 }),
  idle(E_, 384, 420, 1900, { land: true, arms: "hips" }),
  jump(E_, 420, 444, 1900, 2260, { h: 100 }),
  idle(E_, 444, 720, 2260, { land: true, arms: "flex", bounce: true }),
  idle(E_, 720, 865, 2260, {
    arms: "wave",
    lookAt: (f) => [2440 + Math.sin(f * 0.05) * 60, 760],
    expr: (c) => (c.f > 790 ? { eyes: "closed", mouth: "grin", brow: 0.3 } : { mouth: "grin" }),
  }),
  idle(E_, 865, 1040, 2260, { arms: "flail", expr: { eyes: "wide", mouth: "shout", brow: 1 } }),
  // pops back up out of the lava, toasted, for the last word
  custom(1040, 1140, (c) => {
    const hip: Vec = [2260, LAVA + 260 - smooth(clamp(c.lf / 14, 0, 1)) * 205 + Math.sin(c.f * 0.15) * 4];
    const lean = 0;
    const sh = shoulderOf(hip, lean, 1);
    return {
      hip,
      face: 1,
      lean,
      feet: [addv(hip, [-20, 100]), addv(hip, [20, 100])],
      hands: [addv(sh, [-60, -10]), addv(sh, [60, -10])],
      expr: c.lf < 20 ? { brow: 1, mouth: "o", eyes: "x" } : { brow: 0.8, mouth: "frown", eyes: "wide" },
      look: [0.9, -0.2],
      squash: 1,
    };
  }),
];

export const TRACKS: Record<CharId, Seg[]> = { discipline, talent, anger, ego, lust };
export const ORDER: CharId[] = ["lust", "talent", "anger", "ego", "discipline"];

export const poseAt = (id: CharId, f: number): Pose => {
  const segs = TRACKS[id];
  let s = segs.find((g) => f >= g.f0 && f < g.f1);
  if (!s) s = f < segs[0].f0 ? segs[0] : segs[segs.length - 1];
  const ff = clamp(f, s.f0, s.f1 - 1);
  const dur = s.f1 - s.f0;
  return s.pose({ f: ff, lf: ff - s.f0, t: dur <= 1 ? 1 : (ff - s.f0) / (dur - 1), dur });
};
