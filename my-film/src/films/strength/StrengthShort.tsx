import React from "react";
import { AbsoluteFill, Img, staticFile, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { PerspectiveCamera, Quaternion, Vector3 } from "three";
import { Captions, CapLine, fontFamily } from "../../studio/Captions";
import { Air, Burst, Particles3D } from "../../studio/Particles3D";
import { camAt, useTick } from "../../studio/tick";
import { Plate } from "../../studio/Plate";
import film from "./film.json";
import cam from "./camera.json";

/** "What If You Had Superhuman Strength but Your Bones Stayed Normal?" Pictures: Blender (studio/blender/strength). Dust and two soft impact puffs: Three.js on the exported camera. Labels on the lab arm. Sound: studio/editor/mix.py. */
type Shot = { k: string; f: number; d: number; set: string; look: string; hit: number[] };
type Film = { total: number; shots: Shot[]; lines: CapLine[]; fx: { s: string; f: number; k: string; p?: [number, number, number] }[] };
const F = film as unknown as Film;
const C = cam as number[][];
export const STRENGTH_FRAMES = F.total;
const cl = (x: number) => Math.max(0, Math.min(1, x));
const shotAt = (f: number) => [...F.shots].reverse().find((q) => q.f <= f) ?? F.shots[0];
const shot = (k: string) => F.shots.find((q) => q.k === k) as Shot;
const CUTS = F.shots.map((q) => q.f);
/** tick of a spoken word: line id + word (first match) */
const word = (id: string, w: string) => { const l = F.lines.find((q) => q.id === id) as CapLine, x = l.words.find(([q]) => q.toLowerCase().replace(/[^a-z]/g, "") === w) as [string, number]; return l.f + Math.round(x[1] * 30); };

/** few and quiet: only the two real falls get a dust puff */
const BURSTS: Burst[] = F.fx.filter((e) => e.k === "slam" && e.p).map((e) => ({ f: e.f, p: e.p as [number, number, number], kind: "slam" }));

/** one or two key words per line, yellow */
const KEYS: Record<string, string[]> = {
  s1: ["car"], s2: ["normal"], s3: ["kitten"], s4: ["pull"], s5: ["tendon", "elbow"], s6: ["elbow"], s7: ["push"],
  s8: ["back", "lose"], s9: ["muscles"], s10: ["stand"], s11: ["spine", "feet"], s12: ["jack"], s13: ["leverage"], s14: ["superpowers"],
};

/** the drawn arm in the lab (studio/blender/strength/world.py: EL, FA, UA; film.py lab()). Blender points, x right, y away, z up */
const EL: [number, number, number] = [-0.62, -0.05, 0.95];
const armAngle = (k: string, t: number) => {
  // forearm angle keys copied from shots.py, enough to keep the HAND label on the hand
  const A: Record<string, [number, number][]> = { lab: [[0, 0.1], [0.45, 0.34], [1.15, 0.16], [2.0, 0.34]], joint: [[0, 0.3], [0.18, 0.18], [0.38, 0.34], [0.6, 0.2]], lab2: [[0, 0.32], [0.5, 0.16], [1.0, 0.3], [1.6, 0.18]] };
  const K = A[k]; if (!K) return 0.25;
  if (t <= K[0][0]) return K[0][1];
  for (let i = 1; i < K.length; i++) if (t <= K[i][0]) { const u = (t - K[i - 1][0]) / (K[i][0] - K[i - 1][0]), e = u * u * (3 - 2 * u); return K[i - 1][1] + (K[i][1] - K[i - 1][1]) * e; }
  return K[K.length - 1][1];
};
type Lab = { text: string; from: number; to: number; at: (shot: string, t: number) => [number, number, number]; dx: number; dy: number };
const LABELS: Lab[] = [
  // the tendon, where it meets the forearm right beside the joint
  { text: "TENDON", from: word("s5", "tendon") - 2, to: shot("lab").f + shot("lab").d, at: (k, t) => { const a = armAngle(k, t); return [EL[0] + 0.3 * Math.cos(a) - 0.08 * Math.sin(a) - 0.005, -0.1, EL[2] + 0.3 * Math.sin(a) + 0.08 * Math.cos(a) + 0.18]; }, dx: 300, dy: -150 },
  { text: "ELBOW", from: word("s5", "elbow") - 2, to: shot("lab2").f + shot("lab2").d, at: () => EL, dx: 200, dy: 40 },
  { text: "HAND", from: word("s5", "hand") - 2, to: shot("lab2").f + shot("lab2").d, at: (k, t) => { const a = armAngle(k, t); return [EL[0] + 1.5 * Math.cos(a), -0.05, EL[2] + 1.5 * Math.sin(a)]; }, dx: 60, dy: -230 },
];

const project = (p: [number, number, number], t: number, width: number, height: number) => {
  const c = camAt(C, t), k = new PerspectiveCamera(c[7], width / height, 0.01, 200);
  k.position.set(c[0], c[1], c[2]); k.quaternion.copy(new Quaternion(c[3], c[4], c[5], c[6])); k.updateMatrixWorld(); k.updateProjectionMatrix();
  const q = new Vector3(p[0], p[2], -p[1]).project(k);
  return [((q.x + 1) / 2) * width, ((1 - q.y) / 2) * height];
};

/** a Bangers word with a thin leader line to the part it names; pops in on its word, eases out at its shot's end */
const Label: React.FC<{ l: Lab; t: number }> = ({ l, t }) => {
  const { width, height } = useVideoConfig();
  if (t < l.from || t >= l.to) return null;
  const s = shotAt(t), [px, py] = project(l.at(s.k, (t - s.f) / 30), t, width, height);
  const u = cl((t - l.from) / 5), e = 1 - (1 - u) * (1 - u) * (1 - u), o = Math.min(u * 1.5, cl((l.to - t) / 4));
  // keep the words out of the right 12% and the bottom 22%, and on screen
  const tx = Math.max(120, Math.min(width * 0.88 - 140, px + l.dx)), ty = Math.max(260, Math.min(height * 0.78 - 260, py + l.dy));
  const lx = px + (tx - px) * e, ly = py + (ty - py) * e;
  return (
    <>
      <svg width={width} height={height} style={{ position: "absolute", inset: 0, opacity: o }}>
        <line x1={px} y1={py} x2={lx} y2={ly} stroke="#17121f" strokeWidth={12} strokeLinecap="round" />
        <line x1={px} y1={py} x2={lx} y2={ly} stroke="#fffaf0" strokeWidth={5} strokeLinecap="round" />
        <circle cx={px} cy={py} r={11} fill="#fffaf0" stroke="#17121f" strokeWidth={5} />
      </svg>
      <div style={{ position: "absolute", left: lx - 200, top: ly - 50, width: 400, textAlign: "center", fontFamily, fontSize: 92, color: "#fffaf0", WebkitTextStroke: "16px #17121f", paintOrder: "stroke fill", opacity: o, transform: `scale(${0.7 + 0.3 * e})`, filter: "drop-shadow(0 6px 0 rgba(12,8,20,.55))" }}>{l.text}</div>
    </>
  );
};

/** check: a public image used instead of the plate, or "none" for a transparent overlay (render as PNG), for looking at the overlay before the Blender video exists */
export const StrengthShort: React.FC<{ sound?: boolean; captions?: boolean; fps?: number; plate?: "frames" | "video" | "media"; check?: string }> = ({ sound = true, captions = true, plate, check }) => {
  const t = useTick();
  const s = shotAt(t), lab = s.set === "lab";
  const air: Air = lab ? "none" : "dust";
  return (
    <AbsoluteFill style={{ backgroundColor: check === "none" ? undefined : "#0b0814" }}>
      {check === "none" ? null : check ? <Img src={staticFile(check)} style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }} /> : <Plate kind={plate} src="life/strength.mp4" />}
      {check === "none" ? null : <Particles3D cam={C} air={air} bursts={BURSTS} />}
      <AbsoluteFill style={{ background: `radial-gradient(120% 78% at 50% 48%, rgba(0,0,0,0) 58%, rgba(8,4,20,${lab ? 0.4 : 0.3}) 100%)` }} />
      {LABELS.map((l) => <Label key={l.text} l={l} t={t} />)}
      {captions && <Captions lines={F.lines} cuts={CUTS} keys={KEYS} />}
      {sound && <Audio src={staticFile("audio/strength-mix.wav")} />}
    </AbsoluteFill>
  );
};
