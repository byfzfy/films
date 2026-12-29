import React from "react";
import { loadFont } from "@remotion/google-fonts/Fredoka";
import { SkinFigure, Skin } from "../../components/SkinFigure";
import { FLOOR_Y, H, W } from "../../components/theme";
import { makeStyleFilm, WorldProps } from "./StyleFilm";

const { fontFamily } = loadFont("normal", { weights: ["600"], subsets: ["latin"] });

export const EDGE = "#fbf3e0";

// Paper cut-out: layered paper with pale cut edges and soft drop shadows, moved in stop-motion (every 3rd frame).
export const emberSkin: Skin = {
  fill: "#f2a93b",
  stroke: EDGE,
  strokeW: 6,
  limb: "#f2a93b",
  limbW: 17,
  limbEdge: EDGE,
  limbEdgeW: 9,
  shade: "#c9801f",
  ink: "#2a1a08",
  eyes: "dot",
  band: "#d64545",
};
export const echoSkin: Skin = { fill: "#0b0b12", stroke: "#8b5cff", strokeW: 6, limb: "#0b0b12", limbW: 17, limbEdge: "#8b5cff", limbEdgeW: 9, ink: "#000", eyes: "slit", slit: "#e6dcff", band: "#000", glow: "#8b5cff" };

const tornEdge = (y: number) => {
  const pts: string[] = [`0,${H}`];
  for (let x = 0; x <= W; x += 40) pts.push(`${x},${y + ((x * 7919) % 17) - 8}`);
  pts.push(`${W},${H}`);
  return pts.join(" ");
};

const World: React.FC<WorldProps> = ({ frame, s }) => {
  const { lamp, echoScale, lampX, echoX } = s;
  // stop-motion jitter: the cut-outs shift a hair each time the frame changes
  const k = Math.floor(frame / 3);
  const jit = (n: number) => (((k * 37 + n * 17) % 7) - 3) * 0.5;
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <filter id="pShadow" x="-10%" y="-10%" width="125%" height="125%">
          <feDropShadow dx={0} dy={7} stdDeviation={6} floodColor="#000" floodOpacity={0.6} />
        </filter>
        <radialGradient id="pLamp">
          <stop offset="0%" stopColor="#ffd88a" stopOpacity={0.5} />
          <stop offset="100%" stopColor="#ffd88a" stopOpacity={0} />
        </radialGradient>
        <radialGradient id="pMoon">
          <stop offset="0%" stopColor="#c9d6ff" stopOpacity={0.3} />
          <stop offset="100%" stopColor="#c9d6ff" stopOpacity={0} />
        </radialGradient>
      </defs>
      {/* back wall: a sheet of dark teal paper with a lighter strip */}
      <rect width={W} height={H} fill="#1e3140" />
      <g filter="url(#pShadow)">
        <rect x={0} y={140} width={W} height={300} fill="#264152" />
        <rect x={0} y={140} width={W} height={5} fill={EDGE} opacity={0.5} />
      </g>
      <g transform={`translate(${s.shx} ${s.shy}) translate(960 560) scale(${s.push}) translate(-960 -560)`}>
        <circle cx={380} cy={430} r={320} fill="url(#pMoon)" />
        <g filter="url(#pShadow)" transform={`translate(${jit(1)} ${jit(2)})`}>
          <rect x={270} y={300} width={220} height={260} fill="#101c3c" stroke={EDGE} strokeWidth={8} />
          <rect x={375} y={300} width={10} height={260} fill={EDGE} />
          <rect x={270} y={425} width={220} height={10} fill={EDGE} />
          <circle cx={430} cy={358} r={28} fill="#f3ecd0" />
        </g>
        {/* floor: torn brown paper */}
        <g filter="url(#pShadow)">
          <polygon points={tornEdge(FLOOR_Y)} fill="#4a3428" stroke={EDGE} strokeWidth={4} />
          <polygon points={tornEdge(FLOOR_Y + 130)} fill="#3a281f" />
        </g>
        {/* lamp light: three layered translucent paper circles */}
        {[1, 0.7, 0.45].map((m, i) => (
          <circle key={i} cx={lampX} cy={545} r={520 * m} fill="#ffd88a" opacity={lamp * (0.05 + i * 0.05)} />
        ))}
        <circle cx={lampX} cy={545} r={560} fill="url(#pLamp)" opacity={lamp} />
        <g filter="url(#pShadow)" transform={`translate(${jit(3)} ${jit(4)})`}>
          <rect x={lampX - 6} y={540} width={12} height={FLOOR_Y - 540} fill={EDGE} />
          <ellipse cx={lampX} cy={FLOOR_Y - 8} rx={48} ry={12} fill={EDGE} />
          <polygon points={`${lampX - 62},540 ${lampX + 62},540 ${lampX + 38},455 ${lampX - 38},455`} fill={lamp > 0.3 ? "#e8a838" : "#8a6a30"} stroke={EDGE} strokeWidth={5} />
        </g>
        <g filter="url(#pShadow)" transform={`translate(${jit(5)} ${jit(6)})`}>
          <rect x={490} y={FLOOR_Y - 54} width={22} height={54} rx={5} fill="#6b6b78" stroke={EDGE} strokeWidth={4} />
          <rect x={590} y={FLOOR_Y - 54} width={22} height={54} rx={5} fill="#6b6b78" stroke={EDGE} strokeWidth={4} />
          <rect x={512} y={FLOOR_Y - 32} width={78} height={10} fill={EDGE} />
        </g>

        {echoScale > 0.001 && (
          <g filter="url(#pShadow)">
            <SkinFigure kind="echo" skin={echoSkin} x={echoX} y={FLOOR_Y} scale={echoScale} sy={1.25} frame={frame} armL={14} armR={14} lean={-2 + jit(7) * 0.5} breath={0.7} legSpread={34} />
          </g>
        )}
        <g filter="url(#pShadow)">
          <SkinFigure kind="ember" skin={emberSkin} x={s.ex + jit(8)} y={s.ey} sx={s.sx} sy={s.sy} armL={s.arms} armR={s.arms} brow={s.brow} mouth={s.mouth} lean={s.lean + jit(9) * 0.6} breath={s.breath} look={s.look} headband={s.day2} frame={frame} />
        </g>
      </g>
      <rect width={W} height={H} fill="#000" opacity={0.35 * (1 - lamp)} />
    </svg>
  );
};

/** Paper grain over everything. */
export const Overlay: React.FC<{ frame: number }> = () => (
  <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "overlay", opacity: 0.5 }}>
    <filter id="paperGrain">
      <feTurbulence type="fractalNoise" baseFrequency="0.7 0.5" numOctaves={3} seed={4} />
      <feColorMatrix type="saturate" values="0" />
    </filter>
    <rect width={W} height={H} filter="url(#paperGrain)" />
  </svg>
);

export const PaperFilm = makeStyleFilm({
  World,
  Overlay,
  step: 3,
  theme: { font: fontFamily, text: EDGE, accent: "#b79bff", titleText: EDGE, titleBg: "#1e3140", scale: 1.05 },
});
