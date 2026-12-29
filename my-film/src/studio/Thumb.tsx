import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { fontFamily } from "./Captions";

/** Cover of a video: one picture, at most two short text blocks. Works at 1080x1920 and 1280x720; everything stays editable here.
 *  text: [words, colour, size, x, y, rotate] in pixels, x = middle of the words. ring and arrow point at one thing. */
export type ThumbProps = { base: string; text: [string, string, number, number, number, number][]; ring?: [number, number, number]; arrow?: [number, number, number, number]; shade?: "top" | "bottom" | "both" | "left"; zoom?: number; dx?: number; dy?: number };
export const Thumb: React.FC<ThumbProps> = ({ base, text, ring, arrow, shade = "top", zoom = 1, dx = 0, dy = 0 }) => {
  const g = "rgba(9,6,24,.78)", z = "rgba(9,6,24,0)";
  const bg = { top: `linear-gradient(180deg, ${g} 0%, ${z} 36%)`, bottom: `linear-gradient(0deg, ${g} 0%, ${z} 40%)`, both: `linear-gradient(180deg, ${g} 0%, ${z} 30%, ${z} 66%, ${g} 100%)`, left: `linear-gradient(90deg, ${g} 0%, ${z} 58%)` }[shade];
  const a = arrow && Math.atan2(arrow[3] - arrow[1], arrow[2] - arrow[0]);
  return (
    <AbsoluteFill style={{ background: "#0b0814" }}>
      <Img src={staticFile(base)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `translate(${dx}px, ${dy}px) scale(${zoom})`, filter: "saturate(1.18) contrast(1.06) brightness(1.04)" }} />
      <AbsoluteFill style={{ background: bg }} />
      <svg style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }}>
        {ring && <><circle cx={ring[0]} cy={ring[1]} r={ring[2]} fill="none" stroke="#17121f" strokeWidth={26} /><circle cx={ring[0]} cy={ring[1]} r={ring[2]} fill="none" stroke="#ffe14a" strokeWidth={14} /></>}
        {arrow && a !== undefined && [["#17121f", 46], ["#ffe14a", 26]].map(([c, w]) => <g key={c as string} stroke={c as string} strokeWidth={w as number} strokeLinecap="round" strokeLinejoin="round" fill="none"><path d={`M ${arrow[0]} ${arrow[1]} L ${arrow[2]} ${arrow[3]} M ${arrow[2] - 80 * Math.cos(a - 0.62)} ${arrow[3] - 80 * Math.sin(a - 0.62)} L ${arrow[2]} ${arrow[3]} L ${arrow[2] - 80 * Math.cos(a + 0.62)} ${arrow[3] - 80 * Math.sin(a + 0.62)}`} /></g>)}
      </svg>
      {text.map(([s, c, z2, x, y, r], i) => <div key={i} style={{ position: "absolute", left: x, top: y, transform: `translate(-50%, -50%) rotate(${r}deg)`, whiteSpace: "nowrap", fontFamily, fontSize: z2, lineHeight: 1, color: c, WebkitTextStroke: `${z2 * 0.15}px #17121f`, paintOrder: "stroke fill", filter: "drop-shadow(0 10px 0 rgba(0,0,0,.45))" }}>{s}</div>)}
    </AbsoluteFill>
  );
};
