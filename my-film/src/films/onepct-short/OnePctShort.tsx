import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import timeline from "../onepct/timeline.json";

/**
 * Vertical Short cut from the 3D story "What If You Got 1% Stronger Every Day?" (studio/blender/onepct/story_v.py).
 * Opens on the bus, ends on "The answer is a school bus", so the last line runs straight into the first one.
 */
const { fontFamily } = loadFont();
const INK = "#0d0a16", CREAM = "#fffaf0", YEL = "#ffe14a";
type Line = { id: string; r: string; t: string; from: number; say: number; n: number; dur: number; words: [string, number][] };
const ALL = timeline.lines as unknown as Line[];
const ORDER = ["n001", "n004", "b009", "n019", "n021", "n023", "b024", "n025", "b032", "n034"];
let cur = 0;
const L = ORDER.map((id) => { const l = ALL.find((x) => x.id === id)!; const q = { ...l, from: cur, say: cur + (l.say - l.from) }; cur += l.dur; return q; });
export const ONEPCT_SHORT_FRAMES = cur;
const at = (id: string) => L.find((x) => x.id === id)!;
const HUD: Record<string, [string, string?]> = { n004: ["DAY 1"], b009: ["DAY 1"], n019: ["DAY 70", "2x"], n021: ["DAY 140", "4x"], n023: ["DAY 200", "7x"], b024: ["DAY 200", "7x"], n025: ["DAY 365", "38x"], b032: ["DAY 500", "145x"], n034: ["DAY 729", "1,400x"] };
type Cap = { from: number; to: number; text: string; who: string };
const CAPS: Cap[] = L.flatMap((l) => {
  const w = l.t.split(" "), out: Cap[] = [];
  const time = (i: number) => l.say + Math.floor((l.words[Math.min(l.words.length - 1, Math.round((i / w.length) * l.words.length))]?.[1] ?? 0) * 30) - 1;
  let k = 0;
  while (k < w.length) {
    let n = 1;
    while (n < 3 && k + n < w.length && !/[.,!?]$/.test(w[k + n - 1]) && w.slice(k, k + n + 1).join(" ").length <= 16) n++;
    out.push({ from: Math.max(l.say, time(k)), to: l.say + l.n + 4, text: w.slice(k, k + n).join(" "), who: l.r });
    k += n;
  }
  out.forEach((c, i) => { if (i && c.from < out[i - 1].from + 8) c.from = out[i - 1].from + 8; });
  out.forEach((c, i) => { if (out[i + 1]) c.to = out[i + 1].from; });
  return out;
});
const pop = (t: number, st = 220) => spring({ frame: t, fps: 30, config: { damping: 12, stiffness: st } });
const txt = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px ${INK}`, paintOrder: "stroke fill", textShadow: "0 8px 0 rgba(0,0,0,0.45)", lineHeight: 1 });
const KEY = /^(tons|bus|cable|hands|jar|one|percent|every|day|twice|strong|four|door|car|for|answer|school|thirty-eight)$/i;
const speaking = (f: number) => L.some((l) => f > l.say - 3 && f < l.say + l.n + 3);
const FX: [string, number, string, number][] = [["n001", 0, "fx/hit.wav", 0.6], ["n019", 0.05, "fx/note4.wav", 0.3], ["n021", 0.9, "fx/stone1.wav", 0.25], ["n023", 0.68, "fx/hit.wav", 0.4], ["n025", 0.8, "fx/hit.wav", 0.18]];

export const OnePctShort: React.FC = () => {
  const f = useCurrentFrame();
  const l = [...L].reverse().find((x) => f >= x.from)!;
  const c = CAPS.find((q) => f >= q.from && f < q.to);
  const h = HUD[l.id], t = f - l.from, first = L.find((x) => HUD[x.id]?.[0] === h?.[0])!;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <OffthreadVideo src={staticFile("life/onepct-v.mp4")} muted style={{ width: 1080, height: 1920 }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,6,24,0.5) 0%, rgba(8,6,24,0) 24%, rgba(8,6,24,0) 62%, rgba(8,6,24,0.55) 100%)" }} />
      <div style={{ position: "absolute", top: 120, width: 1080, textAlign: "center" }}>
        {h ? (
          <>
            <div style={{ ...txt(18), fontSize: 132, color: CREAM, letterSpacing: 3, transform: `scale(${0.8 + 0.2 * pop(f - first.from)})` }}>{h[0]}</div>
            {h[1] && f > first.from + 14 && <div style={{ ...txt(20), fontSize: 150, color: YEL, transform: `scale(${pop(f - first.from - 14)})` }}>{h[1]} <span style={{ fontSize: 76 }}>STRONGER</span></div>}
          </>
        ) : (
          <>
            <div style={{ ...txt(16), fontSize: 96, color: CREAM }}>WHAT IF YOU GOT</div>
            <div style={{ ...txt(20), fontSize: 150, color: YEL }}>1% STRONGER</div>
            <div style={{ ...txt(16), fontSize: 96, color: CREAM }}>EVERY DAY?</div>
          </>
        )}
      </div>
      {c && <div style={{ position: "absolute", left: 30, right: 30, top: 1356, textAlign: "center", ...txt(18), fontSize: 120, letterSpacing: 2, whiteSpace: "nowrap", transform: `scale(${0.76 + 0.24 * pop(f - c.from + 1, 320)})` }}>
        {c.text.split(" ").map((w, i) => <span key={i} style={{ color: c.who === "gramps" ? "#9dffb8" : c.who === "you" ? "#8fd0ff" : KEY.test(w.replace(/[^\w-]/g, "")) ? YEL : CREAM }}>{i ? " " : ""}{w.replace(/[.,]$/, "").toUpperCase()}</span>)}
      </div>}
      {t < 3 && l.from > 0 && <AbsoluteFill style={{ background: "#fff", opacity: 0.1 * (1 - t / 3) }} />}
      <Sequence  durationInFrames={at("n019").from} layout="none"><Audio src={staticFile("life/mus-tension.wav")} loop volume={(q) => 0.2 * interpolate(q, [0, 4, at("n019").from - 12, at("n019").from], [0.4, 1, 1, 0], { extrapolateRight: "clamp" })} /></Sequence>
      <Sequence from={at("n019").from} durationInFrames={at("b032").from - at("n019").from} layout="none"><Audio src={staticFile("life/mus-triumph.wav")} loop volume={0.15} /></Sequence>
      <Sequence from={at("b032").from} layout="none"><Audio src={staticFile("life/mus-tension.wav")} loop volume={0.2} /></Sequence>
      {FX.map(([id, k, file, vol], i) => { const from = at(id).from + Math.round(at(id).dur * k); return <Sequence key={i} from={from} layout="none"><Audio src={staticFile(file)} volume={(q) => vol * (speaking(from + q) ? 0.5 : 1)} /></Sequence>; })}
      {L.map((x) => <Sequence key={x.id} from={x.say} layout="none"><Audio src={staticFile(`voice/one-${x.id}.wav`)} volume={1} /></Sequence>)}
    </AbsoluteFill>
  );
};
