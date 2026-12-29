import React from "react";
import { rnd, snap } from "../far/art";
import { C } from "./chars";

/** Flat squares flying outward (pixel particles). t = frames since the burst began. */
export const Burst: React.FC<{ cx: number; cy: number; t: number; colors?: string[]; n?: number; speed?: number; life?: number; gravity?: number; seed?: number; size?: number }> = ({
  cx,
  cy,
  t,
  colors = [C.violet, C.gold, C.lav, C.white],
  n = 60,
  speed = 18,
  life = 50,
  gravity = 0.5,
  seed = 1,
  size = 8,
}) => {
  if (t < 0 || t > life) return null;
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const a = rnd(seed + i * 1.7) * Math.PI * 2;
        const v = speed * (0.3 + rnd(seed + i * 2.9));
        const px = cx + Math.cos(a) * v * t * 0.8;
        const py = cy + Math.sin(a) * v * t * 0.8 + gravity * t * t * 0.5;
        const sz = size + Math.floor(rnd(seed + i * 4.1) * 3) * 8;
        if (t > life * 0.7 && rnd(seed + i + t) < (t - life * 0.7) / (life * 0.3)) return null;
        return <rect key={i} x={snap(px)} y={snap(py)} width={sz} height={sz} fill={colors[i % colors.length]} />;
      })}
    </g>
  );
};

/** Expanding flat ring outlines. */
export const RingPulse: React.FC<{ cx: number; cy: number; t: number; color?: string; max?: number; count?: number; life?: number; w?: number; squash?: number }> = ({
  cx,
  cy,
  t,
  color = C.lav,
  max = 600,
  count = 3,
  life = 30,
  w = 12,
  squash = 1,
}) => {
  if (t < 0 || t > life + count * 4) return null;
  return (
    <g fill="none" stroke={color} strokeWidth={w}>
      {Array.from({ length: count }, (_, i) => {
        const tt = t - i * 4;
        if (tt < 0 || tt > life) return null;
        const k = 1 - (1 - tt / life) ** 2;
        return <ellipse key={i} cx={cx} cy={cy} rx={snap(max * k)} ry={snap(max * k * squash)} opacity={1 - tt / life} />;
      })}
    </g>
  );
};

/** Jagged lightning between two points. Flickers every 2 frames. */
export const Bolt: React.FC<{ x1: number; y1: number; x2: number; y2: number; f: number; color?: string; core?: string; seed?: number; segs?: number; jag?: number; w?: number }> = ({
  x1,
  y1,
  x2,
  y2,
  f,
  color = C.violet,
  core = C.white,
  seed = 0,
  segs = 9,
  jag = 46,
  w = 12,
}) => {
  const t = Math.floor(f / 2);
  const pts = Array.from({ length: segs + 1 }, (_, i) => {
    const k = i / segs;
    const j = i === 0 || i === segs ? 0 : (rnd(seed + t * 3.1 + i * 1.9) - 0.5) * 2 * jag;
    const nx = -(y2 - y1);
    const ny = x2 - x1;
    const len = Math.hypot(nx, ny) || 1;
    return `${snap(x1 + (x2 - x1) * k + (nx / len) * j)},${snap(y1 + (y2 - y1) * k + (ny / len) * j)}`;
  }).join(" ");
  return (
    <g fill="none" strokeLinejoin="miter">
      <polyline points={pts} stroke={color} strokeWidth={w} />
      <polyline points={pts} stroke={core} strokeWidth={Math.max(4, w / 3)} />
    </g>
  );
};

/** Flat layered beam. */
export const Beam: React.FC<{ x1: number; y1: number; x2: number; y2: number; color: string; core?: string; w?: number; f: number; wobble?: number }> = ({ x1, y1, x2, y2, color, core = C.white, w = 40, f, wobble = 6 }) => {
  const ww = w + Math.sin(f * 0.8) * wobble;
  return (
    <g strokeLinecap="butt">
      <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={color} strokeWidth={ww * 1.9} opacity={0.18} />
      <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={color} strokeWidth={ww * 1.3} opacity={0.4} />
      <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={color} strokeWidth={ww} />
      <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={core} strokeWidth={ww * 0.35} />
    </g>
  );
};

/** Cubes that hover and bob: floating blocks around the Forge, floating mountains in NULL. */
export const FloatBlocks: React.FC<{ f: number; cx: number; cy: number; spread?: number; count?: number; colors?: string[]; seed?: number; size?: number; rise?: number }> = ({
  f,
  cx,
  cy,
  spread = 500,
  count = 16,
  colors = [C.violetDark, C.gold, C.violet, "#4a2a8a"],
  seed = 3,
  size = 24,
  rise = 0,
}) => (
  <g>
    {Array.from({ length: count }, (_, i) => {
      const a = rnd(seed + i * 2.3) * Math.PI * 2;
      const r = spread * (0.35 + rnd(seed + i * 1.1) * 0.65);
      const x = cx + Math.cos(a) * r;
      const y = cy + Math.sin(a) * r * 0.55 + Math.sin(f * 0.05 + i * 1.3) * 18 - rise * rnd(seed + i);
      const s = size * (1 + Math.floor(rnd(seed + i * 7.7) * 3));
      const c = colors[i % colors.length];
      return (
        <g key={i}>
          <rect x={snap(x)} y={snap(y)} width={s} height={s} fill={c} stroke={C.outline} strokeWidth={4} />
          <rect x={snap(x) + 4} y={snap(y) + 4} width={s / 3} height={s / 3} fill={C.white} opacity={0.35} />
        </g>
      );
    })}
  </g>
);

/** Tearing bars for NULL glitching. */
export const GlitchBars: React.FC<{ f: number; amt: number; x0?: number; x1?: number; y0?: number; y1?: number; colors?: string[] }> = ({ f, amt, x0 = 0, x1 = 1920, y0 = 80, y1 = 960, colors = [C.cyan, C.magenta, "#000000", "#ffffff"] }) => {
  if (amt <= 0.05) return null;
  const t = Math.floor(f / 3);
  const n = Math.floor(amt * 12);
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const y = snap(y0 + rnd(t * 3.3 + i * 5.1) * (y1 - y0));
        const w = snap(160 + rnd(t * 1.7 + i * 2.3) * 760);
        const x = snap(x0 + rnd(t * 2.9 + i * 7.7) * (x1 - x0 - w / 2));
        const h = 8 + Math.floor(rnd(t + i * 4.4) * 3) * 8;
        const c = colors[i % colors.length];
        return <rect key={i} x={x} y={y} width={w} height={h} fill={c} opacity={c === "#ffffff" ? 0.45 : 0.8} />;
      })}
    </g>
  );
};

/** A dome shield made of flat hex-ish rings. */
export const Shield: React.FC<{ cx: number; cy: number; r: number; f: number; color?: string; alpha?: number }> = ({ cx, cy, r, f, color = C.gold, alpha = 1 }) => (
  <g opacity={alpha}>
    <ellipse cx={cx} cy={cy} rx={r} ry={r} fill={color} opacity={0.1} />
    <ellipse cx={cx} cy={cy} rx={r * 0.8} ry={r * 0.8} fill={color} opacity={0.08} />
    <ellipse cx={cx} cy={cy} rx={r} ry={r} fill="none" stroke={color} strokeWidth={10} />
    <ellipse cx={cx} cy={cy} rx={r * 0.9} ry={r * 0.9} fill="none" stroke={C.lav} strokeWidth={4} strokeDasharray="24 24" strokeDashoffset={f * 2} />
    {Array.from({ length: 6 }, (_, i) => {
      const a = (i / 6) * Math.PI * 2 + f * 0.03;
      return <rect key={i} x={snap(cx + Math.cos(a) * r * 0.95) - 8} y={snap(cy + Math.sin(a) * r * 0.95) - 8} width={16} height={16} fill={C.white} opacity={0.8} />;
    })}
  </g>
);

/** Floor shockwave: flat ellipse rings sliding outward on the ground. */
export const GroundWave: React.FC<{ cx: number; y: number; t: number; color?: string; max?: number }> = ({ cx, y, t, color = C.lav, max = 1100 }) => {
  if (t < 0 || t > 30) return null;
  const k = 1 - (1 - t / 30) ** 2;
  return (
    <g fill="none" stroke={color} strokeWidth={12} opacity={1 - t / 30}>
      <ellipse cx={cx} cy={y} rx={snap(max * k)} ry={snap(max * k * 0.07)} />
      <ellipse cx={cx} cy={y} rx={snap(max * k * 0.7)} ry={snap(max * k * 0.05)} />
    </g>
  );
};

/** Flat floating sparks, slowly rising: golden particles around the Forge and the sunset. */
export const Motes: React.FC<{ f: number; w?: number; h?: number; y0?: number; count?: number; color?: string; seed?: number; speed?: number }> = ({ f, w = 1920, h = 700, y0 = 150, count = 30, color = C.gold, seed = 5, speed = 1 }) => (
  <g>
    {Array.from({ length: count }, (_, i) => {
      const x = snap(rnd(seed + i * 3.7) * w + Math.sin(f * 0.04 + i) * 20);
      const y = snap(y0 + h - ((rnd(seed + i * 5.3) * h + f * (0.6 + rnd(i) * 1.2) * speed) % h));
      const tw = Math.abs(Math.sin(f * 0.1 + i)) > 0.2 ? 1 : 0.3;
      return <rect key={i} x={x} y={y} width={i % 4 === 0 ? 12 : 8} height={i % 4 === 0 ? 12 : 8} fill={color} opacity={tw} />;
    })}
  </g>
);

export const Heart: React.FC<{ x: number; y: number; k?: number }> = ({ x, y, k = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${k})`} fill="#ff5a7a">
    <rect x={0} y={0} width={8} height={8} />
    <rect x={16} y={0} width={8} height={8} />
    <rect x={-8} y={8} width={40} height={8} />
    <rect x={-8} y={16} width={40} height={8} />
    <rect x={0} y={24} width={24} height={8} />
    <rect x={8} y={32} width={8} height={8} />
  </g>
);
