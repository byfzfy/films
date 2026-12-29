import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { AbsoluteFill, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CHARS, INK, StickDefs, Stickman, Vec } from "./rig";
import { FACE_X, Frame, Prop, SCALE, around, clamp, ease, fistsOf, frameOf, hash, lerp, shoulderOf } from "./anim";
import { VO_EXTRA, BREAK_F, BUBBLES, DROP, END_CARD, HITS, LaneId, MAD_HAMMER, MAD_KO, MOT_QUIT, OBS_FALL, ORDER, STATUS, TOTAL, wallProgress } from "./timeline";

const { fontFamily } = loadFont();
/** false = delivery without music (ChatGPT adds the phonk) */
export const WALL_MUSIC = false;
export const WALL_FPS = 60;
export const WALL_FRAMES = TOTAL * 2;
const W = 1080, H = 1920;
const ROW0 = 300, PITCH = 372, G = 345, WALLX = 690;
const TXT: React.CSSProperties = { fontFamily, color: "#fffaf0", WebkitTextStroke: "9px #0d0a16", paintOrder: "stroke fill", textShadow: "0 7px 0 rgba(0,0,0,.55)", textAlign: "center", letterSpacing: 2 };

const crackSegs = (id: LaneId) => {
  const segs: { a: Vec; b: Vec; at: number }[] = [];
  const cx = WALLX + 10, cy = G - 185;
  for (let i = 0; i < 26; i++) {
    const ang = hash(i * 3 + id.length) * Math.PI * 2;
    let p: Vec = [cx, cy];
    const n = 3 + Math.floor(hash(i + 9) * 3);
    for (let j = 0; j < n; j++) {
      const l = 18 + hash(i * 7 + j) * 26;
      const a2 = ang + (hash(i * 5 + j * 11) - 0.5) * 1.1;
      const q: Vec = [clamp(p[0] + Math.cos(a2) * l * 0.55, WALLX - 16, WALLX + 70), clamp(p[1] + Math.sin(a2) * l * 1.3, G - 250, G)];
      segs.push({ a: p, b: q, at: (i + j * 0.5) / 26 * 0.9 });
      p = q;
    }
  }
  return segs;
};
const CRACKS: Record<LaneId, ReturnType<typeof crackSegs>> = { mot: crackSegs("mot"), mad: crackSegs("mad"), obs: crackSegs("obs"), dis: crackSegs("dis") };

const Wall: React.FC<{ id: LaneId; f: number }> = ({ id, f }) => {
  const p = wallProgress(id, f);
  const broken = id === "dis" && f >= BREAK_F;
  const col = CHARS[id].main;
  const rows = 9, bw = 44, bh = 28;
  if (broken) return null;
  const hit = HITS[id].find((h) => f >= h.f && f - h.f < 6);
  const shake = hit ? Math.sin((f - hit.f) * 3) * 3 * (1 - (f - hit.f) / 6) : 0;
  return (
    <g transform={`translate(${shake} 0)`}>
      <rect x={WALLX - 18} y={G - rows * bh} width={92} height={rows * bh} fill="#2a2433" stroke={INK} strokeWidth={6} rx={4} />
      {Array.from({ length: rows }, (_, r) => Array.from({ length: 3 }, (_, c) => {
        const off = r % 2 ? -bw / 2 : 0;
        return <rect key={`${r}-${c}`} x={WALLX - 18 + c * bw + off + 2} y={G - (r + 1) * bh + 2} width={bw - 4} height={bh - 4} fill={`hsl(${275 - r * 3}, 22%, ${19 + hash(r * 3 + c) * 8}%)`} stroke="#0d0a16" strokeWidth={3} opacity={0.98} />;
      }))}
      <rect x={WALLX - 18} y={G - rows * bh} width={6} height={rows * bh} fill="rgba(255,255,255,.12)" />
      {CRACKS[id].filter((s) => s.at <= p).map((s, i) => (
        <path key={i} d={`M ${s.a[0]} ${s.a[1]} L ${s.b[0]} ${s.b[1]}`} stroke={col} strokeWidth={3.4} strokeLinecap="round" style={{ filter: `drop-shadow(0 0 6px ${col})` }} />
      ))}
    </g>
  );
};

const Debris: React.FC<{ f: number }> = ({ f }) => {
  const a = f - BREAK_F;
  if (a < 0 || a > 70) return null;
  return (
    <g>
      {Array.from({ length: 34 }, (_, i) => {
        const ang = -Math.PI / 2 + (hash(i) - 0.5) * 2.6;
        const sp = 7 + hash(i + 50) * 14;
        const x = WALLX + 20 + Math.cos(ang) * sp * a + (hash(i + 3) - 0.5) * 30;
        const y = G - 110 + Math.sin(ang) * sp * a + 0.55 * a * a;
        return <rect key={i} x={x} y={y} width={20 + hash(i + 9) * 18} height={14 + hash(i + 4) * 10} fill="#3a3046" stroke={INK} strokeWidth={4} transform={`rotate(${a * (hash(i + 7) - 0.5) * 30} ${x} ${y})`} opacity={1 - a / 80} />;
      })}
    </g>
  );
};

const Treasure: React.FC<{ id: LaneId; f: number }> = ({ id, f }) => {
  const open = id === "dis" && f >= BREAK_F;
  const k = open ? clamp((f - BREAK_F) / 20, 0, 1) : 0;
  return (
    <g>
      <ellipse cx={920} cy={G - 40} rx={200} ry={120} fill="#ffc117" opacity={0.05 + 0.5 * k} style={{ mixBlendMode: "screen" }} />
      {Array.from({ length: 16 }, (_, i) => (
        <ellipse key={i} cx={810 + hash(i) * 220} cy={G - 6 - hash(i + 20) * 58 + (i % 3) * 4} rx={26} ry={13} fill={open ? "#ffd84a" : "#4a3a1a"} stroke={INK} strokeWidth={4} />
      ))}
      <path d={`M 810 ${G} Q 920 ${G - 120} 1030 ${G} Z`} fill={open ? "#ffc117" : "#33280f"} stroke={INK} strokeWidth={5} />
      {open && Array.from({ length: 14 }, (_, i) => { const t = (f - BREAK_F + i * 4) % 50; return <circle key={i} cx={760 + hash(i + 5) * 300} cy={G - 40 - t * 6} r={5} fill="#fff6c0" opacity={1 - t / 50} />; })}
    </g>
  );
};

const PropView: React.FC<{ p: Prop; color: string; light: string; broken?: boolean }> = ({ p, color, light, broken }) => {
  const [a, b] = [p.a, p.b];
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const L = Math.hypot(dx, dy) || 1;
  const nx = -dy / L, ny = dx / L, ux = dx / L, uy = dy / L;
  const w = 30;
  const head = p.kind === "pick" && !broken;
  return (
    <g>
      <path d={`M ${a[0]} ${a[1]} L ${b[0]} ${b[1]}`} stroke={INK} strokeWidth={15} strokeLinecap="round" />
      <path d={`M ${a[0]} ${a[1]} L ${b[0]} ${b[1]}`} stroke="#c79a5e" strokeWidth={8} strokeLinecap="round" />
      <path d={`M ${a[0] + nx * 2} ${a[1] + ny * 2} L ${b[0] + nx * 2} ${b[1] + ny * 2}`} stroke="#f1d29a" strokeWidth={2} strokeLinecap="round" opacity={0.7} />
      {head && (
        <g>
          <path d={`M ${b[0] + nx * w - ux * 4} ${b[1] + ny * w - uy * 4} Q ${b[0] + ux * 16} ${b[1] + uy * 16} ${b[0] - nx * w - ux * 12} ${b[1] - ny * w - uy * 12}`} stroke={INK} strokeWidth={15} fill="none" strokeLinecap="round" />
          <path d={`M ${b[0] + nx * w - ux * 4} ${b[1] + ny * w - uy * 4} Q ${b[0] + ux * 16} ${b[1] + uy * 16} ${b[0] - nx * w - ux * 12} ${b[1] - ny * w - uy * 12}`} stroke={light} strokeWidth={7} fill="none" strokeLinecap="round" />
          <circle cx={b[0]} cy={b[1]} r={8} fill={color} stroke={INK} strokeWidth={4} />
        </g>
      )}
    </g>
  );
};

/** pickaxe head that snaps off Madness's pickaxe and flies away */
const FlyingHead: React.FC<{ f: number; light: string }> = ({ f, light }) => {
  const s = f - MAD_HAMMER;
  if (s < 0) return null;
  const k = clamp(s / 34, 0, 1);
  const x = lerp(FACE_X - 10, 300, k), y = lerp(150, 322, k) - Math.sin(k * Math.PI) * 190;
  const rot = s < 34 ? s * 28 : 34 * 28;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot})`}>
      <path d="M -30 6 Q 0 -14 30 6" stroke={INK} strokeWidth={15} fill="none" strokeLinecap="round" />
      <path d="M -30 6 Q 0 -14 30 6" stroke={light} strokeWidth={7} fill="none" strokeLinecap="round" />
    </g>
  );
};

const Chips: React.FC<{ id: LaneId; f: number; color: string }> = ({ id, f, color }) => (
  <g>
    {HITS[id].filter((h) => f >= h.f && f - h.f < 22).map((h, hi) => {
      const age = f - h.f;
      const n = h.tool === "fist" ? 4 : 8;
      const y0 = h.tool === "fist" ? G - 1.2 * (150 - (hash(HITS[id].indexOf(h) * 7.7) - 0.5) * 36) : G - 188;
      return Array.from({ length: n }, (_, i) => {
        const seed = h.f * 13 + i;
        const ang = Math.PI + (hash(seed) - 0.5) * 1.9;
        const sp = 4 + hash(seed + 1) * 7;
        const x = FACE_X + Math.cos(ang) * sp * age;
        const y = y0 + Math.sin(ang) * sp * age * 0.8 + 0.32 * age * age;
        const sz = 5 + hash(seed + 2) * 8;
        return <rect key={`${hi}-${i}`} x={x - sz / 2} y={y - sz / 2} width={sz} height={sz * 0.8} fill={i % 3 === 0 ? color : "#5b4d6e"} stroke={INK} strokeWidth={2.5} transform={`rotate(${age * 24 * (hash(seed + 3) - 0.5)} ${x} ${y})`} opacity={1 - age / 22} />;
      });
    })}
  </g>
);

const Impact: React.FC<{ id: LaneId; f: number; color: string }> = ({ id, f, color }) => {
  const h = HITS[id].find((q) => f >= q.f && f - q.f < 8);
  if (!h) return null;
  const age = f - h.f, k = 1 - age / 8;
  const fist = h.tool === "fist";
  const cx = fist ? FACE_X + 14 : FACE_X - 2, cy = fist ? G - 1.2 * (150 - (hash(HITS[id].indexOf(h) * 7.7) - 0.5) * 36) : G - 188;
  const r = (fist ? 20 : 38) + age * (fist ? 5 : 7);
  const pts = Array.from({ length: 16 }, (_, i) => { const a = (i / 16) * Math.PI * 2; const rr = i % 2 ? r * 0.45 : r; return `${cx + Math.cos(a) * rr},${cy + Math.sin(a) * rr}`; }).join(" ");
  return (
    <g opacity={k}>
      <polygon points={pts} fill={fist ? "#fffaf0" : color} stroke={INK} strokeWidth={4} opacity={0.9} />
      {Array.from({ length: 8 }, (_, i) => { const a = Math.PI * 0.5 + (i / 7) * Math.PI; const l1 = r + 6, l2 = r + 26 + age * 4; return <path key={i} d={`M ${cx + Math.cos(a) * l1} ${cy + Math.sin(a) * l1} L ${cx + Math.cos(a) * l2} ${cy + Math.sin(a) * l2}`} stroke="#fffaf0" strokeWidth={4} strokeLinecap="round" />; })}
      {fist && age < 5 && <text x={cx + 30} y={cy - 46} fontFamily={fontFamily} fontSize={44} fill="#fffaf0" stroke={INK} strokeWidth={8} paintOrder="stroke" transform={`rotate(-10 ${cx + 30} ${cy - 46})`}>{["POW", "BAM", "WHAM", "SMASH"][HITS[id].indexOf(h) % 4]}</text>}
    </g>
  );
};

const Dust: React.FC<{ at: Vec | null; f: number; seed: number }> = ({ at, f, seed }) => {
  if (!at) return null;
  return <g>{Array.from({ length: 7 }, (_, i) => { const t = (f * 0.7 + i * 3) % 18; const x = at[0] + (hash(seed + i) - 0.5) * 120 + (i % 2 ? 1 : -1) * t * 3; return <circle key={i} cx={x} cy={at[1] - t * 1.6} r={8 + t * 1.2} fill="#9b8fb0" opacity={0.25 * (1 - t / 18)} />; })}</g>;
};

const Stars: React.FC<{ head: Vec; f: number }> = ({ head, f }) => (
  <g>{Array.from({ length: 3 }, (_, i) => { const a = f * 0.18 + (i * Math.PI * 2) / 3; const x = head[0] + Math.cos(a) * 46, y = head[1] - 42 + Math.sin(a) * 12; return <polygon key={i} points={Array.from({ length: 10 }, (_, k) => { const aa = (k / 10) * Math.PI * 2 - Math.PI / 2; const rr = k % 2 ? 5 : 12; return `${x + Math.cos(aa) * rr},${y + Math.sin(aa) * rr}`; }).join(" ")} fill="#ffe14a" stroke={INK} strokeWidth={3} />; })}</g>
);

const Sweat: React.FC<{ head: Vec; f: number; amt: number }> = ({ head, f, amt }) => {
  if (amt <= 0.05) return null;
  return <g>{Array.from({ length: 2 }, (_, i) => { const t = (f * 0.9 + i * 11) % 22; return <path key={i} d={`M ${head[0] - 30 - i * 8} ${head[1] - 18 + t * 2.2} q -7 10 0 14 q 7 -4 0 -14 Z`} fill="#bfe6ff" stroke={INK} strokeWidth={2.5} opacity={amt * (1 - t / 22)} />; })}</g>;
};

const headOf = (fr: Frame): Vec => { const sh = shoulderOf(fr.pose.hip, fr.pose.lean); const ht = fr.pose.lean + (fr.pose.tilt ?? 0); return [sh[0] + Math.sin(fr.pose.lean) * 6 + Math.sin(ht) * 36, sh[1] - Math.cos(fr.pose.lean) * 6 - Math.cos(ht) * 36]; };

const Lane: React.FC<{ id: LaneId; i: number; f: number }> = ({ id, i, f }) => {
  const ch = CHARS[id];
  const fr = frameOf(id, f);
  const y = ROW0 + i * PITCH;
  const a = around(id, f);
  const hitK = a.prev && a.since < 8 ? 1 - a.since / 8 : 0;
  const jolt = hitK * (a.prev?.tool === "fist" ? 2.5 : id === "dis" && f > DROP ? 7 : 4) * Math.sin(f * 2.7);
  const bub = BUBBLES.find((b) => b.id === id && f >= b.f0 && f < b.f1);
  const st = STATUS.find((s) => s.id === id && f >= s.f);
  const pr = wallProgress(id, f);
  const done = id === "dis" && f >= BREAK_F;
  const head = headOf(fr);
  const pivot = `translate(${FACE_X} ${G}) scale(${SCALE}) translate(${-FACE_X} ${-G})`;
  const sc = (v: Vec): Vec => [FACE_X + (v[0] - FACE_X) * SCALE, G + (v[1] - G) * SCALE];
  // swing smear: tool head positions over the last frames
  const trail = fr.trail ? [1.5, 1, 0.5].map((d) => frameOf(id, f - d).props.find((p) => p.kind === "pick")?.b).filter(Boolean) as Vec[] : [];
  const toolHead = fr.props.find((p) => p.kind === "pick")?.b;
  return (
    <g transform={`translate(${jolt} ${y})`}>
      <clipPath id={`clip-${id}`}><rect x={-20} y={0} width={W + 40} height={PITCH - 6} /></clipPath>
      <g clipPath={`url(#clip-${id})`}>
        <rect x={-20} y={0} width={W + 40} height={PITCH - 6} fill="url(#lane)" />
        <ellipse cx={FACE_X - 200} cy={G - 120} rx={320} ry={160} fill={ch.glow} opacity={0.07 * fr.glow} style={{ mixBlendMode: "screen" }} />
        <rect x={-20} y={G + 2} width={W + 40} height={PITCH - 6 - G - 2} fill="#0a0814" />
        <path d={`M 0 ${G + 2} L ${W} ${G + 2}`} stroke={ch.main} strokeWidth={3} opacity={0.55} style={{ filter: `drop-shadow(0 0 6px ${ch.main})` }} />
        <Treasure id={id} f={f} />
        <Wall id={id} f={f} />
        <ellipse cx={sc(fr.pose.hip)[0]} cy={G + 4} rx={70} ry={9} fill="#000" opacity={0.45} />
        <g transform={pivot}>
          {trail.length > 1 && toolHead && <path d={`M ${[...trail, toolHead].map((q) => `${q[0]} ${q[1]}`).join(" L ")}`} stroke={ch.light} strokeWidth={20} strokeLinecap="round" fill="none" opacity={0.35} />}
          {fr.props.filter((p) => p.kind !== "pick" || !fr.pose).map((p, k) => p.kind === "handle" ? <PropView key={k} p={p} color={ch.main} light={ch.light} broken /> : null)}
          {fr.props.filter((p) => p.kind === "pick" && (id !== "dis" || f < BREAK_F + 6) && (id === "mot" ? f >= MOT_QUIT : id === "obs" ? f >= OBS_FALL : false)).map((p, k) => <PropView key={`g${k}`} p={p} color={ch.main} light={ch.light} />)}
          <Stickman id={id} pose={fr.pose} frame={f} glow={fr.glow * (1 + hitK * 0.7)} />
          {fr.props.filter((p) => p.kind === "pick" && !(id === "mot" && f >= MOT_QUIT) && !(id === "obs" && f >= OBS_FALL)).map((p, k) => <PropView key={`p${k}`} p={p} color={ch.main} light={ch.light} />)}
          {fr.fists && fistsOf(fr.pose).map((q, k) => <g key={`f${k}`}><circle cx={q[0]} cy={q[1]} r={19} fill={INK} /><circle cx={q[0]} cy={q[1]} r={13} fill={k === 0 ? ch.dark : ch.main} /><path d={`M ${q[0] - 5} ${q[1] - 6} l 8 0`} stroke={ch.light} strokeWidth={3} strokeLinecap="round" /></g>)}
          {id === "mad" && <FlyingHead f={f} light={ch.light} />}
          {fr.stars > 0 && <Stars head={head} f={f} />}
          <Sweat head={head} f={f} amt={fr.sweat} />
          <Dust at={fr.dust} f={f} seed={i * 31} />
        </g>
        <Chips id={id} f={f} color={ch.main} />
        <Impact id={id} f={f} color={ch.main} />
        {id === "dis" && <Debris f={f} />}
      </g>
      <text x={34} y={58} fontFamily={fontFamily} fontSize={46} fill={ch.main} stroke={INK} strokeWidth={9} paintOrder="stroke" letterSpacing={2} style={{ filter: `drop-shadow(0 0 10px ${ch.main})` }}>● {ch.name}</text>
      <rect x={36} y={74} width={260} height={12} rx={6} fill="#14101f" stroke={INK} strokeWidth={3} />
      <rect x={38} y={76} width={Math.max(0, 256 * (done ? 1 : pr))} height={8} rx={4} fill={ch.main} />
      {st && <g transform={`translate(${W - 140} 56) scale(${0.6 + 0.4 * ease((f - st.f) / 6)})`} opacity={clamp((f - st.f) / 4, 0, 1)}><text textAnchor="end" fontFamily={fontFamily} fontSize={42} fill={st.c} stroke={INK} strokeWidth={9} paintOrder="stroke" letterSpacing={2}>{st.t}</text></g>}
      {bub && <Bubble x={Math.max((bub.t.length * 23 + 44) / 2 + 16, sc(head)[0] - 90 - (bub.t.length * 23 + 44) / 2)} y={clamp(sc(head)[1] - 10, 140, 250)} text={bub.t} color={ch.main} age={f - bub.f0} />}
    </g>
  );
};

const Bubble: React.FC<{ x: number; y: number; text: string; color: string; age: number }> = ({ x, y, text, color, age }) => {
  const s = clamp(age / 5, 0, 1);
  const sc = 0.6 + 0.4 * (1 + Math.sin(s * Math.PI * 0.5)) / 1 * 0.5 + (s >= 1 ? 0 : 0);
  void sc;
  const w = text.length * 23 + 44;
  return (
    <g transform={`translate(${x} ${y}) scale(${0.75 + 0.25 * ease(s)})`} opacity={s}>
      <rect x={-w / 2} y={-40} width={w} height={62} rx={16} fill="#fffaf0" stroke={INK} strokeWidth={5} />
      <path d={`M -10 20 L 0 38 L 12 20 Z`} fill="#fffaf0" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <rect x={-w / 2 + 3} y={14} width={w - 6} height={4} fill="#fffaf0" />
      <text textAnchor="middle" y={8} fontFamily={fontFamily} fontSize={40} fill={color} stroke="#0d0a16" strokeWidth={0.5} letterSpacing={1}>{text}</text>
    </g>
  );
};

const Header: React.FC<{ f: number }> = ({ f }) => (
  <div style={{ position: "absolute", left: 0, right: 0, top: 70, ...TXT, fontSize: 100, lineHeight: 1.0, opacity: interpolate(f, [0, 6, END_CARD - 20, END_CARD], [0.4, 1, 1, 0], { extrapolateRight: "clamp", extrapolateLeft: "clamp" }) }}>
    WHO BREAKS THROUGH<br /><span style={{ color: "#ffe14a" }}>THE WALL?</span>
  </div>
);

const PowerCard: React.FC<{ f: number }> = ({ f }) => {
  const a = f - DROP;
  if (a < 0 || a > 40) return null;
  const s = interpolate(a, [0, 5, 10], [0.5, 1.12, 1], { extrapolateRight: "clamp" });
  const o = interpolate(a, [0, 2, 32, 40], [0, 1, 1, 0]);
  return (
    <AbsoluteFill style={{ background: "#03020a", opacity: o * 0.94, justifyContent: "center", alignItems: "center" }}>
      <div style={{ ...TXT, transform: `scale(${s})`, fontSize: 150, color: "#9cc2ff", WebkitTextStroke: "0px", textShadow: "0 0 60px #317bff, 0 0 20px #317bff, 0 0 4px #fff" }}>DISCIPLINE</div>
      <div style={{ ...TXT, transform: `scale(${s})`, fontSize: 84, marginTop: 10, color: "#fffaf0", WebkitTextStroke: "0px", textShadow: "0 0 30px #317bff" }}>ONE MORE HIT</div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{ f: number }> = ({ f }) => {
  if (f < END_CARD) return null;
  const a = f - END_CARD;
  const o = interpolate(a, [0, 10], [0, 1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: `rgba(5,4,12,${0.72 * o})`, justifyContent: "center", alignItems: "center", opacity: o }}>
      <div style={{ ...TXT, fontSize: 130, lineHeight: 1.05, transform: `scale(${interpolate(a, [0, 8, 14], [0.7, 1.08, 1], { extrapolateRight: "clamp" })})` }}>WHICH ONE<br /><span style={{ color: "#ffe14a" }}>ARE YOU?</span></div>
      <div style={{ display: "flex", gap: 22, marginTop: 40, flexWrap: "wrap", justifyContent: "center", width: 900 }}>
        {ORDER.map((id) => <div key={id} style={{ ...TXT, fontSize: 52, color: CHARS[id].main, WebkitTextStroke: "7px #0d0a16", textShadow: `0 0 24px ${CHARS[id].main}` }}>{CHARS[id].name}</div>)}
      </div>
    </AbsoluteFill>
  );
};

// ---- sfx ----------------------------------------------------------------------------------
export const SFX: { f: number; file: string; vol: number }[] = (() => {
  const s: { f: number; file: string; vol: number }[] = [];
  HITS.dis.forEach((h) => s.push({ f: h.f, file: "thud", vol: h.f > DROP ? 0.6 : 0.34 }));
  HITS.obs.filter((_, i) => i % 4 === 0).forEach((h) => s.push({ f: h.f, file: "tick", vol: 0.25 }));
  HITS.mad.filter((h, i) => h.tool === "fist" && i % 2 === 0).forEach((h) => s.push({ f: h.f, file: "thud", vol: 0.22 }));
  s.push({ f: MOT_QUIT, file: "pop", vol: 0.6 }, { f: MAD_HAMMER, file: "crack", vol: 0.8 }, { f: MAD_KO, file: "impact", vol: 0.8 }, { f: OBS_FALL, file: "thud", vol: 0.9 },
    { f: DROP - 2, file: "impact", vol: 1 }, { f: DROP, file: "sting", vol: 0.7 }, { f: BREAK_F, file: "shatter", vol: 1 }, { f: BREAK_F + 2, file: "ding", vol: 0.6 }, { f: BREAK_F + 8, file: "cheer", vol: 0.5 }, { f: END_CARD, file: "swipe", vol: 0.5 }, { f: 2, file: "whoosh", vol: 0.4 });
  return s;
})();
const VOICES = [...BUBBLES.filter((b) => b.v).map((b) => ({ f: b.f0 + 4, v: b.v as string })), ...VO_EXTRA];
const voiceOn = (fr: number) => VOICES.some((v) => fr >= v.f - 3 && fr < v.f + 45);

export const WallShort: React.FC = () => {
  const f = useCurrentFrame() / 2;
  const shake = (f >= BREAK_F && f < BREAK_F + 12 ? 14 * Math.exp(-(f - BREAK_F) / 4) : 0) + (f >= DROP && f < DROP + 10 ? 8 * Math.exp(-(f - DROP) / 4) : 0);
  const sx = Math.sin(f * 7.3) * shake, sy = Math.cos(f * 9.1) * shake;
  const flash0 = 0;
  void flash0;
  const flash = f >= BREAK_F && f < BREAK_F + 5 ? 0.7 * (1 - (f - BREAK_F) / 5) : 0;
  return (
    <AbsoluteFill style={{ background: "#05040c" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `translate(${sx}px ${sy}px)` }}>
        <defs>
          <StickDefs />
          {(Object.keys(CHARS) as (keyof typeof CHARS)[]).map((id) => (
            <radialGradient key={id} id={`glow-${id}`}><stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.55} /><stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} /></radialGradient>
          ))}
          <linearGradient id="lane" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#0b0916" /><stop offset="100%" stopColor="#161226" /></linearGradient>
          <radialGradient id="vig" cx="0.5" cy="0.5" r="0.75"><stop offset="60%" stopColor="#000" stopOpacity={0} /><stop offset="100%" stopColor="#000" stopOpacity={0.7} /></radialGradient>
        </defs>
        <rect width={W} height={H} fill="#05040c" />
        {ORDER.map((id, i) => <Lane key={id} id={id} i={i} f={f} />)}
        {ORDER.slice(0, 3).map((_, i) => <rect key={i} x={0} y={ROW0 + (i + 1) * PITCH - 6} width={W} height={6} fill="#000" />)}
        <rect width={W} height={H} fill="url(#vig)" />
      </svg>
      <Header f={f} />
      <PowerCard f={f} />
      <EndCard f={f} />
      <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: flash }} />
      {WALL_MUSIC && <Audio src={staticFile("music/gate_favela_cut.wav")} volume={(q) => { const fr = q / 2; const base = fr >= DROP ? 0.95 : 0.8; const duck = voiceOn(fr) ? 0.3 : 1; return (fr >= TOTAL - 45 ? Math.max(0, (TOTAL - fr) / 45) : 1) * base * duck; }} />}
      {VOICES.map((v, i) => (<Sequence key={`v${i}`} from={Math.round(v.f * 2)} layout="none"><Audio src={staticFile(`voice/wall-${v.v}.wav`)} volume={1} /></Sequence>))}
      {SFX.map((s, i) => (<Sequence key={i} from={Math.round(s.f * 2)} layout="none"><Audio src={staticFile(`sfx/${s.file}.wav`)} volume={s.vol} /></Sequence>))}
    </AbsoluteFill>
  );
};

