import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import voice from "./voice.json";

/**
 * "Who Escapes The Freezer?" Four Blender lanes (studio/blender/freezer/lanes.py): one trap, one clock, four mindsets.
 * Formula measured on the niche's 30.9M-view hit: one question on screen all the time, a trap you get in a second,
 * a danger that keeps growing, and a different solution in every lane. Few, quiet effects.
 */
const { fontFamily } = loadFont();
const INK = "#0a0d1a", CREAM = "#fffaf0", ICE = "#9fe4ff";
export const FREEZER_FRAMES = 900;
type Id = "motivation" | "ego" | "anger" | "discipline";
const LANES: { id: Id; name: string; color: string; frozen?: number }[] = [
  { id: "motivation", name: "MOTIVATION", color: "#ffd84a", frozen: 420 },
  { id: "ego", name: "EGO", color: "#ffab4a", frozen: 640 },
  { id: "anger", name: "ANGER", color: "#ff6a5a", frozen: 790 },
  { id: "discipline", name: "DISCIPLINE", color: "#7ab6ff" },
];
const OUT = 822, FALL = 770, POPS = [632, 692, 754];
const V = voice as unknown as Record<string, { dur: number }>;
type Say = { v: string; f: number; id?: Id; x?: number; text?: string };
const SAY: Say[] = [
  { v: "n930", f: 6 },
  { v: "b931", f: 112, id: "motivation", x: 560, text: "I GOT THIS!" },
  { v: "b932", f: 150, id: "ego", x: 440, text: "DOORS OPEN FOR ME." },
  { v: "b933", f: 189, id: "anger", x: 490, text: "OPEN! OPEN!" },
  { v: "b934", f: 230, id: "discipline", x: 430, text: "NOT THE HANDLE." },
  { v: "b935", f: 362, id: "motivation", x: 590, text: "5 MORE MINUTES..." },
  { v: "b936", f: 486, id: "ego", x: 510, text: "HELLO? ANYONE?" },
  { v: "b937", f: 592, id: "discipline", x: 440, text: "ONE HINGE AT A TIME." },
  { v: "b938", f: 757, id: "anger", x: 500, text: "SO CLOSE..." },
];
const talking = (f: number) => SAY.some((s) => f > s.f - 3 && f < s.f + V[s.v].dur * 30 + 3);
const TOP = 384, LH = 286, GAP = 5;
const txt = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px ${INK}`, paintOrder: "stroke fill", textShadow: "0 7px 0 rgba(0,0,0,0.5)", lineHeight: 1 });
const pop = (t: number) => spring({ frame: t, fps: 30, config: { damping: 11, stiffness: 240 } });
const clampI = (f: number, a: number[], b: number[]) => interpolate(f, a, b, { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

const Lane: React.FC<{ i: number; f: number }> = ({ i, f }) => {
  const { id, name, color, frozen } = LANES[i];
  const fz = frozen ? clampI(f, [frozen, frozen + 60], [0, 1]) : 0;
  const win = id === "discipline", open = win ? clampI(f, [FALL, FALL + 24], [0, 1]) : 0;
  const frost = clampI(f, [80, 760], [0, 0.75]) * (1 - open);
  const say = SAY.find((s) => s.id === id && f >= s.f - 2 && f < s.f + V[s.v].dur * 30 + 20);
  const state = win ? (f >= OUT ? "OUT!" : "") : frozen && f >= frozen + 24 ? "FROZEN" : "";
  const slam = f < 16 ? 26 * Math.exp(-f / 5) * Math.sin(f * 2.1 + i * 0.7) : 0; // the door slams shut on frame 0
  const hit = slam + (win && f >= FALL && f < FALL + 12 ? 10 * Math.exp(-(f - FALL) / 4) * Math.sin(f * 2.9) : 0);
  return (
    <div style={{ position: "absolute", left: 0, top: TOP + i * (LH + GAP), width: 1080, height: LH, overflow: "hidden", borderTop: `4px solid ${color}`, transform: `translate(${hit}px, ${hit * 0.6}px)`, filter: `saturate(${1 - 0.55 * fz}) brightness(${1 - 0.3 * fz})`, boxShadow: open ? `0 0 ${70 * open}px #ffcf70` : undefined }}>
      <OffthreadVideo src={staticFile(`life/frz-${id}.mp4`)} muted style={{ position: "absolute", left: 0, top: 0, width: 1080, height: LH, transform: `scale(${1 + 0.16 * Math.exp(-f / 7)})`, transformOrigin: "85% 60%" }} />
      {f < 26 && Array.from({ length: 16 }, (_, k) => <div key={k} style={{ position: "absolute", left: 1080 - ((f * (34 + (k % 5) * 9) + k * 71) % 1180), top: (k * 53) % LH, width: 90 + (k % 4) * 30, height: 5, borderRadius: 3, background: "#e6f7ff", opacity: 0.75 * (1 - f / 26) }} />)}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 62% 78% at 50% 52%, rgba(200,240,255,0) 55%, rgba(205,240,255,0.95) 118%)", opacity: frost }} />
      {open > 0 && <AbsoluteFill style={{ background: "radial-gradient(circle at 92% 50%, rgba(255,205,110,0.75), rgba(255,190,90,0) 62%)", opacity: open, mixBlendMode: "screen" }} />}
      <div style={{ position: "absolute", left: 22, top: 12, display: "flex", gap: 16, alignItems: "baseline" }}>
        <span style={{ ...txt(10), fontSize: 50, color, letterSpacing: 1 }}>{name}</span>
        {state && <span style={{ ...txt(10), fontSize: 50, color: win ? "#7dff8a" : ICE, transform: `scale(${pop(f - (win ? OUT : frozen! + 24))})`, display: "inline-block" }}>{state}</span>}
      </div>
      {say && (
        <div style={{ position: "absolute", left: say.x, top: 18, transform: `translateX(-50%) scale(${pop(f - say.f + 2)})`, background: CREAM, border: `6px solid ${INK}`, borderRadius: 22, padding: "6px 22px", fontFamily, fontSize: 46, color: INK, whiteSpace: "nowrap" }}>{say.text}</div>
      )}
    </div>
  );
};

type Cue = { from: number; file: string; vol: number };
const CUES: Cue[] = [
  { from: 0, file: "fx/hit.wav", vol: 0.6 },
  ...[92, 126, 194, 262, 330].map((f, i) => ({ from: f, file: `fx/kick${i}.wav`, vol: 0.3 - i * 0.04 })),
  { from: 512, file: "fx/fall2.wav", vol: 0.4 },
  ...POPS.map((f, i) => ({ from: f, file: `fx/post${i % 2}.wav`, vol: 0.45 + i * 0.08 })),
  { from: FALL + 10, file: "fx/hit.wav", vol: 0.75 },
  { from: FALL + 14, file: "fx/warm.wav", vol: 0.4 },
];

export const FreezerShort: React.FC = () => {
  const f = useCurrentFrame();
  const temp = Math.round(clampI(f, [0, 760], [-5, -40])), last = f >= FREEZER_FRAMES - 30;
  const shiver = clampI(f, [300, 760], [0, 2.2]) * (f < FALL ? 1 : 0);
  const heat = clampI(f, [0, 760], [1, 0]);
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg,#0a1226 0%,#10203c 45%,#070b16 100%)" }}>
      <div style={{ position: "absolute", top: 84, width: 1080, textAlign: "center" }}>
        <div style={{ ...txt(16), fontSize: 104, color: CREAM, letterSpacing: 2 }}>{last ? "WHICH ONE" : "WHO ESCAPES"}</div>
        <div style={{ ...txt(18), fontSize: 126, color: last ? "#ffe14a" : ICE, letterSpacing: 2 }}>{last ? "ARE YOU?" : "THE FREEZER?"}</div>
      </div>
      <div style={{ position: "absolute", top: 322, left: 110, width: 700, height: 34, borderRadius: 18, border: `6px solid ${INK}`, background: "#1a2742", overflow: "hidden" }}>
        <div style={{ width: `${100 * heat}%`, height: "100%", background: `linear-gradient(90deg, #59c8ff, ${heat > 0.5 ? "#ffd84a" : "#8fe0ff"})` }} />
      </div>
      <div style={{ position: "absolute", top: 298, left: 836, ...txt(12), fontSize: 80, color: temp < -28 ? "#ff7a6a" : CREAM, transform: `translateX(${Math.sin(f * 2.4) * shiver}px)` }}>{temp}°C</div>
      {LANES.map((l, i) => <Lane key={l.id} i={i} f={f} />)}
      <Audio src={staticFile("life/amb-void.wav")} loop volume={(q) => (talking(q) ? 0.07 : 0.12)} />
      {CUES.map((c, i) => <Sequence key={i} from={c.from} layout="none"><Audio src={staticFile(c.file)} volume={(q) => c.vol * (talking(c.from + q) ? 0.5 : 1)} /></Sequence>)}
      {SAY.map((s) => <Sequence key={s.v} from={s.f} layout="none"><Audio src={staticFile(`voice/frz-${s.v}.wav`)} volume={1} /></Sequence>)}
    </AbsoluteFill>
  );
};
