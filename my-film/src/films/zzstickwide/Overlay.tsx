import React from "react";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import film from "./film.json";

/** The Small Light. Proof film of the Stickman style, never published. Pictures: studio/blender/zzstickwide. Copy this file for a new film and change the three names. */
const F = film as unknown as StickData;
export const ZZSTICKWIDE_FRAMES = F.total;
export const ZzStickWide: React.FC<StickProps> = (p) => <StickFilm film={F} name="zzstickwide" {...p} />;
