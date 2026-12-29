import React from "react";
import { SkinFigure, Skin } from "../../components/SkinFigure";
import { echoSkin, emberSkin } from "../styles/PixelFilm";
import { rnd, snap } from "../far/art";

export const FLOOR = 800;

/** ---------- colours ---------- */
export const C = {
  violet: "#8b5cff",
  violetDark: "#3a1a8a",
  lav: "#c8b4ff",
  gold: "#f2c14b",
  goldDark: "#a8741a",
  crimson: "#b01a30",
  crimsonDark: "#4a0a14",
  black: "#000000",
  cyan: "#22e6ff",
  magenta: "#ff2fb4",
  cream: "#f3e9d2",
  creamShade: "#cdbb94",
  outline: "#1a0f05",
  floor: "#4a4a62",
  fire: "#ff7a30",
  fireHot: "#ffcf6a",
  white: "#ffffff",
};

/** ---------- skins ---------- */
export const wemmbuSkin: Skin = { ...emberSkin, fill: "#7a4ad8", shade: "#5a30a8", limb: "#7a4ad8", stroke: "#12082e", limbEdge: "#12082e", ink: "#12082e", band: C.gold };
export const eggchanSkin: Skin = { fill: C.cream, stroke: "#2a2010", strokeW: 9, limb: C.cream, limbW: 17, limbEdge: "#2a2010", limbEdgeW: 9, shade: C.creamShade, ink: "#2a2010", eyes: "dot", band: "#e8c050" };
export const halastairSkin: Skin = { fill: "#1c0e3a", stroke: C.gold, strokeW: 9, limb: "#2a1650", limbW: 17, limbEdge: C.gold, limbEdgeW: 9, shade: "#12082a", ink: C.gold, eyes: "dot", band: C.gold };
export const clownSkin: Skin = { fill: "#c8b8a8", stroke: "#1a0508", strokeW: 9, limb: C.crimson, limbW: 17, limbEdge: "#1a0508", limbEdgeW: 9, shade: "#9a8878", ink: "#1a0508", eyes: "dot", band: C.gold };
export const spokeSkin: Skin = { fill: "#4a5a86", stroke: "#0a0f1a", strokeW: 9, limb: "#3a4670", limbW: 17, limbEdge: "#0a0f1a", limbEdgeW: 9, shade: "#2a3458", ink: "#0a0f1a", eyes: "dot", band: C.cyan };
export const nullSkin: Skin = { fill: "#000000", stroke: C.cyan, strokeW: 9, limb: "#000000", limbW: 17, limbEdge: C.cyan, limbEdgeW: 9, ink: "#000", eyes: "slit", slit: C.magenta, band: C.cyan };

export type Who = "wemmbu" | "eggchan" | "halastair" | "clown" | "spoke" | "echo";

/** ---------- poses ---------- */
export type Pose = {
  armL?: number;
  armR?: number;
  brow?: number;
  mouth?: number;
  look?: number;
  lean?: number;
  legL?: number;
  legR?: number;
  liftL?: number;
  liftR?: number;
  breath?: number;
  eyeOpen?: number;
  /** vertical body offset (bob), px */
  dy?: number;
  holdRotR?: number;
  holdRotL?: number;
};

export const idle = (f: number, seed = 0): Pose => ({
  armL: 9 + Math.sin(f * 0.07 + seed) * 3,
  armR: 9 + Math.sin(f * 0.07 + seed + 2) * 3,
  brow: Math.sin(f * 0.04 + seed) * 0.06,
  legL: 24,
  legR: 24,
});

/** Walk cycle: legs scissor in profile, feet lift as they swing forward, arms swing opposite, body bobs. `p` is the phase in radians. */
export const walk = (p: number, amp = 1, f = 0): Pose => ({
  legL: -44 * amp * Math.sin(p),
  legR: -44 * amp * Math.sin(p),
  liftL: 18 * amp * Math.max(0, Math.cos(p)),
  liftR: 18 * amp * Math.max(0, -Math.cos(p)),
  armL: 10 + 30 * amp * Math.sin(p),
  armR: 10 + 30 * amp * Math.sin(p),
  dy: -Math.abs(Math.sin(p)) * 10 * amp,
  lean: 2 * amp,
  breath: 2,
  brow: Math.sin(f * 0.04) * 0.05,
});

export const run = (p: number, f = 0): Pose => ({
  legL: -62 * Math.sin(p),
  legR: -62 * Math.sin(p),
  liftL: 34 * Math.max(0, Math.cos(p)),
  liftR: 34 * Math.max(0, -Math.cos(p)),
  armL: 20 + 55 * Math.sin(p),
  armR: 20 + 55 * Math.sin(p),
  dy: -Math.abs(Math.sin(p)) * 18,
  lean: 9,
  breath: 3,
  brow: -0.2 + Math.sin(f * 0.05) * 0.03,
});

/** ---------- items ---------- */
export const Scarf: React.FC<{ f: number }> = ({ f }) => {
  const w = Math.sin(f * 0.18) * 6;
  const w2 = Math.sin(f * 0.18 + 1.2) * 8;
  return (
    <g>
      <rect x={-64} y={-244} width={128} height={28} fill={C.gold} stroke="#8a5a10" strokeWidth={8} />
      <rect x={-48} y={-244} width={16} height={28} fill="#ffe08a" />
      <rect x={8} y={-244} width={16} height={28} fill="#ffe08a" />
      {/* tails trail behind (to the left, because the hero faces right) */}
      <polygon points={`-60,-232 -120,${-216 + w} -150,${-190 + w2} -142,${-178 + w2} -100,${-196 + w} -56,-214`} fill={C.gold} stroke="#8a5a10" strokeWidth={6} />
      <polygon points={`-56,-222 -104,${-190 + w2} -124,${-160 + w} -112,${-152 + w} -80,${-176 + w2} -48,-206`} fill="#ffe08a" stroke="#8a5a10" strokeWidth={6} />
    </g>
  );
};

/** Wemmbu's mace. Drawn pointing up from the hand (origin = hand). form 0 = plain, 1 = Eternal Forge, 2 = ascended (gold fragments). */
export const Mace: React.FC<{ f: number; form?: number; glow?: number; scale?: number }> = ({ f, form = 1, glow = 1, scale = 1 }) => {
  const pulse = Math.abs(Math.sin(f * 0.2)) > 0.4 ? 1 : 0.6;
  const head = form === 0 ? "#6a6a8a" : "#2a1460";
  const band = form === 0 ? "#9a9ab8" : C.gold;
  return (
    <g transform={`scale(${scale})`}>
      {glow > 0 && form > 0 && (
        <g>
          <circle cx={0} cy={-190} r={120} fill={C.violet} opacity={0.08 * glow} />
          <circle cx={0} cy={-190} r={84} fill={C.violet} opacity={0.1 * glow} />
          <circle cx={0} cy={-190} r={52} fill={C.lav} opacity={0.12 * glow * pulse} />
        </g>
      )}
      <rect x={-8} y={-160} width={16} height={190} fill="#4a2a10" stroke={C.outline} strokeWidth={6} />
      <rect x={-8} y={-30} width={16} height={8} fill={band} />
      <rect x={-8} y={-70} width={16} height={8} fill={band} />
      {/* head: a cube with spikes, Minecraft-mace style */}
      <rect x={-36} y={-232} width={72} height={76} fill={head} stroke={C.outline} strokeWidth={8} />
      <rect x={-36} y={-200} width={72} height={10} fill={band} />
      <rect x={-8} y={-232} width={16} height={76} fill={band} opacity={form === 0 ? 0.3 : 0.9} />
      {[-52, 36].map((x) => (
        <g key={x}>
          <rect x={x} y={-212} width={16} height={12} fill={head} stroke={C.outline} strokeWidth={4} />
        </g>
      ))}
      <rect x={-12} y={-252} width={24} height={20} fill={head} stroke={C.outline} strokeWidth={4} />
      {form >= 2 &&
        [0, 1, 2, 3, 4, 5].map((i) => {
          const a = f * 0.06 + (i / 6) * Math.PI * 2;
          return <rect key={i} x={Math.cos(a) * 96 - 8} y={-190 + Math.sin(a) * 40 - 8} width={16} height={16} fill={i % 2 ? C.gold : C.lav} />;
        })}
      {form >= 2 && (
        <g>
          <polygon points="-40,-200 -150,-250 -120,-190 -150,-150 -40,-170" fill={C.gold} opacity={0.85} />
          <polygon points="40,-200 150,-250 120,-190 150,-150 40,-170" fill={C.gold} opacity={0.85} />
        </g>
      )}
      {form > 0 && (
        <g>
          <rect x={-20} y={-188} width={12} height={12} fill={C.lav} opacity={pulse} />
          <rect x={8} y={-188} width={12} height={12} fill={C.lav} opacity={pulse} />
          <rect x={-4} y={-216} width={8} height={8} fill={C.white} opacity={pulse} />
        </g>
      )}
    </g>
  );
};

/** The Totem of NULL (corrupt=1) or a plain gold totem. Origin = bottom centre. */
export const Totem: React.FC<{ f: number; corrupt?: number; k?: number }> = ({ f, corrupt = 1, k = 1 }) => {
  const body = corrupt > 0.5 ? "#0a0a14" : C.gold;
  const edge = corrupt > 0.5 ? C.cyan : C.goldDark;
  const gem = corrupt > 0.5 ? C.magenta : "#3ac86a";
  const flick = Math.sin(f * 0.5) > 0.2;
  return (
    <g transform={`scale(${k})`}>
      <rect x={-24} y={-84} width={48} height={44} fill={body} stroke={edge} strokeWidth={8} />
      <rect x={-52} y={-60} width={28} height={16} fill={body} stroke={edge} strokeWidth={6} />
      <rect x={24} y={-60} width={28} height={16} fill={body} stroke={edge} strokeWidth={6} />
      <rect x={-20} y={-40} width={40} height={52} fill={body} stroke={edge} strokeWidth={8} />
      <rect x={-12} y={-70} width={8} height={8} fill={gem} />
      <rect x={4} y={-70} width={8} height={8} fill={gem} />
      <rect x={-8} y={-26} width={16} height={16} fill={gem} opacity={flick ? 1 : 0.6} />
    </g>
  );
};

/** ---------- actor ---------- */
export type ActorProps = {
  who: Who;
  x: number;
  y?: number;
  f: number;
  flip?: boolean;
  s?: number;
  sx?: number;
  sy?: number;
  pose?: Pose;
  scarf?: boolean;
  /** 0 none, 1 = mace in right hand */
  mace?: number;
  maceGlow?: number;
  maceK?: number;
  /** 0..1: Spoke turns into NULL */
  corrupt?: number;
  totem?: boolean;
  /** Eggchan shows a loaf of bread in the right hand */
  bread?: boolean;
  /** Eggchan shows a torch in the right hand */
  torch?: boolean;
  alpha?: number;
};

const Bread: React.FC = () => (
  <g>
    <rect x={-6} y={-26} width={44} height={28} fill="#c88a3a" stroke={C.outline} strokeWidth={6} />
    <rect x={4} y={-20} width={8} height={8} fill="#e8b060" />
    <rect x={20} y={-20} width={8} height={8} fill="#e8b060" />
  </g>
);

const TorchItem: React.FC<{ f: number }> = ({ f }) => {
  const h = Math.abs(Math.sin(f * 0.4)) > 0.5 ? 8 : 0;
  return (
    <g>
      <rect x={-6} y={-70} width={12} height={80} fill="#5a3a1c" stroke={C.outline} strokeWidth={4} />
      <rect x={-12} y={-98 - h} width={24} height={30 + h} fill="#ffa040" />
      <rect x={-6} y={-110 - h} width={12} height={20} fill={C.fireHot} />
    </g>
  );
};

export const Actor: React.FC<ActorProps> = ({ who, x, y = FLOOR, f, flip = false, s = 1, sx = 1, sy = 1, pose = {}, scarf = false, mace = 0, maceGlow = 1, maceK = 1, corrupt = 0, totem = false, bread = false, torch = false, alpha = 1 }) => {
  const p = { ...idle(f), ...pose };
  const dir = flip ? -1 : 1;
  const isNull = who === "spoke" && corrupt > 0.5;
  const isEcho = who === "echo" || isNull;
  const skin: Skin =
    who === "wemmbu" ? wemmbuSkin : who === "eggchan" ? eggchanSkin : who === "halastair" ? halastairSkin : who === "clown" ? clownSkin : who === "echo" ? echoSkin : isNull ? nullSkin : spokeSkin;

  let headExtra: React.ReactNode = null;
  let backExtra: React.ReactNode = null;
  let bodyExtra: React.ReactNode = null;
  const holdR: React.ReactNode = mace > 0 ? <Mace f={f} form={mace} glow={maceGlow} scale={maceK} /> : bread ? <Bread /> : torch ? <TorchItem f={f} /> : null;
  let holdL: React.ReactNode = null;

  if (who === "wemmbu" && scarf) headExtra = <Scarf f={f} />;
  if (who === "eggchan") {
    const blink = f % 110 > 104 ? 0.15 : 1;
    const px = Math.sin(f * 0.03) * 10 + (pose.look ?? 0) * 8;
    headExtra = (
      <g>
        {/* the eye on top of his head */}
        <ellipse cx={0} cy={-366} rx={36} ry={26 * blink} fill="#ffffff" stroke="#2a2010" strokeWidth={7} />
        {blink > 0.5 && (
          <g>
            <rect x={px - 11} y={-378} width={22} height={24} fill="#2a2010" />
            <rect x={px - 5} y={-374} width={8} height={8} fill="#ffffff" />
          </g>
        )}
        <rect x={-58} y={-262} width={16} height={10} fill="#e8a890" opacity={0.7} />
        <rect x={42} y={-262} width={16} height={10} fill="#e8a890" opacity={0.7} />
      </g>
    );
  }
  if (who === "halastair") {
    backExtra = <polygon points="-70,-215 70,-215 108,0 -108,0" fill="#1c0e3a" stroke={C.gold} strokeWidth={8} />;
    bodyExtra = <rect x={-12} y={-210} width={24} height={200} fill={C.gold} opacity={0.5} />;
    headExtra = (
      <g>
        <path d="M -92 -280 Q -96 -392 0 -400 Q 96 -392 92 -280 L 70 -300 Q 0 -342 -70 -300 Z" fill="#2a1650" stroke={C.gold} strokeWidth={8} />
        <rect x={-70} y={-368} width={140} height={10} fill={C.gold} opacity={0.7} />
      </g>
    );
  }
  if (who === "clown") {
    backExtra = <polygon points="-60,-215 60,-215 120,10 -120,10" fill={C.crimsonDark} stroke="#1a0508" strokeWidth={8} />;
    headExtra = (
      <g>
        <rect x={-84} y={-392} width={40} height={52} fill={C.crimson} stroke="#1a0508" strokeWidth={6} />
        <rect x={44} y={-392} width={40} height={52} fill={C.crimson} stroke="#1a0508" strokeWidth={6} />
        <rect x={-60} y={-396} width={120} height={28} fill={C.gold} stroke={C.goldDark} strokeWidth={6} />
        <rect x={-48} y={-424} width={16} height={28} fill={C.gold} />
        <rect x={-8} y={-436} width={16} height={40} fill={C.gold} />
        <rect x={32} y={-424} width={16} height={28} fill={C.gold} />
        <rect x={-14} y={-280} width={28} height={28} fill={C.crimson} stroke="#1a0508" strokeWidth={5} />
      </g>
    );
  }
  if (who === "spoke") {
    if (!isNull) {
      headExtra = (
        <g>
          <rect x={-80} y={-380} width={160} height={36} fill="#2a3458" stroke="#0a0f1a" strokeWidth={6} />
        </g>
      );
    } else {
      headExtra = <rect x={-60} y={-388} width={120} height={16} fill={C.magenta} opacity={0.8} />;
    }
    if (totem) holdL = <g transform="translate(0 20)"><Totem f={f} corrupt={corrupt} /></g>;
  }

  const body = (
    <SkinFigure
      kind={isEcho ? "echo" : "ember"}
      skin={skin}
      x={0}
      y={0}
      frame={f}
      armL={p.armL}
      armR={p.armR}
      brow={p.brow}
      mouth={p.mouth}
      look={p.look}
      lean={0}
      legSpread={24}
      legL={p.legL}
      legR={p.legR}
      liftL={p.liftL}
      liftR={p.liftR}
      breath={p.breath ?? 1}
      eyeOpen={p.eyeOpen}
      egg={who === "eggchan"}
      headExtra={headExtra}
      backExtra={backExtra}
      bodyExtra={bodyExtra}
      holdR={holdR}
      holdL={holdL}
      holdRotR={p.holdRotR ?? 20}
      holdRotL={p.holdRotL ?? 0}
    />
  );

  const t = `translate(${x} ${y + (p.dy ?? 0)}) rotate(${(p.lean ?? 0) * dir}) scale(${dir * s * sx} ${s * sy})`;
  const gl = who === "spoke" && corrupt > 0.2 ? snap(Math.sin(f * 1.7) * 14 * corrupt, 4) : 0;
  return (
    <g opacity={alpha}>
      {who === "spoke" && corrupt > 0.2 && (
        <g transform={`translate(${gl} 0)`} opacity={0.55}>
          <g transform={t}>
            <SkinFigure kind="echo" skin={{ ...nullSkin, stroke: C.magenta, limbEdge: C.magenta, fill: "#14001c" }} x={0} y={0} frame={f} armL={p.armL} armR={p.armR} legSpread={24} legL={p.legL} legR={p.legR} />
          </g>
        </g>
      )}
      <g transform={t}>{body}</g>
    </g>
  );
};

/** ---------- crowd members drawn as blocks (soldiers, villagers, other players) ---------- */
export const Soldier: React.FC<{ x: number; y?: number; f: number; k?: number; phase?: number; flag?: boolean; spear?: boolean }> = ({ x, y = FLOOR, f, k = 1, phase = 0, flag = false, spear = true }) => {
  const bob = Math.abs(Math.sin(f * 0.2 + phase)) * 6 * k;
  return (
    <g transform={`translate(${x} ${y - bob}) scale(${k})`}>
      <rect x={-20} y={-60} width={14} height={60} fill="#1a1a24" stroke="#000" strokeWidth={4} />
      <rect x={6} y={-60} width={14} height={60} fill="#1a1a24" stroke="#000" strokeWidth={4} />
      <rect x={-28} y={-130} width={56} height={74} fill={C.crimson} stroke={C.crimsonDark} strokeWidth={6} />
      <rect x={-28} y={-100} width={56} height={10} fill={C.gold} />
      <rect x={-24} y={-176} width={48} height={48} fill="#8a7a68" stroke="#1a0508" strokeWidth={6} />
      <rect x={-28} y={-186} width={56} height={22} fill="#2a2a38" stroke="#000" strokeWidth={4} />
      <rect x={-12} y={-156} width={8} height={8} fill="#ff4040" />
      <rect x={6} y={-156} width={8} height={8} fill="#ff4040" />
      {spear && <rect x={30} y={-230} width={8} height={230} fill="#4a3a2a" />}
      {spear && <polygon points="28,-230 40,-230 34,-262" fill="#aab" />}
      {flag && (
        <g>
          <rect x={-38} y={-300} width={8} height={300} fill="#4a3a2a" />
          <rect x={-30} y={-300} width={72} height={52} fill={C.crimson} stroke={C.crimsonDark} strokeWidth={4} />
          <rect x={-14} y={-286} width={24} height={24} fill={C.gold} />
        </g>
      )}
    </g>
  );
};

export const Villager: React.FC<{ x: number; y?: number; f: number; k?: number; scared?: boolean; hue?: string; jump?: number; flip?: boolean }> = ({ x, y = FLOOR, f, k = 1, scared = false, hue = "#6a4a2a", jump = 0, flip = false }) => {
  const sh = scared ? Math.sin(f * 1.3) * 4 : 0;
  const hop = jump ? Math.abs(Math.sin(f * 0.3 + x)) * 40 * jump : 0;
  return (
    <g transform={`translate(${x + sh} ${y - hop}) scale(${flip ? -k : k} ${k})`}>
      <rect x={-18} y={-50} width={12} height={50} fill="#3a2a1a" />
      <rect x={6} y={-50} width={12} height={50} fill="#3a2a1a" />
      <rect x={-26} y={-110} width={52} height={64} fill={hue} stroke={C.outline} strokeWidth={5} />
      <rect x={-22} y={-160} width={44} height={50} fill="#c8a080" stroke={C.outline} strokeWidth={5} />
      <rect x={-8} y={-142} width={16} height={26} fill="#a87858" />
      <rect x={-16} y={-150} width={6} height={6} fill="#1a1a1a" />
      <rect x={10} y={-150} width={6} height={6} fill="#1a1a1a" />
      <rect x={-22} y={-140} width={44} height={10} fill={scared ? "#a89070" : "#c8a080"} opacity={0} />
      <rect x={-34} y={-104} width={10} height={44} fill={hue} />
      <rect x={24} y={-104} width={10} height={44} fill={hue} />
    </g>
  );
};

export { rnd };
