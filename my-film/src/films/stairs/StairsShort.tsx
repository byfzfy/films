// "Discipline vs Talent: Who Actually Wins?" 28 s. Cold open on Talent's tumble, rewind 100 days, climb, loop end card.
import { Audio } from "@remotion/media";
import React from "react";
import { AbsoluteFill, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CHARS, CharId, INK, Pose, StickDefs, Vec } from "../wall/rig";
import { Actor, ActorView, Bubble, Burst, EndCard, Rewind, Sfx, Stamp, Stars, Sweat, TXT, Vignette, W, H, clamp, ease, flashOf, hash, headOf, lerp, mk, shakeOf } from "../kit/kit";

export const TOTAL = 830;
export const STAIRS_FRAMES = TOTAL * 2;
const COLD = 42, RW = 18, S0 = COLD + RW;
const END_S = 650;
const STEP0 = 110, STEPG = 36, N = 12; // Discipline: one step every ~2.5 beats; top at s = 542
const TOP_S = STEP0 + (N - 1) * STEPG + 14;
const TJ = [86, 104, 122]; // Talent's 3 big jumps
const TJ_TO = [3, 6, 8];
const NAP = 150, WAKE = 432, STAND = 470, LEAP = 545, HIT = 556, BOTTOM = 604, FLAG = 562;

const LINES: { id: CharId; s: number; len: number; t: string; v: string }[] = [
  { id: "tal", s: 4, len: 76, t: "BORN FOR THIS.", v: "stairs-tal-born" },
  { id: "dis", s: 96, len: 44, t: "ONE STEP A DAY.", v: "stairs-dis-day" },
  { id: "tal", s: 158, len: 86, t: "TOO EASY. NAP TIME.", v: "stairs-tal-nap" },
  { id: "dis", s: 262, len: 50, t: "SAME TIME TOMORROW.", v: "stairs-dis-again" },
  { id: "tal", s: WAKE, len: 76, t: "WAIT... WHERE IS HE?", v: "stairs-tal-where" },
  { id: "tal", s: 509, len: 70, t: "I'LL SKIP TEN STEPS!", v: "stairs-tal-skip" },
  { id: "dis", s: FLAG + 4, len: 62, t: "DAY 100. MADE IT.", v: "stairs-dis-top" },
];
const sceneT = (f: number) => (f < COLD ? 574 + f * 0.5 : f < S0 ? lerp(595, 0, ease((f - COLD) / RW)) : f - S0);

// ---- stairs -------------------------------------------------------------------------------
const S = 1.2;
const X0 = 200, Y0 = 1440, SW = 55, SH = 62; // step k top surface: y = Y0 - k*SH, from x = X0 + k*SW
const TOPX1 = 955;
const stepX = (k: number) => X0 + (k + 0.5) * SW;
const stepY = (k: number) => Y0 - k * SH;
const surfY = (x: number) => { if (x < X0) return Y0; const k = Math.min(N, Math.floor((x - X0) / SW)); return stepY(k); };

type St = { a: Actor; sweat: number; stars: Vec | null; zzz?: Vec };
const standAt = (id: CharId, x: number, gy: number, face: 1 | -1, lean: number, hands: (sh: Vec, hipY: number) => [Vec, Vec], expr: Pose["expr"], s: number, feet?: [Vec, Vec], extra: Partial<Pose> = {}): Actor => {
  const hipY = gy - 100 * S + Math.sin(s * 0.12) * 1.5;
  const sh: Vec = [x + Math.sin(lean) * face * 74 * S, hipY - Math.cos(lean) * 74 * S];
  const base: Vec = [x, gy];
  const ft: [Vec, Vec] = feet ?? [[x - face * 20 * S, surfY(x - face * 20 * S)], [x + face * 16 * S, surfY(x + face * 16 * S)]];
  return { id, base, scale: S, pose: { ...mk(S, base, [x, hipY], lean, ft, hands(sh, hipY), expr, extra), face }, glow: 1 };
};

// Discipline: step k at STEP0 + k*STEPG
const disStep = (s: number) => clamp(Math.floor((s - STEP0) / STEPG) + 1, 0, N);
const disState = (s: number): St => {
  const calm: Pose["expr"] = { brow: -0.45, mouth: "flat", eyes: "focus" };
  if (s >= TOP_S) {
    // on top: plant the flag, then arms up
    const x = 905, gy = stepY(N);
    const up = s >= FLAG ? ease((s - FLAG) / 10) : 0;
    const j = s >= FLAG + 12 ? Math.max(0, Math.sin((s - FLAG - 12) * 0.22)) * 16 : 0;
    const a = standAt("dis", x, gy - j, 1, 0.02, (sh) => [[lerp(sh[0] - 20, sh[0] - 50, up), lerp(sh[1] + 80, sh[1] - 110, up)], [lerp(sh[0] + 40, sh[0] + 56, up), lerp(sh[1] + 70, sh[1] - 116, up)]], { brow: -0.4, mouth: up > 0 ? "grin" : "smile", eyes: "focus" }, s, [[x - 24, gy - j], [x + 24, gy - j]], { squash: j > 0 ? 1.04 : 1 });
    return { a: { ...a, glow: 1.3 + 0.6 * up }, sweat: 0, stars: null };
  }
  const k = disStep(s);
  const t0 = STEP0 + (k - 1) * STEPG;
  const p = k > 0 ? ease((s - t0) / 14) : 0;
  const xa = stepX(Math.max(0, k - 1)), ya = stepY(Math.max(0, k - 1));
  const xb = stepX(k), yb = stepY(k);
  const x = k > 0 ? lerp(xa, xb, p) : stepX(0) - 70;
  const gy = k > 0 ? lerp(ya, yb, p) - Math.sin(p * Math.PI) * 14 : Y0;
  const front: Vec = k > 0 ? [lerp(xa + 14, xb + 14, ease(p * 1.6)), lerp(ya, yb, ease(p * 1.6)) - Math.sin(clamp(p * 1.6, 0, 1) * Math.PI) * 26] : [x + 18, Y0];
  const back: Vec = k > 0 ? [lerp(xa - 18, xb - 18, ease(p * 1.4 - 0.4)), lerp(ya, yb, ease(p * 1.4 - 0.4)) - Math.sin(clamp(p * 1.4 - 0.4, 0, 1) * Math.PI) * 26] : [x - 22, Y0];
  const sw = Math.sin(p * Math.PI) * 30;
  const a = standAt("dis", x, gy, 1, 0.12, (sh) => [[sh[0] - 10 - sw, sh[1] + 80], [sh[0] + 20 + sw, sh[1] + 78]], calm, s, [back, front]);
  return { a: { ...a, glow: 1.15 + 0.3 * Math.sin(p * Math.PI) }, sweat: 0, stars: null };
};

const talJump = (s: number) => { let from = 0; for (let i = 0; i < TJ.length; i++) { if (s < TJ[i]) return { from, to: from, p: 0 }; if (s < TJ[i] + 14) return { from, to: TJ_TO[i], p: (s - TJ[i]) / 14 }; from = TJ_TO[i]; } return { from, to: from, p: 0 }; };
const talState = (s: number): St => {
  const cool: Pose["expr"] = { brow: 0.2, mouth: "smirk", eyes: "closed" };
  const behindHead = (sh: Vec): [Vec, Vec] => [[sh[0] - 46, sh[1] - 74], [sh[0] + 30, sh[1] - 80]];
  if (s >= BOTTOM) {
    // dazed on the ground
    const x = 110, gy = Y0;
    const base: Vec = [x, gy];
    const pose = mk(S, base, [x, gy - 22 * S], -0.25, [[x + 70, gy], [x + 100, gy - 4]], [[x - 50, gy - 20], [x + 60, gy - 30]], { brow: 1, mouth: "o", eyes: "x" }, { tilt: 0.35 });
    const a: Actor = { id: "tal", base, scale: S, pose, glow: 0.5 };
    return { a, sweat: 0, stars: headOf(a) };
  }
  if (s >= HIT) {
    // tumbling down every step
    const u = clamp((s - HIT) / (BOTTOM - HIT), 0, 1);
    const k = 10.5 * (1 - u);
    const x = lerp(stepX(10.5), 120, u), y = stepY(Math.max(0, Math.floor(k))) - Math.abs(Math.sin(k * Math.PI)) * 46 - 40;
    const base: Vec = [x, y + 40];
    const pose = mk(S, base, [x, y], 0.3, [[x - 30, y + 60], [x + 30, y + 50]], [[x - 60, y - 70], [x + 60, y - 80]], { brow: 1, mouth: "shout", eyes: "wide" }, { squash: 0.9 });
    return { a: { id: "tal", base: [x, y - 40], scale: S, pose, rot: (s - HIT) * 26, glow: 1.1 }, sweat: 1, stars: null };
  }
  if (s >= LEAP) {
    // the big skip: falls short and slams the riser
    const p = (s - LEAP) / (HIT - LEAP);
    const x = lerp(stepX(8), stepX(10.6), p), gy = lerp(stepY(8), stepY(10.5), p) - Math.sin(p * Math.PI) * 150;
    const a = standAt("tal", x, gy, 1, 0.5, (sh) => [[sh[0] + 40, sh[1] - 110], [sh[0] + 80, sh[1] - 100]], { brow: 0.6, mouth: "grin", eyes: "wide" }, s, [[x - 40, gy - 10], [x + 10, gy - 30]], { squash: 1.1 });
    return { a: { ...a, glow: 1.5 }, sweat: 0.5, stars: null };
  }
  if (s >= STAND) {
    const x = stepX(8), gy = stepY(8);
    const crouch = s >= 528 ? ease((s - 528) / 14) : 0;
    const a = standAt("tal", x, gy + 0, 1, 0.1 + 0.4 * crouch, (sh) => [[sh[0] - 50 * crouch - 10, sh[1] + 60], [sh[0] + 30, sh[1] + 66]], { brow: -0.2, mouth: "smirk", eyes: "wide" }, s, undefined, { squash: 1 - 0.2 * crouch });
    return { a, sweat: 0.6, stars: null };
  }
  if (s >= NAP + 14) {
    // sitting on step 8, napping, then waking up
    const x = stepX(8) - 6, gy = stepY(8);
    const awake = s >= WAKE;
    const look = awake ? Math.sin((s - WAKE) * 0.25) : 0;
    const base: Vec = [x, gy];
    const breath = Math.sin(s * 0.09) * 3;
    const pose = mk(S, base, [x, gy - 18 * S], awake ? 0.05 : -0.3, [[x - 50, stepY(7)], [x - 78, stepY(7)]], awake ? [[x - 60, gy - 80], [x + 40, gy - 70]] : [[x - 30, gy - 190 + breath], [x + 6, gy - 196 + breath]], awake ? { brow: 0.8, mouth: "o", eyes: "wide" } : { brow: 0.2, mouth: "smile", eyes: "closed" }, { look: [look, 0], tilt: awake ? 0 : -0.2 });
    const a: Actor = { id: "tal", base, scale: S, pose: { ...pose, face: -1 }, glow: awake ? 1.2 : 0.8 };
    return { a, sweat: awake ? 0.8 : 0, stars: null, zzz: awake ? undefined : headOf(a) };
  }
  const j = talJump(s);
  if (j.p > 0) {
    const x = lerp(stepX(j.from), stepX(j.to), j.p), gy = lerp(stepY(j.from), stepY(j.to), j.p) - Math.sin(j.p * Math.PI) * 120;
    const a = standAt("tal", x, gy, 1, 0.2, behindHead, { brow: 0, mouth: "grin", eyes: "closed" }, s, [[x - 30, gy - 16], [x + 20, gy - 24]], { squash: 1.08 });
    return { a: { ...a, glow: 1.4 }, sweat: 0, stars: null };
  }
  const k = j.from;
  const x = k === 0 ? stepX(0) - 150 : stepX(k);
  const a = standAt("tal", x, stepY(k), 1, -0.05, behindHead, cool, s);
  return { a, sweat: 0, stars: null };
};

// ---- scenery ------------------------------------------------------------------------------
const Sky: React.FC<{ s: number }> = ({ s }) => (
  <g>
    <rect width={W} height={H} fill="url(#skyG)" />
    {Array.from({ length: 60 }, (_, i) => <circle key={i} cx={hash(i) * W} cy={300 + hash(i * 7) * 900} r={1.2 + hash(i * 3) * 2} fill="#fffaf0" opacity={0.3 + 0.5 * Math.abs(Math.sin(s * 0.05 + i))} />)}
    <circle cx={190} cy={520} r={260} fill="url(#moonGlow)" style={{ mixBlendMode: "screen" }} />
    <circle cx={190} cy={520} r={78} fill="url(#moonG)" stroke={INK} strokeWidth={6} />
    <path d="M 0 1180 L 140 1040 L 260 1120 L 420 960 L 560 1090 L 700 980 L 860 1110 L 1080 1000 L 1080 1500 L 0 1500 Z" fill="#1b1533" stroke={INK} strokeWidth={5} />
    <path d="M 0 1300 L 180 1220 L 380 1290 L 600 1200 L 820 1280 L 1080 1210 L 1080 1500 L 0 1500 Z" fill="#14102a" />
  </g>
);
const Stairs: React.FC = () => (
  <g>
    <rect x={-10} y={Y0} width={W + 20} height={H - Y0} fill="url(#groundG)" stroke={INK} strokeWidth={6} />
    {Array.from({ length: N + 1 }, (_, k) => {
      const x = X0 + k * SW, y = stepY(k), w = k === N ? TOPX1 - x : SW;
      return (
        <g key={k}>
          <rect x={x} y={y} width={w} height={Y0 - y + 4} fill={`url(#stoneG)`} stroke={INK} strokeWidth={5} />
          <path d={`M ${x + 3} ${y + 3} L ${x + w - 3} ${y + 3}`} stroke="#c9c0ff" strokeWidth={4} opacity={0.7} />
        </g>
      );
    })}
    {Array.from({ length: 6 }, (_, i) => <text key={i} x={X0 + (i * 2 + 1) * SW + 8} y={stepY(i * 2 + 1) + 40} fontFamily="Bangers" fontSize={26} fill="#8a80b8" opacity={0.6}>{i * 2 + 2}</text>)}
  </g>
);
const Flag: React.FC<{ s: number }> = ({ s }) => {
  const up = s >= FLAG ? ease((s - FLAG) / 12) : 0;
  const fx = 935, fy = stepY(N);
  const top = fy - 70 - 130 * up;
  return (
    <g>
      <path d={`M ${fx} ${fy} L ${fx} ${top}`} stroke={INK} strokeWidth={9} strokeLinecap="round" />
      <path d={`M ${fx} ${fy} L ${fx} ${top}`} stroke="#c9b9a0" strokeWidth={4} strokeLinecap="round" />
      <path d={`M ${fx} ${top} L ${fx - 66} ${top + 20 + Math.sin(s * 0.3) * 4} L ${fx} ${top + 40} Z`} fill={up > 0 ? "#ffd84a" : "#3a3150"} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
      {up > 0 && <ellipse cx={fx - 30} cy={top + 20} rx={140} ry={90} fill="#ffd84a" opacity={0.3 * up} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};
const Confetti: React.FC<{ s: number }> = ({ s }) => {
  if (s < FLAG + 6) return null;
  const a = s - FLAG - 6;
  const cols = ["#ffd84a", "#317bff", "#fffaf0", "#b8d4ff"];
  return <g>{Array.from({ length: 46 }, (_, i) => { const t = (a + i * 7) % 90; const x = 560 + hash(i) * 400 + Math.sin(t * 0.1 + i) * 20; const y = 300 + t * 5 * (0.6 + hash(i + 4) * 0.6); return <rect key={i} x={x} y={y} width={12} height={7} fill={cols[i % 4]} transform={`rotate(${t * 12 + i * 40} ${x} ${y})`} opacity={a < 10 ? a / 10 : 1} />; })}</g>;
};
const Zzz: React.FC<{ at: Vec; s: number }> = ({ at, s }) => (
  <g>{[0, 1, 2].map((i) => { const t = (s * 0.8 + i * 20) % 60; return <text key={i} x={at[0] + 30 + t * 1.2} y={at[1] - 40 - t * 1.4} fontFamily="Bangers" fontSize={30 + i * 8} fill="#e2ccff" stroke={INK} strokeWidth={5} paintOrder="stroke" opacity={1 - t / 60}>Z</text>; })}</g>
);
const Tag: React.FC<{ at: Vec; id: CharId; text: string }> = ({ at, id, text }) => (
  <g transform={`translate(${clamp(at[0], 90, 880)} ${at[1] - 74})`}>
    <rect x={-58} y={-26} width={116} height={40} rx={9} fill="#0d0a16" stroke={CHARS[id].main} strokeWidth={4} style={{ filter: `drop-shadow(0 0 8px ${CHARS[id].main})` }} />
    <text textAnchor="middle" y={6} fontFamily="Bangers" fontSize={28} fill={CHARS[id].main} letterSpacing={1}>{text}</text>
  </g>
);

// ---- HUD ----------------------------------------------------------------------------------
const dayOf = (s: number) => (s < STEP0 ? 1 : s >= TOP_S ? 100 : clamp(Math.round(1 + ((s - STEP0) / (TOP_S - STEP0)) * 99), 1, 100));
const Header: React.FC<{ f: number; s: number }> = ({ f, s }) => {
  if (f < S0) return null;
  const z = interpolate(f - S0, [0, 8, 14], [1.25, 0.95, 1], { extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", top: 70, width: W, transform: `scale(${z})`, opacity: interpolate(s, [END_S - 16, END_S], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }}>
      <div style={{ ...TXT, fontSize: 92, lineHeight: 1 }}><span style={{ color: "#6ea2ff" }}>DISCIPLINE</span> VS <span style={{ color: "#c9a2ff" }}>TALENT</span></div>
      <div style={{ ...TXT, fontSize: 84, lineHeight: 1.05, color: "#ffe14a" }}>WHO ACTUALLY WINS?</div>
    </div>
  );
};
const Day: React.FC<{ f: number; s: number }> = ({ f, s }) => {
  if (f < S0 || s >= END_S) return null;
  const d = dayOf(s);
  let since = 99;
  for (let k = 1; k <= N; k++) { const t = STEP0 + (k - 1) * STEPG; if (s >= t && s - t < since) since = s - t; }
  const pop = 1 + 0.25 * Math.exp(-since / 4);
  return <div style={{ position: "absolute", left: 50, top: 300, ...TXT, textAlign: "left", fontSize: 76, transform: `scale(${pop})`, transformOrigin: "left center" }}>DAY <span style={{ color: d === 100 ? "#ffe14a" : "#fffaf0" }}>{d}</span></div>;
};

// ---- sound --------------------------------------------------------------------------------
const SFX_S: Sfx[] = (() => {
  const q: Sfx[] = [];
  const sc = (s: number) => s + S0;
  q.push({ f: 0, file: "impact", vol: 1 }, { f: 1, file: "thud", vol: 0.8 }, { f: COLD, file: "swipe", vol: 0.7 }, { f: COLD + 2, file: "glitch", vol: 0.5 }, { f: S0, file: "whoosh", vol: 0.4 });
  for (let k = 1; k <= N; k++) q.push({ f: sc(STEP0 + (k - 1) * STEPG + 12), file: "step", vol: 0.5 }, { f: sc(STEP0 + (k - 1) * STEPG + 12), file: "tick", vol: 0.25 });
  TJ.forEach((t) => q.push({ f: sc(t), file: "whoosh", vol: 0.5 }, { f: sc(t + 14), file: "thud", vol: 0.45 }));
  q.push({ f: sc(NAP + 20), file: "pop", vol: 0.4 }, { f: sc(WAKE), file: "ding", vol: 0.5 }, { f: sc(WAKE + 2), file: "impact", vol: 0.5 });
  q.push({ f: sc(LEAP - 2), file: "impact", vol: 1 }, { f: sc(LEAP), file: "sting", vol: 0.7 }, { f: sc(LEAP + 1), file: "whoosh", vol: 0.7 });
  q.push({ f: sc(HIT), file: "clash", vol: 1 }, { f: sc(HIT + 1), file: "impact", vol: 1 });
  for (let i = 1; i <= 10; i++) q.push({ f: sc(HIT + i * 4.8), file: "thud", vol: 0.5 });
  q.push({ f: sc(BOTTOM), file: "impact", vol: 0.9 }, { f: sc(BOTTOM + 1), file: "crack", vol: 0.5 });
  q.push({ f: sc(FLAG), file: "ding", vol: 0.7 }, { f: sc(FLAG + 2), file: "cheer", vol: 0.55 }, { f: sc(END_S), file: "swipe", vol: 0.6 });
  return q.map((x) => ({ ...x, f: Math.round(x.f) })).filter((x) => x.f >= 0 && x.f < TOTAL).sort((a, b) => a.f - b.f);
})();
const VOICES = [...LINES.map((l) => ({ f: l.s + S0 + 4, v: l.v })), { f: S0 + END_S + 8, v: "wall-nar-which" }];

export const StairsShort: React.FC = () => {
  const f = useCurrentFrame() / 2;
  const s = sceneT(f);
  const inScene = f >= S0;
  const shake = shakeOf(f, [0, COLD, ...[WAKE, HIT, BOTTOM, FLAG].map((x) => x + S0)], 15);
  const sx = Math.sin(f * 7.3) * shake, sy = Math.cos(f * 9.1) * shake;
  const flash = flashOf(f, [0, ...[HIT, FLAG].map((x) => x + S0)], 0.5);
  const tal = talState(s), dis = disState(s);
  const line = inScene ? LINES.find((l) => s >= l.s && s < l.s + l.len) : undefined;
  const zoom = 1 + (f < COLD ? 0.06 * (1 - f / COLD) : 0);
  const talStep = s >= BOTTOM ? 0 : s >= STAND ? 8 : s >= NAP ? 8 : talJump(s).to;
  return (
    <AbsoluteFill style={{ background: "#05040c" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `translate(${sx}px, ${sy}px) scale(${zoom})`, transformOrigin: "540px 1100px" }}>
        <defs>
          <StickDefs />
          {(Object.keys(CHARS) as CharId[]).map((id) => <radialGradient key={id} id={`glow-${id}`}><stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.55} /><stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} /></radialGradient>)}
          <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#07061a" /><stop offset="60%" stopColor="#241a4a" /><stop offset="100%" stopColor="#3a2456" /></linearGradient>
          <radialGradient id="moonGlow"><stop offset="0%" stopColor="#b9d0ff" stopOpacity={0.45} /><stop offset="100%" stopColor="#b9d0ff" stopOpacity={0} /></radialGradient>
          <radialGradient id="moonG" cx="0.35" cy="0.3" r="0.8"><stop offset="0%" stopColor="#ffffff" /><stop offset="100%" stopColor="#a9b8e8" /></radialGradient>
          <linearGradient id="stoneG" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor="#6c6294" /><stop offset="100%" stopColor="#2a2344" /></linearGradient>
          <linearGradient id="groundG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#2a2340" /><stop offset="100%" stopColor="#07060e" /></linearGradient>
        </defs>
        <Sky s={s} />
        <Stairs />
        <Flag s={s} />
        <ActorView a={dis.a} f={s} />
        <ActorView a={tal.a} f={s} />
        {tal.stars && <Stars at={[tal.stars[0], tal.stars[1] - 50]} f={s} r={56} />}
        {tal.zzz && <Zzz at={tal.zzz} s={s} />}
        <Sweat head={headOf(tal.a)} f={s} amt={tal.sweat} s={1.2} />
        <Confetti s={s} />
        <Burst at={[stepX(10.4), stepY(10.5) - 60]} age={s - HIT} color={CHARS.tal.main} n={22} seed={5} big />
        <Burst at={[110, Y0 - 30]} age={s - BOTTOM} color={CHARS.tal.main} n={18} seed={9} big />
        <Burst at={[935, stepY(N) - 160]} age={s - FLAG} color="#ffd84a" n={26} seed={13} big />
        {inScene && s < END_S && s >= 60 && <Tag at={headOf(dis.a)} id="dis" text={`${Math.round((disStep(s) / N) * 100)}%`} />}
        {inScene && s < END_S && s >= 60 && s < HIT && <Tag at={headOf(tal.a)} id="tal" text={`${Math.round((talStep / N) * 100)}%`} />}
        {inScene && s >= NAP + 30 && s < WAKE && <g transform={`translate(${stepX(8) - 20} ${stepY(8) - 330})`}><text textAnchor="middle" fontFamily="Bangers" fontSize={52} fill="#c9a2ff" stroke={INK} strokeWidth={10} paintOrder="stroke">NAPPING AT 67%</text></g>}
        {inScene && s >= BOTTOM + 6 && <g transform={`translate(330 ${Y0 - 280}) scale(${0.6 + 0.4 * ease((s - BOTTOM - 6) / 6)})`}><text textAnchor="middle" fontFamily="Bangers" fontSize={62} fill="#c9a2ff" stroke={INK} strokeWidth={11} paintOrder="stroke">BACK TO DAY 1</text></g>}
        {line && (() => { const a = line.id === "tal" ? tal.a : dis.a; const h = headOf(a); return <Bubble x={h[0]} y={clamp(h[1] - 150, 420, 1200)} text={line.t} color={CHARS[line.id].main} age={s - line.s} size={58} />; })()}
      </svg>
      <Vignette />
      <Header f={f} s={s} />
      <Day f={f} s={s} />
      <Stamp f={f} until={COLD} top="ONLY 1" big="MAKES IT" color="#c9a2ff" />
      <Rewind f={f} at={COLD} len={RW + 4} text="100 DAYS EARLIER" />
      <EndCard f={f} at={S0 + END_S} ids={["dis", "tal"]} tag="tal" />
      <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: flash }} />
      {VOICES.map((v, i) => (<Sequence key={`v${i}`} from={Math.round(v.f * 2)} layout="none"><Audio src={staticFile(`voice/${v.v}.wav`)} volume={0.95} /></Sequence>))}
      {SFX_S.map((q, i) => (<Sequence key={i} from={Math.round(q.f * 2)} layout="none"><Audio src={staticFile(`sfx/${q.file}.wav`)} volume={q.vol} /></Sequence>))}
    </AbsoluteFill>
  );
};
