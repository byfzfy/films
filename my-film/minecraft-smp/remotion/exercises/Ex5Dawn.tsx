import { AbsoluteFill, Sequence, interpolate, useCurrentFrame } from "remotion";
import { Blocky, CAST, handPos } from "../lib/Blocky";
import { GRADES } from "../lib/MCPost";
import { Stage, Sky, buildDawnHill } from "../lib/stage";
import { Voxels } from "../lib/Voxels";
import { Dust } from "../lib/fx3d";
import { BANGERS, Captions, CREAM, INK, Letterbox, type Word } from "../lib/overlay";
import { CueList, MusicBed, type Cue } from "../lib/sound";
import { pushIn } from "../lib/cameras";
import { BannerKey, SIT } from "./common";
import capsW from "../captions/ex5-n-watch.json";

/**
 * EXERCISE E: emotional ending + cliffhanger (20 s). Breathing room: long slow pull-out at dawn, warm pad, one short line.
 * Then the turn: telephoto cut to the far tower, a figure is watching. Sting. Black. "TO BE CONTINUED".
 */
export const EX5_FRAMES = 600;
const S = { s1: 0, s2: 330, s3: 470 };
const HILL = buildDawnHill();
const HX = 0, HZ = -7, HY = HILL.top(HX, HZ);

const Dawn: React.FC<{ keys: ReturnType<typeof pushIn>; f: number; watcher?: boolean; dof?: [number, number] }> = ({ keys, f, watcher, dof }) => {
  const hand = handPos([HX, HY, HZ], Math.PI, -1, 0.9, 3.0);
  return (
    <Stage keys={keys} bg="#1a1420" fog={["#c89070", 40, 170]} grade={GRADES.warmDawn} post={{ bloom: 1.0, threshold: 0.75, vignette: 0.6, grain: 0.035, focus: dof?.[0] ?? 10, aperture: dof?.[1] ?? 0 }}>
      <Sky top="#33467a" horizon="#ffb070" bottom="#5a3a30" sunDir={[0.5, 0.07, -1]} sunColor="#ffcf80" sunSize={0.025} />
      <hemisphereLight args={["#90a0d0", "#4a3020", 0.6]} />
      <directionalLight position={[60, 12, -120]} intensity={2.6} color="#ffc080" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-30} shadow-camera-right={30} shadow-camera-top={30} shadow-camera-bottom={-30} shadow-camera-far={300} />
      <Voxels world={HILL} />
      <Dust center={[HX, HY + 1.5, HZ]} size={[8, 3, 8]} count={70} color="#ffe0b0" />
      <Blocky look={CAST.hero} pose={{ ...SIT, armL: 0.9, headPitch: interpolate(f, [60, 120], [0.35, -0.05], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }), bob: Math.sin(f / 30) * 0.01 }} position={[HX, HY, HZ]} rotY={Math.PI} />
      <BannerKey position={[hand[0], hand[1] - 0.25, hand[2]]} rotation={[0.3, 0, 0]} />
      {watcher && <Blocky look={CAST.warden} pose={{ armL: 0.1, armR: 0.1 }} position={[0, 19, -71.5]} rotY={0} />}
    </Stage>
  );
};

const Shot1: React.FC = () => { const f = useCurrentFrame(); return <Dawn f={f} keys={pushIn([HX + 0.55, HY + 1.7, HZ + 2.6], [HX + 6, HY + 5.5, HZ + 14], [HX, HY + 0.7, HZ - 12], 0, 330, 45, 42)} dof={[2.8, 0.35]} />; };
const Shot2: React.FC = () => { const f = useCurrentFrame(); return <Dawn f={f + S.s2} watcher keys={pushIn([HX + 2, HY + 2.5, HZ + 3], [HX + 2, HY + 2.5, HZ + 3], [0, 20.2, -71.5], 0, 140, 3.2, 2.2)} />; };

const End: React.FC = () => {
  const f = useCurrentFrame();
  const o = interpolate(f, [10, 25, 110, 130], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "#000", alignItems: "center", justifyContent: "center" }}>
      <div style={{ fontFamily: BANGERS, fontSize: 130, color: CREAM, opacity: o, letterSpacing: 6, WebkitTextStroke: `12px ${INK}`, paintOrder: "stroke fill", transform: `scale(${0.95 + o * 0.05})` }}>TO BE CONTINUED</div>
    </AbsoluteFill>
  );
};

export const ex5Cues = (): { sfx: Cue[]; voice: Cue[] } => ({
  voice: [{ f: 140, file: "ex5-h-made", dir: "voice", vol: 0.85, dur: 22 }, { f: 300, file: "ex5-n-watch", dir: "voice", vol: 0.95, dur: 70 }],
  sfx: [{ f: S.s2 + 24, file: "sting", vol: 0.8 }, { f: S.s3 + 10, file: "drum", vol: 0.5 }],
});

export const Ex5Dawn: React.FC = () => {
  const { sfx, voice } = ex5Cues();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Sequence from={S.s1} durationInFrames={S.s2 - S.s1}><Shot1 /></Sequence>
      <Sequence from={S.s2} durationInFrames={S.s3 - S.s2}><Shot2 /></Sequence>
      <Sequence from={S.s3} durationInFrames={EX5_FRAMES - S.s3}><End /></Sequence>
      <Captions words={[{ text: "We", from: 0, to: 8 }, { text: "made", from: 8, to: 14 }, { text: "it.", from: 14, to: 22, key: true }]} offset={140} />
      <Captions words={capsW as Word[]} offset={300} group={5} />
      <Letterbox />
      <CueList cues={[...sfx, ...voice]} />
      <MusicBed file="warm" from={0} dur={S.s2 + 10} vol={0.55} voice={voice} fadeIn={40} fadeOut={8} duckDb={8} />
      <MusicBed file="drone" from={S.s2} dur={EX5_FRAMES - S.s2} vol={0.4} voice={[]} fadeIn={20} fadeOut={40} />
    </AbsoluteFill>
  );
};
