import React from "react";
import { AbsoluteFill, getStaticFiles } from "remotion";
import { Captions } from "../../studio/Captions";
import { useTick } from "../../studio/tick";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import film from "./film.json";
/** Captions and counters of auto1228. Pictures: studio/blender/auto1228. Written by studio/local/forms/overlay.mjs */
const D = film as unknown as StickData;
export const AUTO1228_FRAMES = D.total;
export const Auto1228Short: React.FC<StickProps> = ({ sound = true, plate, ...p }) => {
  // in the last scene the words stand in the free sky: below is the step the story ends with
  const f = useTick(), capY = f >= D.shots[D.shots.length - 1].f ? 430 : 1430;
  // before the first drawing there is no picture and no mix: the words stand on a plain ground, so that they can be checked
  const have = React.useMemo(() => new Set(plate ? [] : getStaticFiles().map((q) => q.name.replace(/\\/g, "/"))), [plate]), bare = !plate && !have.has("life/auto1228.mp4"), mix = !!plate || have.has("audio/auto1228-mix.wav");
  if (bare) return <AbsoluteFill style={{ backgroundColor: "#2b3360" }}><Captions lines={D.lines} y={capY} keys={{"s1":["fourth","one"],"s2":["higher","again"],"s3":["falls"],"s4":["climbed"]}} /></AbsoluteFill>;
  return <StickFilm film={D} name="auto1228" capY={capY} keys={{"s1":["fourth","one"],"s2":["higher","again"],"s3":["falls"],"s4":["climbed"]}} {...p} plate={plate} sound={sound && mix} />;
};
