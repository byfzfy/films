// Character staging for the duel Short: who appears in which shot, where, how big, and what they perform,
// cued on the beat map. The PACK is swappable: today both roles use the pipeline test model as a STAND-IN
// (the cast is not approved). When approved packs exist, set BLUE_PACK / RED_PACK and nothing else changes.
import React from "react";
import { useCurrentFrame } from "remotion";
import { CharacterRig, Key } from "../../anime/character/CharacterRig";
import { usePack } from "../../anime/character/pack";

export const BLUE_PACK = "test-a";
export const RED_PACK = "test-a";
export const STAND_IN = BLUE_PACK === "test-a" || RED_PACK === "test-a";

type Stage = { from: number; to: number; who: "blue" | "red"; x: number; y: number; h: number; flip?: boolean; track: Key[]; vel?: (f: number) => number };
// beat grid: 130 BPM at 24 fps = 11.08 frames per beat; bars at 44, 89, 133, 177, 222, 266, 310, 354, 399, 443, 487, 532, 576...
export const STAGING: Stage[] = [
  // 2: low hero shot of RED in the crater; settles into guard on the bar's beats
  { from: 44, to: 88, who: "red", x: 560, y: 1640, h: 1250, flip: true, track: [
    { at: 44, pose: "idle", expr: "calm", look: [0.4, -0.3] }, { at: 66, pose: "guard", expr: "fierce", look: [1, 0] }] },
  // 3: CU of RED's face: the grin spreads
  { from: 89, to: 132, who: "red", x: 520, y: 5250, h: 5200, flip: true, track: [
    { at: 89, pose: "idle", expr: "fierce", look: [0.6, 0] }, { at: 111, pose: "idle", expr: "smile", look: [1, 0] }] },
  // 5: BLUE's palm out stops the slash; shatter on 199
  { from: 177, to: 222, who: "blue", x: 600, y: 2650, h: 2500, track: [
    { at: 177, pose: "guard", expr: "fierce", look: [-1, 0] }, { at: 188, pose: "point", expr: "fierce", look: [-1, 0] }, { at: 199, pose: "point", expr: "shout", look: [-1, 0] }] },
  // 6-7: BLUE close-up, eyes closed through the breakdown, breathing, hair stirring in the stilled rain
  { from: 223, to: 353, who: "blue", x: 560, y: 5150, h: 5200, track: [
    { at: 223, pose: "idle", expr: "eyes_closed", look: [0, 0] }] },
  // 8: the eyes open on the downbeat 354
  { from: 354, to: 392, who: "blue", x: 560, y: 6900, h: 7000, track: [
    { at: 354, pose: "idle", expr: "shock", look: [0, 0] }, { at: 365, pose: "idle", expr: "fierce", look: [-0.6, 0] }] },
  // 11: montage, one cut per beat (487 / 498 / 509 / 520): alternate strikes
  { from: 487, to: 497, who: "blue", x: 640, y: 1950, h: 1800, track: [{ at: 487, pose: "windup", expr: "fierce" }, { at: 489, pose: "strike", expr: "shout", look: [-1, 0] }], vel: () => -8 },
  { from: 498, to: 508, who: "red", x: 440, y: 1950, h: 1800, flip: true, track: [{ at: 498, pose: "windup", expr: "fierce" }, { at: 500, pose: "strike", expr: "shout", look: [1, 0] }], vel: () => 8 },
  { from: 509, to: 519, who: "blue", x: 600, y: 1950, h: 1800, track: [{ at: 509, pose: "recoil", expr: "shock" }, { at: 512, pose: "guard", expr: "fierce", look: [-1, 0] }] },
  { from: 520, to: 531, who: "red", x: 480, y: 1950, h: 1800, flip: true, track: [{ at: 520, pose: "windup", expr: "fierce" }, { at: 522, pose: "strike", expr: "shout", look: [1, 0] }], vel: () => 8 },
  // 12: BLUE raises a hand, the twin orbs orbit it; dims into the gap
  { from: 532, to: 575, who: "blue", x: 620, y: 3000, h: 2900, track: [
    { at: 532, pose: "guard", expr: "calm", look: [0, -0.3] }, { at: 543, pose: "point", expr: "fierce", look: [-1, -0.2] }] },
];

const TINT = { blue: "rgba(70,140,255,0.07)", red: "rgba(255,50,60,0.07)" };

export const CharacterLayer: React.FC = () => {
  const f = useCurrentFrame();
  const blue = usePack(BLUE_PACK);
  const red = usePack(RED_PACK);
  const s = STAGING.find((st) => f >= st.from && f <= st.to);
  if (!s) return null;
  const pack = s.who === "blue" ? blue : red;
  if (!pack) return null;
  return <CharacterRig pack={pack} track={s.track} height={s.h} x={s.x} y={s.y} flip={s.flip} tint={TINT[s.who]} velocity={s.vel?.(f) ?? 0} inst={`${s.who}${s.from}`} />;
};

export const StandInTag: React.FC = () =>
  STAND_IN ? (
    <div style={{ position: "absolute", top: 90, left: 0, right: 0, textAlign: "center", font: "600 24px monospace", letterSpacing: 2, color: "rgba(255,255,255,0.8)" }}>
      STAND-IN MODEL · CAST PENDING APPROVAL
    </div>
  ) : null;
