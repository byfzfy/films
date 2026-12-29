import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import D from "./shots.json";
import voice from "./voice.json";

/**
 * "Who Wins in 10 Penalties?" Three Blender lanes (studio/blender/penalty/lanes.py) stacked with a live score.
 * Built on the channel's best Short: lanes, score and question readable on frame 0, no flash, no rewind.
 */
const { fontFamily } = loadFont();
const INK = "#0d0a16", CREAM = "#fffaf0", YEL = "#ffe14a";
type LaneId = "talent" | "ego" | "discipline";
const LANES: { id: LaneId; name: string; color: string }[] = [
  { id: "talent", name: "TALENT", color: "#b98cff" },
  { id: "ego", name: "EGO", color: "#ffb04a" },
  { id: "discipline", name: "DISCIPLINE", color: "#6fb0ff" },
];
const START = [0];
for (let i = 0; i < 9; i++) START.push(START[i] + D.shot - (i === 0 ? D.first : 0));
const KICK = START.map((s, i) => (i === 0 ? D.contact - D.first : i === 9 ? s + D.lastRun : s + D.contact));
const HIT = KICK.map((k, i) => k + (i === 9 ? D.lastFlight : D.flight));
export const PENALTY_FRAMES = START[9] + D.lastRun + D.lastFlight + 54; // ends on the win, no question card, so it loops
const END = HIT[9];
const made = (id: LaneId, f: number) => D.lanes[id].filter((r, i) => r === "G" && f >= HIT[i]).length;

type Line = { from: number; text: string; hot?: boolean };
const HEAD: Line[] = [
  { from: 0, text: "10 PENALTIES. PICK ONE." },
  { from: HIT[2], text: "DISCIPLINE: 0 FOR 3" },
  { from: HIT[3], text: "SO HE CHANGES HIS AIM", hot: true },
  { from: HIT[5], text: "TALENT USED ONE CORNER" },
  { from: HIT[7], text: "THE KEEPER LEARNED IT", hot: true },
  { from: HIT[8], text: "6 TO 6. LAST KICK." },
  { from: END, text: "DISCIPLINE WINS!", hot: true },
];
const V = voice as unknown as Record<string, { dur: number }>;
const VOICE: [string, number][] = [["n910", 1], ["n911", HIT[2] - 2], ["n912", HIT[3] + 8], ["n913", HIT[5]], ["n914", HIT[8] + 2], ["n915", END + 6]];
const speaking = (f: number) => VOICE.some(([id, at]) => f > at - 4 && f < at + V[id].dur * 30 + 4);

const TOP = 392, LH = 370, GAP = 8;
const txt = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px ${INK}`, paintOrder: "stroke fill", textShadow: "0 7px 0 rgba(0,0,0,0.5)", lineHeight: 1 });
const pop = (t: number) => spring({ frame: t, fps: 30, config: { damping: 11, stiffness: 240 } });

const Lane: React.FC<{ i: number; f: number }> = ({ i, f }) => {
  const { id, name, color } = LANES[i];
  const shot = START.filter((s) => s <= f).length - 1;
  const after = f - HIT[shot], r = D.lanes[id][shot];
  const n = made(id, f), goal = r === "G" && after >= 0;
  const over = f - END, win = id === "discipline";
  const k = over > 0 ? pop(over) : 0;
  return (
    <div style={{ position: "absolute", left: 0, top: TOP + i * (LH + GAP), width: 1080, height: LH, overflow: "hidden", zIndex: win ? 2 : 1, transform: `scale(${win ? 1 + 0.035 * k : 1})`, transformOrigin: "50% 100%", borderTop: `5px solid ${color}`, borderBottom: `5px solid ${color}`, boxShadow: `0 0 ${win && over > 0 ? 80 : 26}px ${color}${win && over > 0 ? "cc" : "66"}`, filter: over > 0 && !win ? `brightness(${1 - 0.6 * k}) saturate(${1 - 0.5 * k})` : undefined }}>
      <OffthreadVideo src={staticFile(`life/pen-${id}.mp4`)} muted style={{ position: "absolute", left: 0, top: 0, width: 1080, height: LH }} />
      {goal && after < 9 && <AbsoluteFill style={{ background: color, opacity: 0.3 * (1 - after / 9), mixBlendMode: "screen" }} />}
      <div style={{ position: "absolute", left: 26, top: 14, ...txt(10), fontSize: 60, color, letterSpacing: 1 }}>{name}</div>
      <div style={{ position: "absolute", left: 26, top: 78, ...txt(18), fontSize: 185, color: CREAM, transform: `scale(${goal ? 1 + 0.45 * Math.exp(-after / 4) : 1})`, transformOrigin: "20% 50%" }}>{n}</div>
      <div style={{ position: "absolute", left: 26, bottom: 14, display: "flex", flexWrap: "wrap", width: 160, gap: 6 }}>
        {D.lanes[id].map((q, j) => {
          const on = f >= HIT[j];
          return <div key={j} style={{ width: 25, height: 25, borderRadius: 13, border: `4px solid ${INK}`, background: on ? (q === "G" ? "#59e36b" : "#ff4d4d") : "rgba(255,255,255,0.22)", transform: `scale(${on ? 1 + 0.8 * Math.exp(-(f - HIT[j]) / 4) : 1})` }} />;
        })}
      </div>
      {after >= 0 && after < 24 && (
        <div style={{ position: "absolute", left: 470, top: 26, ...txt(12), fontSize: 92, color: goal ? "#7dff8a" : "#ff6a5a", transform: `scale(${pop(after)}) rotate(-4deg)` }}>
          {goal ? "GOAL!" : r === "S" ? "SAVED!" : r === "P" ? "POST!" : "MISS!"}
        </div>
      )}
    </div>
  );
};

type Cue = { from: number; file: string; vol: number };
const CUES: Cue[] = [
  // soft kit from scripts/make-fx.mjs: a different take on every kick, few and quiet
  ...KICK.map((k, i) => ({ from: k, file: `fx/kick${i % 6}.wav`, vol: i === 9 ? 0.55 : 0.24 })),
  ...HIT.flatMap((h, i) => {
    const any = (r: string) => LANES.some((l) => D.lanes[l.id][i] === r);
    const q: Cue[] = [];
    if (any("S")) q.push({ from: h, file: `fx/catch${i % 4}.wav`, vol: 0.18 });
    if (any("P")) q.push({ from: h, file: `fx/post${i % 2}.wav`, vol: 0.2 });
    return q;
  }),
  { from: START[9], file: "fx/heart.wav", vol: 0.6 },
  { from: END - 60, file: "fx/swell.wav", vol: 0.4 },
  { from: END, file: "fx/hit.wav", vol: 0.6 },
  { from: END + 3, file: "fx/warm.wav", vol: 0.3 },
  { from: END + 6, file: "fx/crowd.wav", vol: 0.32 },
];

export const PenaltyShort: React.FC = () => {
  const f = useCurrentFrame();
  const shot = START.filter((s) => s <= f).length - 1;
  const h = [...HEAD].reverse().find((x) => f >= x.from)!;
  const over = f - END;
  const shake = [...HIT].reduce((m, x, i) => m + (f >= x && f < x + 10 ? (i === 9 ? 16 : 5) * Math.exp(-(f - x) / 3) : 0), 0);
  const slow = shot === 9 && over < 0 ? 0.035 * Math.min(1, (f - START[9]) / 50) : 0; // push in on the last kick
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg,#0b0820 0%,#171034 50%,#07060e 100%)" }}>
      <AbsoluteFill style={{ transform: `translate(${Math.sin(f * 2.7) * shake}px, ${Math.cos(f * 3.3) * shake}px) scale(${1.004 + slow})`, transformOrigin: "50% 60%" }}>
        <div style={{ position: "absolute", top: 118, width: 1080, textAlign: "center", ...txt(20), fontSize: 150, color: over >= 0 ? YEL : CREAM, letterSpacing: 3, transform: `scale(${f < 10 ? 1 : 1 + 0.16 * Math.exp(-(f - (over >= 0 ? END : START[shot])) / 4)})` }}>
          {over >= 0 ? `${made("talent", f)} - ${made("ego", f)} - ${made("discipline", f)}` : shot === 0 ? "WHO WINS?" : `KICK ${shot + 1} OF 10`}
        </div>
        <div style={{ position: "absolute", top: 280, width: 1080, textAlign: "center", ...txt(14), fontSize: 86, color: h.hot ? YEL : CREAM, whiteSpace: "nowrap", transform: `scale(${h.from === 0 ? 1 : 0.7 + 0.3 * pop(f - h.from)})` }}>{h.text}</div>
        {LANES.map((l, i) => <Lane key={l.id} i={i} f={f} />)}
      </AbsoluteFill>
      {/* goal burst made in EffectCraft: studio/effectcraft/penalty-burst.jsx */}
      <Sequence from={END} layout="none"><OffthreadVideo src={staticFile("life/pen-burst.webm")} transparent muted style={{ position: "absolute", inset: 0, width: 1080, height: 1920 }} /></Sequence>
      <Audio src={staticFile("life/amb-stadium.wav")} loop volume={(q) => (speaking(q) ? 0.04 : 0.07)} />
      {CUES.map((c, i) => <Sequence key={i} from={c.from} layout="none"><Audio src={staticFile(c.file)} volume={(q) => c.vol * (speaking(c.from + q) ? 0.55 : 1)} /></Sequence>)}
      {VOICE.map(([id, from]) => <Sequence key={id} from={from} layout="none"><Audio src={staticFile(`voice/pen-${id}.wav`)} volume={1} /></Sequence>)}
    </AbsoluteFill>
  );
};
