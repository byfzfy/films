import React from "react";

/** Same skeleton as Figure.tsx, but every colour and line style comes from a "skin", so one rig can be drawn in any animation style. */
export type Skin = {
  fill: string;
  stroke?: string;
  strokeW?: number;
  limb: string;
  limbW?: number;
  limbEdge?: string;
  limbEdgeW?: number;
  glove?: string;
  gloveEdge?: string;
  shoe?: string;
  shade?: string;
  /** Extra pattern fill drawn over head and torso (hatching). */
  pattern?: string;
  ink: string;
  eyes: "dot" | "pie" | "slit";
  slit?: string;
  band: string;
  glow?: string;
  dash?: string;
};

export type SkinFigureProps = {
  x: number;
  y: number;
  scale?: number;
  sx?: number;
  sy?: number;
  armL?: number;
  armR?: number;
  brow?: number;
  mouth?: number;
  look?: number;
  lean?: number;
  legSpread?: number;
  headband?: boolean;
  kind: "ember" | "echo";
  skin: Skin;
  frame: number;
  breath?: number;
  /** Optional per-leg control for walk cycles: foot x offset (negative = foot forward) and foot lift in px. */
  legL?: number;
  legR?: number;
  liftL?: number;
  liftR?: number;
  /** 0 = eyes shut (a line), 1 = open dots. */
  eyeOpen?: number;
  /** Egg-shaped head instead of a round one. */
  egg?: boolean;
  /** Extra drawing in head space (hats, scarves, hair), drawn over the head. */
  headExtra?: React.ReactNode;
  /** Extra drawing behind the whole figure (capes, backpacks). */
  backExtra?: React.ReactNode;
  /** Extra drawing in body space, over the torso and under the head. */
  bodyExtra?: React.ReactNode;
  /** Items held at the end of an arm; drawn at the hand with `holdRot` degrees of rotation. */
  holdR?: React.ReactNode;
  holdL?: React.ReactNode;
  holdRotR?: number;
  holdRotL?: number;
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
  return { d: `M ${from[0]} ${from[1]} C ${c1[0]} ${c1[1]}, ${c2[0]} ${c2[1]}, ${to[0]} ${to[1]}`, to };
};

export const SkinFigure: React.FC<SkinFigureProps> = ({
  x,
  y,
  scale = 1,
  sx = 1,
  sy = 1,
  armL = 8,
  armR = 8,
  brow = 0,
  mouth = 0,
  look = 0,
  lean = 0,
  legSpread = 30,
  headband = false,
  kind,
  skin,
  frame,
  breath = 1,
  legL,
  legR,
  liftL = 0,
  liftR = 0,
  eyeOpen = 1,
  egg = false,
  headExtra,
  backExtra,
  bodyExtra,
  holdR,
  holdL,
  holdRotR = 0,
  holdRotL = 0,
}) => {
  const echo = kind === "echo";
  const b = Math.sin(frame * 0.12 * breath) * 3;
  const torsoBreath = 1 + Math.sin(frame * 0.12 * breath) * 0.018;
  const shoulderL: V2 = [-34, -205 + b * 0.5];
  const shoulderR: V2 = [34, -205 + b * 0.5];
  const aL = noodle(shoulderL, armL, 160, -1, frame, 0);
  const aR = noodle(shoulderR, armR, 160, 1, frame, 2);
  const sl = legL ?? legSpread;
  const sr = legR ?? legSpread;
  const legPathL = `M -16 -125 C ${-sl - 6} -90, ${-sl + 8} ${-40 - liftL / 2}, ${-sl} ${-liftL}`;
  const legPathR = `M 16 -125 C ${sr + 6} -90, ${sr - 8} ${-40 - liftR / 2}, ${sr} ${-liftR}`;
  const limbW = skin.limbW ?? 17;

  const limb = (d: string, key: string, w = limbW) => (
    <g key={key}>
      {skin.limbEdge && <path d={d} fill="none" stroke={skin.limbEdge} strokeWidth={w + (skin.limbEdgeW ?? 8)} strokeLinecap="round" strokeDasharray={skin.dash} />}
      <path d={d} fill="none" stroke={skin.limb} strokeWidth={w} strokeLinecap="round" />
    </g>
  );

  const lookOff = look * 8;
  const browY = -308;
  const innerDy = -brow * 16;

  return (
    <g
      transform={`translate(${x} ${y}) rotate(${lean}) scale(${scale * sx} ${scale * sy})`}
      style={skin.glow ? { filter: `drop-shadow(0 0 12px ${skin.glow}) drop-shadow(0 0 34px ${skin.glow}88)` } : undefined}
    >
      {backExtra}
      {limb(legPathL, "ll", 20)}
      {limb(legPathR, "lr", 20)}
      {skin.shoe && (
        <g fill={skin.shoe}>
          <ellipse cx={-sl - 8} cy={-6 - liftL} rx={32} ry={14} />
          <ellipse cx={sr + 8} cy={-6 - liftR} rx={32} ry={14} />
        </g>
      )}
      {limb(aL.d, "al")}
      {limb(aR.d, "ar")}
      {holdL && <g transform={`translate(${aL.to[0]} ${aL.to[1]}) rotate(${holdRotL})`}>{holdL}</g>}
      {holdR && <g transform={`translate(${aR.to[0]} ${aR.to[1]}) rotate(${holdRotR})`}>{holdR}</g>}
      {skin.glove && (
        <g fill={skin.glove} stroke={skin.gloveEdge} strokeWidth={5}>
          <circle cx={aL.to[0]} cy={aL.to[1]} r={22} />
          <circle cx={aR.to[0]} cy={aR.to[1]} r={22} />
        </g>
      )}

      <ellipse cx={0} cy={-168 + b * 0.4} rx={44} ry={56 * torsoBreath} fill={skin.fill} stroke={skin.stroke ?? "none"} strokeWidth={skin.strokeW ?? 0} strokeDasharray={skin.dash} />
      {skin.pattern && <ellipse cx={0} cy={-168 + b * 0.4} rx={44} ry={56 * torsoBreath} fill={skin.pattern} />}
      {skin.shade && <ellipse cx={14} cy={-150} rx={26} ry={40} fill={skin.shade} opacity={0.35} />}
      {bodyExtra}

      <g transform={`translate(0 ${b})`}>
        {egg ? (
          <ellipse cx={0} cy={-304} rx={70} ry={86} fill={skin.fill} stroke={skin.stroke ?? "none"} strokeWidth={skin.strokeW ?? 0} />
        ) : (
          <circle cx={0} cy={-300} r={78} fill={skin.fill} stroke={skin.stroke ?? "none"} strokeWidth={skin.strokeW ?? 0} strokeDasharray={skin.dash} />
        )}
        {skin.pattern && <circle cx={0} cy={-300} r={78} fill={skin.pattern} />}
        {skin.shade && <path d="M 30 -362 A 78 78 0 0 1 30 -240 A 62 62 0 0 0 30 -362 Z" fill={skin.shade} opacity={0.3} />}

        {headband && (
          <g fill="none" stroke={skin.band} strokeLinecap="round">
            <path d="M 60 -347 C 110 -340, 140 -318, 175 -330" strokeWidth={11} transform={`rotate(${Math.sin(frame * 0.2) * 4} 60 -347)`} />
            <path d="M 62 -343 C 105 -325, 135 -300, 170 -300" strokeWidth={9} transform={`rotate(${Math.sin(frame * 0.2 + 1) * 5} 62 -343)`} />
            <path d="M -66 -343 Q 0 -366 66 -343" strokeWidth={16} />
          </g>
        )}

        {echo ? (
          <g stroke={skin.slit ?? skin.stroke} strokeWidth={7} strokeLinecap="round">
            <line x1={-42} y1={-290} x2={-14} y2={-286} />
            <line x1={42} y1={-290} x2={14} y2={-286} />
          </g>
        ) : (
          <g>
            {skin.eyes === "pie" ? (
              <g>
                {[-26, 26].map((ex) => (
                  <g key={ex} transform={`translate(${ex + lookOff} -286)`}>
                    <ellipse rx={13} ry={18} fill={skin.ink} />
                    <path d="M 0 0 L 13 -4 L 13 -12 Z" fill={skin.fill} />
                  </g>
                ))}
              </g>
            ) : (
              <g fill={skin.ink}>
                {eyeOpen > 0.3 ? (
                  <>
                    <ellipse cx={-26 + lookOff} cy={-284} rx={6.5} ry={6.5 * eyeOpen} />
                    <ellipse cx={26 + lookOff} cy={-284} rx={6.5} ry={6.5 * eyeOpen} />
                  </>
                ) : (
                  <>
                    <rect x={-33 + lookOff} y={-286} width={14} height={4} />
                    <rect x={19 + lookOff} y={-286} width={14} height={4} />
                  </>
                )}
              </g>
            )}
            <g stroke={skin.ink} strokeWidth={6} strokeLinecap="round" fill="none">
              <line x1={-44 + lookOff} y1={browY} x2={-12 + lookOff} y2={browY + innerDy} />
              <line x1={44 + lookOff} y1={browY} x2={12 + lookOff} y2={browY + innerDy} />
              <path d={`M ${-18 + lookOff} -256 Q ${lookOff} ${-256 + mouth * 16} ${18 + lookOff} -256`} strokeWidth={5} />
            </g>
          </g>
        )}
        {headExtra}
      </g>
    </g>
  );
};
