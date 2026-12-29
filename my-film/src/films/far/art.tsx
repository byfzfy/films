import React from "react";

/** Shared drawing pieces for FAR. Everything is flat colour and crisp rectangles: the pixel filter does the rest. */

export const PAL = {
  sky: "#0a0b18",
  skyDeep: "#06070f",
  floorLine: "#4a4a62",
  groundDark: "#06060d",
  grassA: "#244a2c",
  grassB: "#0a3c10",
  dirtA: "#2c1c10",
  dirtB: "#18100c",
  towerBase: "#2c1a4c",
  towerStripe: "#1c1238",
  towerCap: "#4a3a8a",
  towerLit: "#7a4a3a",
  amber: "#F2A93B",
  sun: "#ff7a30",
  sunDisc: "#ffb35a",
  moon: "#b9c6ff",
  violet: "#8B5CFF",
  pack: "#6b4a2a",
  packDark: "#4a3018",
  outline: "#1A0F05",
  torchWood: "#5a3a1c",
  flame: "#ffcf6a",
  flameHot: "#fff0c0",
};

/** Deterministic 0..1 noise, so every frame of every render is identical. */
export const rnd = (n: number) => {
  const x = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};
export const snap = (v: number, g = 4) => Math.round(v / g) * g;

/** Light as stepped rings: a few flat circles of one colour at low opacity that stack up toward the centre. */
export const Rings: React.FC<{ cx: number; cy: number; radii: number[]; color: string; base?: number; step?: number; squash?: number }> = ({
  cx,
  cy,
  radii,
  color,
  base = 0.14,
  step = 0,
  squash = 1,
}) => (
  <g>
    {radii.map((r, i) => (
      <ellipse key={r} cx={cx} cy={cy} rx={r} ry={r * squash} fill={color} opacity={base + i * step} />
    ))}
  </g>
);

/** Flat floor pool under a light: stacked flat ellipses. */
export const FloorPool: React.FC<{ cx: number; y: number; color: string; w: number; amount?: number }> = ({ cx, y, color, w, amount = 1 }) => (
  <g>
    {[1, 0.66, 0.36].map((k) => (
      <ellipse key={k} cx={cx} cy={y} rx={w * k} ry={(w * k) / 9} fill={color} opacity={0.14 * amount} />
    ))}
  </g>
);

export const Stars: React.FC<{ frame: number; seed?: number; count?: number; w?: number; h?: number }> = ({ frame, seed = 1, count = 40, w = 1920, h = 640 }) => (
  <g>
    {Array.from({ length: count }, (_, i) => {
      const x = snap(rnd(seed + i * 3.1) * w);
      const y = snap(rnd(seed + i * 5.7 + 9) * h);
      const tw = 0.35 + 0.45 * Math.abs(Math.sin(frame * 0.05 + i * 1.7));
      return <rect key={i} x={x} y={y} width={8} height={8} fill="#dfe6ff" opacity={tw} />;
    })}
  </g>
);

/** The Far Lands: huge stretched cliffs with horizontal bands. `glitch` (0..1) shears the bands and throws squares around. */
export const FarTowers: React.FC<{
  x0: number;
  x1: number;
  baseY: number;
  minH: number;
  maxH: number;
  seed?: number;
  frame?: number;
  glitch?: number;
  colW?: number;
  lit?: number;
}> = ({ x0, x1, baseY, minH, maxH, seed = 3, frame = 0, glitch = 0, colW = 80, lit = 0 }) => {
  const cols = Math.ceil((x1 - x0) / colW);
  const t = Math.floor(frame / 4);
  return (
    <g>
      {Array.from({ length: cols }, (_, i) => {
        const x = x0 + i * colW;
        const h = snap(minH + rnd(seed + i * 1.3) * (maxH - minH));
        const top = baseY - h;
        const bands = Math.floor(h / 48);
        return (
          <g key={i}>
            <rect x={x} y={top} width={colW} height={h} fill={PAL.towerBase} />
            {Array.from({ length: bands }, (_, b) => {
              const by = top + 24 + b * 48;
              const sheared = glitch > 0 && rnd(seed + i * 7 + b * 3 + t * 0.37) < glitch * 0.35;
              const dx = sheared ? snap((rnd(i + b + t) - 0.5) * 160 * glitch) : 0;
              return <rect key={b} x={x + dx} y={by} width={colW} height={16} fill={sheared ? PAL.towerCap : PAL.towerStripe} />;
            })}
            <rect x={x} y={top} width={colW} height={16} fill={PAL.towerCap} />
            {lit > 0 && <rect x={x} y={top} width={12} height={h} fill={PAL.towerLit} opacity={0.35 * lit} />}
          </g>
        );
      })}
      {glitch > 0 &&
        Array.from({ length: Math.floor(glitch * 26) }, (_, k) => {
          const px = x0 + rnd(seed + k * 2.9 + t * 0.7) * (x1 - x0);
          const py = baseY - rnd(seed + k * 4.1 + t * 0.3) * maxH;
          const sz = 8 + Math.floor(rnd(k + t) * 3) * 8;
          return <rect key={k} x={snap(px)} y={snap(py)} width={sz} height={sz} fill={k % 3 === 0 ? PAL.violet : k % 3 === 1 ? PAL.towerCap : "#ffffff"} opacity={k % 3 === 2 ? 0.5 : 0.85} />;
        })}
    </g>
  );
};

/** A torch on the ground: post, flickering flame squares, stepped light and a floor pool. */
export const Torch: React.FC<{ x: number; y: number; frame: number; light?: number; seed?: number }> = ({ x, y, frame, light = 1, seed = 0 }) => {
  const f = Math.abs(Math.sin(frame * 0.35 + seed)) > 0.55 ? 1 : 0;
  const h = 100;
  return (
    <g>
      <Rings cx={x} cy={y - h - 8} radii={[190, 130, 84, 44]} color={PAL.sun} base={0.14 * light} step={0} />
      <FloorPool cx={x} y={y + 2} color={PAL.sun} w={170} amount={light} />
      <rect x={x - 8} y={y - h} width={16} height={h} fill={PAL.torchWood} />
      <rect x={x - 16} y={y - h - 24 - f * 8} width={32} height={24 + f * 8} fill="#ffa040" />
      <rect x={x - 8} y={y - h - 40 - f * 8} width={16} height={24} fill={PAL.flame} />
      <rect x={x - 4} y={y - h - 28} width={8} height={12} fill={PAL.flameHot} />
    </g>
  );
};

/** Ember's backpack. Draw it BEFORE Ember so it sits on his back (he faces right, so it is on his left). */
export const Backpack: React.FC<{ x: number; y: number; scale?: number; patched?: boolean; sy?: number }> = ({ x, y, scale = 1, patched = false, sy = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${scale} ${scale * sy})`}>
    <rect x={-88} y={-232} width={56} height={104} fill={PAL.pack} stroke={PAL.outline} strokeWidth={8} />
    <rect x={-80} y={-224} width={40} height={32} fill={PAL.packDark} />
    <rect x={-92} y={-248} width={64} height={16} fill={PAL.packDark} stroke={PAL.outline} strokeWidth={8} />
    {patched && <rect x={-72} y={-172} width={24} height={24} fill="#8a6a3a" stroke={PAL.outline} strokeWidth={4} />}
  </g>
);

/** Ground made of 80px blocks. `scroll` slides it to the left (snapped to the 4px grid so it never shimmers). */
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
  const off = frozen ? 0 : snap(scroll) % size;
  const first = Math.floor(snap(scroll) / size);
  const n = Math.ceil(w / size) + 2;
  return (
    <g>
      <rect x={0} y={y} width={w} height={h - y} fill={PAL.groundDark} />
      {Array.from({ length: n }, (_, i) => {
        const idx = first + i;
        const x = i * size - off;
        const v = rnd(idx * 1.7);
        const bad = glitch > 0 && rnd(idx * 3.3 + Math.floor(frame / 3) * 0.91) < glitch * 0.3;
        const dy = bad ? snap((rnd(idx + frame) - 0.5) * 80 * glitch) : 0;
        const top = tint ? (v > 0.5 ? PAL.towerBase : PAL.towerStripe) : snow ? (v > 0.5 ? "#4a4a8a" : "#3a3a70") : v > 0.5 ? PAL.grassA : PAL.grassB;
        return (
          <g key={i} transform={`translate(0 ${dy})`}>
            <rect x={x} y={y + 4} width={size} height={24} fill={bad ? PAL.violet : top} />
            <rect x={x} y={y + 28} width={size} height={size} fill={v > 0.3 ? PAL.dirtA : PAL.dirtB} />
            <rect x={x + 8} y={y + 44 + Math.floor(v * 3) * 8} width={16} height={8} fill={PAL.dirtB} />
          </g>
        );
      })}
      <rect x={0} y={y - 4} width={w} height={8} fill={PAL.floorLine} />
    </g>
  );
};

/** Blocky far hills: columns of different heights, tiled and scrolled. */
export const Hills: React.FC<{ y: number; scroll: number; color: string; minH: number; maxH: number; seed: number; colW?: number; w?: number }> = ({ y, scroll, color, minH, maxH, seed, colW = 80, w = 1920 }) => {
  const off = snap(scroll) % colW;
  const first = Math.floor(snap(scroll) / colW);
  const n = Math.ceil(w / colW) + 2;
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const idx = first + i;
        const h = snap(minH + Math.floor(rnd(seed + Math.floor(idx / 3) * 2.3) * 4) * ((maxH - minH) / 4));
        return <rect key={i} x={i * colW - off} y={y - h} width={colW} height={h} fill={color} />;
      })}
    </g>
  );
};

/** Blocky tree for the near parallax layer. */
export const Tree: React.FC<{ x: number; y: number; s?: number; color?: string }> = ({ x, y, s = 1, color = "#0e1c16" }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-16} y={-160} width={32} height={160} fill="#1c1410" />
    <rect x={-80} y={-280} width={160} height={120} fill={color} />
    <rect x={-48} y={-328} width={96} height={48} fill={color} />
  </g>
);
