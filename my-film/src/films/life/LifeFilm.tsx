import React from "react";
import { AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, Easing } from "remotion";
import { Audio } from "@remotion/media";
import { staticFile } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { CHARS, CharId, INK, StickDefs } from "../wall/rig";
import { Folk, BabyFolk, ageK, headTop } from "./folk";
import { ToonDefs, Glow, Stars, Hills, Tree, Moon, Sun } from "../far/toon";
import { rnd } from "../far/art";
import { TitleCard, ThemeCtx, Theme } from "../../components/UI";
import scenesJson from "./scenes.json";
import timeline from "./timeline.json";

const { fontFamily } = loadFont();
const THEME: Theme = { font: fontFamily, text: "#fffaf0", accent: "#9b73ff", titleText: "#ffffff", titleBg: "#07060e", scale: 1.3 };

/**
 * "What If You Were Born With Infinite Discipline... But Your Twin Got All the Talent?"
 * Long-form life story, 1920x1080 @ 30 fps. Every scene is data (scenes.json); timing comes from the measured
 * voice files (timeline.json, built by scripts/life-timeline.mjs). Dark cartoon look, slow camera move per picture.
 */

export const LIFE_FRAMES: number = timeline.total;
const W = 1920;
const H = 1080;
const G = 880; // floor line
const CREAM = "#fffaf0";
const YEL = "#ffe14a";
const VIOLET = "#8B5CFF";

export type Act = [string, string, string, number, number, string];
export type Scene = {
  t: string;
  s: string;
  a?: Act[];
  l?: string;
  ch?: [string, string];
  b?: [string, string, number?];
  c?: [string, number, number];
  p?: (string | number)[][];
  cam?: string;
  fx?: string;
  tod?: string;
  board?: string;
  glow?: number;
  flash?: number;
  speed?: number;
  slow?: number;
  end?: number;
};
const SCENES = scenesJson as unknown as Scene[];

type Item =
  | { kind: "chapter"; from: number; dur: number; num: string; title: string }
  | { kind: "scene"; from: number; dur: number; i: number; caps: { from: number; to: number; text: string }[]; bubbleAt: number | null; talk?: { at: number; env: number[] } | null }
  | { kind: "title"; from: number; dur: number };
const ITEMS = timeline.items as Item[];

const WHO: Record<string, CharId> = {
  you: "dis", twin: "tal", mom: "mom", dad: "dad", doc: "doc", coach: "coach", scout: "scout",
  maya: "maya", teacher: "teacher", rival: "rival", kidA: "kidA", kidB: "kidB",
};

const clamp = (v: number, a: number, b: number) => Math.max(a, Math.min(b, v));
const ease = (t: number) => Easing.inOut(Easing.cubic)(clamp(t, 0, 1));

const FS = 1.35; // folk scale: the cast fills the picture
const ATHLETIC = new Set(["track", "stadium", "field"]);
const NUMBER: Record<string, string> = { you: "4", twin: "5", rival: "7" };

export const Person: React.FC<{ act: Act; t: number; idx: number; set: string; talk?: number }> = ({ act, t, idx, set, talk = 0 }) => {
  const [who, age, a, x, face, mood] = act;
  const f = face >= 0 ? 1 : -1;
  if (age === "baby") {
    if (set === "void") return <BabyFolk who={who} x={x} y={600} k={2.3} t={t} cry={a === "cry" || mood === "cry"} />;
    return <BabyFolk who={who} x={x} y={G - 330} k={1.45} t={t} cry={a === "cry" || mood === "cry"} />;
  }
  const lying = a === "lie" || a === "sleep";
  const hosp = set === "hospital";
  const athletic = ATHLETIC.has(set) && ["you", "twin", "rival"].includes(who);
  const k = ageK(age);
  return (
    <g transform={`translate(${x} ${G}) scale(${FS}) translate(${-x} ${-G})`}>
      {lying && <Bed x={x - f * 130} y={G} hospital={hosp} />}
      {a === "sit" && !["bench", "bus", "hospital", "kitchen", "classroom"].includes(set) && <Stool x={x} y={G} k={k} />}
      {a === "sit" && ["kitchen", "classroom", "hospital"].includes(set) && <Chair x={x} y={G} k={k} />}
      {a === "lift" && <Barbell x={x} y={G - 280 * k} />}
      <Folk who={who} age={age} act={a} x={x} y={lying ? G - (hosp ? 172 : 142) : G} f={f} mood={a === "sleep" ? "sleep" : mood} t={t} seed={idx * 1.7 + x * 0.01} athletic={athletic} number={NUMBER[who]} talk={talk} />
    </g>
  );
};

// ---------------------------------------------------------------- furniture + props
const Bed: React.FC<{ x: number; y: number; hospital?: boolean }> = ({ x, y, hospital }) => {
  const top = hospital ? -150 : -120;
  return (
    <g stroke={INK} strokeWidth={6} strokeLinejoin="round">
      <rect x={x - 170} y={y + top + 22} width={340} height={-top - 22} rx={10} fill={hospital ? "#5e7ea0" : "#6a4a8a"} />
      <rect x={x - 180} y={y + top + 4} width={360} height={36} rx={14} fill={hospital ? "#dfe8f2" : "#e8dcf6"} />
      <rect x={x - 170} y={y + top - 40} width={24} height={80} rx={6} fill={hospital ? "#9ab" : "#4a3060"} />
      <rect x={x + 146} y={y + top - 40} width={24} height={80} rx={6} fill={hospital ? "#9ab" : "#4a3060"} />
    </g>
  );
};
const Stool: React.FC<{ x: number; y: number; k: number }> = ({ x, y, k }) => (
  <g stroke={INK} strokeWidth={6} transform={`translate(${x} ${y}) scale(${k})`}>
    <rect x={-40} y={-66} width={80} height={16} rx={6} fill="#7a4b22" />
    <path d="M -30 -50 L -36 0 M 30 -50 L 36 0" strokeWidth={8} />
  </g>
);
const Chair: React.FC<{ x: number; y: number; k: number }> = ({ x, y, k }) => (
  <g stroke={INK} strokeWidth={6} transform={`translate(${x} ${y}) scale(${k})`}>
    <rect x={-42} y={-66} width={84} height={16} rx={6} fill="#5a3a1c" />
    <rect x={-50} y={-150} width={16} height={100} rx={5} fill="#5a3a1c" />
    <path d="M -34 -50 L -36 0 M 34 -50 L 36 0" strokeWidth={8} />
  </g>
);
const Barbell: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g stroke={INK} strokeWidth={6}>
    <path d={`M ${x - 110} ${y} L ${x + 110} ${y}`} stroke="#9aa" strokeWidth={8} />
    <rect x={x - 130} y={y - 34} width={22} height={68} rx={4} fill="#333" />
    <rect x={x + 108} y={y - 34} width={22} height={68} rx={4} fill="#333" />
  </g>
);

const Prop: React.FC<{ p: (string | number)[]; t: number }> = ({ p, t }) => {
  const kind = p[0] as string;
  const num = (i: number) => p[i] as number;
  switch (kind) {
    case "phone": {
      const x = num(1), y = num(2);
      return (
        <g transform={`translate(${x} ${y + Math.sin(t * 0.2) * 3})`}>
          <Glow cx={0} cy={0} r={90} kind="moon" opacity={0.7} />
          <rect x={-22} y={-40} width={44} height={80} rx={8} fill="#1b1830" stroke={INK} strokeWidth={5} />
          <rect x={-16} y={-32} width={32} height={60} rx={3} fill="#a8d8ff" />
        </g>
      );
    }
    case "bike": {
      const x = num(1), y = num(2);
      return (
        <g stroke={INK} strokeWidth={6} fill="none" transform={`translate(${x} ${y})`}>
          <circle cx={-60} cy={-40} r={38} strokeWidth={7} />
          <circle cx={60} cy={-40} r={38} strokeWidth={7} />
          <path d="M -60 -40 L -10 -40 L 30 -100 L 60 -40 M -10 -40 L -30 -100 L 30 -100 M -40 -104 L -18 -104" stroke="#ff5a5a" strokeWidth={8} />
        </g>
      );
    }
    case "alarm": {
      const x = num(2), y = num(3);
      if (!x) return <Hud kind="alarm" text={p[1] as string} t={t} />;
      const ring = Math.sin(t * 2) * (t % 60 < 20 ? 6 : 0);
      return (
        <g transform={`translate(${x} ${y}) rotate(${ring})`}>
          <Glow cx={0} cy={0} r={130} kind="warm" opacity={0.6} />
          <rect x={-80} y={-46} width={160} height={92} rx={18} fill="#2a2440" stroke={INK} strokeWidth={6} />
          <text x={0} y={22} textAnchor="middle" fontFamily="Bangers" fontSize={62} fill="#ff5a4a">{p[1]}</text>
        </g>
      );
    }
    case "book": {
      const x = num(1), y = num(2);
      return (
        <g stroke={INK} strokeWidth={5} transform={`translate(${x} ${y})`}>
          <path d="M -60 0 L 0 10 L 60 0 L 60 -40 L 0 -30 L -60 -40 Z" fill="#fff6e0" />
          <path d="M 0 10 L 0 -30" />
        </g>
      );
    }
    case "books": {
      const x = num(1), y = num(2);
      const cols = ["#ff7a5a", "#5ab0ff", "#ffd34a", "#7ae08a", "#c07aff", "#ff9ad0"];
      return (
        <g stroke={INK} strokeWidth={4}>
          {Array.from({ length: 9 }, (_, i) => (
            <rect key={i} x={x - 70 + (i % 3) * 4} y={y - (i + 1) * 22} width={150 - (i % 2) * 14} height={20} rx={3} fill={cols[i % cols.length]} />
          ))}
        </g>
      );
    }
    case "lamp": {
      const x = num(1), y = num(2);
      const fl = 0.9 + Math.sin(t * 0.3) * 0.05;
      return (
        <g>
          <Glow cx={x} cy={y + 60} r={320} kind="warm" opacity={fl} />
          <path d={`M ${x} ${y - 300} L ${x} ${y}`} stroke={INK} strokeWidth={5} />
          <path d={`M ${x - 50} ${y + 40} L ${x - 30} ${y} L ${x + 30} ${y} L ${x + 50} ${y + 40} Z`} fill="#ffcf6a" stroke={INK} strokeWidth={5} />
        </g>
      );
    }
    case "logbook": {
      const x = num(2), y = num(3);
      return (
        <g transform={`translate(${x} ${y}) rotate(-6)`}>
          <Glow cx={0} cy={0} r={170} kind="warm" opacity={0.45} />
          <rect x={-110} y={-80} width={220} height={160} rx={10} fill="#f6ecd2" stroke={INK} strokeWidth={6} />
          <path d="M -90 -40 L 90 -40 M -90 -10 L 90 -10 M -90 20 L 90 20 M -90 50 L 40 50" stroke="#c9b48a" strokeWidth={3} />
          <rect x={-110} y={-80} width={18} height={160} fill="#b04a3a" stroke={INK} strokeWidth={4} />
          <text x={8} y={14} textAnchor="middle" fontFamily="Bangers" fontSize={46} fill="#2a3a8a">{p[1]}</text>
        </g>
      );
    }
    case "finish": {
      const x = num(1);
      return (
        <g>
          {Array.from({ length: 16 }, (_, i) => (
            <rect key={i} x={x + (i % 2) * 14} y={G - 160 + i * 10} width={14} height={10} fill={i % 2 ? CREAM : INK} opacity={0.9} />
          ))}
          <path d={`M ${x - 40} ${G - 150} L ${x + 70} ${G - 150}`} stroke={CREAM} strokeWidth={3} opacity={0.8} />
        </g>
      );
    }
    case "clipboard": {
      const x = num(1), y = num(2);
      return (
        <g transform={`translate(${x} ${y}) rotate(25)`} stroke={INK} strokeWidth={5}>
          <rect x={-34} y={-46} width={68} height={92} rx={6} fill="#b07a3a" />
          <rect x={-26} y={-34} width={52} height={70} fill="#fff" />
        </g>
      );
    }
    case "fridge": {
      const x = num(1), y = num(2);
      return (
        <g stroke={INK} strokeWidth={6}>
          <rect x={x - 110} y={y - 420} width={220} height={420} rx={18} fill="#cfd8e8" />
          <path d={`M ${x - 110} ${y - 280} L ${x + 110} ${y - 280}`} />
          {Array.from({ length: 14 }, (_, i) => (
            <rect key={i} x={x - 96 + (i % 5) * 38} y={y - 400 + Math.floor(i / 5) * 46 + (i % 2) * 6} width={30} height={36} fill={i % 3 ? "#ffd34a" : "#b07cff"} strokeWidth={3} />
          ))}
        </g>
      );
    }
    case "paper": {
      const x = num(1), y = num(2);
      return (
        <g transform={`translate(${x} ${y}) rotate(4)`} stroke={INK} strokeWidth={4}>
          <rect x={-70} y={-90} width={140} height={120} fill="#efe8d8" />
          <circle cx={0} cy={-36} r={26} fill={CHARS.tal.main} />
          <text x={0} y={18} textAnchor="middle" fontFamily="Bangers" fontSize={24} fill={INK} stroke="none">CHAMPION!</text>
        </g>
      );
    }
    case "contract": {
      const x = num(1), y = num(2);
      return (
        <g transform={`translate(${x} ${y}) rotate(-8)`}>
          <Glow cx={0} cy={0} r={160} kind="sun" opacity={0.5} />
          <rect x={-80} y={-100} width={160} height={200} fill="#fffaf0" stroke={INK} strokeWidth={5} />
          <text x={0} y={-50} textAnchor="middle" fontFamily="Bangers" fontSize={30} fill={INK}>$$$</text>
          <path d="M -50 40 q 20 -20 40 0 t 40 0" stroke="#2a3a8a" strokeWidth={4} fill="none" />
        </g>
      );
    }
    case "clock": {
      const x = num(2), y = num(3);
      return (
        <g transform={`translate(${x} ${y})`}>
          <rect x={-90} y={-44} width={180} height={88} rx={14} fill="#16121f" stroke={INK} strokeWidth={6} />
          <text x={0} y={22} textAnchor="middle" fontFamily="Bangers" fontSize={58} fill="#ff5a4a">{p[1]}</text>
        </g>
      );
    }
    case "cake": {
      const x = num(1), y = num(2);
      return (
        <g stroke={INK} strokeWidth={5}>
          <Glow cx={x} cy={y - 80} r={140} kind="warm" opacity={0.7} />
          <rect x={x - 70} y={y - 60} width={140} height={60} rx={8} fill="#ffb0c8" />
          <rect x={x - 70} y={y - 60} width={140} height={18} fill="#fff" />
          <rect x={x - 4} y={y - 100} width={8} height={40} fill="#8fd3ff" />
          <ellipse cx={x} cy={y - 108} rx={6} ry={10 + Math.sin(t * 0.5) * 2} fill="#ffd36a" stroke="none" />
        </g>
      );
    }
    case "xray": {
      const x = num(1), y = num(2);
      return (
        <g>
          <Glow cx={x} cy={y} r={260} kind="moon" opacity={0.6} />
          <rect x={x - 130} y={y - 170} width={260} height={340} rx={10} fill="#0e2030" stroke={INK} strokeWidth={6} />
          <path d={`M ${x - 20} ${y - 150} L ${x - 10} ${y + 150} M ${x + 26} ${y - 150} L ${x + 20} ${y + 150}`} stroke="#cfe8ff" strokeWidth={18} strokeLinecap="round" opacity={0.85} />
          <path d={`M ${x - 40} ${y - 10} l 30 -10 l -10 20 l 34 -6`} stroke="#ff4a4a" strokeWidth={6} fill="none" />
        </g>
      );
    }
    case "crutches": {
      const x = num(1), y = num(2);
      return <path d={`M ${x} ${y} L ${x + 40} ${y - 280} M ${x + 30} ${y} L ${x + 70} ${y - 280} M ${x + 22} ${y - 280} L ${x + 88} ${y - 280}`} stroke="#b0b8c8" strokeWidth={9} strokeLinecap="round" />;
    }
    case "door": {
      const x = num(1), y = num(2);
      return (
        <g stroke={INK} strokeWidth={6}>
          <rect x={x - 90} y={y - 330} width={180} height={330} fill="#5a3a24" />
          <rect x={x - 70} y={y - 300} width={140} height={120} fill="#6a4a30" strokeWidth={4} />
          <circle cx={x + 60} cy={y - 160} r={8} fill="#ffd36a" />
        </g>
      );
    }
    case "tv": {
      const x = num(1), y = num(2);
      return (
        <g>
          <Glow cx={x} cy={y} r={360} kind="moon" opacity={0.75} />
          <rect x={x - 170} y={y - 110} width={340} height={220} rx={12} fill="#1a1a2a" stroke={INK} strokeWidth={8} />
          <rect x={x - 150} y={y - 92} width={300} height={184} fill="#3a7ad8" />
          <path d={`M ${x - 150} ${y + 50} L ${x + 150} ${y + 50}`} stroke="#c0392b" strokeWidth={12} />
          {[0, 1].map((i) => <circle key={i} cx={x - 30 + i * 60} cy={y + 10} r={18} fill={i ? CHARS.tal.main : CHARS.dis.main} stroke={INK} strokeWidth={4} />)}
        </g>
      );
    }
    case "sign": {
      const x = num(2), y = num(3);
      return (
        <g transform={`translate(${x} ${y})`}>
          <path d="M -200 70 L -200 320 M 200 70 L 200 320" stroke="#5a5f6a" strokeWidth={10} />
          <rect x={-250} y={-70} width={500} height={140} rx={10} fill="#1d3a6a" stroke={INK} strokeWidth={7} />
          <text x={0} y={22} textAnchor="middle" fontFamily="Bangers" fontSize={58} fill={CREAM}>{p[1]}</text>
        </g>
      );
    }
    default:
      return null;
  }
};

// ---------------------------------------------------------------- sets
const SKY: Record<string, [string, string]> = {
  night: ["#0b1030", "#2a1d52"],
  dusk: ["#24164a", "#a0486a"],
  dawn: ["#1a2250", "#c07a6a"],
  rain: ["#0a0f1e", "#1f2a40"],
  sunrise: ["#2a2a6a", "#ff9a5a"],
  day: ["#2a3a7a", "#6a7ac0"],
};

const Room: React.FC<{ wall: [string, string]; floor: string; t: number; win?: number; tod?: string; children?: React.ReactNode }> = ({ wall, floor, t, win, tod = "night", children }) => {
  const sky = SKY[tod] ?? SKY.night;
  return (
    <g>
      <defs>
        <linearGradient id={`wall-${wall[0]}`} x1="0" y1="0" x2="0.3" y2="1">
          <stop offset="0%" stopColor={wall[0]} />
          <stop offset="100%" stopColor={wall[1]} />
        </linearGradient>
      </defs>
      <rect x={0} y={0} width={W} height={G} fill={`url(#wall-${wall[0]})`} />
      {win !== undefined && (
        <g>
          <rect x={win - 150} y={200} width={300} height={320} fill={sky[1]} />
          <rect x={win - 150} y={200} width={300} height={160} fill={sky[0]} opacity={0.8} />
          {(tod === "night" || tod === "rain") && <Moon x={win + 60} y={280} k={0.5} />}
          {(tod === "dawn" || tod === "sunrise" || tod === "dusk") && <Glow cx={win} cy={520} r={260} kind="sun" opacity={0.6} />}
          {tod === "rain" && <Rain t={t} x0={win - 150} x1={win + 150} y0={200} y1={520} n={30} />}
          <rect x={win - 150} y={200} width={300} height={320} fill="none" stroke={INK} strokeWidth={10} />
          <path d={`M ${win} 200 L ${win} 520 M ${win - 150} 360 L ${win + 150} 360`} stroke={INK} strokeWidth={8} />
          <Glow cx={win} cy={360} r={330} kind={tod === "night" || tod === "rain" ? "moon" : "sun"} opacity={0.35} />
        </g>
      )}
      <rect x={0} y={G} width={W} height={H - G} fill={floor} />
      {Array.from({ length: 9 }, (_, i) => (
        <path key={i} d={`M ${i * 240 + 40} ${G} L ${i * 240 - 120} ${H}`} stroke={INK} strokeOpacity={0.25} strokeWidth={3} />
      ))}
      <path d={`M 0 ${G} L ${W} ${G}`} stroke={INK} strokeWidth={8} />
      <rect x={0} y={G - 26} width={W} height={26} fill="#000" opacity={0.18} />
      {children}
    </g>
  );
};

const Rain: React.FC<{ t: number; x0?: number; x1?: number; y0?: number; y1?: number; n?: number }> = ({ t, x0 = 0, x1 = W, y0 = 0, y1 = H, n = 120 }) => (
  <g stroke="#9fb8ff" strokeWidth={3} opacity={0.5}>
    {Array.from({ length: n }, (_, i) => {
      const x = x0 + rnd(i * 3.3) * (x1 - x0);
      const y = y0 + ((rnd(i * 7.1) * (y1 - y0) + t * 34) % (y1 - y0));
      return <path key={i} d={`M ${x} ${y} l -6 26`} />;
    })}
  </g>
);

const Crowd: React.FC<{ y0: number; y1: number; t: number; seed?: number; flash?: boolean }> = ({ y0, y1, t, seed = 1, flash = true }) => (
  <g>
    {Array.from({ length: 220 }, (_, i) => {
      const x = rnd(seed + i * 1.37) * W;
      const y = y0 + rnd(seed + i * 2.71) * (y1 - y0);
      const bob = Math.sin(t * 0.25 + i) * 3;
      const lit = flash && rnd(i + Math.floor(t / 6) * 13.7) > 0.985;
      return (
        <g key={i}>
          <circle cx={x} cy={y + bob} r={9} fill={["#3a2a6a", "#2a3a6a", "#4a2a5a"][i % 3]} />
          {lit && <circle cx={x} cy={y + bob} r={16} fill="#fff" opacity={0.9} />}
        </g>
      );
    })}
  </g>
);

const Track: React.FC<{ scroll: number; y?: number }> = ({ scroll, y = G }) => (
  <g>
    <rect x={0} y={y} width={W} height={H - y} fill="#a8442e" />
    {[0, 1, 2, 3].map((i) => (
      <path key={i} d={`M 0 ${y + 30 + i * 46} L ${W} ${y + 30 + i * 46}`} stroke="#f0e6dc" strokeWidth={4} opacity={0.7} />
    ))}
    {Array.from({ length: 12 }, (_, i) => {
      const x = (((i * 220 - scroll) % 2640) + 2640) % 2640 - 360;
      return <rect key={i} x={x} y={y + 6} width={40} height={10} fill="#f0e6dc" opacity={0.5} />;
    })}
    <path d={`M 0 ${y} L ${W} ${y}`} stroke={INK} strokeWidth={8} />
  </g>
);

const City: React.FC<{ scroll: number; tod: string; t: number }> = ({ scroll, tod, t }) => {
  const sky = SKY[tod] ?? SKY.night;
  return (
    <g>
      <defs>
        <linearGradient id={`sky-${tod}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={sky[0]} />
          <stop offset="100%" stopColor={sky[1]} />
        </linearGradient>
      </defs>
      <rect x={0} y={0} width={W} height={G} fill={`url(#sky-${tod})`} />
      {(tod === "night" || tod === "rain") && <Stars frame={t} seed={7} count={30} h={420} />}
      {(tod === "dawn" || tod === "dusk") && <Glow cx={1500} cy={720} r={500} kind="sun" opacity={0.7} />}
      {[0.25, 0.5].map((par, L) => (
        <g key={L}>
          {Array.from({ length: 16 }, (_, i) => {
            const bw = 160 + rnd(i + L * 50) * 120;
            const bh = 220 + rnd(i * 3 + L * 9) * (L ? 300 : 380);
            const x = ((((i * 190 - scroll * par) % 3040) + 3040) % 3040) - 400;
            return (
              <g key={i}>
                <rect x={x} y={G - 40 - bh} width={bw} height={bh} fill={L ? "#1c1838" : "#2a2450"} stroke={INK} strokeWidth={L ? 6 : 0} />
                {L === 1 &&
                  Array.from({ length: 6 }, (_, j) => (
                    <rect key={j} x={x + 20 + (j % 3) * (bw / 3.4)} y={G - bh + 10 + Math.floor(j / 3) * 70} width={22} height={30} fill={rnd(i * 11 + j) > 0.5 ? "#ffc36a" : "#3a3460"} opacity={0.9} />
                  ))}
              </g>
            );
          })}
        </g>
      ))}
      {Array.from({ length: 4 }, (_, i) => {
        const x = ((((i * 560 - scroll) % 2240) + 2240) % 2240) - 160;
        return (
          <g key={i}>
            <Glow cx={x + 40} cy={G - 260} r={240} kind="warm" opacity={0.75} />
            <path d={`M ${x} ${G} L ${x} ${G - 300} L ${x + 50} ${G - 300}`} stroke={INK} strokeWidth={10} fill="none" />
            <rect x={x + 30} y={G - 306} width={30} height={14} rx={4} fill="#ffe0a0" stroke={INK} strokeWidth={4} />
          </g>
        );
      })}
      <rect x={0} y={G} width={W} height={H - G} fill="#2a2838" />
      {Array.from({ length: 10 }, (_, i) => {
        const x = ((((i * 240 - scroll) % 2400) + 2400) % 2400) - 240;
        return <path key={i} d={`M ${x} ${G} L ${x - 60} ${H}`} stroke={INK} strokeOpacity={0.4} strokeWidth={4} />;
      })}
      <path d={`M 0 ${G} L ${W} ${G}`} stroke={INK} strokeWidth={8} />
      {tod === "rain" && <Rain t={t} />}
    </g>
  );
};

const Stadium: React.FC<{ t: number; board?: string; scroll: number; big?: boolean }> = ({ t, board, scroll, big = true }) => (
  <g>
    <rect x={0} y={0} width={W} height={G} fill="#0a0a1e" />
    <Stars frame={t} seed={3} count={18} h={200} />
    <rect x={0} y={big ? 300 : 420} width={W} height={G} fill="#16122e" />
    <Crowd y0={big ? 320 : 440} y1={G - 120} t={t} />
    <rect x={0} y={G - 120} width={W} height={120} fill="#22305a" stroke={INK} strokeWidth={6} />
    {Array.from({ length: 10 }, (_, i) => (
      <text key={i} x={((i * 400 - scroll * 0.6) % 4000 + 4000) % 4000 - 200} y={G - 45} fontFamily="Bangers" fontSize={48} fill="#3f5a9a">GO FASTER</text>
    ))}
    {big && [200, 1720].map((x, i) => (
      <g key={i}>
        <path d={`M ${x} 300 L ${x} 80`} stroke={INK} strokeWidth={14} />
        <rect x={x - 70} y={40} width={140} height={60} rx={8} fill="#fff8e0" stroke={INK} strokeWidth={6} />
        <Glow cx={x} cy={70} r={420} kind="moon" opacity={0.85} />
      </g>
    ))}
    {board && (
      <g>
        <rect x={560} y={70} width={800} height={190} rx={12} fill="#0c0c18" stroke={INK} strokeWidth={10} />
        <rect x={576} y={86} width={768} height={158} rx={6} fill="#13183a" />
        <Glow cx={960} cy={165} r={420} kind="moon" opacity={0.45} />
        <text x={960} y={188} textAnchor="middle" fontFamily="Bangers" fontSize={board.length > 18 ? 62 : 88} fill={YEL} letterSpacing={2}>{board}</text>
      </g>
    )}
    <Track scroll={scroll} />
  </g>
);

export const SetView: React.FC<{ sc: Scene; t: number; scroll: number }> = ({ sc, t, scroll }) => {
  const tod = sc.tod ?? (sc.s === "street" ? "night" : "night");
  switch (sc.s) {
    case "hospital":
      return (
        <Room wall={["#21384a", "#142430"]} floor="#2a3a44" t={t} win={1500} tod={tod}>
          <g>
            <rect x={240} y={420} width={150} height={110} rx={10} fill="#0c1820" stroke={INK} strokeWidth={6} />
            <path d={`M 252 480 ${Array.from({ length: 12 }, (_, i) => `L ${258 + i * 11} ${480 + ((i + Math.floor(t / 3)) % 6 === 0 ? -34 : 0)}`).join(" ")}`} stroke="#4aff9a" strokeWidth={4} fill="none" />
            <Glow cx={315} cy={475} r={160} kind="moon" opacity={0.5} />
            <path d="M 315 530 L 315 880" stroke={INK} strokeWidth={8} />
            <rect x={1640} y={120} width={40} height={700} fill="#5a7a8a" opacity={0.6} />
          </g>
        </Room>
      );
    case "home":
      return (
        <Room wall={["#3a2448", "#24162e"]} floor="#4a3020" t={t} win={420} tod={tod === "night" ? "dusk" : tod}>
          <g stroke={INK} strokeWidth={7} strokeLinejoin="round">
            <rect x={1320} y={700} width={420} height={110} rx={30} fill="#7a3a4a" />
            <rect x={1300} y={640} width={460} height={90} rx={30} fill="#8a4a5a" />
            <rect x={1300} y={760} width={50} height={120} rx={16} fill="#6a2a3a" />
            <rect x={1710} y={760} width={50} height={120} rx={16} fill="#6a2a3a" />
            <rect x={760} y={250} width={260} height={400} fill="#5a3a20" />
            {[0, 1, 2].map((i) => <path key={i} d={`M 760 ${370 + i * 110} L 1020 ${370 + i * 110}`} />)}
            {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={780 + i * 38} y={300 + (i % 3) * 110} width={26} height={66} fill={["#ff7a5a", "#5ab0ff", "#ffd34a"][i % 3]} strokeWidth={4} />)}
          </g>
          <ellipse cx={900} cy={940} rx={500} ry={60} fill="#7a4a6a" stroke={INK} strokeWidth={6} />
          <Glow cx={1240} cy={520} r={380} kind="warm" opacity={0.7} />
          <path d="M 1240 880 L 1240 520" stroke={INK} strokeWidth={6} />
          <path d="M 1190 540 L 1210 470 L 1270 470 L 1290 540 Z" fill="#ffcf6a" stroke={INK} strokeWidth={6} />
        </Room>
      );
    case "bedroom":
      return (
        <Room wall={["#1e2a5a", "#121838"]} floor="#3a2a40" t={t} win={1500} tod={tod}>
          <g stroke={INK} strokeWidth={6}>
            <rect x={300} y={260} width={170} height={230} fill="#2a3a8a" />
            <circle cx={385} cy={350} r={50} fill={CHARS.dis.main} />
            <text x={385} y={460} textAnchor="middle" fontFamily="Bangers" fontSize={34} fill={CREAM} stroke="none">RUN</text>
          </g>
        </Room>
      );
    case "classroom":
      return (
        <Room wall={["#24443a", "#16302a"]} floor="#5a3a24" t={t} win={1650} tod="day">
          <rect x={360} y={170} width={1100} height={420} rx={10} fill="#1e3a2a" stroke="#6a4a2a" strokeWidth={22} />
          {sc.board && <text x={910} y={420} textAnchor="middle" fontFamily="Bangers" fontSize={140} fill="#f4f4e8" opacity={0.92}>{sc.board}</text>}
          <circle cx={1660} cy={130} r={0} />
          {[0, 1, 2].map((i) => (
            <g key={i} stroke={INK} strokeWidth={6}>
              <rect x={560 + i * 380} y={760} width={240} height={30} rx={6} fill="#a8783a" />
              <path d={`M ${580 + i * 380} 790 L ${580 + i * 380} ${G} M ${780 + i * 380} 790 L ${780 + i * 380} ${G}`} strokeWidth={8} />
            </g>
          ))}
        </Room>
      );
    case "kitchen":
      return (
        <Room wall={["#2e2a44", "#1c182c"]} floor="#3a2c22" t={t} win={420} tod={tod}>
          <g stroke={INK} strokeWidth={6}>
            {Array.from({ length: 30 }, (_, i) => (
              <rect key={i} x={700 + (i % 10) * 60} y={300 + Math.floor(i / 10) * 60} width={60} height={60} fill={i % 2 ? "#3a3654" : "#34304c"} strokeWidth={2} />
            ))}
            <rect x={680} y={110} width={640} height={170} rx={8} fill="#5a3a2a" />
            <rect x={680} y={490} width={640} height={60} fill="#7a5a3a" />
            <rect x={700} y={550} width={600} height={330} fill="#4a2e1e" />
            <rect x={760} y={680} width={440} height={30} rx={8} fill="#8a5a30" />
          </g>
          <Glow cx={980} cy={360} r={360} kind="warm" opacity={0.6} />
          <path d="M 980 0 L 980 300" stroke={INK} strokeWidth={5} />
          <path d="M 930 330 L 950 290 L 1010 290 L 1030 330 Z" fill="#ffcf6a" stroke={INK} strokeWidth={5} />
        </Room>
      );
    case "gym":
      return (
        <Room wall={["#1c1c2a", "#0e0e18"]} floor="#26242e" t={t} tod={tod}>
          <Glow cx={960} cy={300} r={520} kind="warm" opacity={0.75} />
          <path d="M 960 0 L 960 240" stroke={INK} strokeWidth={5} />
          <path d="M 900 270 L 925 230 L 995 230 L 1020 270 Z" fill="#ffcf6a" stroke={INK} strokeWidth={5} />
          <g stroke={INK} strokeWidth={6}>
            <rect x={240} y={480} width={30} height={400} fill="#4a4a5a" />
            <rect x={460} y={480} width={30} height={400} fill="#4a4a5a" />
            {[0, 1, 2].map((i) => <rect key={i} x={260} y={560 + i * 100} width={210} height={20} fill="#5a5a6a" />)}
            {[0, 1, 2, 3].map((i) => <circle key={i} cx={1500 + (i % 2) * 120} cy={620 + Math.floor(i / 2) * 140} r={50} fill="#2a2a34" />)}
          </g>
          <text x={1380} y={320} fontFamily="Bangers" fontSize={64} fill="#3a3a50">NO DAYS OFF</text>
        </Room>
      );
    case "party":
      return (
        <g>
          <rect x={0} y={0} width={W} height={H} fill="#120a24" />
          {[0, 1, 2, 3].map((i) => {
            const a = Math.sin(t * 0.05 + i * 1.7) * 30;
            return <path key={i} d={`M ${300 + i * 440} 0 L ${300 + i * 440 + 260} ${G} L ${300 + i * 440 - 260} ${G} Z`} fill={["#ff2fa0", "#4a8aff", "#b07cff", "#2fffc0"][i]} opacity={0.14} transform={`rotate(${a} ${300 + i * 440} 0)`} />;
          })}
          {Array.from({ length: 24 }, (_, i) => (
            <circle key={i} cx={rnd(i * 4.1) * W} cy={G - 120 - rnd(i * 2.3) * 60 + Math.sin(t * 0.3 + i) * 10} r={34} fill="#1e1236" stroke={INK} strokeWidth={5} />
          ))}
          <rect x={0} y={G} width={W} height={H - G} fill="#1c1030" />
          <path d={`M 0 ${G} L ${W} ${G}`} stroke={INK} strokeWidth={8} />
          <Glow cx={960} cy={140} r={240} kind="violet" opacity={0.9} />
          <circle cx={960} cy={140} r={60} fill="#c8c8ff" stroke={INK} strokeWidth={6} />
        </g>
      );
    case "studio":
      return (
        <Room wall={["#141030", "#0a0818"]} floor="#1a1428" t={t} tod={tod}>
          <rect x={560} y={150} width={800} height={380} rx={14} fill="#1a2a6a" stroke={INK} strokeWidth={10} />
          <text x={960} y={380} textAnchor="middle" fontFamily="Bangers" fontSize={160} fill="#ffcf3a" opacity={0.9}>LIVE</text>
          <circle cx={640} cy={210} r={18} fill="#ff3a3a" opacity={0.5 + 0.5 * Math.sin(t * 0.2)} />
          {[260, 1660].map((x, i) => (
            <g key={i}>
              <path d={`M ${x} ${G} L ${x} 300`} stroke={INK} strokeWidth={10} />
              <rect x={x - 50} y={260} width={100} height={70} rx={8} fill="#2a2a3a" stroke={INK} strokeWidth={6} />
              <Glow cx={x} cy={300} r={420} kind="warm" opacity={0.6} />
            </g>
          ))}
        </Room>
      );
    case "apartment":
      return (
        <Room wall={["#1a1a30", "#0e0e1c"]} floor="#22202e" t={t} win={1480} tod={tod}>
          <g stroke={INK} strokeWidth={7}>
            <rect x={240} y={700} width={420} height={100} rx={26} fill="#3a3456" />
            <rect x={220} y={640} width={460} height={80} rx={26} fill="#46406a" />
          </g>
          <Glow cx={760} cy={520} r={280} kind="warm" opacity={0.55} />
          <path d="M 760 880 L 760 540" stroke={INK} strokeWidth={6} />
          <path d="M 720 560 L 735 500 L 785 500 L 800 560 Z" fill="#ffcf6a" stroke={INK} strokeWidth={6} />
        </Room>
      );
    case "clinic":
      return <Room wall={["#3a5068", "#24344a"]} floor="#3a4654" t={t} tod="day" />;
    case "hall":
      return (
        <Room wall={["#3a2e26", "#221a14"]} floor="#3a3028" t={t} tod={tod}>
          <Glow cx={960} cy={200} r={380} kind="warm" opacity={0.7} />
          <circle cx={960} cy={170} r={26} fill="#ffe0a0" stroke={INK} strokeWidth={5} />
          {[300, 1620].map((x, i) => <rect key={i} x={x - 70} y={600} width={140} height={280} fill="#2a201a" stroke={INK} strokeWidth={6} />)}
        </Room>
      );
    case "bus":
      return (
        <g>
          <rect x={0} y={0} width={W} height={H} fill="#1a1a2a" />
          {[0, 1, 2, 3].map((i) => {
            const x = 140 + i * 440;
            return (
              <g key={i}>
                <rect x={x} y={220} width={360} height={260} rx={20} fill="#0a0c20" stroke={INK} strokeWidth={10} />
                {Array.from({ length: 4 }, (_, j) => {
                  const lx = x + ((((j * 140 - t * 9) % 360) + 360) % 360);
                  return <circle key={j} cx={lx} cy={320 + (j % 2) * 60} r={16} fill="#ffc36a" opacity={0.8} />;
                })}
              </g>
            );
          })}
          <rect x={0} y={G - 40} width={W} height={H} fill="#262236" />
          {[0, 1, 2, 3].map((i) => <rect key={i} x={120 + i * 460} y={786} width={300} height={94} rx={20} fill="#3a2a5a" stroke={INK} strokeWidth={6} />)}
          <path d={`M 0 ${G} L ${W} ${G}`} stroke={INK} strokeWidth={8} />
          <path d="M 640 0 L 640 880 M 1280 0 L 1280 880" stroke="#8a8aa0" strokeWidth={10} />
        </g>
      );
    case "bench": {
      const sky = SKY[tod] ?? SKY.dusk;
      return (
        <g>
          <defs>
            <linearGradient id={`bsky-${tod}`} x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor={sky[0]} />
              <stop offset="100%" stopColor={sky[1]} />
            </linearGradient>
          </defs>
          <rect x={0} y={0} width={W} height={G} fill={`url(#bsky-${tod})`} />
          {tod === "night" && <Stars frame={t} seed={11} count={40} h={500} />}
          {tod === "night" ? <Moon x={1500} y={220} k={1} /> : <Sun x={1450} y={tod === "sunrise" ? 640 - Math.min(80, t * 0.25) : 600} r={110} />}
          <Hills y={G} scroll={0} color="#2a2050" rim="#ff9a6a" minH={120} maxH={260} seed={2} />
          <Hills y={G} scroll={300} color="#1a1638" rim="#c07aff" minH={60} maxH={150} seed={5} />
          <Tree x={300} y={G} s={1.1} leaf="#2a5a3a" leafLight="#4a8a5a" />
          <rect x={0} y={G} width={W} height={H - G} fill="#1e2a1e" />
          <path d={`M 0 ${G} L ${W} ${G}`} stroke={INK} strokeWidth={8} />
          <g stroke={INK} strokeWidth={7}>
            <rect x={700} y={786} width={540} height={26} rx={6} fill="#7a4b22" />
            <rect x={700} y={690} width={540} height={24} rx={6} fill="#7a4b22" />
            <path d="M 730 812 L 730 880 M 1210 812 L 1210 880 M 720 714 L 720 786 M 1220 714 L 1220 786" strokeWidth={10} />
          </g>
        </g>
      );
    }
    case "street":
      return <City scroll={scroll} tod={tod} t={t} />;
    case "field":
      return (
        <g>
          <City scroll={scroll * 0.3} tod={tod === "night" ? "dusk" : tod} t={t} />
          <rect x={0} y={G - 10} width={W} height={H} fill="#2f6a35" />
          {Array.from({ length: 12 }, (_, i) => (
            <path key={i} d={`M ${i * 170} 330 L ${i * 170 + 85} 380 L ${i * 170 + 170} 330`} stroke="#ddd" strokeWidth={3} fill="none" />
          ))}
          {Array.from({ length: 12 }, (_, i) => (
            <path key={`f${i}`} d={`M ${i * 170 + 70} 348 l 15 30 l 15 -30 Z`} fill={["#ff5a5a", "#ffd34a", "#5ab0ff"][i % 3]} stroke={INK} strokeWidth={3} />
          ))}
          <path d={`M 0 ${G - 10} L ${W} ${G - 10}`} stroke={INK} strokeWidth={8} />
          <Crowd y0={G - 140} y1={G - 70} t={t} seed={5} flash={false} />
        </g>
      );
    case "track":
      return (
        <g>
          <City scroll={scroll * 0.25} tod={tod} t={t} />
          <rect x={0} y={480} width={W} height={G - 480} fill="#18143a" opacity={0.9} />
          <rect x={0} y={560} width={W} height={260} fill="#221c48" stroke={INK} strokeWidth={6} />
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M 0 ${600 + i * 60} L ${W} ${600 + i * 60}`} stroke="#2e2860" strokeWidth={8} />)}
          {[260, 1660].map((x, i) => (
            <g key={i}>
              <path d={`M ${x} 560 L ${x} 200`} stroke={INK} strokeWidth={12} />
              <rect x={x - 50} y={170} width={100} height={44} rx={6} fill="#fff4d0" stroke={INK} strokeWidth={5} />
              <Glow cx={x} cy={190} r={320} kind="moon" opacity={tod === "dawn" ? 0.4 : 0.8} />
            </g>
          ))}
          <Track scroll={scroll} />
        </g>
      );
    case "stadium":
      return <Stadium t={t} board={sc.board} scroll={scroll} />;
    default: {
      // void: the inner world, a dark stage lit by the trait glows
      const g = sc.glow ?? 0;
      return (
        <g>
          <rect x={0} y={0} width={W} height={H} fill="#07060e" />
          <Stars frame={t} seed={21} count={50} h={H} />
          {(g === 1 || g === 3) && <ellipse cx={g === 3 ? 1100 : 960} cy={560} rx={620} ry={520} fill={`url(#glow-dis)`} opacity={0.6} style={{ mixBlendMode: "screen" }} />}
          {(g === 2 || g === 3) && <ellipse cx={g === 3 ? 820 : 960} cy={560} rx={620} ry={520} fill={`url(#glow-tal)`} opacity={0.6} style={{ mixBlendMode: "screen" }} />}
          <ellipse cx={960} cy={G + 4} rx={520} ry={40} fill="#000" opacity={0.6} />
          <ellipse cx={960} cy={G} rx={420} ry={26} fill="#2a2450" opacity={0.7} />
        </g>
      );
    }
  }
};

// ---------------------------------------------------------------- overlays
const Hud: React.FC<{ kind: string; text: string; t: number }> = ({ text, t }) => {
  const k = spring({ frame: t, fps: 30, config: { damping: 12 } });
  return (
    <g transform={`translate(1640 200) scale(${k})`}>
      <rect x={-120} y={-56} width={240} height={112} rx={18} fill="#16121f" stroke={INK} strokeWidth={8} />
      <text x={0} y={30} textAnchor="middle" fontFamily="Bangers" fontSize={86} fill="#ff5a4a">{text}</text>
    </g>
  );
};

const Counter: React.FC<{ c: [string, number, number]; t: number; dur: number }> = ({ c, t, dur }) => {
  const [label, a, b] = c;
  const p = ease(interpolate(t, [10, Math.max(20, dur - 20)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
  const v = a + (b - a) * p;
  const dec = label === "GAP" ? 2 : !Number.isInteger(a) || !Number.isInteger(b) || label === "TIME" ? 1 : 0;
  const txt = dec ? v.toFixed(dec) + (label === "TIME" || label === "GAP" ? "s" : "") : Math.round(v).toLocaleString("en-US");
  const pop = spring({ frame: t, fps: 30, config: { damping: 10, stiffness: 160 } });
  const tick = dec ? 1 : 1 + 0.06 * Math.max(0, Math.sin(v * 3));
  return (
    <div style={{ position: "absolute", right: 70, top: 92, textAlign: "right", transform: `scale(${pop * tick})`, transformOrigin: "right top" }}>
      <div style={{ fontFamily: "Bangers", fontSize: 40, color: YEL, WebkitTextStroke: `8px ${INK}`, paintOrder: "stroke fill", letterSpacing: 2 }}>{label}</div>
      <div style={{ fontFamily: "Bangers", fontSize: 116, lineHeight: 0.95, color: CREAM, WebkitTextStroke: `12px ${INK}`, paintOrder: "stroke fill", textShadow: "0 8px 0 rgba(0,0,0,0.5)" }}>{txt}</div>
    </div>
  );
};

const Label: React.FC<{ text: string; t: number }> = ({ text, t }) => {
  const k = spring({ frame: t - 4, fps: 30, config: { damping: 11 } });
  const out = interpolate(t, [130, 150], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const [age, place] = text.split(" · ");
  return (
    <div style={{ position: "absolute", left: 60, top: 96, transform: `translateX(${(1 - k) * -420}px)`, opacity: out, display: "flex", gap: 14, alignItems: "center" }}>
      <div style={{ background: YEL, border: `6px solid ${INK}`, borderRadius: 14, padding: "6px 22px", fontFamily: "Bangers", fontSize: 58, color: INK, boxShadow: "0 8px 0 rgba(0,0,0,0.45)" }}>{age}</div>
      {place && <div style={{ background: "#16121f", border: `6px solid ${INK}`, borderRadius: 14, padding: "10px 20px", fontFamily: "Bangers", fontSize: 42, color: CREAM, boxShadow: "0 8px 0 rgba(0,0,0,0.45)" }}>{place}</div>}
    </div>
  );
};

const KEY = /^(discipline|talent|zero|nothing|none|gift|legend|switch|rest|last|first|gold|lose|loses|losing|lost|win|wins|curse|forever|never|alone|five|four|nine|thousand|hundred|twenty-four|point|photo|finish|you\.)$/i;
const Caption: React.FC<{ text: string; t: number }> = ({ text, t }) => {
  const k = spring({ frame: t, fps: 30, config: { damping: 14, stiffness: 220 } });
  const words = text.split(" ");
  return (
    <div style={{ position: "absolute", left: 0, right: 0, bottom: 104, display: "flex", justifyContent: "center" }}>
      <div style={{ maxWidth: 1500, textAlign: "center", fontFamily: "Bangers", fontSize: 66, lineHeight: 1.05, letterSpacing: 1.5, transform: `scale(${0.85 + 0.15 * k})`, opacity: k }}>
        {words.map((w, i) => (
          <span key={i} style={{ color: KEY.test(w.replace(/[,.!?]/g, "")) ? YEL : CREAM, WebkitTextStroke: `10px ${INK}`, paintOrder: "stroke fill", textShadow: "0 6px 0 rgba(0,0,0,0.55)" }}>
            {w}{i < words.length - 1 ? " " : ""}
          </span>
        ))}
      </div>
    </div>
  );
};

const Bubble: React.FC<{ x: number; y: number; text: string; t: number; color: string }> = ({ x, y, text, t, color }) => {
  const k = spring({ frame: t, fps: 30, config: { damping: 10, stiffness: 180 } });
  // long lines wrap onto two rows so the bubble always fits the frame
  const words = text.split(" ");
  let lines = [text];
  if (text.length > 26) {
    let best = 1, diff = 1e9;
    for (let i = 1; i < words.length; i++) {
      const d = Math.abs(words.slice(0, i).join(" ").length - words.slice(i).join(" ").length);
      if (d < diff) { diff = d; best = i; }
    }
    lines = [words.slice(0, best).join(" "), words.slice(best).join(" ")];
  }
  const fs = 50;
  const longest = Math.max(...lines.map((l) => l.length));
  const w = Math.min(W - 280, 110 + longest * fs * 0.47);
  const h = lines.length === 1 ? 116 : 172;
  const bx = clamp(x, 140 + w / 2, W - 140 - w / 2);
  return (
    <g transform={`translate(${bx} ${y}) scale(${k})`}>
      <path d={`M ${x - bx - 20} ${h - 66} L ${x - bx} ${h - 20} L ${x - bx + 30} ${h - 66} Z`} fill="#fffaf0" stroke={INK} strokeWidth={7} strokeLinejoin="round" />
      <rect x={-w / 2} y={-62} width={w} height={h} rx={40} fill="#fffaf0" stroke={INK} strokeWidth={8} />
      <path d={`M ${x - bx - 16} ${h - 70} L ${x - bx + 24} ${h - 70}`} stroke="#fffaf0" strokeWidth={10} />
      <rect x={-w / 2 + 14} y={-50} width={10} height={h - 26} rx={5} fill={color} />
      {lines.map((l, i) => (
        <text key={i} x={8} y={16 + i * 56} textAnchor="middle" fontFamily="Bangers" fontSize={fs} fill={INK} letterSpacing={1}>{l}</text>
      ))}
    </g>
  );
};

export const SpeedLines: React.FC<{ t: number }> = ({ t }) => (
  <g opacity={0.55}>
    {Array.from({ length: 26 }, (_, i) => {
      const y = 120 + rnd(i * 5.3) * 840;
      const x = ((rnd(i * 2.1) * W * 2 - t * 90) % (W * 1.5) + W * 1.5) % (W * 1.5) - 200;
      return <path key={i} d={`M ${x} ${y} l 360 0`} stroke="#fff" strokeWidth={4 + (i % 3) * 2} strokeLinecap="round" />;
    })}
  </g>
);

// ---------------------------------------------------------------- scene + chapter
const SceneView: React.FC<{ item: Extract<Item, { kind: "scene" }>; t: number; global: number }> = ({ item, t, global }) => {
  const sc = SCENES[item.i];
  // walkers in rooms really cross the floor (stride-matched), and the camera follows them
  const SCROLLING = ["street", "track", "stadium", "field", "void"];
  const acts: Act[] = (sc.a ?? []).map((a) => {
    if (SCROLLING.includes(sc.s) || (a[2] !== "walk" && a[2] !== "run")) return a;
    const sp = (a[2] === "run" ? 24 : 6.5) * (ageK(a[1]) / 1.12);
    const f = a[4] >= 0 ? 1 : -1;
    const tt = t < 12 ? (t * t) / 24 : t - 6; // ease into the stride
    const dxw = clamp(f * sp * (tt - item.dur * 0.35), -380, 380);
    return [a[0], a[1], a[2], a[3] + dxw, a[4], a[5]] as Act;
  });
  const running = acts.some((a) => a[2] === "run") && ["street", "track", "stadium", "field"].includes(sc.s);
  const walking = acts.some((a) => a[2] === "walk") && sc.s === "street";
  const scroll = running ? t * (sc.speed ? 34 : 24) : walking ? t * 6.5 : 0; // matched to stride so feet do not slide
  // camera: one slow move per picture, aimed at the cast
  const xs = acts.map((a) => a[3]);
  const cx = xs.length ? (Math.min(...xs) + Math.max(...xs)) / 2 : 960;
  const solo = acts.length === 1;
  const people = acts.filter((a) => a[1] !== "baby");
  const LOW: Record<string, number> = { sit: 0.72, kneel: 0.7, crouch: 0.55, slump: 0.9, fall: 0.7, dive: 0.75, lie: 0.45, sleep: 0.45 };
  const effH = (a: Act) => headTop(a[1]) * FS * (LOW[a[2]] ?? 1);
  const tallest = people.length ? Math.max(...people.map(effH)) : 0;
  const anyLying = acts.some((a) => a[2] === "lie" || a[2] === "sleep");
  const actionShot = acts.some((a) => ["run", "walk", "climb", "lift", "fall", "dive", "cheer", "crouch"].includes(a[2]));
  const cy = people.length ? G - tallest * (actionShot ? 0.5 : solo ? 0.68 : 0.58) : sc.s === "void" ? 560 : G - 330;
  const lin = clamp(t / Math.max(1, item.dur), 0, 1);
  const p = 0.35 * ease(lin) + 0.65 * lin; // gentle: the camera never stops dead mid-shot
  const spread = xs.length ? Math.max(...xs) - Math.min(...xs) : 0;
  const action = acts.some((a) => ["run", "walk", "climb", "lift", "fall", "dive", "cheer", "crouch"].includes(a[2]));
  let zb = anyLying ? 1.04 : action ? (solo ? 1.22 : 1.12) : solo && sc.s !== "void" ? 1.7 : solo ? 1.45 : acts.length === 2 ? 1.3 : 1.12;
  zb = Math.min(zb, Math.max(1.04, (W - 260) / Math.max(1, spread + 520))); // keep the whole cast in frame
  let z = zb, ox = 0;
  const strong = sc.slow ? 0.22 : 0.1;
  switch (sc.cam) {
    case "in": z = zb + strong * p; break;
    case "out": z = zb + strong - strong * p; break;
    case "l": z = zb + 0.04; ox = 60 - 120 * p; break;
    case "r": z = zb + 0.04; ox = -60 + 120 * p; break;
  }
  const fx = clamp(cx, 960 - (W * (z - 1)) / (2 * z), 960 + (W * (z - 1)) / (2 * z));
  const fy = clamp(cy, 540 - (H * (z - 1)) / (2 * z), 540 + (H * (z - 1)) / (2 * z));
  const tx = 960 - z * fx + ox;
  const ty = 540 - z * fy;
  // slow handheld drift (very small), and a background layer that moves less than the cast (parallax)
  const dx = Math.sin(global * 0.021 + item.i) * 6 + Math.sin(global * 0.047) * 2.5;
  const dy = Math.cos(global * 0.017 + item.i * 2) * 4;
  const camT = `translate(${tx + dx} ${ty + dy}) scale(${z})`;
  const zBg = 1 + (z - 1) * 0.72;
  const txBg = 960 - zBg * fx + ox * 0.55 + dx * 0.5;
  const tyBg = ty + z * G - zBg * G + dy * 0.5; // floor line stays locked to the cast's feet
  const camBg = `translate(${txBg} ${tyBg}) scale(${zBg})`;
  let talkLevel = 0;
  if (item.talk && t >= item.talk.at) {
    const e = item.talk.env, j = t - item.talk.at;
    talkLevel = j < e.length ? ((e[j - 1] ?? 0) + 2 * e[j] + (e[j + 1] ?? 0)) / 4 : 0;
  }
  const shake = sc.flash ? Math.max(0, 10 - t) * Math.sin(t * 3) * 1.6 : 0;
  // bubble in screen space, above the speaker's head, kept inside the frame
  let bubble: React.ReactNode = null;
  if (sc.b && item.bubbleAt !== null && t >= item.bubbleAt) {
    const sp = acts.find((a) => a[0] === sc.b![0]) ?? acts[0];
    const headY = sp ? G - effH(sp) : G - 400;
    const sx = tx + z * (sp ? sp[3] : 960);
    const sy = Math.max(190, ty + z * headY - 80 - (sc.b![1].length > 26 ? 56 : 0));
    bubble = <Bubble x={sx} y={sy} text={sc.b[1]} t={t - item.bubbleAt} color={CHARS[WHO[sc.b[0]] ?? "ego"].main} />;
  }
  return (
    <AbsoluteFill>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `translate(${shake}px, ${shake * 0.5}px)` }}>
        <ToonDefs />
        <defs>
          <StickDefs />
          {(Object.keys(CHARS) as CharId[]).map((id) => (
            <radialGradient key={id} id={`glow-${id}`}>
              <stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.75} />
              <stop offset="45%" stopColor={CHARS[id].glow} stopOpacity={0.22} />
              <stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} />
            </radialGradient>
          ))}
        </defs>
        <g transform={camBg}>
          <SetView sc={sc} t={global} scroll={scroll} />
          {INDOOR.has(sc.s) && <Dust t={global} seed={item.i} />}
        </g>
        <g transform={camT}>
          {(sc.p ?? []).filter((q) => !(q[0] === "alarm" && !q[2])).map((q, i) => <Prop key={i} p={q} t={t} />)}
          {acts.map((a, i) => (
            <Person key={i} act={a} t={global + i * 11} idx={i} set={sc.s} talk={sc.b && a[0] === sc.b[0] ? talkLevel : 0} />
          ))}
        </g>
        {bubble}
        {(sc.p ?? []).filter((q) => q[0] === "alarm" && !q[2]).map((q, i) => <Prop key={`h${i}`} p={q} t={t} />)}
        {sc.speed && <SpeedLines t={global} />}
        <rect x={0} y={0} width={W} height={H} fill="url(#vignette)" />
      </svg>
      {sc.c && <Counter c={sc.c} t={t} dur={item.dur} />}
      {sc.l && <Label text={sc.l} t={t} />}
      {item.caps.map((c, i) => t >= c.from - 2 && t < (item.caps[i + 1]?.from ?? item.dur) - 2 && <Caption key={i} text={c.text} t={t - c.from + 2} />)}
      {sc.flash && t < 5 && <AbsoluteFill style={{ background: "#fff", opacity: 1 - t / 5 }} />}
    </AbsoluteFill>
  );
};

const ChapterCard: React.FC<{ num: string; title: string; t: number; dur: number }> = ({ num, title, t, dur }) => {
  const k = spring({ frame: t - 6, fps: 30, config: { damping: 12 } });
  const fade = interpolate(t, [0, 8, dur - 10, dur], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const wave = Array.from({ length: 61 }, (_, i) => `${i ? "L" : "M"} ${i * 13} ${12 + Math.sin(i * 0.4 - t * 0.3) * 7}`).join(" ");
  return (
    <AbsoluteFill style={{ background: "#07060e", opacity: fade, alignItems: "center", justifyContent: "center" }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <ToonDefs />
        <Stars frame={t} seed={31} count={60} h={H} />
        <Glow cx={960} cy={540} r={700} kind="violet" opacity={0.55} />
      </svg>
      <div style={{ textAlign: "center", transform: `scale(${0.7 + 0.3 * k})` }}>
        <div style={{ fontFamily: "Bangers", fontSize: 64, color: VIOLET, WebkitTextStroke: `8px ${INK}`, paintOrder: "stroke fill", letterSpacing: 8 }}>CHAPTER {num}</div>
        <div style={{ fontFamily: "Bangers", fontSize: 190, lineHeight: 1, color: CREAM, WebkitTextStroke: `16px ${INK}`, paintOrder: "stroke fill", textShadow: "0 14px 0 rgba(0,0,0,0.6)", letterSpacing: 4 }}>{title}</div>
        <svg width={780} height={30} style={{ marginTop: 10 }}>
          <path d={wave} stroke={VIOLET} strokeWidth={8} fill="none" strokeLinecap="round" />
        </svg>
      </div>
    </AbsoluteFill>
  );
};

// floating dust in indoor light: tiny, slow, always moving
export const INDOOR = new Set(["home", "bedroom", "kitchen", "apartment", "hospital", "clinic", "classroom", "gym", "hall", "studio"]);
export const Dust: React.FC<{ t: number; seed: number }> = ({ t, seed }) => (
  <g>
    {Array.from({ length: 28 }, (_, i) => {
      const r1 = rnd(i * 3.1 + seed), r2 = rnd(i * 7.7 + seed * 2), r3 = rnd(i * 1.9 + seed * 5);
      const x = ((r1 * W + t * (0.25 + r3 * 0.35) + Math.sin(t * 0.013 + i) * 30) % (W + 100)) - 50;
      const y = 140 + ((r2 * 680 - t * (0.12 + r3 * 0.18)) % 680 + 680) % 680;
      const tw = 0.5 + 0.5 * Math.sin(t * (0.03 + r3 * 0.04) + i * 2);
      return <circle key={i} cx={x} cy={y} r={1.6 + r3 * 2.4} fill="#fff1d0" opacity={0.08 + 0.22 * tw} />;
    })}
  </g>
);

// ---------------------------------------------------------------- sound beds
type Loop = { from: number; dur: number; file: string; vol: number; fade: number; music?: boolean };
const LOOPS = (timeline as unknown as { loops: Loop[] }).loops ?? [];
const VOICED = (timeline as unknown as { voiced: [number, number][] }).voiced ?? [];
// how far (frames) the global frame g is from speech: music swells a little in the gaps
const speechNear = (g: number) => {
  let lo = 0, hi = VOICED.length - 1;
  while (lo <= hi) {
    const m = (lo + hi) >> 1;
    if (VOICED[m][1] + 8 < g) lo = m + 1;
    else if (VOICED[m][0] - 8 > g) hi = m - 1;
    else return true;
  }
  return false;
};
const loopVol = (l: Loop, f: number) => {
  const edge = Math.min(1, f / l.fade, (l.dur - f) / l.fade);
  const duck = speechNear(l.from + f) ? 1 : l.music ? 1.6 : 1.3; // beds rise a little only when nobody speaks
  return Math.max(0, l.vol * edge * duck);
};

// ---------------------------------------------------------------- film
export const LifeFilm: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "#07060e" }}>
      {ITEMS.map((it, i) => (
        <Sequence key={i} from={it.from} durationInFrames={it.dur} layout="none">
          <ItemView item={it} global={frame} />
        </Sequence>
      ))}
      {LOOPS.map((l, i) => (
        <Sequence key={`l${i}`} from={l.from} durationInFrames={l.dur} layout="none">
          <Audio src={staticFile(l.file)} loop volume={(f) => loopVol(l, f)} />
        </Sequence>
      ))}
      {timeline.audio.map((a, i) => (
        <Sequence key={`a${i}`} from={a.from} layout="none">
          <Audio src={staticFile(a.file)} volume={a.vol} />
        </Sequence>
      ))}
      {/* letterbox, drawn last */}
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 60, background: "#000" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 60, background: "#000" }} />
    </AbsoluteFill>
  );
};

const ItemView: React.FC<{ item: Item; global: number }> = ({ item, global }) => {
  const t = useCurrentFrame();
  if (item.kind === "chapter") return <ChapterCard num={item.num} title={item.title} t={t} dur={item.dur} />;
  if (item.kind === "title")
    return (
      <ThemeCtx.Provider value={THEME}>
        <TitleCard frame={t} word="DISCIPLINE" whiteLine="Talent picks where you start." accentLine="Discipline picks where you finish." fadeOutFrom={item.dur - 40} length={item.dur} />
      </ThemeCtx.Provider>
    );
  return <SceneView item={item} t={t} global={global} />;
};
