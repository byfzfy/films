// Plays a character pack: layered artwork + parent transforms + procedural hair/cloth channels + expressions,
// blinks, eye-look, frame-by-frame layers and full-body drawn sequences, with eased pose blending.
import React from "react";
import { Img, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import { Layer, LayerXf, Pack, Vec, packUrl } from "./pack";

/** One key on a character's performance track (global frames). */
export type Key = { at: number; pose: string; expr?: string; look?: Vec; mouth?: string };

type M = [number, number, number, number, number, number]; // affine a b c d e f
const mul = (p: M, q: M): M => [p[0] * q[0] + p[2] * q[1], p[1] * q[0] + p[3] * q[1], p[0] * q[2] + p[2] * q[3], p[1] * q[2] + p[3] * q[3],
  p[0] * q[4] + p[2] * q[5] + p[4], p[1] * q[4] + p[3] * q[5] + p[5]];
const local = (pv: Vec, rot: number, sx: number, sy: number, x: number, y: number): M => {
  const r = (rot * Math.PI) / 180;
  const c = Math.cos(r);
  const s = Math.sin(r);
  // translate(pivot + offset) * rotate * scale * translate(-pivot)
  const a = c * sx, b = s * sx, cc = -s * sy, d = c * sy;
  return [a, b, cc, d, pv[0] + x - (a * pv[0] + cc * pv[1]), pv[1] + y - (b * pv[0] + d * pv[1])];
};
const ease = (t: number) => (t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t));

const activeKey = (track: Key[], f: number) => {
  let i = 0;
  for (let k = 0; k < track.length; k++) if (track[k].at <= f) i = k;
  return i;
};

export const CharacterRig: React.FC<{
  pack: Pack;
  track: Key[];
  height: number; // on-screen height of the full canvas in px
  x: number; // screen position of the pack anchor (feet)
  y: number;
  flip?: boolean;
  velocity?: number; // px/frame of travel, drives hair/cloth drag
  tint?: string; // optional rim/ambient tint from the environment light (CSS colour)
  inst?: string;
}> = ({ pack, track, height, x, y, flip, velocity = 0, tint, inst = "a" }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ki = activeKey(track, f);
  const key = track[ki];
  const prev = track[Math.max(0, ki - 1)];
  const pose = pack.poses[key.pose];
  const prevPose = pack.poses[prev.pose];
  const blendT = ki === 0 ? 1 : ease((f - key.at) / (pose?.blend ?? 6));
  const poseClock = f - key.at;
  const t = f / fps;
  const scale = height / pack.canvas[1];

  // expression: variant per layer
  const expr = { ...(pack.expressions[key.expr ?? "neutral"] ?? {}) };
  if (key.mouth) expr.mouth = key.mouth;
  // automatic blink (deterministic), unless the expression already closes the eyes
  if (pack.blink && expr[pack.blink.layers[0]] !== pack.blink.closed) {
    const every = pack.blink.every ?? 3.2;
    const cycle = Math.floor(t / every);
    const start = (cycle + random(`blink${pack.id}${inst}${cycle}`) * 0.6) * every;
    const ph = Math.floor((t - start) * fps);
    if (ph >= 0 && ph < 5) for (const id of pack.blink.layers) expr[id] = ph === 2 ? pack.blink.closed : pack.blink.half;
  }
  const look = key.look ?? [0, 0];
  const prevLook = prev.look ?? [0, 0];
  const lk: Vec = [interpolate(blendT, [0, 1], [prevLook[0], look[0]]), interpolate(blendT, [0, 1], [prevLook[1], look[1]])];

  const xfOf = (l: Layer): Required<Omit<LayerXf, "variant" | "hide">> & { variant?: string; hide?: boolean } => {
    const a = prevPose?.layers?.[l.id] ?? {};
    const b = pose?.layers?.[l.id] ?? {};
    const mix = (p?: number, q?: number, d = 0) => interpolate(blendT, [0, 1], [p ?? d, q ?? d]);
    let rot = mix(a.rot, b.rot);
    let sy = mix(a.sy, b.sy, 1);
    let ox = mix(a.x, b.x);
    for (const ch of l.channels ?? []) {
      const w = Math.sin(2 * Math.PI * (ch.freq ?? 0.5) * t + (ch.phase ?? 0));
      rot += (ch.rot ?? 0) * w + (ch.drag ?? 0) * velocity;
      sy += (ch.sy ?? 0) * w;
      ox += (ch.dx ?? 0) * w;
    }
    return { rot, x: ox, y: mix(a.y, b.y), sx: mix(a.sx, b.sx, 1), sy, variant: blendT < 0.5 ? a.variant ?? b.variant : b.variant ?? a.variant, hide: blendT < 0.5 ? a.hide : b.hide };
  };

  const byId = new Map(pack.layers.map((l) => [l.id, l]));
  const cache = new Map<string, M>();
  const world = (id: string): M => {
    const hit = cache.get(id);
    if (hit) return hit;
    const l = byId.get(id)!;
    const xf = xfOf(l);
    let m = local(l.pivot ?? [0, 0], xf.rot, xf.sx, xf.sy, xf.x, xf.y);
    if (l.look) m = mul([1, 0, 0, 1, lk[0] * l.look[0], lk[1] * l.look[1]], m);
    if (l.parent) m = mul(world(l.parent), m);
    cache.set(id, m);
    return m;
  };
  const fileOf = (l: Layer): string | undefined => {
    const xf = xfOf(l);
    if (xf.hide) return undefined;
    if (l.frames?.length) {
      const n = Math.floor(((poseClock < 0 ? 0 : f) * (l.fps ?? 12)) / fps);
      return l.frames[l.loop === false ? Math.min(n, l.frames.length - 1) : n % l.frames.length];
    }
    const v = expr[l.id] ?? xf.variant;
    if (l.variants) return l.variants[v ?? Object.keys(l.variants)[0]];
    return l.src;
  };
  const [cw, ch] = pack.canvas;
  const root = `translate(${x} ${y}) scale(${flip ? -scale : scale} ${scale}) translate(${-pack.anchor[0]} ${-pack.anchor[1]})`;
  const uid = `${pack.id}-${inst}`;

  // full-body frame-by-frame pose replaces the puppet
  if (pose?.sequence) {
    const s = pose.sequence;
    const n = Math.floor((poseClock * s.fps) / fps);
    const file = s.frames[s.loop ? n % s.frames.length : Math.min(n, s.frames.length - 1)];
    return (
      <svg style={{ position: "absolute", inset: 0, overflow: "visible" }} width="100%" height="100%">
        <g transform={root}><image href={packUrl(pack.id, file)} width={cw} height={ch} /></g>
      </svg>
    );
  }

  return (
    <svg style={{ position: "absolute", inset: 0, overflow: "visible" }} width="100%" height="100%">
      <defs>
        {pack.layers.filter((l) => pack.layers.some((o) => o.maskBy === l.id)).map((l) => {
          const file = fileOf(l);
          const m = world(l.id);
          return (
            <mask key={l.id} id={`${uid}-m-${l.id}`} maskUnits="userSpaceOnUse" x={-cw} y={-ch} width={cw * 3} height={ch * 3} style={{ maskType: "alpha" }}>
              {file && <image href={packUrl(pack.id, file)} width={cw} height={ch} transform={`matrix(${m.join(" ")})`} />}
            </mask>
          );
        })}
        {tint && (
          <filter id={`${uid}-tint`}>
            <feFlood floodColor={tint} result="c" />
            <feComposite in="c" in2="SourceAlpha" operator="in" result="t" />
            <feBlend in="SourceGraphic" in2="t" mode="screen" />
          </filter>
        )}
      </defs>
      <g transform={root} filter={tint ? `url(#${uid}-tint)` : undefined}>
        {pack.layers.filter((l) => !l.hidden).map((l) => {
          const file = fileOf(l);
          if (!file) return null;
          const m = world(l.id);
          return (
            <g key={l.id} mask={l.maskBy ? `url(#${uid}-m-${l.maskBy})` : undefined}>
              <image href={packUrl(pack.id, file)} width={cw} height={ch} transform={`matrix(${m.join(" ")})`} />
            </g>
          );
        })}
      </g>
    </svg>
  );
};

/** Preload helper: every file a pack can show (for <Img> warm-up or validation). */
export const packFiles = (p: Pack) => {
  const s = new Set<string>();
  for (const l of p.layers) {
    if (l.src) s.add(l.src);
    Object.values(l.variants ?? {}).forEach((v) => s.add(v));
    (l.frames ?? []).forEach((v) => s.add(v));
  }
  Object.values(p.poses).forEach((po) => po.sequence?.frames.forEach((v) => s.add(v)));
  return [...s];
};
export { Img };
