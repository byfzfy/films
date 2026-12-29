// "Who Escapes the Flood?" 30 s trait battle. Cold open on the climax, rewind, battle, loop end card.
import { Audio } from "@remotion/media";
import React from "react";
import { AbsoluteFill, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CHARS, CharId, INK, Pose, StickDefs, Vec } from "../wall/rig";
import { Actor, ActorView, Bubble, Burst, EndCard, Rewind, Sfx, Stamp, Stars, Sweat, TXT, Vignette, W, H, clamp, ease, flashOf, hash, headOf, lerp, mk, shakeOf } from "../kit/kit";

// ---- timing (logical 30 fps) -----------------------------------------------------------
export const TOTAL = 880;
export const FLOOD_FRAMES = TOTAL * 2;
const COLD = 42, RW = 18, S0 = COLD + RW; // battle scene time s = f - S0
const END_S = 700; // end card at f = S0 + END_S
const DROP = 496;
const TAP0 = 176, TAPN = 12, TAPG = 28; // Discipline taps a brick every 2 beats
const TAP_Y = [1250, 1130, 1320, 1060, 1190, 1010, 1280, 1100, 970, 1220, 1040, 930];
const MOT_QUIT = 336, OBS_FALL = 488, EGO_SWIM = 606, EGO_BONK = 652, DIS_GO = 542, DIS_OUT = 600, SHUT = 604;

const LINES: { id: CharId; s: number; len: number; t: string; v: string }[] = [
  { id: "ego", s: 6, len: 80, t: "THEY ALWAYS RESCUE ME FIRST", v: "flood-ego-relax" },
  { id: "mot", s: 86, len: 46, t: "WE GOT THIS! DIG!", v: "flood-mot-dig" },
  { id: "obs", s: 132, len: 44, t: "DIG. DON'T STOP.", v: "flood-obs-dig" },
  { id: "dis", s: 178, len: 46, t: "FIND THE WEAK BRICK", v: "flood-dis-brick" },
  { id: "mot", s: 286, len: 56, t: "WATER'S AT MY CHIN...", v: "flood-mot-done" },
  { id: "ego", s: 342, len: 90, t: "IS THAT A CAMERA?", v: "flood-ego-camera" },
  { id: "obs", s: 430, len: 60, t: "FASTER! MY HANDS...", v: "flood-obs-faster" },
  { id: "dis", s: DROP + 2, len: 44, t: "THIS ONE MOVES.", v: "flood-dis-moves" },
  { id: "dis", s: 546, len: 50, t: "ONE BRICK AT A TIME", v: "flood-dis-one" },
  { id: "ego", s: 610, len: 46, t: "HEY! WAIT FOR ME!", v: "flood-ego-wait" },
];
const STATUS: { id: CharId; s: number; t: string }[] = [
  { id: "mot", s: MOT_QUIT + 4, t: "GAVE UP" },
  { id: "obs", s: OBS_FALL + 4, t: "BURNT OUT" },
  { id: "dis", s: DIS_OUT, t: "ESCAPED!" },
  { id: "ego", s: EGO_BONK + 6, t: "LEFT BEHIND" },
];

/** film frame -> scene time */
const sceneT = (f: number) => {
  if (f < COLD) return 548 + f * 0.5;
  if (f < S0) return lerp(569, 0, ease((f - COLD) / RW));
  return f - S0;
};

// ---- set -------------------------------------------------------------------------------
const S = 1.75; // character scale
const FLOOR = 1470;
const PIL0 = 712, PIL1 = 780; // stone pillar both diggers attack
const WALL = 112; // left wall face (escape side, away from the YouTube buttons)
const HOLE = { x0: 0, x1: WALL, y0: 876, y1: 988 };
const waterY = (s: number) => interpolate(s, [0, 300, 500, 700, 900], [1462, 1155, 975, 905, 870], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
const gyOf = (s: number) => Math.min(FLOOR, waterY(s) + 353); // feet level: stand, or float with head at the surface

// ---- characters --------------------------------------------------------------------------
type St = { a: Actor; sweat: number; stars: Vec | null };
const body = (id: CharId, x: number, gy: number, face: 1 | -1, lean: number, hands: (sh: Vec, hipY: number) => [Vec, Vec], expr: Pose["expr"], s: number, extra: Partial<Pose> = {}): Actor => {
  const floating = gy < FLOOR - 1;
  const kick = floating ? Math.sin(s * 0.3) * 14 : 0;
  const hipY = gy - 100 * S + (floating ? 0 : Math.sin(s * 0.12) * 2);
  const sh: Vec = [x + Math.sin(lean) * face * 74 * S, hipY - Math.cos(lean) * 74 * S];
  const base: Vec = [x, gy];
  const feet: [Vec, Vec] = [[x - face * 22 * S + kick, gy - (floating ? 10 : 0)], [x + face * 18 * S - kick, gy - (floating ? 4 : 0)]];
  return { id, base, scale: S, pose: { ...mk(S, base, [x, hipY], lean, feet, hands(sh, hipY), expr, extra), face }, glow: 1 };
};
const tread = (s: number, k = 1) => (sh: Vec): [Vec, Vec] => [[sh[0] - 70 + Math.sin(s * 0.25) * 22 * k, sh[1] + 60 + Math.cos(s * 0.25) * 10 * k], [sh[0] + 70 - Math.sin(s * 0.25) * 22 * k, sh[1] + 60 - Math.cos(s * 0.25) * 10 * k]];

const egoState = (s: number): St => {
  const gy = gyOf(s);
  let x = 400;
  if (s >= EGO_SWIM) x = lerp(400, 200, ease((s - EGO_SWIM) / (EGO_BONK - EGO_SWIM)));
  if (s >= EGO_BONK) x = 200 + 46 * Math.sin(clamp((s - EGO_BONK) / 12, 0, 1) * Math.PI * 0.5);
  const smug: Pose["expr"] = { brow: -0.3, mouth: "smirk", eyes: "dot" };
  if (s >= EGO_BONK) {
    const a = body("ego", x, gy, -1, -0.15, tread(s, 0.4), { brow: 0.9, mouth: "o", eyes: "x" }, s, { tilt: -0.3 });
    return { a: { ...a, crown: true, glow: 0.7 }, sweat: 0, stars: headOf(a) };
  }
  if (s >= EGO_SWIM) {
    const st = s * 0.5;
    const a = body("ego", x, gy, -1, 0.5, (sh) => [[sh[0] - 90 + Math.cos(st) * 60, sh[1] - 20 + Math.sin(st) * 40], [sh[0] - 90 - Math.cos(st) * 60, sh[1] - 20 - Math.sin(st) * 40]], { brow: 1, mouth: "shout", eyes: "wide" }, s);
    return { a: { ...a, crown: true }, sweat: 1, stars: null };
  }
  if (s >= 342 && s < 440) {
    // posing for the "camera"
    const wave = Math.sin(s * 0.5) * 20;
    const a = body("ego", x, gy, 1, -0.12, (sh, hy) => [[sh[0] - 40, hy - 12], [sh[0] + 60 + wave, sh[1] - 120]], { brow: -0.5, mouth: "grin", eyes: "closed" }, s, { look: [0.3, -0.4] });
    return { a: { ...a, crown: true, glow: 1.3 }, sweat: 0, stars: null };
  }
  const floating = gy < FLOOR - 1;
  const a = body("ego", x, gy, 1, -0.08, floating ? (sh, hy) => [[sh[0] - 44, hy - 14], [sh[0] + 40 + Math.sin(s * 0.25) * 18, sh[1] + 70]] : (sh, hy) => [[sh[0] - 44, hy - 14], [sh[0] + 44, hy - 10]], smug, s);
  return { a: { ...a, crown: true }, sweat: 0, stars: null };
};

const digHands = (sh: Vec, face: 1 | -1, target: number, ph: number, amp: number): [Vec, Vec] => {
  const j1 = Math.max(0, Math.sin(ph)), j2 = Math.max(0, Math.sin(ph + Math.PI));
  return [[target - face * (40 + 70 * (1 - j1) * amp), sh[1] + 10 - 30 * j1], [target - face * (40 + 70 * (1 - j2) * amp), sh[1] + 34 - 30 * j2]];
};
const motPhase = (s: number) => { const t = Math.max(0, s - 90); return t * 0.55 - Math.max(0, t - 120) ** 2 * 0.0011; };
const motState = (s: number): St => {
  const gy = gyOf(s);
  const x = 590;
  if (s >= MOT_QUIT) {
    const k = ease((s - MOT_QUIT) / 14);
    const a = body("mot", x + 10 * k, gy, 1, lerp(0.3, -0.25, k), (sh) => [[sh[0] - 110, sh[1] + 40 + Math.sin(s * 0.08) * 6], [sh[0] + 100, sh[1] + 30 - Math.sin(s * 0.08) * 6]], { brow: 1, mouth: "frown", eyes: "closed" }, s, { tilt: -0.45 * k });
    return { a: { ...a, glow: lerp(1, 0.3, k) }, sweat: 0, stars: null };
  }
  if (s < 90) {
    const a = body("mot", x, gy, 1, 0.12, (sh) => [[sh[0] - 20, sh[1] - 110 + Math.sin(s * 0.4) * 10], [sh[0] + 40, sh[1] - 120]], { brow: -0.2, mouth: "grin", eyes: "wide" }, s);
    return { a: { ...a, glow: 1.3 }, sweat: 0, stars: null };
  }
  const tired = clamp((s - 220) / 110, 0, 1);
  const a = body("mot", x, gy, 1, 0.3 + 0.12 * tired, (sh) => digHands(sh, 1, PIL0 - 4, motPhase(s), 1 - 0.5 * tired), { brow: tired - 0.3, mouth: tired > 0.5 ? "frown" : "grin", eyes: tired > 0.85 ? "closed" : "dot" }, s);
  return { a: { ...a, glow: 1.2 - 0.5 * tired }, sweat: tired, stars: null };
};

const obsPhase = (s: number) => { const t = Math.max(0, s - 136); return t * 0.6 + t * t * 0.0012; };
const obsState = (s: number): St => {
  const gy = gyOf(s);
  const x = 915;
  if (s >= OBS_FALL) {
    const k = ease((s - OBS_FALL) / 12);
    const a = body("obs", x, gy, -1, lerp(0.35, 0.55, k), (sh) => [[sh[0] - 30, sh[1] + 120], [sh[0] + 20, sh[1] + 126]], { brow: 1, mouth: "o", eyes: "x" }, s, { tilt: 0.6 * k });
    return { a: { ...a, glow: lerp(1.4, 0.3, k) }, sweat: 0, stars: s > OBS_FALL + 8 ? headOf(a) : null };
  }
  if (s < 136) {
    const a = body("obs", x, gy, -1, 0.2, (sh) => [[sh[0] - 50, sh[1] + 50], [sh[0] - 70, sh[1] + 30]], { brow: -1, mouth: "grit", eyes: "dot" }, s);
    return { a, sweat: 0, stars: null };
  }
  const fury = clamp((s - 136) / 340, 0, 1);
  const a = body("obs", x, gy, -1, 0.35, (sh) => digHands(sh, -1, PIL1 + 4, obsPhase(s), 1), { brow: -1, mouth: Math.sin(obsPhase(s)) > 0 ? "shout" : "grit", eyes: fury > 0.8 ? "wide" : "dot" }, s);
  return { a: { ...a, glow: 1 + 0.6 * fury }, sweat: fury, stars: null };
};

const tapOf = (s: number) => { for (let k = TAPN - 1; k >= 0; k--) { const t = TAP0 + k * TAPG; if (s >= t - 10) return { k, age: s - t }; } return null; };
const disState = (s: number): St => {
  const gy = gyOf(s);
  const x = 255;
  if (s >= DIS_GO) {
    // dives into the tunnel
    const k = ease((s - DIS_GO) / (DIS_OUT - DIS_GO));
    const bx = lerp(x, -120, k), by = lerp(gy, HOLE.y1 + 40, Math.min(1, k * 1.6));
    const a = body("dis", bx, by, -1, lerp(0.2, 1.35, Math.min(1, k * 2)), (sh) => [[sh[0] - 90, sh[1] - 6], [sh[0] - 100, sh[1] + 14]], { brow: -0.4, mouth: "smile", eyes: "focus" }, s);
    return { a: { ...a, glow: 1.6, hidden: s >= DIS_OUT }, sweat: 0, stars: null };
  }
  const tp = tapOf(s);
  let reach = 0, ty = 1100;
  if (tp) { ty = TAP_Y[tp.k]; reach = tp.age < 0 ? 1 - Math.abs(tp.age) / 10 * 0.6 : Math.max(0, 1 - tp.age / 14); }
  if (s >= DROP - 4) { ty = TAP_Y[TAPN - 1]; reach = 1; }
  const push = s >= DROP ? Math.min(1, (s - DROP) / 6) * 26 : 0;
  const a = body("dis", x, gy, -1, 0.15, (sh) => [[sh[0] - 30, sh[1] + 70], [lerp(sh[0] - 50, WALL + 6 - push, reach), lerp(sh[1] + 60, ty, reach)]], { brow: -0.45, mouth: s >= DROP ? "smile" : "flat", eyes: "focus" }, s, { look: [0.8, (ty - 1000) / 300] });
  return { a: { ...a, glow: 1.15 + 0.6 * (s >= DROP ? 1 : reach * 0.4) }, sweat: 0, stars: null };
};
const stateOf = (id: CharId, s: number) => (id === "ego" ? egoState(s) : id === "mot" ? motState(s) : id === "obs" ? obsState(s) : disState(s));
const CAST: CharId[] = ["ego", "mot", "obs", "dis"];

// ---- scenery -----------------------------------------------------------------------------
const Cell: React.FC<{ s: number }> = ({ s }) => {
  const fl = 0.85 + 0.15 * Math.sin(s * 0.7) * Math.sin(s * 0.23);
  return (
    <g>
      <rect width={W} height={H} fill="url(#wallG)" />
      {Array.from({ length: 22 }, (_, r) => Array.from({ length: 9 }, (_, c) => {
        const y = 330 + r * 56, x = c * 130 - (r % 2) * 65;
        return <rect key={`${r}-${c}`} x={x + 3} y={y + 3} width={124} height={50} rx={6} fill={`rgba(${70 + hash(r * 9 + c) * 25},${58 + hash(r + c * 7) * 18},${96 + hash(r * c) * 20},0.55)`} stroke="#0d0a16" strokeWidth={3} />;
      }))}
      {/* barred window with moonlight */}
      <path d="M 330 330 L 550 330 L 880 1470 L 20 1470 Z" fill="url(#beam)" opacity={0.55} style={{ mixBlendMode: "screen" }} />
      <rect x={370} y={370} width={140} height={110} rx={10} fill="#a9c8ff" stroke={INK} strokeWidth={8} />
      {[0, 1, 2, 3].map((i) => <rect key={i} x={390 + i * 30} y={370} width={9} height={110} fill={INK} />)}
      {/* torch */}
      <ellipse cx={985} cy={760} rx={260} ry={260} fill="url(#torch)" opacity={0.7 * fl} style={{ mixBlendMode: "screen" }} />
      <rect x={972} y={770} width={26} height={70} rx={6} fill="#5b3a22" stroke={INK} strokeWidth={5} />
      <path d={`M 985 ${705 - 8 * fl} Q 962 748 975 772 L 995 772 Q 1008 748 985 ${705 - 8 * fl} Z`} fill="#ffb347" stroke={INK} strokeWidth={4} />
      {/* pillar */}
      <rect x={PIL0} y={300} width={PIL1 - PIL0} height={FLOOR - 300} fill="url(#pillar)" stroke={INK} strokeWidth={7} />
      {Array.from({ length: 12 }, (_, i) => <path key={i} d={`M ${PIL0} ${360 + i * 92} L ${PIL1} ${360 + i * 92}`} stroke={INK} strokeWidth={4} />)}
      {/* floor */}
      <rect x={0} y={FLOOR} width={W} height={H - FLOOR} fill="url(#floorG)" />
      <path d={`M 0 ${FLOOR} L ${W} ${FLOOR}`} stroke="#6e6290" strokeWidth={4} />
      <rect x={0} y={0} width={W} height={330} fill="#07060e" />
    </g>
  );
};
const PillarCracks: React.FC<{ s: number }> = ({ s }) => {
  const n = clamp(Math.floor((s - 100) / 30), 0, 10);
  return <g>{Array.from({ length: n }, (_, i) => { const left = i % 2 === 0; const y = 960 + hash(i * 5) * 260; const x = left ? PIL0 : PIL1; const d = left ? 1 : -1; return <path key={i} d={`M ${x} ${y} l ${d * 16} ${-10} l ${d * 8} 14 l ${d * 12} -6`} stroke={INK} strokeWidth={3.5} fill="none" />; })}</g>;
};
const RightWall: React.FC<{ s: number }> = ({ s }) => {
  const open = s >= DROP + 2 && s < SHUT + 8 ? 1 : 0;
  const shutK = s >= SHUT ? clamp((s - SHUT) / 8, 0, 1) : 0;
  const tested = TAP_Y.slice(0, TAPN - 1).map((y, k) => ({ y, t: TAP0 + k * TAPG })).filter((q) => s >= q.t);
  const lightK = open ? clamp((s - DROP - 2) / 6, 0, 1) : 0;
  return (
    <g>
      <path fillRule="evenodd" d={`M 0 300 L ${WALL} 300 L ${WALL} ${H} L 0 ${H} Z ${open || shutK ? `M ${HOLE.x0} ${HOLE.y0} L ${HOLE.x0} ${HOLE.y1} L ${HOLE.x1} ${HOLE.y1} L ${HOLE.x1} ${HOLE.y0} Z` : ""}`} fill="url(#rwall)" stroke={INK} strokeWidth={7} />
      {Array.from({ length: 20 }, (_, r) => { const y = 330 + r * 60; if (open && y + 56 > HOLE.y0 && y < HOLE.y1) return null; return <path key={r} d={`M 0 ${y} L ${WALL} ${y}`} stroke={INK} strokeWidth={4} />; })}
      {(open > 0 || shutK > 0) && (
        <g>
          <rect x={HOLE.x0} y={HOLE.y0} width={HOLE.x1 - HOLE.x0} height={HOLE.y1 - HOLE.y0} fill="#ffe9a8" opacity={0.95 * lightK * (1 - shutK)} />
          <ellipse cx={HOLE.x1} cy={(HOLE.y0 + HOLE.y1) / 2} rx={260} ry={200} fill="url(#sun)" opacity={lightK * (1 - shutK)} style={{ mixBlendMode: "screen" }} />
          {shutK > 0 && <rect x={HOLE.x0} y={HOLE.y0} width={HOLE.x1 - HOLE.x0} height={(HOLE.y1 - HOLE.y0) * shutK} fill="url(#rwall)" stroke={INK} strokeWidth={6} />}
        </g>
      )}
      {/* tested bricks: red X; the weak one glows */}
      {tested.map((q, i) => <g key={i} opacity={clamp((s - q.t) / 4, 0, 1) * 0.9}><path d={`M ${WALL - 36} ${q.y - 14} l 24 24 m 0 -24 l -24 24`} stroke="#ff4a3d" strokeWidth={6} strokeLinecap="round" style={{ filter: "drop-shadow(0 0 6px #ff4a3d)" }} /></g>)}
      {s >= TAP0 + (TAPN - 1) * TAPG && s < DROP + 2 && <rect x={WALL - 64} y={TAP_Y[TAPN - 1] - 26} width={60} height={50} rx={6} fill="#317bff" opacity={0.35 + 0.35 * Math.sin(s * 0.8)} style={{ filter: "drop-shadow(0 0 14px #317bff)" }} transform={`translate(${Math.sin(s * 2.1) * 2} 0)`} />}
    </g>
  );
};
const Water: React.FC<{ s: number }> = ({ s }) => {
  const wy = waterY(s);
  const pts = Array.from({ length: 28 }, (_, i) => { const x = (i / 27) * W; return `${x.toFixed(0)},${(wy + Math.sin(x * 0.018 + s * 0.16) * 7 + Math.sin(x * 0.041 - s * 0.11) * 4).toFixed(1)}`; });
  return (
    <g>
      <polygon points={`0,${H} ${pts.join(" ")} ${W},${H}`} fill="url(#waterG)" />
      <polyline points={pts.join(" ")} fill="none" stroke="#bdf0ff" strokeWidth={6} opacity={0.85} />
      {Array.from({ length: 10 }, (_, i) => { const t = (s * 1.3 + i * 23) % 60; return <circle key={i} cx={60 + hash(i) * 900} cy={FLOOR - t * ((FLOOR - wy) / 60)} r={5 + hash(i + 3) * 6} fill="none" stroke="#bdf0ff" strokeWidth={2.5} opacity={0.5 * (1 - t / 60)} />; })}
    </g>
  );
};

// ---- HUD ---------------------------------------------------------------------------------
const Header: React.FC<{ f: number; s: number }> = ({ f, s }) => {
  if (f < S0) return null;
  const a = f - S0;
  const z = interpolate(a, [0, 8, 14], [1.25, 0.95, 1], { extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", top: 80, width: W, transform: `scale(${z})`, opacity: interpolate(s, [END_S - 16, END_S], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }}>
      <div style={{ ...TXT, fontSize: 96, lineHeight: 1 }}>WHO ESCAPES</div>
      <div style={{ ...TXT, fontSize: 112, lineHeight: 1, color: "#7fd4ff" }}>THE FLOOD?</div>
    </div>
  );
};
const Click: React.FC<{ s: number }> = ({ s }) => {
  const a = s - DROP;
  if (a < 0 || a > 34) return null;
  const k = interpolate(a, [0, 4, 9], [0.4, 1.25, 1], { extrapolateRight: "clamp" });
  return <div style={{ position: "absolute", top: 400, width: W, transform: `scale(${k}) rotate(-6deg)`, opacity: interpolate(a, [0, 2, 26, 34], [0, 1, 1, 0]) }}><div style={{ ...TXT, fontSize: 170, color: "#9cc2ff", textShadow: "0 0 40px #317bff, 0 8px 0 rgba(0,0,0,.6)" }}>CLICK!</div></div>;
};

// ---- sound --------------------------------------------------------------------------------
const SFX_S: Sfx[] = (() => {
  const q: Sfx[] = [];
  q.push({ f: 0, file: "wave", vol: 0.8 }, { f: 0, file: "impact", vol: 1 }, { f: 2, file: "rumble", vol: 0.7 });
  q.push({ f: COLD, file: "swipe", vol: 0.7 }, { f: COLD + 2, file: "glitch", vol: 0.5 }, { f: S0, file: "wave", vol: 0.6 }, { f: S0 + 2, file: "rumble", vol: 0.5 });
  const sc = (s: number) => s + S0;
  for (let s = 100; s < MOT_QUIT; s += 28) q.push({ f: sc(s), file: "thud", vol: 0.22 });
  for (let s = 150; s < OBS_FALL; s += s > 380 ? 9 : 14) q.push({ f: sc(s), file: "thud", vol: 0.2 });
  for (let k = 0; k < TAPN; k++) q.push({ f: sc(TAP0 + k * TAPG), file: k === TAPN - 1 ? "tock" : "tick", vol: k === TAPN - 1 ? 0.6 : 0.35 });
  q.push({ f: sc(MOT_QUIT), file: "bubble", vol: 0.6 }, { f: sc(MOT_QUIT + 2), file: "impact", vol: 0.55 });
  q.push({ f: sc(OBS_FALL), file: "crack", vol: 0.8 }, { f: sc(OBS_FALL + 1), file: "impact", vol: 0.9 }, { f: sc(OBS_FALL + 4), file: "wave", vol: 0.5 });
  q.push({ f: sc(DROP - 2), file: "impact", vol: 1 }, { f: sc(DROP), file: "lock", vol: 0.9 }, { f: sc(DROP + 1), file: "sting", vol: 0.7 }, { f: sc(DROP + 4), file: "rumble", vol: 0.7 });
  q.push({ f: sc(DIS_GO), file: "whoosh", vol: 0.6 }, { f: sc(SHUT + 6), file: "thud", vol: 1 }, { f: sc(SHUT + 7), file: "impact", vol: 0.8 });
  q.push({ f: sc(EGO_SWIM), file: "wave", vol: 0.5 }, { f: sc(EGO_BONK), file: "clash", vol: 0.9 }, { f: sc(EGO_BONK + 1), file: "impact", vol: 0.9 }, { f: sc(EGO_BONK + 8), file: "bubble", vol: 0.5 });
  q.push({ f: sc(END_S), file: "swipe", vol: 0.6 });
  return q.filter((x) => x.f >= 0 && x.f < TOTAL).sort((a, b) => a.f - b.f);
})();
const VOICES = [...LINES.map((l) => ({ f: l.s + S0 + 4, v: l.v })), { f: S0 + END_S + 8, v: "wall-nar-which" }];

const FAIL_S = [MOT_QUIT, OBS_FALL, DROP, SHUT + 6, EGO_BONK];

export const FloodShort: React.FC = () => {
  const f = useCurrentFrame() / 2;
  const s = sceneT(f);
  const inScene = f >= S0;
  const shakeF = [0, COLD, ...FAIL_S.map((x) => x + S0)];
  const shake = shakeOf(f, shakeF, 15);
  const sx = Math.sin(f * 7.3) * shake, sy = Math.cos(f * 9.1) * shake;
  const flash = flashOf(f, [0, ...[OBS_FALL, DROP, EGO_BONK].map((x) => x + S0)], 0.5);
  const zoomK = s >= DROP && s < DIS_OUT + 20 && inScene ? Math.sin(clamp((s - DROP) / (DIS_OUT + 20 - DROP), 0, 1) * Math.PI) : 0;
  const zoom = 1 + 0.1 * zoomK + (f < COLD ? 0.06 * (1 - f / COLD) : 0);
  const states = CAST.map((id) => ({ id, st: stateOf(id, s) }));
  const fails = [
    { s: MOT_QUIT, at: headOf(states[1].st.a), c: CHARS.mot.main },
    { s: OBS_FALL, at: headOf(states[2].st.a), c: CHARS.obs.main },
    { s: EGO_BONK, at: [130, 930] as Vec, c: "#ffffff" },
    { s: DROP, at: [WALL, TAP_Y[TAPN - 1]] as Vec, c: "#7fb4ff" },
  ];
  const line = LINES.find((l) => s >= l.s && s < l.s + l.len && inScene);
  return (
    <AbsoluteFill style={{ background: "#05040c" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `translate(${sx}px, ${sy}px) scale(${zoom})`, transformOrigin: "300px 1000px" }}>
        <defs>
          <StickDefs />
          {(Object.keys(CHARS) as CharId[]).map((id) => <radialGradient key={id} id={`glow-${id}`}><stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.55} /><stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} /></radialGradient>)}
          <linearGradient id="wallG" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor="#2d2548" /><stop offset="100%" stopColor="#120e22" /></linearGradient>
          <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#a9c8ff" stopOpacity={0.35} /><stop offset="100%" stopColor="#a9c8ff" stopOpacity={0} /></linearGradient>
          <radialGradient id="torch"><stop offset="0%" stopColor="#ff9c3a" stopOpacity={0.7} /><stop offset="100%" stopColor="#ff9c3a" stopOpacity={0} /></radialGradient>
          <radialGradient id="sun"><stop offset="0%" stopColor="#fff1b8" stopOpacity={0.9} /><stop offset="100%" stopColor="#ffd36a" stopOpacity={0} /></radialGradient>
          <linearGradient id="pillar" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stopColor="#9a8fc0" /><stop offset="55%" stopColor="#6a5f8e" /><stop offset="100%" stopColor="#3a3156" /></linearGradient>
          <linearGradient id="rwall" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stopColor="#4a4066" /><stop offset="100%" stopColor="#1d1830" /></linearGradient>
          <linearGradient id="floorG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#2a2340" /><stop offset="100%" stopColor="#07060e" /></linearGradient>
          <linearGradient id="waterG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#3aa8e8" stopOpacity={0.32} /><stop offset="100%" stopColor="#0b2a5a" stopOpacity={0.8} /></linearGradient>
        </defs>
        <Cell s={s} />
        <PillarCracks s={s} />
        {states.map(({ id, st }) => <ActorView key={id} a={st.a} f={s} />)}
        <RightWall s={s} />
        {states.map(({ id, st }) => (st.stars ? <Stars key={`st${id}`} at={[st.stars[0], st.stars[1] - 70]} f={s} r={70} /> : null))}
        {states.map(({ id, st }) => (!st.a.hidden ? <Sweat key={`sw${id}`} head={headOf(st.a)} f={s} amt={st.sweat} s={1.7} /> : null))}
        <Water s={s} />
        {fails.map((q, i) => <Burst key={i} at={q.at} age={s - q.s} color={q.c} n={22} seed={i * 17 + 3} big />)}
        {inScene && STATUS.filter((q) => s >= q.s).map((q) => {
          const slot: Record<string, Vec> = { dis: [240, 565], ego: [330, 630], mot: [600, 565], obs: [810, 630] };
          const [hx, hy] = slot[q.id];
          const a = s - q.s;
          return <g key={q.id} transform={`translate(${hx} ${hy}) scale(${0.6 + 0.4 * ease(a / 6) + 0.15 * Math.exp(-Math.max(0, a - 6) / 5)})`} opacity={clamp(a / 4, 0, 1)}><text textAnchor="middle" fontFamily="Bangers" fontSize={60} fill={CHARS[q.id].main} stroke={INK} strokeWidth={11} paintOrder="stroke" letterSpacing={2}>{q.t}</text></g>;
        })}
        {line && (() => {
          const st = states.find((x) => x.id === line.id)!.st;
          const h = headOf(st.a);
          const y = line.id === "dis" && s >= DIS_GO ? 800 : clamp(h[1] - 160, 720, 980);
          return <Bubble x={line.id === "dis" && s >= DIS_GO ? 330 : h[0]} y={y} text={line.t} color={CHARS[line.id].main} age={s - line.s} size={58} />;
        })()}
      </svg>
      <Vignette />
      <Header f={f} s={s} />
      <Stamp f={f} until={COLD} top="ONLY 1" big="GETS OUT" color="#7fd4ff" />
      <Rewind f={f} at={COLD} len={RW + 4} text="20 SECONDS EARLIER" />
      {inScene && <Click s={s} />}
      <EndCard f={f} at={S0 + END_S} ids={["ego", "mot", "obs", "dis"]} tag="ego" />
      <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: flash }} />
      {VOICES.map((v, i) => (<Sequence key={`v${i}`} from={Math.round(v.f * 2)} layout="none"><Audio src={staticFile(`voice/${v.v}.wav`)} volume={0.95} /></Sequence>))}
      {SFX_S.map((q, i) => (<Sequence key={i} from={Math.round(q.f * 2)} layout="none"><Audio src={staticFile(`sfx/${q.file}.wav`)} volume={q.vol} /></Sequence>))}
    </AbsoluteFill>
  );
};
