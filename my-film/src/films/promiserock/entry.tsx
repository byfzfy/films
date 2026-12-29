import { Composition, registerRoot } from "remotion";
import { PROMISEROCK_FRAMES, PromiserockShort } from "./PromiserockShort";
/** own list of one film: the Blender pictures (30 fps preview) and the version filmed in Roblox Studio (60 fps) */
registerRoot(() => (
  <>
    <Composition id="Promiserock-Short" component={PromiserockShort} durationInFrames={PROMISEROCK_FRAMES} fps={30} width={1080} height={1920} defaultProps={{ plate: "video" as const }} />
    <Composition id="Promiserock-Roblox" component={PromiserockShort} durationInFrames={PROMISEROCK_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ plate: "video" as const, src: "life/promiserock-roblox.mp4" }} />
  </>
));
