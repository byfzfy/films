import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import voice from "./voice.json";
import heads from "./heads.json";

/**
 * "Who's Your Real Friend?" One falling floor, one stuck foot, three friends (studio/blender/friends/floor.py).
 * The one who walks away without a word is the one who went to get a ladder. Name tags follow the heads (heads.json, exported by Blender).
 */
const { fontFamily } = loadFont();
const INK = "#120e26", CREAM = "#fffaf0", YEL = "#ffe14a", RED = "#ff7466", GREEN = "#86ff9c";
export const FRIENDS_FRAMES = 840;
type Id = "you" | "fun" | "best" | "quiet";
const H = heads as unknown as Record<Id, [number, number, number] | null>[];
const V = voice as unknown as Record<string, { dur: number }>;
const SAY: { v: string; f: number; id: Id; text: string }[] = [
  { v: "b301", f: 4, id: "you", text: "I'M STUCK! HELP ME!" }, { v: "b302", f: 60, id: "fun", text: "HOLD STILL, BRO. I'M FILMING THIS!" }, { v: "b303", f: 146, id: "fun", text: "GOOD LUCK!" }, { v: "b304", f: 206, id: "best", text: "I GOT YOU. ALWAYS." },
  { v: "b305", f: 324, id: "best", text: "SORRY, BRO." }, { v: "b306", f: 392, id: "you", text: "WAIT. DON'T GO!" }, { v: "b309", f: 480, id: "you", text: "IS ANYBODY THERE?" }, { v: "b307", f: 634, id: "you", text: "YOU CAME BACK?" }, { v: "b308", f: 682, id: "quiet", text: "I WENT TO GET A LADDER." },
];
// the same list as FALL in floor.py: the frame each tile drops
const FALL = [8, 22, 40, 62, 84, 108, 128, 152, 216, 238, 262, 286, 306, 326, 342, 374, 412, 428, 444, 458, 474, 494, 514, 716];
const TAG: Record<Id, [number, string, string][]> = {
  you: [[0, "YOU", "#8fc6ff"]],
  fun: [[0, "THE FUNNY ONE", YEL], [158, "LEFT YOU", RED]],
  best: [[0, "BEST FRIEND", "#ffab7a"], [350, "LEFT YOU", RED]],
  quiet: [[0, "THE QUIET ONE", CREAM], [412, "LEFT YOU?", RED], [560, "CAME BACK", GREEN], [736, "REAL FRIEND", GREEN]],
};
const talking = (f: number) => SAY.some((s) => f > s.f - 3 && f < s.f + V[s.v].dur * 30 + 3);
const txt = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px ${INK}`, paintOrder: "stroke fill", textShadow: "0 7px 0 rgba(0,0,0,0.42)", lineHeight: 1 });
const pop = (t: number) => spring({ frame: t, fps: 30, config: { damping: 11, stiffness: 240 } });
const clampI = (f: number, a: number[], b: number[]) => interpolate(f, a, b, { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
const CUTS = [0, 70, 150, 212, 350, 406, 452, 536, 622, 724, 774];
const Tag: React.FC<{ id: Id; f: number }> = ({ id, f }) => {
  const h = H[Math.min(f, H.length - 1)][id];
  if (!h) return null;
  const st = [...TAG[id]].reverse().find((t) => f >= t[0])!, size = Math.max(42, Math.min(60, 330 / h[2]));
  if (id === "you" && f > 60) return null;
  const x = Math.max(size * 2.6, Math.min(1080 - size * 3.2, h[0] * 1080 + (f >= 774 ? { fun: 64, quiet: -46, best: -20, you: 0 }[id] : 0))), y = Math.max(470, h[1] * 1920);
  if (h[1] > 1 || h[0] < -0.05 || h[0] > 1.05) return null;
  return <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-100%) scale(${st[0] ? 0.8 + 0.2 * pop(f - st[0]) : 1})`, ...txt(size * 0.24), fontSize: size, color: st[2], whiteSpace: "nowrap", letterSpacing: 1 }}>{st[1]}</div>;
};
type Cue = { from: number; file: string; vol: number };
const CUES: Cue[] = [
  { from: 56, file: "fx/tick0.wav", vol: 0.85 }, { from: 118, file: "fx/tick1.wav", vol: 0.8 }, { from: 170, file: "life/step0.wav", vol: 0.26 }, { from: 177, file: "life/step1.wav", vol: 0.22 }, { from: 184, file: "life/step2.wav", vol: 0.20 }, { from: 191, file: "life/step3.wav", vol: 0.17 }, { from: 198, file: "life/step0.wav", vol: 0.14 },
  { from: 356, file: "life/step0.wav", vol: 0.27 }, { from: 364, file: "life/step1.wav", vol: 0.24 }, { from: 372, file: "life/step2.wav", vol: 0.22 }, { from: 380, file: "life/step3.wav", vol: 0.19 }, { from: 388, file: "life/step0.wav", vol: 0.17 }, { from: 396, file: "life/step1.wav", vol: 0.14 },
  { from: 422, file: "life/step0.wav", vol: 0.15 }, { from: 431, file: "life/step1.wav", vol: 0.13 }, { from: 440, file: "life/step2.wav", vol: 0.11 }, { from: 449, file: "life/step3.wav", vol: 0.08 },
  { from: 542, file: "life/step0.wav", vol: 0.22 }, { from: 550, file: "life/step1.wav", vol: 0.20 }, { from: 558, file: "life/step2.wav", vol: 0.17 }, { from: 566, file: "life/step3.wav", vol: 0.14 }, { from: 574, file: "life/step0.wav", vol: 0.12 },
  { from: 730, file: "life/step1.wav", vol: 0.22 }, { from: 738, file: "life/step2.wav", vol: 0.22 }, { from: 746, file: "life/step3.wav", vol: 0.21 }, { from: 614, file: "fx/chain1.wav", vol: 0.4 },
  { from: 0, file: "fx/hit.wav", vol: 0.55 }, { from: 40, file: "fx/fall0.wav", vol: 0.25 }, { from: 128, file: "fx/fall1.wav", vol: 0.32 }, { from: 216, file: "fx/fall2.wav", vol: 0.25 }, { from: 306, file: "fx/fall3.wav", vol: 0.4 }, { from: 374, file: "fx/fall1.wav", vol: 0.25 },
  { from: 458, file: "fx/fall4.wav", vol: 0.28 }, { from: 514, file: "fx/fall5.wav", vol: 0.3 }, { from: 538, file: "fx/post1.wav", vol: 0.4 }, { from: 607, file: "fx/post0.wav", vol: 0.8 }, { from: 694, file: "fx/hit.wav", vol: 0.45 }, { from: 716, file: "fx/fall2.wav", vol: 0.3 }, { from: 736, file: "fx/warm.wav", vol: 0.45 }, { from: 788, file: "fx/catch1.wav", vol: 0.4 },
];
const Bed: React.FC<{ from: number; to: number; file: string; vol: number; fade?: number }> = ({ from, to, file, vol, fade = 20 }) => (
  <Sequence from={from} durationInFrames={to - from} layout="none"><Audio src={staticFile(file)} loop volume={(q) => vol * Math.max(0, Math.min(1, from ? (q + 1) / fade : 1, (to - from - q) / fade)) * (talking(from + q) ? 0.42 : 1)} /></Sequence>
);

export const FriendsShort: React.FC = () => {
  const f = useCurrentFrame();
  const left = FALL.filter((t) => t > f).length, lastFall = [...FALL].reverse().find((t) => t <= f) ?? -99;
  const say = SAY.find((s) => f >= s.f - 2 && f < s.f + V[s.v].dur * 30 + 16);
  const cut = [...CUTS].reverse().find((c) => f >= c)!, sad = clampI(f, [440, 470], [0, 1]) * clampI(f, [532, 540], [1, 0]), real = f >= 736;
  const speaker = say && { you: "#8fd0ff", fun: YEL, best: "#ffb48a", quiet: GREEN }[say.id];
  return (
    <AbsoluteFill style={{ background: "#58aef0" }}>
      <OffthreadVideo src={staticFile("life/frd.mp4")} muted style={{ width: 1080, height: 1920, transform: `scale(${1 + 0.03 * Math.exp(-(f - cut) / 4)})`, filter: `saturate(${1.08 - 0.45 * sad}) brightness(${1 - 0.16 * sad})` }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(14,10,44,0.62) 0%, rgba(14,10,44,0) 27%, rgba(14,10,44,0) 66%, rgba(14,10,44,0.5) 100%)" }} />
      {(["best", "fun", "quiet", "you"] as Id[]).map((id) => <Tag key={id} id={id} f={f} />)}
      <div style={{ position: "absolute", top: 96, width: 1080, textAlign: "center" }}>
        <div style={{ ...txt(16), fontSize: 96, color: CREAM, letterSpacing: 2 }}>WHO&apos;S YOUR</div>
        <div style={{ ...txt(20), fontSize: 142, color: real ? GREEN : YEL, letterSpacing: 2, transform: `scale(${real ? 0.9 + 0.1 * pop(f - 736) : 1})` }}>REAL FRIEND?</div>
        {f < 716 && <div style={{ ...txt(13), fontSize: 62, marginTop: 14, color: left <= 6 ? RED : CREAM, transform: `scale(${1 + 0.16 * Math.exp(-(f - lastFall) / 4)})` }}>{left} {left === 1 ? "TILE" : "TILES"} LEFT</div>}
      </div>
      {say && (
        <div style={{ position: "absolute", left: 60, right: 150, top: 1385, textAlign: "center", ...txt(17), fontSize: say.text.length > 24 ? 74 : 88, color: speaker, letterSpacing: 1, transform: `scale(${0.8 + 0.2 * pop(f - say.f + 2)})` }}>{say.text}</div>
      )}
      <Bed from={0} to={410} file="life/mus-tension.wav" vol={0.2} />
      <Bed from={400} to={548} file="life/mus-sad.wav" vol={0.2} />
      <Bed from={540} to={840} file="life/mus-wonder.wav" vol={0.28} fade={26} />
      {CUES.map((c, i) => <Sequence key={i} from={c.from} layout="none"><Audio src={staticFile(c.file)} volume={(q) => c.vol * (talking(c.from + q) ? 0.55 : 1)} /></Sequence>)}
      {SAY.map((s) => <Sequence key={s.v} from={s.f} layout="none"><Audio src={staticFile(`voice/frd-${s.v}.wav`)} volume={1} /></Sequence>)}
    </AbsoluteFill>
  );
};
