import React from "react";
import { COLORS } from "./theme";

export type FigureProps = {
  /** Position of the feet. */
  x: number;
  y: number;
  scale?: number;
  /** Squash and stretch, applied around the feet. */
  sx?: number;
  sy?: number;
  /** Arm angles in degrees: 0 hangs down, 90 sticks out sideways, 180 points up. */
  armL?: number;
  armR?: number;
  /** Eyebrows: -1 angry, 0 neutral, +1 sad/worried. */
  brow?: number;
  browLift?: number;
  /** Mouth: -1 frown, 0 flat, +1 smile. */
  mouth?: number;
  /** Where he looks, -1 (left) to 1 (right). */
  look?: number;
  /** Tilt around the feet in degrees. */
  lean?: number;
  legSpread?: number;
  headband?: boolean;
  /** "ember" is the hero. "echo" is the black shadow with the glowing outline. */
  variant?: "ember" | "echo";
  frame: number;
  breath?: number;
};

type V2 = [number, number];

const noodle = (from: V2, angleDeg: number, len: number, side: 1 | -1, frame: number, phase: number) => {
  const a = (angleDeg * Math.PI) / 180;
  const dir: V2 = [side * Math.sin(a), Math.cos(a)];
  const perp: V2 = [-dir[1], dir[0]];
  const w = 16 * Math.sin(frame * 0.11 + phase) + 12;
  const c1: V2 = [from[0] + dir[0] * len * 0.33 + perp[0] * w, from[1] + dir[1] * len * 0.33 + perp[1] * w];
  const c2: V2 = [from[0] + dir[0] * len * 0.66 - perp[0] * w, from[1] + dir[1] * len * 0.66 - perp[1] * w];
  const to: V2 = [from[0] + dir[0] * len, from[1] + dir[1] * len];
  return `M ${from[0]} ${from[1]} C ${c1[0]} ${c1[1]}, ${c2[0]} ${c2[1]}, ${to[0]} ${to[1]}`;
};

export const Figure: React.FC<FigureProps> = ({
  x,
  y,
  scale = 1,
  sx = 1,
  sy = 1,
  armL = 8,
  armR = 8,
  brow = 0,
  browLift = 0,
  mouth = 0,
  look = 0,
  lean = 0,
  legSpread = 30,
  headband = false,
  variant = "ember",
  frame,
  breath = 1,
}) => {
  const echo = variant === "echo";
  const fill = echo ? "#000" : COLORS.ember;
  const ink = COLORS.emberFeature;
  const b = Math.sin(frame * 0.12 * breath) * 3;
  const torsoBreath = 1 + Math.sin(frame * 0.12 * breath) * 0.018;

  const shoulderL: V2 = [-34, -205 + b * 0.5];
  const shoulderR: V2 = [34, -205 + b * 0.5];
  const armPathL = noodle(shoulderL, armL, 160, -1, frame, 0);
  const armPathR = noodle(shoulderR, armR, 160, 1, frame, 2);
  const hipL: V2 = [-16, -125];
  const hipR: V2 = [16, -125];
  const legPathL = `M ${hipL[0]} ${hipL[1]} C ${-legSpread - 6} -90, ${-legSpread + 8} -40, ${-legSpread} 0`;
  const legPathR = `M ${hipR[0]} ${hipR[1]} C ${legSpread + 6} -90, ${legSpread - 8} -40, ${legSpread} 0`;

  const limb = (d: string, width: number, key: string) =>
    echo ? (
      <g key={key}>
        <path d={d} fill="none" stroke={COLORS.accent} strokeWidth={width + 9} strokeLinecap="round" />
        <path d={d} fill="none" stroke="#000" strokeWidth={width} strokeLinecap="round" />
      </g>
    ) : (
      <path key={key} d={d} fill="none" stroke={fill} strokeWidth={width} strokeLinecap="round" />
    );

  const lookOff = look * 8;
  const browY = -308 - browLift;
  const innerDy = -brow * 16;

  return (
    <g
      transform={`translate(${x} ${y}) rotate(${lean}) scale(${scale * sx} ${scale * sy})`}
      style={echo ? { filter: `drop-shadow(0 0 14px ${COLORS.accent}) drop-shadow(0 0 40px ${COLORS.accent}88)` } : undefined}
    >
      {limb(legPathL, 20, "ll")}
      {limb(legPathR, 20, "lr")}
      {limb(armPathL, 17, "al")}
      {limb(armPathR, 17, "ar")}

      {/* torso */}
      <ellipse
        cx={0}
        cy={-168 + b * 0.4}
        rx={44}
        ry={56 * torsoBreath}
        fill={fill}
        stroke={echo ? COLORS.accent : "none"}
        strokeWidth={echo ? 5 : 0}
      />
      {!echo && <ellipse cx={14} cy={-150} rx={26} ry={40} fill={COLORS.emberShade} opacity={0.35} />}

      {/* head: big and round, sitting right on the body, no neck */}
      <g transform={`translate(0 ${b})`}>
        <circle cx={0} cy={-300} r={78} fill={fill} stroke={echo ? COLORS.accent : "none"} strokeWidth={echo ? 5 : 0} />
        {!echo && <path d="M 30 -362 A 78 78 0 0 1 30 -240 A 62 62 0 0 0 30 -362 Z" fill={COLORS.emberShade} opacity={0.3} />}

        {headband && (
          <g>
            <path d="M 60 -347 C 110 -340, 140 -318, 175 -330" fill="none" stroke={COLORS.band} strokeWidth={11} strokeLinecap="round" transform={`rotate(${Math.sin(frame * 0.2) * 4} 60 -347)`} />
            <path d="M 62 -343 C 105 -325, 135 -300, 170 -300" fill="none" stroke={COLORS.band} strokeWidth={9} strokeLinecap="round" transform={`rotate(${Math.sin(frame * 0.2 + 1) * 5} 62 -343)`} />
            <path d="M -66 -343 Q 0 -366 66 -343" fill="none" stroke={COLORS.band} strokeWidth={16} strokeLinecap="round" />
          </g>
        )}

        {echo ? (
          <g stroke={COLORS.accent} strokeWidth={7} strokeLinecap="round">
            <line x1={-42} y1={-290} x2={-14} y2={-286} />
            <line x1={42} y1={-290} x2={14} y2={-286} />
          </g>
        ) : (
          <g>
            <circle cx={-26 + lookOff} cy={-284} r={6.5} fill={ink} />
            <circle cx={26 + lookOff} cy={-284} r={6.5} fill={ink} />
            <g stroke={ink} strokeWidth={6} strokeLinecap="round" fill="none">
              <line x1={-44 + lookOff} y1={browY} x2={-12 + lookOff} y2={browY + innerDy} />
              <line x1={44 + lookOff} y1={browY} x2={12 + lookOff} y2={browY + innerDy} />
              <path d={`M ${-18 + lookOff} -256 Q ${lookOff} ${-256 + mouth * 16} ${18 + lookOff} -256`} strokeWidth={5} />
            </g>
          </g>
        )}
      </g>
    </g>
  );
};
