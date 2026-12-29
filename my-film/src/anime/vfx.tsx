// Shared anime VFX (moved out of DuelShort so every film can reuse them). Film-agnostic: sizes come from props.
import React from "react";
import { random } from "remotion";

export const VW = 1080;
export const VH = 1920;
const W = VW;
const H = VH;

export const Embers: React.FC<{ f: number; color: string; n: number; from: number }> = ({ f, color, n, from }) => (
  <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "screen" }}>
    {new Array(n).fill(0).map((_, i) => {
      const life = 50 + random(`el${i}`) * 60;
      const age = (f - from + random(`eo${i}`) * life) % life;
      const x = random(`ex${i}`) * W + Math.sin((f + i * 13) / 9) * 18;
      const y = H * (0.55 + random(`ey${i}`) * 0.45) - age * (6 + random(`es${i}`) * 8);
      const r = 2 + random(`er${i}`) * 4;
      return <circle key={i} cx={x} cy={y} r={r} fill={color} opacity={Math.sin((age / life) * Math.PI)} style={{ filter: `drop-shadow(0 0 6px ${color})` }} />;
    })}
  </svg>
);

// ---------------------------------------------------------------- radial speed lines (anime)
export const SpeedLines: React.FC<{ f: number; cx: number; cy: number; color?: string; inner?: number; n?: number; opacity?: number }> = ({
  f, cx, cy, color = "#fff", inner = 260, n = 90, opacity = 1,
}) => (
  <svg width={W} height={H} style={{ position: "absolute", inset: 0, opacity }}>
    {new Array(n).fill(0).map((_, i) => {
      const a = random(`sa${i}-${Math.floor(f / 2)}`) * Math.PI * 2;
      const w = 0.004 + random(`sw${i}-${Math.floor(f / 2)}`) * 0.012;
      const r0 = inner + random(`sr${i}-${Math.floor(f / 2)}`) * 220;
      const R = 2400;
      const p = (ang: number, r: number) => `${cx + Math.cos(ang) * r},${cy + Math.sin(ang) * r}`;
      return <polygon key={i} points={`${p(a, r0)} ${p(a - w, R)} ${p(a + w, R)}`} fill={color} />;
    })}
  </svg>
);

// ---------------------------------------------------------------- slash arc (red ink crescent)
export const Slash: React.FC<{ p: number; cx: number; cy: number; size: number; rot: number; fade: number }> = ({ p, cx, cy, size, rot, fade }) => {
  const d = `M ${-size} ${size * 0.15} Q 0 ${-size * 0.9} ${size} ${size * 0.15} Q 0 ${-size * 0.45} ${-size} ${size * 0.15} Z`;
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0, opacity: fade, mixBlendMode: "screen" }}>
      <defs>
        <linearGradient id="slg" x1="0" x2="1">
          <stop offset="0" stopColor="#ff1a2e" stopOpacity="0" />
          <stop offset={Math.max(0.01, p - 0.25)} stopColor="#ff1a2e" />
          <stop offset={p} stopColor="#fff2f0" />
          <stop offset={Math.min(1, p + 0.001)} stopColor="#fff" stopOpacity="0" />
        </linearGradient>
      </defs>
      <g transform={`translate(${cx} ${cy}) rotate(${rot})`} style={{ filter: "drop-shadow(0 0 18px #ff2040) drop-shadow(0 0 40px #ff0030)" }}>
        <path d={d} fill="url(#slg)" />
        <path d={d} fill="none" stroke="#2a0008" strokeWidth={3} opacity={0.6 * p} transform="scale(1.02)" />
      </g>
    </svg>
  );
};

// ---------------------------------------------------------------- blue stillness rings
export const Rings: React.FC<{ f: number; at: number; cx: number; cy: number; color: string; n?: number; speed?: number }> = ({ f, at, cx, cy, color, n = 5, speed = 22 }) => (
  <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "screen" }}>
    {new Array(n).fill(0).map((_, i) => {
      const age = f - at - i * 4;
      if (age < 0) return null;
      const r = 40 + age * speed;
      const o = Math.max(0, 1 - age / 26);
      return <ellipse key={i} cx={cx} cy={cy} rx={r} ry={r * 0.82} fill="none" stroke={color} strokeWidth={10 * o + 2} opacity={o}
        style={{ filter: `drop-shadow(0 0 14px ${color})` }} />;
    })}
  </svg>
);

// ---------------------------------------------------------------- shards flying outward
export const Shards: React.FC<{ f: number; at: number; cx: number; cy: number; color: string }> = ({ f, at, cx, cy, color }) => {
  const age = f - at;
  if (age < 0 || age > 30) return null;
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      {new Array(36).fill(0).map((_, i) => {
        const a = random(`sh${i}`) * Math.PI * 2;
        const v = 18 + random(`sv${i}`) * 34;
        const x = cx + Math.cos(a) * v * age;
        const y = cy + Math.sin(a) * v * age + 0.6 * age * age;
        const s = 10 + random(`ss${i}`) * 26;
        const r = age * (random(`sr${i}`) * 30 - 15);
        return <polygon key={i} points={`0,${-s} ${s * 0.5},${s * 0.6} ${-s * 0.6},${s * 0.4}`} transform={`translate(${x} ${y}) rotate(${r})`}
          fill={color} stroke="#1a0006" strokeWidth={2} opacity={1 - age / 30} />;
      })}
    </svg>
  );
};

// ---------------------------------------------------------------- orb (glowing energy sphere)
export const Orb: React.FC<{ x: number; y: number; r: number; color: string; core?: string }> = ({ x, y, r, color, core = "#fff" }) => (
  <div style={{
    position: "absolute", left: x - r, top: y - r, width: r * 2, height: r * 2, borderRadius: "50%",
    background: `radial-gradient(circle, ${core} 0%, ${core} 22%, ${color} 48%, transparent 72%)`,
    boxShadow: `0 0 ${r * 1.2}px ${r * 0.5}px ${color}`, mixBlendMode: "screen",
  }} />
);

// ---------------------------------------------------------------- aura flames (turbulent gradient walls)
export const Aura: React.FC<{ f: number; side: "L" | "R"; color: string; strength: number }> = ({ f, side, color, strength }) => {
  const t = Math.floor(f / 2) * 2; // animate on twos, like hand-drawn effects
  const id = `ag${side}`;
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "screen", opacity: strength }}>
      <defs>
        <linearGradient id={id} x1="0" y1="1" x2="0" y2="0">
          <stop offset="0" stopColor="#ffffff" stopOpacity="0.95" />
          <stop offset="0.3" stopColor={color} stopOpacity="0.9" />
          <stop offset="1" stopColor={color} stopOpacity="0" />
        </linearGradient>
      </defs>
      <g style={{ filter: `drop-shadow(0 0 22px ${color})` }}>
        {new Array(9).fill(0).map((_, i) => {
          const base = side === "L" ? 40 + i * 52 : W - 40 - i * 52;
          const hgt = 700 + random(`ah${side}${i}`) * 600 + Math.sin(t / 3 + i) * 120;
          const w = 70 + random(`aw${side}${i}`) * 60;
          const sway = Math.sin(t / 4 + i * 1.7) * 90 + (side === "L" ? 120 : -120) * (i / 9);
          const y0 = H + 40;
          const tipX = base + sway;
          const d = `M ${base - w} ${y0} C ${base - w * 0.8} ${y0 - hgt * 0.45}, ${tipX - w * 0.3} ${y0 - hgt * 0.7}, ${tipX} ${y0 - hgt}
            C ${tipX + w * 0.2} ${y0 - hgt * 0.7}, ${base + w * 0.9} ${y0 - hgt * 0.45}, ${base + w} ${y0} Z`;
          return <path key={i} d={d} fill={`url(#${id})`} opacity={0.55 + 0.45 * random(`ao${side}${i}${t}`)} />;
        })}
      </g>
    </svg>
  );
};

