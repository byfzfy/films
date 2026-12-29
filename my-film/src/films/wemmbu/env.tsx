import React from "react";
import { Hills, Rings, Stars, Tree, rnd, snap } from "../far/art";
import { C, FLOOR } from "./chars";
import { FloatBlocks } from "./fx";

/** Blend two #rrggbb colours. */
export const mixc = (a: string, b: string, k: number) => {
  const p = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const A = p(a);
  const B = p(b);
  const kk = Math.max(0, Math.min(1, k));
  return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * kk).toString(16).padStart(2, "0")).join("");
};

export type Atmo = "dusk" | "night" | "ruin" | "army" | "cave" | "chamber" | "battle" | "null" | "sunset" | "dawn" | "void";

/** Sky = [base, band1, band2, band3]. All dim: dusk and dawn never go bright. */
const SKY: Record<Atmo, [string, string, string, string]> = {
  dusk: ["#10103c", "#2c1038", "#401428", "#4a1c24"],
  night: ["#0a0b18", "#0a0b18", "#0a0b18", "#0a0b18"],
  ruin: ["#160818", "#2c0a1c", "#42101e", "#58161e"],
  army: ["#14060c", "#3a0a14", "#521018", "#681820"],
  cave: ["#05040c", "#05040c", "#05040c", "#05040c"],
  chamber: ["#080418", "#0e0630", "#160a40", "#1c0e4c"],
  battle: ["#180810", "#34101c", "#4e1620", "#6a1e1c"],
  null: ["#000000", "#02060c", "#040c14", "#061820"],
  sunset: ["#1c1648", "#3a1c58", "#6a2c58", "#9a4050"],
  dawn: ["#10183c", "#2c1c4c", "#40203c", "#5a2a38"],
  void: ["#000000", "#000000", "#000000", "#000000"],
};

export const skyOf = (atmo: Atmo, to?: Atmo, k = 0) => (to ? SKY[atmo].map((c, i) => mixc(c, SKY[to][i], k)) : SKY[atmo]);

export const Sky: React.FC<{ atmo: Atmo; to?: Atmo; k?: number }> = ({ atmo, to, k = 0 }) => {
  const s = skyOf(atmo, to, k);
  return (
    <g>
      <rect x={-1200} y={-600} width={4320} height={2400} fill={s[0]} />
      <rect x={-1200} y={400} width={4320} height={120} fill={s[1]} />
      <rect x={-1200} y={520} width={4320} height={140} fill={s[2]} />
      <rect x={-1200} y={660} width={4320} height={160} fill={s[3]} />
    </g>
  );
};

export const SunDisc: React.FC<{ x: number; y: number; r: number; color?: string; core?: string }> = ({ x, y, r, color = "#ff7a30", core = "#ffb35a" }) => (
  <g>
    <Rings cx={x} cy={y} radii={[r * 8, r * 6, r * 4, r * 2.6, r * 1.7]} color={color} base={0.07} step={0.015} />
    <circle cx={x} cy={y} r={r} fill={core} />
  </g>
);

export const MoonBlock: React.FC<{ x: number; y: number; k?: number; color?: string }> = ({ x, y, k = 1, color = "#8090ff" }) => (
  <g>
    <Rings cx={x} cy={y} radii={[300 * k, 200 * k, 120 * k]} color={color} base={0.05} step={0.04} />
    <rect x={x - 28 * k} y={y - 28 * k} width={56 * k} height={56 * k} fill="#dfe6ff" />
    <rect x={x - 12 * k} y={y - 8 * k} width={16 * k} height={16 * k} fill="#b9c6ff" />
  </g>
);

export type GroundKind = "grass" | "ruin" | "stone" | "null" | "gold" | "battle";

const GROUND: Record<GroundKind, { top: [string, string]; dirt: [string, string] }> = {
  grass: { top: ["#244a2c", "#0a3c10"], dirt: ["#2c1c10", "#18100c"] },
  ruin: { top: ["#3a2a2c", "#2a1a22"], dirt: ["#2a1410", "#180a0c"] },
  stone: { top: ["#2c2a44", "#1c1a30"], dirt: ["#14122a", "#0c0a1c"] },
  null: { top: ["#06121a", "#000000"], dirt: ["#02080c", "#000000"] },
  gold: { top: ["#3a2a5a", "#2a1c48"], dirt: ["#1c1230", "#10081c"] },
  battle: { top: ["#3a1a1c", "#2a1014"], dirt: ["#240c0c", "#140608"] },
};

export const Floor: React.FC<{ kind: GroundKind; to?: GroundKind; k?: number; scroll?: number; f?: number; glitch?: number; y?: number }> = ({ kind, to, k = 0, scroll = 0, f = 0, glitch = 0, y = FLOOR }) => {
  const size = 80;
  const off = snap(scroll) % size;
  const first = Math.floor(snap(scroll) / size);
  const g = GROUND[kind];
  const g2 = to ? GROUND[to] : g;
  const col = (a: string, b: string) => (to ? mixc(a, b, k) : a);
  return (
    <g>
      <rect x={-1200} y={y} width={4320} height={1080 - y + 600} fill="#06060d" />
      {Array.from({ length: 52 }, (_, i) => {
        const idx = first + i;
        const v = rnd(idx * 1.7);
        const bad = glitch > 0 && rnd(idx * 3.3 + Math.floor(f / 3) * 0.91) < glitch * 0.3;
        const dy = bad ? snap((rnd(idx + f) - 0.5) * 80 * glitch) : 0;
        const x = i * size - off - 1200;
        const top = col(v > 0.5 ? g.top[0] : g.top[1], v > 0.5 ? g2.top[0] : g2.top[1]);
        const dirt = col(v > 0.3 ? g.dirt[0] : g.dirt[1], v > 0.3 ? g2.dirt[0] : g2.dirt[1]);
        return (
          <g key={i} transform={`translate(0 ${dy})`}>
            <rect x={x} y={y + 4} width={size} height={24} fill={bad ? C.cyan : top} />
            <rect x={x} y={y + 28} width={size} height={size * 4} fill={dirt} />
            <rect x={x + 8} y={y + 44 + Math.floor(v * 3) * 8} width={16} height={8} fill="#000" opacity={0.5} />
          </g>
        );
      })}
      <rect x={-1200} y={y - 4} width={4320} height={8} fill={C.floor} />
    </g>
  );
};

export const DeadTree: React.FC<{ x: number; y: number; s?: number; color?: string }> = ({ x, y, s = 1, color = "#1a0e12" }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-14} y={-240} width={28} height={240} fill={color} />
    <rect x={-70} y={-200} width={64} height={14} fill={color} />
    <rect x={-70} y={-240} width={14} height={50} fill={color} />
    <rect x={6} y={-150} width={60} height={14} fill={color} />
    <rect x={52} y={-190} width={14} height={50} fill={color} />
    <rect x={-8} y={-280} width={14} height={44} fill={color} />
  </g>
);

export const House: React.FC<{ x: number; y?: number; k?: number; ruined?: boolean; lit?: number; f?: number }> = ({ x, y = FLOOR, k = 1, ruined = false, lit = 0, f = 0 }) => (
  <g transform={`translate(${x} ${y}) scale(${k})`}>
    <rect x={-100} y={-150} width={200} height={150} fill={ruined ? "#2a1c1c" : "#3a2a1c"} stroke="#0a0608" strokeWidth={6} />
    <rect x={-100} y={-90} width={200} height={10} fill="#00000044" />
    {ruined ? (
      <g>
        <polygon points="-116,-150 -60,-200 -20,-176 -8,-210 40,-170 116,-150" fill="#1a0e12" stroke="#0a0608" strokeWidth={6} />
        <rect x={20} y={-150} width={80} height={60} fill="#0a0608" />
      </g>
    ) : (
      <g>
        <rect x={-116} y={-166} width={232} height={24} fill="#5a2a1c" stroke="#0a0608" strokeWidth={6} />
        <rect x={-92} y={-206} width={184} height={42} fill="#6a321e" stroke="#0a0608" strokeWidth={6} />
        <rect x={-60} y={-240} width={120} height={36} fill="#7a3a22" stroke="#0a0608" strokeWidth={6} />
      </g>
    )}
    <rect x={-24} y={-80} width={48} height={80} fill="#1a0e08" stroke="#0a0608" strokeWidth={4} />
    <rect x={44} y={-120} width={36} height={36} fill={lit > 0 ? C.fireHot : "#0a0a14"} opacity={lit > 0 ? 0.6 + 0.4 * Math.abs(Math.sin(f * 0.2)) : 1} stroke="#0a0608" strokeWidth={4} />
  </g>
);

export const Campfire: React.FC<{ x: number; y?: number; f: number; k?: number; out?: number; light?: number }> = ({ x, y = FLOOR, f, k = 1, out = 0, light = 1 }) => {
  const flick = (n: number) => (Math.sin(f * 0.45 + n) > 0.15 ? 1 : 0);
  const L = (1 - out) * light;
  return (
    <g>
      {L > 0.02 && (
        <g>
          {[480, 340, 210, 110].map((r, i) => (
            <circle key={r} cx={x} cy={y - 60 * k} r={r * k} fill={C.fire} opacity={L * (0.045 + i * 0.045)} />
          ))}
          {[460, 320, 190].map((r, i) => (
            <ellipse key={r} cx={x} cy={y + 4} rx={r * k} ry={(r * k) / 9} fill={C.fire} opacity={L * (0.1 + i * 0.07)} />
          ))}
        </g>
      )}
      <g transform={`translate(${x} ${y}) scale(${k})`}>
        <rect x={-64} y={-16} width={128} height={16} fill="#4a2c14" stroke={C.outline} strokeWidth={6} />
        <rect x={-44} y={-32} width={88} height={16} fill="#5a3a1c" stroke={C.outline} strokeWidth={6} />
        {out < 0.9 && (
          <g opacity={1 - out}>
            <rect x={-28} y={-76 - flick(0) * 12} width={56} height={44 + flick(0) * 12} fill="#ff8a30" />
            <rect x={-16} y={-108 - flick(1) * 16} width={32} height={44 + flick(1) * 16} fill={C.fireHot} />
            <rect x={-6} y={-92 - flick(2) * 8} width={12} height={32} fill="#fff6d8" />
            <rect x={snap(Math.sin(f * 0.2) * 30) + 20} y={-150 - ((f * 2) % 60)} width={8} height={8} fill={C.fireHot} />
            <rect x={snap(Math.cos(f * 0.17) * 30) - 28} y={-130 - ((f * 1.5 + 20) % 70)} width={8} height={8} fill={C.fire} />
          </g>
        )}
        {out > 0.3 && <rect x={-20} y={-44 - Math.floor(((f * 0.5) % 30) / 3) * 8} width={8} height={8} fill="#44445a" opacity={out} />}
      </g>
    </g>
  );
};

/** The base: a small wooden hut with a chest. */
export const Base: React.FC<{ x: number; y?: number; k?: number; ruined?: boolean }> = ({ x, y = FLOOR, k = 1, ruined = false }) => (
  <g transform={`translate(${x} ${y}) scale(${k})`}>
    <rect x={-120} y={-170} width={240} height={170} fill={ruined ? "#2a1c1c" : "#4a3220"} stroke="#0a0608" strokeWidth={6} />
    {[-120, -72, -24, 24, 72].map((px, i) => (
      <rect key={i} x={px} y={-170} width={8} height={170} fill="#00000044" />
    ))}
    <polygon points="-140,-170 -100,-224 100,-224 140,-170" fill={ruined ? "#1a0e12" : "#6a321e"} stroke="#0a0608" strokeWidth={6} />
    <rect x={-30} y={-96} width={60} height={96} fill="#1a0e08" stroke="#0a0608" strokeWidth={4} />
    <rect x={150} y={-48} width={72} height={48} fill="#5a3a1c" stroke="#0a0608" strokeWidth={6} />
    <rect x={150} y={-34} width={72} height={8} fill={C.gold} />
    <rect x={180} y={-38} width={12} height={16} fill={C.gold} />
  </g>
);

/** Stepped cave: stone columns with torches (underground civilisation). */
export const CaveWall: React.FC<{ scroll: number; f: number; lit?: boolean }> = ({ scroll, f, lit = true }) => {
  const size = 160;
  const off = snap(scroll * 0.5) % size;
  const first = Math.floor(snap(scroll * 0.5) / size);
  return (
    <g>
      {Array.from({ length: 14 }, (_, i) => {
        const idx = first + i;
        const x = i * size - off - 80;
        const h = 300 + Math.floor(rnd(idx * 1.3) * 3) * 40;
        return (
          <g key={i}>
            <rect x={x} y={0} width={size} height={h - 120} fill="#0c0a1c" />
            <rect x={x} y={h - 160} width={size} height={40} fill="#14122a" />
          </g>
        );
      })}
      {lit &&
        Array.from({ length: 5 }, (_, i) => {
          const idx = Math.floor(snap(scroll) / 480) + i;
          const tx = idx * 480 - snap(scroll) + 400;
          const fl = Math.abs(Math.sin(f * 0.35 + idx)) > 0.5 ? 8 : 0;
          return (
            <g key={i}>
              <Rings cx={tx} cy={520} radii={[190, 130, 80]} color={C.fire} base={0.07} step={0.04} />
              <rect x={tx - 8} y={520} width={16} height={90} fill="#4a2c14" />
              <rect x={tx - 16} y={490 - fl} width={32} height={34 + fl} fill="#ffa040" />
              <rect x={tx - 8} y={474 - fl} width={16} height={24} fill={C.fireHot} />
            </g>
          );
        })}
    </g>
  );
};

/** Underground town windows (small lit houses far away). */
export const DeepTown: React.FC<{ scroll: number; f: number }> = ({ scroll, f }) => (
  <g>
    {Array.from({ length: 10 }, (_, i) => {
      const idx = Math.floor(snap(scroll * 0.35) / 260) + i;
      const x = idx * 260 - snap(scroll * 0.35) + 60;
      const h = 90 + Math.floor(rnd(idx * 2.1) * 3) * 36;
      return (
        <g key={i}>
          <rect x={x} y={FLOOR - h} width={130} height={h} fill="#1c1238" stroke="#0a0618" strokeWidth={6} />
          <rect x={x - 12} y={FLOOR - h - 24} width={154} height={24} fill="#2a1a52" />
          <rect x={x + 28} y={FLOOR - h + 24} width={26} height={26} fill={C.gold} opacity={0.5 + 0.4 * Math.abs(Math.sin(f * 0.1 + idx))} />
          <rect x={x + 80} y={FLOOR - h + 24} width={26} height={26} fill={rnd(idx) > 0.5 ? C.gold : "#0a0618"} opacity={0.7} />
        </g>
      );
    })}
  </g>
);

/** The Forge: a huge ancient anvil-altar with a floating cube above it. */
export const Forge: React.FC<{ cx: number; y?: number; f: number; glow?: number; k?: number; core?: boolean }> = ({ cx, y = FLOOR, f, glow = 0.5, k = 1, core = true }) => {
  const pulse = 0.7 + 0.3 * Math.abs(Math.sin(f * 0.07));
  return (
    <g>
      {[520, 360, 220, 120].map((r, i) => (
        <circle key={r} cx={cx} cy={y - 330 * k} r={r * k} fill={i % 2 ? C.gold : C.violet} opacity={glow * pulse * (0.05 + i * 0.035)} />
      ))}
      {[640, 420, 220].map((r, i) => (
        <ellipse key={r} cx={cx} cy={y + 4} rx={r * k} ry={(r * k) / 9} fill={C.violet} opacity={glow * (0.1 + i * 0.07)} />
      ))}
      <g transform={`translate(${cx} ${y}) scale(${k})`}>
        <rect x={-220} y={-40} width={440} height={40} fill="#1c1238" stroke={C.gold} strokeWidth={6} />
        <rect x={-170} y={-100} width={340} height={60} fill="#2a1a52" stroke={C.gold} strokeWidth={6} />
        <rect x={-110} y={-160} width={220} height={60} fill="#3a2270" stroke={C.gold} strokeWidth={6} />
        <rect x={-130} y={-190} width={260} height={30} fill="#4a2c8c" stroke={C.gold} strokeWidth={6} />
        {[-90, -30, 30, 90].map((rx) => (
          <rect key={rx} x={rx - 8} y={-150} width={16} height={16} fill={C.gold} opacity={0.5 + 0.5 * glow} />
        ))}
        {/* floating core cube */}
        {core && (
          <g transform={`translate(0 ${-330 + Math.sin(f * 0.06) * 14})`}>
            <rect x={-56} y={-56} width={112} height={112} fill="#1c0e40" stroke={C.gold} strokeWidth={8} />
            <rect x={-32} y={-32} width={64} height={64} fill={C.violet} opacity={0.5 + 0.5 * glow * pulse} />
            <rect x={-12} y={-12} width={24} height={24} fill={C.white} opacity={glow} />
          </g>
        )}
        {[-1, 1].map((sd) => (
          <rect key={sd} x={sd * 300 - 14} y={-330} width={28} height={330} fill="#1c1238" stroke={C.gold} strokeWidth={6} />
        ))}
      </g>
    </g>
  );
};

/** Obsidian-style portal. */
export const Portal: React.FC<{ x: number; y?: number; f: number; color?: string; k?: number }> = ({ x, y = FLOOR, f, color = C.cyan, k = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${k})`}>
    <rect x={-70} y={-260} width={140} height={260} fill={color} opacity={0.14} />
    {Array.from({ length: 7 }, (_, i) => {
      const yy = -250 + i * 36;
      const sx = Math.sin(f * 0.15 + i * 0.9) * 24;
      return <rect key={i} x={-52 + sx} y={yy} width={72} height={16} fill={i % 2 ? color : C.magenta} opacity={0.8} />;
    })}
    <rect x={-84} y={-280} width={168} height={28} fill="#14081c" stroke={C.magenta} strokeWidth={6} />
    <rect x={-84} y={-280} width={28} height={280} fill="#14081c" stroke={C.magenta} strokeWidth={6} />
    <rect x={56} y={-280} width={28} height={280} fill="#14081c" stroke={C.magenta} strokeWidth={6} />
  </g>
);

/** Jagged crack lines across the sky (NULL breaking reality). */
export const SkyCracks: React.FC<{ f: number; amt: number; cx?: number; cy?: number }> = ({ f, amt, cx = 960, cy = 260 }) => {
  if (amt <= 0) return null;
  const n = Math.floor(6 * amt) + 1;
  return (
    <g fill="none" strokeLinejoin="miter">
      {Array.from({ length: n }, (_, i) => {
        const a = (i / n) * Math.PI * 2 + 0.4;
        const pts: string[] = [];
        let x = cx;
        let y = cy;
        for (let j = 0; j < 8; j++) {
          pts.push(`${snap(x)},${snap(y)}`);
          const aa = a + (rnd(i * 4.4 + j * 1.3) - 0.5) * 1.0;
          const l = (60 + rnd(i + j * 2.1) * 90) * amt;
          x += Math.cos(aa) * l;
          y += Math.sin(aa) * l * 0.8;
        }
        const col = i % 2 ? C.cyan : C.magenta;
        return (
          <g key={i} opacity={0.6 + 0.4 * Math.abs(Math.sin(f * 0.3 + i))}>
            <polyline points={pts.join(" ")} stroke={col} strokeWidth={10} />
            <polyline points={pts.join(" ")} stroke="#ffffff" strokeWidth={4} />
          </g>
        );
      })}
    </g>
  );
};

/** Floating blocky island with an upside-down underside, for the corrupted sky. */
export const FloatIsland: React.FC<{ x: number; y: number; w: number; f: number; seed?: number; tint?: string }> = ({ x, y, w, f, seed = 1, tint = "#06121a" }) => {
  const by = y + Math.sin(f * 0.04 + seed) * 12;
  const cols = Math.floor(w / 40);
  return (
    <g>
      <rect x={snap(x)} y={snap(by)} width={w} height={32} fill={tint} stroke={C.cyan} strokeWidth={4} />
      {Array.from({ length: cols }, (_, i) => {
        const h = 40 + Math.floor(rnd(seed + i * 1.9) * 4) * 32 * (1 - Math.abs(i - cols / 2) / (cols / 2 + 1));
        return <rect key={i} x={snap(x) + i * 40} y={snap(by) + 32} width={40} height={snap(h)} fill={tint} stroke="#02080c" strokeWidth={4} />;
      })}
      <rect x={snap(x) + 40} y={snap(by) - 32} width={24} height={32} fill="#0a3c10" />
    </g>
  );
};

export type BackdropProps = {
  atmo: Atmo;
  toAtmo?: Atmo;
  mix?: number;
  ground: GroundKind;
  toGround?: GroundKind;
  scroll?: number;
  f: number;
  trees?: "live" | "dead" | "none";
  moon?: boolean;
  stars?: boolean;
  sun?: { x: number; y: number; r: number };
  glitch?: number;
  hills?: [string, string];
  floatBlocks?: boolean;
  ash?: boolean;
};

/** One call = sky, stars, sun/moon, two hill layers, trees, ground. All parallax comes from `scroll`. */
export const Backdrop: React.FC<BackdropProps> = ({ atmo, toAtmo, mix = 0, ground, toGround, scroll = 0, f, trees = "live", moon = false, stars = false, sun, glitch = 0, hills, floatBlocks = false, ash = false }) => {
  const h = hills ?? ["#14102c", "#2c1038"];
  const first = Math.floor((scroll * 0.8) / 700);
  return (
    <g>
      <Sky atmo={atmo} to={toAtmo} k={mix} />
      {stars && <Stars frame={f} seed={4} count={36} h={520} />}
      {moon && <MoonBlock x={420 - scroll * 0.02} y={240} k={1} />}
      {sun && <SunDisc x={sun.x} y={sun.y} r={sun.r} />}
      <g transform="translate(-640 0)">
        <Hills y={FLOOR} scroll={scroll * 0.12} color={h[0]} minH={80} maxH={280} seed={2} w={3200} />
        <Hills y={FLOOR} scroll={scroll * 0.3} color={h[1]} minH={40} maxH={200} seed={7} w={3200} />
      </g>
      {trees !== "none" &&
        Array.from({ length: 5 }, (_, i) => {
          const idx = first + i - 1;
          const x = idx * 700 + Math.floor(rnd(idx * 1.9) * 280) - scroll * 0.8;
          return trees === "dead" ? <DeadTree key={idx} x={snap(x)} y={FLOOR} s={0.9 + rnd(idx) * 0.5} /> : <Tree key={idx} x={snap(x)} y={FLOOR} s={0.9 + rnd(idx) * 0.5} color="#0a3c10" />;
        })}
      {floatBlocks && <FloatBlocks f={f} cx={960} cy={380} spread={900} count={14} colors={["#06121a", C.cyan, "#14081c", C.magenta]} seed={9} size={24} />}
      <Floor kind={ground} to={toGround} k={mix} scroll={scroll} f={f} glitch={glitch} />
      {ash &&
        Array.from({ length: 36 }, (_, i) => {
          const x = snap(rnd(i * 2.3) * 1960 - ((f * (1 + rnd(i))) % 200));
          const y = snap((rnd(i * 4.1) * 1100 + f * (2 + rnd(i * 3) * 3)) % 1100);
          return <rect key={i} x={((x % 2000) + 2000) % 2000 - 40} y={y} width={8} height={8} fill={i % 3 ? "#5a2020" : "#ff7a30"} opacity={0.7} />;
        })}
    </g>
  );
};
