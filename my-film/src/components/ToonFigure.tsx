import React from "react";

/**
 * Clothed cartoon character rig (same coordinates and pose props as SkinFigure: feet at y 0, head centre at y -300).
 * Hoodie / coat torso, sleeves, hands, pants, shoes, hair, ears, eyes with whites, open-mouth expressions.
 */
export type Outfit = {
  skin: string;
  skinShade: string;
  top: string; // hoodie / coat colour
  topShade: string;
  topTrim?: string; // cuffs, drawstrings, zipper
  pants: string;
  shoe: string;
  sole?: string;
  hair?: "spiky" | "pigtails" | "none";
  hairColor?: string;
  bow?: string;
  hood?: "down" | "up";
  coat?: boolean; // longer raincoat with buttons
  ink: string;
  outline: string;
  outlineW?: number;
  bandage?: boolean;
  shadow?: boolean; // Echo: no face details except slit eyes
  slit?: string;
  glow?: string;
};

export type ToonFigureProps = {
  x: number;
  y: number;
  outfit: Outfit;
  frame: number;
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
  breath?: number;
  legL?: number;
  legR?: number;
  liftL?: number;
  liftR?: number;
  eyeOpen?: number;
  blush?: number;
};

type V2 = [number, number];

const noodle = (from: V2, angleDeg: number, len: number, side: 1 | -1, frame: number, phase: number) => {
  const a = (angleDeg * Math.PI) / 180;
  const dir: V2 = [side * Math.sin(a), Math.cos(a)];
  const perp: V2 = [-dir[1], dir[0]];
  const w = 10 * Math.sin(frame * 0.11 + phase) + 8;
  const c1: V2 = [from[0] + dir[0] * len * 0.33 + perp[0] * w, from[1] + dir[1] * len * 0.33 + perp[1] * w];
  const c2: V2 = [from[0] + dir[0] * len * 0.66 - perp[0] * w, from[1] + dir[1] * len * 0.66 - perp[1] * w];
  const to: V2 = [from[0] + dir[0] * len, from[1] + dir[1] * len];
  // point at 82% for the cuff
  const t = 0.82;
  const mt = 1 - t;
  const cuff: V2 = [
    mt * mt * mt * from[0] + 3 * mt * mt * t * c1[0] + 3 * mt * t * t * c2[0] + t * t * t * to[0],
    mt * mt * mt * from[1] + 3 * mt * mt * t * c1[1] + 3 * mt * t * t * c2[1] + t * t * t * to[1],
  ];
  return { d: `M ${from[0]} ${from[1]} C ${c1[0]} ${c1[1]}, ${c2[0]} ${c2[1]}, ${to[0]} ${to[1]}`, to, cuff };
};

export const ToonFigure: React.FC<ToonFigureProps> = ({
  x,
  y,
  outfit: o,
  frame,
  scale = 1,
  sx = 1,
  sy = 1,
  armL = 8,
  armR = 8,
  brow = 0,
  mouth = 0,
  look = 0,
  lean = 0,
  legSpread = 26,
  breath = 1,
  legL,
  legR,
  liftL = 0,
  liftR = 0,
  eyeOpen = 1,
  blush = 0,
}) => {
  const ow = o.outlineW ?? 7;
  const ink = o.outline;
  const b = Math.sin(frame * 0.12 * breath) * 3;
  const shoulderL: V2 = [-38, -206 + b * 0.5];
  const shoulderR: V2 = [38, -206 + b * 0.5];
  const aL = noodle(shoulderL, armL, 150, -1, frame, 0);
  const aR = noodle(shoulderR, armR, 150, 1, frame, 2);
  const sl = legL ?? legSpread;
  const sr = legR ?? legSpread;
  const legPathL = `M -20 -122 C ${-sl - 6} -88, ${-sl + 6} ${-40 - liftL / 2}, ${-sl} ${-14 - liftL}`;
  const legPathR = `M 20 -122 C ${sr + 6} -88, ${sr - 6} ${-40 - liftR / 2}, ${sr} ${-14 - liftR}`;

  const tube = (d: string, color: string, w: number, key: string) => (
    <g key={key}>
      <path d={d} fill="none" stroke={ink} strokeWidth={w + ow * 2} strokeLinecap="round" />
      <path d={d} fill="none" stroke={color} strokeWidth={w} strokeLinecap="round" />
    </g>
  );
  const shoe = (fx: number, lift: number, key: string) => (
    <g key={key} transform={`translate(${fx} ${-lift})`}>
      <path d="M -22 -16 C -24 -34, 6 -34, 14 -22 C 30 -20, 40 -12, 38 0 L -24 0 Z" fill={o.shoe} stroke={ink} strokeWidth={ow - 1} strokeLinejoin="round" />
      {o.sole && <rect x={-24} y={-7} width={62} height={7} rx={3} fill={o.sole} />}
    </g>
  );
  const hand = (p: V2, key: string) => o.shadow ? <circle key={key} cx={p[0]} cy={p[1]} r={15} fill={o.top} /> : <circle key={key} cx={p[0]} cy={p[1]} r={17} fill={o.skin} stroke={ink} strokeWidth={ow - 1} />;
  const cuff = (p: V2, key: string) => o.shadow ? null : <circle key={key} cx={p[0]} cy={p[1]} r={15} fill={o.topTrim ?? o.topShade} stroke={ink} strokeWidth={ow - 2} />;

  // torso: hoodie or coat
  const torsoTop = -222 + b * 0.4;
  const hem = o.coat ? -82 : -112;
  const torso = `M -46 ${torsoTop + 8} Q 0 ${torsoTop - 8} 46 ${torsoTop + 8} Q 62 ${torsoTop + 50} 58 ${hem} Q 0 ${hem + 12} -58 ${hem} Q -62 ${torsoTop + 50} -46 ${torsoTop + 8} Z`;

  const lookOff = look * 9;
  const innerDy = -brow * 15;
  const openMouth = mouth < -0.45;
  const grin = mouth > 0.7;

  const face = o.shadow ? (
    <g stroke={o.slit ?? "#efe6ff"} strokeWidth={8} strokeLinecap="round">
      <line x1={-44} y1={-290} x2={-14} y2={-284} />
      <line x1={44} y1={-290} x2={14} y2={-284} />
    </g>
  ) : (
    <g>
      {/* eyes with whites */}
      {[-27, 27].map((ex) => (
        <g key={ex}>
          <ellipse cx={ex + lookOff * 0.4} cy={-286} rx={14} ry={17 * Math.max(0.15, eyeOpen)} fill="#ffffff" stroke={ink} strokeWidth={4} />
          {eyeOpen > 0.3 && <circle cx={ex + lookOff} cy={-284 + (brow > 0.6 ? -2 : 0)} r={7.5} fill={o.ink} />}
          {eyeOpen > 0.3 && <circle cx={ex + lookOff + 3} cy={-288} r={2.4} fill="#ffffff" />}
        </g>
      ))}
      {/* brows */}
      <g stroke={o.ink} strokeWidth={7} strokeLinecap="round" fill="none">
        <line x1={-46 + lookOff * 0.4} y1={-314} x2={-14 + lookOff * 0.4} y2={-314 + innerDy} />
        <line x1={46 + lookOff * 0.4} y1={-314} x2={14 + lookOff * 0.4} y2={-314 + innerDy} />
      </g>
      {/* mouth */}
      {openMouth ? (
        <ellipse cx={lookOff * 0.5} cy={-250} rx={13} ry={10 + (-mouth - 0.45) * 14} fill="#5a1a22" stroke={o.ink} strokeWidth={4} />
      ) : grin ? (
        <g>
          <path d={`M ${-22 + lookOff * 0.5} -258 Q ${lookOff * 0.5} -228 ${22 + lookOff * 0.5} -258 Z`} fill="#5a1a22" stroke={o.ink} strokeWidth={4} strokeLinejoin="round" />
          <path d={`M ${-17 + lookOff * 0.5} -256 L ${17 + lookOff * 0.5} -256 L ${13 + lookOff * 0.5} -250 L ${-13 + lookOff * 0.5} -250 Z`} fill="#ffffff" />
        </g>
      ) : (
        <path d={`M ${-18 + lookOff * 0.5} -254 Q ${lookOff * 0.5} ${-254 + mouth * 16} ${18 + lookOff * 0.5} -254`} fill="none" stroke={o.ink} strokeWidth={5} strokeLinecap="round" />
      )}
      {blush > 0 && (
        <g fill="#ff7a7a" opacity={0.45 * blush}>
          <ellipse cx={-46} cy={-262} rx={12} ry={7} />
          <ellipse cx={46} cy={-262} rx={12} ry={7} />
        </g>
      )}
    </g>
  );

  return (
    <g transform={`translate(${x} ${y}) rotate(${lean}) scale(${scale * sx} ${scale * sy})`} style={o.glow ? { filter: o.shadow ? `drop-shadow(0 0 2px ${o.glow}) drop-shadow(0 0 2px ${o.glow}) drop-shadow(0 0 3px ${o.glow}) drop-shadow(0 0 16px ${o.glow}) drop-shadow(0 0 40px ${o.glow}88)` : `drop-shadow(0 0 12px ${o.glow}) drop-shadow(0 0 34px ${o.glow}88)` } : undefined}>
      {/* legs + shoes */}
      {tube(legPathL, o.pants, 26, "ll")}
      {tube(legPathR, o.pants, 26, "lr")}
      {shoe(-sl, liftL, "sl")}
      {shoe(sr, liftR, "sr")}

      {/* back arm (left) behind the body */}
      {tube(aL.d, o.top, 24, "al")}
      {cuff(aL.cuff, "cl")}
      {hand(aL.to, "hl")}

      {/* hood behind the head when down */}
      {o.hood !== "up" && <path d={`M -54 ${torsoTop + 6} Q -70 ${torsoTop - 40} -30 ${torsoTop - 34} L 30 ${torsoTop - 34} Q 70 ${torsoTop - 40} 54 ${torsoTop + 6} Z`} fill={o.topShade} stroke={ink} strokeWidth={ow} strokeLinejoin="round" />}

      {/* torso */}
      <path d={torso} fill={o.top} stroke={ink} strokeWidth={ow} strokeLinejoin="round" />
      <path d={`M 18 ${torsoTop + 14} Q 52 ${torsoTop + 50} 46 ${hem - 6} Q 30 ${hem + 4} 20 ${hem + 2} Z`} fill={o.topShade} opacity={0.55} />
      {o.coat ? (
        <g>
          <line x1={0} y1={torsoTop + 4} x2={0} y2={hem + 8} stroke={ink} strokeWidth={4} />
          {[0, 1, 2].map((i) => (
            <circle key={i} cx={-12} cy={torsoTop + 40 + i * 34} r={6} fill={o.topTrim ?? "#fff"} stroke={ink} strokeWidth={3} />
          ))}
        </g>
      ) : o.shadow ? null : (
        <g>
          {/* kangaroo pocket + drawstrings */}
          <path d={`M -34 ${hem - 4} L -26 ${hem - 44} L 26 ${hem - 44} L 34 ${hem - 4}`} fill={o.topShade} stroke={ink} strokeWidth={4} strokeLinejoin="round" opacity={0.9} />
          {o.hood !== "up" && (
            <g stroke={o.topTrim ?? "#eee"} strokeWidth={5} strokeLinecap="round">
              <line x1={-12} y1={torsoTop + 6} x2={-14} y2={torsoTop + 46 + Math.sin(frame * 0.2) * 3} />
              <line x1={12} y1={torsoTop + 6} x2={14} y2={torsoTop + 46 + Math.sin(frame * 0.2 + 1) * 3} />
            </g>
          )}
        </g>
      )}

      {/* front arm (right) */}
      {tube(aR.d, o.top, 24, "ar")}
      {cuff(aR.cuff, "cr")}
      {hand(aR.to, "hr")}

      {/* head */}
      <g transform={`translate(0 ${b})`}>
        {o.hair === "pigtails" && (
          <g fill={o.hairColor} stroke={ink} strokeWidth={ow - 1}>
            <ellipse cx={-86} cy={-286 + Math.sin(frame * 0.18) * 3} rx={22} ry={34} transform={`rotate(20 -86 -286)`} />
            <ellipse cx={86} cy={-286 + Math.sin(frame * 0.18 + 1) * 3} rx={22} ry={34} transform={`rotate(-20 86 -286)`} />
          </g>
        )}
        {o.hood === "up" ? (
          <path d="M -94 -250 C -104 -360, -50 -400, 0 -400 C 50 -400, 104 -360, 94 -250 C 80 -214, -80 -214, -94 -250 Z" fill={o.top} stroke={ink} strokeWidth={ow} />
        ) : (
          !o.shadow && (
            <g fill={o.skin} stroke={ink} strokeWidth={ow - 1}>
              <circle cx={-76} cy={-292} r={15} />
              <circle cx={76} cy={-292} r={15} />
            </g>
          )
        )}
        <circle cx={0} cy={-300} r={o.hood === "up" ? 66 : 76} fill={o.skin} stroke={ink} strokeWidth={ow} />
        {!o.shadow && <path d="M 32 -362 A 76 76 0 0 1 32 -240 A 60 60 0 0 0 32 -362 Z" fill={o.skinShade} opacity={0.35} />}
        {o.hair === "spiky" && (
          <path
            d="M -74 -318 C -80 -360, -50 -392, -20 -384 L -14 -406 L 6 -386 L 26 -404 L 32 -380 C 58 -378, 80 -350, 74 -318 C 50 -340, 20 -346, -6 -340 C -30 -350, -56 -340, -74 -318 Z"
            fill={o.hairColor}
            stroke={ink}
            strokeWidth={ow - 1}
            strokeLinejoin="round"
          />
        )}
        {o.hair === "pigtails" && (
          <path d="M -72 -320 C -70 -372, 70 -372, 72 -320 C 40 -346, -40 -346, -72 -320 Z" fill={o.hairColor} stroke={ink} strokeWidth={ow - 1} strokeLinejoin="round" />
        )}
        {o.bow && (
          <g transform="translate(46 -362) rotate(18)" stroke={ink} strokeWidth={4} fill={o.bow}>
            <path d="M 0 0 L -22 -14 L -22 14 Z" />
            <path d="M 0 0 L 22 -14 L 22 14 Z" />
            <circle r={6} />
          </g>
        )}
        {o.bandage && (
          <g transform="rotate(-12 0 -330)">
            <rect x={-24} y={-352} width={48} height={20} rx={5} fill="#f6efe2" stroke={ink} strokeWidth={4} />
            <line x1={-8} y1={-348} x2={-8} y2={-336} stroke="#d8cdb8" strokeWidth={3} />
            <line x1={8} y1={-348} x2={8} y2={-336} stroke="#d8cdb8" strokeWidth={3} />
          </g>
        )}
        {face}
      </g>
    </g>
  );
};

// ---------- outfits used across films ----------
export const EMBER_OUTFIT: Outfit = {
  skin: "#f6b24a",
  skinShade: "#c8801f",
  top: "#2f3f7a",
  topShade: "#22305e",
  topTrim: "#e8e4f4",
  pants: "#3a3442",
  shoe: "#f4f1ea",
  sole: "#e04848",
  hair: "spiky",
  hairColor: "#4a2a14",
  ink: "#2a1a08",
  outline: "#0d0a16",
};
export const EMBER_CHARRED: Outfit = { ...EMBER_OUTFIT, skin: "#3a3036", skinShade: "#1e1a1e", top: "#2a2830", topShade: "#1a181e", pants: "#22202a", shoe: "#3a3a3a", sole: "#2a2a2a", hairColor: "#1a1414", ink: "#ffffff" };
export const PIP_OUTFIT: Outfit = {
  skin: "#ffd6b4",
  skinShade: "#e8a888",
  top: "#ffcf3a",
  topShade: "#e0a820",
  topTrim: "#ffffff",
  pants: "#3a6ac8",
  shoe: "#e8484a",
  sole: "#a82a2a",
  hair: "pigtails",
  hairColor: "#6a3a1e",
  bow: "#e8484a",
  coat: true,
  ink: "#2a1a10",
  outline: "#0d0a16",
};
export const ECHO_OUTFIT: Outfit = {
  skin: "#07070f",
  skinShade: "#07070f",
  top: "#07070f",
  topShade: "#120e22",
  pants: "#07070f",
  shoe: "#07070f",
  hair: "none",
  hood: "up",
  ink: "#000",
  outline: "#07070f",
  outlineW: 6,
  shadow: true,
  slit: "#efe6ff",
  glow: "#8b5cff",
};
