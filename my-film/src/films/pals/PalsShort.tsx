import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, interpolate, staticFile, spring, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import lunch from "./lunch.json";
import note from "./note.json";
import bday from "./bday.json";

/**
 * "Fake Friend vs Real Friend" Shorts. Pictures: studio/blender/pals. This file is the edit and the hand-drawn 2D layer.
 * Same trouble twice, once per friend: a red or green label says who is being tested, one line says what goes wrong.
 */
const { fontFamily } = loadFont();
const INK = "#17121f", CREAM = "#fffaf0", YEL = "#ffe14a", RED = "#ff5648", GREEN = "#6dff8c";
type Data = { total: number; shots: { f: number; d: number; label: string; sit: string }[]; lines: { id: string; who: string; f: number; n: number; t: string; words: [string, number][] }[]; fx: [number, string, number][] };
const DATA = { lunch, note, bday } as unknown as Record<string, Data>;
export type PalsKey = "lunch" | "note" | "bday";
export const PALS_FRAMES: Record<PalsKey, number> = { lunch: DATA.lunch.total, note: DATA.note.total, bday: DATA.bday.total };
const cl = (x: number) => Math.max(0, Math.min(1, x));
const back = (x: number) => { const t = cl(x) - 1; return t * t * (2.6 * t + 1.6) + 1; };
const pop = (t: number, st = 240) => spring({ frame: t, fps: 30, config: { damping: 12, stiffness: st } });
const txt = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px ${INK}`, paintOrder: "stroke fill", textShadow: "0 8px 0 rgba(0,0,0,0.42)", lineHeight: 1 });

// ---- drawing helpers
const D: React.FC<{ d: string; k: number; c?: string; w?: number; fill?: string }> = ({ d, k, c = INK, w = 10, fill = "none" }) => (
  <>
    {fill !== "none" && <path d={d} fill={fill} opacity={cl((k - 0.45) * 3)} />}
    <path d={d} pathLength={1} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={1} strokeDashoffset={1 - cl(k)} opacity={k > 0.01 ? 1 : 0} />
  </>
);
const W: React.FC<{ x: number; y: number; s: number; k: number; c?: string; r?: number; children: string }> = ({ x, y, s, k, c = CREAM, r = 0, children }) => (
  <text x={0} y={0} fontFamily={fontFamily} fontSize={s} fill={c} stroke={INK} strokeWidth={s * 0.2} paintOrder="stroke" textAnchor="middle" transform={`translate(${x} ${y}) rotate(${r}) scale(${Math.max(0.001, back(k))})`} opacity={cl(k * 4)}>{children}</text>
);
const Heart: React.FC<{ x: number; y: number; s: number; t: number; dur: number; f: number }> = ({ x, y, s, t, dur, f }) => (t < 0 || t > dur ? null : (
  <g transform={`translate(${x} ${y - t * 1.1}) scale(${s * (1 + 0.06 * Math.sin(f / 4 + x))})`} opacity={1 - cl((t - dur + 10) / 10)}><D d="M 0 56 C -96 -10 -64 -84 -4 -38 C 62 -84 94 -8 0 56 Z" k={t / 11} fill="#ff5a7a" w={12} /></g>
));
const Focus: React.FC<{ t: number; dur: number; x: number; y: number; c?: string; hole?: number }> = ({ t, dur, x, y, c = INK, hole = 640 }) => {
  if (t < 0 || t > dur) return null;
  const st = Math.floor(t / 2);
  return <g opacity={1 - cl((t - dur + 7) / 7)}>{Array.from({ length: 44 }, (_, i) => { const n = Math.sin((i + 1) * 127.1 + st * 31.7) * 43758.5, q = n - Math.floor(n), a = (i / 44) * Math.PI * 2 + q * 0.1, w = 0.008 + q * 0.016, h = hole + q * 240, p = (an: number, d: number) => `${x + Math.cos(an) * d * 0.78} ${y + Math.sin(an) * d * 1.15}`; return <path key={i} d={`M ${p(a, h)} L ${p(a - w, 2100)} L ${p(a + w, 2100)} Z`} fill={c} />; })}</g>;
};
/** drawn "HA HA" that hops around a laughing person */
const Ha: React.FC<{ t: number; dur: number; at: [number, number, number][]; f: number }> = ({ t, dur, at, f }) => (t < 0 || t > dur ? null : <>{at.map(([x, y, s], i) => <W key={i} x={x} y={y - 8 * Math.abs(Math.sin((f + i * 7) / 5))} s={s} k={cl((t - i * 5) / 6) - cl((t - dur + 6) / 6)} c={YEL} r={[-12, 10, -6, 14][i % 4]}>HA!</W>)}</>);
const Tear: React.FC<{ x: number; y: number; t: number; dur: number }> = ({ x, y, t, dur }) => (t < 0 || t > dur ? null : <g opacity={1 - cl((t - dur + 6) / 6)}>{[0, 1].map((i) => { const q = ((t + i * 14) % 28) / 28; return <path key={i} d={`M ${x + i * 14} ${y + q * 90} q -16 26 0 34 q 16 -8 0 -34 Z`} fill="#7fd0ff" stroke={INK} strokeWidth={5} opacity={Math.sin(q * Math.PI)} />; })}</g>);

/** what is drawn over each shot; t counts frames inside the shot */
const Art: React.FC<{ film: PalsKey; i: number; t: number; d: number; f: number }> = ({ film, i, t, d, f }) => {
  const key = `${film}${i}`;
  switch (key) {
    case "lunch0": return <><Focus t={t - 5} dur={18} x={420} y={1150} /><W x={520} y={1330} s={150} k={cl((t - 9) / 6) - cl((t - 34) / 6)} c={YEL} r={-8}>SPLAT!</W><Ha t={t - 26} dur={90} f={f} at={[[960, 560, 92], [640, 590, 74], [980, 1080, 70]]} /></>;
    case "lunch1": return <><Focus t={t - 10} dur={14} x={420} y={1150} />{[[560, 700, 1.0, 104], [690, 600, 0.6, 110], [470, 590, 0.5, 116]].map(([x, y, s, a], q) => <Heart key={q} x={x} y={y} s={s} t={t - a} dur={52} f={f} />)}</>;
    case "lunch2": return <><W x={420} y={1000} s={104} k={cl((t - 28) / 6) - cl((t - 62) / 6)} c={RED} r={-7}>THUD!</W>{t > 74 && <g transform="translate(250 560)"><D d="M -70 0 C -80 -60 60 -70 70 -8 C 78 50 -50 60 -70 0 Z M -40 40 L -66 84" k={(t - 74) / 9} fill={CREAM} w={9} /><W x={0} y={22} s={64} k={(t - 80) / 6} c="#d8d4e8">...</W></g>}</>;
    case "lunch3": return <>{t > 26 && t < 84 && <g transform={`translate(${430 + Math.sin(f / 4) * 10} 830)`}><D d="M 0 0 C 10 60 10 90 6 140 M -40 100 L 6 146 L 50 98" k={(t - 26) / 9} c={GREEN} w={18} /></g>}{[[540, 640, 0.9, 112], [660, 560, 0.55, 118]].map(([x, y, s, a], q) => <Heart key={q} x={x} y={y} s={s} t={t - a} dur={44} f={f} />)}</>;
    case "lunch4": return <><Focus t={t - 7} dur={16} x={380} y={1150} /><W x={510} y={1360} s={140} k={cl((t - 11) / 6) - cl((t - 36) / 6)} c={YEL} r={-8}>SPLAT!</W>{t > 62 && t < 104 && [[620, 640], [760, 560]].map(([x, y], q) => <W key={q} x={x} y={y} s={[120, 90][q]} k={cl((t - 62 - q * 6) / 6) - cl((t - 98) / 6)} c={CREAM} r={[-8, 12][q]}>?</W>)}{[[520, 640, 1.2, 166], [700, 540, 0.7, 174], [380, 560, 0.6, 180], [880, 620, 0.55, 188]].map(([x, y, s, a], q) => <Heart key={q} x={x} y={y} s={s} t={t - a} dur={70} f={f} />)}</>;
    case "note0": return <><Focus t={t - 2} dur={16} x={330} y={900} /><W x={330} y={660} s={150} k={cl((t - 2) / 5) - cl((t - 24) / 6)} c={YEL} r={-10}>SLAP!</W><Ha t={t - 104} dur={46} f={f} at={[[940, 480, 70], [700, 440, 56]]} /></>;
    case "note1": return <><Ha t={t - 20} dur={d - 22} f={f} at={[[180, 500, 96], [560, 480, 84], [900, 520, 78], [120, 1050, 66]]} /><Tear x={860} y={650} t={t - 44} dur={70} /></>;
    case "note2": return <>{t > 60 && t < 108 && <D d="M 410 780 C 470 720 560 710 640 770 M 590 730 L 646 776 L 586 800" k={cl((t - 60) / 9) - cl((t - 100) / 6)} c={GREEN} w={16} />}{t > 98 && t < 140 && <W x={800} y={520} s={140} k={cl((t - 98) / 6) - cl((t - 134) / 6)} c={YEL} r={10}>?</W>}</>;
    case "note3": return <><Focus t={t - 25} dur={14} x={330} y={900} c="#ffffff" /><W x={330} y={640} s={130} k={cl((t - 25) / 5) - cl((t - 46) / 6)} c={GREEN} r={-9}>SLAP!</W>{[[560, 520, 1.0, 84], [700, 450, 0.6, 92], [430, 440, 0.5, 98]].map(([x, y, s, a], q) => <Heart key={q} x={x} y={y} s={s} t={t - a} dur={70} f={f} />)}</>;
    case "bday0": return <g opacity={cl((t - 8) / 8)}><g transform="translate(860 560)"><D d="M 0 -88 A 88 88 0 1 1 -1 -88 Z" k={(t - 6) / 12} fill={CREAM} w={12} /><path d={`M 0 0 L ${Math.sin(interpolate(t, [10, 130], [0, Math.PI * 4])) * 62} ${-Math.cos(interpolate(t, [10, 130], [0, Math.PI * 4])) * 62}`} stroke={INK} strokeWidth={10} strokeLinecap="round" /><path d={`M 0 0 L ${Math.sin(interpolate(t, [10, 130], [Math.PI, Math.PI * 1.333])) * 40} ${-Math.cos(interpolate(t, [10, 130], [Math.PI, Math.PI * 1.333])) * 40}`} stroke={RED} strokeWidth={13} strokeLinecap="round" /></g></g>;
    case "bday1": return <g transform={`translate(${cl(1 - back(t / 9)) * 500} 0)`}><D d="M 90 470 L 990 460 L 996 668 L 560 672 L 520 740 L 470 674 L 84 676 Z" k={1} fill="#ffffff" w={12} /><circle cx={190} cy={568} r={62} fill="#ff8a4a" stroke={INK} strokeWidth={10} /><D d="M 140 548 C 160 500 222 500 242 548" k={1} fill="#d9a441" w={9} />{Array.from({ length: 26 }, (_, q) => { const h = 16 + 62 * Math.abs(Math.sin(q * 1.7) * Math.cos(q * 0.6)), on = t > 15 + q * 1.6; return <rect key={q} x={300 + q * 25} y={568 - h / 2} width={13} height={h} rx={6} fill={on ? "#4aa8ff" : "#c8c4d4"} />; })}</g>;
    case "bday2": return <><g opacity={cl(t / 5)}><path d="M 40 380 L 40 300 L 120 300 M 960 300 L 1040 300 L 1040 380 M 1040 1520 L 1040 1600 L 960 1600 M 120 1600 L 40 1600 L 40 1520" fill="none" stroke="#fff" strokeWidth={14} strokeLinecap="round" /></g>{Array.from({ length: 22 }, (_, q) => { const x = (q * 173) % 1080, y = ((q * 97 + t * (7 + (q % 4) * 2)) % 1500) + 260; return <rect key={q} x={x} y={y} width={20} height={32} fill={[RED, YEL, GREEN, "#5ad8ff", "#ff7ad0"][q % 5]} transform={`rotate(${t * 6 + q * 40} ${x} ${y})`} />; })}</>;
    case "bday3": return <>{t > 34 && t < 74 && [0, 1, 2].map((q) => <D key={q} d={`M ${760 + q * 34} ${800 - (t - 34) * 3} q -26 -30 0 -60 q 26 -30 0 -60`} k={cl((t - 34 - q * 3) / 10) - cl((t - 64) / 9)} c="#d8d4e8" w={9} />)}<Tear x={468} y={800} t={t - 46} dur={34} />{[0, 1, 2].map((q) => <W key={q} x={[860, 930, 800][q]} y={[620, 780, 480][q]} s={104} k={(t - 80 - q * 7) / 5} c={YEL} r={[8, -6, -10][q]}>KNOCK</W>)}<Focus t={t - 86} dur={40} x={500} y={820} /></>;
    case "bday4": return <>{t > 100 && t < 150 && <D d="M 610 700 l -26 -44 M 690 684 l 0 -52 M 770 700 l 28 -42" k={cl((t - 100) / 7) - cl((t - 142) / 6)} c={YEL} w={13} />}{[[560, 620, 1.0, 146], [720, 540, 0.6, 152]].map(([x, y, s, a], q) => <Heart key={q} x={x} y={y} s={s} t={t - a} dur={50} f={f} />)}</>;
    case "bday5": return <><Ha t={t - 100} dur={58} f={f} at={[[210, 640, 80], [900, 610, 88]]} />{[[540, 600, 1.1, 10], [690, 510, 0.6, 18], [400, 520, 0.5, 24]].map(([x, y, s, a], q) => <Heart key={q} x={x} y={y} s={s} t={t - a} dur={76} f={f} />)}</>;
    case "bday6": return <>{t > 70 && t < 118 && <W x={240} y={520} s={130} k={cl((t - 70) / 6) - cl((t - 112) / 6)} c={YEL} r={-8}>?</W>}<Ha t={t - 124} dur={60} f={f} at={[[620, 470, 78], [900, 440, 86]]} /></>;
    default: return null;
  }
};
/** the note, drawn big: KICK ME becomes KEEP ME */
const Paper: React.FC<{ t: number }> = ({ t }) => {
  const s = back((t - 6) / 10);
  return t < 6 ? null : (
    <div style={{ position: "absolute", left: 540, top: 1140, transform: `translate(-50%,-50%) rotate(${-4 + 2 * Math.sin(t / 14)}deg) scale(${s})`, width: 760, height: 560, background: "#fff48a", border: `14px solid ${INK}`, borderRadius: 14, boxShadow: "0 22px 0 rgba(0,0,0,0.35)" }}>
      <svg width={732} height={532} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <g fontFamily={fontFamily} fontSize={230} fill="#2a1a30"><text x={300} y={236} textAnchor="end" fill={t < 56 ? "#2a1a30" : "#1fae4e"}>K</text><text x={366} y={466} textAnchor="middle">ME</text></g>
        {/* the crossed-out ICK drops off the page, EEP pops in right after the K */}
        <g transform={`translate(0 ${Math.max(0, t - 50) ** 2 * 3}) rotate(${Math.max(0, t - 50) * 1.6} 430 160)`} opacity={t < 50 ? 1 : Math.max(0, 1 - (t - 50) / 9)}>
          <text x={306} y={236} fontFamily={fontFamily} fontSize={230} fill="#2a1a30">ICK</text>
          <D d="M 312 88 L 580 244 M 312 238 L 578 92" k={(t - 32) / 10} c={RED} w={22} />
        </g>
        <g transform="translate(306 236)"><text fontFamily={fontFamily} fontSize={230} fill="#1fae4e" transform={`scale(${Math.max(0.001, back((t - 56) / 9))})`}>EEP</text></g>
        <D d="M 612 470 C 548 424 568 372 612 402 C 658 370 680 424 612 470 Z" k={(t - 74) / 10} c={RED} w={12} fill="#ff5a7a" />
      </svg>
    </div>
  );
};

const LAB: Record<string, [string, string]> = { F: ["FAKE FRIEND", RED], R: ["REAL FRIEND", GREEN] };
const YLAB: Record<PalsKey, string> = { lunch: "YOUR TURN", note: "", bday: "YOUR BIRTHDAY" };
const WHO: Record<string, string> = { Y: "#a8d8ff", F: "#ffb48a", R: "#a6ffba" };

export const PalsShort: React.FC<{ film: PalsKey; still?: boolean }> = ({ film, still = false }) => {
  const f = useCurrentFrame(), S = DATA[film], i = S.shots.reduce((k, s, q) => (f >= s.f ? q : k), 0), s = S.shots[i], t = f - s.f;
  const [name, col] = LAB[s.label] ?? [YLAB[film], YEL], same = i > 0 && S.shots[i - 1].label === s.label, seed = Math.floor(f / 4) % 7;
  const line = S.lines.find((l) => f >= l.f - 1 && f < l.f + l.n + 9), talking = (q: number) => S.lines.some((l) => q > l.f - 4 && q < l.f + l.n + 4);
  // wipe between friends: a coloured brush stroke crosses the picture
  const hard = film === "bday" && i < 2 && (i === 0 || t < 8); // party to lonely table: a hard cut, the wipe read as a flash
  const nx = S.shots[i + 1], wipe = hard ? -1 : nx && f >= nx.f - 4 ? (f - nx.f + 4) / 8 : i > 0 && t < 4 ? (t + 4) / 8 : -1, wc = nx && f >= nx.f - 4 ? (LAB[nx.label]?.[1] ?? YEL) : col;
  const paper = film === "note" && i === 4;
  return (
    <AbsoluteFill style={{ background: "#120e26" }}>
      <OffthreadVideo src={staticFile(`life/pal-${film}.mp4`)} muted style={{ width: 1080, height: 1920, transform: film === "bday" && i === 0 ? `scale(${1 + 0.1 * (1 - (1 - cl(f / 40)) ** 3)})` : undefined, transformOrigin: "50% 6%" }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(14,10,44,0.72) 0%, rgba(14,10,44,0) 27%, rgba(14,10,44,0) 70%, rgba(14,10,44,0.45) 100%)" }} />
      <svg width={1080} height={1920} style={{ position: "absolute" }}>
        <defs><filter id="boil" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency={0.013} numOctaves={2} seed={seed + 1} /><feDisplacementMap in="SourceGraphic" scale={9} xChannelSelector="R" yChannelSelector="G" /></filter></defs>
        <g filter="url(#boil)">{/* bday: one thing to look at first, the confetti only bursts when the lie breaks (1.75 s) */}
          {film === "bday" && i === 0 ? t > 52 && <Art film={film} i={2} t={t - 52} d={s.d} f={f} /> : <Art film={film} i={film === "bday" ? [2, 0, 3, 4, 5, 6][i] : i} t={t} d={s.d} f={f} />}</g>
      </svg>
      {paper && <Paper t={t} />}
      <div style={{ position: "absolute", top: 92, width: 1080, textAlign: "center" }}>
        <div style={{ ...txt(22), fontSize: 148, color: col, letterSpacing: 3, transform: `scale(${same || i === 0 ? 1 : 0.7 + 0.3 * pop(t)})` }}>{name}</div>
        <div style={{ ...txt(14), fontSize: s.sit.length > 22 ? 62 : 74, color: CREAM, letterSpacing: 1.5, marginTop: 10, transform: `scale(${i === 0 ? 1 : 0.8 + 0.2 * pop(t - 3)})` }}>{s.sit}</div>
      </div>
      {line && !still && (
        <div style={{ position: "absolute", left: 40, right: 130, top: 1420, textAlign: "center", ...txt(17), fontSize: line.t.length > 22 ? 78 : 96, letterSpacing: 1 }}>
          {line.t.split(" ").map((w, q, a) => { const at = line.f + Math.floor((line.words[Math.min(line.words.length - 1, Math.round((q / a.length) * line.words.length))]?.[1] ?? 0) * 30); return <span key={q} style={{ display: "inline-block", margin: "0 10px", color: f >= at ? WHO[line.who] : "#aaa5bd", transform: `scale(${f >= at ? 1 + 0.14 * Math.exp(-(f - at) / 4) : 1})` }}>{w.replace(/[.,]$/, "").toUpperCase()}</span>; })}
        </div>
      )}
      {wipe >= 0 && <svg width={1080} height={1920} style={{ position: "absolute" }}><path d={`M ${-1500 + wipe * 2700} -40 L ${-260 + wipe * 2700} -40 L ${-460 + wipe * 2700} 1960 L ${-1700 + wipe * 2700} 1960 Z`} fill={wc} stroke={INK} strokeWidth={18} /></svg>}
      <Audio src={staticFile(`life/pal-${film}-score.wav`)} volume={(q) => 0.34 * (talking(q) ? 0.62 : 1) * cl((S.total - q) / 16)} />
      {film !== "bday" && <Audio src={staticFile("life/amb-class.wav")} loop volume={0.04} />}
      {S.fx.map(([a, file, v], q) => <Sequence key={q} from={a} layout="none"><Audio src={staticFile(file)} volume={(z) => v * (talking(a + z) ? 0.6 : 1)} /></Sequence>)}
      {S.shots.slice(1).map((x, q) => <Sequence key={`w${q}`} from={x.f - 4} layout="none"><Audio src={staticFile(`fx/move${q % 4}.wav`)} volume={0.16} /></Sequence>)}
      {S.lines.map((l) => <Sequence key={l.id} from={l.f} layout="none"><Audio src={staticFile(`voice/pal-${l.id}.wav`)} volume={1} /></Sequence>)}
    </AbsoluteFill>
  );
};
