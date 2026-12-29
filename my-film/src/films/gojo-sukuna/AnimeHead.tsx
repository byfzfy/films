// Rigged 2D anime head (3/4 view facing screen-left), drawn as layered vector line art with cel shading.
// Every part is a parameter so the same drawing animates: blink, eye look, brows, mouth, head sway, hair sway.
// Local space: 1000 x 1000. Line art: dark warm ink, tapered weight (outer contour thick, inner lines thin).
import React from "react";

export type Expr = {
  blink: number; // 0 open, 1 closed
  lookX: number; // -1..1 (screen left/right)
  lookY: number; // -1..1
  brow: number; // -1 sad/raised, 0 neutral, 1 angry/lowered
  mouth: number; // -1 frown, 0 neutral, 1 grin
  open: number; // mouth open 0..1
  sway: number; // hair secondary motion phase (radians)
  glow: number; // eye glow 0..1
};
export const NEUTRAL: Expr = { blink: 0, lookX: 0, lookY: 0, brow: 0, mouth: 0, open: 0, sway: 0, glow: 0 };

export type Lock = { x: number; y: number; ang: number; len: number; w: number; bend: number; layer: "back" | "side" | "front" };
export type CharDef = {
  id: string;
  ink: string;
  skin: [string, string, string]; // base, shadow, blush
  hair: [string, string, string]; // base, shadow, highlight
  iris: [string, string, string]; // top (dark), bottom (light), glow
  locks: Lock[];
  cap: string; // skull hair mass drawn over the forehead line, under the locks
  extra?: (e: Expr) => React.ReactNode; // marks, scars, accessories (drawn over the face)
  back?: (e: Expr) => React.ReactNode; // ponytail, braid... (drawn behind the head)
  costume: (e: Expr) => React.ReactNode;
};

const P = (x: number, y: number) => `${x.toFixed(1)} ${y.toFixed(1)}`;

// Tapered lock: a curved blade from the root (wide) to a sharp tip, with one bend control.
export const lockPath = (l: Lock, sway: number) => {
  const a = ((l.ang + Math.sin(sway + l.x * 0.01) * 4 * (l.layer === "front" ? 1.2 : 0.7)) * Math.PI) / 180;
  const tx = l.x + Math.cos(a) * l.len;
  const ty = l.y + Math.sin(a) * l.len;
  const nx = -Math.sin(a);
  const ny = Math.cos(a);
  const cx = (l.x + tx) / 2 + nx * l.bend;
  const cy = (l.y + ty) / 2 + ny * l.bend;
  const w = l.w / 2;
  // left and right edges as quadratic curves meeting at the tip
  return `M ${P(l.x - nx * w, l.y - ny * w)} Q ${P(cx - nx * w * 0.75, cy - ny * w * 0.75)} ${P(tx, ty)} Q ${P(cx + nx * w * 0.55, cy + ny * w * 0.55)} ${P(l.x + nx * w, l.y + ny * w)} Z`;
};
// shadow strip along one edge of a lock (gives the lock volume)
const lockShadow = (l: Lock, sway: number) => lockPath({ ...l, w: l.w * 0.42, x: l.x + 4, y: l.y + 2, len: l.len * 0.93, bend: l.bend * 1.05 }, sway);

const FACE = "M 640 300 C 656 420, 652 520, 612 600 C 578 660, 522 706, 458 726 C 432 714, 408 684, 394 644 C 382 604, 374 566, 380 524 C 366 504, 352 472, 356 440 C 360 380, 380 330, 402 300 Z";

const Eye: React.FC<{ c: CharDef; e: Expr; cx: number; cy: number; w: number; h: number; outer: 1 | -1; id: string }> = ({ c, e, cx, cy, w, h, outer, id }) => {
  const open = 1 - Math.min(1, e.blink);
  const top = cy - h * 0.55 * open + h * 0.05;
  const bot = cy + h * 0.45;
  const x0 = cx - (w / 2) * outer; // inner corner (toward the nose)
  const x1 = cx + (w / 2) * outer; // outer corner
  const lidTop = `M ${P(x0, cy + h * 0.1)} C ${P(x0 + (x1 - x0) * 0.25, top - h * 0.1 * open)} ${P(x0 + (x1 - x0) * 0.7, top - h * 0.12 * open)} ${P(x1, cy - h * 0.05)}`;
  const lidBot = `C ${P(x0 + (x1 - x0) * 0.75, bot)} ${P(x0 + (x1 - x0) * 0.3, bot + h * 0.02)} ${P(x0, cy + h * 0.1)} Z`;
  const ix = cx + e.lookX * w * 0.16 - outer * w * 0.04;
  const iy = cy + e.lookY * h * 0.12 + h * 0.06;
  const rx = w * 0.3;
  const ry = h * 0.56;
  return (
    <g>
      <defs>
        <clipPath id={`eye${id}`}><path d={lidTop + " " + lidBot} /></clipPath>
        <linearGradient id={`ir${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={c.iris[0]} />
          <stop offset="0.55" stopColor={c.iris[0]} />
          <stop offset="1" stopColor={c.iris[1]} />
        </linearGradient>
      </defs>
      {open > 0.08 && (
        <g clipPath={`url(#eye${id})`}>
          <rect x={cx - w} y={cy - h * 1.5} width={w * 2} height={h * 3} fill="#fbf7ff" />
          {/* lid shadow on the eye white */}
          <path d={`M ${P(cx - w, top - 4)} L ${P(cx + w, top - 4)} L ${P(cx + w, top + h * 0.22)} Q ${P(cx, top + h * 0.34)} ${P(cx - w, top + h * 0.22)} Z`} fill="#c9bfe0" />
          <ellipse cx={ix} cy={iy} rx={rx} ry={ry} fill={`url(#ir${id})`} stroke={c.ink} strokeWidth={2.5} />
          <ellipse cx={ix} cy={iy + ry * 0.12} rx={rx * 0.62} ry={ry * 0.62} fill="none" stroke={c.iris[1]} strokeWidth={2} opacity={0.6} />
          <ellipse cx={ix} cy={iy + ry * 0.05} rx={rx * 0.34} ry={ry * 0.42} fill={c.ink} opacity={0.92} />
          {/* iris top shadow from the lid */}
          <ellipse cx={ix} cy={iy - ry * 0.55} rx={rx * 1.05} ry={ry * 0.5} fill={c.ink} opacity={0.35} />
          {/* catch-lights */}
          <ellipse cx={ix - rx * 0.35 * outer} cy={iy - ry * 0.35} rx={rx * 0.3} ry={ry * 0.22} fill="#fff" />
          <circle cx={ix + rx * 0.4 * outer} cy={iy + ry * 0.45} r={rx * 0.12} fill="#fff" opacity={0.9} />
          {e.glow > 0 && <ellipse cx={ix} cy={iy} rx={rx * 1.1} ry={ry * 1.1} fill={c.iris[2]} opacity={0.55 * e.glow} style={{ mixBlendMode: "screen" }} />}
        </g>
      )}
      {/* upper lash line: thick, tapering toward the inner corner, with an outer flick */}
      <path d={`${lidTop} L ${P(x1 + outer * w * 0.12, cy - h * 0.22 - h * 0.05 * open)} L ${P(x1 - outer * w * 0.02, cy + h * 0.02)} C ${P(x0 + (x1 - x0) * 0.7, top - h * 0.02 * open + 7)} ${P(x0 + (x1 - x0) * 0.25, top + 6)} ${P(x0 + outer * 4, cy + h * 0.12)} Z`}
        fill={c.ink} />
      {/* crease */}
      {open > 0.3 && <path d={`M ${P(x0 + (x1 - x0) * 0.2, top - h * 0.18)} Q ${P(x0 + (x1 - x0) * 0.6, top - h * 0.3)} ${P(x1 - outer * w * 0.05, cy - h * 0.28)}`}
        fill="none" stroke={c.ink} strokeWidth={2.2} strokeLinecap="round" opacity={0.8} />}
      {/* lower lash, outer half */}
      <path d={`M ${P(x0 + (x1 - x0) * 0.45, bot + 1)} Q ${P(x0 + (x1 - x0) * 0.8, bot)} ${P(x1 - outer * 2, cy + h * 0.05)}`} fill="none" stroke={c.ink}
        strokeWidth={3} strokeLinecap="round" />
    </g>
  );
};

// inst: unique per on-screen instance (SVG ids must not collide). bust=false drops the costume (full-body use).
export const AnimeHead: React.FC<{ c: CharDef; e: Expr; inst?: string; bust?: boolean; size?: number; x?: number; y?: number; tilt?: number }> = ({ c, e, inst = "a", bust = true, size = 1000, x = 0, y = 0, tilt = 0 }) => {
  const [sk, skS, blush] = c.skin;
  const [hb, hs, hh] = c.hair;
  const b = e.brow;
  const sid = `${c.id}${inst}`;
  const locks = (layer: Lock["layer"]) => c.locks.filter((l) => l.layer === layer);
  return (
    <svg x={x} y={y} width={size} height={size} viewBox="0 0 1000 1000" overflow="visible">
      <g transform={`rotate(${tilt} 500 600)`} strokeLinejoin="round">
        {c.back?.(e)}
        {/* back hair mass */}
        {locks("back").map((l, i) => (
          <g key={`b${i}`}>
            <path d={lockPath(l, e.sway)} fill={hs} stroke={c.ink} strokeWidth={4} />
          </g>
        ))}
        {bust && c.costume(e)}
        {/* neck */}
        <path d={bust ? "M 470 690 C 478 760, 470 820, 452 880 L 668 880 C 650 800, 640 720, 634 610 Z" : "M 470 690 C 478 740, 474 790, 466 830 L 640 830 C 636 760, 636 700, 634 610 Z"} fill={sk} stroke={c.ink} strokeWidth={5} />
        <path d="M 470 690 C 520 730, 600 700, 634 640 L 640 760 C 590 790, 520 790, 474 760 Z" fill={skS} />
        {/* ear (near side) */}
        <path d="M 636 430 C 690 410, 712 470, 690 520 C 676 552, 650 560, 630 548 Z" fill={sk} stroke={c.ink} strokeWidth={5} />
        <path d="M 648 452 C 676 446, 684 486, 668 512" fill="none" stroke={c.ink} strokeWidth={3} strokeLinecap="round" />
        {/* face */}
        <path d={FACE} fill={sk} stroke={c.ink} strokeWidth={6} />
        {/* cel shadows: near-side cheek plane + under-hair band, warm (never grey or cyan) */}
        <path d="M 640 300 C 656 420, 652 520, 612 600 C 590 636, 566 660, 540 678 C 580 600, 600 520, 596 440 C 594 390, 600 340, 610 300 Z" fill={skS} opacity={0.85} />
        <path d="M 395 300 L 645 300 L 640 360 C 560 395, 470 380, 385 352 Z" fill={skS} opacity={0.9} />
        {/* blush */}
        <ellipse cx={548} cy={560} rx={46} ry={16} fill={blush} opacity={0.45} />
        <ellipse cx={402} cy={556} rx={22} ry={12} fill={blush} opacity={0.35} />
        {/* eyes: near (screen-right, bigger) and far (foreshortened) */}
        <Eye c={c} e={e} cx={548} cy={468} w={124} h={92} outer={1} id={`${sid}n`} />
        <Eye c={c} e={e} cx={418} cy={470} w={82} h={86} outer={-1} id={`${sid}f`} />
        {/* brows: tapered strokes, angle driven by e.brow */}
        <path d={`M ${P(486, 392 + b * 22)} Q ${P(548, 368 - b * 2)} ${P(612, 384 - b * 14)} L ${P(608, 394 - b * 14)} Q ${P(548, 381 - b * 2)} ${P(488, 403 + b * 22)} Z`} fill={c.ink} />
        <path d={`M ${P(450, 398 + b * 20)} Q ${P(412, 380 - b * 2)} ${P(384, 392 - b * 10)} L ${P(386, 400 - b * 10)} Q ${P(414, 390 - b * 2)} ${P(448, 407 + b * 20)} Z`} fill={c.ink} />
        {/* nose: ridge shadow + tip tick */}
        <path d="M 468 520 C 460 548, 450 566, 446 580 L 462 584 C 466 570, 470 548, 474 526 Z" fill={skS} />
        <path d="M 446 582 Q 456 588, 466 584" fill="none" stroke={c.ink} strokeWidth={3.2} strokeLinecap="round" />
        {/* mouth */}
        {e.open > 0.05 ? (
          <g>
            <path d={`M ${P(436, 640 - e.mouth * 6)} Q ${P(472, 636 + e.open * 30)} ${P(512, 636 - e.mouth * 8)} Q ${P(474, 646 + e.open * 44)} ${P(436, 640 - e.mouth * 6)} Z`} fill="#5a1626" stroke={c.ink} strokeWidth={3} />
            <path d={`M ${P(446, 641)} Q ${P(474, 644)} ${P(502, 640)} L ${P(500, 646)} Q ${P(474, 650)} ${P(448, 647)} Z`} fill="#fff" />
          </g>
        ) : (
          <path d={`M ${P(440, 640 - e.mouth * 4)} Q ${P(474, 646 + e.mouth * 10)} ${P(508, 636 - e.mouth * 10)}`} fill="none" stroke={c.ink} strokeWidth={3.6} strokeLinecap="round" />
        )}
        <path d="M 462 662 Q 476 666, 490 662" fill="none" stroke={skS} strokeWidth={4} strokeLinecap="round" />
        {c.extra?.(e)}
        <path d={c.cap} fill={hb} stroke={c.ink} strokeWidth={5} />
        <path d={c.cap} fill={hs} opacity={0.35} transform="translate(0 14) scale(1 0.96)" style={{ transformOrigin: "530px 300px" }} />
        {/* side hair and fringe over the face */}
        {(["side", "front"] as const).map((layer) =>
          locks(layer).map((l, i) => (
            <g key={`${layer}${i}`}>
              <path d={lockPath(l, e.sway)} fill={hb} stroke={c.ink} strokeWidth={4.2} />
              <path d={lockShadow(l, e.sway)} fill={hs} opacity={0.85} />
            </g>
          )),
        )}
        {/* hair cast shadow on the forehead: drawn as a soft band under the fringe */}
        {/* angel-ring highlight: short tapered dashes following the skull curve */}
        <defs><clipPath id={`cap${sid}`}><path d={c.cap} /></clipPath></defs>
        <g clipPath={`url(#cap${sid})`}>
        {new Array(9).fill(0).map((_, i) => {
          const t = i / 8;
          const ang = Math.PI * (1.12 + t * 0.62);
          const hx = 512 + Math.cos(ang) * 250;
          const hy = 300 + Math.sin(ang) * 150 + 40;
          return <path key={`hl${i}`} d={`M ${P(hx - 14, hy + 3)} Q ${P(hx, hy - 6)} ${P(hx + 14, hy + 3)} Q ${P(hx, hy + 1)} ${P(hx - 14, hy + 3)} Z`} fill={hh} opacity={0.9} />;
        })}
        </g>
      </g>
    </svg>
  );
};
