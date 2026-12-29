import React from "react";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import film from "./film.json";

/** One Miss = Lava. Proof film of the Stickman style, never published. Pictures: studio/blender/zzsticktall. Copy this file for a new film and change the three names. */
const F = film as unknown as StickData;
export const ZZSTICKTALL_FRAMES = F.total;
export const ZzStickTall: React.FC<StickProps> = (p) => <StickFilm film={F} name="zzsticktall" {...p} />;
