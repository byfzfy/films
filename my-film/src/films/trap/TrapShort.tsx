// "Instinct vs Overthinking: Who Gets Out?" Collapsing trap room, one chain out. Cinematic camera
// (SHOTS list), slow-mo on the catch, moonbeam + torches, falling tiles. Pure function of the frame.
import { Audio } from "@remotion/media";
import React from "react";
import { AbsoluteFill, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CHARS, CharId, INK, Pose, StickDefs, Vec } from "../wall/rig";
import { Actor, ActorView, Bubble, Burst, Sfx, Sweat, TXT, Vignette, W, H, clamp, ease, hash, headOf, lerp, mk } from "../kit/kit";

// opens straight on the action: the flash + "30 seconds earlier" rewind opening lost viewers (YouTube Studio, 2026-12-21)
const S0 = 0;
const LANDT = 16, GRAB = 120, TOP = 300, OUT = 322, DROP = 466, CATCH = 492, HAUL0 = 508, HAUL1 = 560, SERIOUS = 616, END_S = 652;
const speedAt = (s: number) => { const r = 6; const b = ease((s - DROP + 2 + r) / r) * (1 - ease((s - DROP - 28) / r)); return 1 - 0.74 * b; };
const SCENE: number[] = (() => { const a: number[] = []; let s = 0; while (s < END_S + 100) { a.push(s); s += 0.5 * speedAt(s); } return a; })();
const END_F = S0 + SCENE.findIndex((x) => x >= END_S) / 2;
export const TOTAL = Math.ceil(END_F);
export const TRAP_FRAMES = TOTAL * 2;
const sceneT = (f: number) => {
  const i = (f - S0) * 2, i0 = Math.floor(i);
  return lerp(SCENE[Math.min(i0, SCENE.length - 1)], SCENE[Math.min(i0 + 1, SCENE.length - 1)], i - i0);
};
const filmOf = (s: number) => S0 + SCENE.findIndex((x) => x >= s) / 2;

const LINES: { id: CharId; s: number; len: number; t: string; v: string }[] = [
  { id: "ovr", s: 30, len: 80, t: "WAIT. LET'S THINK THIS THROUGH.", v: "trap-ovr-think" },
  { id: "ins", s: 114, len: 36, t: "NO TIME. MOVE!", v: "trap-ins-move" },
  { id: "ovr", s: 156, len: 52, t: "WHAT IF IT SNAPS?", v: "trap-ovr-snap" },
  { id: "ovr", s: 214, len: 52, t: "WHAT IF IT'S A TRAP?", v: "trap-ovr-trap" },
  { id: "ins", s: OUT, len: 34, t: "COME ON! GRAB IT!", v: "trap-ins-come" },
  { id: "ovr", s: 358, len: 82, t: "99% SAFE...", v: "trap-ovr-math" },
  { id: "ovr", s: 450, len: 30, t: "OKAY. NOW!", v: "trap-ovr-now" },
  { id: "ins", s: HAUL0 + 2, len: 32, t: "HOLD ON!", v: "trap-ins-hold" },
  { id: "ovr", s: 548, len: 66, t: "WHAT IF YOU DROP ME?", v: "trap-ovr-drop" },
  { id: "ins", s: SERIOUS, len: 36, t: "SERIOUSLY?", v: "trap-ins-serious" },
];

// ---- world --------------------------------------------------------------------------------
const S = 1.3;
const FLOOR = 1400, CEIL = 440, SURF = 380, RX0 = 200, RX1 = 1300, HOLE0 = 620, HOLE1 = 780, CHAIN_X = 700, BEAM_Y = 330;
const TW = 110;
const TILE_FALL = [50, 110, 210, DROP, 290, 330, 250, 170, 130, 64];
const tileX = (i: number) => RX0 + i * TW;
const chainEnd = (s: number) => (s < HAUL0 ? 1360 : s < HAUL1 ? lerp(1360, 1110, ease((s - HAUL0) / (HAUL1 - HAUL0))) : 1110);
const OVR_X = 560, INS_X = 690;

const standAt = (id: CharId, x: number, gy: number, face: 1 | -1, lean: number, hands: (sh: Vec) => [Vec, Vec], expr: Pose["expr"], s: number, feet?: [Vec, Vec], extra: Partial<Pose> = {}, bob = 0): Actor => {
  const hipY = gy - 100 * S + Math.sin(s * 0.12) * 1.5 + bob;
  const sh: Vec = [x + Math.sin(lean) * face * 74 * S, hipY - Math.cos(lean) * 74 * S];
  const base: Vec = [x, gy];
  const ft: [Vec, Vec] = feet ?? [[x - 22 * S, gy], [x + 22 * S, gy]];
  return { id, base, scale: S, pose: { ...mk(S, base, [x, hipY], lean, ft, hands(sh), expr, extra), face }, glow: 1 };
};
const fallIn = (id: CharId, x0: number, x1: number, s: number, expr: Pose["expr"]): Actor => {
  const p = clamp(s / LANDT, 0, 1);
  const x = lerp(x0, x1, p), gy = lerp(150, FLOOR, p * p);
  return { ...standAt(id, x, gy, 1, 0, (sh) => [[sh[0] - 60, sh[1] - 110], [sh[0] + 60, sh[1] - 110]], expr, s, [[x - 30, gy - 30], [x + 30, gy - 20]], { squash: 1.15 }), glow: 1.4 };
};

const insState = (s: number): Actor => {
  const sharp: Pose["expr"] = { brow: -0.6, mouth: "grit", eyes: "focus" };
  if (s < LANDT) return fallIn("ins", 720, INS_X, s, { brow: 0.6, mouth: "o", eyes: "wide" });
  if (s < GRAB) {
    const sq = s < LANDT + 8 ? 0.78 + 0.22 * ((s - LANDT) / 8) : 1;
    const look = s > 60 ? 1 : 0;
    return { ...standAt("ins", INS_X, FLOOR, 1, 0.1, (sh) => [[sh[0] - 24, sh[1] + 84], [sh[0] + 26 + look * 4, sh[1] + 80 - look * 150]], sharp, s, undefined, { squash: sq, look: [0.2, -0.9 * look] }), glow: 1.2 };
  }
  if (s < TOP) {
    // hand over hand up the chain, in bursts
    const t = (s - GRAB) / (TOP - GRAB);
    const k = (s - GRAB) / 12, ph = k - Math.floor(k);
    const climb = Math.floor(k) + ease(ph);
    const hipY = lerp(FLOOR - 100 * S, 470, climb / ((TOP - GRAB) / 12));
    const x = CHAIN_X - 18;
    const up = Math.floor(k) % 2 === 0;
    const hA: Vec = [CHAIN_X, hipY - 150 - (up ? ph : 1 - ph) * 50], hB: Vec = [CHAIN_X, hipY - 150 - (up ? 1 - ph : ph) * 50];
    const base: Vec = [x, hipY + 100 * S];
    const pose = mk(S, base, [x, hipY], -0.05, [[CHAIN_X - 4, hipY + 96], [CHAIN_X + 8, hipY + 60]], [hA, hB], sharp, { squash: 1, look: [0, -1] });
    return { id: "ins", base, scale: S, pose: { ...pose, face: 1 }, glow: 1.3 + 0.3 * Math.sin(t * 30) };
  }
  if (s < OUT) {
    // pulls himself over the edge
    const p = ease((s - TOP) / (OUT - TOP));
    const x = lerp(CHAIN_X - 18, 850, p), gy = lerp(470 + 100 * S, SURF, p);
    return { ...standAt("ins", x, gy, 1, 0.5 * (1 - p), (sh) => [[lerp(CHAIN_X, sh[0] - 20, p), lerp(BEAM_Y, sh[1] + 80, p)], [lerp(HOLE1, sh[0] + 24, p), lerp(SURF, sh[1] + 80, p)]], sharp, s), glow: 1.4 };
  }
  // up top, leaning over the hole; hauls the chain; then the deadpan
  const x = 850;
  const hauling = s >= HAUL0 && s < HAUL1;
  const ph = hauling ? Math.sin((s - HAUL0) * 0.5) : 0;
  const dead = s >= SERIOUS;
  const lean = hauling ? -0.25 : 0.45;
  return { ...standAt("ins", x, SURF, -1, lean, (sh) => hauling ? [[CHAIN_X + 40 + ph * 20, BEAM_Y + 10 + ph * 26], [CHAIN_X + 60 - ph * 20, BEAM_Y + 30 - ph * 26]] : s >= OUT && s < HAUL0 ? [[sh[0] - 70, sh[1] + 40], [sh[0] + 10, sh[1] + 80]] : [[CHAIN_X + 50, BEAM_Y + 14], [CHAIN_X + 70, BEAM_Y + 22]], dead ? { brow: -0.2, mouth: "flat", eyes: "dot" } : { brow: -0.5, mouth: hauling ? "grit" : "shout", eyes: "focus" }, s, [[x - 26, SURF], [x + 26, SURF]], { look: dead ? [-0.7, 0.2] : [-0.6, 1] }), glow: 1.3 };
};

const ovrState = (s: number): Actor => {
  const worried: Pose["expr"] = { brow: 0.9 + Math.sin(s * 0.4) * 0.1, mouth: "frown", eyes: "wide" };
  if (s < LANDT) return fallIn("ovr", 660, OVR_X, s, { brow: 0.8, mouth: "o", eyes: "wide" });
  if (s < DROP - 10) {
    // thinking pose: hand on chin, the other tapping the air; head shakes now and then
    const sq = s < LANDT + 8 ? 0.78 + 0.22 * ((s - LANDT) / 8) : 1;
    const tap = Math.sin(s * 0.35) * 12;
    const calc = s >= 340;
    return { ...standAt("ovr", OVR_X, FLOOR, 1, 0.02, (sh) => calc ? [[sh[0] + 40 + tap, sh[1] - 60 + tap], [sh[0] + 20, sh[1] - 4]] : [[sh[0] + 22, sh[1] - 10], [sh[0] + 50 + tap, sh[1] + 30]], { ...worried, mouth: calc ? "flat" : "frown", eyes: calc ? "focus" : "wide" }, s, undefined, { squash: sq, tilt: Math.sin(s * 0.05) * 0.12, look: [0.4 * Math.sin(s * 0.08), -0.5] }), glow: 0.9 };
  }
  if (s < DROP) {
    const c = ease((s - DROP + 10) / 10);
    return { ...standAt("ovr", OVR_X, FLOOR, 1, 0.35 * c, (sh) => [[sh[0] - 40 * c, sh[1] + 70], [sh[0] + 30, sh[1] + 60]], { brow: -0.3, mouth: "grit", eyes: "focus" }, s, undefined, { squash: 1 - 0.2 * c }), glow: 1.2 };
  }
  if (s < CATCH) {
    // the leap for the chain as the tile drops away
    const p = (s - DROP) / (CATCH - DROP);
    const reach = Math.min(1, p * 1.2);
    const handT: Vec = [CHAIN_X, chainEnd(s) - 10];
    const x = lerp(OVR_X, CHAIN_X - 6, ease(p)), hipY = lerp(FLOOR - 100 * S, handT[1] + 170, ease(p)) - Math.sin(p * Math.PI) * 60;
    const base: Vec = [x, hipY + 100 * S];
    const pose = mk(S, base, [x, hipY], 0.3 * (1 - p), [[x - 40, hipY + 110], [x + 10, hipY + 90]], [[lerp(x, handT[0] - 6, reach), lerp(hipY - 120, handT[1], reach)], [lerp(x + 40, handT[0] + 6, reach), lerp(hipY - 110, handT[1] + 4, reach)]], { brow: 0.9, mouth: "shout", eyes: "wide" }, { squash: 1.1 });
    return { id: "ovr", base, scale: S, pose: { ...pose, face: 1 }, glow: 1.6 };
  }
  // hanging from the chain end, swinging gently
  const L = chainEnd(s) - BEAM_Y;
  const ang = 0.12 * Math.exp(-(s - CATCH) / 40) * Math.cos((s - CATCH) * 0.14) + Math.sin(s * 0.05) * 0.015;
  const hand: Vec = [CHAIN_X + Math.sin(ang) * L, BEAM_Y + Math.cos(ang) * L];
  const hipY = hand[1] + 170, x = hand[0] - 4;
  const base: Vec = [x, hipY + 100 * S];
  const kick = Math.sin(s * 0.5) * 12;
  const pose = mk(S, base, [x, hipY], 0, [[x - 12 + kick, hipY + 110], [x + 12 - kick, hipY + 106]], [[hand[0] - 6, hand[1]], [hand[0] + 6, hand[1] + 4]], s >= 548 ? { brow: 1, mouth: "o", eyes: "wide" } : { brow: 0.8, mouth: "grit", eyes: "wide" }, { look: [0.3, -1] });
  return { id: "ovr", base, scale: S, pose: { ...pose, face: 1 }, glow: 1 };
};

// ---- camera -------------------------------------------------------------------------------
type Cam = { x: number; y: number; z: number; r: number; hh?: number };
type Shot = { s0: number; s1: number; a: (s: number) => Cam; b: (s: number) => Cam; e?: (t: number) => number };
const insH = (s: number) => headOf(insState(s));
const ovrH = (s: number) => headOf(ovrState(s));
const SHOTS: Shot[] = [
  { s0: -999, s1: 20, a: () => ({ x: 700, y: 330, z: 1.25, r: 0 }), b: () => ({ x: 740, y: 990, z: 0.97, r: 0, hh: 1 }) },
  { s0: 20, s1: 100, a: () => ({ x: 740, y: 970, z: 0.97, r: 0, hh: 2 }), b: () => ({ x: 720, y: 990, z: 1.06, r: 1, hh: 3 }) },
  { s0: 100, s1: 150, a: () => ({ x: 640, y: 1140, z: 1.7, r: -3, hh: 2 }), b: () => ({ x: 650, y: 1130, z: 1.85, r: -1, hh: 3 }) },
  { s0: 150, s1: TOP, a: (s) => ({ x: 700, y: insH(s)[1] + 150, z: 1.3, r: 2, hh: 3 }), b: (s) => ({ x: 710, y: insH(s)[1] + 150, z: 1.2, r: -2, hh: 4 }) },
  { s0: TOP, s1: 350, a: () => ({ x: 770, y: 470, z: 1.4, r: 0, hh: 2 }), b: () => ({ x: 760, y: 520, z: 1.25, r: -2, hh: 3 }) },
  { s0: 350, s1: 440, a: () => ({ x: 590, y: 1170, z: 1.4, r: 3, hh: 2 }), b: () => ({ x: 585, y: 1150, z: 1.9, r: -3, hh: 3 }) },
  { s0: 440, s1: DROP, a: () => ({ x: 585, y: 1130, z: 2.0, r: -4, hh: 5 }), b: () => ({ x: 600, y: 1115, z: 2.35, r: 4, hh: 9 }), e: (t) => t * t },
  { s0: DROP, s1: CATCH + 8, a: (s) => { const h = ovrH(s); return { x: h[0] + 30, y: h[1] + 40, z: 2.0, r: -8 }; }, b: (s) => { const h = ovrH(s); return { x: h[0] + 20, y: h[1] + 30, z: 1.35, r: 7, hh: 1 }; } },
  { s0: CATCH + 8, s1: 572, a: () => ({ x: 700, y: 1150, z: 1.15, r: 3, hh: 3 }), b: () => ({ x: 730, y: 700, z: 0.96, r: 0, hh: 2 }) },
  { s0: 572, s1: SERIOUS, a: () => ({ x: 730, y: 800, z: 0.86, r: 0, hh: 1 }), b: () => ({ x: 725, y: 820, z: 0.92, r: 1, hh: 1 }) },
  { s0: SERIOUS, s1: END_S + 1, a: (s) => ({ x: insH(s)[0] - 20, y: insH(s)[1] + 60, z: 2.3, r: 0 }), b: (s) => ({ x: insH(s)[0] - 20, y: insH(s)[1] + 50, z: 2.6, r: 0 }) },
];
const shotOf = (s: number) => SHOTS.findIndex((x) => s >= x.s0 && s < x.s1);
const camAt = (s: number): Cam => {
  const sh = SHOTS[shotOf(s)] ?? SHOTS[SHOTS.length - 1];
  const tt = sh.s0 < 0 ? ease(clamp(s / sh.s1, 0, 1)) : (sh.e ?? ease)(clamp((s - sh.s0) / (sh.s1 - sh.s0), 0, 1));
  const A = sh.a(s), B = sh.b(s);
  const hh = lerp(A.hh ?? 0, B.hh ?? 0, tt);
  return { x: lerp(A.x, B.x, tt) + Math.sin(s * 0.31) * hh + Math.sin(s * 0.73) * hh * 0.5, y: lerp(A.y, B.y, tt) + Math.cos(s * 0.27) * hh * 0.8, z: lerp(A.z, B.z, tt), r: lerp(A.r, B.r, tt) + Math.sin(s * 0.19) * hh * 0.08 };
};
const camT = (c: Cam, p = 1) => { const z = 1 + (c.z - 1) * p; const cx = 750 + (c.x - 750) * p, cy = 900 + (c.y - 900) * p; return `translate(540 960) rotate(${c.r}) scale(${z}) translate(${-cx} ${-cy})`; };

// ---- scenery ------------------------------------------------------------------------------
const Outside: React.FC<{ s: number }> = ({ s }) => (
  <g>
    <rect x={-1500} y={-1800} width={4500} height={1800 + SURF + 4} fill="url(#skyG)" />
    {Array.from({ length: 90 }, (_, i) => <circle key={i} cx={-800 + hash(i) * 3200} cy={-1500 + hash(i * 7) * 1800} r={1.5 + hash(i * 3) * 2.5} fill="#fffaf0" opacity={0.2 + 0.5 * Math.abs(Math.sin(s * 0.04 + i))} />)}
    <circle cx={1080} cy={60} r={320} fill="url(#moonGlow)" style={{ mixBlendMode: "screen" }} />
    <circle cx={1080} cy={60} r={90} fill="url(#moonG)" stroke={INK} strokeWidth={7} />
    <path d={`M -1500 ${SURF} ${Array.from({ length: 20 }, (_, i) => `L ${-1500 + i * 240} ${SURF - 120 - hash(i + 2) * 180}`).join(" ")} L 3000 ${SURF} Z`} fill="#1b1533" stroke={INK} strokeWidth={6} />
  </g>
);
const Room: React.FC<{ s: number }> = ({ s }) => (
  <g>
    {/* back wall: stone blocks */}
    <rect x={RX0} y={CEIL} width={RX1 - RX0} height={FLOOR - CEIL + 40} fill="url(#wallG)" />
    {Array.from({ length: 9 }, (_, r) => Array.from({ length: 9 }, (_, c) => { const w = 140, h = 110; const x = RX0 + c * w - (r % 2) * 70; const y = CEIL + r * h; return <rect key={`${r}-${c}`} x={x} y={y} width={w} height={h} fill="none" stroke="#0d0a16" strokeWidth={4} opacity={0.55} />; }))}
    {/* the pit under the floor */}
    <rect x={RX0} y={FLOOR + 10} width={RX1 - RX0} height={1100} fill="url(#pitG)" />
    {Array.from({ length: 14 }, (_, i) => <path key={i} d={`M ${RX0 + 20 + i * 78} 2040 L ${RX0 + 58 + i * 78} 1900 L ${RX0 + 96 + i * 78} 2040 Z`} fill="#241a3a" stroke={INK} strokeWidth={4} />)}
    <ellipse cx={750} cy={1980} rx={600} ry={160} fill="#8b5cff" opacity={0.12 + 0.04 * Math.sin(s * 0.1)} style={{ mixBlendMode: "screen" }} />
    {/* side walls, ceiling slab with the hole, surface */}
    <rect x={-1500} y={SURF} width={RX0 + 1500} height={2400} fill="url(#rockG)" stroke={INK} strokeWidth={7} />
    <rect x={RX1} y={SURF} width={1700} height={2400} fill="url(#rockG)" stroke={INK} strokeWidth={7} />
    <rect x={RX0 - 10} y={SURF} width={HOLE0 - RX0 + 10} height={CEIL - SURF} fill="url(#rockG)" stroke={INK} strokeWidth={7} />
    <rect x={HOLE1} y={SURF} width={RX1 - HOLE1 + 10} height={CEIL - SURF} fill="url(#rockG)" stroke={INK} strokeWidth={7} />
    <path d={`M -1500 ${SURF + 4} L ${HOLE0} ${SURF + 4} M ${HOLE1} ${SURF + 4} L 3000 ${SURF + 4}`} stroke="#b7aaf0" strokeWidth={5} opacity={0.5} />
    {/* moonbeam through the hole, dust motes */}
    <path d={`M ${HOLE0} ${CEIL} L ${HOLE1} ${CEIL} L ${HOLE1 + 160} ${FLOOR} L ${HOLE0 - 120} ${FLOOR} Z`} fill="url(#beamG)" style={{ mixBlendMode: "screen" }} />
    {Array.from({ length: 26 }, (_, i) => { const t = (s * 0.7 + i * 41) % 900; const x = HOLE0 - 40 + hash(i) * 260 + Math.sin(t * 0.03 + i) * 20; return <circle key={i} cx={x} cy={CEIL + t * 1.05} r={2 + hash(i * 3) * 2} fill="#e6ecff" opacity={0.5 * Math.sin((t / 900) * Math.PI)} />; })}
    {/* torches */}
    {[RX0 + 70, RX1 - 70].map((x, i) => { const fl = 0.85 + 0.15 * Math.sin(s * 0.4 + i) * Math.sin(s * 0.23 + i * 2); return <g key={x}><circle cx={x} cy={780} r={260} fill="url(#fireGlow)" opacity={fl} style={{ mixBlendMode: "screen" }} /><rect x={x - 8} y={790} width={16} height={70} fill="#5a4334" stroke={INK} strokeWidth={5} /><path d={`M ${x - 18} 792 Q ${x} ${730 - fl * 20} ${x + 18} 792 Z`} fill="#ffb347" stroke={INK} strokeWidth={4} /></g>; })}
  </g>
);
const Tiles: React.FC<{ s: number }> = ({ s }) => (
  <g>
    {TILE_FALL.map((tf, i) => {
      const t = s - tf;
      if (t > 70) return null;
      const x = tileX(i);
      const wob = t > -12 && t <= 0 ? Math.sin(s * 3 + i) * (1 + t / 12) * 3 : 0;
      const dy = t > 0 ? 0.6 * t * t : 0, rot = t > 0 ? t * (hash(i) - 0.5) * 10 : 0;
      return (
        <g key={i} transform={`translate(${wob} ${dy}) rotate(${rot} ${x + TW / 2} ${FLOOR + 30})`}>
          <rect x={x + 2} y={FLOOR} width={TW - 4} height={60} rx={4} fill="url(#tileG)" stroke={INK} strokeWidth={6} />
          <path d={`M ${x + 8} ${FLOOR + 6} L ${x + TW - 8} ${FLOOR + 6}`} stroke="#d8ccff" strokeWidth={4} opacity={0.55} />
          {t > -30 && <path d={`M ${x + 30} ${FLOOR} l 14 22 l -10 18 l 16 20`} fill="none" stroke="#05040c" strokeWidth={4} />}
        </g>
      );
    })}
  </g>
);
const Chain: React.FC<{ s: number }> = ({ s }) => {
  const end = chainEnd(s);
  const ovr = s >= CATCH ? ovrState(s) : null;
  const tip: Vec = ovr ? [ovr.pose.hands[0][0] + 6, ovr.pose.hands[0][1]] : [CHAIN_X + Math.sin(s * 0.06) * 6, end];
  const n = Math.floor((tip[1] - BEAM_Y) / 26);
  return (
    <g>
      <rect x={HOLE0 - 20} y={BEAM_Y - 14} width={HOLE1 - HOLE0 + 40} height={26} rx={6} fill="#5a4334" stroke={INK} strokeWidth={6} />
      {Array.from({ length: n + 1 }, (_, k) => { const t = k / Math.max(1, n); const x = lerp(CHAIN_X, tip[0], t), y = lerp(BEAM_Y + 10, tip[1], t); return <ellipse key={k} cx={x} cy={y} rx={k % 2 ? 4 : 8} ry={14} fill="none" stroke={INK} strokeWidth={7} />; })}
      {Array.from({ length: n + 1 }, (_, k) => { const t = k / Math.max(1, n); const x = lerp(CHAIN_X, tip[0], t), y = lerp(BEAM_Y + 10, tip[1], t); return <ellipse key={`c${k}`} cx={x} cy={y} rx={k % 2 ? 4 : 8} ry={14} fill="none" stroke="#b9b6c8" strokeWidth={3} />; })}
    </g>
  );
};
const Thoughts: React.FC<{ s: number; head: Vec }> = ({ s, head }) => {
  if (s < 40 || s >= DROP) return null;
  const items = s < 212 ? ["?", "?", "?"] : s < 340 ? ["PLAN A 12%", "PLAN B 34%", "PLAN C ???"] : [];
  return (
    <g>
      {items.map((t, i) => {
        const a = s * 0.05 + (i * Math.PI * 2) / items.length;
        const x = head[0] + Math.cos(a) * 130, y = head[1] - 30 + Math.sin(a) * 50;
        const big = t.length > 2;
        return <g key={i} transform={`translate(${x} ${y})`} opacity={0.95}>{big ? <><rect x={-62} y={-22} width={124} height={36} rx={8} fill="#0d0a16" stroke={CHARS.ovr.main} strokeWidth={3} /><text textAnchor="middle" y={6} fontFamily="Bangers" fontSize={22} fill={CHARS.ovr.light}>{t}</text></> : <text textAnchor="middle" fontFamily="Bangers" fontSize={48} fill={CHARS.ovr.light} stroke={INK} strokeWidth={8} paintOrder="stroke">{t}</text>}</g>;
      })}
      {s >= 340 && (() => {
        return (
          <g transform={`translate(${head[0]} ${head[1] - 40})`}>
            {Array.from({ length: 6 }, (_, i) => <path key={i} d={`M ${-150 + hash(i) * 300} ${-90 + hash(i * 3) * 160} q 30 -20 60 0 t 60 0`} fill="none" stroke={CHARS.ovr.main} strokeWidth={3} opacity={0.5 + 0.3 * Math.sin(s * 0.3 + i)} strokeDasharray={`${((s * 4 + i * 30) % 140)} 200`} />)}
          </g>
        );
      })()}
    </g>
  );
};

// ---- HUD ----------------------------------------------------------------------------------
const Header: React.FC<{ s: number; f: number }> = ({ s, f }) => {
  if (f < S0 || s > 150) return null;
  const z = interpolate(f - S0, [0, 8, 14], [1.3, 0.94, 1], { extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", top: 84, width: W, transform: `scale(${z})`, opacity: interpolate(s, [136, 150], [1, 0], { extrapolateLeft: "clamp" }) }}>
      <div style={{ ...TXT, fontSize: 74, lineHeight: 1 }}><span style={{ color: CHARS.ins.main }}>INSTINCT</span> VS <span style={{ color: CHARS.ovr.main }}>OVERTHINKING</span></div>
      <div style={{ ...TXT, fontSize: 104, lineHeight: 1.05, color: "#ffe14a" }}>WHO GETS OUT?</div>
    </div>
  );
};
const Board: React.FC<{ s: number; f: number }> = ({ s, f }) => {
  if (f < S0 || s < 150 || s >= END_S) return null;
  const rows: { id: CharId; st: string; at: number; c: string }[] = [
    { id: "ins", st: s >= OUT ? "✓ OUT" : "", at: OUT, c: "#7dff8a" },
    { id: "ovr", st: s >= CATCH ? "HANGING ON" : "", at: CATCH, c: "#ffb35a" },
  ];
  return (
    <div style={{ position: "absolute", left: 40, top: 300, display: "flex", flexDirection: "column", gap: 6 }}>
      {rows.map((r) => { const pop = r.st ? 1 + 0.35 * Math.exp(-(s - r.at) / 5) : 1; return <div key={r.id} style={{ ...TXT, textAlign: "left", fontSize: 50, WebkitTextStroke: "7px #0d0a16", transform: `scale(${pop})`, transformOrigin: "left center" }}><span style={{ color: CHARS[r.id].main }}>{CHARS[r.id].name}</span> {r.st && <span style={{ color: r.c }}>{r.st}</span>}</div>; })}
    </div>
  );
};

// ---- sound --------------------------------------------------------------------------------
const SFX_S: Sfx[] = (() => {
  const q: Sfx[] = [];
  const at = (s: number) => filmOf(s);
  q.push({ f: 0, file: "whoosh", vol: 0.7 });
  q.push({ f: at(LANDT), file: "thud", vol: 0.9 }, { f: at(40), file: "rumble", vol: 0.35 }, { f: at(42), file: "drone", vol: 0.14 });
  TILE_FALL.forEach((t) => { if (t !== DROP) q.push({ f: at(t), file: "shatter", vol: 0.24 }); });
  for (let s = GRAB; s < TOP; s += 36) q.push({ f: at(s), file: "lock", vol: 0.14 });
  q.push({ f: at(OUT - 4), file: "whoosh", vol: 0.5 }, { f: at(OUT), file: "ding", vol: 0.5 });
  q.push({ f: at(462), file: "ding", vol: 0.6 }, { f: at(DROP - 2), file: "impact", vol: 1 }, { f: at(DROP + 1), file: "sting", vol: 0.8 }, { f: at(DROP + 3), file: "heartbeat", vol: 0.7 });
  q.push({ f: at(CATCH), file: "clash", vol: 1 }, { f: at(CATCH + 1), file: "lock", vol: 0.8 }, { f: at(CATCH + 6), file: "shatter", vol: 0.4 });
  q.push({ f: at(HAUL0), file: "lock", vol: 0.25 });
  q.push({ f: at(SERIOUS - 1), file: "swipe", vol: 0.5 }, { f: at(END_S), file: "swipe", vol: 0.6 });
  // soft kit (scripts/make-fx.mjs): every repeat uses another take; quieter while somebody talks
  const KIT: Record<string, [string, number, number]> = { whoosh: ["move", 4, 0.7], swipe: ["move", 4, 0.6], thud: ["fall", 6, 0.8], impact: ["hit", 1, 0.8], crack: ["stone", 4, 0.7], shatter: ["stone", 4, 0.7], lock: ["chain", 4, 0.7], clash: ["chain", 4, 1], ding: ["note6", 1, 0.5], tick: ["tick", 3, 0.7], heartbeat: ["heart", 1, 0.8], sting: ["swell", 1, 0.4] };
  const count: Record<string, number> = {};
  const talking = (f: number) => LINES.some((l) => f >= filmOf(l.s) + 1 && f <= filmOf(l.s) + 3 + l.len / 2);
  q.forEach((x) => {
    const k = KIT[x.file];
    if (!k) { x.file = `sfx/${x.file}`; return; }
    const n = (count[k[0]] = (count[k[0]] ?? -1) + 1);
    x.file = `fx/${k[0]}${k[1] > 1 ? n % k[1] : ""}`;
    x.vol *= k[2] * (talking(x.f) ? 0.55 : 1);
  });
  return q.map((x) => ({ ...x, f: Math.round(x.f * 2) / 2 })).filter((x) => x.f >= 0 && x.f < TOTAL).sort((a, b) => a.f - b.f);
})();
const VOICES = [...LINES.map((l) => ({ f: filmOf(l.s) + 3, v: l.v }))];

export const TrapShort: React.FC = () => {
  const f = useCurrentFrame() / 2;
  const s = sceneT(f);
  const inScene = f >= S0;
  const c = camAt(s);
  const sPrev = f < S0 ? s : sceneT(Math.max(S0, f - 0.5));
  const cPrev = shotOf(sPrev) === shotOf(s) ? camAt(sPrev) : c;
  const vel = Math.hypot((c.x - cPrev.x) * c.z, (c.y - cPrev.y) * c.z) + Math.abs(c.z - cPrev.z) * 900;
  const blur = inScene ? clamp((vel - 14) * 0.12, 0, 4) : 0;
  const hit = [LANDT, 40, DROP, CATCH, OUT].reduce((m, e) => m + (s >= e && s < e + 12 ? (e === 40 ? 8 : 15) * Math.exp(-(s - e) / 3.5) : 0), 0) + (s >= 40 && s < DROP ? 1.5 : 0) + (f < 8 ? 14 * (1 - f / 8) : 0);
  const sx = Math.sin(f * 7.3) * hit, sy = Math.cos(f * 9.1) * hit;
  const flash = Math.max(s >= CATCH && s < CATCH + 3 ? 0.55 * (1 - (s - CATCH) / 3) : 0, s >= LANDT && s < LANDT + 3 ? 0.06 * (1 - (s - LANDT) / 3) : 0);
  const ins = insState(s), ovr = ovrState(s);
  const line = inScene ? LINES.find((l) => s >= l.s && s < l.s + l.len) : undefined;
  const toScreen = (p: Vec): Vec => { const r = (c.r * Math.PI) / 180; const dx = (p[0] - c.x) * c.z, dy = (p[1] - c.y) * c.z; return [540 + dx * Math.cos(r) - dy * Math.sin(r), 960 + dx * Math.sin(r) + dy * Math.cos(r)]; };
  return (
    <AbsoluteFill style={{ background: "#05040c" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `translate(${sx}px, ${sy}px)`, filter: blur > 0.4 ? `blur(${blur.toFixed(2)}px)` : undefined }}>
        <defs>
          <StickDefs />
          {(Object.keys(CHARS) as CharId[]).map((id) => <radialGradient key={id} id={`glow-${id}`}><stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.55} /><stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} /></radialGradient>)}
          <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#05041a" /><stop offset="70%" stopColor="#1d1544" /><stop offset="100%" stopColor="#3b2250" /></linearGradient>
          <radialGradient id="moonGlow"><stop offset="0%" stopColor="#b9d0ff" stopOpacity={0.45} /><stop offset="100%" stopColor="#b9d0ff" stopOpacity={0} /></radialGradient>
          <radialGradient id="moonG" cx="0.35" cy="0.3" r="0.8"><stop offset="0%" stopColor="#ffffff" /><stop offset="100%" stopColor="#a9b8e8" /></radialGradient>
          <radialGradient id="fireGlow"><stop offset="0%" stopColor="#ffa040" stopOpacity={0.55} /><stop offset="100%" stopColor="#ffa040" stopOpacity={0} /></radialGradient>
          <linearGradient id="beamG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#c9d8ff" stopOpacity={0.4} /><stop offset="100%" stopColor="#c9d8ff" stopOpacity={0.04} /></linearGradient>
          <linearGradient id="wallG" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor="#3a3058" /><stop offset="100%" stopColor="#15112a" /></linearGradient>
          <linearGradient id="rockG" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor="#5e5486" /><stop offset="100%" stopColor="#1a1530" /></linearGradient>
          <linearGradient id="tileG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#8a7fb6" /><stop offset="100%" stopColor="#3a3058" /></linearGradient>
          <linearGradient id="pitG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#08060f" /><stop offset="100%" stopColor="#140d26" /></linearGradient>
        </defs>
        <rect width={W} height={H} fill="#05040c" />
        <g transform={camT(c, 1)}>
          <Outside s={s} />
          <Room s={s} />
          <Tiles s={s} />
          <Chain s={s} />
          <ActorView a={ovr} f={s} />
          <ActorView a={ins} f={s} />
          <Thoughts s={s} head={headOf(ovr)} />
          <Sweat head={headOf(ovr)} f={s} amt={s > 150 && s < 560 ? 0.9 : 0} s={S} />
          <Burst at={[OVR_X + 40, FLOOR + 10]} age={s - DROP} color={CHARS.ovr.main} n={20} seed={4} big />
          <Burst at={[CHAIN_X, chainEnd(CATCH)]} age={s - CATCH} color="#ffe14a" n={22} seed={9} big />
          <Burst at={[INS_X, FLOOR]} age={s - LANDT} color={CHARS.ins.main} n={12} seed={2} />
        </g>
        {line && (() => {
          const a = line.id === "ins" ? ins : ovr;
          const h = toScreen(headOf(a));
          return <Bubble x={h[0]} y={clamp(h[1] - 130 * c.z - 60, 430, 1380)} text={line.t} color={line.id === "ovr" ? "#6b5a8e" : "#0a8aa8"} age={s - line.s} size={line.t.length > 22 ? 46 : 56} />;
        })()}
      </svg>
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(40,90,140,0.12) 0%, rgba(0,0,0,0) 45%, rgba(255,120,40,0.08) 100%)", mixBlendMode: "screen" }} />
      <Vignette />
      <Header s={s} f={f} />
      {inScene && s >= 340 && s < DROP + 4 && (() => {
        const pct = Math.round(lerp(41, 100, ease((s - 340) / (462 - 340))));
        const done = pct >= 100;
        const pop = 1 + (done ? 0.25 * Math.exp(-(s - 462) / 4) : 0);
        return (
          <div style={{ position: "absolute", left: 40, top: 425, width: 360, transform: `scale(${pop})`, transformOrigin: "left center" }}>
            <div style={{ ...TXT, textAlign: "left", fontSize: 58, color: done ? "#7dff8a" : CHARS.ovr.light, WebkitTextStroke: "8px #0d0a16" }}>SAFE: {pct}%</div>
            <div style={{ height: 22, borderRadius: 11, background: "#0d0a16", border: "5px solid #0d0a16", marginTop: 4 }}><div style={{ width: `${pct}%`, height: "100%", borderRadius: 12, background: done ? "#7dff8a" : CHARS.ovr.main, boxShadow: `0 0 16px ${done ? "#7dff8a" : CHARS.ovr.main}` }} /></div>
          </div>
        );
      })()}
      <Board s={s} f={f} />
      <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: flash }} />
      {VOICES.map((v, i) => (<Sequence key={`v${i}`} from={Math.round(v.f * 2)} layout="none"><Audio src={staticFile(`voice/${v.v}.wav`)} volume={0.95} /></Sequence>))}
      {SFX_S.map((q, i) => (<Sequence key={i} from={Math.round(q.f * 2)} layout="none"><Audio src={staticFile(`${q.file}.wav`)} volume={q.vol} /></Sequence>))}
    </AbsoluteFill>
  );
};
