import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import timeline from "./timeline.json";
import ages from "./ages.json";
import edit from "./cuts.json";
import gains from "./gains.json";
import { Doodles, DoodleCues } from "./Doodles";

/**
 * "What If Every Lie Made You One Year Older?" Long-form 3D story. Pictures: studio/blender/lies/story.py.
 * This file is the edit layer: word-timed captions, the AGE counter (same ages.json as Blender), score (scripts/make-lies-score.mjs), few effects.
 */
const { fontFamily } = loadFont();
const INK = "#0d0a16", CREAM = "#fffaf0", YEL = "#ffe14a", RED = "#ff7a66";
type Line = { id: string; r: string; t: string; from: number; say: number; n: number; dur: number; words: [string, number][] };
const L = timeline.lines as unknown as Line[];
export const LIES_FRAMES: number = timeline.total;
const at = (id: string) => L.find((x) => x.id === id)!;
const fr = (id: string, k: number) => at(id).from + at(id).dur * k;

const CUTS = (edit as { cuts: { f: number; w: number; d: number; l: string }[] }).cuts, FXS = (edit as unknown as { fx: [number, string, number][] }).fx;

// ---- captions: balanced groups of 2 to 4 words, every word lights up when it is spoken
type Cap = { from: number; to: number; words: { t: string; at: number }[]; who: string };
const CAPS: Cap[] = L.flatMap((l) => {
  const w = l.t.split(" "), out: Cap[] = [];
  const time = (i: number) => l.say + Math.floor((l.words[Math.min(l.words.length - 1, Math.round((i / w.length) * l.words.length))]?.[1] ?? 0) * 30) - 1;
  const at_: number[] = [];
  w.forEach((_, i) => at_.push(Math.max(time(i), i ? at_[i - 1] + 2 : l.say - 1)));
  const phrases: number[][] = [[]];
  w.forEach((x, i) => { phrases[phrases.length - 1].push(i); if (/[.,!?]$/.test(x) && i < w.length - 1) phrases.push([]); });
  for (const ph of phrases) {
    const len = ph.map((i) => w[i]).join(" ").length, n = Math.max(1, Math.ceil(Math.max(ph.length / 4, len / 25)));
    for (let k = 0; k < n; k++) {
      const g = ph.slice(Math.round((k * ph.length) / n), Math.round(((k + 1) * ph.length) / n));
      if (g.length) out.push({ from: at_[g[0]], to: l.say + l.n + 5, words: g.map((i) => ({ t: w[i].replace(/[.,]$/, "").toUpperCase(), at: at_[i] })), who: l.r });
    }
  }
  out.forEach((c, i) => { if (out[i + 1]) c.to = out[i + 1].from; });
  return out;
});
const WHO: Record<string, string> = { narrator: CREAM, gramps: "#8fd0ff", scout: "#8fd0ff", you: "#8fd0ff", twin: "#ffd97a", mom: "#d9b8ff", maya: "#ffa8d4" };
const pop = (t: number, st = 200) => spring({ frame: t, fps: 30, config: { damping: 12, stiffness: st } });
const txt = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px ${INK}`, paintOrder: "stroke fill", textShadow: "0 6px 0 rgba(0,0,0,0.45)", lineHeight: 1 });
const clampI = (f: number, a: number[], b: number[]) => interpolate(f, a, b, { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

// ---- the AGE counter
const EV = (ages as [string, number, number, number, number][]).map(([l, a, b, x, y]) => ({ a: fr(l, a), b: fr(l, b), x, y }));
const ageAt = (f: number) => {
  let r = 83, last = -99;
  for (const e of EV) if (f >= e.a) {
    const v = f >= e.b || e.b <= e.a ? e.y : e.x + ((e.y - e.x) * (f - e.a)) / (e.b - e.a);
    r = Math.round(v);
    if (e.x !== e.y) last = f < e.b ? e.a + Math.floor((f - e.a) / 4) * 4 : Math.max(e.a, e.b);
  }
  return { age: r, last };
};
const Hud: React.FC<{ f: number }> = ({ f }) => {
  const { age, last } = ageAt(f), t = f - last, real = f >= CUTS[1].f && f < at("n102").from, day = CUTS.findIndex((c) => c.d), flash = f >= CUTS[day].f && f < CUTS[day + 1].f;
  const end = f >= at("n172").from, hot = t >= 0 && t < 22;
  if (end || (f >= fr("n117", 0) && f < at("n118").from)) return null;
  const shown = flash ? 12 : age, up = f < at("n156").from, big = [18, 30, 60, 83, 12].includes(age) && f > at("n105").from + 60;
  return (
    <div style={{ position: "absolute", left: 56, top: 42, display: "flex", alignItems: "baseline", gap: 18, transform: `scale(${1 + (hot ? (big ? 0.85 : 0.3) * Math.exp(-t / (big ? 9 : 6)) : 0)})`, transformOrigin: "left top" }}>
      <span style={{ ...txt(12), fontSize: 66, color: CREAM, letterSpacing: 2 }}>{flash ? "LAST MONTH, AGE" : real ? "REAL AGE" : "AGE"}</span>
      <span style={{ ...txt(18), fontSize: 138, color: real || flash ? "#8fe6ff" : hot ? (up ? RED : "#86ff9c") : YEL }}>{real ? 12 : shown}</span>
    </div>
  );
};
const Caption: React.FC<{ c: Cap; f: number }> = ({ c, f }) => {
  const now = c.words.reduce((k, w, i) => (f >= w.at ? i : k), 0), narr = c.who === "narrator", base = narr ? CREAM : WHO[c.who];
  return (
    <div style={{ position: "absolute", left: 60, right: 60, bottom: 78, textAlign: "center", ...txt(16), fontSize: 88, letterSpacing: 1.5, whiteSpace: "nowrap", transform: `scale(${0.88 + 0.12 * pop(f - c.from + 1, 320)})` }}>
      {c.words.map((w, i) => <span key={i} style={{ display: "inline-block", margin: "0 13px", color: i === now ? (narr ? YEL : "#ffffff") : i > now ? "#a9a4bd" : base, transform: `translateY(${i === now ? -5 * Math.exp(-(f - w.at) / 5) : 0}px) scale(${i === now ? 1.03 + 0.12 * Math.exp(-(f - w.at) / 4) : 1})` }}>{w.t}</span>)}
    </div>
  );
};

// ---- the hand-drawn layer: [first frame, length]; a cue never outlives its shot
const shot = (id: string, n = 0) => { const i = CUTS.findIndex((c) => c.l === id) + n; return { f: CUTS[i].f, d: (CUTS[i + 1]?.f ?? LIES_FRAMES) - CUTS[i].f }; };
const cue = (id: string, n: number, off: number, max = 999) => { const s = shot(id, n); return { a: s.f + off, d: Math.min(max, s.d - off) }; };
const DOODLES: DoodleCues = {
  uncle: cue("b120", 0, 12), pizza: cue("b121", 0, 10), carpet: cue("b159", 0, 8), map: cue("n149", 0, 3), lies: cue("n134", 0, 6), mom: cue("b132", 0, 2, 26), years: cue("n147", 0, 8, 80), gasp: cue("n148", 1, 15, 24),
  slam: cue("n123", 2, 11, 14), older: cue("n135", 0, 0), ask: cue("b141", 0, 14), heart: cue("n164", 0, 48), run: cue("n149", 1, 4),
};

// ---- ambience very low, few soft effects
type Bed = { a: string; b?: string; file: string; vol: number };
const AMB: Bed[] = [
  { a: "n101", b: "n105", file: "life/amb-street-night.wav", vol: 0.05 }, { a: "n105", b: "n117", file: "life/amb-kitchen.wav", vol: 0.06 }, { a: "n117", b: "n118", file: "life/amb-class.wav", vol: 0.05 }, { a: "n119", b: "b127", file: "life/amb-gym.wav", vol: 0.05 },
  { a: "b132", b: "n134", file: "life/amb-kitchen.wav", vol: 0.06 }, { a: "n137", b: "n145", file: "life/amb-room-night.wav", vol: 0.06 }, { a: "n149", b: "n173", file: "life/amb-street-night.wav", vol: 0.05 },
];
const TICKS = EV.filter((e) => e.x !== e.y && e.b <= e.a); // one small tick for a single year, none for the fast counts
const speaking = (f: number) => L.some((l) => f > l.say - 6 && f < l.say + l.n + 6);

export const LiesFilm: React.FC<{ audioOnly?: boolean }> = ({ audioOnly = false }) => {
  const f = useCurrentFrame();
  const c = CAPS.find((q) => f >= q.from && f < q.to);
  // whip pan: the last 4 frames of a scene smear out, the first 5 of the next one smear in
  const wc = CUTS.find((q) => q.w && f >= q.f - 4 && f < q.f + 5), wt = wc ? (f < wc.f ? (f - wc.f + 5) / 5 : 1 - (f - wc.f) / 5) : 0, we = wt * wt, wx = wc ? (f < wc.f ? -1 : 1) * 130 * we : 0;
  const black = clampI(f, [LIES_FRAMES - 18, LIES_FRAMES - 2], [0, 1]), cut = Math.max(0, 1 - Math.abs(f - at("n105").from) / 7);
  const heat = clampI(f, [fr("n147", 0), fr("n147", 0.7)], [0, 0.5]) * clampI(f, [fr("n148", 0) - 8, fr("n148", 0)], [1, 0]);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <svg width={0} height={0} style={{ position: "absolute" }}><filter id="whip" x="0" y="0" width="100%" height="100%"><feGaussianBlur stdDeviation={`${Math.max(0.01, 95 * we)} 0`} /></filter></svg>
      {!audioOnly && <AbsoluteFill style={{ transform: `translateX(${wx}px) scale(${1 + 0.16 * we})`, filter: we > 0.02 ? "url(#whip)" : undefined }}><OffthreadVideo src={staticFile("life/lies.mp4")} muted style={{ width: 1920, height: 1080 }} /></AbsoluteFill>}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 80% at 50% 46%, rgba(0,0,0,0) 60%, rgba(8,4,20,0.42) 118%)" }} />
      {heat > 0 && <AbsoluteFill style={{ background: "radial-gradient(ellipse 70% 70% at 50% 50%, rgba(255,90,30,0) 40%, rgba(255,70,20,0.9) 130%)", opacity: heat }} />}
      {!audioOnly && <Doodles f={f} cues={DOODLES} />}
      <Hud f={f} />
      {c && <Caption c={c} f={f} />}
      <AbsoluteFill style={{ background: "#000", opacity: Math.max(black, cut) }} />
      <Audio src={staticFile("life/lies-score.wav")} volume={(q) => 0.3 * (speaking(q) ? 1 : 1.5)} />
      {AMB.map((b, i) => { const from = at(b.a).from, d = (b.b ? at(b.b).from : LIES_FRAMES) - from; return <Sequence key={i} from={from} durationInFrames={d} layout="none"><Audio src={staticFile(b.file)} loop volume={(q) => b.vol * Math.max(0, Math.min(1, (q + 1) / 14, (d - q) / 14))} /></Sequence>; })}
      {FXS.map(([from, file, vol], i) => <Sequence key={i} from={Math.max(0, from)} layout="none"><Audio src={staticFile(file)} volume={(q) => vol * (speaking(from + q) ? 0.6 : 1)} /></Sequence>)}
      {TICKS.map((e, i) => <Sequence key={`t${i}`} from={Math.round(e.a)} layout="none"><Audio src={staticFile(`fx/note${e.y > e.x ? Math.min(9, i) : 7}.wav`)} volume={0.22} /></Sequence>)}
      {L.map((l) => <Sequence key={l.id} from={l.say} layout="none"><Audio src={staticFile(`voice/lie-${l.id}.wav`)} volume={(gains as Record<string, number>)[l.id] ?? 1} /></Sequence>)}
    </AbsoluteFill>
  );
};
