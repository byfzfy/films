import React from "react";
import { AbsoluteFill } from "remotion";
import { SkinFigure } from "../../components/SkinFigure";
import { EDGE, Overlay, echoSkin, emberSkin } from "../styles/PaperFilm";

/**
 * Channel avatar in the paper cut-out style: layered sheets of paper with cream cut edges and soft shadows.
 * Composition is 1920x1080; YouTube uses the centre square (crop=1080:1080:420:0) shown as a circle.
 */
const scraps: [number, number, number, number, string][] = [
  [560, 230, 30, 20, "#f2a93b"],
  [700, 130, 22, -15, "#b79bff"],
  [1390, 190, 30, 35, "#f2a93b"],
  [1290, 110, 22, -30, "#b79bff"],
  [520, 830, 24, 25, "#b79bff"],
  [1420, 770, 30, -20, "#f2a93b"],
  [610, 960, 22, 40, "#f2a93b"],
  [1350, 920, 22, 10, "#b79bff"],
];

export const PaperAvatar: React.FC = () => (
  <AbsoluteFill style={{ background: "#1e3140" }}>
    <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <filter id="pShadow" x="-15%" y="-15%" width="135%" height="135%">
          <feDropShadow dx={0} dy={10} stdDeviation={9} floodColor="#000" floodOpacity={0.6} />
        </filter>
      </defs>
      <rect width={1920} height={1080} fill="#1e3140" />
      {/* big round sheet of deep purple paper with a cream edge, like a badge */}
      <g filter="url(#pShadow)">
        <circle cx={960} cy={540} r={500} fill="#2a2150" stroke={EDGE} strokeWidth={10} />
      </g>
      <g filter="url(#pShadow)">
        <circle cx={960} cy={540} r={400} fill="#33275f" stroke={EDGE} strokeWidth={6} opacity={0.0} />
      </g>
      {scraps.map(([x, y, s, r, c], i) => (
        <g key={i} filter="url(#pShadow)" transform={`rotate(${r} ${x} ${y})`}>
          {i % 2 ? <polygon points={`${x},${y - s} ${x + s},${y + s} ${x - s},${y + s}`} fill={c} stroke={EDGE} strokeWidth={4} /> : <rect x={x - s / 2} y={y - s / 2} width={s} height={s} fill={c} stroke={EDGE} strokeWidth={4} />}
        </g>
      ))}
      <g filter="url(#pShadow)">
        <SkinFigure kind="echo" skin={{ ...echoSkin, glow: undefined }} x={1130} y={1380} scale={3.4} frame={20} armL={14} armR={14} breath={0} />
      </g>
      <g filter="url(#pShadow)">
        <SkinFigure kind="ember" skin={emberSkin} x={840} y={1610} scale={3.2} frame={20} armL={8} armR={8} brow={-0.6} mouth={0.5} look={0.4} headband breath={0} />
      </g>
    </svg>
    <Overlay frame={0} />
  </AbsoluteFill>
);
