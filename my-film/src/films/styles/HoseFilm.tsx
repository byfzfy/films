import React from "react";
import { loadFont } from "@remotion/google-fonts/FrederickatheGreat";
import { SkinFigure, Skin } from "../../components/SkinFigure";
import { FLOOR_Y, H, W } from "../../components/theme";
import { makeStyleFilm, WorldProps } from "./StyleFilm";

const { fontFamily } = loadFont();

// 1930s rubber hose: black and white, thick ink lines, pie eyes, white gloves, drawn "on twos", with film grain.
const emberSkin: Skin = {
  fill: "#fdfbf2",
  stroke: "#111",
  strokeW: 9,
  limb: "#111",
  limbW: 20,
  glove: "#fff",
  gloveEdge: "#111",
  shoe: "#111",
  ink: "#111",
  eyes: "pie",
  band: "#444",
};
const echoSkin: Skin = { fill: "#050505", stroke: "#050505", strokeW: 9, limb: "#050505", limbW: 22, slit: "#fff", ink: "#fff", eyes: "slit", band: "#000", shoe: "#050505" };

const Defs: React.FC = () => null;

const World: React.FC<WorldProps> = ({ frame, s }) => {
  const { lamp, echoScale, lampX, echoX } = s;
  const seed = (Math.floor(frame / 2) % 7) + 1;
  const bounce = Math.sin(frame * 0.5) * 0.012;
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <filter id="boil" x="-5%" y="-5%" width="110%" height="110%">
          <feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves={2} seed={seed} />
          <feDisplacementMap in="SourceGraphic" scale={7} />
        </filter>
        <radialGradient id="hoseLight">
          <stop offset="0%" stopColor="#fff" stopOpacity={0.9} />
          <stop offset="100%" stopColor="#fff" stopOpacity={0} />
        </radialGradient>
        <radialGradient id="hoseDark">
          <stop offset="0%" stopColor="#000" stopOpacity={0.55} />
          <stop offset="100%" stopColor="#000" stopOpacity={0} />
        </radialGradient>
      </defs>
      <rect width={W} height={H} fill="#cfcabb" />
      <g filter="url(#boil)" transform={`translate(${s.shx} ${s.shy}) translate(960 560) scale(${s.push}) translate(-960 -560)`}>
        {/* spotlit centre, like a cartoon vignette */}
        <circle cx={lampX} cy={560} r={640} fill="url(#hoseLight)" opacity={lamp} />
        {/* floor */}
        <rect x={-40} y={FLOOR_Y} width={W + 80} height={H - FLOOR_Y + 40} fill="#a9a496" />
        <line x1={-40} y1={FLOOR_Y} x2={W + 40} y2={FLOOR_Y} stroke="#111" strokeWidth={9} strokeLinecap="round" />
        {[...Array(10)].map((_, i) => (
          <line key={i} x1={60 + i * 200} y1={FLOOR_Y + 40} x2={110 + i * 200} y2={FLOOR_Y + 40} stroke="#111" strokeWidth={5} strokeLinecap="round" />
        ))}
        {/* window with a smiling-free moon */}
        <rect x={270} y={300} width={220} height={260} fill="#2a2a2e" stroke="#111" strokeWidth={9} />
        <line x1={380} y1={300} x2={380} y2={560} stroke="#111" strokeWidth={7} />
        <line x1={270} y1={430} x2={490} y2={430} stroke="#111" strokeWidth={7} />
        <circle cx={430} cy={358} r={28} fill="#fff" stroke="#111" strokeWidth={6} />
        {/* lamp with rays */}
        {lamp > 0.1 &&
          [-30, -15, 0, 15, 30].map((a) => (
            <line key={a} x1={lampX} y1={555} x2={lampX + Math.sin((a * Math.PI) / 180) * 420} y2={555 + Math.cos((a * Math.PI) / 180) * 260} stroke="#fff" strokeWidth={10} strokeLinecap="round" opacity={0.7 * lamp} />
          ))}
        <line x1={lampX} y1={FLOOR_Y} x2={lampX} y2={540} stroke="#111" strokeWidth={10} strokeLinecap="round" />
        <ellipse cx={lampX} cy={FLOOR_Y - 6} rx={50} ry={12} fill="#111" />
        <polygon points={`${lampX - 62},540 ${lampX + 62},540 ${lampX + 38},455 ${lampX - 38},455`} fill="#fff" stroke="#111" strokeWidth={8} strokeLinejoin="round" />
        {/* dumbbell */}
        <g stroke="#111" strokeWidth={7} fill="#fff" strokeLinejoin="round">
          <rect x={490} y={FLOOR_Y - 58} width={26} height={58} rx={10} />
          <rect x={590} y={FLOOR_Y - 58} width={26} height={58} rx={10} />
          <rect x={516} y={FLOOR_Y - 34} width={74} height={12} />
        </g>

        {echoScale > 0.001 && (
          <>
            <ellipse cx={echoX} cy={FLOOR_Y - 280} rx={420 * echoScale} ry={520 * echoScale} fill="url(#hoseDark)" />
            <SkinFigure kind="echo" skin={echoSkin} x={echoX} y={FLOOR_Y} scale={echoScale} sx={1 - bounce} sy={1.25 + bounce * 2} frame={frame} armL={14} armR={14} lean={-2} breath={0.7} legSpread={34} />
          </>
        )}
        <SkinFigure kind="ember" skin={emberSkin} x={s.ex} y={s.ey} sx={s.sx - bounce} sy={s.sy + bounce} armL={s.arms} armR={s.arms} brow={s.brow} mouth={s.mouth} lean={s.lean} breath={s.breath} look={s.look} headband={s.day2} frame={frame} />
      </g>
      {/* dim night at the start, before the lamp clicks on */}
      <rect width={W} height={H} fill="#000" opacity={0.45 * (1 - lamp)} />
    </svg>
  );
};

const Overlay: React.FC<{ frame: number }> = ({ frame }) => {
  const seed = (frame * 13) % 97;
  const scratchX = (n: number) => Math.abs(Math.sin(frame * 3.7 + n * 91.3)) * W;
  const flick = 0.04 * Math.abs(Math.sin(frame * 5.3));
  return (
    <>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "multiply", opacity: 0.35 }}>
        <filter id="grain">
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={2} seed={seed} />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width={W} height={H} filter="url(#grain)" />
      </svg>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        {[1, 2].map((n) => (
          <line key={n} x1={scratchX(n)} y1={0} x2={scratchX(n) + 4} y2={H} stroke="#fff" strokeWidth={2} opacity={frame % 5 < 2 ? 0.35 : 0} />
        ))}
        <rect width={W} height={H} fill="#fff" opacity={flick} />
        <radialGradient id="hoseVig">
          <stop offset="55%" stopColor="#000" stopOpacity={0} />
          <stop offset="100%" stopColor="#000" stopOpacity={0.7} />
        </radialGradient>
        <rect width={W} height={H} fill="url(#hoseVig)" />
      </svg>
    </>
  );
};

export const HoseFilm = makeStyleFilm({
  World,
  Defs,
  Overlay,
  step: 2,
  containerStyle: { filter: "grayscale(1) sepia(0.35) contrast(1.1)" },
  theme: { font: fontFamily, text: "#111111", accent: "#5b2bd1", titleText: "#f2efe4", titleBg: "#000", scale: 1.1 },
});
