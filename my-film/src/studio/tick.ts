import { useCurrentFrame, useVideoConfig } from "remotion";
/** Story time in ticks of 1/30 s, whatever the frame rate. At 60 fps it moves in half ticks, so captions, sparks and camera are really drawn 60 times a second. */
export const useTick = () => { const f = useCurrentFrame(), { fps } = useVideoConfig(); return (f * 30) / fps; };
/** ticks to composition frames, for <Sequence from> and durationInFrames */
export const useFrames = () => { const { fps } = useVideoConfig(); return (t: number) => Math.round((t * fps) / 30); };
/** camera.json holds two cameras per tick */
export const camAt = (cam: number[][], tick: number) => cam[Math.max(0, Math.min(cam.length - 1, Math.round(tick * 2)))];
