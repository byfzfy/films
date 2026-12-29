import React from "react";
// @ts-expect-error react-dom has no types in this project
import { createPortal } from "react-dom";
import { Captions as Made } from "./Captions";
import { FxClip as MadeClip } from "./FxClip";
import { Particles3D as MadeParticles } from "./Particles3D";

/** Stand-ins for Captions, Particles3D and FxClip while a film is played through its edit. The edited preview and the edited export load these files in place of the real ones, so the real ones never change.
 *  They draw exactly what the real ones draw, with the changed words, and nothing when the track is hidden. */
export { chunksOf, fontFamily } from "./Captions";
export type { CapLine } from "./Captions";
export type { Air, Burst } from "./Particles3D";
/** host: where captions go when the picture is zoomed or moved by keyframes, so the words stay in place */
export type EditShown = { lines: { id: string; f: number; n: number; t: string; words: [string, number][] }[]; captions: boolean; effects: boolean; host: HTMLElement | null };
export const EditContext = React.createContext<EditShown | null>(null);
export const Captions: typeof Made = (p) => { const e = React.useContext(EditContext); if (e && !e.captions) return null; const C = <Made {...p} lines={e ? e.lines : p.lines} />; return e?.host ? createPortal(C, e.host) : C; };
export const Particles3D: typeof MadeParticles = (p) => (React.useContext(EditContext)?.effects === false ? null : <MadeParticles {...p} />);
export const FxClip: typeof MadeClip = (p) => (React.useContext(EditContext)?.effects === false ? null : <MadeClip {...p} />);
