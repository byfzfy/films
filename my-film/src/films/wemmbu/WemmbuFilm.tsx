import React from "react";
import { AbsoluteFill, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/PressStart2P";
import { Flash, Letterbox, Narrator, ShadowLine, SpeedLines, Theme, ThemeCtx, TitleCard } from "../../components/UI";
import { Defs } from "../styles/PixelFilm";
import { CH1_4 } from "./shots1";
import { CH5_10 } from "./shots2";
import { buildSfx } from "./sfx";
import { FLASHES, HITS, NARRATOR, SHADOW_LINES, TITLE_AT, TOTAL, lvAt, lvChangedAt, shotAt } from "./timeline";
import { Ctx, ShotOut } from "./shotkit";

const { fontFamily } = loadFont();
const theme: Theme = { font: fontFamily, text: "#ffffff", accent: "#8b5cff", titleText: "#ffffff", titleBg: "#05050c", scale: 32 / 34, flat: true };

const SHOT_FNS: Record<string, (c: Ctx) => ShotOut> = { ...CH1_4, ...CH5_10 };
const SFX = buildSfx();
const snap4 = (v: number) => Math.round(v / 4) * 4;

const LVCounter: React.FC<{ frame: number }> = ({ frame }) => {
  const lv = lvAt(frame);
  const at = lvChangedAt(frame);
  const local = frame - at;
  const k = local >= 0 && local < 20 && at > 0 ? 1 + 0.4 * spring({ frame: local, fps: 30, config: { damping: 6, stiffness: 220 }, durationInFrames: 20 }) * Math.max(0, 1 - local / 20) : 1;
  return (
    <div style={{ position: "absolute", left: 70, top: 84, fontFamily, fontSize: 32, letterSpacing: 3, color: lv >= 99 ? "#f2c14b" : "#ffffff", opacity: 0.9, transform: `scale(${k})`, transformOrigin: "left center" }}>
      LV {lv >= 99 ? "MAX" : lv}
    </div>
  );
};

const shakeAt = (frame: number, extra = 0) => {
  let a = extra;
  for (const h of HITS) {
    const d = frame - h;
    if (d >= 0 && d < 12) a = Math.max(a, 16 * (1 - d / 12));
  }
  if (a <= 0.5) return [0, 0];
  const g = Math.floor(frame / 2);
  return [snap4(Math.sin(g * 12.9898) * a), snap4(Math.cos(g * 78.233) * a)];
};

export const WemmbuFilm: React.FC = () => {
  const frame = useCurrentFrame();
  const inFilm = frame < TITLE_AT;
  const shot = shotAt(Math.min(frame, TITLE_AT - 1));
  const t = frame - shot.from;
  const n = shot.to - shot.from;
  const fn = SHOT_FNS[shot.id];
  const out: ShotOut | null = inFilm && fn ? fn({ t, f: frame, n }) : null;
  const cam = out?.cam ?? { z: 1, cx: 960, cy: 540 };
  const [sx, sy] = shakeAt(frame, out?.shake ?? 0);
  const camT = `translate(${960 + sx} ${540 + sy}) scale(${cam.z}) translate(${-cam.cx} ${-cam.cy})`;
  const fadeIn = interpolate(frame, [0, 10], [1, 0], { extrapolateRight: "clamp" });
  const hitSpeed = HITS.find((h) => frame >= h && frame <= h + 8);
  const hitFlash = Object.entries(FLASHES).find(([h, len]) => frame >= Number(h) && frame <= Number(h) + len);

  return (
    <ThemeCtx.Provider value={theme}>
      <AbsoluteFill style={{ background: "#000" }}>
        <Defs />
        <AbsoluteFill style={{ filter: "url(#pixelate)" }}>
          {inFilm && (
            <AbsoluteFill>
              <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }} shapeRendering="crispEdges">
                <g transform={camT}>{out?.world}</g>
              </svg>
              {!out?.noHud && <LVCounter frame={frame} />}
              <div style={{ position: "absolute", inset: 0, transform: "translateY(52px)" }}>
                {NARRATOR.map((l, i) => (
                  <Narrator key={i} frame={frame} from={l.from} to={l.to} text={l.text} />
                ))}
              </div>
              {SHADOW_LINES.map((l, i) => (
                <ShadowLine key={i} frame={frame} from={l.from} to={l.to} text={l.text} x={l.x} y={l.y} px={24} />
              ))}
              {hitSpeed !== undefined && <SpeedLines frame={frame} at={hitSpeed} cx={960} cy={560} />}
              {hitFlash && <Flash frame={frame} at={Number(hitFlash[0])} len={hitFlash[1]} />}
              {out?.white ? <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: out.white }} /> : null}
              <div style={{ position: "absolute", inset: 0, background: "#000", opacity: Math.max(out?.dark ?? 0, fadeIn) }} />
            </AbsoluteFill>
          )}
          <Sequence from={TITLE_AT}>
            <TitleCard frame={frame - TITLE_AT} word="WEMMBU" whiteLine="The last hope." accentLine="Because Eggchan stayed." fadeOutFrom={300} length={TOTAL - TITLE_AT} />
          </Sequence>
        </AbsoluteFill>
        <Letterbox />
        {SFX.map((s, i) => (
          <Sequence key={i} from={s.at} durationInFrames={s.len} layout="none">
            <Audio
              src={staticFile(`${s.dir ?? "sfx"}/${s.file}.wav`)}
              volume={s.fade ? (lf: number) => (s.volume ?? 0.5) * interpolate(lf + s.at, s.fade as [number, number], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : (s.volume ?? 0.5)}
            />
          </Sequence>
        ))}
      </AbsoluteFill>
    </ThemeCtx.Provider>
  );
};
