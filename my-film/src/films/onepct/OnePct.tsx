import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import timeline from "./timeline.json";

/**
 * "What If You Got 1% Stronger Every Day?" Long-form 3D story. Pictures: studio/blender/onepct/story.py.
 * This file is the edit layer: word-timed captions, day counter, real numbers (1.01 to the power of the day), score, few effects.
 */
const { fontFamily } = loadFont();
const INK = "#0d0a16", CREAM = "#fffaf0", YEL = "#ffe14a";
type Line = { id: string; r: string; t: string; from: number; say: number; n: number; dur: number; words: [string, number][] };
const L = timeline.lines as unknown as Line[];
export const ONEPCT_FRAMES: number = timeline.total;
const at = (id: string) => L.find((x) => x.id === id)!;
const FPS = 30;

// ---- captions: up to 5 words, shown when the first word is spoken
type Cap = { from: number; to: number; text: string; who: string };
const CAPS: Cap[] = L.flatMap((l) => {
  const w = l.t.split(" "), out: Cap[] = [];
  const time = (i: number) => l.say + Math.floor((l.words[Math.min(l.words.length - 1, Math.round((i / w.length) * l.words.length))]?.[1] ?? 0) * FPS) - 1;
  let k = 0;
  while (k < w.length) {
    let n = 1;
    while (n < 5 && k + n < w.length && !/[.,!?]$/.test(w[k + n - 1]) && w.slice(k, k + n + 1).join(" ").length <= 26) n++;
    out.push({ from: Math.max(l.say, time(k)), to: l.say + l.n + 4, text: w.slice(k, k + n).join(" "), who: l.r });
    k += n;
  }
  out.forEach((c, i) => { if (i && c.from < out[i - 1].from + 8) c.from = out[i - 1].from + 8; });
  out.forEach((c, i) => { if (out[i + 1]) c.to = out[i + 1].from; });
  return out;
});
const WHO: Record<string, string> = { narrator: CREAM, gramps: "#9dffb8", you: "#8fd0ff", coach: "#ffa090", mom: "#ffc48a" };
const KEY = /^(1%|percent|every|half|ton|thirty-five|jar|nothing|twice|doubles|doubling|four|thirty-eight|locker|door|crush|stop|hugging|strong|bus|catch|let|go|brock|anyway|step|eleven|midnight|stay|hug|hard|push-up)$/i;

// ---- day counter
const DAYS: [string, number][] = [["n001", 729], ["n004", 1], ["n014", 10], ["n017", 30], ["n019", 70], ["n021", 140], ["n023", 200], ["n025", 365], ["n031", 500], ["n034", 729], ["n043", 730], ["n054", 1]];
const FACT: [string, string, number?][] = [["n014", "1.1x"], ["n019", "2x"], ["n021", "4x"], ["n025", "38x"], ["n031", "145x"], ["n034", "1,400x"]];
const pop = (t: number, st = 200) => spring({ frame: t, fps: FPS, config: { damping: 12, stiffness: st } });
const txt = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px ${INK}`, paintOrder: "stroke fill", textShadow: "0 6px 0 rgba(0,0,0,0.45)", lineHeight: 1 });

const Hud: React.FC<{ f: number }> = ({ f }) => {
  const d = [...DAYS].reverse().find(([id]) => f >= at(id).from)!;
  const t = f - at(d[0]).from, prev = DAYS[DAYS.indexOf(d) - 1]?.[1] ?? d[1];
  const run = d[1] > prev ? Math.round(prev + (d[1] - prev) * interpolate(t, [0, 22], [0, 1], { extrapolateRight: "clamp" })) : d[1];
  const hide = d[0] === "n054"; // the last "DAY 1" lands on the last word
  const lost = f >= at("n051").from && f < at("n054").from;
  if (hide || (d[0] === "n001")) return null;
  const fact = FACT.find(([id]) => f >= at(id).say + 20 && f < at(id).from + at(id).dur + 30);
  return (
    <div style={{ position: "absolute", left: 54, top: 44, transform: `scale(${0.9 + 0.1 * pop(t)})`, transformOrigin: "left top" }}>
      <div style={{ ...txt(14), fontSize: 84, color: lost ? "#ff8a7a" : CREAM, letterSpacing: 2 }}>DAY {run}</div>
      {fact && !lost && <div style={{ ...txt(16), fontSize: 120, color: YEL, marginTop: 6, transform: `scale(${pop(f - at(fact[0]).say - 20)})`, transformOrigin: "left center" }}>{fact[1]} <span style={{ fontSize: 58 }}>STRONGER</span></div>}
    </div>
  );
};

const Caption: React.FC<{ c: Cap; f: number }> = ({ c, f }) => (
  <div style={{ position: "absolute", left: 100, right: 100, bottom: 74, textAlign: "center", ...txt(14), fontSize: 78, letterSpacing: 1.5, whiteSpace: "nowrap", transform: `scale(${0.84 + 0.16 * pop(f - c.from + 1, 300)})` }}>
    {c.text.split(" ").map((w, i) => <span key={i} style={{ color: c.who === "narrator" ? (KEY.test(w.replace(/[^\w%-]/g, "")) ? YEL : CREAM) : WHO[c.who] }}>{i ? " " : ""}{w.replace(/[.,]$/, "").toUpperCase()}</span>)}
  </div>
);

// ---- score and effects
type Bed = { a: string; b?: string; file: string; vol: number };
const BEDS: Bed[] = [
  { a: "n001", b: "n004", file: "life/mus-tension.wav", vol: 0.2 },
  { a: "n004", b: "n014", file: "life/mus-wonder.wav", vol: 0.15 },
  { a: "n014", b: "n021", file: "life/mus-struggle.wav", vol: 0.16 },
  { a: "n021", b: "n026", file: "life/mus-triumph.wav", vol: 0.13 },
  { a: "n026", b: "n034", file: "life/mus-sad.wav", vol: 0.16 },
  { a: "n034", b: "n042", file: "life/mus-tension.wav", vol: 0.2 },
  { a: "n042", b: "n054", file: "life/mus-sad.wav", vol: 0.16 },
  { a: "n054", file: "life/mus-wonder.wav", vol: 0.17 },
];
const AMB: Bed[] = [
  { a: "n001", b: "n004", file: "life/amb-outdoor.wav", vol: 0.03 }, { a: "n004", b: "n014", file: "life/amb-kitchen.wav", vol: 0.07 }, { a: "n014", b: "n017", file: "life/amb-class.wav", vol: 0.07 },
  { a: "n018", b: "n020", file: "life/amb-room-night.wav", vol: 0.07 }, { a: "n025", b: "n027", file: "life/amb-outdoor.wav", vol: 0.03 }, { a: "n031", b: "n034", file: "life/amb-room-night.wav", vol: 0.07 },
  { a: "n034", b: "n042", file: "life/amb-outdoor.wav", vol: 0.03 }, { a: "n043", b: "n054", file: "life/amb-room-night.wav", vol: 0.05 }, { a: "n054", file: "life/amb-kitchen.wav", vol: 0.07 },
];
// [line, seconds or fraction of the line, file, volume]
const FX: [string, number, string, number][] = [
  ["n001", 0, "fx/hit.wav", 0.3], ["n007", 0.12, "fx/post0.wav", 0.3], ["n015", 0.77, "fx/post1.wav", 0.45], ["n019", 0.02, "fx/note4.wav", 0.35], ["n021", 0.9, "fx/stone1.wav", 0.14], ["n023", 0.68, "fx/hit.wav", 0.4],
  ["n025", 0.82, "fx/hit.wav", 0.08], ["n035", 0.12, "fx/hit.wav", 0.3],
  ["n041", 0.2, "fx/crowd.wav", 0.14], ["n049", 0.0, "fx/heart.wav", 0.3], ["n051", 0.02, "fx/hit.wav", 0.45], ["n052", 0.45, "fx/warm.wav", 0.4], ["n055", 0.55, "fx/post0.wav", 0.35], ["n057", 0.3, "fx/warm.wav", 0.35],
];
const speaking = (f: number) => L.some((l) => f > l.say - 6 && f < l.say + l.n + 6);
const Beds: React.FC<{ list: Bed[]; fade: number }> = ({ list, fade }) => (
  <>
    {list.map((b, i) => {
      const from = at(b.a).from, to = b.b ? at(b.b).from : ONEPCT_FRAMES, d = to - from;
      return <Sequence key={i} from={from} durationInFrames={d} layout="none"><Audio src={staticFile(b.file)} loop volume={(q) => b.vol * Math.max(0, Math.min(1, (q + 1) / fade, (d - q) / fade)) * (speaking(from + q) ? 1 : 1.5)} /></Sequence>;
    })}
  </>
);

/** score: true = the film's own score (scripts/make-onepct-score.mjs); false = the older track library. audioOnly skips the picture. */
export const OnePct: React.FC<{ score?: boolean; audioOnly?: boolean }> = ({ score = true, audioOnly = false }) => {
  const f = useCurrentFrame();
  const c = CAPS.find((q) => f >= q.from && f < q.to);
  const end = at("n057"), last = f >= end.say;
  const black = interpolate(f, [ONEPCT_FRAMES - 16, ONEPCT_FRAMES - 2], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const cut = Math.max(0, 1 - Math.abs(f - at("n004").from) / 7); // dip to black for the jump back in time
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {!audioOnly && <OffthreadVideo src={staticFile("life/onepct.mp4")} muted style={{ width: 1920, height: 1080 }} />}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 80% at 50% 46%, rgba(0,0,0,0) 60%, rgba(8,4,20,0.42) 118%)" }} />
      <Hud f={f} />
      {c && !last && <Caption c={c} f={f} />}
      {last && <div style={{ position: "absolute", left: 0, right: 0, bottom: 90, textAlign: "center", ...txt(24), fontSize: 190, color: YEL, letterSpacing: 4, transform: `scale(${pop(f - end.say)})` }}>DAY 1</div>}
      <AbsoluteFill style={{ background: "#000", opacity: Math.max(black, cut) }} />
      {score ? <Audio src={staticFile("life/onepct-score.wav")} volume={(q) => 0.3 * (speaking(q) ? (q > at("n035").from && q < at("n037").from ? 0.6 : 1) : 1.5)} /> : <Beds list={BEDS} fade={30} />}
      <Beds list={AMB} fade={14} />
      {FX.map(([id, k, file, vol], i) => { const from = at(id).from + Math.round(at(id).dur * k); return <Sequence key={i} from={from} layout="none"><Audio src={staticFile(file)} volume={(q) => vol * (speaking(from + q) ? 0.55 : 1)} /></Sequence>; })}
      {L.map((l) => <Sequence key={l.id} from={l.say} layout="none"><Audio src={staticFile(`voice/one-${l.id}.wav`)} volume={1} /></Sequence>)}
    </AbsoluteFill>
  );
};
