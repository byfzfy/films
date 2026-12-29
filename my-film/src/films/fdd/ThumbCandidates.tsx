import React from "react";
import { AbsoluteFill } from "remotion";
import { Scene } from "./FddShort";
import { ThumbLine, ThumbPunch, ThumbShade, ThumbText } from "../../components/ThumbKit";

export type FddThumbProps = { f: number; lines: ThumbLine[]; y: number; scale: number; ox: number; oy: number; shade: "top" | "bottom" };

/** Internal thumbnail candidates for the FDD Short: a real film frame (no overlays) + outlined Bangers text. */
export const FddThumbCandidate: React.FC<FddThumbProps> = ({ f, lines, y, scale, ox, oy, shade }) => (
  <AbsoluteFill style={{ background: "#07060e" }}>
    <ThumbPunch scale={scale} ox={ox} oy={oy}>
      <Scene f={f} clean />
    </ThumbPunch>
    <ThumbShade dir={shade} from={shade === "top" ? 60 : 50} />
    <ThumbText lines={lines} y={y} />
  </AbsoluteFill>
);

export const fddThumbDefaults: FddThumbProps = {
  f: 1640, y: 110, scale: 1, ox: 50, oy: 50, shade: "top",
  lines: [{ text: "WHO FINISHED", size: 120 }, { text: "100/100?", size: 190, color: "#ffe14a" }],
};
