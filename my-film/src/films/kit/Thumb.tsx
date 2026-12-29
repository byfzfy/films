import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { fontFamily } from "./kit";

const INK = "#0d0a16";
const txt = (px: number, color: string): React.CSSProperties => ({
  fontFamily, fontSize: px, color, lineHeight: 0.95, WebkitTextStroke: `${px * 0.1}px ${INK}`, paintOrder: "stroke fill",
  textShadow: `0 ${px * 0.07}px 0 ${INK}, 0 0 ${px * 0.4}px rgba(0,0,0,0.7)`, letterSpacing: px * 0.02,
});

/** Shorts cover, 1080x1920, three lines of text over a real frame of the film. */
export const KitThumb: React.FC<{ base: string; a: string; b: string; c: string; bColor?: string; cColor?: string }> = ({ base, a, b, c, bColor = "#ffe14a", cColor = "#9cc2ff" }) => (
  <AbsoluteFill style={{ backgroundColor: "#05040c" }}>
    <Img src={staticFile(base)} style={{ width: 1080, height: 1920, objectFit: "cover" }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(5,4,12,1) 0%, rgba(5,4,12,1) 17%, rgba(5,4,12,0) 30%)" }} />
    <div style={{ position: "absolute", top: 70, width: 1080, textAlign: "center", transform: "rotate(-3deg)" }}>
      <div style={txt(130, "#fffaf0")}>{a}</div>
      <div style={{ ...txt(190, bColor), marginTop: 4 }}>{b}</div>
      {c && <div style={{ ...txt(96, cColor), marginTop: 8 }}>{c}</div>}
    </div>
  </AbsoluteFill>
);
