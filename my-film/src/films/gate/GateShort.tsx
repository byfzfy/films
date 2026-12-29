import { Audio } from "@remotion/media";
import { ThreeCanvas } from "@remotion/three";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { useLayoutEffect } from "react";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { AbsoluteFill, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { PostFX } from "../../three/PostFX";
import { smooth } from "../../three/rng";
import { GateWorld } from "./Scene";
import { CAPS, DROP, FLASH, FPS, TOTAL, VO, bodyZ, camAt, dawn, echoScale, echoX, emberX, stepCount } from "./timeline";

const { fontFamily } = loadFont();
export const GATE_FRAMES = TOTAL;
const W = 1080, H = 1920;
const TEXT: React.CSSProperties = { fontFamily, color: "#fffaf0", WebkitTextStroke: "10px #0d0a16", paintOrder: "stroke fill", textShadow: "0 8px 0 rgba(0,0,0,0.55)", letterSpacing: 2, textAlign: "center" };

const CamDriver: React.FC = () => {
  const f = useCurrentFrame();
  const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  const ex = emberX(f), ez = bodyZ(ex), kx = echoX(f), kz = bodyZ(kx);
  const c = camAt(f, ex, ez, kx, kz);
  useLayoutEffect(() => {
    camera.position.set(...c.pos); camera.up.set(0, 1, 0); camera.lookAt(new THREE.Vector3(...c.look));
    camera.fov = c.fov; camera.aspect = W / H; camera.near = 0.1; camera.far = 260; camera.updateProjectionMatrix();
  });
  return null;
};

const Post: React.FC = () => {
  const f = useCurrentFrame();
  const d = dawn(f);
  const surge = f >= DROP ? Math.exp(-(f - DROP) / 40) : 0;
  return <PostFX bloom={0.65 + 0.45 * surge + 0.3 * d} threshold={0.72} vignette={0.78 - 0.25 * d} grain={0.045} aberration={0.0012 + 0.006 * Math.exp(-Math.max(0, f - DROP) / 8) * (f >= DROP ? 1 : 0)} flash={FLASH(f) * 0.4} />;
};

const Caption: React.FC = () => {
  const f = useCurrentFrame();
  const cap = CAPS.find((c) => f >= c.f0 && f < c.f1);
  if (!cap) return null;
  const age = f - cap.f0;
  const pop = interpolate(age, [0, 3, 6], [0.7, 1.12, 1], { extrapolateRight: "clamp" });
  const fade = interpolate(f, [cap.f1 - 3, cap.f1], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  if (cap.echo) {
    return (
      <div style={{ position: "absolute", left: 60, top: 620 + 0, width: 560, ...TEXT, fontSize: 96, color: "#c8b2ff", WebkitTextStroke: "8px #1a0c3a", textShadow: "0 0 40px #8b5cff, 0 0 12px #8b5cff", transform: `scale(${pop})`, opacity: fade, textAlign: "left", transformOrigin: "left center" }}>
        {cap.text.join(" ").toLowerCase()}
      </div>
    );
  }
  return (
    <div style={{ position: "absolute", left: 40, right: 130, top: Math.round(H * 0.68), ...TEXT, fontSize: 124, transform: `scale(${pop})`, opacity: fade, lineHeight: 1.0 }}>
      {cap.text.map((t, i) => (<span key={i} style={{ color: cap.key[i] ? "#ffe14a" : "#fffaf0", marginRight: 22 }}>{t.toUpperCase()}</span>))}
    </div>
  );
};

const Hud: React.FC = () => {
  const f = useCurrentFrame();
  const n = stepCount(f);
  const lastChange = (() => { let k = f; while (k > 0 && stepCount(k - 1) === n) k--; return k; })();
  const pop = interpolate(f - lastChange, [0, 4, 9], [1.25, 0.95, 1], { extrapolateRight: "clamp" });
  const fade = interpolate(f, [0, 12, 1650, 1690], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 56, top: 150, opacity: fade, transform: `scale(${pop})`, transformOrigin: "left top" }}>
      <div style={{ ...TEXT, fontSize: 48, textAlign: "left", color: "#ffc860", WebkitTextStroke: "6px #0d0a16" }}>STEP</div>
      <div style={{ ...TEXT, fontSize: 118, textAlign: "left", marginTop: -14 }}>{String(n).padStart(4, "0")}</div>
    </div>
  );
};

const EndCard: React.FC = () => {
  const f = useCurrentFrame();
  const t = (f - 1700) / 14;
  if (f < 1700) return null;
  const s = interpolate(f, [1700, 1714, 1722], [0.6, 1.1, 1], { extrapolateRight: "clamp" });
  void t;
  const out = interpolate(f, [1785, 1799], [1, 0.0], { extrapolateLeft: "clamp" });
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", background: `rgba(7,6,14,${0.55 * smooth((f - 1700) / 14)})`, opacity: out > 0 ? 1 : 1 }}>
      <div style={{ ...TEXT, fontSize: 150, lineHeight: 1.02, transform: `scale(${s})`, padding: "0 60px", width: 900, marginTop: -150 }}>
        EVERY <span style={{ color: "#ffe14a" }}>FLAME</span><br />CASTS A<br /><span style={{ color: "#c8b2ff" }}>SHADOW.</span>
      </div>
    </AbsoluteFill>
  );
};

// ---- SFX (frame, file, volume). Footsteps are derived from the path.
export const SFX: { f: number; file: string; vol: number }[] = (() => {
  const s: { f: number; file: string; vol: number }[] = [];
  let last = Math.floor(emberX(0));
  for (let f = 1; f < 1500; f++) {
    if (f > 770 && f < 1040) { last = Math.floor(emberX(f)); continue; }
    const k = Math.floor(emberX(f));
    if (k !== last) { s.push({ f, file: "step", vol: f > 1052 ? 0.42 : 0.3 }); last = k; }
  }
  s.push(
    { f: 2, file: "rumble", vol: 0.5 }, { f: 177, file: "whoosh", vol: 0.4 }, { f: 279, file: "heartbeat", vol: 0.4 }, { f: 420, file: "whoosh", vol: 0.35 },
    { f: 530, file: "rumble", vol: 0.55 }, { f: 630, file: "whoosh", vol: 0.3 }, { f: 750, file: "lamp-click", vol: 0.6 }, { f: 790, file: "lamp-click", vol: 0.5 },
    { f: 850, file: "lamp-click", vol: 0.5 }, { f: 885, file: "heartbeat", vol: 0.6 }, { f: 930, file: "heartbeat", vol: 0.6 }, { f: 975, file: "heartbeat", vol: 0.7 }, { f: 1015, file: "heartbeat", vol: 0.8 },
    { f: 1030, file: "whoosh", vol: 0.6 }, { f: DROP - 2, file: "impact", vol: 1.0 }, { f: DROP, file: "sting", vol: 0.8 }, { f: DROP + 2, file: "zap", vol: 0.7 }, { f: DROP + 6, file: "grow", vol: 0.7 },
    { f: 1075, file: "whoosh", vol: 0.45 }, { f: 1130, file: "whoosh", vol: 0.45 }, { f: 1200, file: "whoosh", vol: 0.4 }, { f: 1250, file: "whoosh", vol: 0.4 }, { f: 1310, file: "whoosh", vol: 0.45 },
    { f: 1380, file: "whoosh", vol: 0.4 }, { f: 1330, file: "birds", vol: 0.18 }, { f: 1420, file: "ding", vol: 0.5 }, { f: 1488, file: "restore", vol: 0.6 }, { f: 1560, file: "wave", vol: 0.35 },
    { f: 1700, file: "thud", vol: 0.8 },
  );
  return s;
})();

const voiceActive = (f: number) => VO.some((v) => f >= v.f - 4 && f < v.f + 150 && CAPS.some((c) => c.f0 >= v.f && c.f0 < v.f + 150 && f >= c.f0 - 4 && f < c.f1 + 4));

export const GateShort: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "#07060e" }}>
      <ThreeCanvas width={W} height={H} shadows camera={{ fov: 40, position: [0, 3, 12], near: 0.1, far: 260 }} gl={{ antialias: true }}>
        <CamDriver />
        <GateWorld />
        <Post />
      </ThreeCanvas>
      <Hud />
      <Caption />
      <EndCard />
      <Audio src={staticFile("music/gate_favela_cut.wav")} volume={(fr) => (voiceActive(fr) ? (fr >= DROP ? 0.55 : 0.32) : fr >= DROP && fr < 1560 ? 0.9 : 0.6)} />
      {VO.map((v) => (<Sequence key={v.id} from={v.f} layout="none"><Audio src={staticFile(`voice/gate-${v.id}.wav`)} volume={v.echo ? 0.8 : 1.0} /></Sequence>))}
      {SFX.map((s, i) => (<Sequence key={i} from={s.f} layout="none"><Audio src={staticFile(`sfx/${s.file}.wav`)} volume={s.vol} /></Sequence>))}
      <div style={{ position: "absolute", inset: 0, pointerEvents: "none", background: `rgba(255,255,255,${FLASH(f) * 0.0})` }} />
    </AbsoluteFill>
  );
};
void FPS; void echoScale;
