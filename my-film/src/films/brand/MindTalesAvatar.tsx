import React from "react";
import { AbsoluteFill } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { CHARS, CharId } from "../wall/rig";

const { fontFamily } = loadFont();
const INK = "#0d0a16";

// Mind Tales channel avatar: one white stickman head (the "mind"), four trait-coloured
// story wisps rising out of it (Motivation, Madness, Obsession, Discipline). Square
// 1000x1000 viewBox; everything sits inside the circle YouTube crops to.

type V = [number, number];
const bez = (p: V[], t: number): V => {
  const u = 1 - t;
  const a = u * u * u, b = 3 * u * u * t, c = 3 * u * t * t, d = t * t * t;
  return [a * p[0][0] + b * p[1][0] + c * p[2][0] + d * p[3][0], a * p[0][1] + b * p[1][1] + c * p[2][1] + d * p[3][1]];
};
/** tapered flame shape along a cubic: wide at the head, pointed at the tip */
const taper = (p: V[], w0: number) => {
  const L: V[] = [], R: V[] = [];
  const N = 40;
  for (let i = 0; i <= N; i++) {
    const t = i / N;
    const q = bez(p, t), q2 = bez(p, Math.min(1, t + 0.01)), q1 = bez(p, Math.max(0, t - 0.01));
    const dx = q2[0] - q1[0], dy = q2[1] - q1[1], l = Math.hypot(dx, dy) || 1;
    const w = w0 * Math.pow(1 - t, 0.6) * (0.85 + 0.3 * Math.sin(t * Math.PI));
    L.push([q[0] - (dy / l) * w, q[1] + (dx / l) * w]);
    R.push([q[0] + (dy / l) * w, q[1] - (dx / l) * w]);
  }
  const pts = [...L, ...R.reverse()];
  return "M " + pts.map((v) => `${v[0].toFixed(1)} ${v[1].toFixed(1)}`).join(" L ") + " Z";
};

const HX = 500, HY = 505, HR = 195;
const WISPS: { id: CharId; p: V[]; w: number }[] = [
  { id: "mot", p: [[HX - 120, HY - 150], [HX - 250, HY - 210], [HX - 150, HY - 330], [HX - 265, HY - 385]], w: 52 },
  { id: "mad", p: [[HX - 45, HY - 185], [HX - 120, HY - 270], [HX + 10, HY - 340], [HX - 95, HY - 425]], w: 50 },
  { id: "obs", p: [[HX + 45, HY - 185], [HX + 120, HY - 270], [HX - 10, HY - 340], [HX + 95, HY - 425]], w: 50 },
  { id: "dis", p: [[HX + 120, HY - 150], [HX + 250, HY - 210], [HX + 150, HY - 330], [HX + 265, HY - 385]], w: 52 },
];

export const MindTalesAvatar: React.FC<{ text?: boolean }> = ({ text = true }) => (
  <AbsoluteFill style={{ background: "#07060e" }}>
    <svg viewBox="0 0 1000 1000" width="100%" height="100%">
      <defs>
        <radialGradient id="bg" cx="0.5" cy="0.42" r="0.62">
          <stop offset="0" stopColor="#3a2470" />
          <stop offset="0.55" stopColor="#170f33" />
          <stop offset="1" stopColor="#07060e" />
        </radialGradient>
        <radialGradient id="headg" cx="0.36" cy="0.3" r="0.85">
          <stop offset="0" stopColor="#ffffff" />
          <stop offset="0.55" stopColor="#f1ecff" />
          <stop offset="1" stopColor="#b9aee0" />
        </radialGradient>
        <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#c8b6ff" stopOpacity="0.55" />
          <stop offset="1" stopColor="#c8b6ff" stopOpacity="0" />
        </radialGradient>
        <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18" /></filter>
        <filter id="blur2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" /></filter>
      </defs>
      <rect width="1000" height="1000" fill="url(#bg)" />
      {/* faint stars */}
      {Array.from({ length: 40 }, (_, i) => {
        const a = i * 2.399, r = 300 + ((i * 97) % 170);
        return <circle key={i} cx={500 + Math.cos(a) * r} cy={470 + Math.sin(a) * r} r={(i % 3) + 1.5} fill="#e8e0ff" opacity={0.25 + (i % 4) * 0.1} />;
      })}
      <circle cx={HX} cy={HY - 60} r={360} fill="url(#halo)" />
      {/* wisp glows */}
      {WISPS.map((w) => <path key={`g${w.id}`} d={taper(w.p, w.w * 1.9)} fill={CHARS[w.id].glow} opacity={0.75} filter="url(#blur)" />)}
      {/* wisps: ink outline, colour, light core */}
      {WISPS.map((w) => (
        <g key={w.id}>
          <path d={taper(w.p, w.w)} fill={CHARS[w.id].main} stroke={INK} strokeWidth={11} strokeLinejoin="round" />
          <path d={taper([w.p[0], w.p[1], w.p[2], w.p[3]], w.w * 0.38)} fill={CHARS[w.id].light} opacity={0.9} filter="url(#blur2)" />
        </g>
      ))}
      {/* head */}
      <circle cx={HX} cy={HY} r={HR + 40} fill="#c8b6ff" opacity={0.35} filter="url(#blur)" />
      <circle cx={HX} cy={HY} r={HR} fill="url(#headg)" stroke={INK} strokeWidth={16} />
      <path d={`M ${HX - 120} ${HY - 85} Q ${HX - 70} ${HY - 140} ${HX - 5} ${HY - 150}`} stroke="#ffffff" strokeWidth={14} fill="none" strokeLinecap="round" opacity={0.9} />
      {/* face: confident, a bit mischievous */}
      {[-70, 70].map((dx, i) => (
        <g key={i}>
          <ellipse cx={HX + dx} cy={HY + 5} rx={34} ry={43} fill="#ffffff" stroke={INK} strokeWidth={9} />
          <ellipse cx={HX + dx + 7} cy={HY + 12} rx={17} ry={23} fill={INK} />
          <circle cx={HX + dx + 12} cy={HY + 4} r={5.5} fill="#ffffff" />
          <path d={i === 0 ? `M ${HX + dx - 36} ${HY - 52} L ${HX + dx + 30} ${HY - 40}` : `M ${HX + dx - 30} ${HY - 44} L ${HX + dx + 36} ${HY - 62}`} stroke={INK} strokeWidth={13} strokeLinecap="round" />
        </g>
      ))}
      <path d={`M ${HX - 52} ${HY + 82} Q ${HX + 5} ${HY + 122} ${HX + 62} ${HY + 70}`} stroke={INK} strokeWidth={12} fill="none" strokeLinecap="round" />
      {text && (
        <text x={500} y={872} textAnchor="middle" fontFamily={fontFamily} fontSize={132} letterSpacing={4}
          fill="#fffaf0" stroke={INK} strokeWidth={22} strokeLinejoin="round" style={{ paintOrder: "stroke fill" }}>
          MIND <tspan fill="#ffe14a">TALES</tspan>
        </text>
      )}
    </svg>
  </AbsoluteFill>
);
