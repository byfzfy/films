import { useMemo } from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame } from "remotion";
import { Blocky, CAST, idlePose } from "../lib/Blocky";
import { GRADES } from "../lib/MCPost";
import { Stage, Sky, buildValley } from "../lib/stage";
import { Voxels } from "../lib/Voxels";
import { Torch, Smoke } from "../lib/fx3d";
import { Captions, KingdomMap, Letterbox, Transition, VoxelTitle, type Word } from "../lib/overlay";
import { CueList, MusicBed, type Cue } from "../lib/sound";
import { craneUp, orbitReveal } from "../lib/cameras";
import capsK from "../captions/ex4-n-kingdom.json";

/**
 * EXERCISE D: army reveal (20 s). Hide the scale, then show it: low behind the ridge (sky + hero silhouette),
 * horn, crane up over the ridge to rows of soldiers, the fortress behind. Then a 3D map places the kingdom,
 * then the title lands in iron blocks on a drum hit.
 */
export const EX4_FRAMES = 600;
const S = { s1: 0, s2: 330, s3: 470 };
const VAL = buildValley();
// raise a crest so the low camera cannot see the army before the crane (hide the scale, then reveal it)
for (let x = -60; x <= 60; x++) for (const z of [-4, -5]) { const t = VAL.top(x, z); VAL.box(x, t, z, x, t + 1, z, "grass"); }
const RIDGE_Y = VAL.top(0, -2);

const Army: React.FC<{ f: number }> = ({ f }) => {
  const units = useMemo(() => {
    const out: { x: number; z: number; y: number; banner: boolean }[] = [];
    for (let r = 0; r < 6; r++) for (let c = 0; c < 14; c++) {
      const x = (c - 6.5) * 2.2, z = -30 - r * 3.2;
      out.push({ x, z, y: VAL.top(x, z), banner: c % 4 === 1 && r % 2 === 0 });
    }
    return out;
  }, []);
  return (
    <group>
      {units.map((u, i) => (
        <group key={i}>
          <Blocky look={CAST.soldier} pose={{ ...idlePose(f, i * 0.37), armR: 0.15 }} position={[u.x, u.y, u.z]} rotY={0} castShadow={false} />
          {u.banner && (
            <group position={[u.x + 0.55, u.y, u.z]}>
              <mesh position={[0, 2.2, 0]}><boxGeometry args={[0.1, 4.4, 0.1]} /><meshStandardMaterial color="#3a2a1a" /></mesh>
              <mesh position={[0, 3.6, 0.3 + Math.sin(f / 12 + i) * 0.05]} rotation={[0, Math.sin(f / 15 + i) * 0.2, 0]}><boxGeometry args={[1.1, 1.6, 0.06]} /><meshStandardMaterial color="#8a1a1a" emissive="#5a0a0a" emissiveIntensity={0.4} /></mesh>
            </group>
          )}
        </group>
      ))}
    </group>
  );
};

const Valley: React.FC<{ keys: ReturnType<typeof craneUp>; f: number; heroUp: number }> = ({ keys, f, heroUp }) => (
  <Stage keys={keys} bg="#0b0d1a" fog={["#2a2238", 30, 140]} grade={GRADES.war} post={{ bloom: 0.9, grain: 0.05, vignette: 0.7 }}>
    <Sky top="#0c1430" horizon="#d0703a" bottom="#1a1010" sunDir={[0.3, 0.04, -1]} sunColor="#ff9a50" sunSize={0.02} stars={0.4} />
    <hemisphereLight args={["#4a5a9a", "#201410", 0.55]} />
    <directionalLight position={[30, 14, -90]} intensity={1.4} color="#ffa060" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-60} shadow-camera-right={60} shadow-camera-top={60} shadow-camera-bottom={-60} shadow-camera-far={250} />
    <Voxels world={VAL} />
    <Army f={f} />
    {[-30, -15, 15, 30].map((x, i) => <Torch key={i} at={[x, VAL.top(x, -26) + 0.3, -26]} seed={i} intensity={60} dist={18} />)}
    {[-40, 0, 40].map((x, i) => <Smoke key={i} at={[x, 14, -83]} startFrame={-200} count={30} life={240} spread={2} rise={10} color="#2a2228" seed={i + 5} size={2} />)}
    <Blocky look={CAST.hero} pose={{ crouch: 2.0 - heroUp * 1.5, lean: 0.9 - heroUp * 0.6, armL: 1.2, armR: 1.0, legL: 0.6, legR: 0.3 }} position={[0.6, RIDGE_Y, -1.5 - heroUp * 1.2]} rotY={Math.PI} />
  </Stage>
);

const Shot1: React.FC = () => {
  const f = useCurrentFrame();
  const keys = [
    { f: 0, pos: [1.4, RIDGE_Y + 0.4, 3.6] as [number, number, number], look: [0.2, RIDGE_Y + 2.4, -8] as [number, number, number], fov: 42 },
    ...craneUp([1.4, RIDGE_Y + 0.4, 3.6], [0.2, RIDGE_Y + 2.4, -8], [0, -1, -42], 11, 150, 330, 42, 36),
  ];
  return <Valley keys={keys} f={f} heroUp={interpolate(f, [20, 110], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })} />;
};

const Shot2: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Stage keys={orbitReveal([0, 2, 0], 30, 24, -0.6, 0.35, 0, 140, 38, 6)} bg="#07080f" grade={GRADES.war} post={{ bloom: 0.8, vignette: 0.75, grain: 0.04 }}>
      <Sky top="#05070f" horizon="#1a1830" />
      <hemisphereLight args={["#8090c0", "#201810", 0.8]} />
      <directionalLight position={[20, 30, 10]} intensity={1.6} color="#ffe0b0" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-20} shadow-camera-right={20} shadow-camera-top={20} shadow-camera-bottom={-20} />
      <KingdomMap progress={interpolate(f, [10, 110], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })}
        kingdoms={[{ name: "Iron Kingdom", color: "#e03a3a", at: [-7, -6] }, { name: "Ember Reach", color: "#f0a030", at: [8, 5] }, { name: "Frost Hollow", color: "#60b0ff", at: [-6, 8] }]}
        route={[[-7, -6], [-2, -1], [3, 2], [8, 5]]} />
    </Stage>
  );
};

const Shot3: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Stage keys={[{ f: 0, pos: [0, 4.5, 36], look: [0, 3.5, 0], fov: 34 }, { f: 130, pos: [0, 4.2, 30], look: [0, 3.5, 0], fov: 34 }]} bg="#060508" grade={GRADES.war}
      post={{ bloom: 1.1, threshold: 0.7, vignette: 0.8, grain: 0.05, flash: f >= 33 && f < 37 ? (37 - f) / 4 * 0.6 : 0 }}>
      <hemisphereLight args={["#9aa0c0", "#100808", 0.6]} />
      <directionalLight position={[-10, 20, 30]} intensity={2.2} color="#ffe2c0" />
      <pointLight position={[0, 4, 8]} intensity={interpolate(f, [33, 60], [400, 60], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })} color="#ff6a3a" distance={40} />
      <VoxelTitle text="IRON KINGDOM" kind="iron" startFrame={0} stagger={2} position={[0, 1.5, 0]} scale={0.42} />
      <Smoke at={[0, 0.5, -2]} startFrame={33} count={22} life={80} spread={12} rise={2.5} color="#2a2228" size={0.9} />
    </Stage>
  );
};

export const ex4Cues = (): { sfx: Cue[]; voice: Cue[] } => ({
  voice: [{ f: 252, file: "ex4-n-kingdom", dir: "voice", vol: 0.95, dur: 98 }],
  sfx: [
    { f: 118, file: "horn", vol: 0.8 }, { f: 300, file: "horn", vol: 0.5 },
    { f: S.s2 - 6, file: "whoosh", vol: 0.6 }, { f: S.s3 - 6, file: "riser", vol: 0.5, dur: 6 },
    { f: S.s3 + 33, file: "impact", vol: 1.0 }, { f: S.s3 + 33, file: "drum", vol: 0.9 },
  ],
});

export const Ex4Army: React.FC = () => {
  const { sfx, voice } = ex4Cues();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Sequence from={S.s1} durationInFrames={S.s2 - S.s1}><Shot1 /></Sequence>
      <Sequence from={S.s2} durationInFrames={S.s3 - S.s2}><Shot2 /></Sequence>
      <Sequence from={S.s3} durationInFrames={EX4_FRAMES - S.s3}><Shot3 /></Sequence>
      <Transition kind="blockwipe" at={S.s2} dur={16} />
      <Transition kind="flash" at={S.s3} />
      <Captions words={capsK as Word[]} offset={252} group={4} />
      <Letterbox />
      <CueList cues={[...sfx, ...voice]} />
      <MusicBed file="battle" from={140} dur={EX4_FRAMES - 140} vol={0.6} voice={voice} duckDb={9} fadeIn={30} fadeOut={40} />
    </AbsoluteFill>
  );
};
