import React from "react";
import { Rings, FloorPool, rnd, snap } from "../far/art";
import { Actor, C, FLOOR, Mace, Soldier, Villager, idle, walk, run } from "./chars";
import { Backdrop, Base, CaveWall, Campfire, DeepTown, Forge, House, SkyCracks, Floor, Sky } from "./env";
import { Bolt, Burst, FloatBlocks, GlitchBars, GroundWave, Motes, RingPulse, Shield } from "./fx";
import { Dust, Ctx, L, LE, PopBlock, ShotOut, Streaks, Zombie, pan, pop, wph } from "./shotkit";
import { fearAt, lvAt } from "./timeline";

const SCARF_AT = 452;
const hasScarf = (f: number) => f >= SCARF_AT;
const wemSize = (f: number) => 0.92 + 0.035 * (Math.min(lvAt(f), 9) - 1);

/** The Echo (Wemmbu's fear for Eggchan) behind the hero. Returns null when there is no fear. */
export const EchoFear: React.FC<{ f: number; x: number; k?: number }> = ({ f, x, k = 1 }) => {
  const e = fearAt(f) * k;
  if (e < 0.05) return null;
  return (
    <g>
      {[480, 320].map((r, i) => (
        <circle key={r} cx={x} cy={FLOOR - 300 * e} r={r * e} fill={C.violet} opacity={0.05 + i * 0.05} />
      ))}
      <Actor who="echo" x={x} f={f} s={e} sy={1.25} pose={{ armL: 14, armR: 14, lean: -2, breath: 0.7, legL: 34, legR: 34 }} />
    </g>
  );
};

const sit = (f: number, seed = 0) => ({ ...idle(f, seed), legL: -52, legR: -52, armL: 18, armR: 18 });

/** ---------- CH1 ---------- */
const s11 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const giveE = LE(t, [58, 78], [12, 78]) * (t < 100 ? 1 : 0) + (t >= 100 ? LE(t, [100, 118], [78, 12]) : 0);
  const toMouth = LE(t, [92, 110], [12, 150]);
  return {
    cam: pan(c, 1.0, 1.07, 960, 600),
    world: (
      <g>
        <Backdrop atmo="dusk" ground="grass" f={f} stars sun={{ x: 1560, y: 700, r: 44 }} scroll={0} />
        <Campfire x={960} f={f} />
        <Actor who="wemmbu" x={830} f={f} sy={0.76} s={0.92} bread={t >= 88} pose={{ ...sit(f), armR: t < 88 ? 12 : toMouth, brow: 0.0, mouth: 0.7, holdRotR: 10 }} />
        <Actor who="eggchan" x={1090} f={f} flip sy={0.76} s={0.92} bread={t < 88} pose={{ ...sit(f, 2), armR: giveE, mouth: 1, holdRotR: 10 }} />
        {t >= 88 && t < 100 && <Burst cx={900} cy={560} t={t - 88} n={10} colors={[C.fireHot, C.fire]} speed={6} life={12} gravity={0} />}
      </g>
    ),
  };
};

const s12 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const v = 7;
  const scroll = v * (t < 30 ? (t * t) / 60 : t - 15);
  const amp = L(t, [0, 24], [0, 1]);
  const p = wph(f);
  return {
    cam: pan(c, 1.0, 1.0, 960, 560),
    world: (
      <g>
        <Backdrop atmo="dusk" ground="grass" f={f} stars sun={{ x: 1560, y: 700, r: 44 }} scroll={scroll} />
        <Campfire x={960 - scroll} f={f} />
        <Actor who="wemmbu" x={800} f={f} s={0.92} pose={{ ...walk(p, amp, f), mouth: 0.6 }} />
        <Actor who="eggchan" x={950} f={f} s={0.92} pose={{ ...walk(p + 1.3, amp, f), mouth: 0.9 }} />
      </g>
    ),
  };
};

const s13a = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const handoff = t >= 14;
  const reach = LE(t, [2, 12], [10, 80]);
  return {
    cam: { z: 1.38, cx: 960, cy: 560 },
    world: (
      <g>
        <Backdrop atmo="night" ground="grass" f={f} stars moon trees="live" />
        <Rings cx={960} cy={520} radii={[360, 240, 130]} color={C.fire} base={0.07} step={0.05} />
        <FloorPool cx={960} y={FLOOR + 2} color={C.fire} w={360} />
        <Actor who="eggchan" x={830} f={f} s={0.95} torch={!handoff} pose={{ ...idle(f), armR: reach, holdRotR: 0, mouth: 1 }} />
        <Actor who="wemmbu" x={1100} f={f} flip s={0.95} torch={handoff} pose={{ ...idle(f), armR: handoff ? 40 : 12, holdRotR: 0, mouth: 0.8 }} />
      </g>
    ),
  };
};

const s13b = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const blocks = [0, 1, 2, 3, 4, 5];
  const swing = (k: number) => 40 + Math.sin(t * 0.7 + k) * 40;
  return {
    cam: { z: 1.22, cx: 980, cy: 600 },
    world: (
      <g>
        <Backdrop atmo="dusk" ground="grass" f={f} stars trees="live" />
        <Actor who="wemmbu" x={760} f={f} s={0.92} pose={{ ...idle(f), armR: swing(0), mouth: 0.8 }} />
        <Actor who="eggchan" x={1200} f={f} flip s={0.92} pose={{ ...idle(f), armR: swing(2), mouth: 1 }} />
        {blocks.map((i) => {
          const col = i % 3;
          const row = Math.floor(i / 3);
          return <PopBlock key={i} x={880 + col * 80} y={FLOOR - 80 - row * 80} t={t} at={2 + i * 4} />;
        })}
      </g>
    ),
  };
};

const s13c = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const p = wph(f, 0.7);
  const scroll = f * 22;
  return {
    cam: { z: 1.1, cx: 960, cy: 560 },
    shake: 3,
    world: (
      <g>
        <Backdrop atmo="night" ground="grass" f={f} stars moon scroll={scroll} />
        <Dust f={f} speed={26} color="#3a3a52" />
        <Zombie x={220 + Math.sin(t * 0.4) * 10} f={f} k={1.1} />
        <Actor who="wemmbu" x={700} f={f} s={0.92} pose={{ ...run(p, f), armR: 70 + Math.sin(p) * 6, brow: 0.3, mouth: -0.8 }} />
        <Actor who="eggchan" x={880} f={f} s={0.92} pose={{ ...run(p + 0.4, f), armL: 85, brow: 0.2, mouth: -0.4 }} />
      </g>
    ),
  };
};

const PLAYER_HUES = ["#3a6a9a", "#9a3a3a", "#5a8a3a", "#8a5a9a"];

const s14 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const wsz = wemSize(f);
  const eggX = LE(t, [70, 88], [640, 690]);
  const squash = t >= 92 && t < 102 ? 1 + 0.09 * Math.sin(((t - 92) / 10) * Math.PI) : 1;
  const bursts = [20, 50, 80].filter((b) => t >= b && t < b + 26);
  return {
    cam: pan(c, 1.0, 1.12, 860, 580, 760, 570),
    world: (
      <g>
        <Backdrop atmo="dusk" ground="grass" f={f} stars sun={{ x: 1560, y: 700, r: 44 }} />
        {PLAYER_HUES.map((h, i) => (
          <Villager key={i} x={1000 + i * 120 + t * 9} y={FLOOR - 6} f={f + i * 5} k={0.82} hue={h} />
        ))}
        <Actor who="eggchan" x={eggX} f={f} s={0.92} pose={{ ...idle(f, 1), armR: t >= 84 && t < 104 ? 105 : 12, mouth: 1, look: 0.5 }} />
        <Actor who="wemmbu" x={800} f={f} s={wsz} sy={squash} sx={2 - squash} scarf={hasScarf(f)} pose={{ ...idle(f), brow: t < 20 ? 0.5 : 0.1, mouth: t < 20 ? -0.4 : 0.6 }} />
        {bursts.map((b) => (
          <Burst key={b} cx={800} cy={560} t={t - b} n={26} colors={[C.gold, C.fireHot, C.white]} speed={14} life={26} seed={b} />
        ))}
        {t >= 92 && <Burst cx={800} cy={520} t={t - 92} n={22} colors={[C.violet, C.lav, C.white]} speed={10} life={24} seed={7} />}
      </g>
    ),
  };
};

const s15 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const out = L(t, [0, 60], [0, 1]);
  const mixk = LE(t, [20, 85], [0, 1]);
  return {
    cam: pan(c, 1.12, 1.0, 880, 570, 960, 560),
    world: (
      <g>
        <Backdrop atmo="dusk" toAtmo="ruin" mix={mixk} ground="grass" toGround="ruin" f={f} stars sun={{ x: 1560, y: 700, r: 44 }} trees={t < 55 ? "live" : "dead"} ash={t > 50} />
        <Campfire x={960} f={f} out={out} />
        <Actor who="eggchan" x={700} f={f} s={0.92} scarf={false} pose={{ ...idle(f, 1), brow: L(t, [0, 60], [0, 0.5]), mouth: L(t, [0, 40], [0.8, -0.4]), look: 0.6 }} />
        <Actor who="wemmbu" x={830} f={f} s={wemSize(f)} scarf pose={{ ...idle(f), brow: L(t, [0, 60], [0.1, 0.6]), mouth: L(t, [0, 40], [0.6, -0.5]), look: 0.6 }} />
      </g>
    ),
  };
};

/** ---------- CH2 ---------- */
const DistantArmy: React.FC<{ f: number; x0: number; k: number; speed: number }> = ({ f, x0, k, speed }) => (
  <g opacity={0.9}>
    {Array.from({ length: 10 }, (_, i) => {
      const x = x0 + i * 60 * k - f * speed + Math.sin(f * 0.1 + i) * 2;
      return <rect key={i} x={snap(x)} y={FLOOR - 140 * k} width={32 * k} height={140 * k} fill="#240810" stroke="#000" strokeWidth={3} />;
    })}
  </g>
);

const s21 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  return {
    cam: pan(c, 1.0, 1.1, 960, 560, 1100, 560),
    world: (
      <g>
        <Backdrop atmo="ruin" ground="ruin" f={f} stars={false} trees="dead" ash scroll={0} hills={["#1a0a14", "#30101c"]} />
        <Base x={1550} ruined />
        <Campfire x={960} f={f} out={1} />
        <DistantArmy f={t} x0={1500} k={0.28} speed={0.5} />
        <EchoFear f={f} x={420} />
        <Actor who="eggchan" x={660} f={f} s={0.92} pose={{ ...idle(f, 1), brow: 0.5, mouth: -0.5, look: 0.6 }} />
        <Actor who="wemmbu" x={800} f={f} s={wemSize(f)} scarf pose={{ ...idle(f), brow: 0.6, mouth: -0.6, look: 0.6 }} />
      </g>
    ),
  };
};

const s22 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const rows = [
    { k: 0.7, y: FLOOR - 40, sp: 7, n: 16, gap: 150 },
    { k: 0.85, y: FLOOR - 10, sp: 8.5, n: 15, gap: 150 },
    { k: 1.05, y: FLOOR + 30, sp: 10, n: 14, gap: 170 },
  ];
  return {
    cam: pan(c, 1.0, 1.06, 960, 560, 920, 560),
    shake: 2.5,
    world: (
      <g>
        <Backdrop atmo="army" ground="battle" f={f} trees="none" ash hills={["#200810", "#3a0c18"]} />
        {rows.map((r, ri) => (
          <g key={ri}>
            {Array.from({ length: r.n }, (_, i) => {
              const span = r.n * r.gap;
              const x = ((((r.n - i) * r.gap + 1900 - t * r.sp) % span) + span) % span - 200;
              return <Soldier key={i} x={snap(x)} y={r.y} f={f} k={r.k} phase={i * 0.9 + ri} flag={i % 5 === 0} />;
            })}
          </g>
        ))}
        <Dust f={f} speed={14} color="#4a1a22" y={FLOOR + 30} h={90} />
      </g>
    ),
  };
};

const s23a = (c: Ctx): ShotOut => {
  const { t } = c;
  const sh = Math.sin(t * 1.6) * 3;
  return {
    cam: { z: 1.0, cx: 960, cy: 540 },
    world: (
      <g>
        <Sky atmo="ruin" />
        <rect x={-100} y={FLOOR - 20} width={2200} height={400} fill="#1a0a10" />
        <g transform={`translate(${sh} 0)`}>
          <rect x={480} y={140} width={960} height={FLOOR - 140} fill="#3a2418" stroke="#0a0608" strokeWidth={10} />
          {[0, 1, 2, 3, 4].map((i) => (
            <rect key={i} x={480} y={140 + i * 130} width={960} height={10} fill="#0a0608" opacity={0.5} />
          ))}
          <rect x={780} y={380} width={360} height={FLOOR - 380} fill="#050308" stroke="#0a0608" strokeWidth={10} />
          <rect x={780} y={380} width={50} height={FLOOR - 380} fill="#5a3a22" stroke="#0a0608" strokeWidth={6} />
          {t >= 6 && (
            <g>
              <rect x={886} y={560} width={34} height={44} fill="#ffffff" />
              <rect x={896} y={576} width={14} height={20} fill="#1a1a1a" />
              <rect x={956} y={560} width={34} height={44} fill="#ffffff" />
              <rect x={966} y={576} width={14} height={20} fill="#1a1a1a" />
            </g>
          )}
        </g>
      </g>
    ),
  };
};

const s23b = (c: Ctx): ShotOut => {
  const { f } = c;
  return {
    cam: pan(c, 1.0, 1.07, 940, 560, 1000, 560),
    world: (
      <g>
        <Backdrop atmo="ruin" ground="ruin" f={f} trees="dead" ash hills={["#1a0a14", "#30101c"]} />
        <House x={420} ruined k={1.1} />
        <House x={900} ruined k={0.9} />
        <House x={1550} ruined k={1.2} />
        {/* empty well */}
        <rect x={1180} y={FLOOR - 70} width={110} height={70} fill="#2a2a38" stroke="#0a0608" strokeWidth={6} />
        <rect x={1190} y={FLOOR - 150} width={10} height={80} fill="#4a3a2a" />
        <rect x={1270} y={FLOOR - 150} width={10} height={80} fill="#4a3a2a" />
        <rect x={1180} y={FLOOR - 160} width={110} height={14} fill="#4a3a2a" />
        <Dust f={f} speed={5} color="#4a2a30" y={FLOOR - 30} h={200} count={22} />
      </g>
    ),
  };
};

const s24 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const mixk = LE(t, [0, 100], [0, 1]);
  const spokeX = 1440;
  const hillY = FLOOR - 120;
  const sz = 0.9;
  const handX = spokeX + 62 * sz;
  const handY = hillY - 362 * sz;
  return {
    cam: pan(c, 1.0, 1.28, 960, 560, 1320, 480),
    shake: L(t, [0, 120], [0, 5]),
    world: (
      <g>
        <Backdrop atmo="ruin" toAtmo="null" mix={mixk} ground="ruin" toGround="null" f={f} trees="dead" hills={["#1a0a14", "#06121a"]} glitch={L(t, [20, 110], [0, 0.7])} floatBlocks={t > 40} />
        {/* hill */}
        <rect x={1240} y={hillY} width={420} height={FLOOR - hillY} fill="#14081c" stroke={C.cyan} strokeWidth={6} />
        <rect x={1290} y={hillY - 40} width={320} height={40} fill="#14081c" stroke={C.cyan} strokeWidth={6} />
        <Rings cx={handX} cy={handY} radii={[330, 220, 130, 70]} color={C.cyan} base={0.06 + 0.04 * Math.sin(t * 0.3)} step={0.04} />
        <Rings cx={handX} cy={handY} radii={[200, 110]} color={C.magenta} base={0.05} step={0.05} />
        <Actor who="spoke" x={spokeX} y={hillY} f={f} flip s={sz} totem corrupt={L(t, [30, 110], [0, 0.6])} pose={{ ...idle(f), armL: 168, brow: -0.3, mouth: 0.2 }} />
        <GlitchBars f={f} amt={L(t, [30, 120], [0, 0.8])} y0={120} y1={700} />
        <EchoFear f={f} x={200} k={0.9} />
        <Actor who="eggchan" x={560} f={f} s={0.6} pose={{ ...idle(f, 1), brow: 0.6, mouth: -0.6, look: 0.8 }} />
        <Actor who="wemmbu" x={420} f={f} s={0.64} scarf pose={{ ...idle(f), brow: 0.2, mouth: -0.4, look: 0.8 }} />
      </g>
    ),
  };
};

const s25 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const crack = L(t, [6, 32], [0, 1]);
  const snapped = t >= 34;
  const fall = snapped ? (t - 34) * (t - 34) * 0.9 : 0;
  const tremble = snapped ? 0 : Math.sin(t * 2.3) * 3 * crack;
  const cp = [
    [-30, -60],
    [-6, -90],
    [-20, -126],
    [14, -160],
    [-2, -200],
    [30, -240],
  ];
  const shown = cp.slice(0, Math.max(2, Math.ceil(cp.length * crack)));
  return {
    cam: pan(c, 1.0, 1.1, 960, 540),
    world: (
      <g>
        <rect x={-300} y={-300} width={2600} height={1800} fill="#10060a" />
        <Rings cx={960} cy={540} radii={[480, 320, 180]} color={C.crimson} base={0.04} step={0.03} />
        <g transform={`translate(${960 + tremble} 560) rotate(18)`}>
          {/* hand */}
          <rect x={-34} y={110} width={68} height={70} fill="#7a4ad8" stroke="#12082e" strokeWidth={8} />
          <rect x={-34} y={130} width={68} height={8} fill="#5a30a8" />
          {/* handle and guard */}
          <rect x={-14} y={100} width={28} height={110} fill="#4a2a10" stroke={C.outline} strokeWidth={6} />
          <rect x={-100} y={72} width={200} height={32} fill="#8a8aa0" stroke={C.outline} strokeWidth={8} />
          {/* blade */}
          <rect x={-34} y={-290} width={68} height={366} fill="#a8aec4" stroke={C.outline} strokeWidth={8} />
          <rect x={-8} y={-270} width={16} height={330} fill="#d8dcee" />
          {!snapped ? (
            <polyline points={shown.map((p) => `${p[0]},${p[1] + 60}`).join(" ")} fill="none" stroke={C.cyan} strokeWidth={8} />
          ) : (
            <g transform={`translate(${fall * 0.6} ${fall}) rotate(${fall * 0.4})`}>
              <polygon points="-34,-170 34,-210 34,-296 -34,-296" fill="#a8aec4" stroke={C.outline} strokeWidth={8} />
            </g>
          )}
        </g>
        {snapped && t < 44 && <Burst cx={1040} cy={420} t={t - 34} n={16} colors={["#a8aec4", C.cyan, C.white]} speed={8} life={14} gravity={1} />}
        <EchoFear f={f} x={300} k={0.8} />
      </g>
    ),
    dark: L(t, [40, 50], [0, 0.35]),
  };
};

/** ---------- CH3 ---------- */
const CaveArch: React.FC<{ x: number; f: number; glow?: number }> = ({ x, f, glow = 0.6 }) => (
  <g>
    <Rings cx={x} cy={600} radii={[420, 280, 160]} color={C.gold} base={0.05 * glow} step={0.05 * glow} />
    <rect x={x - 220} y={300} width={440} height={FLOOR - 300} fill="#20183a" stroke="#0a0618" strokeWidth={8} />
    <rect x={x - 130} y={420} width={260} height={FLOOR - 420} fill="#02010a" />
    <rect x={x - 250} y={260} width={500} height={60} fill="#2c2250" stroke="#0a0618" strokeWidth={8} />
    <rect x={x - 220} y={300} width={90} height={FLOOR - 300} fill="#2c2250" stroke="#0a0618" strokeWidth={6} />
    <rect x={x + 130} y={300} width={90} height={FLOOR - 300} fill="#2c2250" stroke="#0a0618" strokeWidth={6} />
    <rect x={x - 20} y={440} width={40} height={14} fill={C.gold} opacity={0.5 + 0.4 * Math.abs(Math.sin(f * 0.1))} />
  </g>
);

const s31 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const turned = t >= 36 && t < 62;
  const walking = t >= 62;
  const wx = walking ? LE(t, [62, 100], [760, 1400]) : 760;
  const p = wph(f);
  return {
    cam: pan(c, 1.0, 1.12, 900, 560, 1150, 560),
    world: (
      <g>
        <Backdrop atmo="night" ground="stone" f={f} stars moon trees="none" hills={["#0c0a1c", "#14102c"]} />
        <CaveArch x={1520} f={f} />
        <Actor who="halastair" x={1520} f={f} flip s={0.95} pose={{ ...idle(f), armR: 78, brow: 0.0 }} />
        <Actor who="eggchan" x={560} f={f} s={0.92} pose={{ ...idle(f, 1), brow: 0.5, mouth: t > 44 && t < 70 ? 1 : 0.2, dy: t > 42 && t < 60 ? -Math.abs(Math.sin((t - 42) * 0.35)) * 10 : 0 }} />
        <EchoFear f={f} x={300} k={0.6} />
        <Actor
          who="wemmbu"
          x={wx}
          f={f}
          s={wemSize(f)}
          scarf
          flip={turned}
          alpha={L(wx, [1330, 1420], [1, 0.05])}
          pose={walking ? { ...walk(p, 1, f), brow: 0.2, mouth: -0.2 } : { ...idle(f), brow: turned ? 0.7 : 0.3, mouth: turned ? -0.5 : -0.2 }}
        />
      </g>
    ),
  };
};

const s32 = (c: Ctx): ShotOut => {
  const { f } = c;
  const scroll = f * 5;
  const p = wph(f, 0.3);
  return {
    cam: pan(c, 1.0, 1.1, 960, 540, 960, 620),
    world: (
      <g>
        <Sky atmo="cave" />
        <DeepTown scroll={scroll} f={f} />
        <CaveWall scroll={scroll} f={f} />
        <Floor kind="stone" scroll={scroll} f={f} />
        <Dust f={f} speed={5} y={FLOOR - 30} h={400} count={16} color="#3a2a5a" />
        <Actor who="halastair" x={1060} f={f} s={0.95} pose={{ ...walk(p, 0.5, f), brow: 0 }} />
        <Actor who="wemmbu" x={760} f={f} s={wemSize(f)} scarf pose={{ ...walk(p + 0.5, 0.8, f), brow: 0.3, look: 0.6 }} />
      </g>
    ),
  };
};

const Pillars: React.FC<{ f: number; xs: number[] }> = ({ f, xs }) => (
  <g>
    {xs.map((x, i) => (
      <g key={i}>
        <rect x={x - 70} y={-100} width={140} height={FLOOR + 100} fill="#140a32" stroke="#0a0618" strokeWidth={8} />
        {[0, 1, 2, 3, 4, 5, 6].map((j) => (
          <rect key={j} x={x - 70} y={80 + j * 100} width={140} height={14} fill={C.gold} opacity={0.35 + 0.25 * Math.abs(Math.sin(f * 0.04 + j + i))} />
        ))}
      </g>
    ))}
  </g>
);

const RuneFloor: React.FC<{ cx: number; f: number }> = ({ cx, f }) => (
  <g fill="none" stroke={C.gold} strokeWidth={6}>
    {[560, 400, 250].map((r, i) => (
      <ellipse key={r} cx={cx} cy={FLOOR + 6} rx={r} ry={r / 9} opacity={0.45} strokeDasharray={i === 1 ? "40 24" : undefined} strokeDashoffset={f * (i % 2 ? 2 : -2)} />
    ))}
  </g>
);

const chamberBack = (f: number, forgeX: number, glow: number, scroll = 0, core = true) => (
  <g>
    <Sky atmo="chamber" />
    <Pillars f={f} xs={[160, 520, forgeX + 560, forgeX + 900]} />
    <Floor kind="gold" scroll={scroll} f={f} />
    <RuneFloor cx={forgeX} f={f} />
    <Forge cx={forgeX} f={f} glow={glow} core={core} />
    <FloatBlocks f={f} cx={forgeX} cy={420} spread={640} count={18} seed={4} />
    <Motes f={f} y0={80} h={720} count={34} color={C.gold} seed={11} />
  </g>
);

const s33 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const p = wph(f, 0.28);
  const amp = L(t, [70, 110], [1, 0]);
  const hx = LE(t, [0, 110], [520, 860]);
  const wx = LE(t, [0, 110], [330, 690]);
  return {
    cam: pan(c, 1.0, 1.32, 800, 540, 1180, 500),
    world: (
      <g>
        {chamberBack(f, 1260, 0.5)}
        <Actor who="halastair" x={hx} f={f} s={0.7} pose={{ ...walk(p, amp * 0.6, f), brow: 0 }} />
        <Actor who="wemmbu" x={wx} f={f} s={0.72} scarf pose={{ ...walk(p + 0.4, amp * 0.8, f), brow: 0.4, look: 0.8, mouth: -0.2 }} />
      </g>
    ),
  };
};

const s34 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const spread = L(t, [4, 24], [10, 62]) + (t > 56 ? L(t, [56, 76], [0, 12]) : 0);
  return {
    cam: pan(c, 1.3, 1.38, 1060, 540, 1100, 540),
    world: (
      <g>
        {chamberBack(f, 1620, L(t, [0, 90], [0.5, 0.75]))}
        <Actor who="halastair" x={1220} f={f} flip s={0.98} pose={{ ...idle(f), armL: spread, armR: spread, brow: 0 }} />
        <Actor who="wemmbu" x={800} f={f} s={0.98} scarf pose={{ ...idle(f), brow: 0.5, mouth: -0.2, look: 0.6 }} />
      </g>
    ),
  };
};

const s35a = (c: Ctx): ShotOut => {
  const { f } = c;
  return {
    cam: { z: 1.3, cx: 1000, cy: 580 },
    world: (
      <g>
        <Backdrop atmo="dusk" ground="grass" f={f} stars sun={{ x: 1500, y: 700, r: 44 }} />
        <Campfire x={820} f={f} />
        <Actor who="eggchan" x={1120} f={f} flip s={0.98} bread pose={{ ...idle(f, 1), armR: 80, mouth: 1, holdRotR: 10 }} />
        <Motes f={f} y0={200} h={600} count={22} color={C.fireHot} seed={2} />
        <g fill="none" stroke={C.gold} strokeWidth={14} opacity={0.6}>
          <rect x={-60} y={20} width={2040} height={1040} />
        </g>
      </g>
    ),
  };
};

const s35b = (c: Ctx): ShotOut => {
  const { t, f } = c;
  return {
    cam: pan(c, 1.0, 1.08, 960, 540),
    shake: 6,
    world: (
      <g>
        <Backdrop atmo="ruin" toAtmo="null" mix={0.7} ground="ruin" toGround="null" f={f} trees="dead" glitch={0.6} floatBlocks hills={["#1a0a14", "#06121a"]} />
        <House x={500} ruined k={1.1} />
        <House x={1300} ruined k={1.3} />
        <SkyCracks f={f} amt={1} cx={960} cy={300} />
        {Array.from({ length: 12 }, (_, i) => (
          <rect key={i} x={snap(300 + rnd(i * 3.1) * 1300)} y={snap(((rnd(i * 5.3) * 900 + t * 18) % 900) + 60)} width={16} height={16} fill={i % 2 ? "#3a2a2a" : C.cyan} />
        ))}
        <GlitchBars f={f} amt={0.8} />
      </g>
    ),
  };
};

const s36 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const glow = LE(t, [0, 80], [0.6, 1.2]);
  return {
    cam: pan(c, 1.5, 1.66, 880, 560, 920, 540),
    shake: L(t, [50, 90], [0, 5]),
    world: (
      <g>
        {chamberBack(f, 1480, glow)}
        <Actor who="halastair" x={1180} f={f} flip s={0.9} pose={{ ...idle(f), brow: 0 }} />
        <Actor who="wemmbu" x={820} f={f} s={1.0} scarf pose={{ ...idle(f), armL: 40, armR: 40, brow: L(t, [40, 60], [0.5, -0.4]), mouth: t > 50 && t < 88 ? 0.3 + Math.sin(t) * 0.3 : -0.2, look: 0.3 }} />
        {t > 50 && [0, 1, 2].map((i) => <Bolt key={i} x1={1480} y1={470} x2={1100 + i * 280} y2={FLOOR} f={f + i * 5} seed={i * 7} />)}
      </g>
    ),
  };
};

/** ---------- CH4 ---------- */
const s41 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const grow = LE(t, [0, 120], [0.4, 1.6]);
  const cx = 1100;
  return {
    cam: pan(c, 1.0, 1.12, 1100, 540),
    shake: L(t, [0, 120], [2, 14]),
    world: (
      <g>
        <Sky atmo="chamber" />
        <Pillars f={f} xs={[160, 520, 1660, 1900]} />
        <Floor kind="gold" f={f} />
        <RuneFloor cx={cx} f={f} />
        <Forge cx={cx} f={f} glow={1.1} />
        <FloatBlocks f={f} cx={cx} cy={430} spread={L(t, [0, 120], [760, 280])} count={22} seed={4} rise={L(t, [0, 120], [0, 120])} />
        {/* energy ball swelling above the core */}
        <g>
          {[1, 0.7, 0.45].map((k, i) => (
            <circle key={i} cx={cx} cy={470} r={70 * grow * k} fill={i % 2 ? C.gold : C.violet} opacity={0.12 + i * 0.1} />
          ))}
        </g>
        {[0, 1, 2, 3, 4].map((i) => (
          <Bolt key={i} x1={cx} y1={470} x2={cx + Math.cos(i * 1.4 + t * 0.05) * 700} y2={i % 2 ? FLOOR : 160 + i * 40} f={f + i * 3} seed={i * 5} w={i % 2 ? 14 : 10} color={i % 2 ? C.gold : C.violet} />
        ))}
        <Motes f={f} y0={80} h={720} count={40} color={C.gold} seed={21} speed={3} />
        <Actor who="wemmbu" x={700} f={f} s={0.84} scarf pose={{ ...idle(f), armL: 30, armR: 30, brow: -0.2, mouth: 0.2 }} />
        <Actor who="halastair" x={1560} f={f} flip s={0.84} pose={{ ...idle(f), armL: 70, armR: 70 }} />
      </g>
    ),
  };
};

const s42 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const cx = 1100;
  const hit = t - 20;
  const fly = LE(t, [24, 58], [0, 1]);
  const mx = cx + (730 - cx) * fly;
  const my = 360 + (560 - 360) * fly;
  const ms = 2.3 - 1.25 * fly;
  const rot = 10 + 20 * fly;
  const equipped = t >= 58;
  return {
    cam: pan(c, 1.18, 1.1, 1000, 500, 900, 520),
    world: (
      <g>
        <Sky atmo="chamber" />
        <Pillars f={f} xs={[160, 520, 1660, 1900]} />
        <Floor kind="gold" f={f} />
        <RuneFloor cx={cx} f={f} />
        <Forge cx={cx} f={f} glow={L(t, [20, 60], [1.4, 0.3])} core={t < 20} />
        <FloatBlocks f={f} cx={cx} cy={430} spread={500} count={14} seed={4} />
        {t < 20 && <circle cx={cx} cy={470} r={L(t, [0, 20], [100, 240])} fill={C.white} opacity={0.9} />}
        <RingPulse cx={cx} cy={470} t={hit} color={C.white} max={900} count={3} life={26} w={14} />
        <RingPulse cx={cx} cy={470} t={hit - 3} color={C.gold} max={700} count={2} life={26} w={10} />
        <Burst cx={cx} cy={470} t={hit} n={70} speed={22} life={40} seed={3} />
        <GroundWave cx={cx} y={FLOOR} t={hit} color={C.gold} />
        {t >= 22 && !equipped && (
          <g transform={`translate(${mx} ${my}) rotate(${rot})`}>
            <Mace f={f} form={1} scale={ms} />
          </g>
        )}
        <Actor who="wemmbu" x={700} f={f} s={0.9} scarf mace={equipped ? 1 : 0} pose={{ ...idle(f), armR: L(t, [50, 60], [30, 40]), armL: 40, brow: -0.5, mouth: 0.5, holdRotR: 20 }} />
        <Actor who="halastair" x={1560} f={f} flip s={0.9} pose={{ ...idle(f) }} />
      </g>
    ),
  };
};

const forgeFloor = (f: number, glow = 0.25) => (
  <g>
    <Sky atmo="chamber" />
    <Pillars f={f} xs={[160, 520, 1660, 1900]} />
    <Floor kind="gold" f={f} />
    <RuneFloor cx={1100} f={f} />
    <Forge cx={1100} f={f} glow={glow} core={false} />
  </g>
);

const s43a = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const sw = LE(t, [0, 10], [170, 40]);
  return {
    cam: { z: 1.12, cx: 960, cy: 560 },
    world: (
      <g>
        {forgeFloor(f)}
        <RingPulse cx={920} cy={600} t={t - 6} color={C.gold} max={900} count={2} life={22} w={16} squash={1.7} />
        <RingPulse cx={920} cy={600} t={t - 4} color={C.violet} max={760} count={3} life={22} w={22} squash={1.5} />
        <GroundWave cx={920} y={FLOOR} t={t - 6} color={C.violet} max={1300} />
        <Actor who="wemmbu" x={700} f={f} s={0.95} scarf mace={1} pose={{ ...idle(f), armR: sw, brow: -0.5, mouth: 0.4, holdRotR: LE(t, [0, 10], [-10, 70]), lean: 6 }} />
      </g>
    ),
  };
};

const s43b = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const r = 250 * pop(t, 2);
  const bx = 1700 - LE(t, [0, 14], [0, 880]);
  return {
    cam: { z: 1.12, cx: 900, cy: 560 },
    world: (
      <g>
        {forgeFloor(f)}
        {t < 14 && <rect x={bx} y={FLOOR - 150} width={80} height={80} fill="#4a2a1a" stroke={C.outline} strokeWidth={6} />}
        <Actor who="wemmbu" x={700} f={f} s={0.95} scarf mace={1} pose={{ ...idle(f), armR: 60, armL: 60, brow: -0.4, mouth: 0.2, holdRotR: 20 }} />
        <Shield cx={720} cy={620} r={r} f={f} />
        <Burst cx={810} cy={FLOOR - 110} t={t - 14} n={22} colors={["#4a2a1a", C.gold, C.white]} speed={12} life={18} seed={5} />
      </g>
    ),
  };
};

const s43c = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const x = LE(t, [0, 30], [200, 1700]);
  return {
    cam: { z: 1.0, cx: 960, cy: 560 },
    world: (
      <g>
        {forgeFloor(f)}
        <Streaks f={f} color={C.lav} speed={70} />
        {[4, 8, 12].map((d, i) => (
          <Actor key={i} who="wemmbu" x={LE(Math.max(0, t - d), [0, 30], [200, 1700])} f={f} s={0.95} scarf alpha={0.4 - i * 0.1} pose={{ ...run(wph(f, 0.8), f), lean: 16 }} />
        ))}
        <Actor who="wemmbu" x={x} f={f} s={0.95} scarf mace={1} pose={{ ...run(wph(f, 0.8), f), lean: 16, holdRotR: 70, brow: -0.5 }} />
        <Burst cx={x - 80} cy={FLOOR - 40} t={t % 6} n={8} colors={[C.violet, C.gold]} speed={8} life={8} gravity={0} seed={t} />
      </g>
    ),
  };
};

const s44 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const leave = t >= 66;
  const wx = leave ? 780 - (t - 66) * 14 : 780;
  const p = wph(f, 0.34);
  return {
    cam: pan(c, 1.15, 1.04, 1040, 540, 960, 540),
    world: (
      <g>
        {forgeFloor(f, L(t, [60, 120], [0.35, 0.15]))}
        <Actor who="halastair" x={1180} f={f} flip s={0.98} pose={{ ...idle(f), armR: t < 30 ? 12 : 60, brow: 0 }} />
        <Actor who="wemmbu" x={wx} f={f} s={0.98} scarf mace={1} flip={leave} pose={leave ? { ...walk(p, 1, f), holdRotR: 20, brow: -0.2 } : { ...idle(f), brow: -0.3, mouth: 0.1, holdRotR: 20 }} />
        {/* the item stays visible: scarf glow rings under him */}
        <Rings cx={wx} cy={FLOOR - 160} radii={[200, 130]} color={C.violet} base={0.06} step={0.05} />
      </g>
    ),
  };
};

export const CH1_4: Record<string, (c: Ctx) => ShotOut> = {
  "1.1": s11,
  "1.2": s12,
  "1.3a": s13a,
  "1.3b": s13b,
  "1.3c": s13c,
  "1.4": s14,
  "1.5": s15,
  "2.1": s21,
  "2.2": s22,
  "2.3a": s23a,
  "2.3b": s23b,
  "2.4": s24,
  "2.5": s25,
  "3.1": s31,
  "3.2": s32,
  "3.3": s33,
  "3.4": s34,
  "3.5a": s35a,
  "3.5b": s35b,
  "3.6": s36,
  "4.1": s41,
  "4.2": s42,
  "4.3a": s43a,
  "4.3b": s43b,
  "4.3c": s43c,
  "4.4": s44,
};

