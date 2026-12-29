/** A block film in Remotion: <Blocky story={story.json} voice={voice.json} />. The 3D picture of the current tick, then our captions. At 60 fps every frame is drawn for its own moment. */
import React from "react";
import { AbsoluteFill, cancelRender, continueRender, delayRender, staticFile, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { CapLine, Captions, fontFamily } from "../studio/Captions";
import { useTick } from "../studio/tick";
import { Engine } from "./engine";
import { check, makePlan, Plan, shotAt, Story, VoiceLine } from "./plan";

export type BlockyProps = { story: Story; voice?: Record<string, VoiceLine> | null; captions?: boolean; /** finished mix in public/ */ audio?: string | null; ao?: boolean };
/** one renderer for each picture size: browsers allow only a few */
const ENGINES: Record<string, Engine> = {};
export const planOf = (story: Story, voice?: Record<string, VoiceLine> | null) => { const e = check(story); if (e.length) throw new Error("story.json:\n" + e.join("\n")); return makePlan(story, voice); };
/** settings for <Composition calculateMetadata>: length and size come from the story */
export const blockyMeta = (P: Plan, fps = 60) => ({ fps, durationInFrames: Math.round((P.total * fps) / 30), width: P.wide ? 1920 : 1080, height: P.wide ? 1080 : 1920 });

const World: React.FC<{ plan: Plan; ao?: boolean }> = ({ plan, ao }) => {
  const { width, height, fps } = useVideoConfig(), f = useTick(), ref = React.useRef<HTMLCanvasElement>(null), [ready, go] = React.useState(false), [wait] = React.useState(() => delayRender("fonts of the block world"));
  React.useEffect(() => { document.fonts.load(`40px ${fontFamily}`, "VOTE").then(() => { go(true); }).catch(cancelRender); }, []);
  React.useLayoutEffect(() => {
    const g = ref.current?.getContext("2d"); if (!ready || !g) return;
    try {
      const E = (ENGINES[`${width}x${height}${ao === false ? "-" : ""}`] ??= new Engine(width, height, { ao })), s = shotAt(plan, f), n = s.blur ? 12 : 1; // blur: how much of the frame the shutter is open; never past the cut
      for (let i = 0; i < n; i++) { const t = Math.min(s.f1 - 0.001, f + ((s.blur ?? 0) * (30 / fps) * i) / n); g.globalAlpha = 1 / (i + 1); g.drawImage(E.draw(plan, t), 0, 0, width, height); } g.globalAlpha = 1; continueRender(wait);
    } catch (e) { cancelRender(e); }
  }, [ready, f, plan, width, height, fps, ao, wait]);
  return <canvas ref={ref} width={width} height={height} style={{ width: "100%", height: "100%" }} />;
};
export const Blocky: React.FC<BlockyProps> = ({ story, voice, captions = true, audio, ao }) => {
  const plan = React.useMemo(() => planOf(story, voice), [story, voice]), cuts = React.useMemo(() => plan.shots.slice(1).map((s) => s.f0), [plan]), L: CapLine[] = plan.lines, C = <Captions lines={L} cuts={cuts} keys={story.keys} y={plan.wide ? 910 : 1370} size={plan.wide ? 92 : 104} />;
  return <AbsoluteFill style={{ background: "#000" }}><World plan={plan} ao={ao} />{captions && (plan.wide ? <div style={{ position: "absolute", inset: 0, transform: "translateX(440px)" }}>{C}</div> : C)}{audio && <Audio src={staticFile(audio)} />}</AbsoluteFill>;
};
