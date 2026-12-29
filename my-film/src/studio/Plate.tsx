import React from "react";
import { Img, OffthreadVideo, staticFile, useCurrentFrame } from "remotion";
import { Video } from "@remotion/media";
const full: React.CSSProperties = { position: "absolute", inset: 0, width: "100%", height: "100%" };
/** The Blender pictures under everything else. "frames" reads the render cache directly (public/plate/00000.jpg ...): no extra encoding and no seeking. "video" is for Remotion Studio. */
export const Plate: React.FC<{ kind?: "frames" | "video" | "media"; src: string }> = ({ kind = "video", src }) => {
  const f = useCurrentFrame();
  if (kind === "frames") return <Img src={staticFile(`plate/${String(f).padStart(5, "0")}.jpg`)} style={full} />;
  return kind === "media" ? <Video src={staticFile(src)} muted style={full} /> : <OffthreadVideo src={staticFile(src)} muted style={full} />;
};
