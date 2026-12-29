// "Fear vs Courage: Who Jumps First?" ~26.7 s. Cold open on Fear falling with the ledge, rewind,
// both are scared; Courage jumps anyway; Fear stays "where it's safe" and the ledge breaks. Loop end card.
import { Audio } from "@remotion/media";
import React from "react";
import { AbsoluteFill, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CHARS, CharId, INK, Pose, StickDefs, Vec } from "../wall/rig";
import { Actor, ActorView, Bubble, Burst, EndCard, Rewind, Sfx, Stamp, Sweat, TXT, Vignette, W, H, clamp, ease, flashOf, hash, headOf, lerp, mk, shakeOf } from "../kit/kit";

export const TOTAL = 800;
export const CLIFF_FRAMES = TOTAL * 2;
const COLD = 42, RW = 18, S0 = COLD + RW;
const END_S = 650;
// story beats (scene time s)
const BACK0 = 236, BACK1 = 280, RUN1 = 318, LAND = 342, HANG1 = 386, CLIMB1 = 404, DROP = 482, LOOK = 548;

const LINES: { id: CharId; s: number; len: number; t: string; v: string; below?: boolean }[] = [
  { id: "fear", s: 8, len: 66, t: "WHAT IF I FALL?", v: "cliff-fear-fall" },
  { id: "cou", s: 92, len: 58, t: "I'M SCARED TOO.", v: "cliff-cou-scared" },
  { id: "fear", s: 164, len: 64, t: "MAYBE... TOMORROW.", v: "cliff-fear-tomorrow" },
  { id: "cou", s: 244, len: 50, t: "JUMPING ANYWAY.", v: "cliff-cou-anyway" },
  { id: "cou", s: 408, len: 30, t: "MADE IT!", v: "cliff-cou-made" },
  { id: "fear", s: 440, len: 42, t: "I'LL STAY. IT'S SAFE.", v: "cliff-fear-safe" },
  { id: "cou", s: LOOK + 6, len: 40, t: "YOU GOOD?", v: "cliff-cou-good" },
  { id: "fear", s: 600, len: 46, t: "NOPE.", v: "cliff-fear-nope", below: true },
];
const sceneT = (f: number) => (f < COLD ? DROP + 6 + f * 0.42 : f < S0 ? lerp(DROP + 24, 0, ease((f - COLD) / RW)) : f - S0);

// ---- world --------------------------------------------------------------------------------
const S = 1.6;
const LT = 1250, EDGE = 520, CRK = 262; // left cliff top, its edge, the crack line
const RT = 1205, RX = 700; // right cliff top and its edge
const FEAR_X = 350;
const fallDy = (s: number) => (s < DROP ? 0 : 0.8 * (s - DROP) ** 2);
const fallRot = (s: number) => (s < DROP ? 0 : (s - DROP) * 2.4);

const standAt = (id: CharId, x: number, gy: number, face: 1 | -1, lean: number, hands: (sh: Vec) => [Vec, Vec], expr: Pose["expr"], s: number, feet?: [Vec, Vec], extra: Partial<Pose> = {}): Actor => {
  const hipY = gy - 100 * S + Math.sin(s * 0.12) * 1.5;
  const sh: Vec = [x + Math.sin(lean) * face * 74 * S, hipY - Math.cos(lean) * 74 * S];
  const base: Vec = [x, gy];
  const ft: [Vec, Vec] = feet ?? [[x - 22 * S, gy], [x + 22 * S, gy]];
  return { id, base, scale: S, pose: { ...mk(S, base, [x, hipY], lean, ft, hands(sh), expr, extra), face }, glow: 1 };
};

type St = { a: Actor; sweat: number };
const fearState = (s: number): St => {
  const tremble = Math.sin(s * 2.1) * 2.2;
  const x = FEAR_X + tremble;
  if (s >= DROP) {
    // falling with the ledge, flailing
    const dy = fallDy(s), fl = Math.sin(s * 1.3) * 40;
    const a = standAt("fear", x, LT + dy, 1, -0.2, (sh) => [[sh[0] - 60, sh[1] - 120 + fl], [sh[0] + 60, sh[1] - 120 - fl]], { brow: 1, mouth: "shout", eyes: "wide" }, s, [[x - 40, LT + dy - 30 + fl * 0.5], [x + 40, LT + dy - 20 - fl * 0.5]], { squash: 1.06 });
    return { a: { ...a, rot: -fallRot(s) * 1.6, glow: 1.4 }, sweat: 1 };
  }
  // frozen near the edge: hands clutched at chest, knees in, looking down
  const fright = s >= 440 ? 0.6 : 1;
  const a = standAt("fear", x, LT, 1, -0.12, (sh) => [[sh[0] + 10, sh[1] + 34], [sh[0] + 26, sh[1] + 30]], { brow: 1, mouth: s >= 440 && s < 482 ? "smile" : "frown", eyes: "wide" }, s, [[x - 14 * S, LT], [x + 12 * S, LT]], { look: [0.6, 0.8 * fright], squash: 0.94 });
  return { a: { ...a, glow: 0.75 }, sweat: s >= 440 ? 0.5 : 1 };
};

const couState = (s: number): St => {
  const brave: Pose["expr"] = { brow: -0.4, mouth: "grit", eyes: "focus" };
  const scared: Pose["expr"] = { brow: 0.8, mouth: "frown", eyes: "wide" };
  if (s < BACK0) {
    const x = 478;
    const a = standAt("cou", x, LT, 1, 0.08, (sh) => [[sh[0] - 22, sh[1] + 82], [sh[0] + 24, sh[1] + 80]], s < 200 ? scared : brave, s, undefined, { look: [0.5, 0.9] });
    return { a, sweat: s < 200 ? 0.7 : 0 };
  }
  if (s < BACK1) {
    // backs up for a run-up
    const p = ease((s - BACK0) / (BACK1 - BACK0));
    const x = lerp(478, 150, p);
    const ph = (s - BACK0) * 0.42;
    const f1: Vec = [x - 18 * S + Math.sin(ph) * 20, LT - Math.max(0, Math.cos(ph)) * 14];
    const f2: Vec = [x + 18 * S - Math.sin(ph) * 20, LT - Math.max(0, -Math.cos(ph)) * 14];
    const a = standAt("cou", x, LT, 1, -0.08, (sh) => [[sh[0] - 20 + Math.sin(ph) * 20, sh[1] + 80], [sh[0] + 22 - Math.sin(ph) * 20, sh[1] + 80]], brave, s, [f1, f2]);
    return { a, sweat: 0 };
  }
  if (s < RUN1) {
    // sprint to the edge
    const p = clamp((s - BACK1) / (RUN1 - BACK1), 0, 1) ** 1.4;
    const x = lerp(150, EDGE - 14, p);
    const ph = (s - BACK1) * 0.9;
    const f1: Vec = [x + Math.sin(ph) * 46, LT - Math.max(0, Math.cos(ph)) * 34];
    const f2: Vec = [x - Math.sin(ph) * 46, LT - Math.max(0, -Math.cos(ph)) * 34];
    const a = standAt("cou", x, LT - Math.abs(Math.sin(ph)) * 10, 1, 0.38, (sh) => [[sh[0] - Math.sin(ph) * 56, sh[1] + 60], [sh[0] + Math.sin(ph) * 56, sh[1] + 56]], { brow: -0.6, mouth: "shout", eyes: "focus" }, s, [f1, f2]);
    return { a: { ...a, glow: 1.3 }, sweat: 0 };
  }
  if (s < LAND) {
    // the leap
    const p = (s - RUN1) / (LAND - RUN1);
    const x = lerp(EDGE - 14, RX + 10, p), gy = lerp(LT, RT + 40, p) - Math.sin(p * Math.PI) * 190;
    const a = standAt("cou", x, gy, 1, 0.3, (sh) => [[sh[0] + 30, sh[1] - 110], [sh[0] + 70, sh[1] - 100]], { brow: -0.5, mouth: "shout", eyes: "wide" }, s, [[x - 70, gy - 10], [x + 20, gy - 40]], { squash: 1.12 });
    return { a: { ...a, glow: 1.8 }, sweat: 0 };
  }
  if (s < HANG1) {
    // caught the edge by the fingertips, legs swinging
    const sw = Math.sin((s - LAND) * 0.25) * 30 * Math.exp(-(s - LAND) / 30);
    const hx = RX + 14;
    const hipY = RT + 158, x = hx - 6 + sw * 0.3;
    const base: Vec = [x, RT + 260];
    const pose = mk(S, base, [x, hipY], 0, [[x - 16 + sw, RT + 262], [x + 14 + sw, RT + 258]], [[hx, RT - 2], [hx + 20, RT - 2]], { brow: 0.9, mouth: "grit", eyes: "wide" });
    return { a: { id: "cou", base, scale: S, pose: { ...pose, face: 1 }, glow: 1.2 }, sweat: 1 };
  }
  if (s < CLIMB1) {
    const p = ease((s - HANG1) / (CLIMB1 - HANG1));
    const x = lerp(RX + 8, 780, p), gy = lerp(RT + 100, RT, p);
    const a = standAt("cou", x, gy, 1, 0.4 * (1 - p), (sh) => [[lerp(RX + 14, sh[0] - 22, p), lerp(RT - 2, sh[1] + 80, p)], [lerp(RX + 34, sh[0] + 24, p), lerp(RT - 2, sh[1] + 80, p)]], { brow: 0.4, mouth: "grit", eyes: "focus" }, s, [[x - 30, Math.min(gy, RT + 40 * (1 - p))], [x + 30, Math.min(gy, RT)]]);
    return { a, sweat: 0.6 };
  }
  // safe on the far side; arms up, then looks down after the drop
  const x = 780;
  const up = s >= 406 && s < 440 ? ease((s - 406) / 8) : 0;
  const looking = s >= LOOK;
  const lean = looking ? 0.32 : 0.02;
  const a = standAt("cou", x, RT, looking ? -1 : 1, lean, (sh) => [[lerp(sh[0] - 22, sh[0] - 50, up), lerp(sh[1] + 80, sh[1] - 110, up)], [lerp(sh[0] + 24, sh[0] + 56, up), lerp(sh[1] + 80, sh[1] - 116, up)]], looking ? { brow: 0.5, mouth: "o", eyes: "wide" } : { brow: -0.3, mouth: up > 0 ? "grin" : "smile", eyes: "focus" }, s, undefined, { look: looking ? [0.7, 1] : [0, 0] });
  return { a: { ...a, glow: 1.3 + 0.5 * up }, sweat: 0 };
};

// ---- scenery ------------------------------------------------------------------------------
const Sky: React.FC<{ s: number }> = ({ s }) => (
  <g>
    <rect width={W} height={H} fill="url(#skyG)" />
    {Array.from({ length: 70 }, (_, i) => <circle key={i} cx={hash(i) * W} cy={280 + hash(i * 7) * 900} r={1.2 + hash(i * 3) * 2} fill="#fffaf0" opacity={0.25 + 0.5 * Math.abs(Math.sin(s * 0.05 + i))} />)}
    <circle cx={820} cy={560} r={280} fill="url(#moonGlow)" style={{ mixBlendMode: "screen" }} />
    <circle cx={820} cy={560} r={84} fill="url(#moonG)" stroke={INK} strokeWidth={6} />
    <path d="M 0 1120 L 160 990 L 300 1060 L 470 930 L 620 1050 L 760 960 L 920 1070 L 1080 980 L 1080 1600 L 0 1600 Z" fill="#1b1533" stroke={INK} strokeWidth={5} />
    <path d="M 0 1230 L 200 1150 L 420 1210 L 640 1130 L 860 1200 L 1080 1140 L 1080 1600 L 0 1600 Z" fill="#14102a" />
  </g>
);
const Abyss: React.FC<{ s: number }> = ({ s }) => (
  <g>
    <rect x={CRK} y={RT} width={RX - CRK + 40} height={H - RT} fill="url(#abyssG)" />
    {Array.from({ length: 9 }, (_, i) => {
      const t = (s * 0.6 + i * 37) % 160;
      return <ellipse key={i} cx={EDGE + 40 + ((i * 53 + s * 0.8) % (RX - EDGE + 60)) - 30} cy={1520 - t * 0.6} rx={90 + hash(i) * 50} ry={26} fill="#b9b2e8" opacity={0.12 * Math.sin((t / 160) * Math.PI)} />;
    })}
  </g>
);
const rockFace = (x0: number, x1: number, top: number, seed: number) => {
  const pts: string[] = [`M ${x0} ${H + 20}`, `L ${x0} ${top}`, `L ${x1} ${top}`];
  for (let i = 1; i <= 8; i++) pts.push(`L ${x1 + (hash(seed + i) - 0.5) * 26} ${top + (i * (H + 20 - top)) / 8}`);
  return pts.join(" ") + " Z";
};
const Cliffs: React.FC<{ s: number }> = ({ s }) => {
  const dy = fallDy(s), rot = fallRot(s);
  const crack = s < 120 ? 0 : s < 440 ? ease((s - 120) / 320) * 0.6 : 0.6 + 0.4 * ease((s - 440) / 40);
  return (
    <g>
      {/* right cliff (the far side) */}
      <path d={`M ${RX} ${H + 20} L ${RX + 6} ${RT} L ${W + 20} ${RT} L ${W + 20} ${H + 20} Z`} fill="url(#rockR)" stroke={INK} strokeWidth={6} />
      <path d={`M ${RX + 8} ${RT + 4} L ${W} ${RT + 4}`} stroke="#9c8fd8" strokeWidth={5} opacity={0.6} />
      {/* left cliff body behind the crack */}
      <path d={rockFace(-20, CRK + 6, LT, 3)} fill="url(#rockL)" stroke={INK} strokeWidth={6} />
      {/* the ledge Fear stands on: breaks off at the drop */}
      <g transform={`translate(0 ${dy}) rotate(${rot} ${(CRK + EDGE) / 2} ${LT + 120})`}>
        <path d={`M ${CRK} ${LT} L ${EDGE} ${LT} L ${EDGE + 10} ${LT + 90} L ${EDGE - 20} ${LT + 190} L ${CRK + 90} ${LT + 280} L ${CRK + 20} ${LT + 230} Z`} fill="url(#rockL)" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
        <path d={`M ${CRK + 4} ${LT + 4} L ${EDGE - 4} ${LT + 4}`} stroke="#c3b6ff" strokeWidth={5} opacity={0.65} />
      </g>
      <path d={`M ${CRK + 6} ${LT + 4} L ${CRK + 6} ${LT + 30}`} stroke="#c3b6ff" strokeWidth={5} opacity={0.5} />
      {/* the crack, growing down from the top */}
      {crack > 0 && s < DROP && <path d={`M ${CRK + 2} ${LT} l 10 30 l -14 34 l 12 40 l -10 46 l 14 50 l -8 60`} fill="none" stroke="#05040c" strokeWidth={7} strokeLinecap="round" strokeDasharray={`${crack * 300} 400`} />}
      {crack > 0.3 && s < DROP && <path d={`M ${CRK + 2} ${LT} l 10 30 l -14 34 l 12 40`} fill="none" stroke="#ff9b5a" strokeWidth={2} opacity={0.4 + 0.4 * Math.sin(s * 0.5)} />}
      {/* pebbles trickling off the edge before the drop */}
      {s > 140 && s < DROP && Array.from({ length: 4 }, (_, i) => { const t = (s * 1.4 + i * 29) % 70; return <rect key={i} x={EDGE - 6 + i * 4} y={LT + t * t * 0.18} width={8} height={8} fill="#6c6294" stroke={INK} strokeWidth={2} transform={`rotate(${t * 9} ${EDGE} ${LT + t * t * 0.18})`} />; })}
    </g>
  );
};
const Lantern: React.FC<{ s: number }> = ({ s }) => {
  const x = 905, y = RT - 150;
  const lit = 0.75 + 0.25 * Math.sin(s * 0.3) * Math.sin(s * 0.17) + (s >= CLIMB1 ? 0.3 : 0);
  return (
    <g>
      <circle cx={x} cy={y + 30} r={260} fill="url(#lampGlow)" opacity={lit} style={{ mixBlendMode: "screen" }} />
      <ellipse cx={x - 40} cy={RT + 6} rx={180} ry={20} fill="#ffb35a" opacity={0.25 * lit} />
      <path d={`M ${x} ${RT} L ${x} ${y - 30}`} stroke={INK} strokeWidth={10} />
      <path d={`M ${x} ${RT} L ${x} ${y - 30}`} stroke="#6b5340" strokeWidth={5} />
      <rect x={x - 22} y={y} width={44} height={58} rx={8} fill="#ffcf6a" stroke={INK} strokeWidth={6} />
      <path d={`M ${x - 26} ${y} L ${x + 26} ${y} L ${x} ${y - 22} Z`} fill="#3a2c22" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    </g>
  );
};
const Tag: React.FC<{ at: Vec; id: CharId; text: string; color?: string }> = ({ at, id, text, color }) => {
  const c = color ?? CHARS[id].main;
  const w = text.length * 17 + 30;
  return (
    <g transform={`translate(${clamp(at[0], 110, 860)} ${at[1] - 84})`}>
      <rect x={-w / 2} y={-26} width={w} height={40} rx={9} fill="#0d0a16" stroke={c} strokeWidth={4} style={{ filter: `drop-shadow(0 0 8px ${c})` }} />
      <text textAnchor="middle" y={6} fontFamily="Bangers" fontSize={28} fill={c} letterSpacing={1}>{text}</text>
    </g>
  );
};

// ---- HUD ----------------------------------------------------------------------------------
const Header: React.FC<{ f: number; s: number }> = ({ f, s }) => {
  if (f < S0) return null;
  const z = interpolate(f - S0, [0, 8, 14], [1.25, 0.95, 1], { extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", top: 70, width: W, transform: `scale(${z})`, opacity: interpolate(s, [DROP - 6, DROP, END_S - 14, END_S], [1, 0, 0, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }}>
      <div style={{ ...TXT, fontSize: 96, lineHeight: 1 }}><span style={{ color: CHARS.fear.main }}>FEAR</span> VS <span style={{ color: CHARS.cou.main }}>COURAGE</span></div>
      <div style={{ ...TXT, fontSize: 86, lineHeight: 1.05, color: "#ffe14a" }}>WHO JUMPS FIRST?</div>
    </div>
  );
};
const DropText: React.FC<{ s: number }> = ({ s }) => {
  const a = s - DROP - 2;
  if (a < 0 || s >= LOOK) return null;
  const z = interpolate(a, [0, 5, 10], [1.7, 0.92, 1], { extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", top: 150, width: W, transform: `scale(${z}) rotate(-3deg)`, opacity: interpolate(s, [LOOK - 8, LOOK], [1, 0], { extrapolateLeft: "clamp" }) }}>
      <div style={{ ...TXT, fontSize: 120, lineHeight: 0.95 }}>STAYING</div>
      <div style={{ ...TXT, fontSize: 150, lineHeight: 0.95, color: "#ff5a4a" }}>WASN'T SAFE</div>
    </div>
  );
};

// ---- sound --------------------------------------------------------------------------------
const SFX_S: Sfx[] = (() => {
  const q: Sfx[] = [];
  const sc = (s: number) => s + S0;
  q.push({ f: 0, file: "crack", vol: 1 }, { f: 1, file: "rumble", vol: 0.8 }, { f: COLD, file: "swipe", vol: 0.7 }, { f: COLD + 2, file: "glitch", vol: 0.5 }, { f: S0, file: "whoosh", vol: 0.4 });
  q.push({ f: sc(2), file: "heartbeat", vol: 0.5 }, { f: sc(120), file: "crack", vol: 0.35 }, { f: sc(130), file: "rumble", vol: 0.35 }, { f: sc(300), file: "rumble", vol: 0.3 });
  for (let k = 0; k < 6; k++) q.push({ f: sc(BACK0 + k * 7.5), file: "step", vol: 0.35 });
  for (let k = 0; k < 8; k++) q.push({ f: sc(BACK1 + 6 + k * 4), file: "step", vol: 0.45 });
  q.push({ f: sc(RUN1 - 2), file: "impact", vol: 0.9 }, { f: sc(RUN1), file: "dash", vol: 0.7 }, { f: sc(RUN1 + 1), file: "whoosh", vol: 0.8 });
  q.push({ f: sc(LAND), file: "thud", vol: 0.9 }, { f: sc(LAND + 1), file: "slide", vol: 0.5 }, { f: sc(LAND + 2), file: "heartbeat", vol: 0.6 });
  q.push({ f: sc(CLIMB1), file: "ding", vol: 0.6 }, { f: sc(CLIMB1 + 2), file: "cheer", vol: 0.4 });
  q.push({ f: sc(452), file: "crack", vol: 0.5 }, { f: sc(468), file: "crack", vol: 0.7 }, { f: sc(474), file: "rumble", vol: 0.7 });
  q.push({ f: sc(DROP - 2), file: "impact", vol: 1 }, { f: sc(DROP), file: "shatter", vol: 0.9 }, { f: sc(DROP + 1), file: "sting", vol: 0.7 }, { f: sc(DROP + 4), file: "whoosh", vol: 0.7 });
  q.push({ f: sc(DROP + 52), file: "thud", vol: 0.4 }, { f: sc(LOOK), file: "pop", vol: 0.4 }, { f: sc(END_S), file: "swipe", vol: 0.6 });
  return q.map((x) => ({ ...x, f: Math.round(x.f) })).filter((x) => x.f >= 0 && x.f < TOTAL).sort((a, b) => a.f - b.f);
})();
const VOICES = [...LINES.map((l) => ({ f: l.s + S0 + 4, v: l.v })), { f: S0 + END_S + 8, v: "wall-nar-which" }];

export const CliffShort: React.FC = () => {
  const f = useCurrentFrame() / 2;
  const s = sceneT(f);
  const inScene = f >= S0;
  const shake = shakeOf(f, [0, COLD, ...[RUN1, LAND, 468, DROP].map((x) => x + S0)], 15);
  const sx = Math.sin(f * 7.3) * shake, sy = Math.cos(f * 9.1) * shake;
  const flash = flashOf(f, [0, ...[LAND, DROP].map((x) => x + S0)], 0.5);
  const fear = fearState(s), cou = couState(s);
  const line = inScene ? LINES.find((l) => s >= l.s && s < l.s + l.len) : undefined;
  // slow push-in during the stand-off, punch-in on the drop
  const zoom = 1 + (f < COLD ? 0.08 * (1 - f / COLD) : 0) + (s > 120 && s < BACK0 ? 0.05 * ease((s - 120) / 100) : s >= BACK0 && s < BACK0 + 20 ? 0.05 * (1 - ease((s - BACK0) / 20)) : 0) + (s >= DROP && s < DROP + 20 ? 0.06 * (1 - (s - DROP) / 20) : 0);
  return (
    <AbsoluteFill style={{ background: "#05040c" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `translate(${sx}px, ${sy}px) scale(${zoom})`, transformOrigin: "520px 1150px" }}>
        <defs>
          <StickDefs />
          {(Object.keys(CHARS) as CharId[]).map((id) => <radialGradient key={id} id={`glow-${id}`}><stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.55} /><stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} /></radialGradient>)}
          <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#07061a" /><stop offset="60%" stopColor="#22184a" /><stop offset="100%" stopColor="#3a2456" /></linearGradient>
          <radialGradient id="moonGlow"><stop offset="0%" stopColor="#b9d0ff" stopOpacity={0.45} /><stop offset="100%" stopColor="#b9d0ff" stopOpacity={0} /></radialGradient>
          <radialGradient id="moonG" cx="0.35" cy="0.3" r="0.8"><stop offset="0%" stopColor="#ffffff" /><stop offset="100%" stopColor="#a9b8e8" /></radialGradient>
          <radialGradient id="lampGlow"><stop offset="0%" stopColor="#ffb35a" stopOpacity={0.6} /><stop offset="100%" stopColor="#ffb35a" stopOpacity={0} /></radialGradient>
          <linearGradient id="rockL" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor="#6c6294" /><stop offset="100%" stopColor="#1e1934" /></linearGradient>
          <linearGradient id="rockR" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor="#7a6a8e" /><stop offset="100%" stopColor="#221a34" /></linearGradient>
          <linearGradient id="abyssG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#120e24" /><stop offset="100%" stopColor="#020106" /></linearGradient>
        </defs>
        <Sky s={s} />
        <Abyss s={s} />
        <Lantern s={s} />
        <Cliffs s={s} />
        <ActorView a={cou.a} f={s} />
        <ActorView a={fear.a} f={s} />
        <Sweat head={headOf(fear.a)} f={s} amt={fear.sweat} s={1.6} />
        <Sweat head={headOf(cou.a)} f={s} amt={cou.sweat} s={1.6} />
        <Burst at={[RX + 20, RT - 20]} age={s - LAND} color={CHARS.cou.main} n={18} seed={3} big />
        <Burst at={[(CRK + EDGE) / 2, LT]} age={s - DROP} color={CHARS.fear.main} n={24} seed={7} big />
        {inScene && s >= 40 && s < 440 && <Tag at={headOf(fear.a)} id="fear" text="SCARED 100%" />}
        {inScene && s >= 440 && s < DROP && <Tag at={headOf(fear.a)} id="fear" text="SAFE ZONE ✓" color="#7dff8a" />}
        {inScene && s >= 40 && s < RUN1 && <Tag at={headOf(cou.a)} id="cou" text="SCARED 100%" />}
        {inScene && s >= CLIMB1 + 4 && s < END_S && <Tag at={headOf(cou.a)} id="cou" text="MADE IT" color="#7dff8a" />}
        {line && (() => {
          if (line.below) return <Bubble x={(EDGE + RX) / 2} y={1420} text={line.t} color={CHARS[line.id].main} age={s - line.s} size={58} />;
          const a = line.id === "fear" ? fear.a : cou.a; const h = headOf(a);
          return <Bubble x={h[0]} y={clamp(h[1] - 190, 420, 1100)} text={line.t} color={CHARS[line.id].main} age={s - line.s} size={58} />;
        })()}
      </svg>
      <Vignette />
      <Header f={f} s={s} />
      {inScene && <DropText s={s} />}
      <Stamp f={f} until={COLD} top="ONLY 1" big="JUMPS" color={CHARS.cou.main} />
      <Rewind f={f} at={COLD} len={RW + 4} text="1 MINUTE EARLIER" />
      <EndCard f={f} at={S0 + END_S} ids={["cou", "fear"]} tag="fear" />
      <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: flash }} />
      {VOICES.map((v, i) => (<Sequence key={`v${i}`} from={Math.round(v.f * 2)} layout="none"><Audio src={staticFile(`voice/${v.v}.wav`)} volume={0.95} /></Sequence>))}
      {SFX_S.map((q, i) => (<Sequence key={i} from={Math.round(q.f * 2)} layout="none"><Audio src={staticFile(`sfx/${q.file}.wav`)} volume={q.vol} /></Sequence>))}
    </AbsoluteFill>
  );
};
