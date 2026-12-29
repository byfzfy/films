import React from "react";
import { Easing, interpolate, spring } from "remotion";
import { C, FLOOR } from "./chars";
import { rnd, snap } from "../far/art";

export type Cam = { z: number; cx: number; cy: number };
export type ShotOut = {
  cam?: Cam;
  world: React.ReactNode;
  /** extra camera shake in px (on top of hit shake) */
  shake?: number;
  /** 0..1 black overlay */
  dark?: number;
  /** hide the HUD for this shot */
  noHud?: boolean;
  /** full-screen white (0..1) */
  white?: number;
};
export type Ctx = { t: number; f: number; n: number };

export const L = (t: number, a: [number, number], b: [number, number]) => interpolate(t, a, b, { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
export const LE = (t: number, a: [number, number], b: [number, number]) =>
  interpolate(t, a, b, { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.quad) });
export const LO = (t: number, a: [number, number], b: [number, number]) =>
  interpolate(t, a, b, { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
export const pop = (t: number, at: number, damping = 8, stiffness = 220) => (t < at ? 0 : spring({ frame: t - at, fps: 30, config: { damping, stiffness } }));

/** Camera from a start state to an end state over the whole shot. */
export const pan = (c: Ctx, z0: number, z1: number, cx0: number, cy0: number, cx1 = cx0, cy1 = cy0): Cam => ({
  z: LE(c.t, [0, c.n], [z0, z1]),
  cx: LE(c.t, [0, c.n], [cx0, cx1]),
  cy: LE(c.t, [0, c.n], [cy0, cy1]),
});

/** Walk phase from the global frame, so the legs always match the sound of steps. */
export const wph = (f: number, rate = 0.36) => f * rate;

/** A big block of colour as a speech-bubble-less "vision frame": a thin warm border drawn in world space. */
export const VisionFrame: React.FC<{ color?: string }> = ({ color = "#ffcf6a" }) => (
  <g fill="none" stroke={color} strokeWidth={16} opacity={0.5}>
    <rect x={-40} y={20} width={2000} height={1040} />
  </g>
);

/** Arrows/dust/dots flying across: flat squares. */
export const Dust: React.FC<{ f: number; y?: number; speed?: number; count?: number; color?: string; seed?: number; h?: number }> = ({ f, y = FLOOR - 40, speed = 14, count = 18, color = "#5a4a52", seed = 1, h = 60 }) => (
  <g>
    {Array.from({ length: count }, (_, i) => {
      const x = (((rnd(seed + i * 3.1) * 2200 - f * speed * (0.6 + rnd(i))) % 2200) + 2200) % 2200 - 140;
      return <rect key={i} x={snap(x)} y={snap(y - rnd(seed + i * 5.3) * h)} width={i % 3 ? 8 : 16} height={i % 3 ? 8 : 16} fill={color} opacity={0.8} />;
    })}
  </g>
);

export const Zombie: React.FC<{ x: number; y?: number; f: number; flip?: boolean; k?: number }> = ({ x, y = FLOOR, f, flip = false, k = 1 }) => {
  const b = Math.sin(f * 0.5) * 8;
  return (
    <g transform={`translate(${x} ${y}) scale(${flip ? -k : k} ${k})`}>
      <rect x={-22} y={-70} width={16} height={70 + b / 2} fill="#2a3a5a" stroke="#000" strokeWidth={4} />
      <rect x={6} y={-70 + b / 2} width={16} height={70 - b / 2} fill="#2a3a5a" stroke="#000" strokeWidth={4} />
      <rect x={-30} y={-150} width={60} height={84} fill="#3a6a8a" stroke="#000" strokeWidth={5} />
      <rect x={30} y={-146} width={70} height={16} fill="#4a8a4a" stroke="#000" strokeWidth={4} />
      <rect x={30} y={-122} width={70} height={16} fill="#4a8a4a" stroke="#000" strokeWidth={4} />
      <rect x={-30} y={-210} width={60} height={60} fill="#4a8a4a" stroke="#000" strokeWidth={5} />
      <rect x={-18} y={-190} width={10} height={10} fill="#000" />
      <rect x={8} y={-190} width={10} height={10} fill="#000" />
      <rect x={-8} y={-168} width={20} height={6} fill="#1a3a1a" />
    </g>
  );
};

/** Dark corruption bubble around someone. r = radius. */
export const Bubble: React.FC<{ cx: number; cy: number; r: number; f: number; alpha?: number }> = ({ cx, cy, r, f, alpha = 1 }) => {
  if (r <= 4) return null;
  return (
    <g opacity={alpha}>
      <circle cx={cx} cy={cy} r={r * 1.18} fill={C.magenta} opacity={0.08} />
      <circle cx={cx} cy={cy} r={r} fill="#000" opacity={0.55} />
      <circle cx={cx} cy={cy} r={r} fill="none" stroke={C.cyan} strokeWidth={10} />
      <circle cx={cx} cy={cy} r={r * 0.82} fill="none" stroke={C.magenta} strokeWidth={6} strokeDasharray="30 30" strokeDashoffset={f * 3} />
      {Array.from({ length: 8 }, (_, i) => {
        const a = (i / 8) * Math.PI * 2 + f * 0.05;
        return <rect key={i} x={snap(cx + Math.cos(a) * r * 0.9) - 8} y={snap(cy + Math.sin(a) * r * 0.9) - 8} width={16} height={16} fill={i % 2 ? C.cyan : C.magenta} />;
      })}
    </g>
  );
};

/** Elytra wings, drawn behind a figure whose origin is its feet. */
export const Elytra: React.FC<{ f: number; open?: number }> = ({ f, open = 1 }) => {
  const flap = Math.sin(f * 0.35) * 0.12;
  const k = open * (1 + flap);
  return (
    <g transform={`translate(0 -190)`}>
      {[-1, 1].map((sd) => (
        <g key={sd} transform={`scale(${sd} 1)`}>
          <polygon points={`20,0 ${150 * k},${-90 * k} ${250 * k},${10 * k} ${180 * k},${150 * k} 30,90`} fill="#2a1460" stroke={C.gold} strokeWidth={8} />
          <polygon points={`40,10 ${140 * k},${-60 * k} ${200 * k},${10 * k} ${150 * k},${110 * k} 40,70`} fill="#4a2c8c" />
          <rect x={60 * k} y={-10 * k} width={90 * k} height={14} fill={C.gold} opacity={0.8} />
        </g>
      ))}
    </g>
  );
};

/** Bar line in screen space for speed (horizontal streaks), world space. */
export const Streaks: React.FC<{ f: number; color?: string; count?: number; y0?: number; y1?: number; speed?: number }> = ({ f, color = C.lav, count = 14, y0 = 200, y1 = 760, speed = 60 }) => (
  <g>
    {Array.from({ length: count }, (_, i) => {
      const x = (((rnd(i * 2.1) * 2400 - f * speed * (0.7 + rnd(i * 4.7))) % 2400) + 2400) % 2400 - 300;
      return <rect key={i} x={snap(x)} y={snap(y0 + rnd(i * 3.3) * (y1 - y0))} width={160 + Math.floor(rnd(i) * 6) * 40} height={i % 3 ? 8 : 12} fill={color} opacity={0.5} />;
    })}
  </g>
);

/** Big pixel "block" that pops into place (planks, bridge, regrown ground). */
export const PopBlock: React.FC<{ x: number; y: number; t: number; at: number; size?: number; fill?: string; edge?: string }> = ({ x, y, t, at, size = 80, fill = "#a8741a", edge = "#1a0f05" }) => {
  if (t < at) return null;
  const k = pop(t, at, 9, 260);
  return (
    <g transform={`translate(${x + size / 2} ${y + size / 2}) scale(${k}) translate(${-size / 2} ${-size / 2})`}>
      <rect width={size} height={size} fill={fill} stroke={edge} strokeWidth={6} />
      <rect x={8} y={8} width={size - 16} height={10} fill="#ffffff" opacity={0.18} />
      <rect x={0} y={size / 2 - 3} width={size} height={6} fill={edge} opacity={0.35} />
    </g>
  );
};

export const WorldWarm: React.FC<{ f: number }> = () => null;
