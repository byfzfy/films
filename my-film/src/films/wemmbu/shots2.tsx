import React from "react";
import { Rings, Tree, rnd, snap } from "../far/art";
import { Actor, C, FLOOR, Soldier, Villager, idle, run, walk } from "./chars";
import { Backdrop, Base, Campfire, Floor, FloatIsland, House, Portal, Sky, SkyCracks, SunDisc } from "./env";
import { Beam, Bolt, Burst, FloatBlocks, GlitchBars, GroundWave, Heart, Motes, RingPulse, Shield } from "./fx";
import { Bubble, Ctx, Dust, Elytra, L, LE, PopBlock, ShotOut, Streaks, pan, pop, wph } from "./shotkit";
import { EchoFear } from "./shots1";
import { fearAt } from "./timeline";

const sit = (f: number, seed = 0) => ({ ...idle(f, seed), legL: -52, legR: -52, armL: 18, armR: 18 });
const wemS = 1.0;

/** A rank of soldiers, standing. */
const Ranks: React.FC<{ f: number; x0: number; x1: number; flags?: boolean }> = ({ f, x0, x1, flags = true }) => {
  const rows = [
    { k: 0.7, y: FLOOR - 40, gap: 120 },
    { k: 0.85, y: FLOOR - 10, gap: 130 },
    { k: 1.05, y: FLOOR + 30, gap: 150 },
  ];
  return (
    <g>
      {rows.map((r, ri) => (
        <g key={ri}>
          {Array.from({ length: Math.floor((x1 - x0) / r.gap) }, (_, i) => (
            <Soldier key={i} x={x0 + i * r.gap + (ri % 2) * 40} y={r.y} f={f} k={r.k} phase={i + ri} flag={flags && i % 4 === 0} />
          ))}
        </g>
      ))}
    </g>
  );
};

const Dais: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <rect x={x - 200} y={FLOOR - 70} width={400} height={70} fill="#3a0c18" stroke={C.gold} strokeWidth={6} />
    <rect x={x - 130} y={FLOOR - 140} width={260} height={70} fill="#4a1020" stroke={C.gold} strokeWidth={6} />
    <rect x={x - 12} y={FLOOR - 420} width={10} height={280} fill="#2a1a10" />
    <rect x={x - 2} y={FLOOR - 420} width={110} height={70} fill={C.crimson} stroke={C.crimsonDark} strokeWidth={4} />
    <rect x={x + 26} y={FLOOR - 404} width={30} height={30} fill={C.gold} />
  </g>
);

/** ---------- CH5 ---------- */
const s51 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const wx = LE(t, [0, 130], [-80, 560]);
  const p = wph(f, 0.32);
  return {
    cam: pan(c, 1.0, 1.06, 960, 560, 1000, 560),
    world: (
      <g>
        <Backdrop atmo="battle" ground="battle" f={f} trees="none" ash hills={["#200810", "#3a0c18"]} />
        <Ranks f={f} x0={900} x1={1900} />
        <Dais x={1560} />
        <Actor who="clown" x={1560} y={FLOOR - 140} f={f} flip s={0.95} pose={{ ...idle(f), armL: 20, armR: 20, brow: -0.5, mouth: 0.5 }} />
        <EchoFear f={f} x={200} k={0.8} />
        <Actor who="wemmbu" x={wx} f={f} s={wemS} scarf mace={1} pose={{ ...walk(p, L(t, [100, 130], [1, 0.3]), f), brow: -0.5, mouth: -0.2, holdRotR: 20 }} />
      </g>
    ),
  };
};

const s52 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const shock = pop(t, 14, 7, 200);
  return {
    cam: pan(c, 1.9, 2.15, 1540, 470, 1520, 470),
    world: (
      <g>
        <Backdrop atmo="battle" ground="battle" f={f} trees="none" ash hills={["#200810", "#3a0c18"]} />
        <Dais x={1560} />
        <Actor who="clown" x={1560} y={FLOOR - 140} f={f} flip s={0.95} pose={{ ...idle(f), brow: L(t, [10, 22], [-0.4, 0.9]) * 1, mouth: L(t, [10, 24], [0.4, -0.8]), look: -1, eyeOpen: 1 + shock * 0.2, dy: -shock * 6 }} />
        <Rings cx={1000} cy={470} radii={[620, 440, 280]} color={C.violet} base={0.05 + 0.03 * Math.abs(Math.sin(f * 0.2))} step={0.04} />
      </g>
    ),
  };
};

const ArmyCharge: React.FC<{ f: number; t: number }> = ({ f, t }) => (
  <g>
    {[
      { k: 0.85, y: FLOOR - 10, n: 9 },
      { k: 1.05, y: FLOOR + 30, n: 8 },
    ].map((r, ri) => (
      <g key={ri}>
        {Array.from({ length: r.n }, (_, i) => (
          <Soldier key={i} x={snap(2300 + i * 130 - t * 36 - ri * 40)} y={r.y} f={f * 2} k={r.k} phase={i} flag={i % 4 === 0} />
        ))}
      </g>
    ))}
  </g>
);

const s53a = (c: Ctx): ShotOut => {
  const { t, f } = c;
  return {
    cam: { z: 1.0, cx: 960, cy: 560 },
    shake: 4,
    world: (
      <g>
        <Backdrop atmo="battle" ground="battle" f={f} trees="none" ash hills={["#200810", "#3a0c18"]} />
        <Actor who="wemmbu" x={340} f={f} s={wemS} scarf mace={1} pose={{ ...idle(f), brow: -0.6, mouth: -0.2, holdRotR: 20 }} />
        <ArmyCharge f={f} t={t} />
        <Dust f={f} speed={30} y={FLOOR + 30} h={90} color="#5a2a30" />
      </g>
    ),
  };
};

const s53b = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const up = LE(t, [0, 14], [40, 172]);
  return {
    cam: pan(c, 1.4, 1.55, 700, 520),
    world: (
      <g>
        <Backdrop atmo="battle" ground="battle" f={f} trees="none" hills={["#200810", "#3a0c18"]} />
        <Rings cx={700} cy={300} radii={[420, 280, 160]} color={C.violet} base={0.05 + t * 0.003} step={0.05} />
        <RingPulse cx={700} cy={300} t={t - 10} color={C.gold} max={700} count={2} life={20} />
        <Actor who="wemmbu" x={700} f={f} s={wemS} scarf mace={1} pose={{ ...idle(f), armR: up, holdRotR: 0, brow: -0.7, mouth: 0.5, legL: 30, legR: 30 }} />
        <Motes f={f} y0={100} h={700} count={20} color={C.gold} seed={31} speed={2} />
      </g>
    ),
  };
};

const s54 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const scroll = f * 24;
  const y = 470 + Math.sin(t * 0.09) * 36;
  const lean = 78 + Math.sin(t * 0.09) * 6;
  const rows = [
    { k: 0.5, y: FLOOR - 30, sp: 0.9, gap: 120 },
    { k: 0.7, y: FLOOR + 10, sp: 1.0, gap: 140 },
  ];
  return {
    cam: pan(c, 1.0, 1.1, 960, 540, 1000, 540),
    shake: 2,
    world: (
      <g>
        <Backdrop atmo="battle" ground="battle" f={f} trees="none" scroll={scroll} hills={["#200810", "#3a0c18"]} ash />
        {rows.map((r, ri) => (
          <g key={ri}>
            {Array.from({ length: 24 }, (_, i) => {
              const span = 24 * r.gap;
              const x = ((((i * r.gap - scroll * r.sp) % span) + span) % span) - 200;
              return <Soldier key={i} x={snap(x)} y={r.y} f={f} k={r.k} phase={i} flag={i % 6 === 0} spear={false} />;
            })}
          </g>
        ))}
        {/* arrows rising from the ground, deflected by a violet barrier */}
        {Array.from({ length: 7 }, (_, i) => {
          const u = ((t * 0.04 + i * 0.37) % 1);
          const ax = snap(1700 - u * 760 - i * 40);
          const ay = FLOOR - u * 340 - (i % 3) * 20;
          return <rect key={i} x={ax} y={ay} width={72} height={6} fill="#c8c8d8" transform={`rotate(-25 ${ax} ${ay})`} />;
        })}
        <Streaks f={f} color={C.lav} speed={80} y0={180} y1={700} />
        <g transform={`translate(960 ${y}) rotate(${lean}) scale(0.9)`}>
          <Elytra f={f} />
        </g>
        <Actor who="wemmbu" x={960} y={y} f={f} s={0.9} scarf mace={1} pose={{ armL: 80, armR: 100, legL: 20, legR: 20, brow: -0.6, mouth: 0.6, lean, holdRotR: 90 }} />
        <Shield cx={1060} cy={y - 60} r={170} f={f} alpha={0.5 + 0.5 * Math.abs(Math.sin(t * 0.3))} color={C.violet} />
      </g>
    ),
  };
};

const s55 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const hit = t - 20;
  const dive = LE(t, [0, 20], [0, 1]);
  const wx = 760 + 140 * dive;
  const wy = hit < 0 ? 260 + (FLOOR - 260) * dive * dive : FLOOR;
  const squash = hit >= 0 && hit < 8 ? 0.78 : 1;
  const xs = [1080, 1200, 1320, 1440, 1560, 1680];
  return {
    cam: pan(c, 1.06, 1.0, 1100, 540, 1000, 540),
    world: (
      <g>
        <Backdrop atmo="battle" ground="battle" f={f} trees="none" hills={["#200810", "#3a0c18"]} ash />
        {xs.map((x, i) => {
          const h = Math.max(0, hit);
          const fly = h > 0 ? h * (16 + i) : 0;
          const up = h > 0 ? h * 24 - h * h * 0.9 : 0;
          return (
            <g key={i} transform={`translate(${fly} ${-up}) rotate(${h * (6 + i)} ${x} ${FLOOR - 80})`}>
              <Soldier x={x} y={FLOOR + (i % 2) * 20} f={f} k={1.05} phase={i} spear={false} />
              <rect x={x + 28} y={FLOOR - 160 + (i % 2) * 20} width={30} height={110} fill="#3a2a40" stroke={C.gold} strokeWidth={6} />
            </g>
          );
        })}
        <Actor who="wemmbu" x={wx} y={wy} f={f} s={wemS} sy={squash} sx={2 - squash} scarf mace={1} pose={{ ...idle(f), armR: hit < 0 ? 170 : 40, legL: 20, legR: 20, brow: -0.7, mouth: 0.6, holdRotR: hit < 0 ? 0 : 60, lean: hit < 0 ? 28 : 10 }} />
        <RingPulse cx={wx + 120} cy={FLOOR - 60} t={hit} color={C.white} max={900} count={3} life={24} w={14} squash={0.6} />
        <GroundWave cx={wx + 120} y={FLOOR} t={hit} color={C.violet} max={1500} />
        <GroundWave cx={wx + 120} y={FLOOR} t={hit - 3} color={C.gold} max={1200} />
        <Burst cx={wx + 120} cy={FLOOR - 40} t={hit} n={60} colors={[C.violet, C.gold, C.crimson, C.white]} speed={24} life={36} />
      </g>
    ),
  };
};

const s56a = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const r = 260 * pop(t, 2);
  return {
    cam: { z: 1.2, cx: 900, cy: 540 },
    world: (
      <g>
        <Backdrop atmo="battle" ground="battle" f={f} trees="none" hills={["#200810", "#3a0c18"]} ash />
        <Actor who="wemmbu" x={800} f={f} s={wemS} scarf mace={1} pose={{ ...idle(f), armL: 70, armR: 90, brow: -0.5, mouth: 0.3, holdRotR: 10 }} />
        <Shield cx={820} cy={620} r={r} f={f} />
        {Array.from({ length: 6 }, (_, i) => {
          const at = 6 + i * 3;
          const u = Math.min(1, Math.max(0, (t - at + 8) / 8));
          const ax = snap(1700 - u * 760);
          const ay = 240 + i * 80;
          return (
            <g key={i}>
              {u < 1 && <rect x={ax} y={ay} width={80} height={6} fill="#c8c8d8" />}
              <Burst cx={1060 - (i % 2) * 20} cy={ay + 40} t={t - (at + 8)} n={8} colors={[C.gold, C.white]} speed={10} life={12} gravity={0} seed={i + 3} />
            </g>
          );
        })}
      </g>
    ),
  };
};

const s56b = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const open = t >= 10;
  const bars = [0, 1, 2, 3, 4, 5, 6];
  return {
    cam: { z: 1.0, cx: 960, cy: 560 },
    world: (
      <g>
        <Backdrop atmo="battle" ground="battle" f={f} trees="none" hills={["#200810", "#3a0c18"]} ash />
        <Actor who="wemmbu" x={520} f={f} s={wemS} scarf mace={1} pose={{ ...idle(f), armR: 70, holdRotR: 80, brow: -0.4, mouth: 0.5 }} />
        {!open && bars.map((i) => <rect key={i} x={860 + i * 52} y={FLOOR - 200} width={12} height={200} fill="#5a3a1c" stroke={C.outline} strokeWidth={4} />)}
        {!open && <rect x={850} y={FLOOR - 210} width={380} height={16} fill="#5a3a1c" stroke={C.outline} strokeWidth={4} />}
        {[0, 1, 2, 3, 4].map((i) => (
          <Villager key={i} x={open ? 900 + i * 60 + (t - 10) * (10 + i) : 900 + i * 60} f={f} k={0.9} jump={open ? 1 : 0} scared={!open} hue={["#6a4a2a", "#4a6a2a", "#6a2a4a", "#2a4a6a", "#6a6a2a"][i]} />
        ))}
        {open && <Burst cx={1000} cy={FLOOR - 120} t={t - 10} n={26} colors={["#5a3a1c", C.gold, C.white]} speed={14} life={20} />}
        {open && [0, 1, 2].map((i) => <Heart key={i} x={820 + i * 90 + (t - 10) * 4} y={FLOOR - 320 - (t - 10) * 3 - i * 14} k={Math.min(1, (t - 12 - i * 2) / 4)} />)}
      </g>
    ),
  };
};

const s57 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const dark = LE(t, [64, 118], [0, 1]);
  const cheer = t < 66 ? 1 : 0;
  const vx = [440, 580, 1030, 1160, 1290];
  return {
    cam: pan(c, 1.0, 1.3, 960, 560, 960, 400),
    world: (
      <g>
        <Backdrop atmo="battle" toAtmo="void" mix={dark} ground="battle" toGround="null" f={f} trees="none" hills={["#200810", "#3a0c18"]} ash={t < 70} />
        {[1500, 1620, 1740].map((x, i) => (
          <g key={x}>
            <Soldier x={x} y={FLOOR + (i % 2) * 20} f={f * 0} k={0.9} phase={i} spear={false} />
            <rect x={x + 40} y={FLOOR - 8} width={90} height={8} fill="#4a3a2a" />
          </g>
        ))}
        <Actor who="clown" x={1380} f={f} flip s={0.9} sy={0.74} pose={{ ...idle(f), brow: 0.7, mouth: -0.6, legL: -40, legR: -40, armL: 10, armR: 10 }} />
        {vx.map((x, i) => (
          <Villager key={i} x={x} f={f} k={0.95} jump={cheer} hue={["#6a4a2a", "#4a6a2a", "#6a2a4a", "#2a4a6a", "#6a6a2a"][i]} flip={x > 800} />
        ))}
        <Actor who="wemmbu" x={800} f={f} s={wemS} scarf mace={1} pose={{ ...idle(f), armR: cheer ? 160 : 30, holdRotR: 0, brow: cheer ? -0.2 : 0.7, mouth: cheer ? 0.9 : -0.6, look: cheer ? 0 : 0.2 }} />
        {cheer === 1 && [0, 1, 2, 3].map((i) => <Heart key={i} x={480 + i * 240} y={FLOOR - 400 - ((t * 3 + i * 20) % 90)} k={1} />)}
      </g>
    ),
  };
};

/** ---------- CH6 ---------- */
const s61 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const slit = LE(t, [0, 40], [0, 120]);
  const sx = LE(t, [36, 110], [1300, 1130]);
  const sp = t >= 36;
  return {
    cam: pan(c, 1.0, 1.22, 960, 560, 1100, 520),
    shake: 3,
    world: (
      <g>
        <Backdrop atmo="void" ground="null" f={f} trees="none" glitch={0.3} floatBlocks hills={["#02080c", "#04121a"]} />
        <Rings cx={1300} cy={440} radii={[420, 280, 160]} color={C.cyan} base={0.05} step={0.04} />
        {/* the rift */}
        <rect x={1300 - slit / 2} y={FLOOR - 460} width={slit} height={460} fill="#000" stroke={C.cyan} strokeWidth={6} />
        <rect x={1300 - slit / 2 - 14} y={FLOOR - 460} width={14} height={460} fill={C.magenta} opacity={0.8} />
        <GlitchBars f={f} amt={0.5} x0={1100} x1={1500} y0={FLOOR - 460} y1={FLOOR} />
        {sp && <Actor who="spoke" x={sx} f={f} flip s={0.98} totem corrupt={L(t, [36, 110], [0.2, 0.75])} pose={{ ...walk(wph(f, 0.26), 0.5, f), armL: 168, brow: -0.4 }} />}
        {sp && <Rings cx={sx + 62} cy={FLOOR - 362 * 0.98} radii={[240, 150, 80]} color={C.magenta} base={0.06} step={0.05} />}
        <Actor who="wemmbu" x={520} f={f} s={wemS} scarf mace={1} maceGlow={0.7} pose={{ ...idle(f), brow: 0.4, mouth: -0.4, look: 0.8, holdRotR: 20 }} />
      </g>
    ),
  };
};

const s62a = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const flick = [10, 11, 12, 13, 20, 21].includes(t) ? 1 : 0;
  return {
    cam: { z: 1.0, cx: 960, cy: 540 },
    world: (
      <g>
        <rect x={-300} y={-300} width={2600} height={1800} fill="#02060c" />
        <Rings cx={960} cy={500} radii={[620, 440, 280]} color={C.cyan} base={0.04} step={0.03} />
        <Actor who="spoke" x={960} y={1080} f={f} s={1.9} corrupt={flick ? 1 : 0} pose={{ ...idle(f), brow: -0.3, mouth: 0 }} />
        {flick === 1 && <GlitchBars f={f} amt={0.8} />}
      </g>
    ),
  };
};

const s62b = (c: Ctx): ShotOut => {
  const { f, t } = c;
  return {
    cam: pan(c, 1.0, 1.1, 960, 540),
    world: (
      <g>
        <rect x={-300} y={-300} width={2600} height={1800} fill="#000" />
        <Rings cx={960} cy={500} radii={[620, 440, 280]} color={C.magenta} base={0.04 + 0.02 * Math.sin(t)} step={0.04} />
        <Actor who="spoke" x={960} y={1080} f={f} s={1.9} corrupt={1} pose={{ ...idle(f) }} />
        <GlitchBars f={f} amt={0.9} />
      </g>
    ),
  };
};

const s63 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const isl = [
    { x: 160, y: 260, w: 280 },
    { x: 700, y: 180, w: 200 },
    { x: 1240, y: 300, w: 360 },
    { x: 1620, y: 150, w: 240 },
  ];
  return {
    cam: pan(c, 1.0, 1.15, 960, 540, 1020, 500),
    shake: 6,
    world: (
      <g>
        <Backdrop atmo="null" ground="null" f={f} trees="none" glitch={0.6} floatBlocks hills={["#02080c", "#04121a"]} />
        <SkyCracks f={f} amt={1} cx={960} cy={220} />
        {isl.map((s, i) => (
          <FloatIsland key={i} x={s.x} y={s.y - t * (0.4 + i * 0.1)} w={s.w} f={f} seed={i} />
        ))}
        <Portal x={260} f={f} />
        <Portal x={1660} f={f} color={C.magenta} />
        {[0, 1, 2].map((i) => (
          <Villager key={i} x={900 + i * 90} y={FLOOR - t * (3 + i)} f={f} k={0.8} scared hue="#3a3a5a" />
        ))}
        <Actor who="spoke" x={1320} f={f} flip s={0.98} totem corrupt={0.9} pose={{ ...idle(f), armL: 168, brow: -0.4 }} />
        <Rings cx={1382} cy={FLOOR - 362 * 0.98} radii={[260, 160, 90]} color={C.cyan} base={0.06} step={0.05} />
        <Actor who="wemmbu" x={640} f={f} s={wemS} scarf mace={1} maceGlow={0.7} pose={{ ...idle(f), brow: 0.6, mouth: -0.5, look: 0.2, lean: -3, holdRotR: 20 }} />
      </g>
    ),
  };
};

const s64 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  if (t >= 60) {
    return {
      cam: pan(c, 1.0, 1.08, 960, 540),
      world: (
        <g>
          <rect x={-300} y={-300} width={2600} height={1800} fill="#02060c" />
          <Rings cx={960} cy={500} radii={[620, 440, 280]} color={C.violet} base={0.05} step={0.04} />
          <Actor who="wemmbu" x={960} y={1080} f={f} s={1.8} scarf pose={{ ...idle(f), brow: -0.5, mouth: -0.1, look: 0.3 }} />
          <FloatBlocks f={f} cx={960} cy={500} spread={900} count={8} colors={["#06121a", C.cyan]} seed={12} />
        </g>
      ),
    };
  }
  return {
    cam: pan(c, 3.2, 3.5, 960, 560),
    world: (
      <g>
        <rect x={-300} y={-300} width={2600} height={1800} fill="#000" />
        <Rings cx={960} cy={560} radii={[260, 190, 120]} color={C.magenta} base={0.06 + 0.04 * Math.abs(Math.sin(t * 0.25))} step={0.05} />
        {[0, 1, 2, 3, 4, 5].map((i) => (
          <Bolt key={i} x1={960} y1={560} x2={960 + Math.cos(i * 1.05 + t * 0.02) * 520} y2={560 + Math.sin(i * 1.05 + t * 0.02) * 360} f={f + i * 2} color={i % 2 ? C.cyan : C.magenta} core="#ffffff" seed={i * 3} w={10} />
        ))}
        <g transform="translate(960 600)">
          <rect x={-24} y={-84} width={48} height={44} fill="#0a0a14" stroke={C.cyan} strokeWidth={4} />
          <rect x={-52} y={-60} width={28} height={16} fill="#0a0a14" stroke={C.cyan} strokeWidth={3} />
          <rect x={24} y={-60} width={28} height={16} fill="#0a0a14" stroke={C.cyan} strokeWidth={3} />
          <rect x={-20} y={-40} width={40} height={52} fill="#0a0a14" stroke={C.cyan} strokeWidth={4} />
          <rect x={-8} y={-26} width={16} height={16} fill={C.magenta} />
        </g>
      </g>
    ),
  };
};

/** ---------- CH7 ---------- */
const nullBack = (f: number, glitch = 0.4) => (
  <g>
    <Backdrop atmo="null" ground="null" f={f} trees="none" glitch={glitch} floatBlocks hills={["#02080c", "#04121a"]} />
    <SkyCracks f={f} amt={0.8} cx={960} cy={200} />
  </g>
);

const s71 = (c: Ctx): ShotOut => {
  const { f } = c;
  return {
    cam: pan(c, 1.0, 1.15, 960, 560, 980, 540),
    world: (
      <g>
        {nullBack(f)}
        <EchoFear f={f} x={200} />
        <Actor who="spoke" x={1400} f={f} flip s={1.0} totem corrupt={0.85} pose={{ ...idle(f), armL: 168, brow: -0.4 }} />
        <Rings cx={1462} cy={FLOOR - 362} radii={[240, 150, 80]} color={C.cyan} base={0.06} step={0.05} />
        <Actor who="wemmbu" x={560} f={f} s={wemS} scarf mace={1} pose={{ ...idle(f), armR: 40, brow: -0.5, mouth: -0.2, holdRotR: 20 }} />
      </g>
    ),
  };
};

const s72 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const hit = t - 60;
  const charge = LE(t, [0, 55], [20, 150]);
  const mx = 960 + Math.sin(t * 0.5) * 24;
  return {
    cam: pan(c, 1.12, 1.06, 960, 540, 960, 520),
    shake: hit > 0 ? 6 : 2,
    world: (
      <g>
        {nullBack(f, 0.5)}
        <EchoFear f={f} x={200} />
        <Actor who="spoke" x={1400} f={f} flip s={1.0} totem corrupt={0.9} pose={{ ...idle(f), armL: 100, brow: -0.5 }} />
        <Actor who="wemmbu" x={560} f={f} s={wemS} scarf mace={1} pose={{ ...idle(f), armR: 90, brow: -0.7, mouth: 0.5, holdRotR: 40, lean: 6 }} />
        {t < 60 ? (
          <g>
            <Rings cx={740} cy={480} radii={[charge * 1.5, charge, charge * 0.5]} color={C.violet} base={0.12} step={0.1} />
            <Rings cx={1290} cy={480} radii={[charge * 1.5, charge, charge * 0.5]} color={C.cyan} base={0.12} step={0.1} />
          </g>
        ) : (
          <g>
            <Beam x1={740} y1={480} x2={mx} y2={480} color={C.violet} core={C.gold} w={46} f={f} />
            <Beam x1={1290} y1={480} x2={mx} y2={480} color={C.cyan} core={C.magenta} w={46} f={f} />
            <Rings cx={mx} cy={480} radii={[200, 130, 70]} color={C.white} base={0.1} step={0.06} />
            {[0, 1, 2, 3].map((i) => (
              <Bolt key={i} x1={mx} y1={480} x2={mx + Math.cos(i * 1.6 + t) * 380} y2={480 + Math.sin(i * 1.6 + t) * 300} f={f + i} color={i % 2 ? C.cyan : C.violet} seed={i} />
            ))}
          </g>
        )}
        <RingPulse cx={960} cy={480} t={hit} color={C.white} max={900} count={3} life={24} w={14} />
        <Burst cx={960} cy={480} t={hit} n={60} colors={[C.violet, C.gold, C.cyan, C.magenta]} speed={22} life={34} />
      </g>
    ),
  };
};

const s73a = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const u = t / 30;
  const jump = 220 * 4 * u * (1 - u);
  const wx = 540 + u * 380;
  const sq = t < 4 ? 0.8 : u > 0.9 ? 0.85 : 1 + 0.12 * Math.sin(u * Math.PI);
  return {
    cam: { z: 1.1, cx: 900, cy: 560 },
    world: (
      <g>
        {nullBack(f, 0.5)}
        <Actor who="spoke" x={1500} f={f} flip s={1.0} totem corrupt={0.9} pose={{ ...idle(f), armL: 100, brow: -0.5 }} />
        <GroundWave cx={1300 - t * 24} y={FLOOR} t={4 + (t % 24)} color={C.cyan} max={500} />
        <rect x={snap(1360 - t * 34)} y={FLOOR - 30} width={140} height={30} fill={C.cyan} />
        <rect x={snap(1380 - t * 34)} y={FLOOR - 20} width={120} height={14} fill="#ffffff" />
        <Actor who="wemmbu" x={wx} y={FLOOR - jump} f={f} s={wemS} sy={sq} sx={2 - sq} scarf mace={1} pose={{ ...idle(f), armL: 160, armR: 160, legL: 10, legR: 10, brow: -0.6, mouth: 0.5, holdRotR: 0 }} />
      </g>
    ),
  };
};

const s73b = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const CEIL = 280;
  return {
    cam: { z: 1.05, cx: 960, cy: 540 },
    shake: 3,
    world: (
      <g>
        <Sky atmo="null" />
        <FloatBlocks f={f} cx={960} cy={500} spread={900} count={18} colors={["#06121a", C.cyan, C.magenta]} seed={14} rise={t * 6} />
        <Floor kind="null" f={f} glitch={0.3} />
        <g transform={`translate(0 ${CEIL * 2 + 0}) scale(1 -1)`}>
          <Floor kind="null" f={f} y={FLOOR} glitch={0.2} />
        </g>
        <Actor who="spoke" x={1480} f={f} flip s={1.0} totem corrupt={0.9} pose={{ ...idle(f), armL: 168, brow: -0.5, look: -0.3 }} />
        <Actor who="wemmbu" x={640} y={CEIL * 2 - FLOOR + 0} f={f} s={0.95} sy={-0.95} scarf mace={1} pose={{ ...idle(f), armR: 60, brow: -0.2, mouth: -0.4, holdRotR: 20 }} />
      </g>
    ),
  };
};

const s74 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const broke = t >= 56;
  const wx = broke ? 600 - (t - 56) * 5 : 620;
  const lean = broke ? Math.min(82, (t - 56) * 8) : 0;
  const shAlpha = broke ? 0 : 0.5 + 0.5 * Math.abs(Math.sin(t * 0.8));
  return {
    cam: pan(c, 1.08, 1.0, 900, 540, 960, 540),
    shake: broke ? 4 : 3,
    world: (
      <g>
        {nullBack(f, 0.5)}
        <EchoFear f={f} x={190} />
        <Actor who="spoke" x={1400} f={f} flip s={1.05} totem corrupt={1} pose={{ ...idle(f), armL: 100, brow: -0.6 }} />
        {!broke && <Beam x1={1300} y1={500} x2={860} y2={500} color={C.cyan} core={C.magenta} w={30 + t * 0.2} f={f} />}
        {!broke && <Shield cx={700} cy={600} r={230} f={f} alpha={shAlpha} />}
        {broke && <Burst cx={820} cy={560} t={t - 56} n={36} colors={[C.gold, C.cyan, C.white]} speed={18} life={26} seed={6} />}
        <Actor who="wemmbu" x={wx} y={FLOOR + (broke ? -10 : 0)} f={f} s={wemS} scarf mace={broke ? 0 : 1} pose={{ ...idle(f), lean, armR: 60, armL: 60, brow: 0.5, mouth: -0.7, holdRotR: 40 }} />
      </g>
    ),
  };
};

const s75 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const ex = t < 46 ? LE(t, [0, 46], [-140, 760]) : 760;
  const p = wph(f, 0.6);
  const hit = t - 60;
  const bub = hit >= 0 ? LE(hit, [0, 20], [0, 170]) : 0;
  const lift = hit >= 0 ? LE(hit, [0, 30], [0, 260]) : 0;
  return {
    cam: { z: 1.0, cx: 960, cy: 540 },
    shake: hit > 0 && hit < 20 ? 6 : 2,
    world: (
      <g>
        {nullBack(f, 0.5)}
        <EchoFear f={f} x={190} />
        <Actor who="spoke" x={1400} f={f} flip s={1.05} totem corrupt={1} pose={{ ...idle(f), armL: hit >= 0 ? 80 : 100, brow: -0.6 }} />
        {hit >= 0 && hit < 20 && <Bolt x1={1330} y1={470} x2={780} y2={FLOOR - 190} f={f} color={C.cyan} core={C.white} w={18} seed={5} />}
        <Actor who="wemmbu" x={520} f={f} s={wemS} scarf pose={{ ...idle(f), armR: 70, brow: 0.7, mouth: -0.8, look: 0.5 }} />
        <Actor who="eggchan" x={ex} y={FLOOR - lift} f={f} s={0.92} torch={t < 60} pose={t < 46 ? { ...run(p, f), brow: -0.4, mouth: 0.5 } : hit < 0 ? { ...idle(f), armR: 60, brow: -0.3, mouth: 0.4 } : { ...idle(f), armL: 140, armR: 140, brow: 0.9, mouth: -0.9, legL: 40 + Math.sin(f) * 10, legR: 40 - Math.sin(f) * 10 }} />
        <Bubble cx={ex} cy={FLOOR - lift - 180} r={bub} f={f} />
      </g>
    ),
  };
};

const s76 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  if (t >= 30) {
    return {
      cam: { z: 2.5, cx: 1400, cy: 520 },
      world: (
        <g>
          {nullBack(f, 0.5)}
          <Actor who="spoke" x={1400} f={f} flip s={1.05} corrupt={1} pose={{ ...idle(f), brow: -0.8, mouth: 0.9 }} />
          {Math.floor(f / 4) % 3 !== 0 && <rect x={1356} y={FLOOR - 330 * 1.05 - 8} width={16} height={8} fill="#ffffff" />}
        </g>
      ),
    };
  }
  const wx = LE(t, [8, 30], [520, 700]);
  const p = wph(f, 0.6);
  return {
    cam: { z: 1.0, cx: 960, cy: 540 },
    world: (
      <g>
        {nullBack(f, 0.5)}
        <EchoFear f={f} x={190} />
        <Actor who="spoke" x={1400} f={f} flip s={1.05} totem corrupt={1} pose={{ ...idle(f), armL: 80, brow: -0.6 }} />
        <g transform={`translate(${600 - t * 2} ${FLOOR - 10}) rotate(${70 + t * 3})`}>
          <rect x={-10} y={-60} width={20} height={120} fill="#4a2a10" />
          <rect x={-40} y={-120} width={80} height={60} fill="#2a1460" stroke={C.gold} strokeWidth={6} />
        </g>
        <Actor who="wemmbu" x={wx} f={f} s={wemS} scarf pose={t < 8 ? { ...idle(f), brow: 0.9, mouth: -0.9, armR: 40 } : { ...run(p, f), armR: 90, brow: 0.9, mouth: -0.8 }} />
        <Bubble cx={800} cy={FLOOR - 440} r={170} f={f} />
        <Actor who="eggchan" x={800} y={FLOOR - 260} f={f} s={0.92} pose={{ ...idle(f), armL: 140, armR: 140, brow: 0.9, mouth: -0.9, legL: 40, legR: 40 }} />
      </g>
    ),
  };
};

const Flashback: React.FC<{ kind: number; f: number }> = ({ kind, f }) => (
  <g>
    <Sky atmo="dusk" />
    <rect x={-100} y={FLOOR} width={2200} height={400} fill="#2a1a10" />
    <Motes f={f} y0={100} h={700} count={20} color={C.fireHot} seed={kind + 2} />
    {kind === 0 && (
      <g transform="translate(960 560) scale(6)">
        <rect x={-22} y={-20} width={44} height={28} fill="#c88a3a" stroke={C.outline} strokeWidth={4} />
        <rect x={-12} y={-14} width={8} height={8} fill="#e8b060" />
        <rect x={6} y={-14} width={8} height={8} fill="#e8b060" />
      </g>
    )}
    {kind === 1 && (
      <g transform="translate(960 520) scale(4)">
        <rect x={-64} y={-14} width={128} height={28} fill={C.gold} stroke="#8a5a10" strokeWidth={4} />
        <polygon points="-60,10 -120,40 -90,56 -50,30" fill={C.gold} stroke="#8a5a10" strokeWidth={4} />
      </g>
    )}
    {kind === 2 && <Campfire x={960} y={800} f={f} k={2.2} />}
  </g>
);

const s77 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  if (t >= 20 && t < 50) {
    return { cam: { z: 1, cx: 960, cy: 540 }, world: <Flashback kind={Math.floor((t - 20) / 10)} f={f} />, noHud: true };
  }
  return {
    cam: pan(c, 1.7, 1.95, 840, 520, 860, 500),
    world: (
      <g>
        {nullBack(f, 0.4)}
        <Rings cx={620} cy={460} radii={[500, 340, 200]} color={C.violet} base={0.05} step={0.04} />
        <Actor who="wemmbu" x={620} f={f} s={1.0} scarf pose={{ ...idle(f), brow: L(t, [0, 50], [0.8, -0.8]), mouth: -0.6, look: 1 }} />
        <Bubble cx={1060} cy={FLOOR - 360} r={170} f={f} />
        <Actor who="eggchan" x={1060} y={FLOOR - 260} f={f} flip s={0.92} pose={{ ...idle(f), armL: 120, armR: 120, brow: 0.9, mouth: -0.8, legL: 40, legR: 40 }} />
      </g>
    ),
  };
};

/** ---------- CH8 ---------- */
const Chasm: React.FC<{ x0: number; x1: number; f: number }> = ({ x0, x1, f }) => {
  if (x1 - x0 < 8) return null;
  return (
    <g>
      <rect x={x0} y={FLOOR - 6} width={x1 - x0} height={400} fill="#000" />
      {Array.from({ length: Math.floor((x1 - x0) / 80) + 1 }, (_, i) => (
        <rect key={i} x={x0 + i * 80} y={FLOOR + 40 + (i % 3) * 24} width={40} height={16} fill={i % 2 ? C.cyan : C.magenta} opacity={0.4 + 0.3 * Math.sin(f * 0.2 + i)} />
      ))}
      <rect x={x0 - 8} y={FLOOR - 4} width={8} height={400} fill={C.cyan} />
      <rect x={x1} y={FLOOR - 4} width={8} height={400} fill={C.cyan} />
    </g>
  );
};

const s81 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  return {
    cam: pan(c, 1.0, 1.12, 960, 560, 760, 560),
    world: (
      <g>
        {nullBack(f, 0.5)}
        <EchoFear f={f} x={190} />
        <g transform={`translate(820 ${FLOOR - 10}) rotate(88)`}>
          <rect x={-8} y={-60} width={16} height={130} fill="#4a2a10" />
          <rect x={-36} y={-130} width={72} height={70} fill="#2a1460" stroke={C.gold} strokeWidth={6} />
          <rect x={-36} y={-104} width={72} height={10} fill={C.gold} opacity={0.4 + 0.3 * Math.sin(f * 0.2)} />
        </g>
        <Actor who="spoke" x={1380} f={f} flip s={1.35} totem corrupt={1} pose={{ ...idle(f), armL: 100, brow: -0.7 }} />
        <Bubble cx={1010} cy={FLOOR - 420} r={150} f={f} />
        <Actor who="eggchan" x={1010} y={FLOOR - 270} f={f} s={0.8} pose={{ ...idle(f), armL: 130, armR: 130, brow: 0.9, mouth: -0.8, legL: 40, legR: 40 }} />
        <Actor who="wemmbu" x={540} f={f} s={wemS} sy={0.72} scarf pose={{ ...idle(f), lean: 12, armL: 30, armR: 30, brow: 0.8, mouth: -0.8, legL: -40, legR: -40, look: 0.5 }} />
        {t > 0 && <GlitchBars f={f} amt={0.25} />}
      </g>
    ),
  };
};

const s82 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const k = LE(t, [0, 90], [0, 1]);
  return {
    cam: pan(c, 1.0, 1.15, 960, 540),
    world: (
      <g>
        <rect x={-300} y={-300} width={2600} height={1800} fill="#0a0418" />
        <Rings cx={960} cy={500} radii={[300 + 400 * k, 200 + 300 * k, 120 + 160 * k]} color={C.violet} base={0.04 + 0.04 * k} step={0.04} />
        <Rings cx={960} cy={500} radii={[160 + 200 * k, 90 + 120 * k]} color={C.gold} base={0.05 * k} step={0.04} />
        <Actor who="wemmbu" x={960} y={1080} f={f} s={1.9} scarf pose={{ ...idle(f), brow: L(t, [0, 60], [0.5, -0.05]), mouth: L(t, [30, 70], [-0.5, 0.8]), eyeOpen: t > 18 && t < 42 ? 0 : 1 }} />
        <Motes f={f} y0={60} h={900} count={28} color={C.gold} seed={44} />
      </g>
    ),
  };
};

const s83 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const hit = t - 60;
  const rise = LE(t, [0, 40], [0, 120]);
  const bubbleOn = t < 60;
  const cols = [200, 520, 840, 1160, 1480, 1800];
  const spokeX = hit < 0 ? 1380 : 1380 + LE(hit, [0, 20], [0, 340]);
  return {
    cam: pan(c, 1.0, 1.1, 960, 540, 1000, 500),
    shake: hit > 0 && hit < 20 ? 8 : 3,
    world: (
      <g>
        {nullBack(f, 0.4)}
        {cols.map((x, i) => (
          <rect key={i} x={x} y={0} width={i % 2 ? 80 : 120} height={FLOOR} fill={i % 2 ? C.gold : C.violet} opacity={0.05 + 0.1 * LE(t, [10, 60], [0, 1])} />
        ))}
        <Chasm x0={1040} x1={1040 + L(hit, [2, 18], [0, 520])} f={f} />
        <Actor who="spoke" x={spokeX} f={f} flip s={1.35} totem corrupt={1} pose={{ ...idle(f), armL: 100, brow: -0.7 }} />
        {bubbleOn ? <Bubble cx={1000} cy={FLOOR - 430} r={150} f={f} /> : <Burst cx={1000} cy={FLOOR - 430} t={hit} n={50} colors={[C.cyan, C.magenta, "#000000", C.white]} speed={22} life={30} seed={8} />}
        <Actor who="eggchan" x={1000} y={FLOOR - 270 + (hit > 0 ? Math.min(hit, 20) * 8 : 0)} f={f} s={0.8} pose={{ ...idle(f), armL: 130, armR: 130, brow: 0.9, mouth: -0.8, legL: 40, legR: 40 }} />
        {/* halo rings around the rising hero */}
        {t > 14 && [0, 1, 2].map((i) => (
          <ellipse key={i} cx={700} cy={FLOOR - rise - 200} rx={200 + i * 90 + Math.sin(f * 0.1 + i) * 10} ry={(200 + i * 90) * 0.28} fill="none" stroke={i % 2 ? C.gold : C.violet} strokeWidth={10} transform={`rotate(${(f * (i % 2 ? 2 : -2)) % 360} 700 ${FLOOR - rise - 200})`} />
        ))}
        {/* the mace dissolves into floating fragments */}
        {t >= 20 && t < 50 && (
          <g transform={`translate(700 ${FLOOR - rise - 360}) rotate(${(t - 20) * 12})`}>
            <rect x={-8} y={-60} width={16} height={130} fill="#4a2a10" opacity={L(t, [20, 50], [1, 0])} />
            <rect x={-36} y={-130} width={72} height={70} fill="#2a1460" stroke={C.gold} strokeWidth={6} opacity={L(t, [20, 50], [1, 0])} />
          </g>
        )}
        {t >= 30 &&
          Array.from({ length: 22 }, (_, i) => {
            const a = f * 0.05 * (i % 2 ? 1 : -1) + (i / 22) * Math.PI * 2;
            const r = 140 + (i % 5) * 36 + L(t, [30, 60], [0, 60]);
            return <rect key={i} x={snap(700 + Math.cos(a) * r) - 8} y={snap(FLOOR - rise - 200 + Math.sin(a) * r * 0.5) - 8} width={16} height={16} fill={i % 3 === 0 ? C.white : i % 3 === 1 ? C.gold : C.violet} />;
          })}
        <Actor who="wemmbu" x={700} y={FLOOR - rise} f={f} s={wemS} scarf mace={t >= 50 ? 2 : 0} maceGlow={1.2} pose={{ ...idle(f), armL: 110, armR: 110, legL: 14, legR: 14, brow: -0.6, mouth: 0.6, holdRotR: 0 }} />
        <RingPulse cx={700} cy={FLOOR - rise - 200} t={hit} color={C.white} max={1400} count={4} life={30} w={16} />
        <GroundWave cx={700} y={FLOOR} t={hit} color={C.gold} max={1800} />
        <Burst cx={700} cy={FLOOR - 300} t={hit} n={80} colors={[C.gold, C.violet, C.white, C.lav]} speed={26} life={44} seed={9} />
      </g>
    ),
  };
};

const s84 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const ey = FLOOR - 270 + Math.min(1, t / 14) * 270;
  const land = t >= 14;
  const sq = land && t < 22 ? 0.8 : 1;
  return {
    cam: pan(c, 1.05, 1.12, 960, 540, 900, 540),
    world: (
      <g>
        {nullBack(f, 0.3)}
        <Chasm x0={1040} x1={1560} f={f} />
        <Rings cx={790} cy={FLOOR - 200} radii={[420, 290, 170]} color={C.gold} base={0.06} step={0.05} />
        <Actor who="wemmbu" x={700} f={f} s={wemS} scarf mace={2} maceGlow={1.2} pose={{ ...idle(f), brow: -0.3, mouth: 0.8, holdRotR: 20 }} />
        <Actor who="eggchan" x={880} y={ey} f={f} flip s={0.92} sy={sq} sx={2 - sq} pose={{ ...idle(f, 1), armR: land ? 60 : 130, mouth: 1, brow: land ? -0.1 : 0.7 }} />
        <Shield cx={790} cy={FLOOR - 200} r={290} f={f} alpha={LE(t, [10, 30], [0, 0.8])} />
        <Actor who="spoke" x={1750} f={f} flip s={1.2} corrupt={1} pose={{ ...idle(f), brow: -0.4, lean: -4 }} />
        {t >= 14 && t < 28 && <Burst cx={880} cy={FLOOR - 20} t={t - 14} n={20} colors={[C.gold, C.white]} speed={10} life={14} gravity={0.2} />}
      </g>
    ),
  };
};

const s85 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const blocks = Array.from({ length: 7 }, (_, i) => i);
  const placed = Math.min(7, Math.max(0, Math.floor((t - 10) / 9) + 1));
  const ex = 960 + placed * 80 - 20;
  const run = t >= 76;
  const p = wph(f, 0.6);
  const wx = run ? LE(t, [76, 90], [860, 1260]) : 860;
  return {
    cam: pan(c, 1.0, 1.12, 1060, 540, 1200, 540),
    world: (
      <g>
        {nullBack(f, 0.3)}
        <Chasm x0={1040} x1={1560} f={f} />
        {blocks.map((i) => (
          <PopBlock key={i} x={1040 + i * 80} y={FLOOR - 40} size={80} t={t} at={10 + i * 9} fill="#c8902a" edge="#1a0f05" />
        ))}
        <Actor who="spoke" x={1750} f={f} flip s={1.2} corrupt={1} pose={{ ...idle(f), armL: 80, brow: -0.6 }} />
        {Math.floor(f / 6) % 2 === 0 && <Bolt x1={1700} y1={500} x2={1560} y2={FLOOR - 40} f={f} color={C.cyan} seed={f % 9} w={10} />}
        <Actor who="eggchan" x={Math.min(ex, 1500)} f={f} s={0.92} pose={{ ...idle(f), armR: 40 + Math.sin(t * 0.8) * 30, armL: 40, brow: -0.4, mouth: 0.5, look: 0.5 }} />
        <Actor who="wemmbu" x={wx} f={f} s={wemS} scarf mace={2} maceGlow={1.2} pose={run ? { ...run_(p, f), holdRotR: 70 } : { ...idle(f), brow: -0.5, mouth: 0.3, holdRotR: 20 }} />
      </g>
    ),
  };
};
const run_ = run;

/** ---------- CH9 ---------- */
const s91 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const hit = t - 30;
  const x = LE(t, [0, 30], [900, 1640]);
  const u = L(t, [18, 34], [0, 1]);
  const jy = 170 * Math.sin(Math.PI * u);
  const sp = hit >= 0 ? LE(hit, [0, 20], [1750, 1900]) : 1750;
  const p = wph(f, 0.7);
  return {
    cam: pan(c, 1.1, 1.18, 1250, 540, 1520, 520),
    shake: hit > 0 ? 6 : 2,
    world: (
      <g>
        {nullBack(f, 0.3)}
        <Chasm x0={1040} x1={1560} f={f} />
        {Array.from({ length: 7 }, (_, i) => (
          <PopBlock key={i} x={1040 + i * 80} y={FLOOR - 40} size={80} t={99} at={0} fill="#c8902a" />
        ))}
        <Streaks f={f} color={C.lav} speed={50} y0={300} y1={760} count={8} />
        <Actor who="spoke" x={sp} f={f} flip s={1.2} totem corrupt={1} pose={{ ...idle(f), armL: 100, brow: -0.6, lean: hit > 0 ? -14 : 0 }} />
        <Actor who="eggchan" x={x - 110} f={f} s={0.92} pose={{ ...run(p + 0.5, f), brow: -0.4, mouth: 0.6 }} />
        <Actor who="wemmbu" x={x} y={FLOOR - jy} f={f} s={wemS} scarf mace={2} maceGlow={1.2} pose={{ ...run(p, f), armR: u > 0.1 ? 120 : 60, holdRotR: u > 0.4 ? 90 : 60, brow: -0.7, mouth: 0.6 }} />
        <RingPulse cx={1720} cy={470} t={hit} color={C.white} max={600} count={3} life={22} w={14} />
        <Burst cx={1720} cy={470} t={hit} n={60} colors={[C.gold, C.violet, C.cyan, C.white]} speed={22} life={30} seed={10} />
      </g>
    ),
  };
};

const s92 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const slow = 4230 + t * 0.2;
  const pop4 = t - 60;
  const tx = 1856;
  const ty = 474;
  const pulse = LE(t, [0, 60], [0, 1]);
  return {
    cam: pan(c, 1.3, 2.0, 1700, 520, tx, ty),
    world: (
      <g>
        {nullBack(slow, 0.3)}
        <Chasm x0={1040} x1={1560} f={slow} />
        {Array.from({ length: 7 }, (_, i) => (
          <PopBlock key={i} x={1040 + i * 80} y={FLOOR - 40} size={80} t={99} at={0} fill="#c8902a" />
        ))}
        <Actor who="wemmbu" x={1640 + t * 0.4} y={FLOOR - 160} f={slow} s={wemS} scarf mace={2} maceGlow={1.2} pose={{ ...idle(slow), armR: 120, legL: 10, legR: 10, holdRotR: 90, brow: -0.6, mouth: 0.5 }} />
        <Actor who="eggchan" x={1530 + t * 0.4} f={slow} s={0.92} pose={{ ...idle(slow), armR: 60, brow: -0.2, mouth: 0.4 }} />
        {pop4 < 0 ? (
          <g>
            <Actor who="spoke" x={1800} f={slow} flip s={0.9} totem corrupt={1} pose={{ ...idle(slow), armL: 168, brow: 0.4, mouth: -0.8, lean: -6 }} />
            {[260, 170, 100, 50].map((r, i) => (
              <circle key={r} cx={tx} cy={ty} r={r * (0.4 + pulse * 0.8)} fill={["#8b5cff", "#f2c14b", "#22e6ff", "#ffffff"][i]} opacity={0.08 + 0.06 * i + 0.05 * Math.abs(Math.sin(t * 0.3))} />
            ))}
          </g>
        ) : (
          <g>
            <Actor who="spoke" x={1800} f={slow} flip s={0.9} corrupt={1} pose={{ ...idle(slow), armL: 168, brow: 0.8, mouth: -0.9, lean: -10 }} />
            <RingPulse cx={tx} cy={ty} t={pop4} color={C.cyan} max={900} count={3} life={40} w={18} />
            <RingPulse cx={tx} cy={ty} t={pop4 - 4} color={C.violet} max={760} count={3} life={40} w={16} />
            <RingPulse cx={tx} cy={ty} t={pop4 - 8} color={C.gold} max={640} count={3} life={40} w={14} />
            <RingPulse cx={tx} cy={ty} t={pop4 - 12} color="#000000" max={520} count={3} life={40} w={18} />
            <Burst cx={tx} cy={ty} t={pop4} n={140} colors={[C.cyan, C.violet, "#000000", C.gold, C.white]} speed={22} life={54} gravity={0.05} seed={13} size={12} />
            {Array.from({ length: 10 }, (_, i) => {
              const a = (i / 10) * Math.PI * 2;
              return <Beam key={i} x1={tx + Math.cos(a) * 80} y1={ty + Math.sin(a) * 80} x2={tx + Math.cos(a) * (200 + pop4 * 24)} y2={ty + Math.sin(a) * (200 + pop4 * 24)} color={i % 2 ? C.gold : C.cyan} core="#ffffff" w={14} f={f} wobble={0} />;
            })}
            <g transform={`translate(${tx} ${ty + 40})`}>
              <rect x={-24} y={-84} width={48} height={44} fill={C.gold} stroke={C.goldDark} strokeWidth={6} opacity={L(pop4, [0, 20], [1, 0.4])} />
              <rect x={-20} y={-40} width={40} height={52} fill={C.gold} stroke={C.goldDark} strokeWidth={6} opacity={L(pop4, [0, 20], [1, 0.4])} />
            </g>
          </g>
        )}
      </g>
    ),
  };
};

const s93 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  return {
    cam: { z: 2.0, cx: 1856, cy: 474 },
    noHud: true,
    world: (
      <g>
        <rect x={-600} y={-600} width={4000} height={3000} fill="#000" />
        {t < 3 && <rect x={-600} y={-600} width={4000} height={3000} fill="#fff" />}
        <Burst cx={1856} cy={474} t={t} n={50} colors={[C.cyan, C.violet, C.gold, C.white]} speed={6} life={30} gravity={-0.02} seed={17} />
        {[0, 1, 2, 3].map((i) => (
          <rect key={i} x={1856 + (i % 2 ? 30 : -50) + (i % 2 ? 1 : -1) * t * 2.4} y={474 + (i < 2 ? -50 : 10) + (i < 2 ? -1 : 1) * t * 1.6} width={32} height={32} fill={C.gold} stroke={C.goldDark} strokeWidth={4} opacity={L(t, [4, 28], [1, 0])} />
        ))}
        <circle cx={1856} cy={474} r={L(t, [0, 30], [10, 2])} fill="#fff" opacity={f % 2 ? 0 : 0} />
      </g>
    ),
  };
};

const NullSmoke: React.FC<{ x: number; y: number; t: number; k: number }> = ({ x, y, t, k }) => (
  <g>
    {Array.from({ length: 24 }, (_, i) => {
      const u = ((t * 0.02 + rnd(i * 2.1)) % 1);
      const px = x + (rnd(i * 3.3) - 0.5) * 200 + Math.sin(t * 0.1 + i) * 20;
      const py = y - u * 420;
      return <rect key={i} x={snap(px)} y={snap(py)} width={i % 3 ? 8 : 16} height={i % 3 ? 8 : 16} fill={i % 2 ? C.cyan : "#000000"} opacity={k * (1 - u)} stroke={i % 2 ? undefined : C.cyan} strokeWidth={i % 2 ? 0 : 3} />;
    })}
  </g>
);

const s94 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const mixk = LE(t, [0, 90], [0, 1]);
  const corrupt = L(t, [0, 46], [1, 0]);
  return {
    cam: pan(c, 1.05, 1.0, 1200, 540, 960, 540),
    world: (
      <g>
        <Backdrop atmo="null" toAtmo="dawn" mix={mixk} ground="null" toGround="ruin" f={f} trees="none" glitch={0.4 * (1 - mixk)} hills={["#14102c", "#2c1038"]} />
        <Chasm x0={1040} x1={1040 + L(t, [0, 60], [520, 0])} f={f} />
        <Actor who="spoke" x={1600} f={f} flip s={1.0} corrupt={corrupt} pose={{ ...idle(f), brow: L(t, [40, 70], [-0.6, 0.6]), mouth: L(t, [40, 70], [0.5, -0.3]), armL: 20, armR: 20 }} />
        <NullSmoke x={1600} y={FLOOR - 120} t={t} k={corrupt} />
        <GroundWave cx={1600} y={FLOOR} t={t % 40} color={C.gold} max={1700} />
        <Actor who="eggchan" x={800} f={f} s={0.92} pose={{ ...idle(f, 1), brow: 0.1, mouth: 0.6, look: 0.5 }} />
        <Actor who="wemmbu" x={680} f={f} s={wemS} scarf mace={2} maceGlow={0.5} pose={{ ...idle(f), brow: 0, mouth: 0.4, look: 0.5, holdRotR: 20 }} />
      </g>
    ),
  };
};

/** ---------- CH10 ---------- */
const GrowTrees: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {Array.from({ length: 7 }, (_, i) => {
      const k = pop(t, 4 + i * 9, 9, 150);
      const x = 120 + i * 290;
      return (
        <g key={i} transform={`translate(${x} ${FLOOR}) scale(${k}) translate(${-x} ${-FLOOR})`}>
          <Tree x={x} y={FLOOR} s={0.95 + rnd(i) * 0.4} color="#0e5a1a" />
        </g>
      );
    })}
    {Array.from({ length: 14 }, (_, i) => {
      const k = pop(t, 10 + i * 4, 9, 200);
      const x = 60 + i * 140 + (i % 3) * 20;
      return <rect key={i} x={snap(x)} y={FLOOR - 16 * k} width={12} height={16 * k} fill={["#ff7aa0", "#ffcf6a", "#ffffff"][i % 3]} />;
    })}
  </g>
);

const s101 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const mixk = LE(t, [0, 90], [0, 1]);
  return {
    cam: pan(c, 1.0, 1.0, 960, 540),
    world: (
      <g>
        <Backdrop atmo="dawn" toAtmo="sunset" mix={mixk} ground="ruin" toGround="grass" f={f} trees="none" sun={{ x: 1560, y: 700, r: 52 }} hills={["#1c1648", "#3a1c58"]} />
        <GrowTrees t={t} />
        <Actor who="eggchan" x={900} f={f} s={0.92} pose={{ ...idle(f, 1), mouth: 1, brow: -0.1 }} />
        <Actor who="wemmbu" x={760} f={f} s={wemS} scarf mace={2} maceGlow={0.4} pose={{ ...idle(f), mouth: 0.8, brow: -0.1, holdRotR: 20 }} />
        <Motes f={f} y0={100} h={700} count={26} color={C.gold} seed={50} speed={1.5} />
      </g>
    ),
  };
};

const s102a = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const hs = [420, 880, 1340, 1700];
  return {
    cam: { z: 1.0, cx: 960, cy: 560 },
    world: (
      <g>
        <Backdrop atmo="sunset" ground="grass" f={f} trees="live" sun={{ x: 1560, y: 700, r: 52 }} hills={["#1c1648", "#3a1c58"]} />
        {hs.map((x, i) => {
          const k = pop(t, i * 4, 9, 180);
          return (
            <g key={i} transform={`translate(${x} ${FLOOR}) scale(${k}) translate(${-x} ${-FLOOR})`}>
              <House x={x} k={1.0 + (i % 2) * 0.15} lit={1} f={f} />
            </g>
          );
        })}
        {[200, 640, 1100, 1560].map((x, i) => (
          <Villager key={i} x={x} f={f} k={0.95} jump={1} hue={["#6a4a2a", "#4a6a2a", "#6a2a4a", "#2a4a6a"][i]} />
        ))}
      </g>
    ),
  };
};

const s102b = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const hues = ["#3a6a9a", "#9a3a3a", "#5a8a3a", "#8a5a9a", "#9a8a3a", "#3a9a8a"];
  return {
    cam: pan(c, 1.12, 1.18, 960, 560),
    world: (
      <g>
        <Backdrop atmo="sunset" ground="grass" f={f} trees="live" sun={{ x: 1560, y: 700, r: 52 }} hills={["#1c1648", "#3a1c58"]} />
        {hues.map((h, i) => (
          <Villager key={i} x={420 + i * 220} y={FLOOR - (i % 2) * 8} f={f + i * 3} k={1.0} jump={1} hue={h} flip={i > 2} />
        ))}
        {hues.map((_, i) => (
          <Heart key={i} x={400 + i * 220} y={FLOOR - 300 - ((t * 3 + i * 14) % 70)} k={Math.min(1, (t - i * 2) / 5)} />
        ))}
      </g>
    ),
  };
};

const s103 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const look = t < 66 ? [0, 12, 32, 52].filter((v) => t >= v).length % 2 === 0 : false;
  const found = t >= 66;
  const ex = LE(t, [60, 90], [1380, 1100]);
  const hues = ["#3a6a9a", "#9a3a3a", "#5a8a3a", "#8a5a9a"];
  return {
    cam: { z: 1.0, cx: 960, cy: 560 },
    world: (
      <g>
        <Backdrop atmo="sunset" ground="grass" f={f} trees="live" sun={{ x: 1560, y: 700, r: 52 }} hills={["#1c1648", "#3a1c58"]} />
        {hues.map((h, i) => (
          <Villager key={i} x={300 + i * 420 + (i > 1 ? 100 : 0)} y={FLOOR - 4} f={f + i * 4} k={0.85} jump={1} hue={h} flip={i > 1} />
        ))}
        <Actor who="eggchan" x={ex} f={f} flip s={0.92} pose={{ ...idle(f, 1), armR: found ? 12 : 130, mouth: 1, brow: -0.1 }} />
        <Actor who="wemmbu" x={900} f={f} flip={look} s={wemS} scarf mace={2} maceGlow={0.3} pose={{ ...idle(f), look: found ? 0.8 : 0, brow: found ? -0.15 : 0.6, mouth: found ? 1 : -0.3, holdRotR: 20 }} />
      </g>
    ),
  };
};

const Home: React.FC<{ f: number; scroll?: number; fire?: number }> = ({ f, scroll = 0, fire = 1 }) => (
  <g>
    <Backdrop atmo="sunset" ground="grass" f={f} trees="live" scroll={scroll} sun={{ x: 1560, y: 700, r: 60 }} hills={["#1c1648", "#3a1c58"]} />
    <Base x={1560 - scroll * 0} k={1} />
    <Campfire x={1000} f={f} light={fire} />
  </g>
);

const s104 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const scroll = 8 * t;
  const p = wph(f, 0.32);
  return {
    cam: { z: 1.0, cx: 960, cy: 560 },
    world: (
      <g>
        <Backdrop atmo="sunset" ground="grass" f={f} trees="live" scroll={scroll} sun={{ x: 1560, y: 700, r: 60 }} hills={["#1c1648", "#3a1c58"]} />
        <Base x={2380 - scroll} k={1} />
        <Campfire x={1820 - scroll} f={f} />
        <Actor who="wemmbu" x={800} f={f} s={wemS} scarf mace={2} maceGlow={0.3} pose={{ ...walk(p, 0.7, f), brow: -0.1, mouth: 0.7, holdRotR: 20 }} />
        <Actor who="eggchan" x={950} f={f} s={0.92} pose={{ ...walk(p + 0.9, 0.7, f), mouth: 1 }} />
      </g>
    ),
  };
};

const s105 = (c: Ctx): ShotOut => {
  const { t, f } = c;
  const mk = LE(t, [14, 28], [1, 0]);
  const gotBread = t >= 44;
  const hold = t >= 20 && !gotBread;
  return {
    cam: pan(c, 1.05, 1.12, 960, 560),
    world: (
      <g>
        <Home f={f} />
        <Actor who="wemmbu" x={830} f={f} s={wemS} scarf mace={mk > 0.02 ? 2 : 0} maceK={mk} maceGlow={0.3} bread={gotBread} pose={{ ...idle(f), brow: -0.1, mouth: 0.8, armR: gotBread ? 90 : 12, holdRotR: 20 }} />
        <Actor who="eggchan" x={1010} f={f} flip s={0.92} bread={hold || t >= 20 && t < 44} pose={{ ...idle(f, 1), armR: t >= 20 && t < 44 ? 80 : 12, mouth: 1, holdRotR: 10 }} />
        {t >= 26 && t < 40 && <Burst cx={830} cy={460} t={t - 26} n={26} colors={[C.violet, C.gold, C.lav]} speed={10} life={16} gravity={-0.1} />}
      </g>
    ),
  };
};

const Valley: React.FC<{ f: number }> = ({ f }) => (
  <g>
    {[-1900, -1500, -1150, -800, 2150, 2500, 2850, 3200].map((x, i) => (
      <g key={i}>
        <House x={x} y={FLOOR} k={0.8 + (i % 3) * 0.1} lit={1} f={f + i * 9} />
      </g>
    ))}
  </g>
);

const s106 = (c: Ctx): ShotOut => {
  const { f } = c;
  return {
    cam: pan(c, 1.16, 0.62, 960, 600, 960, 470),
    world: (
      <g>
        <Home f={f} />
        <Valley f={f} />
        <Actor who="wemmbu" x={890} f={f} s={0.92} sy={0.76} scarf pose={{ ...sit(f), mouth: 0.9, brow: -0.1 }} />
        <Actor who="eggchan" x={1110} f={f} flip s={0.92} sy={0.76} pose={{ ...sit(f, 2), mouth: 1 }} />
        <Motes f={f} y0={160} h={640} count={34} color={C.fireHot} seed={62} speed={1.2} w={3000} />
        <SunDisc x={1560} y={700} r={60} />
      </g>
    ),
  };
};

export const CH5_10: Record<string, (c: Ctx) => ShotOut> = {
  "5.1": s51,
  "5.2": s52,
  "5.3a": s53a,
  "5.3b": s53b,
  "5.4": s54,
  "5.5": s55,
  "5.6a": s56a,
  "5.6b": s56b,
  "5.7": s57,
  "6.1": s61,
  "6.2a": s62a,
  "6.2b": s62b,
  "6.3": s63,
  "6.4": s64,
  "7.1": s71,
  "7.2": s72,
  "7.3a": s73a,
  "7.3b": s73b,
  "7.4": s74,
  "7.5": s75,
  "7.6": s76,
  "7.7": s77,
  "8.1": s81,
  "8.2": s82,
  "8.3": s83,
  "8.4": s84,
  "8.5": s85,
  "9.1": s91,
  "9.2": s92,
  "9.3": s93,
  "9.4": s94,
  "10.1": s101,
  "10.2a": s102a,
  "10.2b": s102b,
  "10.3": s103,
  "10.4": s104,
  "10.5": s105,
  "10.6": s106,
};

export { fearAt };
