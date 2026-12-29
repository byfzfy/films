import React from "react";
import { AbsoluteFill } from "remotion";
import { Scene } from "./ObsessionShort";
import { ThumbLine, ThumbPunch, ThumbShade, ThumbText } from "../../components/ThumbKit";

export type ObsThumbProps = { f: number; lines: ThumbLine[]; y: number; scale: number; ox: number; oy: number; shade: "top" | "bottom" };

/** Internal thumbnail candidates for the Obsession Short: a real film frame + outlined Bangers text. */
export const ObsessionThumbCandidate: React.FC<ObsThumbProps> = ({ f, lines, y, scale, ox, oy, shade }) => (
  <AbsoluteFill style={{ background: "#07060e" }}>
    <ThumbPunch scale={scale} ox={ox} oy={oy}>
      <Scene f={f} />
    </ThumbPunch>
    <ThumbShade dir={shade} from={shade === "top" ? 60 : 50} />
    <ThumbText lines={lines} y={y} />
  </AbsoluteFill>
);

export const obsThumbDefaults: ObsThumbProps = {
  f: 950, y: 1100, scale: 1, ox: 50, oy: 50, shade: "bottom",
  lines: [{ text: "HE NEVER", size: 150 }, { text: "SLEPT", size: 210, color: "#ff3a3a" }],
};
