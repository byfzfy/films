import React from "react";
import { AbsoluteFill } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { Scene } from "./ObsessionShort";

const { fontFamily } = loadFont();
const stroke = (px: number): React.CSSProperties => ({ WebkitTextStroke: `${px}px #0d0a16`, paintOrder: "stroke fill", textShadow: "0 10px 0 #0d0a16, 0 0 40px rgba(0,0,0,0.7)" });

/** Shorts thumbnail: Obsession at day 100, sweating, with a huge hook line. */
export const ObsessionThumb: React.FC = () => (
  <AbsoluteFill>
    <Scene f={950} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,0) 55%, rgba(0,0,0,0.75) 100%)" }} />
    <div style={{ position: "absolute", left: 40, right: 40, top: 1280, textAlign: "center", fontFamily, lineHeight: 0.95 }}>
      <div style={{ fontSize: 150, color: "#fffaf0", ...stroke(14) }}>HE NEVER</div>
      <div style={{ fontSize: 210, color: "#ff3a3a", ...stroke(16) }}>SLEPT</div>
    </div>
  </AbsoluteFill>
);
