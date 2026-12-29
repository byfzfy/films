// "Only One Crosses the Bridge" Talent vs Ego vs Obsession. Cinematic cut: a virtual camera (crane
// swoops, tracking, dutch tilt, handheld), time remapping (slow-mo on Ego's fall and Obsession's leap),
// parallax depth layers, rain + lightning, motion blur on fast camera moves. All a pure function of the frame.
import { Audio } from "@remotion/media";
import React from "react";
import { AbsoluteFill, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CHARS, CharId, INK, Pose, StickDefs, Vec } from "../wall/rig";
import { Actor, ActorView, Bubble, Burst, EndCard, Rewind, Sfx, Stamp, Sweat, TXT, Vignette, W, H, clamp, ease, hash, headOf, lerp, mk } from "../kit/kit";

// ---- story beats (scene time s) ------------------------------------------------------------
const COLD = 44, RW = 18, S0 = COLD + RW;
const RUN0 = 80, OBS_V = 4.6, X_OBS0 = 420;
const WAVE0 = 80, WAVE_V = 4.2;
const TAL0 = 92, TAL_HOP = 24.6, TAL_X0 = 480, TAL_X1 = 2180;
const EGO_STOP = 248, EGO_FALL = 282;
const LEAP = 467, LAND = 500, TFALL = 528, AGAIN = 596, END_S = 640;
const GAP0 = 2200, GAP1 = 2420, BX0 = 300, BX1 = 2700;

// slow motion: scene speed as a function of scene time
const bump = (s: number, a: number, b: number, r = 6) => ease((s - a + r) / r) * (1 - ease((s - b) / r));
const speedAt = (s: number) => 1 - 0.62 * bump(s, EGO_FALL, EGO_FALL + 18) - 0.74 * bump(s, LEAP - 2, LAND - 4);
// integrate film time -> scene time once (render frames at 60 fps = half logical frames)
const SCENE: number[] = (() => { const a: number[] = []; let s = 0; while (s < END_S + 100) { a.push(s); s += 0.5 * speedAt(s); } return a; })();
const END_F = S0 + SCENE.findIndex((x) => x >= END_S) / 2;
export const TOTAL = Math.ceil(END_F + 92);
export const BRIDGE_FRAMES = TOTAL * 2;
const sceneT = (f: number) => {
  if (f < COLD) return LEAP + 2 + f * 0.32; // cold open: the leap in slow motion
  if (f < S0) return lerp(LEAP + 16, 0, ease((f - COLD) / RW));
  const i = (f - S0) * 2; const i0 = Math.floor(i);
  return lerp(SCENE[Math.min(i0, SCENE.length - 1)], SCENE[Math.min(i0 + 1, SCENE.length - 1)], i - i0);
};
const filmOf = (s: number) => S0 + SCENE.findIndex((x) => x >= s) / 2; // scene time -> logical film frame

const LINES: { id: CharId; s: number; len: number; t: string; v: string }[] = [
  { id: "tal", s: 96, len: 40, t: "TOO EASY.", v: "bridge-tal-easy" },
  { id: "obs", s: 150, len: 56, t: "DON'T. STOP. RUNNING.", v: "bridge-obs-run" },
  { id: "ego", s: EGO_STOP + 2, len: 32, t: "GET MY GOOD SIDE.", v: "bridge-ego-side" },
  { id: "ego", s: EGO_FALL + 4, len: 30, t: "NOT THE HAIR!", v: "bridge-ego-hair" },
  { id: "tal", s: 322, len: 52, t: "UH... WHERE'S THE REST?", v: "bridge-tal-gap" },
  { id: "obs", s: 436, len: 30, t: "NEVER STOPPING!", v: "bridge-obs-never" },
  { id: "tal", s: 548, len: 44, t: "A LITTLE HELP?", v: "bridge-tal-help" },
  { id: "obs", s: AGAIN, len: 44, t: "AGAIN.", v: "bridge-obs-again" },
];

// ---- world --------------------------------------------------------------------------------
const deckY = (x: number) => (x <= BX0 || x >= BX1 ? 1100 : 1100 + 80 * (1 - ((x - 1500) / 1200) ** 2));
const railY = (x: number) => deckY(x) - 120;
const waveX = (s: number) => Math.min(GAP0, BX0 + WAVE_V * Math.max(0, s - WAVE0));
const PLANKS = Array.from({ length: 40 }, (_, i) => ({ x: BX0 + i * 60 + 2, i })).filter((p) => p.x + 56 <= GAP0 || p.x >= GAP1);
const plankFallT = (x: number) => { if (x >= GAP1) return Infinity; const t = WAVE0 + (x + 30 - BX0) / WAVE_V; return x + 30 > GAP0 - 60 ? Math.max(t, TFALL) : t; };
const obsX = (s: number) => X_OBS0 + OBS_V * clamp(s - RUN0, 0, LEAP - RUN0);

// ---- poses --------------------------------------------------------------------------------
const S = 1;
const standAt = (id: CharId, x: number, gy: number, face: 1 | -1, lean: number, hands: (sh: Vec) => [Vec, Vec], expr: Pose["expr"], s: number, feet?: [Vec, Vec], extra: Partial<Pose> = {}, bob = 0): Actor => {
  const hipY = gy - 100 + Math.sin(s * 0.12) * 1.5 + bob;
  const sh: Vec = [x + Math.sin(lean) * face * 74, hipY - Math.cos(lean) * 74];
  const base: Vec = [x, gy];
  const ft: [Vec, Vec] = feet ?? [[x - 22, gy], [x + 22, gy]];
  return { id, base, scale: S, pose: { ...mk(S, base, [x, hipY], lean, ft, hands(sh), expr, extra), face }, glow: 1 };
};
const runPose = (id: CharId, x: number, s: number, expr: Pose["expr"], face: 1 | -1 = 1, stride = 44, lean = 0.36): Actor => {
  const ph = x / 26;
  const gy = deckY(x);
  const f1: Vec = [x + face * Math.sin(ph) * stride, deckY(x + Math.sin(ph) * stride) - Math.max(0, Math.cos(ph)) * 30];
  const f2: Vec = [x - face * Math.sin(ph) * stride, deckY(x - Math.sin(ph) * stride) - Math.max(0, -Math.cos(ph)) * 30];
  return standAt(id, x, gy, face, lean, (sh) => [[sh[0] - face * Math.sin(ph) * 52, sh[1] + 56], [sh[0] + face * Math.sin(ph) * 52, sh[1] + 52]], expr, s, [f1, f2], {}, -Math.abs(Math.sin(ph)) * 9);
};

const obsState = (s: number): Actor => {
  const crazy: Pose["expr"] = { brow: -0.8 + Math.sin(s * 1.7) * 0.15, mouth: "grit", eyes: "focus" };
  if (s < RUN0) return { ...standAt("obs", X_OBS0, deckY(X_OBS0), 1, 0.3, (sh) => [[sh[0] - 30, sh[1] + 60], [sh[0] + 30, sh[1] + 50]], crazy, s, [[X_OBS0 - 34, deckY(X_OBS0)], [X_OBS0 + 30, deckY(X_OBS0)]], { squash: 0.9 }, 14 + Math.sin(s * 2) * 2), glow: 1.2 };
  if (s < LEAP) return { ...runPose("obs", obsX(s), s, { ...crazy, mouth: s > 430 ? "shout" : "grit" }, 1, 48, 0.42), glow: 1.3 };
  if (s < LAND) {
    const p = (s - LEAP) / (LAND - LEAP);
    const x = lerp(GAP0 - 4, GAP1 + 60, p), gy = lerp(deckY(GAP0), deckY(GAP1 + 60), p) - Math.sin(p * Math.PI) * 190;
    const a = standAt("obs", x, gy, 1, 0.45, (sh) => [[sh[0] - 70, sh[1] - 40], [sh[0] + 90, sh[1] - 60]], { brow: -0.9, mouth: "shout", eyes: "wide" }, s, [[x - 80, gy - 20], [x + 30, gy - 50]], { squash: 1.12 });
    return { ...a, glow: 2 };
  }
  if (s < 560) {
    const p = clamp((s - LAND) / 60, 0, 1);
    const x = GAP1 + 60 + 360 * (1 - (1 - p) ** 2);
    const sq = s < LAND + 8 ? 0.8 + 0.2 * ((s - LAND) / 8) : 1;
    if (s < LAND + 8) return { ...standAt("obs", x, deckY(x), 1, 0.5, (sh) => [[sh[0] - 40, sh[1] + 40], [sh[0] + 50, sh[1] + 30]], crazy, s, [[x - 40, deckY(x)], [x + 40, deckY(x)]], { squash: sq }, 20), glow: 1.6 };
    return { ...runPose("obs", x, s, crazy, 1, 40 * (1 - p) + 6, 0.36 * (1 - p) + 0.1), glow: 1.4 };
  }
  // on the far cliff, panting, turning back; eye twitch on "AGAIN."
  const x = 2780;
  const pant = Math.sin(s * 0.5) * 4;
  const twitch = s >= AGAIN ? Math.sin(s * 3.1) * 0.25 : 0;
  return { ...standAt("obs", x, 1100, -1, 0.22, (sh) => [[sh[0] + 10, sh[1] + 84], [sh[0] - 30, sh[1] + 80]], { brow: -0.7 + twitch, mouth: s >= AGAIN ? "grin" : "grit", eyes: s >= AGAIN ? "wide" : "focus" }, s, undefined, { look: [0.6, 0.2] }, pant), glow: 1.3 + (s >= AGAIN ? 0.5 : 0) };
};

const egoX = (s: number) => Math.min(obsX(s) - 90, 1150);
const egoState = (s: number): Actor => {
  const smug: Pose["expr"] = { brow: 0.1, mouth: "smirk", eyes: "dot" };
  if (s < RUN0) return { ...standAt("ego", 330, deckY(330), 1, -0.06, (sh) => [[sh[0] - 30, sh[1] + 40], [sh[0] + 34, sh[1] + 42]], smug, s), crown: true };
  if (s < EGO_STOP) return { ...runPose("ego", egoX(s), s, { brow: 0, mouth: "smile", eyes: "dot" }, 1, 40, 0.25), crown: true };
  const x = 1150;
  if (s < EGO_FALL) {
    // paparazzi poses: a new pose every 8 frames
    const k = Math.floor((s - EGO_STOP) / 8) % 3;
    const poses: ((sh: Vec) => [Vec, Vec])[] = [
      (sh) => [[sh[0] - 70, sh[1] - 60], [sh[0] + 70, sh[1] - 60]],
      (sh) => [[sh[0] - 20, sh[1] + 40], [sh[0] + 80, sh[1] - 70]],
      (sh) => [[sh[0] - 60, sh[1] + 10], [sh[0] + 40, sh[1] - 90]],
    ];
    return { ...standAt("ego", x, deckY(x), k === 1 ? -1 : 1, -0.1, poses[k], { brow: 0.2, mouth: "grin", eyes: k === 2 ? "closed" : "dot" }, s, [[x - 30, deckY(x)], [x + 28, deckY(x)]]), crown: true, glow: 1.5 };
  }
  const t = s - EGO_FALL, dy = 0.6 * t * t, fl = Math.sin(s * 1.2) * 40;
  const a = standAt("ego", x, deckY(x) + dy, 1, -0.2, (sh) => [[sh[0] - 70, sh[1] - 110 + fl], [sh[0] + 66, sh[1] - 110 - fl]], { brow: 1, mouth: "shout", eyes: "wide" }, s, [[x - 40, deckY(x) + dy - 30 + fl * 0.5], [x + 40, deckY(x) + dy - 20 - fl * 0.5]]);
  return { ...a, rot: -t * 3, crown: t < 14, glow: 1.4 };
};

const PIVOT: Vec = [GAP1, railY(GAP1)];
const ROPE = 300;
const talState = (s: number): Actor => {
  const cool: Pose["expr"] = { brow: 0.2, mouth: "smirk", eyes: "closed" };
  const behind = (sh: Vec): [Vec, Vec] => [[sh[0] - 40, sh[1] - 74], [sh[0] + 26, sh[1] - 80]];
  if (s < TAL0) return standAt("tal", TAL_X0, deckY(TAL_X0), 1, -0.05, behind, cool, s);
  const hops = 6, end = TAL0 + hops * TAL_HOP;
  if (s < end) {
    const k = Math.floor((s - TAL0) / TAL_HOP), p = (s - TAL0 - k * TAL_HOP) / TAL_HOP;
    const xa = TAL_X0 + (k * (TAL_X1 - TAL_X0)) / hops, xb = TAL_X0 + ((k + 1) * (TAL_X1 - TAL_X0)) / hops;
    const x = lerp(xa, xb, ease(p)), gy = lerp(deckY(xa), deckY(xb), p) - Math.sin(p * Math.PI) * 150;
    const a = standAt("tal", x, gy, 1, 0.15, behind, { brow: 0, mouth: "grin", eyes: "closed" }, s, [[x - 30, gy - 14], [x + 20, gy - 24]], { squash: 1.08 });
    return { ...a, rot: k === 2 ? p * 360 : 0, glow: 1.4 };
  }
  if (s < TFALL) {
    // sits on the last plank, legs over the gap, lounging (no run-up, no momentum)
    const x = TAL_X1, gy = deckY(x);
    const base: Vec = [x, gy];
    const watching = s >= 455 && s < 520;
    const look: Vec = watching ? [-0.8 + clamp((s - 455) / 30, 0, 1) * 1.6, -0.3] : [0, 0];
    const pose = mk(S, base, [x, gy - 18], -0.15, [[x + 48, gy + 46 + Math.sin(s * 0.15) * 6], [x + 62, gy + 40 - Math.sin(s * 0.15) * 6]], s < 330 ? [[x - 50, gy - 120], [x + 40, gy - 116]] : [[x - 40, gy - 168], [x + 6, gy - 172]], s < 330 ? { brow: 0.8, mouth: "o", eyes: "wide" } : watching ? { brow: 0.9, mouth: "o", eyes: "wide" } : { brow: 0.2, mouth: "smile", eyes: "closed" }, { look });
    return { id: "tal", base, scale: S, pose: { ...pose, face: 1 }, glow: 0.9 };
  }
  // the plank goes; Talent grabs the hanging rail and swings under the far edge
  const t = s - TFALL;
  const ang0 = Math.asin((TAL_X1 - PIVOT[0]) / ROPE);
  const ang = ang0 * Math.exp(-t / 34) * Math.cos(t * 0.16);
  const hand: Vec = [PIVOT[0] + Math.sin(ang) * ROPE, PIVOT[1] + Math.cos(ang) * ROPE];
  const hipY = hand[1] + 170, x = hand[0];
  const base: Vec = [x, hipY + 100];
  const kick = Math.sin(s * 0.6) * 18;
  const pose = mk(S, base, [x, hipY], -ang * 0.6, [[x - 14 + kick, hipY + 104], [x + 14 - kick, hipY + 100]], [[hand[0] - 6, hand[1]], [hand[0] + 6, hand[1] + 6]], { brow: 1, mouth: t < 20 ? "shout" : "frown", eyes: "wide" }, { look: [0.6, -0.6] });
  return { id: "tal", base, scale: S, pose: { ...pose, face: 1 }, glow: 1 };
};

// ---- camera -------------------------------------------------------------------------------
type Cam = { x: number; y: number; z: number; r: number; hh?: number };
type Shot = { s0: number; s1: number; a: (s: number) => Cam; b: (s: number) => Cam; e?: (t: number) => number };
const egoH = (s: number) => headOf(egoState(s));
const SHOTS: Shot[] = [
  { s0: -999, s1: 58, a: () => ({ x: 1900, y: 860, z: 0.4, r: 0 }), b: () => ({ x: 1300, y: 960, z: 0.5, r: 0, hh: 1 }) }, // establishing drift
  { s0: 58, s1: 82, a: () => ({ x: 1300, y: 960, z: 0.5, r: 0 }), b: () => ({ x: 470, y: 1010, z: 1.3, r: -3, hh: 2 }), e: (t) => ease(ease(t)) }, // crane swoop down
  { s0: 82, s1: EGO_STOP, a: (s) => ({ x: obsX(s) + 150, y: deckY(obsX(s)) - 130, z: 1.25, r: Math.sin(s * 0.03) * 2, hh: 5 }), b: (s) => ({ x: obsX(s) + 260, y: deckY(obsX(s)) - 130, z: 1.12, r: Math.sin(s * 0.03) * 2, hh: 6 }) },
  { s0: EGO_STOP, s1: EGO_FALL, a: () => ({ x: 1150, y: 920, z: 1.9, r: 3 }), b: () => ({ x: 1150, y: 930, z: 2.15, r: 5, hh: 2 }) }, // Ego plays to the camera
  { s0: EGO_FALL, s1: 316, a: (s) => ({ x: 1150, y: egoH(s)[1] + 60, z: 1.6, r: 5 }), b: (s) => ({ x: 1160, y: egoH(s)[1] + 60, z: 1.25, r: -8, hh: 4 }) }, // tilt down, follow the fall
  { s0: 316, s1: 350, a: () => ({ x: 2290, y: 1040, z: 0.78, r: 0 }), b: () => ({ x: 2300, y: 1050, z: 0.95, r: 1, hh: 2 }) }, // reveal: the gap
  { s0: 350, s1: 438, a: (s) => ({ x: obsX(s) + 130, y: deckY(obsX(s)) - 60, z: 1.2, r: -3, hh: 6 }), b: (s) => ({ x: obsX(s) + 200, y: deckY(obsX(s)) - 60, z: 1.25, r: 3, hh: 7 }) }, // low tracking, wave behind
  { s0: 438, s1: LEAP, a: (s) => ({ x: obsX(s) + 200, y: deckY(obsX(s)) - 80, z: 1.25, r: 3, hh: 9 }), b: (s) => ({ x: obsX(s) + 240, y: deckY(obsX(s)) - 110, z: 1.65, r: -2, hh: 12 }), e: (t) => t * t }, // the charge
  { s0: LEAP, s1: LAND, a: (s) => { const h = headOf(obsState(s)); return { x: h[0], y: h[1] + 40, z: 1.7, r: -7 }; }, b: (s) => { const h = headOf(obsState(s)); return { x: h[0], y: h[1] + 60, z: 1.05, r: 6, hh: 1 }; } }, // slow-mo orbit + dolly out
  { s0: LAND, s1: TFALL, a: () => ({ x: 2560, y: 1010, z: 1.05, r: 2, hh: 4 }), b: () => ({ x: 2260, y: 1010, z: 1.3, r: 0, hh: 3 }) }, // land, pan back to Talent
  { s0: TFALL, s1: 580, a: () => ({ x: 2260, y: 1060, z: 1.3, r: 0, hh: 6 }), b: (s) => { const a = talState(s); return { x: 2380, y: headOf(a)[1] + 40, z: 1.35, r: -4, hh: 3 }; } }, // tilt down to the swing
  { s0: 580, s1: END_S + 1, a: () => ({ x: 2760, y: 1000, z: 1.25, r: 0, hh: 2 }), b: () => ({ x: 2770, y: 980, z: 2.5, r: 2, hh: 1 }), e: (t) => ease(t) }, // push in on "AGAIN."
];
const shotOf = (s: number) => SHOTS.findIndex((x) => s >= x.s0 && s < x.s1);
const camAt = (s: number): Cam => {
  const sh = SHOTS.find((x) => s >= x.s0 && s < x.s1) ?? SHOTS[SHOTS.length - 1];
  const t = clamp((s - Math.max(sh.s0, s > 0 ? sh.s0 : -999)) / (sh.s1 - sh.s0), 0, 1);
  const tt = sh.s0 < 0 ? ease(clamp(s / sh.s1, 0, 1)) : (sh.e ?? ease)(t);
  const A = sh.a(s), B = sh.b(s);
  const hh = lerp(A.hh ?? 0, B.hh ?? 0, tt);
  return { x: lerp(A.x, B.x, tt) + Math.sin(s * 0.31) * hh + Math.sin(s * 0.73) * hh * 0.5, y: lerp(A.y, B.y, tt) + Math.cos(s * 0.27) * hh * 0.8, z: lerp(A.z, B.z, tt), r: lerp(A.r, B.r, tt) + Math.sin(s * 0.19) * hh * 0.08 };
};
const camT = (c: Cam, p = 1) => { const z = 1 + (c.z - 1) * p; const cx = 1500 + (c.x - 1500) * p, cy = 1000 + (c.y - 1000) * p; return `translate(540 960) rotate(${c.r}) scale(${z}) translate(${-cx} ${-cy})`; };

// ---- scenery ------------------------------------------------------------------------------
const BOLTS = [56, EGO_FALL + 1, LEAP + 1, TFALL + 2];
const lightningAt = (s: number) => BOLTS.reduce((m, b) => Math.max(m, s >= b && s < b + 10 ? (1 - (s - b) / 10) * (0.6 + 0.4 * Math.abs(Math.sin((s - b) * 2.3))) : 0), 0);
const Far: React.FC<{ s: number }> = ({ s }) => (
  <g>
    <circle cx={2300} cy={420} r={420} fill="url(#moonGlow)" style={{ mixBlendMode: "screen" }} />
    <circle cx={2300} cy={420} r={110} fill="url(#moonG)" stroke={INK} strokeWidth={7} />
    {Array.from({ length: 120 }, (_, i) => <circle key={i} cx={-1200 + hash(i) * 5400} cy={-400 + hash(i * 7) * 1300} r={1.5 + hash(i * 3) * 2.5} fill="#fffaf0" opacity={0.2 + 0.5 * Math.abs(Math.sin(s * 0.04 + i))} />)}
    <path d={`M -1500 1100 ${Array.from({ length: 30 }, (_, i) => `L ${-1500 + i * 220} ${820 + hash(i + 3) * 220}`).join(" ")} L 5000 1100 L 5000 2600 L -1500 2600 Z`} fill="#1b1533" stroke={INK} strokeWidth={6} />
  </g>
);
const Mid: React.FC<{ s: number }> = ({ s }) => (
  <g>
    <path d={`M -1200 1250 ${Array.from({ length: 26 }, (_, i) => `L ${-1200 + i * 230} ${1010 + hash(i + 11) * 160}`).join(" ")} L 5000 1250 L 5000 2600 L -1200 2600 Z`} fill="#140f28" />
    {Array.from({ length: 7 }, (_, i) => { const x = ((i * 610 + s * 1.2) % 4800) - 1000; return <ellipse key={i} cx={x} cy={1500 + hash(i) * 200} rx={520} ry={90} fill="#8e86c8" opacity={0.08} />; })}
  </g>
);
const Abyss: React.FC<{ s: number }> = ({ s }) => (
  <g>
    <rect x={-400} y={1250} width={3800} height={1600} fill="url(#abyssG)" />
    {Array.from({ length: 14 }, (_, i) => { const x = ((i * 380 + s * (1.5 + (i % 3))) % 3600) - 300; return <ellipse key={i} cx={x} cy={1560 + (i % 4) * 90} rx={300 + hash(i) * 200} ry={60} fill="#b9b2e8" opacity={0.1 + 0.05 * (i % 2)} />; })}
  </g>
);
const Cliffs: React.FC = () => (
  <g>
    <path d={`M -1600 1100 L ${BX0 + 10} 1100 L ${BX0 + 30} 1240 L ${BX0 - 10} 1420 L ${BX0 + 20} 1700 L ${BX0 - 30} 2400 L -1600 2400 Z`} fill="url(#rock)" stroke={INK} strokeWidth={7} strokeLinejoin="round" />
    <path d={`M ${BX1 - 10} 1100 L 4600 1100 L 4600 2400 L ${BX1 + 20} 2400 L ${BX1 - 20} 1700 L ${BX1 + 14} 1420 L ${BX1 - 24} 1240 Z`} fill="url(#rock)" stroke={INK} strokeWidth={7} strokeLinejoin="round" />
    <path d={`M -1600 1104 L ${BX0 + 6} 1104 M ${BX1 - 6} 1104 L 4600 1104`} stroke="#b7aaf0" strokeWidth={5} opacity={0.5} />
    {/* torches on the far side: the goal */}
    {[2860, 3080].map((x) => <g key={x}><circle cx={x} cy={950} r={200} fill="url(#fireGlow)" style={{ mixBlendMode: "screen" }} /><path d={`M ${x} 1100 L ${x} 960`} stroke={INK} strokeWidth={12} /><path d={`M ${x} 1100 L ${x} 960`} stroke="#6b5340" strokeWidth={6} /><path d={`M ${x - 16} 960 Q ${x} 900 ${x + 16} 960 Z`} fill="#ffb347" stroke={INK} strokeWidth={4} /></g>)}
    {/* posts */}
    {[BX0, BX1].map((x) => <g key={x}><rect x={x - 14} y={railY(x) - 30} width={28} height={1100 - railY(x) + 40} rx={6} fill="#5a4334" stroke={INK} strokeWidth={6} /></g>)}
  </g>
);
const Bridge: React.FC<{ s: number }> = ({ s }) => {
  const wx = waveX(s);
  const snapped = s >= TFALL;
  const rail = (x0: number, x1: number, dy = 0) => `M ${x0} ${railY(x0) + dy} ${Array.from({ length: 24 }, (_, i) => { const x = lerp(x0, x1, (i + 1) / 24); return `L ${x} ${railY(x) + dy}`; }).join(" ")}`;
  return (
    <g>
      {/* hand rail, left part drops away behind the wave */}
      <path d={rail(Math.max(BX0, wx), snapped ? GAP1 : BX1)} fill="none" stroke={INK} strokeWidth={9} />
      {!snapped && <path d={rail(Math.max(BX0, wx), BX1)} fill="none" stroke="#c9a77a" strokeWidth={4} />}
      {snapped && <path d={rail(GAP1, BX1)} fill="none" stroke={INK} strokeWidth={9} />}
      {snapped && <path d={rail(GAP1, BX1)} fill="none" stroke="#c9a77a" strokeWidth={4} />}
      {wx > BX0 + 10 && <path d={`M ${BX0} ${railY(BX0)} Q ${BX0 + 40} ${railY(BX0) + 260} ${BX0 + 10} ${railY(BX0) + 520}`} fill="none" stroke={INK} strokeWidth={8} />}
      {PLANKS.map((p) => {
        const tf = plankFallT(p.x);
        const t = s - tf;
        if (t > 60) return null;
        const dy = t > 0 ? 0.55 * t * t : 0, rot = t > 0 ? t * (hash(p.i) - 0.5) * 14 : 0;
        const wob = t > -10 && t <= 0 ? Math.sin(s * 3 + p.i) * (1 + t / 10) * 3 : 0;
        const y = deckY(p.x + 28);
        return (
          <g key={p.i} transform={`translate(0 ${dy + wob}) rotate(${rot} ${p.x + 28} ${y})`}>
            <rect x={p.x} y={y - 4} width={56} height={22} rx={4} fill="url(#wood)" stroke={INK} strokeWidth={5} />
            <path d={`M ${p.x + 4} ${y} L ${p.x + 52} ${y}`} stroke="#ffd9a8" strokeWidth={3} opacity={0.5} />
            {p.i % 2 === 0 && t <= 0 && <path d={`M ${p.x + 28} ${y - 4} L ${p.x + 28} ${railY(p.x + 28)}`} stroke={INK} strokeWidth={4} />}
          </g>
        );
      })}
      {/* broken stubs hanging at the gap */}
      <g transform={`rotate(${62 + Math.sin(s * 0.08) * 6} ${GAP1} ${deckY(GAP1)})`}><rect x={GAP1} y={deckY(GAP1) - 4} width={56} height={20} rx={4} fill="url(#wood)" stroke={INK} strokeWidth={5} /></g>
      {/* the swing rope after the snap */}
      {snapped && (() => { const a = talState(s); const hand = a.pose.hands[1]; return <path d={`M ${PIVOT[0]} ${PIVOT[1]} L ${hand[0]} ${hand[1]}`} stroke={INK} strokeWidth={8} />; })()}
    </g>
  );
};
const Rain: React.FC<{ s: number; c: Cam }> = ({ s, c }) => (
  <g opacity={0.35}>{Array.from({ length: 70 }, (_, i) => { const x = ((hash(i) * 1400 - c.x * 0.6 + s * 6) % 1400 + 1400) % 1400 - 160; const y = ((hash(i * 5) * 2100 + s * 46) % 2100) - 100; return <path key={i} d={`M ${x} ${y} l -10 46`} stroke="#c9d6ff" strokeWidth={2.5} />; })}</g>
);
const SpeedLines: React.FC<{ amt: number; s: number }> = ({ amt, s }) => {
  if (amt <= 0.02) return null;
  return <g opacity={amt}>{Array.from({ length: 34 }, (_, i) => { const a = (i / 34) * Math.PI * 2 + hash(i + Math.floor(s / 2)) * 0.2; const r0 = 520 + hash(i * 9 + Math.floor(s)) * 220; return <path key={i} d={`M ${540 + Math.cos(a) * r0} ${960 + Math.sin(a) * r0 * 1.6} L ${540 + Math.cos(a) * 1400} ${960 + Math.sin(a) * 2200}`} stroke="#fffaf0" strokeWidth={3 + (i % 3) * 3} />; })}</g>;
};
const Bolt: React.FC<{ s: number }> = ({ s }) => {
  const b = BOLTS.find((x) => s >= x && s < x + 6);
  if (b === undefined) return null;
  let x = 200 + hash(b) * 700, y = -20; const pts = [`M ${x} ${y}`];
  for (let i = 0; i < 9; i++) { x += (hash(b + i) - 0.5) * 150; y += 70; pts.push(`L ${x} ${y}`); }
  return <path d={pts.join(" ")} fill="none" stroke="#f4f0ff" strokeWidth={7} style={{ filter: "drop-shadow(0 0 14px #b9a6ff)" }} opacity={1 - (s - b) / 6} />;
};

// ---- HUD ----------------------------------------------------------------------------------
const Header: React.FC<{ s: number; f: number }> = ({ s, f }) => {
  if (f < S0 || s > EGO_STOP) return null;
  const z = interpolate(f - S0, [0, 8, 14], [1.3, 0.94, 1], { extrapolateRight: "clamp" });
  const o = interpolate(s, [EGO_STOP - 12, EGO_STOP], [1, 0], { extrapolateLeft: "clamp" });
  return (
    <div style={{ position: "absolute", top: 84, width: W, transform: `scale(${z})`, opacity: o }}>
      <div style={{ ...TXT, fontSize: 56, lineHeight: 1 }}><span style={{ color: "#c9a2ff" }}>TALENT</span> VS <span style={{ color: "#f4f6ff" }}>EGO</span> VS <span style={{ color: "#ff5a5c" }}>OBSESSION</span></div>
      <div style={{ ...TXT, fontSize: 104, lineHeight: 1.05, color: "#ffe14a" }}>WHO CROSSES?</div>
    </div>
  );
};
const Board: React.FC<{ s: number; f: number }> = ({ s, f }) => {
  if (f < S0 || s >= END_S) return null;
  const rows: { id: CharId; st: string; at: number; c: string }[] = [
    { id: "tal", st: s >= TFALL ? "STUCK" : "", at: TFALL, c: "#ff5a5c" },
    { id: "ego", st: s >= EGO_FALL ? "OUT" : "", at: EGO_FALL, c: "#ff5a5c" },
    { id: "obs", st: s >= LAND ? "CROSSED" : "", at: LAND, c: "#7dff8a" },
  ];
  return (
    <div style={{ position: "absolute", left: 40, top: 330, display: "flex", flexDirection: "column", gap: 6, opacity: s > 250 ? 1 : interpolate(s, [70, 84], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }}>
      {rows.map((r) => {
        const pop = r.st ? 1 + 0.35 * Math.exp(-(s - r.at) / 5) : 1;
        return <div key={r.id} style={{ ...TXT, textAlign: "left", fontSize: 52, WebkitTextStroke: "7px #0d0a16", transform: `scale(${pop})`, transformOrigin: "left center" }}><span style={{ color: CHARS[r.id].main, opacity: r.st && r.st !== "CROSSED" ? 0.5 : 1 }}>{CHARS[r.id].name}</span> {r.st && <span style={{ color: r.c }}>{r.st === "CROSSED" ? "✓ " : "✗ "}{r.st}</span>}</div>;
      })}
    </div>
  );
};
const Flashes: React.FC<{ s: number }> = ({ s }) => {
  if (s < EGO_STOP || s >= EGO_FALL) return null;
  const k = Math.floor((s - EGO_STOP) / 4), a = (s - EGO_STOP) % 4;
  return <AbsoluteFill>{[0, 1].map((j) => { const x = hash(k * 3 + j) * W, y = 400 + hash(k * 5 + j) * 900; return <div key={j} style={{ position: "absolute", left: x - 160, top: y - 160, width: 320, height: 320, borderRadius: "50%", background: "radial-gradient(circle, rgba(255,255,255,0.95) 0%, rgba(255,255,255,0) 65%)", opacity: 1 - a / 4 }} />; })}</AbsoluteFill>;
};

// ---- sound --------------------------------------------------------------------------------
const SFX_S: Sfx[] = (() => {
  const q: Sfx[] = [];
  const at = (s: number) => filmOf(s);
  q.push({ f: 0, file: "impact", vol: 1 }, { f: 1, file: "dash", vol: 0.7 }, { f: COLD, file: "swipe", vol: 0.7 }, { f: COLD + 2, file: "glitch", vol: 0.5 }, { f: S0, file: "drone", vol: 0.3 });
  BOLTS.forEach((b) => q.push({ f: at(b), file: "zap", vol: 0.45 }, { f: at(b) + 2, file: "rumble", vol: 0.55 }));
  q.push({ f: at(58), file: "whoosh", vol: 0.8 }, { f: at(RUN0 - 2), file: "impact", vol: 0.8 }, { f: at(RUN0), file: "crack", vol: 0.7 });
  for (let s = RUN0 + 10; s < LEAP; s += 16) q.push({ f: at(s), file: "crack", vol: 0.18 + 0.1 * hash(s) });
  for (let s = RUN0; s < LEAP; s += 5.6) q.push({ f: at(s), file: "step", vol: 0.32 });
  for (let k = 0; k < 6; k++) q.push({ f: at(TAL0 + k * TAL_HOP), file: "whoosh", vol: 0.35 }, { f: at(TAL0 + (k + 1) * TAL_HOP), file: "thud", vol: 0.35 });
  for (let s = EGO_STOP; s < EGO_FALL; s += 4) q.push({ f: at(s), file: "lamp-click", vol: 0.55 });
  q.push({ f: at(EGO_FALL - 1), file: "impact", vol: 1 }, { f: at(EGO_FALL), file: "shatter", vol: 0.7 }, { f: at(EGO_FALL + 2), file: "whoosh", vol: 0.6 });
  q.push({ f: at(316), file: "swipe", vol: 0.5 }, { f: at(LEAP - 3), file: "impact", vol: 1 }, { f: at(LEAP), file: "sting", vol: 0.8 }, { f: at(LEAP + 1), file: "whoosh", vol: 0.9 }, { f: at(LEAP + 2), file: "heartbeat", vol: 0.6 });
  q.push({ f: at(LAND), file: "clash", vol: 1 }, { f: at(LAND + 1), file: "impact", vol: 1 }, { f: at(LAND + 4), file: "cheer", vol: 0.45 });
  q.push({ f: at(TFALL), file: "crack", vol: 0.9 }, { f: at(TFALL + 1), file: "shatter", vol: 0.6 }, { f: at(TFALL + 4), file: "slide", vol: 0.5 });
  q.push({ f: at(580), file: "whoosh", vol: 0.4 }, { f: at(AGAIN), file: "ding", vol: 0.5 }, { f: at(END_S), file: "swipe", vol: 0.6 });
  return q.map((x) => ({ ...x, f: Math.round(x.f * 2) / 2 })).filter((x) => x.f >= 0 && x.f < TOTAL).sort((a, b) => a.f - b.f);
})();
const VOICES = [...LINES.map((l) => ({ f: filmOf(l.s) + 3, v: l.v })), { f: END_F + 8, v: "wall-nar-which" }];

export const BridgeShort: React.FC = () => {
  const f = useCurrentFrame() / 2;
  const s = sceneT(f);
  const inScene = f >= S0;
  const c = camAt(s);
  const sPrev = f < S0 ? s : sceneT(Math.max(S0, f - 0.5));
  const cPrev = shotOf(sPrev) === shotOf(s) ? camAt(sPrev) : c;
  const vel = Math.hypot((c.x - cPrev.x) * c.z, (c.y - cPrev.y) * c.z) + Math.abs(c.z - cPrev.z) * 900;
  const blur = inScene ? clamp((vel - 14) * 0.12, 0, 5) : 0;
  const hitShake = [EGO_FALL, LAND, TFALL, RUN0].reduce((m, e) => m + (s >= e && s < e + 12 ? 16 * Math.exp(-(s - e) / 3.5) : 0), 0) + (f < 8 ? 14 * (1 - f / 8) : 0);
  const sx = Math.sin(f * 7.3) * hitShake, sy = Math.cos(f * 9.1) * hitShake;
  const flash = Math.max(lightningAt(s) * 0.5, s >= LAND && s < LAND + 3 ? 0.6 * (1 - (s - LAND) / 3) : 0, f < 3 ? 0.5 * (1 - f / 3) : 0);
  const obs = obsState(s), ego = egoState(s), tal = talState(s);
  const line = inScene ? LINES.find((l) => s >= l.s && s < l.s + l.len) : undefined;
  const speed = (s >= 438 && s < LEAP ? ((s - 438) / (LEAP - 438)) * 0.7 : 0) + (s >= LEAP && s < LAND ? 0.55 : 0) + (f < COLD ? 0.5 : 0);
  const actorsByDepth = [ego, tal, obs];
  // bubble placement in screen space (keeps text inside the safe area at any zoom)
  const toScreen = (p: Vec): Vec => { const r = (c.r * Math.PI) / 180; const dx = (p[0] - c.x) * c.z, dy = (p[1] - c.y) * c.z; return [540 + dx * Math.cos(r) - dy * Math.sin(r), 960 + dx * Math.sin(r) + dy * Math.cos(r)]; };
  return (
    <AbsoluteFill style={{ background: "#05040c" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `translate(${sx}px, ${sy}px)`, filter: blur > 0.4 ? `blur(${blur.toFixed(2)}px)` : undefined }}>
        <defs>
          <StickDefs />
          {(Object.keys(CHARS) as CharId[]).map((id) => <radialGradient key={id} id={`glow-${id}`}><stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.55} /><stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} /></radialGradient>)}
          <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#05041a" /><stop offset="55%" stopColor="#1d1544" /><stop offset="100%" stopColor="#3b2250" /></linearGradient>
          <radialGradient id="moonGlow"><stop offset="0%" stopColor="#b9d0ff" stopOpacity={0.45} /><stop offset="100%" stopColor="#b9d0ff" stopOpacity={0} /></radialGradient>
          <radialGradient id="moonG" cx="0.35" cy="0.3" r="0.8"><stop offset="0%" stopColor="#ffffff" /><stop offset="100%" stopColor="#a9b8e8" /></radialGradient>
          <radialGradient id="fireGlow"><stop offset="0%" stopColor="#ffa040" stopOpacity={0.6} /><stop offset="100%" stopColor="#ffa040" stopOpacity={0} /></radialGradient>
          <linearGradient id="rock" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor="#6c6294" /><stop offset="100%" stopColor="#1a1530" /></linearGradient>
          <linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#b98458" /><stop offset="100%" stopColor="#5d3c26" /></linearGradient>
          <linearGradient id="abyssG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#141030" /><stop offset="100%" stopColor="#020106" /></linearGradient>
        </defs>
        <rect width={W} height={H} fill="url(#skyG)" />
        <rect width={W} height={H} fill="#cfc6ff" opacity={lightningAt(s) * 0.18} />
        <Bolt s={s} />
        <g transform={camT(c, 0.12)}><Far s={s} /></g>
        <g transform={camT(c, 0.4)}><Mid s={s} /></g>
        <g transform={camT(c, 0.75)}><Abyss s={s} /></g>
        <g transform={camT(c, 1)}>
          <Cliffs />
          <Bridge s={s} />
          {actorsByDepth.map((a) => <ActorView key={a.id} a={a} f={s} />)}
          <Sweat head={headOf(tal)} f={s} amt={s >= 320 && s < 340 ? 1 : s >= TFALL ? 1 : 0} s={1} />
          <Sweat head={headOf(obs)} f={s} amt={s > 300 && s < 560 ? 0.7 : 0} s={1} />
          <Burst at={[1180, deckY(1150)]} age={s - EGO_FALL} color={CHARS.ego.main} n={18} seed={2} big />
          <Burst at={[GAP1 + 70, deckY(GAP1 + 60)]} age={s - LAND} color={CHARS.obs.main} n={26} seed={8} big />
          <Burst at={[TAL_X1, deckY(TAL_X1)]} age={s - TFALL} color={CHARS.tal.main} n={16} seed={4} />
        </g>
        {/* foreground depth: a blurred hanging rope sweeping past the lens */}
        <g transform={camT(c, 1.7)} style={{ filter: "blur(6px)" }} opacity={0.85}>
          <path d="M 900 300 Q 940 900 880 1700" fill="none" stroke="#120d1c" strokeWidth={26} />
          <path d="M 2100 200 Q 2060 900 2140 1800" fill="none" stroke="#120d1c" strokeWidth={30} />
        </g>
        <Rain s={s} c={c} />
        <SpeedLines amt={speed} s={s} />
        {line && (() => {
          const a = line.id === "obs" ? obs : line.id === "ego" ? ego : tal;
          const h = toScreen(headOf(a));
          return <Bubble x={h[0]} y={clamp(h[1] - 120 * c.z - 60, 430, 1380)} text={line.t} color={line.id === "ego" ? "#6a7090" : CHARS[line.id].main} age={s - line.s} size={56} />;
        })()}
      </svg>
      {/* colour grade: teal shadows, warm highlights */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(40,90,140,0.12) 0%, rgba(0,0,0,0) 45%, rgba(255,120,40,0.08) 100%)", mixBlendMode: "screen" }} />
      <Vignette />
      <Flashes s={s} />
      <Header s={s} f={f} />
      <Board s={s} f={f} />
      <Stamp f={f} until={COLD} top="ONLY 1" big="CROSSES" color="#ff5a5c" />
      <Rewind f={f} at={COLD} len={RW + 4} text="30 SECONDS EARLIER" />
      <EndCard f={f} at={END_F} ids={["tal", "ego", "obs"]} tag="tal" />
      <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: flash }} />
      {VOICES.map((v, i) => (<Sequence key={`v${i}`} from={Math.round(v.f * 2)} layout="none"><Audio src={staticFile(`voice/${v.v}.wav`)} volume={0.95} /></Sequence>))}
      {SFX_S.map((q, i) => (<Sequence key={i} from={Math.round(q.f * 2)} layout="none"><Audio src={staticFile(`sfx/${q.file}.wav`)} volume={q.vol} /></Sequence>))}
    </AbsoluteFill>
  );
};
