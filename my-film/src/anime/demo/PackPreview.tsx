// Close-up review of any character pack: the full pose library and expressions, big, on a neutral backdrop.
import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { CharacterRig, Key } from "../character/CharacterRig";
import { usePack } from "../character/pack";

export const PREVIEW_FRAMES = 240;
const POSES: Key[] = [
  { at: 0, pose: "idle", expr: "neutral", look: [0, 0] },
  { at: 30, pose: "idle", expr: "calm", look: [-1, 0] },
  { at: 60, pose: "guard", expr: "fierce", look: [-1, 0] },
  { at: 96, pose: "windup", expr: "fierce", look: [-1, 0.3] },
  { at: 112, pose: "strike", expr: "shout", look: [-1, 0] },
  { at: 132, pose: "recoil", expr: "shock", look: [0.5, -0.5] },
  { at: 168, pose: "point", expr: "smile", look: [-1, 0] },
  { at: 204, pose: "idle", expr: "eyes_closed", look: [0, 0] },
];

export const PackPreview: React.FC<{ packId: string; closeUp?: boolean }> = ({ packId, closeUp }) => {
  const f = useCurrentFrame();
  const pack = usePack(packId);
  const label = POSES.filter((k) => k.at <= f).pop()!;
  return (
    <AbsoluteFill style={{ background: "linear-gradient(#2a2a48, #0c0b16)" }}>
      {pack && (closeUp
        ? <CharacterRig pack={pack} track={POSES} height={5200} x={540} y={5900} />
        : <CharacterRig pack={pack} track={POSES} height={1760} x={560} y={1880} />)}
      <div style={{ position: "absolute", left: 40, top: 40, font: "600 30px monospace", color: "#fff" }}>
        {pack?.name} · {label.pose} / {label.expr}
      </div>
    </AbsoluteFill>
  );
};
