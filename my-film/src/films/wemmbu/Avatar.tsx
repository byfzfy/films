import React from "react";
import { AbsoluteFill } from "remotion";
import { Rings } from "../far/art";
import { Theme, ThemeCtx } from "../../components/UI";
import { Defs } from "../styles/PixelFilm";
import { Actor, C, idle } from "./chars";
import { Motes } from "./fx";

/** Channel avatar: Wemmbu, big, centred (the square centre crop of the 1920x1080 frame is what gets used; YouTube then crops to a circle). */
const theme: Theme = { font: "monospace", text: "#ffffff", accent: "#8b5cff", titleText: "#ffffff", titleBg: "#05050c", scale: 32 / 34, flat: true };

export const WemmbuAvatar: React.FC = () => {
  const f = 20;
  return (
    <ThemeCtx.Provider value={theme}>
      <AbsoluteFill style={{ background: "#0a0418" }}>
        <Defs />
        <AbsoluteFill style={{ filter: "url(#pixelate)" }}>
          <svg width={1920} height={1080} shapeRendering="crispEdges">
            <rect width={1920} height={1080} fill="#0a0418" />
            <Rings cx={960} cy={520} radii={[520, 400, 280, 170]} color={C.violet} base={0.06} step={0.05} />
            <Rings cx={960} cy={520} radii={[330, 220]} color={C.gold} base={0.05} step={0.04} />
            <g transform="translate(420 0)"><Motes f={f} y0={60} h={900} count={24} color={C.gold} seed={77} w={1080} /></g>
            <Actor who="wemmbu" x={960} y={1130} f={f} s={2.0} scarf pose={{ ...idle(f), brow: -0.5, mouth: 0.6 }} />
          </svg>
        </AbsoluteFill>
      </AbsoluteFill>
    </ThemeCtx.Provider>
  );
};
