import React from "react";
import { loadFont } from "@remotion/google-fonts/PressStart2P";
import { SkinFigure, Skin } from "../../components/SkinFigure";
import { FLOOR_Y, H, W } from "../../components/theme";
import { makeStyleFilm, WorldProps } from "./StyleFilm";

const { fontFamily } = loadFont();

export const BLOCK = 4; // every "pixel" is 4x4 real pixels: a 480x270 picture scaled up

export const emberSkin: Skin = {
  fill: "#f2a93b",
  stroke: "#1a0f05",
  strokeW: 9,
  limb: "#f2a93b",
  limbW: 17,
  limbEdge: "#1a0f05",
  limbEdgeW: 9,
  shade: "#c9801f",
  ink: "#1a0f05",
  eyes: "dot",
  band: "#d64545",
};
export const echoSkin: Skin = { fill: "#000", stroke: "#8b5cff", strokeW: 9, limb: "#000", limbW: 17, limbEdge: "#8b5cff", limbEdgeW: 9, ink: "#000", eyes: "slit", slit: "#d9c8ff", band: "#000" };

export const Defs: React.FC = () => (
  <svg width={0} height={0} style={{ position: "absolute" }}>
    <filter id="pixelate" x="0" y="0" width="100%" height="100%" colorInterpolationFilters="sRGB">
      <feFlood x={BLOCK / 2 - 0.5} y={BLOCK / 2 - 0.5} width={1} height={1} />
      <feComposite width={BLOCK} height={BLOCK} />
      <feTile result="grid" />
      <feComposite in="SourceGraphic" in2="grid" operator="in" />
      <feMorphology operator="dilate" radius={BLOCK / 2} />
      {/* squash every colour to a small palette, like an old console */}
      <feComponentTransfer>
        <feFuncR type="discrete" tableValues="0 0.12 0.25 0.4 0.55 0.7 0.85 1" />
        <feFuncG type="discrete" tableValues="0 0.12 0.25 0.4 0.55 0.7 0.85 1" />
        <feFuncB type="discrete" tableValues="0 0.12 0.25 0.4 0.55 0.7 0.85 1" />
      </feComponentTransfer>
    </filter>
  </svg>
);

const World: React.FC<WorldProps> = ({ frame, s }) => {
  const { lamp, echoScale, lampX, echoX } = s;
  const stars = [
    [300, 330],
    [340, 480],
    [460, 340],
    [320, 530],
    [470, 500],
  ];
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0 }} shapeRendering="crispEdges">
      <rect width={W} height={H} fill="#0a0b18" />
      <g transform={`translate(${s.shx} ${s.shy}) translate(960 560) scale(${s.push}) translate(-960 -560)`}>
        {/* moonlight in three flat steps instead of a smooth glow */}
        {[300, 200].map((r, i) => (
          <circle key={r} cx={380} cy={430} r={r} fill="#6b7fd8" opacity={0.05 + i * 0.04} />
        ))}
        <rect x={270} y={300} width={220} height={260} fill="#121838" stroke="#6a7ab8" strokeWidth={10} />
        <rect x={375} y={300} width={10} height={260} fill="#6a7ab8" />
        <rect x={270} y={425} width={220} height={10} fill="#6a7ab8" />
        {stars.map(([x, y]) => (
          <rect key={x} x={x} y={y} width={8} height={8} fill="#dfe6ff" opacity={0.5 + 0.5 * Math.abs(Math.sin(frame * 0.1 + x))} />
        ))}
        <rect x={410} y={340} width={44} height={44} fill="#dfe6ff" />
        <rect x={0} y={FLOOR_Y} width={W} height={H - FLOOR_Y} fill="#06060d" />
        <rect x={0} y={FLOOR_Y - 3} width={W} height={8} fill="#4a4a62" />
        {[...Array(12)].map((_, i) => (
          <rect key={i} x={80 + i * 160} y={FLOOR_Y + 40 + (i % 3) * 28} width={60} height={6} fill="#14142a" />
        ))}

        {/* lamp light as stepped rings */}
        {[420, 280, 160].map((r, i) => (
          <circle key={r} cx={lampX} cy={540} r={r} fill="#ffd08a" opacity={lamp * (0.05 + i * 0.05)} />
        ))}
        {[420, 300, 180].map((r, i) => (
          <ellipse key={r} cx={lampX} cy={FLOOR_Y + 6} rx={r} ry={r / 9} fill="#ffd08a" opacity={lamp * (0.08 + i * 0.07)} />
        ))}
        <rect x={lampX - 5} y={540} width={10} height={FLOOR_Y - 540} fill="#9a8a60" />
        <rect x={lampX - 44} y={FLOOR_Y - 12} width={88} height={12} fill="#9a8a60" />
        <polygon points={`${lampX - 62},540 ${lampX + 62},540 ${lampX + 38},455 ${lampX - 38},455`} fill="#3a3326" stroke="#9a8a60" strokeWidth={8} />
        <rect x={lampX - 30} y={536} width={60} height={12} fill={lamp > 0.3 ? "#fff0c0" : "#4a4030"} />

        {/* dumbbell */}
        <rect x={490} y={FLOOR_Y - 54} width={22} height={54} fill="#2a2a3a" stroke="#8a8aa8" strokeWidth={6} />
        <rect x={590} y={FLOOR_Y - 54} width={22} height={54} fill="#2a2a3a" stroke="#8a8aa8" strokeWidth={6} />
        <rect x={512} y={FLOOR_Y - 32} width={78} height={10} fill="#8a8aa8" />

        {echoScale > 0.001 && (
          <>
            {[480, 320].map((r, i) => (
              <circle key={r} cx={echoX} cy={FLOOR_Y - 300} r={r * echoScale} fill="#8b5cff" opacity={0.06 + i * 0.05} />
            ))}
            <SkinFigure kind="echo" skin={echoSkin} x={echoX} y={FLOOR_Y} scale={echoScale} sy={1.25} frame={frame} armL={14} armR={14} lean={-2} breath={0.7} legSpread={34} />
          </>
        )}
        <SkinFigure kind="ember" skin={emberSkin} x={s.ex} y={s.ey} sx={s.sx} sy={s.sy} armL={s.arms} armR={s.arms} brow={s.brow} mouth={s.mouth} lean={s.lean} breath={s.breath} look={s.look} headband={s.day2} frame={frame} />
      </g>
    </svg>
  );
};

export const PixelFilm = makeStyleFilm({
  World,
  Defs,
  containerStyle: { filter: "url(#pixelate)" },
  // Press Start 2P is built on an 8x8 grid, so sizes are multiples of 8 (scale 32/34).
  theme: { font: fontFamily, text: "#ffffff", accent: "#8b5cff", titleText: "#ffffff", titleBg: "#05050c", scale: 32 / 34 },
});
