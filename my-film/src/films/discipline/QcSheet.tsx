import React from "react";
import { AbsoluteFill, Freeze, getInputProps } from "remotion";
import { DisciplineShort } from "./DisciplineShort";

// Internal QC contact sheet: 4 x 3 frames at quarter size. Frames come from --props.
export const QcSheet: React.FC = () => {
  const { frames } = getInputProps() as { frames?: number[] };
  const list = frames ?? [0];
  return (
    <AbsoluteFill style={{ backgroundColor: "#222" }}>
      {list.slice(0, 12).map((fr, i) => (
        <div key={i} style={{ position: "absolute", left: (i % 4) * 270, top: Math.floor(i / 4) * 490, width: 270, height: 480, overflow: "hidden" }}>
          <div style={{ width: 1080, height: 1920, transform: "scale(0.25)", transformOrigin: "0 0" }}>
            <Freeze frame={fr}>
              <DisciplineShort />
            </Freeze>
          </div>
          <div style={{ position: "absolute", left: 4, top: 4, color: "#ff0", font: "bold 20px monospace", background: "#000a" }}>{fr}</div>
        </div>
      ))}
    </AbsoluteFill>
  );
};
