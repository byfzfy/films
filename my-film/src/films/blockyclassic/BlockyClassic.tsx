import React from "react";
import { CastData, CastFilm } from "../mommy/CastFilm";
import film from "./film.json";

/** Test of the classic body of the Roblox Style: takes a block film through every step (pictures, sound, captions). Never published. Pictures: studio/blender/blockyclassic. */
const F = film as unknown as CastData;
export const BLOCKYCLASSIC_FRAMES = F.total;
export const BlockyClassic: React.FC<{ sound?: boolean; captions?: boolean; fps?: number; plate?: "frames" | "video" | "media" }> = (p) => <CastFilm film={F} name="blockyclassic" {...p} />;
