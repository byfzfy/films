import React from "react";
import { loadFont } from "@remotion/google-fonts/PatrickHand";
import { SkinFigure, Skin } from "../../components/SkinFigure";
import { FLOOR_Y, H, W } from "../../components/theme";
import { makeStyleFilm, WorldProps } from "./StyleFilm";

const { fontFamily } = loadFont();

const BOARD = "#1c2b26";
const WHITE = "#f4f0e2";
const AMBER = "#f2c768";
const VIOLET = "#a98bff";
const YELLOW = "#ffe08a";

// Chalk on a blackboard: hollow chalk outlines, scribbled hatching, dusty smudges.
const emberSkin: Skin = {
  fill: BOARD,
  stroke: AMBER,
  strokeW: 6,
  limb: BOARD,
  limbW: 14,
  limbEdge: AMBER,
  limbEdgeW: 8,
  pattern: "url(#hatchAmber)",
  ink: WHITE,
  eyes: "dot",
  band: "#ff7b7b",
};
const echoSkin: Skin = { fill: "#0c1210", stroke: VIOLET, strokeW: 6, limb: "#0c1210", limbW: 14, limbEdge: VIOLET, limbEdgeW: 8, pattern: "url(#hatchViolet)", ink: VIOLET, eyes: "slit", slit: "#e6dcff", band: "#000", glow: "#8b5cff" };

const World: React.FC<WorldProps> = ({ frame, s }) => {
  const { lamp, echoScale, lampX, echoX } = s;
  const seed = (Math.floor(frame / 2) % 6) + 1;
  const rays = [...Array(14)].map((_, i) => {
    const a = -75 + i * (150 / 13);
    const len = 70 + ((i * 37) % 40) + Math.sin(frame * 0.3 + i) * 8;
    return { a: (a * Math.PI) / 180, len };
  });
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <filter id="chalk" x="-5%" y="-5%" width="110%" height="110%">
          <feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves={2} seed={seed} result="warp" />
          <feDisplacementMap in="SourceGraphic" in2="warp" scale={7} result="d" />
          <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves={2} seed={3} result="grain" />
          <feColorMatrix in="grain" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.4 1.75" result="mask" />
          <feComposite in="d" in2="mask" operator="in" />
        </filter>
        <filter id="boardTex" x="0" y="0" width="100%" height="100%">
          <feTurbulence type="fractalNoise" baseFrequency="0.012 0.06" numOctaves={3} seed={9} />
          <feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.25 -0.06" />
        </filter>
        <filter id="smudge">
          <feGaussianBlur stdDeviation={28} />
        </filter>
        <pattern id="hatchAmber" width={11} height={11} patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
          <line x1={0} y1={0} x2={0} y2={11} stroke={AMBER} strokeWidth={3} opacity={0.85} />
        </pattern>
        <pattern id="hatchViolet" width={9} height={9} patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">
          <line x1={0} y1={0} x2={0} y2={9} stroke={VIOLET} strokeWidth={2} opacity={0.45} />
        </pattern>
      </defs>
      <rect width={W} height={H} fill={BOARD} />
      <rect width={W} height={H} filter="url(#boardTex)" />
      {/* old eraser smears */}
      <g filter="url(#smudge)" fill="#fff" opacity={0.08}>
        <ellipse cx={1200} cy={330} rx={300} ry={90} />
        <ellipse cx={500} cy={880} rx={340} ry={70} />
        <ellipse cx={1600} cy={700} rx={200} ry={110} />
      </g>

      <g transform={`translate(${s.shx} ${s.shy}) translate(960 560) scale(${s.push}) translate(-960 -560)`}>
        <g filter="url(#chalk)">
          {/* window */}
          <rect x={270} y={300} width={220} height={260} fill="none" stroke={WHITE} strokeWidth={6} />
          <line x1={380} y1={300} x2={380} y2={560} stroke={WHITE} strokeWidth={5} />
          <line x1={270} y1={430} x2={490} y2={430} stroke={WHITE} strokeWidth={5} />
          <circle cx={430} cy={358} r={26} fill="none" stroke="#c9d6ff" strokeWidth={5} />
          {[...Array(5)].map((_, i) => (
            <line key={i} x1={412} y1={346 + i * 7} x2={448} y2={340 + i * 7} stroke="#c9d6ff" strokeWidth={3} />
          ))}
          {/* floor */}
          <line x1={0} y1={FLOOR_Y} x2={W} y2={FLOOR_Y} stroke={WHITE} strokeWidth={6} />
          {/* lamp */}
          <line x1={lampX} y1={FLOOR_Y} x2={lampX} y2={540} stroke={YELLOW} strokeWidth={6} />
          <ellipse cx={lampX} cy={FLOOR_Y - 5} rx={46} ry={9} fill="none" stroke={YELLOW} strokeWidth={5} />
          <polygon points={`${lampX - 62},540 ${lampX + 62},540 ${lampX + 38},455 ${lampX - 38},455`} fill="none" stroke={YELLOW} strokeWidth={6} />
          {lamp > 0.1 &&
            rays.map((r, i) => (
              <line
                key={i}
                x1={lampX + Math.sin(r.a) * 80}
                y1={560 + Math.cos(r.a) * 24}
                x2={lampX + Math.sin(r.a) * (80 + r.len * lamp)}
                y2={560 + Math.cos(r.a) * (24 + r.len * lamp * 0.8)}
                stroke={YELLOW}
                strokeWidth={4}
                opacity={0.85 * lamp}
              />
            ))}
          {/* dumbbell */}
          <g fill="none" stroke={WHITE} strokeWidth={5}>
            <rect x={490} y={FLOOR_Y - 54} width={22} height={54} rx={4} />
            <rect x={590} y={FLOOR_Y - 54} width={22} height={54} rx={4} />
            <line x1={512} y1={FLOOR_Y - 27} x2={590} y2={FLOOR_Y - 27} />
          </g>
          {echoScale > 0.001 && (
            <SkinFigure kind="echo" skin={echoSkin} x={echoX} y={FLOOR_Y} scale={echoScale} sy={1.25} frame={frame} armL={14} armR={14} lean={-2} breath={0.7} legSpread={34} />
          )}
          <SkinFigure kind="ember" skin={emberSkin} x={s.ex} y={s.ey} sx={s.sx} sy={s.sy} armL={s.arms} armR={s.arms} brow={s.brow} mouth={s.mouth} lean={s.lean} breath={s.breath} look={s.look} headband={s.day2} frame={frame} />
        </g>
      </g>
      <rect width={W} height={H} fill="#000" opacity={0.3 * (1 - lamp)} />
    </svg>
  );
};

const Overlay: React.FC<{ frame: number }> = () => (
  <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
    <radialGradient id="chalkVig">
      <stop offset="60%" stopColor="#000" stopOpacity={0} />
      <stop offset="100%" stopColor="#000" stopOpacity={0.5} />
    </radialGradient>
    <rect width={W} height={H} fill="url(#chalkVig)" />
  </svg>
);

export const ChalkFilm = makeStyleFilm({
  World,
  Overlay,
  step: 2,
  theme: { font: fontFamily, text: WHITE, accent: VIOLET, titleText: WHITE, titleBg: BOARD, scale: 1.25 },
});
