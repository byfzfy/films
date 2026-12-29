import { useMemo } from "react";
import * as THREE from "three";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame } from "remotion";
import { Blocky, CAST, runPose } from "../lib/Blocky";
import { GRADES } from "../lib/MCPost";
import { Stage, buildCorridor } from "../lib/stage";
import { Voxels } from "../lib/Voxels";
import { Torch } from "../lib/fx3d";
import { blockTexture } from "../lib/textures";
import { Letterbox, TopLine, Transition } from "../lib/overlay";
import { CueList, MusicBed, type Cue } from "../lib/sound";
import type { CamKey } from "../../../src/three/camera";

/**
 * EXERCISE C: chase (18 s). Low tracking ahead of the runner looking back (threat visible behind him),
 * whip-pan to a side track with pillars wiping the frame, then a locked wide on the gate: he slides under,
 * the door slams on the guards (flash + shake + impact). Heartbeat replaces the score in the last beat.
 */
export const EX3_FRAMES = 540;
const S = { s1: 0, s2: 270, s3: 400 };
const CORR = buildCorridor(70);
const GATE_X = 62, SLAM = 466;
const heroX = (F: number) => 2 + 0.13 * F;
const guardX = (F: number, i: number) => Math.min(GATE_X - 1.2 - i * 0.6, heroX(F) - 4.2 - i * 1.1);
const slide = (F: number) => interpolate(F, [446, 452, 462, 470], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

const Gate: React.FC<{ F: number }> = ({ F }) => {
  const mat = useMemo(() => new THREE.MeshStandardMaterial({ map: blockTexture("iron"), metalness: 0.6, roughness: 0.45 }), []);
  const drop = interpolate(F, [436, SLAM], [5, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: (t) => t * t });
  return <mesh position={[GATE_X + 0.5, 3.5 + drop, 0]} material={mat} castShadow><boxGeometry args={[1, 5, 7]} /></mesh>;
};

const World3: React.FC<{ F: number; keys: CamKey[]; shake?: boolean }> = ({ F, keys, shake }) => {
  const alarm = 0.5 + 0.5 * Math.sin(F * 0.32);
  return (
    <Stage keys={keys} shakes={shake ? [{ f: SLAM - S.s3, amp: 0.35, dur: 16 }] : []} bg="#050307" fog={["#0a0508", 10, 46]} grade={GRADES.prisonNight}
      post={{ bloom: 0.9, grain: 0.05, vignette: 0.8, flash: F >= SLAM && F < SLAM + 4 ? (1 - (F - SLAM) / 4) * 0.8 : 0 }}>
      <hemisphereLight args={["#2a3050", "#080508", 0.4]} />
      {Array.from({ length: 12 }, (_, i) => <Torch key={i} at={[i * 6 + 3, 3.2, i % 2 ? 3.55 : -3.55]} seed={i} intensity={26} dist={11} />)}
      {[10, 30, 50].map((x) => <pointLight key={x} position={[x, 5.2, 0]} color="#ff2a2a" intensity={45 * alarm} distance={16} decay={1.5} />)}
      <Voxels world={CORR} />
      <Gate F={F} />
      <Blocky look={CAST.hero} pose={{ ...runPose(F, 9), crouch: slide(F) * 3.2, lean: 0.22 + slide(F) * -0.6, legL: runPose(F, 9).legL! * (1 - slide(F)) + slide(F) * 1.4, legR: runPose(F, 9).legR! * (1 - slide(F)) + slide(F) * 1.2 }} position={[Math.min(heroX(F), 70), 1, 0.3]} rotY={Math.PI / 2} />
      {[0, 1, 2].map((i) => {
        const x = guardX(F, i), stopped = x >= GATE_X - 1.2 - i * 0.6 - 0.01;
        return <Blocky key={i} look={CAST.guard} pose={stopped ? { armL: 1.2, armR: 1.4, lean: 0.1 } : runPose(F, 10, i * 3)} position={[x, 1, i === 1 ? -1.3 : i === 2 ? 1.6 : 0.2]} rotY={Math.PI / 2} />;
      })}
    </Stage>
  );
};

const track1 = (): CamKey[] => Array.from({ length: 28 }, (_, k) => { const F = k * 10; const x = heroX(F); return { f: F, pos: [x + 3.6, 1.15, 1.1], look: [x - 1.5, 1.7, 0], fov: 52 }; });
const track2 = (): CamKey[] => Array.from({ length: 14 }, (_, k) => { const F = S.s2 + k * 10; const x = heroX(F); return { f: F - S.s2, pos: [x - 1.6, 1.55, -2.7], look: [x + 1.4, 1.5, 0.3], fov: 60 }; });

const Shot1: React.FC = () => { const f = useCurrentFrame(); return <World3 F={f} keys={track1()} />; };
const Shot2: React.FC = () => { const f = useCurrentFrame(); return <World3 F={f + S.s2} keys={track2()} />; };
const Shot3: React.FC = () => {
  const f = useCurrentFrame();
  if (f + S.s3 >= 512) return <AbsoluteFill style={{ background: "#000" }} />;
  return <World3 F={f + S.s3} keys={[{ f: 0, pos: [53.5, 3.9, 2.9], look: [GATE_X, 1.3, -0.3], fov: 46 }, { f: 140, pos: [54.6, 3.7, 2.7], look: [GATE_X, 1.3, -0.3], fov: 42 }]} shake />;
};

export const ex3Cues = (): { sfx: Cue[]; voice: Cue[] } => {
  const sfx: Cue[] = [];
  for (let f = 0; f < 440; f += 60) sfx.push({ f, file: "alarm", vol: 0.22 });
  for (let f = 4; f < 446; f += 9) sfx.push({ f, file: "step-stone", vol: 0.35 });
  for (let f = 300; f < 470; f += 18) sfx.push({ f, file: "heartbeat", vol: 0.8 });
  sfx.push({ f: S.s2 - 8, file: "whoosh", vol: 0.8 }, { f: 436, file: "piston", vol: 0.8 }, { f: 446, file: "whoosh", vol: 0.5 }, { f: SLAM, file: "impact", vol: 1.0 }, { f: SLAM, file: "iron-door", vol: 0.6 }, { f: SLAM + 12, file: "drum", vol: 0.6 });
  return { sfx, voice: [{ f: S.s2 + 30, file: "ex3-v-stop", dir: "voice", vol: 0.95, dur: 28 }] };
};

export const Ex3Chase: React.FC = () => {
  const { sfx, voice } = ex3Cues();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Sequence from={S.s1} durationInFrames={S.s2 - S.s1}><Shot1 /></Sequence>
      <Sequence from={S.s2} durationInFrames={S.s3 - S.s2}><Shot2 /></Sequence>
      <Sequence from={S.s3} durationInFrames={EX3_FRAMES - S.s3}><Shot3 /></Sequence>
      <Transition kind="whip" at={S.s2} dur={14} />
      <TopLine text="STOP HIM!" from={S.s2 + 30} to={S.s2 + 70} color="#ff5a4a" />
      <Letterbox />
      <CueList cues={[...sfx, ...voice]} />
      <MusicBed file="chase" from={0} dur={300} vol={0.5} voice={voice} fadeOut={20} />
    </AbsoluteFill>
  );
};
