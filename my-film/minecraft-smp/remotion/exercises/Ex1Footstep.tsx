import { AbsoluteFill, Sequence, interpolate, useCurrentFrame } from "remotion";
import { Blocky, CAST, walkPose, idlePose, mix } from "../lib/Blocky";
import { GRADES } from "../lib/MCPost";
import { Stage } from "../lib/stage";
import { Captions, Letterbox, type Word } from "../lib/overlay";
import { CueList, MusicBed, type Cue } from "../lib/sound";
import { locked, pushIn } from "../lib/cameras";
import { PrisonLights, PrisonSet, CellDoor, SIT } from "./common";
import caps1 from "../captions/ex1-n-three.json";

/**
 * EXERCISE A: "The missing footstep" (vault lab, 24 s). Rhythm teaches the rule, then the rule breaks.
 * Shot 1 (0-150) patrol from inside the cell: steps, stop, lock check, leave.
 * Shot 2 (150-360) same patrol, cut to the hero's hand on the third step + narration.
 * Shot 3 (360-540) two steps... the third never comes. Hold on the door. Lock opens from outside.
 * Shot 4 (540-720) reverse angle: empty hallway, a step behind the hero, cut to black before the turn.
 * variant "A" = no score, "B" = low pulse that stops on the missing beat.
 */
export const EX1_FRAMES = 720;
const S = { s1: 0, s2: 150, s3: 360, s4: 540 };
const SPEED = 0.06, STEP = 15, X0 = -2.6, STOP_X = 3.0;
const STOP_F = Math.round((STOP_X - X0) / SPEED); // 93

/** Patrol: walk to the door, stop (lock check), walk on. `stopFor` frames of the stop; `limit` stops the guard for good. */
const patrol = (f: number, stopFor = 32, stopX = STOP_X) => {
  const sf = Math.round((stopX - X0) / SPEED);
  if (f < sf) return { x: X0 + f * SPEED, walking: true, wf: f };
  if (f < sf + stopFor) return { x: stopX, walking: false, wf: sf };
  return { x: stopX + (f - sf - stopFor) * SPEED, walking: true, wf: f - stopFor };
};
const stepFrames = (from: number, to: number, stopFor = 32, stopX = STOP_X) => {
  const out: number[] = []; const sf = Math.round((stopX - X0) / SPEED);
  for (let f = 0; f < to - from; f++) {
    const p = patrol(f, stopFor, stopX);
    if (p.walking && p.wf % STEP === 0 && (f < sf || f >= sf + stopFor)) out.push(from + f);
  }
  return out;
};

const Guard: React.FC<{ f: number; stopFor?: number; stopX?: number; lockAt?: number }> = ({ f, stopFor = 32, stopX = STOP_X, lockAt }) => {
  const p = patrol(f, stopFor, stopX);
  const reach = lockAt !== undefined ? interpolate(f, [lockAt - 10, lockAt, lockAt + 14], [0, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 0;
  const base = p.walking ? walkPose(p.wf, STEP * 2, 0.6, STEP / 2) : idlePose(f, 2);
  const pose = { ...base, armR: (base.armR ?? 0) * (1 - reach) + reach * 1.3, headYaw: p.walking ? 0 : interpolate(f, [STOP_F, STOP_F + 12], [0, -0.7], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) };
  return <Blocky look={CAST.guard} pose={pose} position={[p.x, 1, -0.6]} rotY={Math.PI / 2} />;
};

const InsideCellShot: React.FC<{ children?: React.ReactNode; keys?: ReturnType<typeof locked>; door?: number }> = ({ children, keys, door = 0 }) => (
  <Stage keys={keys ?? locked([1.35, 2.4, 7.55], [3.1, 1.7, -1], 0, 300, 44)} bg="#040509" fog={["#06070d", 8, 34]} grade={GRADES.prisonNight} post={{ bloom: 0.8, grain: 0.05, vignette: 0.75 }}>
    <PrisonLights />
    <PrisonSet />
    <CellDoor i={0} open={door} />
    {children}
  </Stage>
);

const Hero: React.FC<{ f: number; reach?: number }> = ({ f, reach = 0 }) => (
  <Blocky look={CAST.hero} pose={{ ...SIT, ...{ armR: 0.4 + reach * 0.9, headYaw: Math.sin(f / 50) * 0.05, headPitch: 0.05 } }} position={[3.4, 1, 4.2]} rotY={Math.PI} />
);

const Shot1: React.FC = () => { const f = useCurrentFrame(); return <InsideCellShot><Guard f={f} lockAt={STOP_F + 14} /><Hero f={f} /></InsideCellShot>; };

const Shot2: React.FC = () => {
  const f = useCurrentFrame();
  const third = stepFrames(0, 200)[6] ?? 90; // third step heard while visible (steps 60, 75, 90)
  const insert = f >= third && f < third + 60;
  if (insert) {
    // close-up: the hero's hand counts the step on the bars
    const tap = interpolate(f - third, [0, 4, 12], [0, 1, 0.6], { extrapolateRight: "clamp" });
    return (
      <InsideCellShot keys={pushIn([4.35, 1.8, 2.95], [4.2, 1.75, 3.05], [3.05, 1.6, 3.6], 0, 400, 32, 28)}>
        <Guard f={f} lockAt={STOP_F + 14} /><Hero f={f} reach={tap} />
      </InsideCellShot>
    );
  }
  return <InsideCellShot><Guard f={f} lockAt={STOP_F + 14} /><Hero f={f} /></InsideCellShot>;
};

// shot 3: guard stops early (two steps visible), never takes the third; door opens from outside.
const S3_STOP_X = 2.0;
const Shot3: React.FC = () => {
  const f = useCurrentFrame();
  const door = interpolate(f, [138, 168], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <InsideCellShot keys={pushIn([1.3, 2.2, 7.2], [1.7, 2.0, 5.6], [4.4, 1.6, 2.5], 0, 180, 42, 34)} door={door}>
      <Guard f={f} stopFor={999} stopX={S3_STOP_X} lockAt={128} />
      <Blocky look={CAST.hero} pose={{ ...idlePose(f), headYaw: -0.25, headPitch: 0.05 }} position={[3.9, 1, 5.9]} rotY={Math.PI - 0.3} />
    </InsideCellShot>
  );
};

const Shot4: React.FC = () => {
  const f = useCurrentFrame();
  const walk = interpolate(f, [10, 60], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const z = 4.2 - walk * 4.6, moving = f > 10 && f < 60;
  const look = interpolate(f, [70, 85, 100, 112, 124, 132], [0, 0.6, 0.6, -0.6, -0.6, 0.4], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const pose = mix(moving ? walkPose(f, 14, 0.5) : idlePose(f), {}, 0);
  if (f >= 132) return <AbsoluteFill style={{ background: "#000" }} />;
  return (
    <Stage keys={locked([16, 1.7, -1.2], [2.2, 1.8, -0.2], 0, 200, 34)} bg="#040509" fog={["#06070d", 12, 48]} grade={GRADES.prisonNight} post={{ bloom: 0.8, grain: 0.05, vignette: 0.8, focus: 13, aperture: 1.2 }}>
      <PrisonLights shafts={[0]} />
      <PrisonSet />
      <CellDoor i={0} open={1} />
      <Blocky look={CAST.hero} pose={{ ...pose, headYaw: look }} position={[2.6, 1, z]} rotY={z < 0.6 ? Math.PI * 0.5 + 0.2 : Math.PI} />
    </Stage>
  );
};

export const ex1Cues = (variant: "A" | "B"): { sfx: Cue[]; voice: Cue[] } => {
  const steps = [
    ...stepFrames(S.s1, S.s2).map((f, i) => ({ f, file: "step-guard", vol: Math.min(0.75, 0.3 + i * 0.09) })),
    ...stepFrames(S.s2, S.s3).map((f, i) => ({ f, file: "step-guard", vol: Math.min(0.75, 0.3 + i * 0.09) })),
    ...stepFrames(S.s3, S.s3 + 100, 999, S3_STOP_X).map((f, i) => ({ f, file: "step-guard", vol: Math.min(0.75, 0.3 + i * 0.09) })),
  ];
  const sfx: Cue[] = [
    ...steps,
    { f: S.s1 + STOP_F + 14, file: "lock-click", vol: 0.7 },
    { f: S.s2 + STOP_F + 14, file: "lock-click", vol: 0.7 },
    { f: S.s3 + 128, file: "lock-click", vol: 0.9 },
    { f: S.s3 + 136, file: "iron-door", vol: 0.8 },
    { f: S.s4 + 116, file: "step-guard", vol: 1.0 }, // the step behind him
  ];
  const voice: Cue[] = [{ f: S.s2 + 96, file: "ex1-n-three", dir: "voice", vol: 0.9, dur: 72 }];
  void variant;
  return { sfx, voice };
};

export const Ex1Footstep: React.FC<{ variant?: "A" | "B" }> = ({ variant = "B" }) => {
  const { sfx, voice } = ex1Cues(variant);
  const missing = S.s3 + 88; // where the third step would land
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Sequence from={S.s1} durationInFrames={S.s2 - S.s1}><Shot1 /></Sequence>
      <Sequence from={S.s2} durationInFrames={S.s3 - S.s2}><Shot2 /></Sequence>
      <Sequence from={S.s3} durationInFrames={S.s4 - S.s3}><Shot3 /></Sequence>
      <Sequence from={S.s4} durationInFrames={EX1_FRAMES - S.s4}><Shot4 /></Sequence>
      <Captions words={caps1 as Word[]} offset={S.s2 + 96} />
      <Letterbox />
      <CueList cues={[...sfx, ...voice]} />
      {variant === "B" && <MusicBed file="pulse" from={0} dur={missing - 4} vol={0.55} voice={voice} fadeOut={1} />}
    </AbsoluteFill>
  );
};
