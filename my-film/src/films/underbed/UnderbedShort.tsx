import React from "react";
import { CastData, CastFilm } from "../mommy/CastFilm";
import film from "./film.json";

/** "Mommy, There's Something Under My Bed!" (Mommy Shorts, episode 1). Pictures: studio/blender/underbed. Sound: studio/editor/mix.py underbed. */
const F = film as unknown as CastData;
export const UNDERBED_FRAMES = F.total;
export const UnderbedShort: React.FC<{ sound?: boolean; captions?: boolean; fps?: number; plate?: "frames" | "video" | "media" }> = (p) => <CastFilm film={F} name="underbed" big={["c1", "t5"]} low={{ names: 1430, six: 1430, look: 1400, heads: 1400, pancakes: 1400, coffee: 1400 }} {...p} />;
