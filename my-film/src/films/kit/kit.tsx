// Battle kit: shared pieces for 30 s trait-battle Shorts (cold open -> rewind -> battle -> loop end).
// Logical frames at 30 fps; compositions render at 60 fps with f = frame / 2.
import { loadFont } from "@remotion/google-fonts/Bangers";
import React from "react";
import { AbsoluteFill, interpolate } from "remotion";
import { CHARS, CharId, INK, Pose, Stickman, Vec } from "../wall/rig";

export const { fontFamily } = loadFont();
export const W = 1080, H = 1920;
export const BEAT = 13.987;
export const beatF = (n: number) => Math.round(5 + n * BEAT);
export const clamp = (v: number, a: number, b: number) => Math.min(b, Math.max(a, v));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const ease = (t: number) => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
export const easeIn = (t: number) => clamp(t, 0, 1) ** 2.2;
export const easeOut = (t: number) => 1 - (1 - clamp(t, 0, 1)) ** 2.4;
export const hash = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const TXT: React.CSSProperties = { fontFamily, color: "#fffaf0", WebkitTextStroke: "10px #0d0a16", paintOrder: "stroke fill", textShadow: "0 8px 0 rgba(0,0,0,.55)", textAlign: "center", letterSpacing: 2 };

// ---- characters ------------------------------------------------------------------------
export type Actor = { id: CharId; pose: Pose; base: Vec; scale: number; rot?: number; glow?: number; hidden?: boolean; crown?: boolean; face?: 1 | -1 };
/** world -> rig space around a base point */
export const toU = (base: Vec, w: Vec, s: number): Vec => [base[0] + (w[0] - base[0]) / s, base[1] + (w[1] - base[1]) / s];
/** Build a pose from world-space targets (hip, feet, hands) for a character drawn at scale s around base. */
export const mk = (s: number, base: Vec, hip: Vec, lean: number, feet: [Vec, Vec], hands: [Vec, Vec], expr: Pose["expr"], extra: Partial<Pose> = {}): Pose => ({
  hip: toU(base, hip, s), face: 1, lean, feet: [toU(base, feet[0], s), toU(base, feet[1], s)], hands: [toU(base, hands[0], s), toU(base, hands[1], s)], expr, ...extra,
});
/** head centre in world space */
export const headOf = (a: Actor): Vec => {
  const p = a.pose; const sgn = p.face;
  const neck: Vec = [p.hip[0] + Math.sin(p.lean) * sgn * 80, p.hip[1] - Math.cos(p.lean) * 80];
  const ht = p.lean + (p.tilt ?? 0);
  const hu: Vec = [neck[0] + Math.sin(ht) * sgn * 36, neck[1] - Math.cos(ht) * 36];
  let w: Vec = [a.base[0] + (hu[0] - a.base[0]) * a.scale, a.base[1] + (hu[1] - a.base[1]) * a.scale];
  if (a.rot) { const r = (a.rot * Math.PI) / 180, dx = w[0] - a.base[0], dy = w[1] - a.base[1]; w = [a.base[0] + dx * Math.cos(r) - dy * Math.sin(r), a.base[1] + dx * Math.sin(r) + dy * Math.cos(r)]; }
  return w;
};
export const ActorView: React.FC<{ a: Actor; f: number }> = ({ a, f }) => {
  if (a.hidden) return null;
  const h = headOf(a);
  const s = a.scale;
  return (
    <g transform={`${a.rot ? `rotate(${a.rot} ${a.base[0]} ${a.base[1]}) ` : ""}translate(${a.base[0]} ${a.base[1]}) scale(${s}) translate(${-a.base[0]} ${-a.base[1]})`}>
      <Stickman id={a.id} pose={a.pose} frame={f} glow={a.glow ?? 1} />
      {a.crown && (() => {
        const hu: Vec = [a.base[0] + (h[0] - a.base[0]) / s, a.base[1] + (h[1] - a.base[1]) / s];
        return <path d={`M ${hu[0] - 17} ${hu[1] - 24} L ${hu[0] - 19} ${hu[1] - 48} L ${hu[0] - 8} ${hu[1] - 35} L ${hu[0]} ${hu[1] - 52} L ${hu[0] + 8} ${hu[1] - 35} L ${hu[0] + 19} ${hu[1] - 48} L ${hu[0] + 17} ${hu[1] - 24} Z`} fill="#ffe27a" stroke={INK} strokeWidth={5} strokeLinejoin="round" />;
      })()}
    </g>
  );
};
/** simple standing pose on flat ground y = gy, at scale s */
export const stand = (s: number, x: number, gy: number, f: number, expr: Pose["expr"], o: { lean?: number; hands?: [Vec, Vec]; face?: 1 | -1; spread?: number; bob?: number } = {}): { pose: Pose; base: Vec } => {
  const sp = (o.spread ?? 24) * s;
  const hipY = gy - 100 * s + Math.sin(f * 0.12) * 1.5 * s + (o.bob ?? 0);
  const face = o.face ?? 1;
  const lean = o.lean ?? 0.04;
  const sh: Vec = [x + Math.sin(lean) * face * 70 * s, hipY - 72 * s];
  const hands: [Vec, Vec] = o.hands ?? [[sh[0] - 26 * s, sh[1] + 70 * s], [sh[0] + 26 * s, sh[1] + 70 * s]];
  const base: Vec = [x, gy];
  return { pose: { ...mk(s, base, [x, hipY], lean, [[x - sp, gy], [x + sp, gy]], hands, expr), face }, base };
};

// ---- UI ------------------------------------------------------------------------------------
export const Bubble: React.FC<{ x: number; y: number; text: string; color: string; age: number; size?: number }> = ({ x, y, text, color, age, size = 46 }) => {
  const s = clamp(age / 4, 0, 1);
  const w = text.length * size * 0.56 + 50;
  const cx = clamp(x, w / 2 + 16, 940 - w / 2);
  return (
    <g transform={`translate(${cx} ${y}) scale(${0.7 + 0.3 * ease(s) + (s < 1 ? 0 : 0.04 * Math.exp(-(age - 4) / 4))})`} opacity={s}>
      <rect x={-w / 2} y={-size - 4} width={w} height={size * 1.6} rx={18} fill="#fffaf0" stroke={INK} strokeWidth={6} />
      <path d={`M ${clamp(x - cx, -w / 2 + 30, w / 2 - 30) - 12} ${size * 0.56 - 6} L ${clamp(x - cx, -w / 2 + 30, w / 2 - 30)} ${size * 0.56 + 18} L ${clamp(x - cx, -w / 2 + 30, w / 2 - 30) + 14} ${size * 0.56 - 6} Z`} fill="#fffaf0" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <rect x={-w / 2 + 4} y={size * 0.56 - 12} width={w - 8} height={8} fill="#fffaf0" />
      <text textAnchor="middle" y={size * 0.22} fontFamily={fontFamily} fontSize={size} fill={color} stroke={INK} strokeWidth={1.2} letterSpacing={1}>{text}</text>
    </g>
  );
};

/** cold-open stamp over the final state */
export const Stamp: React.FC<{ f: number; until: number; top: string; big: string; color?: string }> = ({ f, until, top, big, color = "#ffe14a" }) => {
  if (f >= until) return null;
  const s = interpolate(f, [0, 4, 9], [1.6, 0.92, 1], { extrapolateRight: "clamp" });
  const wob = Math.sin(f * 0.9) * 1.2;
  return (
    <div style={{ position: "absolute", top: 230, width: W, transform: `scale(${s}) rotate(${-4 + wob}deg)` }}>
      <div style={{ ...TXT, fontSize: 110 }}>{top}</div>
      <div style={{ ...TXT, fontSize: 190, color, lineHeight: 0.95 }}>{big}</div>
    </div>
  );
};

/** "X EARLIER" rewind card with VHS lines */
export const Rewind: React.FC<{ f: number; at: number; len: number; text: string }> = ({ f, at, len, text }) => {
  const a = f - at;
  if (a < 0 || a > len) return null;
  const o = interpolate(a, [0, 2, len - 4, len], [0, 1, 1, 0]);
  return (
    <AbsoluteFill style={{ opacity: o }}>
      <AbsoluteFill style={{ background: "rgba(4,3,10,0.72)" }} />
      {Array.from({ length: 14 }, (_, i) => <div key={i} style={{ position: "absolute", left: 0, right: 0, top: ((i * 151 + a * 90) % H), height: 6 + (i % 3) * 5, background: "rgba(255,255,255,0.12)" }} />)}
      <div style={{ position: "absolute", top: 820, width: W, ...TXT, fontSize: 120 }}>◀◀ {text}</div>
    </AbsoluteFill>
  );
};

export const EndCard: React.FC<{ f: number; at: number; ids: CharId[]; tag: CharId }> = ({ f, at, ids, tag }) => {
  if (f < at) return null;
  const a = f - at;
  const o = interpolate(a, [0, 8], [0, 1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: `rgba(5,4,12,${0.7 * o})`, alignItems: "center", opacity: o }}>
      <div style={{ ...TXT, marginTop: 380, fontSize: 132, lineHeight: 1.02, transform: `scale(${interpolate(a, [0, 7, 12], [0.7, 1.08, 1], { extrapolateRight: "clamp" })})` }}>WHICH ONE<br /><span style={{ color: "#ffe14a" }}>ARE YOU?</span></div>
      <div style={{ display: "flex", gap: 22, marginTop: 34, flexWrap: "wrap", justifyContent: "center", width: 900 }}>
        {ids.map((id) => <div key={id} style={{ ...TXT, fontSize: 56, color: CHARS[id].main, WebkitTextStroke: "8px #0d0a16", textShadow: `0 0 24px ${CHARS[id].main}` }}>{CHARS[id].name}</div>)}
      </div>
      <div style={{ ...TXT, marginTop: 44, fontSize: 58, opacity: clamp((a - 10) / 6, 0, 1) }}>TAG A FRIEND WHO'S <span style={{ color: CHARS[tag].main }}>{CHARS[tag].name}</span></div>
    </AbsoluteFill>
  );
};

// ---- FX ------------------------------------------------------------------------------------
export const Burst: React.FC<{ at: Vec; age: number; color: string; n?: number; seed: number; big?: boolean }> = ({ at, age, color, n = 16, seed, big }) => {
  if (age < 0 || age > 28) return null;
  return (
    <g>
      {age < 8 && <circle cx={at[0]} cy={at[1]} r={(big ? 60 : 34) + age * (big ? 20 : 11)} fill="none" stroke="#fffaf0" strokeWidth={9 * (1 - age / 8)} />}
      {Array.from({ length: n }, (_, i) => {
        const a = (i / n) * Math.PI * 2 + hash(seed + i) * 0.5;
        const sp = (big ? 15 : 9) + hash(seed + i * 3) * 9;
        const x = at[0] + Math.cos(a) * sp * age, y = at[1] + Math.sin(a) * sp * age + 0.45 * age * age;
        const s = (big ? 15 : 10) * (1 - age / 28);
        return <rect key={i} x={x - s} y={y - s} width={s * 2} height={s * 2} fill={i % 3 ? color : "#fffaf0"} stroke={INK} strokeWidth={3} transform={`rotate(${age * 20 + i * 30} ${x} ${y})`} style={{ filter: `drop-shadow(0 0 8px ${color})` }} />;
      })}
    </g>
  );
};
export const Stars: React.FC<{ at: Vec; f: number; r?: number }> = ({ at, f, r = 60 }) => (
  <g>{Array.from({ length: 3 }, (_, i) => { const a = f * 0.18 + (i * Math.PI * 2) / 3; const x = at[0] + Math.cos(a) * r, y = at[1] + Math.sin(a) * r * 0.28; return <polygon key={i} points={Array.from({ length: 10 }, (_, k) => { const aa = (k / 10) * Math.PI * 2 - Math.PI / 2; const rr = k % 2 ? 8 : 18; return `${x + Math.cos(aa) * rr},${y + Math.sin(aa) * rr}`; }).join(" ")} fill="#ffe14a" stroke={INK} strokeWidth={4} />; })}</g>
);
export const Sweat: React.FC<{ head: Vec; f: number; amt: number; s?: number }> = ({ head, f, amt, s = 2 }) => {
  if (amt <= 0.05) return null;
  return <g>{Array.from({ length: 2 }, (_, i) => { const t = (f * 0.9 + i * 11) % 22; return <path key={i} d={`M ${head[0] - 30 * s - i * 14} ${head[1] - 14 * s + t * 3} q -10 14 0 18 q 10 -4 0 -18 Z`} fill="#bfe6ff" stroke={INK} strokeWidth={3} opacity={amt * (1 - t / 22)} />; })}</g>;
};
export const Vignette: React.FC = () => <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.72) 100%)" }} />;

export type Fail = { f: number; at: Vec; color: string };
export const shakeOf = (f: number, events: number[], amp = 14) => events.reduce((s, e) => s + (f >= e && f < e + 14 ? amp * Math.exp(-(f - e) / 4) : 0), 0);
export const flashOf = (f: number, events: number[], amp = 0.45) => events.reduce((m, e) => Math.max(m, f >= e && f < e + 4 ? amp * (1 - (f - e) / 4) : 0), 0);

export type Sfx = { f: number; file: string; vol: number };
export type VoiceCue = { f: number; v: string };
