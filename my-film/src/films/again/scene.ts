import { Easing, interpolate } from "remotion";
import { FLOOR, ROAD, clamp } from "./props";

/** AGAIN: 4500 frames = 2:30. Every number here is a GLOBAL frame unless it is called `l` (local to a segment). */
export const TOTAL = 4500;
export const TITLE_AT = 4140;

// world layout (one street, static stage)
export const SAVE_X = 260; // save-point lamp
export const SPAWN_X = 380;
export const BLOCK_X = 760;
export const HOLE_X = 1060;
export const LAMP2_X = 1340;
export const BOLT_LAMP = { x: 1420, y: 350 };
export const BENCH_X = 1660;

// segments
export const A1 = 0;
export const B1 = 150;
export const B2 = 480;
export const B3 = 560;
export const C1 = 690;
export const C2 = 900;
export const D = 1080;
export const E1 = 1680;
export const F1 = 2160;
export const F2 = 2560;
export const G1 = 2850;
export const H1 = 3600;

export const MONTAGE = [
  { n: 5, kind: "block" },
  { n: 9, kind: "hole" },
  { n: 14, kind: "bolt" },
  { n: 19, kind: "car" },
  { n: 23, kind: "block" },
  { n: 28, kind: "hole" },
  { n: 33, kind: "bolt" },
  { n: 40, kind: "car" },
] as const;
export const MSTEP = 75;

export type Pose = {
  show: boolean;
  x: number;
  y: number;
  sx: number;
  sy: number;
  rot: number;
  brow: number;
  mouth: number;
  look: number;
  armL: number;
  armR: number;
  walk: number; // 0 none, else stride speed
  char: boolean;
  clip: boolean;
  band: boolean;
};

export type PipPose = { show: boolean; sit: boolean; x: number; y: number; s: number; brow: number; mouth: number; look: number; armL: number; armR: number; walk: number };

export type Scene = {
  loop: number | string;
  loopAt: number;
  ember: Pose;
  pip: PipPose;
  ball: { show: boolean; x: number; y: number; flat: boolean; rot: number };
  blockY: number | null;
  blockShadow: number;
  holeOpen: number;
  lampLight: number;
  save: number;
  car: number | null;
  echo: { show: boolean; x: number; y: number; scale: number; opacity: number; armR: number };
  tags: { who: "ember" | "pip"; text: string; good: boolean; at: number }[];
  cam: { fx: number; fy: number; zoom: number };
  voidKind: null | "rewind" | "first" | "notyou";
  dawn: number;
};

// ---------- small helpers ----------
type Move = { t0: number; t1: number; x0: number; x1: number; y0?: number; y1?: number; kind: "walk" | "run" | "jump" | "hold"; h?: number };
type Mood = { t: number; brow?: number; mouth?: number; look?: number; armL?: number; armR?: number };

const fall = (l: number, from: number, to: number) => interpolate(l, [from, to], [-260, FLOOR], { ...clamp, easing: Easing.in(Easing.quad) });

const basePose = (x: number): Pose => ({ show: true, x, y: FLOOR, sx: 1, sy: 1, rot: 0, brow: 0, mouth: 0.1, look: 0.6, armL: 12, armR: 12, walk: 0, char: false, clip: false, band: true });

/** Position and squash from a list of moves. */
const moveEmber = (p: Pose, l: number, moves: Move[]) => {
  let cur = moves[0];
  for (const m of moves) if (l >= m.t0) cur = m;
  const t = cur.t1 > cur.t0 ? interpolate(l, [cur.t0, cur.t1], [0, 1], clamp) : 1;
  const y0 = cur.y0 ?? FLOOR;
  const y1 = cur.y1 ?? y0;
  p.x = cur.x0 + (cur.x1 - cur.x0) * t;
  p.y = y0 + (y1 - y0) * t;
  if (l < moves[0].t0) {
    p.x = moves[0].x0;
    p.y = moves[0].y0 ?? FLOOR;
  }
  if (cur.kind === "jump" && t < 1 && l >= cur.t0) {
    p.y -= Math.sin(t * Math.PI) * (cur.h ?? 260);
    p.sx = 0.92;
    p.sy = 1.1;
    p.armL = -60;
    p.armR = -60;
  }
  if ((cur.kind === "walk" || cur.kind === "run") && t < 1 && l >= cur.t0) p.walk = cur.kind === "run" ? 0.75 : 0.45;
  for (const m of moves) {
    if (m.kind !== "jump") continue;
    if (l >= m.t0 - 4 && l < m.t0) {
      p.sx = 1.15;
      p.sy = 0.82;
    }
    if (l >= m.t1 && l < m.t1 + 5) {
      p.sx = 1.12;
      p.sy = 0.86;
    }
  }
};

const mood = (p: Pose, l: number, moods: Mood[]) => {
  for (const m of moods) {
    if (l < m.t) break;
    if (m.brow !== undefined) p.brow = m.brow;
    if (m.mouth !== undefined) p.mouth = m.mouth;
    if (m.look !== undefined) p.look = m.look;
    if (m.armL !== undefined) p.armL = m.armL;
    if (m.armR !== undefined) p.armR = m.armR;
  }
};

const LOOKUP = { brow: 1, mouth: -0.7, look: -1, armL: -50, armR: -50 };
const SHOCK = { brow: 1, mouth: -0.7 };

/** Pip on the bench, then the ball falls and she follows it into the road. `drop` = local frame the ball falls. */
const pipAndBall = (l: number, drop: number) => {
  const pip: PipPose = { show: true, sit: true, x: BENCH_X - 40, y: FLOOR - 70, s: 0.62, brow: -0.2, mouth: 0.6, look: 0.2, armL: 20, armR: 20, walk: 0 };
  const ball = { show: true, x: BENCH_X + 40, y: FLOOR - 112, flat: false, rot: 0 };
  const b = l - drop;
  if (b >= 0) {
    // ball: drops to the sidewalk, bounces, rolls into the road and stops at x 1530
    const t = Math.min(1, b / 40);
    ball.x = BENCH_X + 40 - (BENCH_X + 40 - 1530) * t;
    const dropY = interpolate(b, [0, 8, 14, 18], [FLOOR - 112, FLOOR, FLOOR - 30, FLOOR], clamp);
    ball.y = b < 18 ? dropY : interpolate(b, [18, 34, 40], [FLOOR, ROAD - 10, ROAD], clamp);
    ball.rot = -b * 12 * (1 - t * 0.6);
    pip.look = -0.6;
    pip.mouth = 0;
    pip.brow = 0.5;
  }
  if (b >= 40) {
    pip.sit = false;
    pip.y = FLOOR;
    pip.x = interpolate(b, [40, 48, 70], [BENCH_X - 40, BENCH_X - 60, 1590], clamp);
    pip.walk = b >= 48 && b < 70 ? 0.5 : 0;
    pip.mouth = 0.4;
  }
  if (b >= 70) {
    pip.x = interpolate(b, [70, 82], [1590, 1555], clamp);
    pip.y = interpolate(b, [70, 82], [FLOOR, ROAD], { ...clamp, easing: Easing.in(Easing.quad) }) - Math.sin(interpolate(b, [70, 82], [0, Math.PI], clamp)) * 60;
    pip.s = interpolate(b, [70, 82], [0.62, 0.68], clamp);
  }
  if (b >= 82) {
    pip.armL = -10;
    pip.armR = 80; // reaching down for the ball
    pip.look = 0.4;
    pip.mouth = 0.6;
    pip.brow = -0.2;
  }
  return { pip, ball };
};

const carX = (l: number, start: number) => (l >= start ? 2400 - 45 * (l - start) : null);

// ---------- the film ----------
export const getScene = (frame: number): Scene => {
  const s: Scene = {
    loop: 1,
    loopAt: B1,
    ember: basePose(SPAWN_X),
    pip: { show: true, sit: true, x: BENCH_X - 40, y: FLOOR - 70, s: 0.62, brow: -0.2, mouth: 0.5, look: 0.2, armL: 20, armR: 20, walk: 0 },
    ball: { show: true, x: BENCH_X + 40, y: FLOOR - 112, flat: false, rot: 0 },
    blockY: null,
    blockShadow: 0,
    holeOpen: 0,
    lampLight: 1,
    save: 0,
    car: null,
    echo: { show: false, x: 160, y: FLOOR, scale: 0.7, opacity: 1, armR: 14 },
    tags: [],
    cam: { fx: 960, fy: 560, zoom: 1 },
    voidKind: null,
    dawn: 0,
  };
  const e = s.ember;
  const saveFlash = (l: number) => Math.max(0, 1 - l / 20);

  // ===== A1 cold open: 3 deaths, then rewind to LOOP 1 =====
  if (frame < B1) {
    e.band = true;
    const k = Math.floor(frame / 30);
    const l = frame % 30;
    s.loop = 45 + Math.min(k, 2);
    s.loopAt = k * 30;
    if (frame >= 90) {
      s.voidKind = "rewind";
      s.loop = 1;
      s.loopAt = 90;
      e.show = false;
      return s;
    }
    if (k === 0) {
      e.x = BLOCK_X;
      mood(e, l, [{ t: 0, ...LOOKUP }]);
      s.blockY = fall(l, 2, 14);
      s.blockShadow = interpolate(l, [0, 14], [0.2, 1], clamp);
      e.show = l < 14;
      s.cam = { fx: 900, fy: 560, zoom: 1.1 };
    } else if (k === 1) {
      e.x = HOLE_X;
      s.holeOpen = interpolate(l, [2, 6], [0, 1], clamp);
      e.clip = true;
      e.y = FLOOR + interpolate(l, [7, 20], [0, 380], { ...clamp, easing: Easing.in(Easing.quad) });
      if (l > 5) Object.assign(e, SHOCK, { armL: -70, armR: -70, sy: 1.1 });
      s.cam = { fx: 1060, fy: 560, zoom: 1.15 };
    } else {
      e.x = LAMP2_X - 80;
      e.char = l >= 10;
      if (l >= 10) Object.assign(e, SHOCK, { armL: -60, armR: -60 });
      s.lampLight = l >= 10 ? 0.15 : 1;
      s.cam = { fx: 1260, fy: 560, zoom: 1.12 };
    }
    return s;
  }

  // ===== B1 loop 1: calm walk, first death =====
  if (frame < B2) {
    const l = frame - B1;
    e.band = false;
    s.loop = 1;
    s.loopAt = B1;
    moveEmber(e, l, [{ t0: 10, t1: 255, x0: SPAWN_X, x1: BLOCK_X, kind: "walk" }]);
    mood(e, l, [{ t: 0, brow: -0.2, mouth: 0.4, look: 0.6 }, { t: 120, look: 1 }, { t: 180, look: 0.6 }, { t: 262, ...LOOKUP }]);
    s.blockShadow = interpolate(l, [250, 270], [0.1, 1], clamp);
    s.blockY = l >= 255 ? fall(l, 255, 270) : null;
    e.show = l < 270;
    s.cam = { fx: 960, fy: 560, zoom: interpolate(l, [0, 250], [1, 1.06], clamp) };
    return s;
  }

  // ===== B2 void: Echo appears for the first time =====
  if (frame < B3) {
    s.voidKind = "first";
    s.loop = 1;
    e.show = false;
    return s;
  }

  // ===== B3 wake, loop 2 starts =====
  if (frame < C1) {
    const l = frame - B3;
    s.loop = 2;
    s.loopAt = B3;
    s.save = saveFlash(l);
    e.x = SPAWN_X;
    mood(e, l, [{ t: 0, brow: 1, mouth: -0.7, look: 0.2, armL: -80, armR: -80 }, { t: 40, armL: 40, armR: 40, look: 0 }, { t: 90, brow: 0.6, mouth: -0.3, look: 1, armL: 14, armR: 14 }]);
    s.echo = { show: l > 30, x: 120, y: FLOOR, scale: 0.6, opacity: interpolate(l, [30, 60], [0, 0.85], clamp), armR: 14 };
    s.cam = { fx: SPAWN_X + 100, fy: 520, zoom: interpolate(l, [0, 130], [1.35, 1.25], clamp) };
    return s;
  }

  // ===== C1 loop 2: dodges the block, falls in the manhole =====
  if (frame < C2) {
    const l = frame - C1;
    s.loop = 2;
    s.loopAt = B3;
    moveEmber(e, l, [
      { t0: 0, t1: 95, x0: SPAWN_X, x1: 620, kind: "walk" },
      { t0: 100, t1: 112, x0: 620, x1: 560, kind: "walk" },
      { t0: 150, t1: 172, x0: 560, x1: 900, kind: "jump", h: 330 },
      { t0: 176, t1: 198, x0: 900, x1: HOLE_X, kind: "walk" },
    ]);
    mood(e, l, [{ t: 0, brow: 0.5, mouth: -0.2, look: 0.6 }, { t: 96, ...LOOKUP }, { t: 122, brow: -0.4, mouth: 0.9, look: 0.6, armL: 14, armR: -120 }, { t: 145, armR: 12 }, { t: 198, ...SHOCK, armL: -70, armR: -70 }]);
    s.blockShadow = interpolate(l, [95, 120], [0.1, 1], clamp);
    s.blockY = l >= 105 ? fall(l, 105, 120) : null;
    s.holeOpen = interpolate(l, [194, 198], [0, 1], clamp);
    if (l >= 198) {
      e.clip = true;
      e.x = HOLE_X;
      e.y = FLOOR + interpolate(l, [200, 210], [0, 380], { ...clamp, easing: Easing.in(Easing.quad) });
    }
    s.echo = { show: true, x: 120, y: FLOOR, scale: 0.65, opacity: 0.85, armR: 14 };
    return s;
  }

  // ===== C2 loop 3: dodges block and hole, lightning =====
  if (frame < D) {
    const l = frame - C2;
    s.loop = 3;
    s.loopAt = C2;
    s.save = saveFlash(l);
    moveEmber(e, l, [
      { t0: 8, t1: 48, x0: SPAWN_X, x1: 620, kind: "run" },
      { t0: 60, t1: 80, x0: 620, x1: 900, kind: "jump", h: 330 },
      { t0: 82, t1: 90, x0: 900, x1: 970, kind: "run" },
      { t0: 92, t1: 108, x0: 970, x1: 1180, kind: "jump", h: 220 },
    ]);
    mood(e, l, [{ t: 0, brow: -0.5, mouth: -0.1 }, { t: 112, brow: -0.3, mouth: 1, look: 0.6, armL: -130, armR: -130 }, { t: 135, look: -1, brow: 0.8, mouth: -0.4 }, { t: 140, ...SHOCK, armL: -60, armR: -60 }]);
    e.char = l >= 140;
    s.blockY = l >= 40 ? fall(l, 40, 55) : null;
    s.blockShadow = interpolate(l, [38, 55], [0.1, 1], clamp);
    s.holeOpen = interpolate(l, [84, 88], [0, 1], clamp);
    s.echo = { show: true, x: 120, y: FLOOR, scale: interpolate(l, [140, 170], [0.65, 0.8], clamp), opacity: 0.9, armR: 14 };
    if (l > 150) s.cam = { fx: 900, fy: 560, zoom: 1 };
    return s;
  }

  // ===== D montage: loops 5..40 =====
  if (frame < E1) {
    const k = Math.floor((frame - D) / MSTEP);
    const l = (frame - D) % MSTEP;
    const m = MONTAGE[k];
    s.loop = m.n;
    s.loopAt = D + k * MSTEP;
    s.save = saveFlash(l * 2);
    const tired = k / (MONTAGE.length - 1);
    mood(e, l, [{ t: 0, brow: -0.4 + tired * 0.9, mouth: -0.3 }]);
    s.echo = { show: true, x: 0, y: FLOOR, scale: 0.85 + tired * 0.45, opacity: 0.95, armR: 14 };
    if (m.kind === "block") {
      moveEmber(e, l, [{ t0: 4, t1: 40, x0: 560, x1: BLOCK_X, kind: "run" }]);
      mood(e, l, [{ t: 38, ...LOOKUP }]);
      s.blockY = l >= 30 ? fall(l, 30, 44) : null;
      s.blockShadow = interpolate(l, [28, 44], [0.1, 1], clamp);
      e.show = l < 44;
      s.echo.x = BLOCK_X - 460;
      s.cam = { fx: BLOCK_X - 60, fy: 540, zoom: 1.2 };
    } else if (m.kind === "hole") {
      moveEmber(e, l, [{ t0: 4, t1: 34, x0: 860, x1: HOLE_X, kind: "run" }]);
      s.holeOpen = interpolate(l, [30, 34], [0, 1], clamp);
      if (l >= 34) {
        Object.assign(e, SHOCK, { armL: -70, armR: -70 });
        e.clip = true;
        e.x = HOLE_X;
        e.y = FLOOR + interpolate(l, [36, 48], [0, 380], { ...clamp, easing: Easing.in(Easing.quad) });
      }
      s.echo.x = HOLE_X - 460;
      s.cam = { fx: HOLE_X - 60, fy: 540, zoom: 1.2 };
    } else if (m.kind === "bolt") {
      moveEmber(e, l, [{ t0: 4, t1: 28, x0: 1060, x1: 1260, kind: "run" }]);
      mood(e, l, [{ t: 30, look: -1, brow: 0.9, mouth: -0.4 }, { t: 40, ...SHOCK, armL: -60, armR: -60 }]);
      e.char = l >= 40;
      s.lampLight = l >= 40 ? 0.15 : 1;
      s.echo.x = 1260 - 460;
      s.cam = { fx: 1200, fy: 540, zoom: 1.2 };
    } else {
      // car: hops into the road to get round the block... and the car comes
      moveEmber(e, l, [{ t0: 4, t1: 20, x0: 1150, x1: 1230, y0: FLOOR, y1: ROAD, kind: "jump", h: 60 }]);
      mood(e, l, [{ t: 24, look: 1, brow: 0.9, mouth: -0.4 }, { t: 32, ...SHOCK, armL: -60, armR: -60 }]);
      s.car = carX(l, 22) !== null ? 2400 - 70 * (l - 22) : null;
      e.show = l < 38;
      s.echo.x = 1230 - 460;
      s.cam = { fx: 1300, fy: 600, zoom: 1.15 };
    }
    return s;
  }

  // ===== E1 low point: LOOP 47, kneeling =====
  if (frame < F1) {
    const l = frame - E1;
    s.loop = 47;
    s.loopAt = E1;
    s.save = saveFlash(l);
    e.x = SPAWN_X + 40;
    const kneel = interpolate(l, [10, 40], [0, 1], clamp) * (1 - interpolate(l, [400, 440], [0, 1], clamp));
    e.y = FLOOR + 70 * kneel;
    e.sy = 1 - 0.12 * kneel;
    mood(e, l, [{ t: 0, brow: 0.9, mouth: -0.6, look: 0, armL: 30, armR: 30 }, { t: 290, brow: 1, mouth: -0.8, look: 0.6 }, { t: 400, brow: -0.6, mouth: -0.2, look: 1, armL: 14, armR: 14 }]);
    s.echo = { show: true, x: 110, y: FLOOR, scale: interpolate(l, [0, 300], [1.3, 1.45], clamp), opacity: 1 - interpolate(l, [420, 470], [0, 0.6], clamp), armR: 40 };
    s.cam = { fx: SPAWN_X, fy: 520, zoom: interpolate(l, [0, 400], [1.05, 1.3], { ...clamp, easing: Easing.inOut(Easing.quad) }) };
    return s;
  }

  // ===== F1 loop 48: dodges everything, then Pip and the car =====
  if (frame < F2) {
    const l = frame - F1;
    s.loop = 48;
    s.loopAt = F1;
    s.save = saveFlash(l);
    moveEmber(e, l, [
      { t0: 40, t1: 100, x0: SPAWN_X, x1: 620, kind: "walk" },
      { t0: 118, t1: 140, x0: 620, x1: 900, kind: "jump", h: 330 },
      { t0: 146, t1: 168, x0: 900, x1: 990, kind: "walk" },
      { t0: 172, t1: 190, x0: 990, x1: 1160, kind: "jump", h: 220 },
      { t0: 340, t1: 385, x0: 1160, x1: 1420, kind: "run" },
    ]);
    mood(e, l, [
      { t: 0, brow: -0.6, mouth: -0.1 },
      { t: 100, look: -1 },
      { t: 112, look: 0.6 },
      { t: 200, brow: 0.6, mouth: -0.3, look: 1 },
      { t: 222, brow: -0.3, mouth: 0.9, look: -0.2, armL: 14, armR: -120 },
      { t: 278, brow: 0.8, mouth: -0.5, look: -1, armL: 20, armR: 20 },
      { t: 292, look: 1, brow: 1, mouth: -0.7 },
      { t: 340, armL: -40, armR: -40 },
    ]);
    s.blockY = l >= 98 ? fall(l, 98, 112) : null;
    s.blockShadow = interpolate(l, [96, 112], [0.1, 1], clamp);
    s.holeOpen = interpolate(l, [160, 165], [0, 1], clamp);
    s.lampLight = l >= 205 ? 0.15 : 1;
    const pb = pipAndBall(l, 200);
    s.pip = pb.pip;
    s.ball = pb.ball;
    s.car = carX(l, 366);
    if (s.car !== null && s.car < 1560) s.ball.flat = true;
    if (l >= 214 && l < 278) s.tags.push({ who: "ember", text: "SAFE", good: true, at: 214 });
    if (l >= 290) s.tags.push({ who: "pip", text: `0:0${Math.max(0, Math.ceil((385 - l) / 30))}`, good: false, at: 290 + Math.floor((l - 290) / 30) * 30 });
    const rise = interpolate(l, [262, 280], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
    s.echo = { show: rise > 0, x: 990, y: FLOOR + (1 - rise) * 700, scale: 1.3, opacity: 1, armR: l >= 282 ? -95 : 30 };
    if (l < 214) s.cam = { fx: 960, fy: 560, zoom: 1 };
    else if (l < 290) s.cam = { fx: 1120, fy: 520, zoom: interpolate(l, [214, 280], [1.05, 1.3], clamp) };
    else if (l < 330) s.cam = { fx: 1620, fy: 820, zoom: 2.1 }; // hard cut: Pip in the road, 0:03
    else s.cam = { fx: 1300, fy: 600, zoom: 1.05 };
    return s;
  }

  // ===== F2 void: it was never about him =====
  if (frame < G1) {
    s.voidKind = "notyou";
    s.loop = 48;
    e.show = false;
    return s;
  }

  // ===== G1 loop 49: the save run =====
  if (frame < H1) {
    const l = frame - G1;
    s.loop = 49;
    s.loopAt = G1;
    s.save = saveFlash(l);
    const moves: Move[] = [
      { t0: 50, t1: 108, x0: SPAWN_X, x1: 620, kind: "run" },
      { t0: 130, t1: 152, x0: 620, x1: 900, kind: "jump", h: 330 },
      { t0: 152, t1: 172, x0: 900, x1: 990, kind: "run" },
      { t0: 175, t1: 192, x0: 990, x1: 1150, kind: "jump", h: 220 },
      { t0: 192, t1: 200, x0: 1150, x1: 1200, kind: "run" },
      { t0: 222, t1: 262, x0: 1200, x1: 1420, kind: "run" },
      { t0: 330, t1: 350, x0: 1420, x1: 1490, kind: "run" },
      { t0: 352, t1: 366, x0: 1490, x1: 1530, y0: FLOOR, y1: ROAD, kind: "jump", h: 60 },
      { t0: 366, t1: 374, x0: 1530, x1: 1530, y0: ROAD, kind: "hold" },
      { t0: 374, t1: 390, x0: 1530, x1: 1430, y0: ROAD, y1: FLOOR, kind: "jump", h: 140 },
    ];
    moveEmber(e, l, moves);
    mood(e, l, [
      { t: 0, brow: -0.6, mouth: -0.2, look: 1 },
      { t: 110, look: -1 },
      { t: 126, look: 0.8 },
      { t: 200, look: -0.8, brow: 0.2 },
      { t: 216, look: 0.8, brow: -0.6 },
      { t: 300, look: 1, brow: 0.6, mouth: -0.5 },
      { t: 330, mouth: 0.6, brow: 0.9, armL: -40, armR: -110 }, // "Hey! Look out!"
      { t: 366, armR: 30, armL: 30 },
      { t: 392, brow: -0.2, mouth: 0.6, look: 0.8, armL: 14, armR: 30 },
      { t: 470, brow: -0.4, mouth: 0.9, look: 0.8 },
      { t: 640, look: -0.6, mouth: 0.7, brow: 0 },
    ]);
    s.blockY = l >= 110 ? fall(l, 110, 125) : null;
    s.blockShadow = interpolate(l, [108, 125], [0.1, 1], clamp);
    s.holeOpen = interpolate(l, [160, 165], [0, 1], clamp);
    s.lampLight = l >= 215 ? 0.15 : 1;
    const pb = pipAndBall(l, 230);
    s.pip = pb.pip;
    s.ball = pb.ball;
    // rescue: Ember grabs Pip and carries her back up
    if (l >= 366 && l < 420) {
      s.pip.x = e.x + 70;
      s.pip.y = e.y - 70;
      s.pip.sit = false;
      s.pip.s = 0.62;
      s.pip.walk = 0;
      s.pip.armL = -60;
      s.pip.armR = -60;
      s.pip.brow = 1;
      s.pip.mouth = -0.6;
      s.pip.look = 1;
    }
    if (l >= 420) {
      s.pip.sit = false;
      s.pip.x = interpolate(l, [420, 434], [1500, 1590], clamp);
      s.pip.y = FLOOR;
      s.pip.s = 0.62;
      s.pip.walk = 0;
      s.pip.armL = 14;
      s.pip.armR = l >= 450 && l < 520 ? -150 : 14; // waves while saying thank you
      s.pip.brow = -0.3;
      s.pip.mouth = 0.9;
      s.pip.look = -1;
    }
    s.car = carX(l, 372);
    if (s.car !== null && s.car < 1560) s.ball.flat = true;
    if (l >= 10 && l < 400) s.tags.push({ who: "pip", text: l >= 391 ? "0:00" : `0:${String(Math.max(0, Math.ceil((391 - l) / 30))).padStart(2, "0")}`, good: false, at: 10 + Math.floor((l - 10) / 30) * 30 });
    if (l >= 400 && l < 600) {
      s.tags.push({ who: "pip", text: "SAFE", good: true, at: 400 });
      s.tags.push({ who: "ember", text: "SAFE", good: true, at: 404 });
    }
    // Echo behind, shrinks and fades after the rescue
    const fade = interpolate(l, [480, 570], [1, 0], clamp);
    const back = interpolate(l, [400, 415], [0, 1], clamp);
    s.echo = { show: fade > 0, x: l < 400 ? 160 : 1240, y: FLOOR, scale: 1.3 * (0.35 + 0.65 * fade), opacity: fade * (l < 400 ? 1 : back), armR: 30 };
    s.dawn = interpolate(l, [600, 750], [0, 0.35], clamp);
    if (l < 340) s.cam = { fx: 960, fy: 560, zoom: 1 };
    else if (l < 400) s.cam = { fx: 1480, fy: 700, zoom: 1.3 };
    else s.cam = { fx: 1440, fy: 600, zoom: interpolate(l, [400, 700], [1.2, 1.35], clamp) };
    return s;
  }

  // ===== H1 dawn: they walk off together =====
  {
    const l = frame - H1;
    s.loop = "MORNING";
    s.loopAt = H1;
    s.dawn = interpolate(l, [0, 240], [0.35, 1], clamp);
    s.lampLight = 0.4;
    s.blockY = FLOOR;
    s.holeOpen = 1;
    s.ball = { show: true, x: 1300, y: FLOOR + 160, flat: true, rot: 0 };
    s.ball.show = false;
    const walkStart = 170;
    moveEmber(e, l, [{ t0: walkStart, t1: 520, x0: 1430, x1: 2300, kind: "walk" }]);
    mood(e, l, [{ t: 0, brow: -0.3, mouth: 0.8, look: 0.8 }]);
    s.pip = { show: true, sit: false, x: 1590 + interpolate(l, [walkStart, 520], [0, 870], clamp), y: FLOOR, s: 0.62, brow: -0.3, mouth: 0.9, look: -0.4, armL: 14, armR: -40, walk: l >= walkStart && l < 520 ? 0.5 : 0 };
    s.cam = { fx: interpolate(l, [0, 520], [1440, 1200], clamp), fy: 560, zoom: interpolate(l, [0, 520], [1.35, 1], { ...clamp, easing: Easing.inOut(Easing.quad) }) };
    return s;
  }
};
