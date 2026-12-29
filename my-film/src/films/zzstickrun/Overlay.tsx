import React from "react";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import film from "./film.json";

/** Running test of the Stickman style from four sides, never published. Pictures: studio/blender/zzstickrun. */
const F = film as unknown as StickData;
export const ZZSTICKRUN_FRAMES = F.total;
export const ZzStickRun: React.FC<StickProps> = (p) => <StickFilm film={F} name="zzstickrun" {...p} sound={false} />;
