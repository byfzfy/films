import React from "react";
import { AbsoluteFill, Freeze, Html5Audio, Sequence, useCurrentFrame } from "remotion";
import { EditContext, EditShown } from "./EditLayers";
import { keyAt, Plan, PROPS, Run } from "./EditPlan";
import { useFrames, useTick } from "./tick";

/** Plays a film through its edit. Every piece is the whole film shown at another moment, so pictures, labels, particles, captions and camera move together. The same component runs in the preview and in the export. */
type FilmProps = { sound?: boolean; captions?: boolean; plate?: "frames" | "video" | "media" };
const c01 = (x: number) => Math.max(0, Math.min(1, x));
/** the film, started at film time src */
const At: React.FC<{ Film: React.FC<FilmProps>; src: number; props: FilmProps }> = ({ Film, src, props }) => { const x = useFrames(); return <Sequence from={-x(src)} layout="none"><Film {...props} /></Sequence>; };
/** the end of the piece before, fading away on top. It goes on moving as long as its scene has pictures left, then it holds the last one */
const Tail: React.FC<{ Film: React.FC<FilmProps>; r: Run; props: FilmProps }> = ({ Film, r, props }) => { const x = useFrames(), t = useTick(), T = r.tail as { src: number; last: number }, d = r.cut?.d ?? 1, last = x(T.last - T.src), u = c01((t + 0.5) / d); return <AbsoluteFill style={{ opacity: 1 - u * u * (3 - 2 * u) }}><Freeze frame={Math.max(0, last)} active={(f) => f > last}><At Film={Film} src={last < 0 ? T.last : T.src} props={{ ...props, captions: false, sound: false }} /></Freeze></AbsoluteFill>; };
const Piece: React.FC<{ Film: React.FC<FilmProps>; r: Run; plan: Plan; props: FilmProps }> = ({ Film, r, plan, props }) => {
  const t = useTick(), x = useFrames(), [host, setHost] = React.useState<HTMLDivElement | null>(null), K = r.keys, s = r.src - r.scene + t;
  const show = React.useMemo<EditShown>(() => ({ lines: plan.lines, captions: !plan.hide.caption, effects: !plan.hide.effect, host: K || r.tail ? host : null }), [plan, host, K, r.tail]);
  const v = (p: keyof typeof PROPS) => keyAt(K?.[p], s, PROPS[p].base), film = <At Film={Film} src={r.src} props={props} />, dip = r.cut?.kind === "dip" ? 1 - c01((t + 0.5) / (r.cut.d / 2)) : 0, end = r.dipOut ? c01((t + 0.5 - (r.n - r.dipOut / 2)) / (r.dipOut / 2)) : 0, dark = Math.max(dip, end);
  return <EditContext.Provider value={show}>
    {K ? <AbsoluteFill style={{ backgroundColor: "#000" }}><AbsoluteFill style={{ transform: `translate(${v("x")}%, ${v("y")}%) scale(${v("zoom")})`, opacity: v("opacity") }}>{film}</AbsoluteFill></AbsoluteFill> : film}
    {r.tail && r.cut ? <Sequence durationInFrames={x(r.cut.d)} layout="none"><Tail Film={Film} r={r} props={props} /></Sequence> : null}
    {K || r.tail ? <div ref={setHost} style={{ position: "absolute", inset: 0 }} /> : null}
    {dark > 0 ? <AbsoluteFill style={{ backgroundColor: "#000", opacity: dark }} /> : null}
  </EditContext.Provider>;
};
/** audio: the edited sound, only in the preview (the export adds it itself). Until it is made the film's own sound plays, cut like the picture */
export const EditFilm: React.FC<{ Film: React.FC<FilmProps>; plan: Plan | null; audio?: string | null; ahead?: number } & FilmProps> = ({ Film, plan, audio, ahead = 0, ...given }) => {
  const x = useFrames(), f = useCurrentFrame(); const props = audio ? { ...given, sound: false } : given; if (!plan?.changed) return <Film {...given} />;
  return <AbsoluteFill style={{ backgroundColor: "#000" }}>
    {plan.runs.map((r) => (f > x(r.out + r.n) + 2 && !ahead ? null : <Sequence key={`${r.src}-${r.out}`} from={x(r.out)} durationInFrames={x(r.out + r.n) - x(r.out)} {...(ahead ? { premountFor: ahead } : { layout: "none" as const })}><Piece Film={Film} r={r} plan={plan} props={props} /></Sequence>))}
    {given.sound && audio ? <Html5Audio src={audio} /> : null}
  </AbsoluteFill>;
};
