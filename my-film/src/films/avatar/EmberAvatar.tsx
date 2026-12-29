import React from "react";
import { AbsoluteFill } from "remotion";
import { SkinFigure } from "../../components/SkinFigure";
import { Defs, echoSkin, emberSkin } from "../styles/PixelFilm";

/**
 * Channel avatar: Ember in front, Echo looming behind with its slit eyes.
 * Composition is 1920x1080; the square that YouTube uses is the centre 1080x1080 (x from 420), shown as a circle.
 * Pixel style: everything goes through the same 4x4 pixelate filter as the films.
 */
const BG = "#0a0418";

const Rings: React.FC<{ cx: number; cy: number; radii: number[]; color: string; opacity: number }> = ({ cx, cy, radii, color, opacity }) => (
  <>
    {radii.map((r) => (
      <circle key={r} cx={cx} cy={cy} r={r} fill={color} opacity={opacity} />
    ))}
  </>
);

// small square sparkles, like embers floating up
const sparks = [
  [560, 250, 16],
  [700, 150, 12],
  [1380, 200, 16],
  [1300, 120, 12],
  [520, 820, 12],
  [1420, 760, 16],
  [1340, 900, 12],
  [600, 960, 16],
];

export const EmberAvatar: React.FC = () => (
  <AbsoluteFill style={{ background: BG }}>
    <Defs />
    <AbsoluteFill style={{ filter: "url(#pixelate)" }}>
      <svg width={1920} height={1080} shapeRendering="crispEdges">
        <rect width={1920} height={1080} fill={BG} />
        <Rings cx={1130} cy={420} radii={[560, 430, 300]} color="#8b5cff" opacity={0.08} />
        <Rings cx={840} cy={700} radii={[420, 300, 190]} color="#f2a93b" opacity={0.07} />
        {sparks.map(([x, y, s], i) => (
          <rect key={i} x={x} y={y} width={s} height={s} fill={i % 2 ? "#f2a93b" : "#b79bff"} opacity={0.8} />
        ))}
        {/* Echo, huge, behind and up to the right so both slit eyes show */}
        <SkinFigure kind="echo" skin={echoSkin} x={1130} y={1380} scale={3.4} frame={20} armL={14} armR={14} breath={0} />
        {/* Ember, in front, headband on, determined brows */}
        <SkinFigure kind="ember" skin={emberSkin} x={840} y={1610} scale={3.2} frame={20} armL={8} armR={8} brow={-0.6} mouth={0.5} look={0.4} headband breath={0} />
      </svg>
    </AbsoluteFill>
  </AbsoluteFill>
);
