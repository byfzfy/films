import React from "react";
import { Composition } from "remotion";
import { EditFilm } from "./EditFilm";
import { FilmData, Plan } from "./EditPlan";

/** The export of an edited film: one composition, "Edited", whose length comes from the edit. studio/render/render.py writes a two-line entry file for every film that calls this. */
type Props = { plan?: Plan; fps?: number; captions?: boolean; plate?: "frames" | "video" | "media" };
export const editRoot = (Film: React.FC<{ sound?: boolean; captions?: boolean; plate?: "frames" | "video" | "media" }>, film: FilmData, wide: boolean) => {
  const Edited: React.FC<Props> = (p) => <EditFilm Film={Film} plan={p.plan ?? null} sound={false} captions={p.captions} plate={p.plate} />;
  const Root: React.FC = () => <Composition id="Edited" component={Edited} fps={30} width={wide ? 1920 : 1080} height={wide ? 1080 : 1920} durationInFrames={film.total} defaultProps={{ fps: 30, captions: true, plate: "frames" }} calculateMetadata={({ props }) => { const p = props as Props, fps = p.fps ?? 30; return { fps, durationInFrames: Math.round(((p.plan?.total ?? film.total) * fps) / 30) }; }} />;
  return Root;
};
