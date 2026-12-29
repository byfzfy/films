import React from "react";
import { AbsoluteFill, getStaticFiles } from "remotion";
import { Captions } from "../../studio/Captions";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import film from "./film.json";
/** Captions and counters of auto12284. Pictures: studio/blender/auto12284. Written by studio/local/forms/overlay.mjs */
const D = film as unknown as StickData;
export const AUTO12284_FRAMES = D.total;
export const Auto12284Short: React.FC<StickProps> = ({ sound = true, plate, ...p }) => {
  // before the first drawing there is no picture and no mix: the words stand on a plain ground, so that they can be checked
  const have = React.useMemo(() => new Set(plate ? [] : getStaticFiles().map((q) => q.name.replace(/\\/g, "/"))), [plate]), bare = !plate && !have.has("life/auto12284.mp4"), mix = !!plate || have.has("audio/auto12284-mix.wav");
  if (bare) return <AbsoluteFill style={{ backgroundColor: "#2b3360" }}><Captions lines={D.lines} y={1370} keys={{"s1":["throw","wall"],"s2":["top","wall"],"s3":["stop"],"s4":["climb"],"s5":["climb","wall"]}} /></AbsoluteFill>;
  return <StickFilm film={D} name="auto12284" keys={{"s1":["throw","wall"],"s2":["top","wall"],"s3":["stop"],"s4":["climb"],"s5":["climb","wall"]}} {...p} plate={plate} sound={sound && mix} />;
};
