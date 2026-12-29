import React from "react";
import { rnd } from "./art";

/**
 * Cartoon kit for FAR: thick dark outlines, soft gradient lighting, big glows, richer backgrounds.
 * Dark moody rooms and nights like a late-night animated short, with bright warm light where the story has a light source.
 */

export const T = {
  ink: "#0d0a16",
  grassTop: "#3f8f45",
  grassDark: "#2a6a35",
  dirtA: "#6b4226",
  dirtB: "#55331c",
  dirtSpeck: "#3e2412",
  towerA: "#5b3aa8",
  towerB: "#3a2478",
  towerCap: "#8a6ae0",
  towerLit: "#ff9a6a",
  violet: "#8B5CFF",
  sun: "#ff8a3a",
  sunDisc: "#ffc36a",
  flame: "#ffd36a",
  flameHot: "#fff3c4",
  wood: "#7a4b22",
  pack: "#8a5a2c",
  packDark: "#6a4220",
};

/** Gradient definitions used across the film: drop this inside the <svg>. */
export const ToonDefs: React.FC = () => (
  <defs>
    <radialGradient id="glowWarm">
      <stop offset="0%" stopColor="#ffb060" stopOpacity={0.85} />
      <stop offset="35%" stopColor="#ff8a3a" stopOpacity={0.35} />
      <stop offset="100%" stopColor="#ff6a20" stopOpacity={0} />
    </radialGradient>
    <radialGradient id="glowMoon">
      <stop offset="0%" stopColor="#c9d6ff" stopOpacity={0.7} />
      <stop offset="40%" stopColor="#8aa0ff" stopOpacity={0.22} />
      <stop offset="100%" stopColor="#6a80ff" stopOpacity={0} />
    </radialGradient>
    <radialGradient id="glowViolet">
      <stop offset="0%" stopColor="#8B5CFF" stopOpacity={0.6} />
      <stop offset="45%" stopColor="#6a3ae0" stopOpacity={0.22} />
      <stop offset="100%" stopColor="#4a20c0" stopOpacity={0} />
    </radialGradient>
    <radialGradient id="glowSun">
      <stop offset="0%" stopColor="#ffd08a" stopOpacity={0.95} />
      <stop offset="30%" stopColor="#ff9a4a" stopOpacity={0.45} />
      <stop offset="100%" stopColor="#ff6a30" stopOpacity={0} />
    </radialGradient>
    <linearGradient id="gEmber" x1="0" y1="0" x2="0.4" y2="1">
      <stop offset="0%" stopColor="#ffc860" />
      <stop offset="100%" stopColor="#e8902a" />
    </linearGradient>
    <linearGradient id="gTower" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stopColor="#7a58d0" />
      <stop offset="100%" stopColor="#2e1c66" />
    </linearGradient>
    <linearGradient id="gDirt" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stopColor="#7a4c2a" />
      <stop offset="100%" stopColor="#4a2c16" />
    </linearGradient>
    <radialGradient id="vignette" cx="0.5" cy="0.5" r="0.75">
      <stop offset="55%" stopColor="#000" stopOpacity={0} />
      <stop offset="100%" stopColor="#000" stopOpacity={0.7} />
    </radialGradient>
  </defs>
);

export const Glow: React.FC<{ cx: number; cy: number; r: number; kind?: "warm" | "moon" | "violet" | "sun"; opacity?: number; squash?: number }> = ({ cx, cy, r, kind = "warm", opacity = 1, squash = 1 }) => (
  <ellipse cx={cx} cy={cy} rx={r} ry={r * squash} fill={`url(#glow${kind[0].toUpperCase()}${kind.slice(1)})`} opacity={opacity} style={{ mixBlendMode: "screen" }} />
);

export const FloorPool: React.FC<{ cx: number; y: number; w: number; amount?: number }> = ({ cx, y, w, amount = 1 }) => (
  <Glow cx={cx} cy={y} r={w} kind="warm" opacity={0.55 * amount} squash={0.14} />
);

export const Stars: React.FC<{ frame: number; seed?: number; count?: number; w?: number; h?: number }> = ({ frame, seed = 1, count = 40, w = 1920, h = 640 }) => (
  <g>
    {Array.from({ length: count }, (_, i) => {
      const x = rnd(seed + i * 3.1) * w;
      const y = rnd(seed + i * 5.7 + 9) * h;
      const r = 1.6 + rnd(i + seed) * 2.2;
      const tw = 0.35 + 0.55 * Math.abs(Math.sin(frame * 0.05 + i * 1.7));
      return (
        <g key={i} opacity={tw}>
          <circle cx={x} cy={y} r={r * 3.2} fill="#9fb4ff" opacity={0.18} />
          <circle cx={x} cy={y} r={r} fill="#eef2ff" />
        </g>
      );
    })}
  </g>
);

/** Smooth rolling hills: a polygon whose top edge is a sum of sines, scrolled sideways. Soft rim highlight on top. */
export const Hills: React.FC<{ y: number; scroll: number; color: string; rim?: string; minH: number; maxH: number; seed: number; w?: number }> = ({ y, scroll, color, rim, minH, maxH, seed, w = 1920 }) => {
  const pts: string[] = [];
  for (let x = -40; x <= w + 40; x += 40) {
    const wx = x + scroll;
    const n = 0.5 + 0.28 * Math.sin(wx * 0.0021 + seed) + 0.17 * Math.sin(wx * 0.0057 + seed * 2.3) + 0.05 * Math.sin(wx * 0.013 + seed * 5);
    const py = y - (minH + (maxH - minH) * n);
    pts.push(`${x},${py.toFixed(1)}`);
  }
  const d = `M -40 ${y + 4} L ${pts.join(" L ")} L ${w + 40} ${y + 4} Z`;
  return (
    <g>
      <path d={d} fill={color} />
      {rim && <path d={`M ${pts.join(" L ")}`} fill="none" stroke={rim} strokeWidth={4} opacity={0.55} />}
    </g>
  );
};

/** Block tree: chunky rounded leaf cubes with a light top-left edge. */
export const Tree: React.FC<{ x: number; y: number; s?: number; leaf?: string; leafLight?: string }> = ({ x, y, s = 1, leaf = "#2c7a3a", leafLight = "#4aa856" }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} stroke={T.ink} strokeWidth={6} strokeLinejoin="round">
    <rect x={-18} y={-170} width={36} height={170} rx={4} fill="#6a4020" />
    <rect x={-12} y={-170} width={10} height={170} fill="#8a5a30" stroke="none" />
    <rect x={-92} y={-290} width={184} height={130} rx={14} fill={leaf} />
    <rect x={-56} y={-350} width={112} height={70} rx={14} fill={leaf} />
    <rect x={-80} y={-280} width={60} height={22} rx={8} fill={leafLight} stroke="none" opacity={0.75} />
    <rect x={-44} y={-340} width={46} height={20} rx={8} fill={leafLight} stroke="none" opacity={0.75} />
  </g>
);

/** Ground of 80px blocks that scrolls left. */
export const Ground: React.FC<{ y: number; scroll: number; h?: number; w?: number; tint?: number; frozen?: boolean; glitch?: number; frame?: number; snow?: boolean }> = ({
  y,
  scroll,
  h = 1080,
  w = 1920,
  tint = 0,
  frozen = false,
  glitch = 0,
  frame = 0,
  snow = false,
}) => {
  const size = 80;
  const off = frozen ? 0 : scroll % size;
  const first = Math.floor(scroll / size);
  const n = Math.ceil(w / size) + 2;
  return (
    <g stroke={T.ink} strokeWidth={4} strokeLinejoin="round">
      <rect x={-10} y={y} width={w + 20} height={h - y} fill={tint ? T.towerB : "url(#gDirt)"} stroke="none" />
      {Array.from({ length: n }, (_, i) => {
        const idx = first + i;
        const x = i * size - off;
        const v = rnd(idx * 1.7);
        const bad = glitch > 0 && rnd(idx * 3.3 + Math.floor(frame / 3) * 0.91) < glitch * 0.3;
        const dy = bad ? (rnd(idx + frame) - 0.5) * 80 * glitch : 0;
        const top = bad ? T.violet : tint ? (v > 0.5 ? T.towerCap : "#6a4ac0") : snow ? (v > 0.5 ? "#e8eeff" : "#cfd8f4") : v > 0.5 ? T.grassTop : T.grassDark;
        return (
          <g key={i} transform={`translate(0 ${dy})`}>
            <rect x={x} y={y + 22} width={size} height={size} fill={tint ? (v > 0.3 ? T.towerB : "#2a1a5a") : v > 0.3 ? T.dirtA : T.dirtB} />
            <rect x={x + 12} y={y + 48 + Math.floor(v * 3) * 10} width={14} height={9} rx={2} fill={T.dirtSpeck} stroke="none" opacity={0.7} />
            <rect x={x + 44} y={y + 36 + Math.floor(v * 4) * 8} width={10} height={8} rx={2} fill={T.dirtSpeck} stroke="none" opacity={0.6} />
            <rect x={x} y={y - 4} width={size} height={28} rx={4} fill={top} />
            <rect x={x + 6} y={y} width={size - 12} height={7} rx={3} fill="#ffffff" stroke="none" opacity={0.2} />
          </g>
        );
      })}
    </g>
  );
};

/** The Far Lands: huge stretched cliffs with horizontal bands. `glitch` (0..1) shears the bands. */
export const FarTowers: React.FC<{ x0: number; x1: number; baseY: number; minH: number; maxH: number; seed?: number; frame?: number; glitch?: number; colW?: number; lit?: number }> = ({
  x0,
  x1,
  baseY,
  minH,
  maxH,
  seed = 3,
  frame = 0,
  glitch = 0,
  colW = 80,
  lit = 0,
}) => {
  const cols = Math.ceil((x1 - x0) / colW);
  const t = Math.floor(frame / 4);
  return (
    <g stroke={T.ink} strokeWidth={5} strokeLinejoin="round">
      {Array.from({ length: cols }, (_, i) => {
        const x = x0 + i * colW;
        const h = minH + rnd(seed + i * 1.3) * (maxH - minH);
        const top = baseY - h;
        const bands = Math.floor(h / 52);
        return (
          <g key={i}>
            <rect x={x} y={top} width={colW} height={h} fill="url(#gTower)" />
            {Array.from({ length: bands }, (_, b) => {
              const by = top + 26 + b * 52;
              const sheared = glitch > 0 && rnd(seed + i * 7 + b * 3 + t * 0.37) < glitch * 0.35;
              const dx = sheared ? (rnd(i + b + t) - 0.5) * 160 * glitch : 0;
              return <rect key={b} x={x + dx} y={by} width={colW} height={14} fill={sheared ? T.towerCap : T.towerB} stroke="none" opacity={sheared ? 0.95 : 0.7} />;
            })}
            <rect x={x} y={top} width={colW} height={18} rx={4} fill={T.towerCap} />
            {lit > 0 && <rect x={x} y={top} width={14} height={h} fill={T.towerLit} stroke="none" opacity={0.3 * lit} />}
          </g>
        );
      })}
      {glitch > 0 &&
        Array.from({ length: Math.floor(glitch * 26) }, (_, k) => {
          const px = x0 + rnd(seed + k * 2.9 + t * 0.7) * (x1 - x0);
          const py = baseY - rnd(seed + k * 4.1 + t * 0.3) * maxH;
          const sz = 10 + Math.floor(rnd(k + t) * 3) * 10;
          return <rect key={k} x={px} y={py} width={sz} height={sz} fill={k % 3 === 0 ? T.violet : k % 3 === 1 ? T.towerCap : "#ffffff"} stroke="none" opacity={k % 3 === 2 ? 0.5 : 0.85} />;
        })}
    </g>
  );
};

/** A torch on the ground: stick, flickering flame, big soft glow and a floor pool. */
export const Torch: React.FC<{ x: number; y: number; frame: number; light?: number; seed?: number }> = ({ x, y, frame, light = 1, seed = 0 }) => {
  const f = 0.5 + 0.5 * Math.sin(frame * 0.42 + seed) * Math.sin(frame * 0.17 + seed * 2);
  const h = 104;
  const top = y - h;
  const fh = 46 + f * 14;
  return (
    <g>
      <Glow cx={x} cy={top - 20} r={290 + f * 24} kind="warm" opacity={light} />
      <FloorPool cx={x} y={y + 3} w={210} amount={light} />
      <rect x={x - 9} y={top} width={18} height={h} rx={3} fill={T.wood} stroke={T.ink} strokeWidth={5} />
      <rect x={x - 4} y={top + 4} width={5} height={h - 10} fill="#a8703a" opacity={0.6} />
      <path d={`M ${x - 20} ${top + 2} C ${x - 28} ${top - fh * 0.5}, ${x - 8} ${top - fh * 0.8}, ${x} ${top - fh} C ${x + 8} ${top - fh * 0.8}, ${x + 28} ${top - fh * 0.5}, ${x + 20} ${top + 2} Z`} fill="#ff9a3a" stroke={T.ink} strokeWidth={5} strokeLinejoin="round" />
      <path d={`M ${x - 11} ${top} C ${x - 14} ${top - fh * 0.35}, ${x - 3} ${top - fh * 0.55}, ${x} ${top - fh * 0.65} C ${x + 3} ${top - fh * 0.55}, ${x + 14} ${top - fh * 0.35}, ${x + 11} ${top} Z`} fill={T.flame} />
      <ellipse cx={x} cy={top - 6} rx={5} ry={9} fill={T.flameHot} />
    </g>
  );
};

/** Ember's backpack, drawn before Ember so it sits on his back. */
export const Backpack: React.FC<{ x: number; y: number; scale?: number; patched?: boolean; sy?: number }> = ({ x, y, scale = 1, patched = false, sy = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${scale} ${scale * sy})`} stroke={T.ink} strokeWidth={6} strokeLinejoin="round">
    <rect x={-92} y={-236} width={60} height={108} rx={14} fill={T.pack} />
    <rect x={-84} y={-226} width={44} height={34} rx={8} fill={T.packDark} />
    <rect x={-96} y={-252} width={68} height={22} rx={10} fill={T.packDark} />
    {patched && <rect x={-76} y={-176} width={26} height={26} rx={4} fill="#b8884a" strokeWidth={4} />}
  </g>
);

export const Moon: React.FC<{ x: number; y: number; k: number }> = ({ x, y, k }) => (
  <g>
    <Glow cx={x} cy={y} r={360 * k} kind="moon" />
    <circle cx={x} cy={y} r={46 * k} fill="#eef2ff" stroke="#b9c6ff" strokeWidth={4} />
    <circle cx={x - 14 * k} cy={y - 10 * k} r={10 * k} fill="#cfd8ff" />
    <circle cx={x + 14 * k} cy={y + 12 * k} r={7 * k} fill="#cfd8ff" />
  </g>
);

export const Sun: React.FC<{ x: number; y: number; r: number }> = ({ x, y, r }) => (
  <g>
    <Glow cx={x} cy={y} r={r * 9} kind="sun" />
    <circle cx={x} cy={y} r={r} fill={T.sunDisc} stroke="#ff9a4a" strokeWidth={5} />
  </g>
);

export const Heart: React.FC<{ x: number; y: number; k?: number }> = ({ x, y, k = 1 }) => (
  <path transform={`translate(${x} ${y}) scale(${k})`} d="M 12 38 C -14 18 -6 -6 12 6 C 30 -6 38 18 12 38 Z" fill="#ff5a7a" stroke={T.ink} strokeWidth={5} strokeLinejoin="round" />
);
