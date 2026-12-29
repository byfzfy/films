import { Audio } from "@remotion/media";
import { interpolate, Sequence, staticFile } from "remotion";

/**
 * One cue list per film: every sound sits on the frame of its visual. dir = folder in minecraft-smp/public.
 * Render with --public-dir=minecraft-smp/public.
 */
export type Cue = { f: number; file: string; vol?: number; dir?: "sfx" | "voice" | "music"; dur?: number; rate?: number };
export const CueList: React.FC<{ cues: Cue[] }> = ({ cues }) => (
  <>
    {cues.map((c, i) => (
      <Sequence key={i} from={c.f} durationInFrames={c.dur} layout="none">
        <Audio src={staticFile(`${c.dir ?? "sfx"}/${c.file}.wav`)} volume={c.vol ?? 0.6} playbackRate={c.rate ?? 1} />
      </Sequence>
    ))}
  </>
);

/**
 * Music bed that ducks itself under voice lines (frame-driven volume curve, no sidechain needed in Remotion).
 * `stops` = frames where the music cuts to silence (hard cut, e.g. betrayal reveal) and `resume` frames.
 */
export const MusicBed: React.FC<{ file: string; from?: number; dur?: number; vol?: number; voice: Cue[]; duckDb?: number; fadeIn?: number; fadeOut?: number; cutAt?: number; startFrom?: number }> = ({
  file, from = 0, dur, vol = 0.5, voice, duckDb = 10, fadeIn = 15, fadeOut = 30, cutAt, startFrom = 0,
}) => {
  const duck = Math.pow(10, -duckDb / 20);
  const windows = voice.filter((v) => (v.dir ?? "voice") === "voice").map((v) => [v.f - from, v.f - from + (v.dur ?? 75)] as const);
  return (
    <Sequence from={from} durationInFrames={dur} layout="none">
      <Audio
        src={staticFile(`music/${file}.wav`)}
        trimBefore={startFrom}
        volume={(f) => {
          let k = interpolate(f, [0, fadeIn], [0, 1], { extrapolateRight: "clamp" });
          if (dur) k *= interpolate(f, [dur - fadeOut, dur], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          for (const [a, b] of windows) {
            const w = interpolate(f, [a - 6, a, b, b + 12], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
            k *= 1 - w * (1 - duck);
          }
          if (cutAt !== undefined && f >= cutAt - from) k = 0;
          return k * vol;
        }}
      />
    </Sequence>
  );
};
