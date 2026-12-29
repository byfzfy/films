import React from "react";
import { AbsoluteFill } from "remotion";
import { loadFont } from "@remotion/google-fonts/Silkscreen";
import { CHARS, CharId } from "../wall/rig";

const { fontFamily } = loadFont("normal", { weights: ["700"] });
const INK = "#0d0a16";

// Brickmind channel avatar, voxel / pixel style: a 16x16-pixel cube head with a pixel face,
// a four-colour trait "grass" top dripping over the edges, floating pixel cubes, pixel stars
// and a chunky extruded pixel wordmark. Original design, no game textures or logos.

type V = [number, number];
const pts = (a: V[]) => a.map((p) => p.map((n) => n.toFixed(1)).join(",")).join(" ");
const hash = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
/** t>0 lighten toward white, t<0 darken toward black */
const shade = (h: string, t: number) => {
  const c = hex(h).map((v) => Math.round(t >= 0 ? v + (255 - v) * t : v * (1 + t)));
  return `rgb(${c[0]},${c[1]},${c[2]})`;
};

const N = 16; // pixels per cube edge
const X = 320, Y = 330, S = 288, D = 72, P = S / N, DK = 4; // DK pixels deep
const ORDER: CharId[] = ["mot", "mad", "obs", "dis"]; // back-left, back-right, front-left, front-right
const topColor = (i: number, k: number): CharId => ORDER[(k >= DK / 2 ? 0 : 2) + (i >= N / 2 ? 1 : 0)];
const drip = (i: number) => 1 + Math.floor(hash(i * 3.1) * 3); // 1..3 pixels down
const HEAD = "#e9e4ff";

// pixel face map on the 16x16 front: [col,row,kind]
const FACE: [number, number, "w" | "k"][] = [];
const eye = (c0: number) => {
  for (let c = c0; c < c0 + 3; c++) for (let r = 6; r < 9; r++) FACE.push([c, r, "w"]);
  FACE.push([c0 + 1, 7, "k"], [c0 + 1, 8, "k"], [c0 + 2, 7, "k"], [c0 + 2, 8, "k"]);
};
eye(3); eye(10);
FACE.push([3, 4, "k"], [4, 5, "k"], [5, 5, "k"]); // left brow, slanted
FACE.push([10, 5, "k"], [11, 5, "k"], [12, 4, "k"]); // right brow, raised (smirk)
FACE.push([4, 11, "k"], [5, 12, "k"], [6, 12, "k"], [7, 12, "k"], [8, 12, "k"], [9, 12, "k"], [10, 11, "k"], [11, 10, "k"]);

const FLOAT: { id: CharId; x: number; y: number; s: number }[] = [
  { id: "mot", x: 262, y: 200, s: 64 },
  { id: "mad", x: 418, y: 112, s: 72 },
  { id: "obs", x: 578, y: 136, s: 60 },
  { id: "dis", x: 694, y: 222, s: 56 },
];

const PixelCube: React.FC<{ x: number; y: number; s: number; color: string; seed: number }> = ({ x, y, s, color, seed }) => {
  const n = 4, p = s / n, d = s * 0.3, dk = 1;
  const els: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    els.push(<rect key={`f${i}${j}`} x={x + i * p} y={y + j * p} width={p + 0.6} height={p + 0.6} fill={shade(color, (hash(seed + i * 7 + j * 13) - 0.5) * 0.35)} />);
  }
  for (let i = 0; i < n; i++) {
    const a: V = [x + i * p, y], b: V = [x + (i + 1) * p, y];
    els.push(<polygon key={`t${i}`} points={pts([a, b, [b[0] + d, b[1] - d], [a[0] + d, a[1] - d]])} fill={shade(color, 0.35 + hash(seed + i) * 0.15)} />);
  }
  for (let j = 0; j < n; j++) {
    const a: V = [x + s, y + j * p], b: V = [x + s, y + (j + 1) * p];
    els.push(<polygon key={`s${j}`} points={pts([a, b, [b[0] + d, b[1] - d], [a[0] + d, a[1] - d]])} fill={shade(color, -0.35 - hash(seed + j * 5) * 0.1)} />);
  }
  void dk;
  return (
    <g>
      {els}
      <polygon points={pts([[x, y], [x + d, y - d], [x + s + d, y - d], [x + s + d, y + s - d], [x + s, y + s], [x, y + s]])} fill="none" stroke={INK} strokeWidth={8} strokeLinejoin="miter" />
      <polyline points={pts([[x, y], [x + s, y], [x + s + d, y - d]])} fill="none" stroke={INK} strokeWidth={5} />
      <line x1={x + s} y1={y} x2={x + s} y2={y + s} stroke={INK} strokeWidth={5} />
    </g>
  );
};

export const BrickmindAvatar: React.FC<{ text?: boolean }> = ({ text = true }) => {
  const front: React.ReactNode[] = [];
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
    const dl = drip(i);
    const col = j < dl ? CHARS[topColor(i, 0)].main : HEAD;
    const t = j < dl ? (hash(i * 5 + j) - 0.5) * 0.3 : (hash(i * 31 + j * 17) - 0.5) * 0.16 - (i + j) * 0.006;
    front.push(<rect key={`f${i}-${j}`} x={X + i * P} y={Y + j * P} width={P + 0.6} height={P + 0.6} fill={shade(col, t)} />);
  }
  for (const [c, r, k] of FACE) {
    front.push(<rect key={`face${c}-${r}`} x={X + c * P} y={Y + r * P} width={P + 0.6} height={P + 0.6} fill={k === "w" ? "#ffffff" : INK} />);
  }
  const top: React.ReactNode[] = [];
  const TP = (u: number, v: number): V => [X + u * S + v * D, Y - v * D];
  for (let i = 0; i < N; i++) for (let k = 0; k < DK; k++) {
    const id = topColor(i, k);
    const q = [TP(i / N, k / DK), TP((i + 1) / N, k / DK), TP((i + 1) / N, (k + 1) / DK), TP(i / N, (k + 1) / DK)];
    top.push(<polygon key={`t${i}-${k}`} points={pts(q)} fill={shade(CHARS[id].main, 0.12 + (hash(i * 11 + k * 3) - 0.5) * 0.3)} stroke={shade(CHARS[id].main, 0.1)} strokeWidth={0.6} />);
  }
  const side: React.ReactNode[] = [];
  const SQ = (v: number, w: number): V => [X + S + v * D, Y + w * S - v * D];
  for (let k = 0; k < DK; k++) for (let j = 0; j < N; j++) {
    const id = topColor(N - 1, k);
    const dl = drip(100 + k);
    const col = j < dl ? CHARS[id].main : HEAD;
    const t = j < dl ? -0.25 + (hash(k * 9 + j) - 0.5) * 0.2 : -0.42 + (hash(k * 13 + j * 7) - 0.5) * 0.14;
    const q = [SQ(k / DK, j / N), SQ((k + 1) / DK, j / N), SQ((k + 1) / DK, (j + 1) / N), SQ(k / DK, (j + 1) / N)];
    side.push(<polygon key={`s${k}-${j}`} points={pts(q)} fill={shade(col, t)} stroke={shade(col, t)} strokeWidth={0.6} />);
  }
  return (
    <AbsoluteFill style={{ background: "#07060e" }}>
      <svg viewBox="0 0 1000 1000" width="100%" height="100%" shapeRendering="crispEdges">
        <defs>
          <radialGradient id="bm-bg" cx="0.5" cy="0.42" r="0.62">
            <stop offset="0" stopColor="#2c2a6e" />
            <stop offset="0.55" stopColor="#13123a" />
            <stop offset="1" stopColor="#07060e" />
          </radialGradient>
          <radialGradient id="bm-halo" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#b9b0ff" stopOpacity="0.5" />
            <stop offset="1" stopColor="#b9b0ff" stopOpacity="0" />
          </radialGradient>
          <filter id="bm-blur" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="20" /></filter>
        </defs>
        <rect width="1000" height="1000" fill="url(#bm-bg)" />
        {/* pixel stars */}
        {Array.from({ length: 44 }, (_, i) => {
          const a = i * 2.399, r = 300 + ((i * 97) % 170), s = 4 + (i % 3) * 3;
          return <rect key={i} x={500 + Math.cos(a) * r} y={470 + Math.sin(a) * r} width={s} height={s} fill="#e8e0ff" opacity={0.25 + (i % 4) * 0.12} />;
        })}
        <g shapeRendering="auto">
          <circle cx={500} cy={420} r={380} fill="url(#bm-halo)" />
          {ORDER.map((id, i) => <circle key={`g${id}`} cx={X + S * (i % 2 ? 0.72 : 0.3) + D * 0.5} cy={Y - D * 0.5 - 20} r={95} fill={CHARS[id].glow} opacity={0.75} filter="url(#bm-blur)" />)}
          {FLOAT.map((f) => <circle key={`fg${f.id}`} cx={f.x + f.s * 0.6} cy={f.y + f.s * 0.4} r={f.s * 0.95} fill={CHARS[f.id].glow} opacity={0.6} filter="url(#bm-blur)" />)}
          <rect x={X - 30} y={Y - D - 30} width={S + D + 60} height={S + D + 60} rx={60} fill="#b9b0ff" opacity={0.3} filter="url(#bm-blur)" />
        </g>
        {FLOAT.map((f, i) => <PixelCube key={f.id} x={f.x} y={f.y} s={f.s} color={CHARS[f.id].main} seed={i * 50} />)}
        {/* head cube */}
        {side}
        {top}
        {front}
        <g fill="none" stroke={INK} strokeLinejoin="miter">
          <polygon points={pts([[X, Y], [X + D, Y - D], [X + S + D, Y - D], [X + S + D, Y + S - D], [X + S, Y + S], [X, Y + S]])} strokeWidth={16} />
          <polyline points={pts([[X, Y], [X + S, Y], [X + S + D, Y - D]])} strokeWidth={10} />
          <line x1={X + S} y1={Y} x2={X + S} y2={Y + S} strokeWidth={10} />
        </g>
        {text && (
          <g fontFamily={fontFamily} fontWeight={700} fontSize={82} letterSpacing={-2} textAnchor="middle">
            {[8, 6, 4, 2].map((o) => (
              <text key={o} x={500 + o} y={810 + o} fill={INK} stroke={INK} strokeWidth={16} strokeLinejoin="miter">BRICKMIND</text>
            ))}
            <text x={500} y={810} fill="#fffaf0" stroke={INK} strokeWidth={16} strokeLinejoin="miter" style={{ paintOrder: "stroke fill" }}>
              BRICK<tspan fill="#ffe14a">MIND</tspan>
            </text>
          </g>
        )}
      </svg>
    </AbsoluteFill>
  );
};
