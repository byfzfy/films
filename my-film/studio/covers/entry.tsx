import React from "react";
import { AbsoluteFill, Still, registerRoot } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";

/** One line of cover lettering on a transparent picture. PhotoCraft adds outline, shadow and glow (studio/covers/make.py). */
const { fontFamily } = loadFont("normal", { weights: ["400"], subsets: ["latin"] });
type P = { text: string; size: number; top: string; bottom: string; rot: number };
const Line: React.FC<P> = ({ text, size, top, bottom, rot }) => (
  <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
    <div style={{ fontFamily, fontSize: size, lineHeight: 1.15, padding: "0 .12em", whiteSpace: "nowrap", transform: `rotate(${rot}deg) skewX(-6deg)`, color: "transparent", backgroundImage: `linear-gradient(180deg, ${top} 22%, ${bottom} 82%)`, WebkitBackgroundClip: "text", backgroundClip: "text" }}>{text}</div>
  </AbsoluteFill>
);
registerRoot(() => <Still id="Line" component={Line} width={1920} height={640} defaultProps={{ text: "TEST", size: 200, top: "#ffffff", bottom: "#ffe9b8", rot: 0 }} />);
