/** Small Remotion project with only the block engine: build.mjs gives it a story as input props, so it works without src/Root.tsx and without the big public folder. */
import React from "react";
import { Composition, registerRoot } from "remotion";
import { Blocky, blockyMeta, BlockyProps, planOf } from "../../src/blocky/Blocky";

type P = BlockyProps & { fps?: number };
const none = { story: null as unknown as P["story"], voice: null, captions: true, audio: null, fps: 60 };
const Root: React.FC = () => <Composition id="Blocky3" component={Blocky as React.FC<P>} defaultProps={none as P} durationInFrames={1} fps={60} width={1080} height={1920} calculateMetadata={({ props }) => (props.story ? blockyMeta(planOf(props.story, props.voice), props.fps ?? 60) : {})} />;
registerRoot(Root);
