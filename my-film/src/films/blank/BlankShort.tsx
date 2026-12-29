import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, staticFile, spring, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import film from "./film.json";
import film60 from "../blank60/film.json";

/**
 * "What If You Had No Shadow?"  Pictures: studio/blender/blank. This file is the edit: captions on the words, the hand-drawn
 * diagrams that explain the rules of the city, the countdown to noon, music and sound.
 */
const { fontFamily } = loadFont();
type Shot = { k: string; f: number; d: number; clock?: number | [number, number][] | null };
type Line = { id: string; who: string; f: number; n: number; t: string; words: [string, number][] };
type Film = { total: number; shots: Shot[]; lines: Line[]; fx: [number, string, number][] };
export const BLANK_FRAMES = (film as unknown as Film).total;
export const BLANK60_FRAMES = (film60 as unknown as Film).total;
const INK = "#17121f", CREAM = "#fffaf0", YEL = "#ffe14a", RED = "#ff5648", BLUE = "#8fd0ff";
const WHO: Record<string, string> = { N: YEL, Y: "#a8d8ff", M: "#ff8f9c", G: "#ffb48a", Yk: "#a8d8ff" };
const cl = (x: number) => Math.max(0, Math.min(1, x));
const back = (x: number) => { const t = cl(x) - 1; return t * t * (2.6 * t + 1.6) + 1; };
const io = (x: number) => { const t = cl(x); return t * t * (3 - 2 * t); };
const kv = (k: Shot["clock"], t: number) => { if (k == null) return 0; if (typeof k === "number") return k; let v = k[0][1]; for (let i = 0; i + 1 < k.length; i++) { const [a, x] = k[i], [b, y] = k[i + 1]; if (t >= b) v = y; else if (t > a) return x + (y - x) * io((t - a) / (b - a)); } return v; };

const D: React.FC<{ d: string; k: number; c?: string; w?: number; fill?: string; edge?: boolean }> = ({ d, k, c = CREAM, w = 10, fill = "none", edge = true }) => {
  const p = { d, pathLength: 1, strokeLinecap: "round" as const, strokeLinejoin: "round" as const, strokeDasharray: 1, strokeDashoffset: 1 - cl(k), fill: "none" };
  return k <= 0.01 ? null : <g>{fill !== "none" && <path d={d} fill={fill} opacity={cl((k - 0.45) * 3)} />}{edge && <path {...p} stroke={INK} strokeWidth={w + 10} opacity={0.75} />}<path {...p} stroke={c} strokeWidth={w} /></g>;
};
const W: React.FC<{ x: number; y: number; s: number; k: number; c?: string; r?: number; children: string }> = ({ x, y, s, k, c = CREAM, r = 0, children }) => (
  <text x={0} y={0} fontFamily={fontFamily} fontSize={s} fill={c} stroke={INK} strokeWidth={s * 0.2} paintOrder="stroke" textAnchor="middle" transform={`translate(${x} ${y}) rotate(${r}) scale(${Math.max(0.001, back(k))})`} opacity={cl(k * 4)}>{children}</text>
);
const Dash: React.FC<{ x1: number; y1: number; x2: number; y2: number; c?: string; w?: number; k?: number; f?: number }> = ({ x1, y1, x2, y2, c = YEL, w = 10, k = 1, f = 0 }) => (k <= 0 ? null : <line x1={x1} y1={y1} x2={x1 + (x2 - x1) * cl(k)} y2={y1 + (y2 - y1) * cl(k)} stroke={c} strokeWidth={w} strokeLinecap="round" strokeDasharray="4 30" strokeDashoffset={-f * 1.5} />);
const Focus: React.FC<{ t: number; dur: number; x: number; y: number; c?: string; hole?: number }> = ({ t, dur, x, y, c = INK, hole = 640 }) => {
  if (t < 0 || t > dur) return null;
  const st = Math.floor(t / 2);
  return <g opacity={1 - cl((t - dur + 7) / 7)}>{Array.from({ length: 40 }, (_, i) => { const n = Math.sin((i + 1) * 127.1 + st * 31.7) * 43758.5, q = n - Math.floor(n), a = (i / 40) * Math.PI * 2 + q * 0.1, w = 0.007 + q * 0.014, h = hole + q * 240, p = (an: number, d: number) => `${x + Math.cos(an) * d * 0.78} ${y + Math.sin(an) * d * 1.15}`; return <path key={i} d={`M ${p(a, h)} L ${p(a - w, 2100)} L ${p(a + w, 2100)} Z`} fill={c} />; })}</g>;
};
const Sun: React.FC<{ x: number; y: number; k: number; f: number }> = ({ x, y, k, f }) => (
  <g transform={`translate(${x} ${y}) scale(${Math.max(0.001, back(k))})`}>
    {Array.from({ length: 10 }, (_, i) => <line key={i} x1={0} y1={-92} x2={0} y2={-124 - 8 * Math.sin(f / 4 + i * 2)} stroke={YEL} strokeWidth={15} strokeLinecap="round" transform={`rotate(${i * 36 + f * 0.6})`} />)}
    <circle r={72} fill={YEL} stroke={INK} strokeWidth={11} />
  </g>
);
const DODGE: Record<string, string> = { left: "M 750 700 L 330 700 M 440 590 L 324 700 L 440 810", right: "M 330 700 L 750 700 M 640 590 L 756 700 L 640 810", down: "M 540 420 L 540 760 M 430 650 L 540 766 L 650 650" };

/** the drawing over each shot; t counts frames inside the shot, d is its length */
const Art: React.FC<{ k: string; t: number; d: number; f: number }> = ({ k, t, d, f }) => {
  const off = cl((t - d + 6) / 6);
  switch (k) {
    case "open": return <g><Focus t={t - 8} dur={16} x={540} y={1050} hole={760} /></g>;
    case "noonrule": { const u = io((t - 6) / 40); return <g><Sun x={170 + 370 * u} y={600 - 190 * Math.sin((u * Math.PI) / 2)} k={(t + 4) / 7} f={f} /></g>; }
    case "throat": return <Focus t={t + 4} dur={26} x={600} y={760} hole={700} />;
    case "fight": return <Focus t={t - 42} dur={16} x={540} y={1200} />;
    case "higher": { const u = io(t / d); return <g><D d="M 118 1300 L 118 420 M 70 480 L 118 412 L 166 480" k={t / 14} c={CREAM} w={13} /><circle cx={118} cy={1290 - 800 * u} r={30} fill={YEL} stroke={INK} strokeWidth={10} /></g>; }
    case "none": return <g><D d="M 300 1190 C 300 1090 780 1090 790 1190 C 790 1300 300 1300 296 1186" k={(t - 12) / 14} c={RED} w={13} /><W x={830} y={1090} s={130} k={(t - 24) / 7} c={RED} r={8}>?</W></g>;
    case "stand": { const h = io((t - 10) / 58); return <g opacity={cl((t - 8) / 6)}><D d={`M 118 1390 L 118 ${1390 - 1010 * h} M 78 1390 L 158 1390 M 78 ${1390 - 1010 * h} L 158 ${1390 - 1010 * h}`} k={1} c={YEL} w={12} />{[1, 2, 3].map((q) => <W key={q} x={218} y={1390 - 336 * q + 62} s={104} k={(h - q / 3 + 0.06) * 12} c={YEL}>{String(q)}</W>)}</g>; }
    case "clock": return <W x={540} y={420} s={210} k={(t - 30) / 8} c={YEL} r={-3}>11:59</W>;
    case "hawaii": { const u = io(t / 90), x = 190 + 328 * u, y = 470 - 250 * Math.sin(u * Math.PI / 2); return <g><Dash x1={x} y1={y + 100} x2={518 + 330 * (1 - u)} y2={1500} f={f} k={(t - 6) / 12} /><Sun x={x} y={y} k={1} f={f} /></g>; }
    case "noshadow": return <g><D d="M 300 1230 C 300 1120 780 1120 790 1230 C 790 1350 300 1350 296 1226" k={(t - 12) / 14} c={YEL} w={13} /><W x={540} y={500} s={170} k={(t - 26) / 8} c={YEL} r={-4}>NO SHADOW</W></g>;
    case "away": return <g opacity={1 - off}><Sun x={170} y={470} k={(t - 2) / 8} f={f} /><Dash x1={235} y1={560} x2={600} y2={1500} f={f} k={(t - 8) / 14} w={13} /><D d="M 560 1500 L 700 1610 M 700 1500 L 560 1610" k={(t - 22) / 8} c={RED} w={20} /></g>;
    case "left": case "right": case "down": return <g transform="translate(0 -210)"><D d={DODGE[k]} k={(t + 2) / 5} c={CREAM} w={34} /></g>;
    case "bell": return <g>{[0, 1, 2].map((q) => { const u = (t - 28 - q * 7) / 26; return u > 0 && u < 1 ? <circle key={q} cx={540} cy={830} r={260 + 560 * u} fill="none" stroke={YEL} strokeWidth={16 * (1 - u)} /> : null; })}<W x={540} y={400} s={260} k={(t - 28) / 7} c={YEL} r={-4}>NOON</W></g>;
    case "swing": return <g>{[[17, 700, 470], [64, 420, 430]].map(([a, x, y], i) => <W key={i} x={x} y={y} s={112} k={cl((t - a) / 5) - cl((t - a - 18) / 5)} r={i ? 8 : -8}>WHIFF</W>)}</g>;
    case "falls": return <W x={560} y={560} s={180} k={cl((t - 32) / 5) - cl((t - 56) / 6)} c={YEL} r={-7}>THUD!</W>;
    case "itswings": return <Focus t={t - 10} dur={24} x={540} y={900} c="#c9b6ff" />;
    case "two": return <g><W x={200} y={790} s={170} k={(t - 5) / 6} c={BLUE} r={-6}>1</W><W x={900} y={800} s={170} k={(t - 13) / 6} c={BLUE} r={6}>2</W></g>;
    case "gatefalls": return <W x={600} y={620} s={190} k={cl((t - (d < 60 ? 12 : 44)) / 5) - cl((t - (d < 60 ? 32 : 66)) / 6)} c={CREAM} r={-6}>CLANG!</W>;
    case "grow": { const u = cl((t - 4) / 26); return <g opacity={1 - off}><Dash x1={520} y1={1390} x2={60} y2={260} f={f} k={u} w={12} /><Dash x1={570} y1={1390} x2={1010} y2={260} f={f} k={u} w={12} /></g>; }
    case "takesyours": return <g transform={`translate(420 ${560 - t * 1.1})`} opacity={cl((t - 20) / 6)}><D d="M 0 56 C -96 -10 -64 -84 -4 -38 C 62 -84 94 -8 0 56 Z" k={(t - 20) / 10} fill="#ff5a7a" c="#ff5a7a" w={10} /></g>;
    default: return null;
  }
};

// captions: 1 to 3 words at a time, on the spoken words
type Chunk = { a: number; b: number; who: string; w: [string, number][] };
const chunks = (S: Film): Chunk[] => S.lines.flatMap((l) => {
  const o: Chunk[] = [];
  l.words.forEach(([q, s], i) => {
    const f = l.f + Math.round(s * 30), c = o[o.length - 1], pq = i ? l.words[i - 1][0] : "";
    if (!c || c.w.length >= 3 || /[.,!?]$/.test(pq) || c.w.reduce((n, x) => n + x[0].length + 1, 0) + q.length > 14) o.push({ a: f, b: 0, who: l.who, w: [[q, f]] }); else c.w.push([q, f]);
  });
  if (o.length) o[0].a = Math.min(o[0].a, l.f + 1);
  return o.map((c, i) => ({ ...c, b: i + 1 < o.length ? o[i + 1].a : l.f + l.n + 5 }));
});
/** one edit, two films: the long story and the one-minute cut */
const make = (S: Film, o: { video: string; score: string; title: [string, string]; until: number; capFrom?: number; timed: string[]; sizes: [number, number] }): React.FC => {
const CH = chunks(S), talk = S.lines.map((l) => [l.f - 3, l.f + l.n + 3]), TIMED = o.timed;
const Short: React.FC = () => {
  const f = useCurrentFrame(), i = S.shots.reduce((k, s, q) => (f >= s.f ? q : k), 0), s = S.shots[i], t = f - s.f, seed = Math.floor(f / 4) % 7;
  const c = CH.find((x) => f >= x.a && f < x.b), len = c ? c.w.reduce((n, x) => n + x[0].length + 1, 0) : 0;
  const left = TIMED.includes(s.k) ? Math.ceil(kv(s.clock, t / 30)) : 0, dial = c && c.who !== "N";
  const lift = s.k === "gatefalls" && s.d < 60; // the short cut shows the gate early, straight after daylight: too dark for a phone
  const ttl = 1 - cl((f - o.until) / 8);
  return (
    <AbsoluteFill style={{ background: "#120e26" }}>
      <OffthreadVideo src={staticFile(o.video)} muted style={{ width: 1080, height: 1920, filter: lift ? "brightness(1.7) saturate(1.05)" : undefined }} />
      {lift && <AbsoluteFill style={{ background: "radial-gradient(ellipse 70% 45% at 22% 48%, rgba(255,150,60,0.34), rgba(255,120,40,0) 100%)", mixBlendMode: "screen" }} />}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 78% 66% at 50% 48%, rgba(14,8,40,0) 55%, rgba(14,8,40,0.5) 100%)" }} />
      <svg width={1080} height={1920} style={{ position: "absolute" }}>
        <defs><filter id="boil" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency={0.013} numOctaves={2} seed={seed + 1} /><feDisplacementMap in="SourceGraphic" scale={9} xChannelSelector="R" yChannelSelector="G" /></filter></defs>
        <g filter="url(#boil)"><Art k={s.k} t={t} d={s.d} f={f} /></g>
      </svg>
      {ttl > 0 && (
        <div style={{ position: "absolute", top: 120, width: 1080, textAlign: "center", fontFamily, lineHeight: 0.98, opacity: ttl, WebkitTextStroke: `24px ${INK}`, paintOrder: "stroke fill", textShadow: "0 9px 0 rgba(0,0,0,0.45)" }}>
          <div style={{ fontSize: o.sizes[0], color: CREAM, letterSpacing: 2 }}>{o.title[0]}</div>
          <div style={{ fontSize: o.sizes[1], color: YEL, letterSpacing: 3 }}>{o.title[1]}</div>
        </div>
      )}
      {left > 0 && s.k !== "bell" && <div style={{ position: "absolute", top: 110, width: 1080, textAlign: "center", fontFamily, fontSize: 190, lineHeight: 1, color: left <= 10 ? RED : CREAM, WebkitTextStroke: `26px ${INK}`, paintOrder: "stroke fill" }}>{left}</div>}
      {c && c.a >= (o.capFrom ?? -99) && (
        <div style={{ position: "absolute", left: 60, right: 120, top: 1330, height: 150, display: "flex", alignItems: "center", justifyContent: "center", fontFamily, fontSize: len > 15 ? 100 : 122, lineHeight: 1, letterSpacing: 2, WebkitTextStroke: `20px ${INK}`, paintOrder: "stroke fill", textShadow: "0 8px 0 rgba(0,0,0,0.42)", whiteSpace: "nowrap", transform: `scale(${0.82 + 0.18 * spring({ frame: f - c.a + 1, fps: 30, config: { damping: 13, stiffness: 320 } })})` }}>
          {c.w.map(([w, a], q) => { const on = f >= a && (q + 1 >= c.w.length || f < c.w[q + 1][1]); return <span key={q} style={{ margin: "0 13px", color: dial ? WHO[c.who] : on ? YEL : CREAM }}>{w.replace(/[.,]$/, "").toUpperCase()}</span>; })}
        </div>
      )}
      <Audio src={staticFile(o.score)} volume={(q) => 0.4 * (talk.some(([a, b]) => q > a && q < b) ? 0.6 : 1)} />
      {S.fx.map(([a, file, v], q) => <Sequence key={q} from={a} layout="none"><Audio src={staticFile(file)} volume={v} /></Sequence>)}
      {S.lines.map((l) => <Sequence key={l.id} from={l.f} layout="none"><Audio src={staticFile(`voice/blk-${l.id}.wav`)} volume={1} /></Sequence>)}
    </AbsoluteFill>
  );
};
return Short;
};
export const BlankShort = make(film as unknown as Film, { video: "life/blank-full.mp4", score: "life/blank-score.wav", title: ["WHAT IF YOU HAD", "NO SHADOW?"], until: 84, timed: ["sixty", "away", "know", "left", "right", "down", "bell"], sizes: [118, 196] });
export const Blank60Short = make(film60 as unknown as Film, { video: "life/blank60.mp4", score: "life/blank60-score.wav", title: ["WHAT IF SHADOWS", "COULD FIGHT?"], until: 46, capFrom: 50, timed: ["clock60", "noonrule", "left", "right", "down", "bell"], sizes: [128, 186] });
