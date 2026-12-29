import { AbsoluteFill, Sequence, interpolate, useCurrentFrame } from "remotion";
import { Blocky, CAST, handPos, idlePose, type Look } from "../lib/Blocky";
import { GRADES } from "../lib/MCPost";
import { Stage } from "../lib/stage";
import { Captions, Letterbox, type Word } from "../lib/overlay";
import { CueList, MusicBed, type Cue } from "../lib/sound";
import { locked, pushIn } from "../lib/cameras";
import { PrisonLights, PrisonSet, CellDoor, BannerKey } from "./common";
import capsTrust from "../captions/ex2-a-trust.json";

/**
 * EXERCISE B: betrayal (20 s). Warm two-shot -> the gift (banner key) -> REVERSE ANGLE shows what the hero cannot:
 * the ally signals a guard. Music hard-cuts to silence on the visor light. Push-in on the ally's face as his smile drops.
 * Editing idea: the audience learns the betrayal before the hero (suspense > surprise).
 */
export const EX2_FRAMES = 600;
const S = { s1: 0, s2: 170, s3: 260, s4: 440 };
const CELL = 2, CX = CELL * 5 + 2.5; // 12.5
const HERO: [number, number, number] = [CX - 0.85, 1, 5.0], ALLY: [number, number, number] = [CX + 0.85, 1, 5.0];
const SIGNAL = S.s3 + 85, VISOR = S.s3 + 92; // visor lights 7 frames after the signal

const Room: React.FC<{ keys: ReturnType<typeof locked>; children: React.ReactNode; dof?: [number, number] }> = ({ keys, children, dof }) => (
  <Stage keys={keys} bg="#040509" fog={["#06070d", 10, 40]} grade={GRADES.prisonNight} post={{ bloom: 0.8, grain: 0.05, vignette: 0.75, focus: dof?.[0] ?? 10, aperture: dof?.[1] ?? 0 }}>
    <PrisonLights shafts={[CELL]} lantern={[CX, 17.5]} />
    <PrisonSet />
    <CellDoor i={CELL} />
    {children}
  </Stage>
);

const Shot1: React.FC = () => {
  const f = useCurrentFrame();
  const give = interpolate(f, [35, 60], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const take = interpolate(f, [55, 70], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const allyArm = 0.1 + give * 1.25 * (1 - take * 0.9);
  const heroArm = 0.1 + interpolate(f, [50, 62, 90], [0, 1.2, 0.7], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const inAlly = handPos(ALLY, -Math.PI / 2, 1, allyArm), inHero = handPos(HERO, Math.PI / 2, -1, heroArm);
  const k = take; const key: [number, number, number] = [inAlly[0] + (inHero[0] - inAlly[0]) * k, inAlly[1] + (inHero[1] - inAlly[1]) * k - 0.25, inAlly[2] + (inHero[2] - inAlly[2]) * k];
  return (
    <Room keys={locked([CX, 2.25, 7.45], [CX, 1.95, 4.4], 0, 200, 46)}>
      <Blocky look={CAST.hero} pose={{ ...idlePose(f, 1), armL: heroArm, headPitch: give * 0.25 }} position={HERO} rotY={Math.PI / 2} />
      <Blocky look={CAST.ally} pose={{ ...idlePose(f, 2), armR: allyArm }} position={ALLY} rotY={-Math.PI / 2} />
      <BannerKey position={key} rotation={[0, Math.PI / 2, 0.15]} />
    </Room>
  );
};

const Shot2: React.FC = () => {
  const f = useCurrentFrame();
  const hand = handPos(HERO, Math.PI / 2, -1, 0.75);
  return (
    <Room keys={pushIn([hand[0] + 0.9, hand[1] + 0.35, hand[2] + 1.0], [hand[0] + 0.55, hand[1] + 0.25, hand[2] + 0.6], [hand[0], hand[1] + 0.05, hand[2]], 0, 90, 34, 28)} dof={[1.0, 2.2]}>
      <Blocky look={{ ...CAST.hero, face: { ...CAST.hero.face, mouth: "smile" } }} pose={{ ...idlePose(f, 1), armL: 0.75, headPitch: 0.3 }} position={HERO} rotY={Math.PI / 2} />
      <Blocky look={CAST.ally} pose={idlePose(f, 2)} position={ALLY} rotY={-Math.PI / 2} />
      <BannerKey position={[hand[0], hand[1] - 0.25, hand[2]]} rotation={[0, Math.PI / 2, 0.15]} />
    </Room>
  );
};

const lit = (on: boolean): Look => ({ ...CAST.guard, visor: on ? "#ff2020" : "#1a0404" });

const Shot3: React.FC = () => {
  const f = useCurrentFrame();
  const g = f + S.s3;
  const turn = interpolate(f, [15, 35], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const signal = interpolate(g, [SIGNAL - 8, SIGNAL, SIGNAL + 30], [0, 1, 0.2], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <Room keys={[...locked([CX - 4.6, 2.3, -2.7], [CX + 1.6, 1.9, 3.6], 0, 92, 40), ...pushIn([CX - 4.6, 2.3, -2.7], [CX - 2.4, 2.25, -0.2], [CX + 0.9, 2.1, 4.4], 92, 180, 40, 34).slice(1)]}>
      <Blocky look={CAST.hero} pose={idlePose(f, 1)} position={[HERO[0] - turn * 0.4, 1, HERO[2] + turn * 1.6]} rotY={Math.PI / 2 + turn * Math.PI * 0.55} />
      <Blocky look={CAST.ally} pose={{ ...idlePose(f, 2), armR: signal * 2.6, armRz: signal * 0.4, headYaw: signal * 0.5 }} position={ALLY} rotY={Math.PI - 0.2} />
      <Blocky look={lit(g >= VISOR)} pose={idlePose(f, 3)} position={[17.2, 1, 0.3]} rotY={-Math.PI / 2 - 0.4} />
    </Room>
  );
};

const Shot4: React.FC = () => {
  const f = useCurrentFrame();
  if (f >= 145) return <AbsoluteFill style={{ background: "#000" }} />;
  const face = f < 40 ? CAST.ally.face : { ...CAST.ally.face, mouth: "line" as const, brow: "angry" as const };
  return (
    <Room keys={pushIn([ALLY[0] - 0.15, 2.6, 3.25], [ALLY[0] - 0.08, 2.58, 3.75], [ALLY[0] - 0.1, 2.5, 5.0], 0, 145, 40, 31)}>
      <Blocky look={{ ...CAST.ally, face }} pose={{ ...idlePose(f, 2), headYaw: interpolate(f, [30, 60], [0.35, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }} position={ALLY} rotY={Math.PI} />
    </Room>
  );
};

export const ex2Cues = (): { sfx: Cue[]; voice: Cue[] } => ({
  voice: [
    { f: 78, file: "ex2-h-key", dir: "voice", vol: 0.9, dur: 36 },
    { f: 118, file: "ex2-a-trust", dir: "voice", vol: 0.9, dur: 44 },
  ],
  sfx: [
    { f: 50, file: "key-jingle", vol: 0.5 },
    { f: S.s2 + 4, file: "key-jingle", vol: 0.35 },
    { f: VISOR, file: "lever", vol: 0.8 },
    { f: S.s4 + 40, file: "sting", vol: 0.75 },
  ],
});

export const Ex2Betrayal: React.FC = () => {
  const { sfx, voice } = ex2Cues();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Sequence from={S.s1} durationInFrames={S.s2 - S.s1}><Shot1 /></Sequence>
      <Sequence from={S.s2} durationInFrames={S.s3 - S.s2}><Shot2 /></Sequence>
      <Sequence from={S.s3} durationInFrames={S.s4 - S.s3}><Shot3 /></Sequence>
      <Sequence from={S.s4} durationInFrames={EX2_FRAMES - S.s4}><Shot4 /></Sequence>
      <Captions words={[{ text: "You", from: 0, to: 6 }, { text: "actually", from: 6, to: 16 }, { text: "got", from: 16, to: 22 }, { text: "the", from: 22, to: 26 }, { text: "key?", from: 26, to: 36, key: true }]} offset={78} group={5} />
      <Captions words={capsTrust as Word[]} offset={118} group={2} />
      <Letterbox />
      <CueList cues={[...sfx, ...voice]} />
      <MusicBed file="drone" from={0} vol={0.45} voice={voice} cutAt={VISOR} duckDb={8} />
    </AbsoluteFill>
  );
};
