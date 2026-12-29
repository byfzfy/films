import { Easing, interpolate, spring } from "remotion";
import { DOUBT, HIT_EDGE, HIT_LOW, HITS, PHASE, PLANT_AT, PLANT_TORCH_X, SCROLL, SPAWN_TORCH_X, TOWER_X, dayAt, dayChangedAt, lerpKeys, shotAt, speedAt } from "./timeline";
import { rnd } from "./art";

export type Atmo = "night" | "dawn" | "dusk" | "storm" | "far";
export type Weather = "none" | "rain" | "snow";
export type Cam = { cx: number; cy: number; ox: number; oy: number; zoom: number };

const FLOOR = 800;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ci = (f: number, i: number[], o: number[], easing?: (t: number) => number) => interpolate(f, i, o, { ...clamp, easing });

/** Camera that grows toward a point and keeps that point fixed on screen (slow push-in). */
const push = (f: number, from: number, to: number, z0: number, z1: number, fx = 900, fy = 620): Cam => ({ cx: fx, cy: fy, ox: fx, oy: fy, zoom: ci(f, [from, to], [z0, z1]) });
/** Hard cut close-up: the focus point lands in the middle of the screen. */
const close = (cx: number, cy: number, zoom: number): Cam => ({ cx, cy, ox: 960, oy: 540, zoom });
const WIDE: Cam = { cx: 960, cy: 540, ox: 960, oy: 540, zoom: 1 };

/** Everything the picture needs at one frame, as plain numbers. */
export const getState = (frame: number) => {
  const sh = shotAt(frame);
  const id = sh.id;
  const l = frame - sh.from;
  const speed = speedAt(frame);
  const scroll = SCROLL[frame];
  const phase = PHASE[frame];
  const walk = Math.min(1, speed / 2);
  const sw = Math.sin(phase);

  let atmo: Atmo = "night";
  let weather: Weather = "none";
  let wAmt = 1;
  let snow = false;
  let cam: Cam = WIDE;
  const ex = 900;
  let brow = -0.3;
  let mouth = 0;
  let look = 0.6;
  let lean = 0;
  let sy = 1;
  let sx = 1;
  let armOverride: number | null = null;
  let moon: { x: number; y: number; s: number } | null = { x: 1500, y: 250, s: 1 };
  let sun: { x: number; y: number; r: number } | null = null;
  let glitch = 0;
  let rise = 0;
  let towersLeft = 0;
  let farGround = false;
  let echoDx = 0;
  let lunge = 0;

  // ---- calm story, shot by shot ----
  if (id === "A1") {
    brow = 0.2;
    mouth = 0.1;
    look = 0.8;
  } else if (id === "A2") {
    brow = -0.4;
  } else if (id === "A3") {
    cam = push(frame, 330, 510, 1, 1.08);
    brow = 0.1;
  } else if (id === "A4a") {
    cam = close(900, 770, 3.2);
  } else if (id === "A4b") {
    atmo = "dawn";
    moon = null;
    sun = { x: 1400, y: ci(l, [0, 30], [900, 740]), r: 56 };
  } else if (id === "A4c") {
    atmo = "dawn";
    moon = null;
    sun = { x: 1400, y: 720, r: 56 };
    cam = close(900, 560, 1.8);
    brow = -0.5;
  } else if (id === "B1") {
    atmo = "dawn";
    moon = null;
    sun = { x: 1400, y: ci(l, [0, 240], [790, 700]), r: 56 };
    brow = -0.2;
    mouth = 0.2;
  } else if (id === "B2a") {
    weather = "rain";
    brow = 0.3;
  } else if (id === "B2b") {
    atmo = "dawn";
    moon = null;
    weather = "snow";
    snow = true;
    brow = 0.4;
  } else if (id === "B2c") {
    atmo = "dusk";
    moon = null;
    sun = { x: 500, y: 770, r: 56 };
  } else if (id === "B3") {
    brow = 0.2;
  } else if (id === "B4") {
    atmo = "dusk";
    moon = null;
    sun = { x: 1500, y: 790, r: 56 };
    brow = 0.3;
    mouth = 0.4;
  } else if (id === "C1a") {
    cam = close(860, 480, 3);
    brow = 0.7;
    mouth = -0.5;
  } else if (id === "C1b") {
    cam = close(800, 650, 3);
    brow = 0.6;
  } else if (id === "C1c") {
    moon = { x: 1380, y: 300, s: 2.2 };
    brow = 0.6;
  } else if (id === "C2") {
    cam = push(frame, 1440, 1680, 1, 1.1);
    brow = ci(frame, [1440, 1560], [0.4, 0.9]);
    mouth = -0.6;
    lean = 5;
    look = 0.2;
  } else if (id === "C3") {
    atmo = "storm";
    moon = null;
    weather = "rain";
    brow = 1;
    mouth = -0.8;
    look = 0.2;
    const stumble = ci(frame, [1680, 1730], [0, 1]);
    lean = 6 * stumble + Math.sin(frame * 0.5) * 2 * stumble;
    const knees = ci(frame, [1730, 1762], [0, 1], Easing.in(Easing.quad));
    sy = 1 - 0.22 * knees;
    lean += 12 * knees;
    const fall = ci(frame, [1762, 1778], [0, 1], Easing.in(Easing.cubic));
    lean += 62 * fall;
    sy += 0.1 * fall;
    if (frame >= 1778) lean = 80 + Math.sin(frame * 0.9) * 1.5;
    armOverride = frame >= 1740 ? 40 : null;
    cam = frame >= HIT_LOW ? close(960, 600, 1) : WIDE;
  } else if (id === "C4") {
    atmo = frame < 1960 ? "storm" : "night";
    moon = frame < 1960 ? null : { x: 1500, y: 250, s: 1 };
    weather = "rain";
    wAmt = ci(frame, [1830, 1950], [1, 0]);
    if (wAmt <= 0) weather = "none";
    const up = frame < 1885 ? 0 : spring({ frame: frame - 1885, fps: 30, config: { damping: 13, stiffness: 55 } });
    lean = 80 * (1 - Math.min(1.08, up));
    if (frame < 1885) lean = 80 + Math.sin(frame * 0.5) * 1.5;
    sy = frame < 1885 ? 0.92 : 1 - 0.08 * Math.max(0, 1 - up * 1.2);
    brow = frame < 1930 ? 1 : -0.6;
    mouth = frame < 1930 ? -0.7 : 0.3;
    look = 0.7;
    armOverride = frame < 1930 ? 30 : null;
  } else if (id === "D1a") {
    atmo = "dusk";
    moon = null;
    sun = { x: 500, y: 780, r: 56 };
  } else if (id === "D1b") {
    weather = "snow";
    snow = true;
  } else if (id === "D1c") {
    atmo = "dawn";
    moon = null;
    sun = { x: 1400, y: ci(l, [0, 30], [800, 720]), r: 56 };
  } else if (id === "D2") {
    atmo = "dusk";
    moon = null;
    sun = { x: 1500, y: 800, r: 56 };
    brow = 0;
    mouth = 0.1;
  } else if (id === "D3") {
    moon = { x: 1500, y: 250, s: 1 };
    glitch = ci(frame, [2400, 2640], [0.04, 0.25]);
    brow = 0.5;
  } else if (id === "D4") {
    glitch = ci(frame, [2640, 2760], [0.3, 1]);
    rise = ci(frame, [2640, 2880], [0.3, 1]);
    brow = 0.8;
    mouth = -0.4;
    cam = { ...WIDE, ox: 960 + Math.round(rnd(frame) * 6 - 3), oy: 540 + Math.round(rnd(frame + 9) * 6 - 3) };
  } else if (id === "E1") {
    atmo = "far";
    glitch = 0.5;
    rise = 1;
    cam = close(780, 380, ci(frame, [2760, 2880], [1.8, 1.9]));
    echoDx = 170;
    brow = ci(frame, [2760, 2830, 2880], [0.9, 0.9, -0.5]);
    mouth = ci(frame, [2760, 2880], [-0.6, -0.1]);
    look = 0.8;
  } else if (id === "E2") {
    atmo = "far";
    glitch = 0.55;
    rise = 1;
    brow = -0.2;
  } else if (id === "E3") {
    atmo = "far";
    rise = 1;
    brow = -0.8;
    mouth = -0.3;
    if (frame < HIT_EDGE) {
      glitch = ci(frame, [3000, 3090], [0.55, 1]);
      lunge = ci(frame, [3084, 3090], [0, 1]) * 40;
      echoDx = ci(frame, [3082, 3089], [0, 210]);
      sx = 1 + 0.12 * ci(frame, [3084, 3090], [0, 1]);
      sy = 1 - 0.1 * ci(frame, [3084, 3090], [0, 1]);
    } else {
      glitch = ci(frame, [3090, 3120], [1, 0.25]);
      lunge = 40 * Math.exp(-(frame - HIT_EDGE) / 6);
      sx = 1 + 0.1 * Math.exp(-(frame - HIT_EDGE) / 5);
      sy = 1 - 0.08 * Math.exp(-(frame - HIT_EDGE) / 5);
      towersLeft = ci(frame, [3090, 3150], [0, 1]);
      farGround = true;
    }
  } else {
    // E4, F1..F4: inside the Far Lands, sunrise in the gap
    atmo = "far";
    rise = 1;
    towersLeft = 1;
    farGround = true;
    glitch = id === "E4" ? ci(frame, [3120, 3300], [0.25, 0.1]) : 0.08;
    brow = 0.4;
    mouth = 0.5;
    look = 0.9;
    moon = null;
    const t = ci(frame, [3120, 3800], [0, 1]);
    sun = { x: 810, y: 620 - 230 * t, r: 56 };
    if (id === "F1") cam = push(frame, 3300, 3540, 1, 1.08, 900, 620);
    else if (id === "F2") cam = push(frame, 3540, 3600, 1.25, 1, 700, 620);
    else if (id === "F3") {
      cam = push(frame, 3780, 4020, 1, 1.1, 900, 620);
      brow = 0.1;
    } else if (id === "F4") {
      cam = close(900, 500, 3.6);
      brow = 0.3;
      mouth = 0.2;
    }
  }

  const trees = frame < 2760;

  // ---- Ember's pose ----
  const walking = armOverride === null && lean < 20;
  const stride = walking ? walk : 0;
  const armL = armOverride ?? 8 + (stride ? 6 - 26 * sw * stride : 0);
  const armR = armOverride ?? 8 + (stride ? 6 + 26 * sw * stride : 0);
  const legSpread = 30 + 15 * sw * stride;
  const bob = -Math.abs(sw) * 8 * stride;

  // ---- Echo (the doubt) ----
  let echoScale = 0;
  if (frame >= 345 && frame < HIT_EDGE) {
    echoScale = frame < 420 ? 0.6 * spring({ frame: frame - 345, fps: 30, config: { damping: 12, stiffness: 70 } }) : lerpKeys(frame, DOUBT);
    echoScale = Math.min(1.4, echoScale);
  }
  const lowKick = lerpKeys(frame, [[1760, 0], [1772, 180], [1830, 150], [2070, 0]]);
  const echoX = 470 + lowKick + echoDx + Math.sin(frame * 0.03) * 10;
  const echoGlitchDx = glitch > 0.2 && rnd(Math.floor(frame / 2)) < glitch * 0.35 ? Math.round((rnd(frame) - 0.5) * 60) : 0;

  // ---- hits: shake ----
  let shx = 0;
  let shy = 0;
  for (const h of HITS) {
    const t = frame - h;
    if (t >= 0 && t < 10) {
      const amp = (1 - t / 10) * 14;
      shx += Math.sin(frame * 7.1) * amp;
      shy += Math.cos(frame * 9.3) * amp;
    }
  }

  // ---- DAY counter ----
  let dayText: string | number = dayAt(frame);
  if (frame >= 2640 && frame < 2760) dayText = `5,2${String(Math.floor(rnd(Math.floor(frame / 2) + 3) * 99)).padStart(2, "0")}`;
  if (frame >= 2760 && frame < 3120 && glitch > 0.4 && rnd(Math.floor(frame / 3)) < 0.15) dayText = "5,3??";

  // ---- props ----
  const pack = frame < 300 ? 0 : spring({ frame: frame - 300, fps: 30, config: { damping: 7, stiffness: 200 } });
  const torches: { wx: number; light: number; s: number }[] = [];
  const spawnLight = frame < 8 ? 0 : ci(frame, [8, 20], [0.4, 1]);
  if (spawnLight > 0) torches.push({ wx: SPAWN_TORCH_X, light: spawnLight, s: 1 });
  if (frame >= PLANT_AT) torches.push({ wx: PLANT_TORCH_X, light: 1, s: 1 });

  return {
    frame, id, l, speed, scroll, phase, walk, atmo, weather, wAmt, snow, cam, shx, shy, brow, mouth, look, lean, sx, sy, moon, sun, glitch, rise, towersLeft, trees, farGround,
    ex: ex + lunge, ey: FLOOR + bob, armL, armR, legSpread, pack, patched: frame >= 1350, echoScale, echoX, echoGlitchDx, dayText, dayAt: dayChangedAt(frame), torches,
    towerScreenX: TOWER_X - scroll,
  };
};

export type FarState = ReturnType<typeof getState>;
export { FLOOR };
