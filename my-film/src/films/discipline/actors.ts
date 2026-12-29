// Every racer's performance as a list of segments. Each segment turns a frame into a Pose.
import { CharId, DIM, Expr, Pose, STAND_H, Vec } from "./rig";
import { LAND_F, NET_Y, STOMPS, TOP, WHEEL, groundAt, p1Bob, padPos } from "./course";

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

export type NetLand = { id: CharId; x: number; f: number };
export const NET_LANDS: NetLand[] = [
  { id: "lust", x: 2190, f: 1218 },
  { id: "talent", x: 3155, f: 1500 },
  { id: "anger", x: 2600, f: 1945 },
  { id: "ego", x: 4462, f: 2725 },
];
/** Downward dip of the safety net at x (several people can land in it). */
export const netDip = (x: number, f: number) => {
  let d = 0;
  for (const n of NET_LANDS) {
    const t = f - n.f;
    if (t < 0) continue;
    const amp = 18 + 70 * Math.exp(-t / 18) * Math.cos(t * 0.3);
    d += amp * Math.exp(-((x - n.x) ** 2) / (2 * 120 ** 2));
  }
  return d;
};

/** Lying in the net after a fall; `sitUp` blends to sitting with a reaction. */
const inNet = (id: CharId, f0: number, f1: number, x: number, o: { face?: 1 | -1; expr?: (c: Ctx) => Partial<Expr>; sitUp?: [number, number] } = {}): Seg =>
  custom(f0, f1, (c) => {
    const face = o.face ?? 1;
    const y = NET_Y + netDip(x, c.f) - 16;
    let s = 0;
    if (o.sitUp) s = smooth(clamp((c.f - o.sitUp[0]) / (o.sitUp[1] - o.sitUp[0]), 0, 1));
    const lean = lerp(-1.42, -0.35, s);
    const hip: Vec = [x, lerp(y, y - 10, s)];
    const fb: Vec = [x + face * lerp(80, 70, s), y + lerp(4, 6, s)];
    const ff: Vec = [x + face * lerp(104, 96, s), y + lerp(-14, 4, s)];
    const sh = shoulderOf(hip, lean, face);
    const hands: [Vec, Vec] = s > 0.5 ? [addv(sh, [face * 50, 40]), addv(sh, [face * 30, -60])] : [addv(sh, [-face * 70, -20]), addv(sh, [face * 10, -80])];
    return {
      hip,
      face,
      lean,
      feet: [fb, ff],
      hands,
      expr: { ...EXPR[id], eyes: "closed", mouth: "frown", brow: 0.8, ...(o.expr?.(c) ?? {}) },
      squash: 1,
    };
  });

/** Lerp two poses (for getting up, settling). */
const mix = (a: Pose, b: Pose, t: number): Pose => ({
  hip: lerpV(a.hip, b.hip, t),
  face: t < 0.5 ? a.face : b.face,
  lean: lerp(a.lean, b.lean, t),
  feet: [lerpV(a.feet[0], b.feet[0], t), lerpV(a.feet[1], b.feet[1], t)],
  hands: [lerpV(a.hands[0], b.hands[0], t), lerpV(a.hands[1], b.hands[1], t)],
  expr: t < 0.5 ? a.expr : b.expr,
  look: t < 0.5 ? a.look : b.look,
  squash: lerp(a.squash ?? 1, b.squash ?? 1, t),
});

const sitPose = (id: CharId, x: number, f: number, expr: Partial<Expr>): Pose => {
  const hip: Vec = [x, TOP - 24];
  const lean = -0.38;
  const sh = shoulderOf(hip, lean, 1);
  return {
    hip,
    face: 1,
    lean,
    feet: [[x + 70, TOP], [x + 96, TOP - 2]],
    hands: [[x - 34, TOP - 2], addv(sh, [26, 60])],
    expr: { ...EXPR[id], ...expr },
    squash: 1,
  };
};

// ---------- the cast ------------------------------------------------------------------------
const D = "discipline";
const bob1 = (f: number) => p1Bob(f);
const pad = (f: number) => padPos(f);

const discipline: Seg[] = [
  // COLD OPEN: falls short of platform A, catches the edge one-handed, freeze at 118
  custom(0, 222, (c) => {
    const f = Math.min(c.f, 118);
    const anchor: Vec = [1140, TOP + 2];
    if (f < 15) {
      const t = f / 15;
      const hip: Vec = [lerp(992, 1080, t), lerp(902, 1018, t * t)];
      const lean = 0.25 - t * 0.2;
      const sh = shoulderOf(hip, lean, 1);
      return {
        hip,
        face: 1,
        lean,
        feet: [addv(hip, [-30, 92]), addv(hip, [24, 86])],
        hands: [addv(sh, [-50, -60]), lerpV(addv(sh, [60, -60]), anchor, t)],
        expr: { brow: 1, mouth: "o", eyes: "wide" },
        squash: 1,
      };
    }
    const t = f - 15;
    const sw = 0.55 * Math.exp(-t / 28) * Math.sin(t * 0.17 + 0.6) - 0.08;
    const slip = f > 96 ? (f - 96) * 0.5 : 0;
    const catchJolt = Math.exp(-t / 3) * 10;
    const neck: Vec = [anchor[0] - 44 - Math.sin(sw) * 80, anchor[1] + Math.cos(sw) * 80 + slip + catchJolt];
    const lean = sw;
    const hip: Vec = [neck[0] - Math.sin(lean) * DIM.spine, neck[1] + Math.cos(lean) * DIM.spine];
    const kick = f > 38 ? Math.sin(f * 0.42) * 22 : Math.sin(f * 0.2) * 8;
    const sh = shoulderOf(hip, lean, 1);
    const reachUp = f > 50 && f < 96 ? Math.sin(f * 0.21) * 0.5 + 0.5 : 0.2;
    return {
      hip,
      face: 1,
      lean,
      feet: [addv(hip, [-16 - kick, 108]), addv(hip, [18 + kick, 102])],
      hands: [lerpV(addv(sh, [-46, 60]), [anchor[0] - 18, anchor[1] - 4], reachUp * 0.85), anchor],
      expr: { brow: 1, mouth: f < 30 ? "shout" : "grit", eyes: "wide" },
      look: [0.6, -0.9],
      tilt: -0.55,
      squash: 1,
    };
  }),
  idle(D, 222, 226, 380, { crouch: 0.45, arms: "ready" }),
  run(D, 226, 262, 380, 400, { ease: "out" }),
  idle(D, 262, 400, 400, { lookAt: bob1, bounce: true, expr: { brow: -0.8, mouth: "grin", eyes: "dot" } }),
  run(D, 400, 425, 400, 640, { ease: "in", expr: { brow: -0.8, mouth: "grin", eyes: "dot" } }),
  jump(D, 425, 443, 640, 1140, { dur: 40, h: 100 }),
  // hit by the swing on bar 4: knocked back onto the start platform
  custom(443, 462, (c) => {
    const t = c.t;
    const hip: Vec = [865 - 395 * easeOut(t), lerp(880, TOP - 24, t * t) - 60 * 4 * t * (1 - t)];
    const lean = -1.1 * Math.sin(t * Math.PI * 0.9) - 0.2;
    const k = c.f * 0.6;
    return {
      hip,
      face: 1,
      lean,
      feet: [addv(hip, [50 + Math.sin(k) * 14, 70]), addv(hip, [80, 40 + Math.cos(k) * 14])],
      hands: handsFor("flail", hip, lean, 1, c.f),
      expr: { brow: 1, mouth: "shout", eyes: "x" },
      squash: t < 0.1 ? 0.85 : 1,
    };
  }),
  custom(462, 500, (c) => {
    const x = lerp(470, 410, easeOut(c.t));
    const p = sitPose(D, x, c.f, { eyes: "x", mouth: "o", brow: 1 });
    p.squash = 1 - 0.15 * Math.exp(-c.lf / 4);
    return p;
  }),
  custom(500, 640, (c) => {
    const dazed = c.f < 560;
    const p = sitPose(D, 410, c.f, dazed ? { eyes: c.f < 530 ? "x" : "dot", mouth: "o", brow: 1 } : { eyes: "focus", mouth: "flat", brow: -0.9 });
    p.look = dazed ? [Math.sin(c.f * 0.15), 0] : [1, -0.4];
    p.tilt = dazed ? Math.sin(c.f * 0.12) * 0.25 : -0.1;
    return p;
  }),
  custom(640, 680, (c) => {
    const a = sitPose(D, 410, c.f, { eyes: "focus", mouth: "flat", brow: -0.9 });
    const b = idle(D, 0, 1, 410, { expr: { brow: -0.8 } }).pose({ f: c.f, lf: 0, t: 0, dur: 1 });
    return mix(a, b, smooth(c.t));
  }),
  idle(D, 680, 700, 410, { expr: { brow: -0.8 } }),
  idle(D, 700, 985, 410, { lookAt: bob1, expr: { brow: -0.7, mouth: "flat", eyes: "focus" } }),
  idle(D, 985, 1000, 410, { lookAt: bob1, crouch: (c) => c.t * 0.55, arms: "ready", expr: { brow: -0.9, mouth: "flat" } }),
  run(D, 1000, 1018, 410, 640, { ease: "in" }),
  jump(D, 1018, 1052, 640, 1140, { h: 100 }),
  run(D, 1052, 1080, 1140, 1300, { ease: "out", land: true, expr: { mouth: "smile" } }),
  idle(D, 1080, 1400, 1300, { expr: { brow: -0.5, mouth: "smile" } }),
  run(D, 1400, 1520, 1300, 2130),
  jump(D, 1520, 1540, 2130, 2245, { h: 40 }),
  run(D, 1540, 1600, 2245, 2440, { ease: "out", land: true }),
  jump(D, 1600, 1620, 2440, 2500, { h: 22 }),
  run(D, 1620, 1689, 2500, 2950, { crouch: 0.12, ease: "out" }),
  // the board kicks: nearly falls
  custom(1689, 1745, (c) => {
    const x = 2950;
    const wob = Math.sin(c.lf * 0.32) * 0.45 * (1 - c.t * 0.5);
    const fb: Vec = [x - 16, groundAt(x - 16, c.f)];
    const ff: Vec = [x + 40 + Math.sin(c.lf * 0.4) * 16, groundAt(x + 30, c.f) - 34 - Math.cos(c.lf * 0.4) * 16];
    const hip: Vec = [x + wob * 30, fb[1] - STAND_H + 10];
    return {
      hip,
      face: 1,
      lean: wob,
      feet: [fb, ff],
      hands: handsFor("windmill", hip, wob, 1, c.f),
      expr: { brow: 1, mouth: "o", eyes: "wide" },
      squash: 1,
    };
  }),
  // plants both feet, bends knees, rides the tilt
  idle(D, 1745, 1900, 2950, {
    x: (c) => lerp(2950, 2990, smooth(c.t)),
    stance: 84,
    crouch: (c) => 0.62 + 0.1 * Math.sin(c.f * 0.2),
    shift: (c) => Math.sin(c.f * 0.22) * 8,
    arms: "out",
    land: true,
    expr: (c) => (c.f < 1770 ? { brow: 0.4, mouth: "grit", eyes: "wide" } : { brow: -0.9, mouth: "flat", eyes: "focus" }),
  }),
  run(D, 1900, 1960, 2990, 3080, { crouch: 0.15, ease: "out" }),
  idle(D, 1960, 2085, 3080, { expr: { brow: -0.6 } }),
  run(D, 2085, 2095, 3080, 3100, { ease: "in" }),
  jump(D, 2095, 2112, 3100, 3208, { h: 30 }),
  idle(D, 2112, 2740, 3208, {
    land: true,
    lookAt: pad,
    expr: (c) => (c.f > 2540 && c.f < 2600 ? { brow: -1, mouth: "smirk", eyes: "focus" } : { brow: -0.7, mouth: "flat", eyes: "focus" }),
  }),
  idle(D, 2740, 2790, 3208, { lookAt: pad, crouch: (c) => smooth(c.t) * 0.45, arms: "ready", expr: { brow: -1 } }),
  run(D, 2790, 2860, 3208, 3420, { ease: "in" }),
  run(D, 2860, 2900, 3420, 3560, { crouch: 1, expr: { brow: -1, mouth: "grit" } }),
  run(D, 2900, 2940, 3560, 3840),
  run(D, 2940, 3045, 3840, 4240, { crouch: 0.48, arms: "out", expr: { brow: -0.9, mouth: "flat" } }),
  jump(D, 3045, 3060, 4240, 4300, { h: 16 }),
  run(D, 3060, 3128, 4300, 4420, { ease: "out", land: true }),
  idle(D, 3128, 3142, 4420, { lookAt: pad, expr: { brow: -1, eyes: "focus" } }),
  idle(D, 3142, 3170, 4420, { lookAt: pad, crouch: (c) => smooth(c.t) * 0.85, arms: "ready", expr: { brow: -1, mouth: "grit" } }),
  jump(D, 3170, 3212, 4420, WHEEL.cx, { h: 120, y1: WHEEL.cy - WHEEL.r }),
  idle(D, 3212, 3262, WHEEL.cx, { land: true, stance: 48, expr: { brow: -0.4, mouth: "grit" } }),
  idle(D, 3262, 3470, WHEEL.cx, { arms: "up", bounce: true, expr: { brow: 0.3, mouth: "grin", eyes: "closed" } }),
  idle(D, 3470, 3600, WHEEL.cx, { arms: "pump", expr: { brow: -0.5, mouth: "smile", eyes: "focus" } }),
];

const T_ = "talent";
const talent: Seg[] = [
  idle(T_, 0, 226, 320, { crouch: 0.3, arms: "behindHead" }),
  run(T_, 226, 268, 320, 420, { ease: "out" }),
  idle(T_, 268, 334, 420, { arms: "behindHead", expr: { eyes: "closed" } }),
  run(T_, 334, 350, 420, 640),
  jump(T_, 350, 382, 640, 1140, { h: 90, expr: { mouth: "smirk" }, arms: "behindHead" }),
  run(T_, 382, 430, 1140, 1500, { land: true }),
  run(T_, 430, 500, 1500, 2130),
  jump(T_, 500, 516, 2130, 2245, { h: 30 }),
  run(T_, 516, 540, 2245, 2440),
  jump(T_, 540, 556, 2440, 2520, { h: 22 }),
  run(T_, 556, 590, 2520, 2600, { ease: "out" }),
  custom(590, 1320, (c) => {
    const p = sitPose(T_, 2600, c.f, { eyes: "closed", mouth: "smirk", brow: 0 });
    const sh = shoulderOf(p.hip, p.lean, 1);
    p.hands = [addv(sh, [-24, -50]), addv(sh, [-6, -58])];
    return p;
  }),
  run(T_, 1320, 1440, 2600, 3020, { arms: "behindHead", expr: { eyes: "closed" } }),
  tumble(T_, 1440, 1500, [3020, TOP - STAND_H], [3155, NET_Y - 20], { h: 300, spin: -5.2 }),
  inNet(T_, 1500, 3600, 3155, { face: -1 }),
];

const A_ = "anger";
const anger: Seg[] = [
  idle(A_, 0, 226, 260, { crouch: 0.35, arms: "fists" }),
  run(A_, 226, 268, 260, 380, { ease: "out" }),
  idle(A_, 268, 336, 380, { arms: "fists", bounce: true }),
  run(A_, 336, 358, 380, 640, { expr: { mouth: "shout" } }),
  jump(A_, 358, 392, 640, 1140, { h: 70, arms: "fists" }),
  run(A_, 392, 440, 1140, 1500, { land: true }),
  run(A_, 440, 520, 1500, 2130),
  jump(A_, 520, 536, 2130, 2245, { h: 30 }),
  run(A_, 536, 560, 2245, 2400, { ease: "out" }),
  idle(A_, 560, 1400, 2400, { arms: "fists", expr: (c) => ({ mouth: Math.sin(c.f * 0.05) > 0.6 ? "shout" : "grit" }) }),
  jump(A_, 1400, 1420, 2400, 2560, { h: 30 }),
  idle(A_, 1420, 1900, 2560, { stomp: true, stance: 50, arms: "fists", expr: (c) => ({ mouth: Math.sin(c.f * 0.2) > 0 ? "shout" : "grit" }) }),
  tumble(A_, 1900, 1945, [2560, TOP - STAND_H - 20], [2600, NET_Y - 20], { h: 90, spin: -2.2, face: 1 }),
  inNet(A_, 1945, 3600, 2600, { face: 1, expr: () => ({ eyes: "x", mouth: "grit" }) }),
];

const E_ = "ego";
const ego: Seg[] = [
  idle(E_, 0, 226, 200, { crouch: 0.2, arms: "hips" }),
  run(E_, 226, 268, 200, 240, { ease: "out" }),
  idle(E_, 268, 536, 240, { face: -1, arms: "wave" }),
  run(E_, 536, 572, 240, 640),
  jump(E_, 572, 606, 640, 1140, { h: 80, arms: "up" }),
  run(E_, 606, 660, 1140, 1500, { land: true }),
  run(E_, 660, 740, 1500, 2130),
  jump(E_, 740, 756, 2130, 2245, { h: 30 }),
  run(E_, 756, 786, 2245, 2440),
  jump(E_, 786, 800, 2440, 2520, { h: 22 }),
  run(E_, 800, 860, 2520, 3100),
  jump(E_, 860, 876, 3100, 3210, { h: 30 }),
  idle(E_, 876, 890, 3210, { land: true }),
  run(E_, 890, 950, 3210, 3750, { ease: "out" }),
  idle(E_, 950, 1994, 3750, { face: -1, arms: "flex", expr: { mouth: "grin" } }),
  // takes the lead and bows to the crowd (back to the wheel)
  idle(E_, 1994, 2150, 3750, {
    face: -1,
    lean: (c) => 1.15 * Math.sin(clamp(c.lf / 30, 0, 1) * Math.PI * 0.5) * (c.lf > 120 ? 1 - (c.lf - 120) / 36 : 1),
    crouch: 0.1,
    arms: "bow",
    expr: { eyes: "closed", mouth: "smirk", brow: -0.2 },
  }),
  idle(E_, 2150, 2470, 3750, { face: -1, arms: "kiss", expr: { eyes: "closed", mouth: "smile" } }),
  run(E_, 2470, 2510, 3750, 3835, { ease: "in", expr: { mouth: "grin" } }),
  run(E_, 2510, 2580, 3835, 4260, { expr: { mouth: "grin" } }),
  run(E_, 2580, 2612, 4260, 4425, { expr: { mouth: "grin" } }),
  jump(E_, 2612, 2658, 4425, WHEEL.cx, { h: 110, y1: WHEEL.cy - WHEEL.r, arms: "up", expr: { mouth: "grin" } }),
  // lands on the slick rim (the pad is underneath), gets carried off, drops into the net
  custom(2658, 2725, (c) => {
    const lf = c.lf;
    if (lf < 30) {
      const b = -Math.PI / 2 - (Math.PI / 110.77) * lf * 1.25;
      const sx = WHEEL.cx + Math.cos(b) * WHEEL.r;
      const sy = WHEEL.cy + Math.sin(b) * WHEEL.r;
      const lean = -0.5 - lf * 0.03;
      const hip: Vec = [sx + 10, sy - STAND_H + 30];
      return {
        hip,
        face: 1,
        lean,
        feet: [[sx - 40 + Math.sin(lf * 0.9) * 22, sy + 4], [sx + 34 - Math.sin(lf * 0.9) * 22, sy - 6]],
        hands: handsFor("windmill", hip, lean, 1, c.f),
        expr: { brow: 1, mouth: "o", eyes: "wide" },
        squash: lf < 6 ? 0.82 : 1,
      };
    }
    return tumble(E_, 2688, 2725, [WHEEL.cx - 120, WHEEL.cy - WHEEL.r - 10], [4462, NET_Y - 20], { h: 30, spin: -2.4 }).pose({ ...c, t: (c.f - 2688) / 37, lf: c.f - 2688 });
  }),
  inNet(E_, 2725, 3600, 4462, {
    face: 1,
    sitUp: [3368, 3392],
    expr: (c) => (c.f > 3380 ? { eyes: "wide", mouth: "o", brow: 1 } : { eyes: "x", mouth: "frown" }),
  }),
];

const L_ = "lust";
const heartAt = (f: number): Vec => [2160 + Math.sin(f * 0.05) * 18 + Math.max(0, f - 1150) * 0.9, 905 + Math.sin(f * 0.09) * 10 + Math.max(0, f - 1150) * 0.5 - Math.max(0, f - 1218) * 2.2];
export const HEART = { from: 1085, to: 1320, at: heartAt };
const lust: Seg[] = [
  idle(L_, 0, 226, 140, { crouch: 0.2 }),
  run(L_, 226, 268, 140, 190, { ease: "out" }),
  idle(L_, 268, 540, 190, { expr: { eyes: "closed", mouth: "smile" } }),
  run(L_, 540, 580, 190, 640),
  jump(L_, 580, 614, 640, 1140, { h: 80 }),
  run(L_, 614, 660, 1140, 1480, { ease: "out", land: true }),
  idle(L_, 660, 1075, 1480, { arms: "kiss" }),
  run(L_, 1075, 1150, 1480, 2080, { lookAt: heartAt, expr: (c) => ({ eyes: c.f > 1095 ? "heart" : "dot", mouth: "smile" }) }),
  idle(L_, 1150, 1180, 2080, {
    x: (c) => lerp(2080, 2128, c.t),
    lean: (c) => 0.2 + c.t * 0.35,
    reach: (c) => heartAt(c.f),
    lookAt: heartAt,
    expr: { eyes: "heart", mouth: "o", brow: 0.8 },
  }),
  tumble(L_, 1180, 1218, [2128, TOP - STAND_H], [2190, NET_Y - 20], { h: 20, spin: 1.2, expr: { eyes: "wide" } }),
  inNet(L_, 1218, 3600, 2190, { face: 1, expr: (c) => (c.f < 1300 ? { eyes: "x", mouth: "o" } : {}) }),
];

export const TRACKS: Record<CharId, Seg[]> = { discipline, talent, anger, ego, lust };
export const ORDER: CharId[] = ["lust", "anger", "talent", "ego", "discipline"];

export const poseAt = (id: CharId, f: number): Pose => {
  const segs = TRACKS[id];
  let s = segs.find((g) => f >= g.f0 && f < g.f1);
  if (!s) s = f < segs[0].f0 ? segs[0] : segs[segs.length - 1];
  const ff = clamp(f, s.f0, s.f1 - 1);
  const dur = s.f1 - s.f0;
  return s.pose({ f: ff, lf: ff - s.f0, t: dur <= 1 ? 1 : (ff - s.f0) / (dur - 1), dur });
};

export { LAND_F };
