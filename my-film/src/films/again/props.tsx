import React from "react";
import { interpolate, spring } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { rnd } from "../far/art";
import { FloorPool, Glow, T } from "../far/toon";

export const { fontFamily } = loadFont();
export const YELLOW = "#ffe14a";
export const FLOOR = 800; // sidewalk
export const ROAD = 1000; // road lane (characters standing in the road)
export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

/** Big top caption with one yellow keyword. */
export const Caption: React.FC<{ frame: number; from: number; to: number; before: string; hl: string; after: string; size?: number }> = ({ frame, from, to, before, hl, after, size = 88 }) => {
  const o = interpolate(frame, [from, from + 5, to - 6, to], [0, 1, 1, 0], clamp);
  if (o <= 0) return null;
  const k = spring({ frame: frame - from, fps: 30, config: { damping: 9, stiffness: 220 } });
  const kk = spring({ frame: frame - from - 6, fps: 30, config: { damping: 7, stiffness: 260 } });
  return (
    <div style={{ position: "absolute", top: 92, left: 80, right: 80, textAlign: "center", fontFamily, fontSize: size, lineHeight: 1.05, color: "#fff", opacity: o, transform: `scale(${0.85 + 0.15 * k})`, WebkitTextStroke: "9px #0d0a16", paintOrder: "stroke fill", textShadow: "0 7px 0 #0d0a16" }}>
      {before}
      <span style={{ color: YELLOW, display: "inline-block", transform: `scale(${0.7 + 0.3 * kk}) rotate(${-3 * kk}deg)` }}>{hl}</span>
      {after}
    </div>
  );
};

/** Echo's own words: violet, beside him. */
export const EchoLine: React.FC<{ frame: number; from: number; to: number; text: string; x: number; y: number }> = ({ frame, from, to, text, x, y }) => {
  const o = interpolate(frame, [from, from + 6, to - 6, to], [0, 1, 1, 0], clamp);
  if (o <= 0) return null;
  return (
    <div style={{ position: "absolute", left: x - 400, width: 800, top: y, textAlign: "center", fontFamily, fontSize: 70, color: "#b896ff", opacity: o, WebkitTextStroke: "7px #0d0a16", paintOrder: "stroke fill", textShadow: "0 0 30px #8B5CFF" }}>
      {text}
    </div>
  );
};

export const Tag: React.FC<{ x: number; y: number; text: string; pulse: number; good?: boolean; s?: number }> = ({ x, y, text, pulse, good, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s * (1 + 0.15 * pulse)})`}>
    <Glow cx={0} cy={0} r={130} kind="warm" opacity={0.45} />
    <rect x={-74} y={-32} width={148} height={64} rx={12} fill={good ? "#0a2a14" : "#2a0a12"} stroke={good ? "#4aff7a" : "#ff4a5a"} strokeWidth={5} />
    <text x={0} y={17} textAnchor="middle" fontFamily={fontFamily} fontSize={48} fill={good ? "#7aff9a" : "#ff6a6a"} letterSpacing={2}>
      {text}
    </text>
  </g>
);

export const StoneBlock: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g transform={`translate(${x} ${y})`} stroke={T.ink} strokeWidth={7} strokeLinejoin="round">
    <rect x={-110} y={-220} width={220} height={220} rx={10} fill="#6e6a80" />
    <rect x={-96} y={-206} width={80} height={22} rx={6} fill="#9c98b0" stroke="none" />
    <path d="M -110 -120 L -40 -120 L -40 -60 L 40 -60 L 40 -150 L 110 -150" fill="none" strokeWidth={5} opacity={0.7} />
    <rect x={30} y={-40} width={40} height={24} rx={4} fill="#55516a" stroke="none" />
  </g>
);

/** Street lamp; `save` (0..1) tints it violet: the lamp is the save point. */
export const StreetLamp: React.FC<{ x: number; frame: number; light: number; save?: number; warm?: boolean }> = ({ x, frame, light, save = 0 }) => {
  const fl = (0.9 + 0.1 * Math.sin(frame * 0.5) * Math.sin(frame * 0.13)) * light;
  return (
    <g>
      <Glow cx={x + 70} cy={350} r={420} kind="warm" opacity={0.75 * fl * (1 - save)} />
      {save > 0 && <Glow cx={x + 70} cy={350} r={520} kind="violet" opacity={save} />}
      <FloorPool cx={x + 70} y={FLOOR + 3} w={300} amount={fl * (1 - save)} />
      <g stroke={T.ink} strokeWidth={6} strokeLinejoin="round">
        <rect x={x - 10} y={340} width={20} height={FLOOR - 340} fill="#2a2a3a" />
        <path d={`M ${x} 350 Q ${x} 320 ${x + 40} 320 L ${x + 90} 320`} fill="none" stroke="#2a2a3a" strokeWidth={14} />
        <path d={`M ${x + 50} 322 L ${x + 110} 322 L ${x + 100} 352 L ${x + 60} 352 Z`} fill="#3a3a4e" />
        <ellipse cx={x + 80} cy={356} rx={22} ry={8} fill={save > 0.3 ? "#d8c8ff" : light > 0.5 ? "#fff3c4" : "#5a5a6a"} />
      </g>
    </g>
  );
};

export const Manhole: React.FC<{ x: number; open: number }> = ({ x, open }) => (
  <g stroke={T.ink} strokeWidth={6}>
    <rect x={x - 70} y={FLOOR - 4} width={140} height={100} fill="#05040a" opacity={open} />
    <rect x={x - 70 + open * 150} y={FLOOR - 12} width={140} height={18} rx={8} fill="#55516a" />
    <rect x={x - 56 + open * 150} y={FLOOR - 9} width={60} height={5} rx={2} fill="#8a86a0" stroke="none" />
  </g>
);

export const Bolt: React.FC<{ frame: number; at: number; x: number; y: number }> = ({ frame, at, x, y }) => {
  const t = frame - at;
  if (t < 0 || t > 5) return null;
  const pts: string[] = [];
  const n = 9;
  for (let i = 0; i <= n; i++) {
    const py = -100 + ((y + 100) * i) / n;
    const px = x + (i === n ? 0 : (rnd(at + i * 3.1 + Math.floor(t / 2)) - 0.5) * 120);
    pts.push(`${px},${py}`);
  }
  const d = `M ${pts.join(" L ")}`;
  return (
    <g>
      <Glow cx={x} cy={y - 100} r={600} kind="moon" opacity={1 - t / 6} />
      <path d={d} fill="none" stroke="#9fb4ff" strokeWidth={26} strokeLinejoin="round" opacity={0.5} />
      <path d={d} fill="none" stroke="#ffffff" strokeWidth={10} strokeLinejoin="round" />
    </g>
  );
};

export const Shards: React.FC<{ frame: number; at: number; x: number; y: number; dark?: boolean }> = ({ frame, at, x, y, dark }) => {
  const t = frame - at;
  if (t < 0 || t > 22) return null;
  return (
    <g>
      {Array.from({ length: 30 }, (_, i) => {
        const a = -Math.PI * rnd(i * 1.3 + at);
        const v = 10 + rnd(i * 2.1) * 20;
        const px = x + Math.cos(a) * v * t;
        const py = y + Math.sin(a) * v * t + 1.2 * t * t;
        const sz = 10 + rnd(i * 3.7) * 20;
        return <polygon key={i} points={`0,${-sz} ${sz * 0.8},${sz * 0.6} ${-sz * 0.7},${sz * 0.5}`} transform={`translate(${px} ${py}) rotate(${t * 14 + i * 40})`} fill={dark ? "#3a3036" : i % 3 ? "#f2a93b" : "#ffd36a"} stroke={T.ink} strokeWidth={4} opacity={1 - t / 22} />;
      })}
    </g>
  );
};

export const Smoke: React.FC<{ frame: number; at: number; x: number; y: number }> = ({ frame, at, x, y }) => {
  const t = frame - at;
  if (t < 0 || t > 24) return null;
  return (
    <g opacity={0.8 - t / 30}>
      {[0, 1, 2].map((i) => (
        <circle key={i} cx={x + (i - 1) * 30 + Math.sin(t * 0.4 + i) * 8} cy={y - t * 5 - i * 22} r={18 + t * 1.5} fill="#5a5260" stroke={T.ink} strokeWidth={4} />
      ))}
    </g>
  );
};

export const Dust: React.FC<{ frame: number; at: number; x: number; y?: number }> = ({ frame, at, x, y = FLOOR }) => {
  const t = frame - at;
  if (t < 0 || t > 20) return null;
  return (
    <g opacity={1 - t / 20}>
      {[-1, 1].flatMap((d) => [0, 1, 2].map((i) => <circle key={`${d}${i}`} cx={x + d * (70 + t * (6 + i * 3))} cy={y - 10 - i * 14 - t} r={20 + t * 1.2 - i * 4} fill="#8a8498" stroke={T.ink} strokeWidth={4} />))}
    </g>
  );
};

/** Road in front of the sidewalk, with a dashed centre line. */
export const Road: React.FC = () => (
  <g>
    <rect x={-300} y={904} width={2600} height={300} fill="#1e1c28" />
    <rect x={-300} y={896} width={2600} height={16} fill="#5a566a" stroke={T.ink} strokeWidth={5} />
    {Array.from({ length: 16 }, (_, i) => (
      <rect key={i} x={-200 + i * 170} y={1040} width={90} height={10} rx={4} fill="#d8c060" opacity={0.6} />
    ))}
  </g>
);

/** Car seen from the side, driving left, headlights on. Bottom at ROAD + 10. */
export const Car: React.FC<{ x: number; frame: number }> = ({ x, frame }) => {
  const y = ROAD + 14;
  const wheel = (cx: number) => (
    <g transform={`rotate(${-frame * 30} ${cx} ${y - 30})`}>
      <circle cx={cx} cy={y - 30} r={34} fill="#14121a" stroke={T.ink} strokeWidth={6} />
      <rect x={cx - 4} y={y - 58} width={8} height={56} fill="#55516a" />
    </g>
  );
  return (
    <g>
      <Glow cx={x - 220} cy={y - 70} r={420} kind="warm" opacity={0.9} squash={0.35} />
      <path d={`M ${x - 40} ${y - 70} L ${x - 700} ${y - 10} L ${x - 700} ${y - 130} Z`} fill="#fff3c4" opacity={0.18} />
      <g stroke={T.ink} strokeWidth={7} strokeLinejoin="round">
        <rect x={x} y={y - 120} width={420} height={90} rx={30} fill="#c8384a" />
        <path d={`M ${x + 90} ${y - 118} L ${x + 140} ${y - 190} L ${x + 300} ${y - 190} L ${x + 350} ${y - 118} Z`} fill="#a82a3c" />
        <path d={`M ${x + 120} ${y - 122} L ${x + 155} ${y - 175} L ${x + 215} ${y - 175} L ${x + 215} ${y - 122} Z`} fill="#8ab4e8" />
        <path d={`M ${x + 230} ${y - 122} L ${x + 230} ${y - 175} L ${x + 290} ${y - 175} L ${x + 325} ${y - 122} Z`} fill="#8ab4e8" />
        <rect x={x - 6} y={y - 96} width={26} height={22} rx={6} fill="#fff3c4" />
        <rect x={x + 400} y={y - 98} width={22} height={20} rx={6} fill="#ff5a4a" />
      </g>
      <rect x={x + 30} y={y - 110} width={300} height={10} rx={5} fill="#ffffff" opacity={0.25} />
      {wheel(x + 90)}
      {wheel(x + 330)}
    </g>
  );
};

/** Park bench with a solid front panel (hides Pip's legs when she sits). */
export const Bench: React.FC<{ x: number }> = ({ x }) => (
  <g stroke={T.ink} strokeWidth={6} strokeLinejoin="round">
    <rect x={x - 120} y={FLOOR - 200} width={240} height={26} rx={8} fill="#6a4020" />
    <rect x={x - 120} y={FLOOR - 112} width={240} height={30} rx={8} fill="#8a5a30" />
    <rect x={x - 106} y={FLOOR - 84} width={24} height={84} fill="#3a2a20" />
    <rect x={x + 82} y={FLOOR - 84} width={24} height={84} fill="#3a2a20" />
    <rect x={x - 112} y={FLOOR - 100} width={10} height={84} fill="#3a2a20" />
  </g>
);

export const Ball: React.FC<{ x: number; y: number; flat?: boolean; rot?: number }> = ({ x, y, flat, rot = 0 }) =>
  flat ? (
    <ellipse cx={x} cy={y - 6} rx={46} ry={8} fill="#e8484a" stroke={T.ink} strokeWidth={5} />
  ) : (
    <g transform={`rotate(${rot} ${x} ${y - 26})`}>
      <circle cx={x} cy={y - 26} r={26} fill="#e8484a" stroke={T.ink} strokeWidth={5} />
      <path d={`M ${x - 26} ${y - 26} Q ${x} ${y - 10} ${x + 26} ${y - 26}`} fill="none" stroke="#fff" strokeWidth={6} />
    </g>
  );
