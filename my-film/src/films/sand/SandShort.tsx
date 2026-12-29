import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import voice from "./voice.json";

/**
 * "Who Escapes The Quicksand?" Four Blender lanes (studio/blender/sand/lanes.py): one trap, one tide, four mindsets.
 * The physics is real: you only sink to the waist, fighting it makes it worse, lying back floats you. So the laziest one gets out first.
 */
const { fontFamily } = loadFont();
const INK = "#140c1c", CREAM = "#fffaf0", SEA = "#8fe6ff";
export const SAND_FRAMES = 840;
type Id = "panic" | "ego" | "discipline" | "lazy";
const LANES: { id: Id; name: string; color: string; at: number; state: string; good: boolean }[] = [
  { id: "panic", name: "PANIC", color: "#ffe14a", at: 606, state: "STUCK", good: false },
  { id: "ego", name: "EGO", color: "#ffab4a", at: 668, state: "STUCK", good: false },
  { id: "discipline", name: "DISCIPLINE", color: "#8fc2ff", at: 752, state: "OUT!", good: true },
  { id: "lazy", name: "LAZY", color: "#cfa6ff", at: 640, state: "OUT!", good: true },
];
const V = voice as unknown as Record<string, { dur: number }>;
type Say = { v: string; f: number; id?: Id; x?: number; text?: string };
const SAY: Say[] = [
  { v: "n201", f: 6 },
  { v: "b202", f: 94, id: "panic", x: 610, text: "HELP! HELP!" },
  { v: "b203", f: 142, id: "ego", x: 640, text: "I NEVER SINK." },
  { v: "b204", f: 190, id: "discipline", x: 640, text: "STOP MOVING." },
  { v: "b205", f: 226, id: "lazy", x: 690, text: "WAKE ME UP LATER." },
  { v: "b206", f: 266, id: "panic", x: 680, text: "IT'S PULLING ME DOWN!" },
  { v: "b208", f: 326, id: "discipline", x: 640, text: "LEAN BACK. SLOWLY." },
  { v: "b207", f: 404, id: "ego", x: 640, text: "THIS IS FINE." },
  { v: "b210", f: 556, id: "panic", x: 640, text: "IS THAT A CRAB?" },
  { v: "b211", f: 616, id: "ego", x: 660, text: "NOT MY CROWN!" },
  { v: "b209", f: 754, id: "lazy", x: 480, text: "HUH? WHAT DID I MISS?" },
];
const talking = (f: number) => SAY.some((s) => f > s.f - 3 && f < s.f + V[s.v].dur * 30 + 3);
const TOP = 384, LH = 286, GAP = 5;
const txt = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px ${INK}`, paintOrder: "stroke fill", textShadow: "0 7px 0 rgba(0,0,0,0.5)", lineHeight: 1 });
const pop = (t: number) => spring({ frame: t, fps: 30, config: { damping: 11, stiffness: 240 } });
const clampI = (f: number, a: number[], b: number[]) => interpolate(f, a, b, { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

const Lane: React.FC<{ i: number; f: number }> = ({ i, f }) => {
  const { id, name, color, at, state, good } = LANES[i];
  const done = f >= at, say = SAY.find((s) => s.id === id && f >= s.f - 2 && f < s.f + V[s.v].dur * 30 + 18);
  const lost = !good ? clampI(f, [at, at + 30], [0, 1]) : 0, win = good ? clampI(f, [at, at + 12], [0, 1]) : 0;
  const jolt = (f < 14 ? 16 * Math.exp(-f / 4) * Math.sin(f * 2.3 + i) : 0) + (done && f < at + 12 ? 9 * Math.exp(-(f - at) / 4) * Math.sin(f * 2.9) : 0);
  return (
    <div style={{ position: "absolute", left: 0, top: TOP + i * (LH + GAP), width: 1080, height: LH, overflow: "hidden", borderTop: `4px solid ${color}`, transform: `translate(${jolt}px, ${jolt * 0.6}px)`, boxShadow: win ? `0 0 ${60 * win}px #8affa0` : undefined }}>
      <OffthreadVideo src={staticFile(`life/snd-${id}.mp4`)} muted style={{ position: "absolute", left: 0, top: 0, width: 1080, height: LH, transform: `scale(${1 + 0.12 * Math.exp(-f / 7)})`, transformOrigin: "38% 60%", filter: `saturate(${1 - 0.35 * lost}) brightness(${1 - 0.16 * lost})` }} />
      <div style={{ position: "absolute", left: 22, top: 12, display: "flex", gap: 16, alignItems: "baseline" }}>
        <span style={{ ...txt(10), fontSize: 50, color, letterSpacing: 1 }}>{name}</span>
        {done && <span style={{ ...txt(10), fontSize: 54, color: good ? "#7dff8a" : "#ff7a6a", transform: `scale(${pop(f - at)})`, display: "inline-block" }}>{state}</span>}
      </div>
      {id === "lazy" && f > 150 && f < 738 && [0, 1, 2].map((k) => {
        const q = ((f * 0.016 + k / 3) % 1), x = 300 + clampI(f, [385, 630], [0, 390]);
        return <span key={k} style={{ ...txt(8), position: "absolute", left: x + q * 60, top: 150 - q * 120, fontSize: 34 + q * 30, color: "#e6d4ff", opacity: Math.sin(q * Math.PI) }}>Z</span>;
      })}
      {say && <div style={{ position: "absolute", left: say.x, top: 16, transform: `translateX(-50%) scale(${pop(f - say.f + 2)})`, background: CREAM, border: `6px solid ${INK}`, borderRadius: 22, padding: "6px 22px", fontFamily, fontSize: 46, color: INK, whiteSpace: "nowrap" }}>{say.text}</div>}
    </div>
  );
};

type Cue = { from: number; file: string; vol: number };
const CUES: Cue[] = [
  { from: 0, file: "fx/hit.wav", vol: 0.5 }, { from: 34, file: "fx/bubble0.wav", vol: 0.5 }, { from: 128, file: "fx/bubble1.wav", vol: 0.45 }, { from: 184, file: "fx/bubble2.wav", vol: 0.4 }, { from: 300, file: "fx/bubble0.wav", vol: 0.45 }, { from: 390, file: "fx/bubble3.wav", vol: 0.4 }, { from: 546, file: "fx/tick1.wav", vol: 0.5 }, { from: 552, file: "fx/tick2.wav", vol: 0.45 }, { from: 332, file: "fx/move2.wav", vol: 0.25 }, { from: 500, file: "fx/bubble1.wav", vol: 0.4 },
  { from: 200, file: "fx/stone2.wav", vol: 0.14 }, { from: 606, file: "fx/note8.wav", vol: 0.3 }, { from: 640, file: "fx/warm.wav", vol: 0.45 }, { from: 668, file: "fx/bubble2.wav", vol: 0.45 }, { from: 752, file: "fx/warm.wav", vol: 0.4 },
];

export const SandShort: React.FC = () => {
  const f = useCurrentFrame();
  const tide = clampI(f, [150, 690], [0.04, 1]), last = f >= SAND_FRAMES - 34, danger = tide > 0.55;
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg,#3a1a4a 0%,#8a3a5a 24%,#2a1230 60%,#140c1c 100%)" }}>
      <div style={{ position: "absolute", top: 84, width: 1080, textAlign: "center" }}>
        <div style={{ ...txt(16), fontSize: 104, color: CREAM, letterSpacing: 2 }}>{last ? "WHICH ONE" : "WHO ESCAPES"}</div>
        <div style={{ ...txt(18), fontSize: 122, color: "#ffe14a", letterSpacing: 2 }}>{last ? "ARE YOU?" : "THE QUICKSAND?"}</div>
      </div>
      <div style={{ position: "absolute", top: 318, left: 110, ...txt(12), fontSize: 56, color: danger ? "#ff8a7a" : SEA, transform: `translateX(${danger ? Math.sin(f * 2.3) * 2 : 0}px)` }}>TIDE</div>
      <div style={{ position: "absolute", top: 322, left: 238, width: 690, height: 38, borderRadius: 20, border: `6px solid ${INK}`, background: "#3a1f3a", overflow: "hidden" }}>
        <div style={{ width: `${100 * tide}%`, height: "100%", background: `linear-gradient(90deg,#2f9ae0,${danger ? "#ff6a5a" : "#7fe0ff"})` }} />
      </div>
      {LANES.map((l, i) => <Lane key={l.id} i={i} f={f} />)}
      <Audio src={staticFile("fx/sea.wav")} loop volume={(q) => (0.1 + 0.07 * clampI(q, [150, 690], [0, 1])) * (talking(q) ? 0.6 : 1) * clampI(q, [SAND_FRAMES - 14, SAND_FRAMES - 1], [1, 0.1])} />
      {CUES.map((c, i) => <Sequence key={i} from={c.from} layout="none"><Audio src={staticFile(c.file)} volume={(q) => c.vol * (talking(c.from + q) ? 0.5 : 1)} /></Sequence>)}
      {SAY.map((s) => <Sequence key={s.v} from={s.f} layout="none"><Audio src={staticFile(`voice/snd-${s.v}.wav`)} volume={1} /></Sequence>)}
    </AbsoluteFill>
  );
};
