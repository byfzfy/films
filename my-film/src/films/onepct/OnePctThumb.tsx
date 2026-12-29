import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";

const { fontFamily } = loadFont();
const t = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px #0d0a16`, paintOrder: "stroke fill", lineHeight: 0.95, textShadow: "0 9px 0 rgba(0,0,0,0.5)" });

/** 1280x720: one picture, one number. The kid is tiny, the bus is huge, the reason is "+1% a day". */
export const OnePctThumb: React.FC = () => (
  <AbsoluteFill style={{ background: "#7fc4ee" }}>
    <Img src={staticFile("life/onepct-thumb.png")} style={{ width: 1280, height: 720, filter: "saturate(1.18) contrast(1.06)" }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 52% 70% at 12% 88%, rgba(10,14,50,0.72) 0%, rgba(10,14,50,0) 100%)" }} />
    <div style={{ position: "absolute", left: 40, bottom: 26, transform: "rotate(-3deg)" }}>
      <div style={{ ...t(30), fontSize: 236, color: "#ffe14a" }}>+1%</div>
      <div style={{ ...t(22), fontSize: 124, color: "#ffffff" }}>EVERY DAY</div>
    </div>
  </AbsoluteFill>
);
