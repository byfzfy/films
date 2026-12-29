import React from "react";
import { loadFont } from "@remotion/google-fonts/ShareTechMono";
import { SkinFigure, Skin } from "../../components/SkinFigure";
import { FLOOR_Y, H, W } from "../../components/theme";
import { makeStyleFilm, WorldProps } from "./StyleFilm";

const { fontFamily } = loadFont();

const BG = "#0d3b7a";
const LINE = "#e8f1ff";
const ACC = "#c8b6ff";

// Blueprint: white technical lines on blue grid paper, dimension lines and labels.
const emberSkin: Skin = { fill: BG, stroke: LINE, strokeW: 4, limb: BG, limbW: 12, limbEdge: LINE, limbEdgeW: 7, pattern: "url(#bpHatch)", ink: LINE, eyes: "dot", band: "#ffb3b3" };
const echoSkin: Skin = { fill: "#0a2f64", stroke: ACC, strokeW: 4, limb: "#0a2f64", limbW: 12, limbEdge: ACC, limbEdgeW: 7, dash: "14 8", ink: ACC, eyes: "slit", slit: ACC, band: "#000" };

const Dim: React.FC<{ x1: number; y1: number; x2: number; y2: number; label: string; vertical?: boolean }> = ({ x1, y1, x2, y2, label, vertical }) => (
  <g stroke={LINE} strokeWidth={2} fill={LINE} opacity={0.85}>
    <line x1={x1} y1={y1} x2={x2} y2={y2} />
    {vertical ? (
      <>
        <line x1={x1 - 12} y1={y1} x2={x1 + 12} y2={y1} />
        <line x1={x2 - 12} y1={y2} x2={x2 + 12} y2={y2} />
        <text x={x1 + 18} y={(y1 + y2) / 2} stroke="none" fontSize={26} fontFamily={fontFamily}>
          {label}
        </text>
      </>
    ) : (
      <>
        <line x1={x1} y1={y1 - 12} x2={x1} y2={y1 + 12} />
        <line x1={x2} y1={y2 - 12} x2={x2} y2={y2 + 12} />
        <text x={(x1 + x2) / 2} y={y1 + 36} textAnchor="middle" stroke="none" fontSize={26} fontFamily={fontFamily}>
          {label}
        </text>
      </>
    )}
  </g>
);

const World: React.FC<WorldProps> = ({ frame, s }) => {
  const { lamp, echoScale, lampX, echoX } = s;
  const headY = s.ey - 300;
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <pattern id="bpMinor" width={20} height={20} patternUnits="userSpaceOnUse">
          <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#fff" strokeWidth={1} opacity={0.08} />
        </pattern>
        <pattern id="bpMajor" width={100} height={100} patternUnits="userSpaceOnUse">
          <path d="M 100 0 L 0 0 0 100" fill="none" stroke="#fff" strokeWidth={2} opacity={0.17} />
        </pattern>
        <pattern id="bpHatch" width={12} height={12} patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <line x1={0} y1={0} x2={0} y2={12} stroke={LINE} strokeWidth={1.5} opacity={0.35} />
        </pattern>
        <radialGradient id="bpVig">
          <stop offset="50%" stopColor="#000" stopOpacity={0} />
          <stop offset="100%" stopColor="#000" stopOpacity={0.45} />
        </radialGradient>
      </defs>
      <rect width={W} height={H} fill={BG} />
      <rect width={W} height={H} fill="url(#bpMinor)" />
      <rect width={W} height={H} fill="url(#bpMajor)" />

      <g transform={`translate(${s.shx} ${s.shy}) translate(960 560) scale(${s.push}) translate(-960 -560)`} stroke={LINE} fill="none" strokeWidth={3}>
        {/* window */}
        <rect x={270} y={300} width={220} height={260} fill={BG} />
        <line x1={380} y1={300} x2={380} y2={560} />
        <line x1={270} y1={430} x2={490} y2={430} />
        <circle cx={430} cy={358} r={26} strokeDasharray="6 5" />
        <Dim x1={270} y1={600} x2={490} y2={600} label="WINDOW 220" />
        {/* ground */}
        <line x1={0} y1={FLOOR_Y} x2={W} y2={FLOOR_Y} strokeWidth={4} />
        {[...Array(48)].map((_, i) => (
          <line key={i} x1={i * 42} y1={FLOOR_Y + 30} x2={i * 42 + 30} y2={FLOOR_Y} strokeWidth={1.5} opacity={0.5} />
        ))}
        {/* lamp and its construction lines */}
        <line x1={lampX} y1={FLOOR_Y} x2={lampX} y2={540} />
        <ellipse cx={lampX} cy={FLOOR_Y - 5} rx={46} ry={9} fill={BG} />
        <polygon points={`${lampX - 62},540 ${lampX + 62},540 ${lampX + 38},455 ${lampX - 38},455`} fill={BG} />
        <line x1={lampX} y1={400} x2={lampX} y2={FLOOR_Y + 20} strokeDasharray="18 8 4 8" strokeWidth={1.5} opacity={0.6} />
        {lamp > 0.1 && (
          <g strokeDasharray="10 8" strokeWidth={2} opacity={0.75 * lamp}>
            <line x1={lampX - 40} y1={548} x2={lampX - 430} y2={FLOOR_Y} />
            <line x1={lampX + 40} y1={548} x2={lampX + 430} y2={FLOOR_Y} />
            <path d={`M ${lampX - 300} ${FLOOR_Y - 40} A 340 340 0 0 0 ${lampX + 300} ${FLOOR_Y - 40}`} strokeDasharray="4 8" />
          </g>
        )}
        <text x={lampX - 60} y={405} stroke="none" fill={LINE} fontSize={24} fontFamily={fontFamily} opacity={0.85}>
          LAMP L-01
        </text>
        {/* dumbbell */}
        <rect x={490} y={FLOOR_Y - 54} width={22} height={54} rx={3} fill={BG} />
        <rect x={590} y={FLOOR_Y - 54} width={22} height={54} rx={3} fill={BG} />
        <line x1={512} y1={FLOOR_Y - 27} x2={590} y2={FLOOR_Y - 27} />

        {/* the shadow, drawn as a dashed "unknown object" */}
        {echoScale > 0.001 && (
          <>
            <SkinFigure kind="echo" skin={echoSkin} x={echoX} y={FLOOR_Y} scale={echoScale} sy={1.25} frame={frame} armL={14} armR={14} lean={-2} breath={0.7} legSpread={34} />
            <Dim x1={echoX + 250} y1={FLOOR_Y} x2={echoX + 250} y2={FLOOR_Y - 380 * 1.25 * echoScale} label={`ECHO x${echoScale.toFixed(2)}`} vertical />
          </>
        )}

        <SkinFigure kind="ember" skin={emberSkin} x={s.ex} y={s.ey} sx={s.sx} sy={s.sy} armL={s.arms} armR={s.arms} brow={s.brow} mouth={s.mouth} lean={s.lean} breath={s.breath} look={s.look} headband={s.day2} frame={frame} />
        {/* centre marks and callout on his head */}
        <g strokeDasharray="14 7 3 7" strokeWidth={1.5} opacity={0.65}>
          <line x1={s.ex - 130} y1={headY} x2={s.ex + 130} y2={headY} />
          <line x1={s.ex} y1={headY - 130} x2={s.ex} y2={headY + 130} />
        </g>
        <Dim x1={s.ex - 170} y1={FLOOR_Y} x2={s.ex - 170} y2={s.ey - 378} label="EMBER" vertical />
      </g>

      {/* title block, bottom right */}
      <g stroke={LINE} strokeWidth={2} fill="none" opacity={0.8}>
        <rect x={1480} y={900} width={380} height={96} />
        <line x1={1480} y1={948} x2={1860} y2={948} />
        <text x={1496} y={934} fill={LINE} stroke="none" fontSize={24} fontFamily={fontFamily}>
          DWG 001 · RISE
        </text>
        <text x={1496} y={982} fill={LINE} stroke="none" fontSize={22} fontFamily={fontFamily}>
          SHEET {s.day2 ? "2" : "1"} / 2 · SCALE 1:20
        </text>
      </g>
      <rect width={W} height={H} fill="url(#bpVig)" />
      <rect width={W} height={H} fill="#000" opacity={0.3 * (1 - lamp)} />
    </svg>
  );
};

export const BlueprintFilm = makeStyleFilm({
  World,
  theme: { font: fontFamily, text: LINE, accent: ACC, titleText: LINE, titleBg: BG, scale: 1 },
});
