import { AbsoluteFill, Composition, Series } from "remotion";
import { Ex1Footstep, EX1_FRAMES } from "./exercises/Ex1Footstep";
import { Ex2Betrayal, EX2_FRAMES } from "./exercises/Ex2Betrayal";
import { Ex3Chase, EX3_FRAMES } from "./exercises/Ex3Chase";
import { Ex4Army, EX4_FRAMES } from "./exercises/Ex4Army";
import { Ex5Dawn, EX5_FRAMES } from "./exercises/Ex5Dawn";

/**
 * Minecraft SMP compositions (separate entry from src/Root.tsx so existing films are untouched).
 * npx remotion studio minecraft-smp/remotion/index.ts --public-dir=minecraft-smp/public
 * npx remotion render minecraft-smp/remotion/index.ts <id> D:/studio/renders/mc/<id>.mp4 --gl=angle --concurrency=2 --public-dir=minecraft-smp/public
 */
const common = { fps: 30, width: 1920, height: 1080 } as const;
const GAP = 12;
const REEL = EX1_FRAMES + EX2_FRAMES + EX3_FRAMES + EX4_FRAMES + EX5_FRAMES + GAP * 4;

const Reel: React.FC = () => (
  <Series>
    <Series.Sequence durationInFrames={EX1_FRAMES}><Ex1Footstep variant="B" /></Series.Sequence>
    <Series.Sequence durationInFrames={GAP}><AbsoluteFill style={{ background: "#000" }} /></Series.Sequence>
    <Series.Sequence durationInFrames={EX2_FRAMES}><Ex2Betrayal /></Series.Sequence>
    <Series.Sequence durationInFrames={GAP}><AbsoluteFill style={{ background: "#000" }} /></Series.Sequence>
    <Series.Sequence durationInFrames={EX3_FRAMES}><Ex3Chase /></Series.Sequence>
    <Series.Sequence durationInFrames={GAP}><AbsoluteFill style={{ background: "#000" }} /></Series.Sequence>
    <Series.Sequence durationInFrames={EX4_FRAMES}><Ex4Army /></Series.Sequence>
    <Series.Sequence durationInFrames={GAP}><AbsoluteFill style={{ background: "#000" }} /></Series.Sequence>
    <Series.Sequence durationInFrames={EX5_FRAMES}><Ex5Dawn /></Series.Sequence>
  </Series>
);

export const McRoot: React.FC = () => (
  <>
    <Composition id="MC-Ex1-Footstep-A" component={Ex1Footstep} defaultProps={{ variant: "A" as const }} durationInFrames={EX1_FRAMES} {...common} />
    <Composition id="MC-Ex1-Footstep-B" component={Ex1Footstep} defaultProps={{ variant: "B" as const }} durationInFrames={EX1_FRAMES} {...common} />
    <Composition id="MC-Ex2-Betrayal" component={Ex2Betrayal} durationInFrames={EX2_FRAMES} {...common} />
    <Composition id="MC-Ex3-Chase" component={Ex3Chase} durationInFrames={EX3_FRAMES} {...common} />
    <Composition id="MC-Ex4-Army" component={Ex4Army} durationInFrames={EX4_FRAMES} {...common} />
    <Composition id="MC-Ex5-Dawn" component={Ex5Dawn} durationInFrames={EX5_FRAMES} {...common} />
    <Composition id="MC-Practice-Reel" component={Reel} durationInFrames={REEL} {...common} />
  </>
);
