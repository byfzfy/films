import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";

const { fontFamily } = loadFont();
const t = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px #0d0a16`, paintOrder: "stroke fill", lineHeight: 0.98, textShadow: "0 10px 0 rgba(0,0,0,0.5)", textAlign: "center" });
export type CoverProps = { base: string; scale?: number; x?: number; y?: number; top?: [string, string, number][]; bottom?: [string, string, number][]; topY?: number; bottomY?: number };

/** Short cover, any picture plus two text blocks. A line is [text, colour, size]. */
export const Cover: React.FC<CoverProps> = ({ base, scale = 1, x = 0, y = 0, top = [], bottom = [], topY = 90, bottomY = 1400 }) => (
  <AbsoluteFill style={{ background: "#140c1c" }}>
    <Img src={staticFile(base)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `translate(${x}px, ${y}px) scale(${scale})`, filter: "saturate(1.15) contrast(1.05)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(10,8,34,0.6) 0%, rgba(10,8,34,0) 34%, rgba(10,8,34,0) 64%, rgba(10,8,34,0.6) 100%)" }} />
    {[[top, topY], [bottom, bottomY]].map(([list, yy], k) => (
      <div key={k} style={{ position: "absolute", top: yy as number, width: "100%" }}>
        {(list as [string, string, number][]).map(([s, c, z], i) => <div key={i} style={{ ...t(z * 0.15), fontSize: z, color: c }}>{s}</div>)}
      </div>
    ))}
  </AbsoluteFill>
);
