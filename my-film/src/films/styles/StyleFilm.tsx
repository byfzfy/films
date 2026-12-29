import React from "react";
import { AbsoluteFill, Sequence, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { DayCounter, Flash, Letterbox, Narrator, RepPop, ShadowLine, SpeedLines, Theme, ThemeCtx, TitleCard } from "../../components/UI";
import { HIT_AT, JUMP_STARTS, SFX, TEST_FILM_FRAMES, TITLE_AT } from "../test/TestFilm";
import { State, getState } from "./state";

export type WorldProps = { frame: number; s: State };

export type StyleDef = {
  World: React.FC<WorldProps>;
  theme: Theme;
  /** CSS applied to everything except the black bars (e.g. the pixel filter). */
  containerStyle?: React.CSSProperties;
  /** Extra layer above the picture (film grain, paper texture...). */
  Overlay?: React.FC<{ frame: number }>;
  /** Draw the world on every Nth frame (2 = "on twos", 3 = stop-motion). */
  step?: number;
  /** Elements that must live in the page once (SVG filter definitions). */
  Defs?: React.FC;
};

/** One film, any style: same story, same timing, same sounds. Only the drawing changes. */
export const makeStyleFilm = (def: StyleDef): React.FC => {
  const { World, theme, containerStyle, Overlay, step = 1, Defs } = def;
  const Film: React.FC = () => {
    const frame = useCurrentFrame();
    const wf = Math.floor(frame / step) * step;
    const s = getState(wf);
    return (
      <ThemeCtx.Provider value={theme}>
        <AbsoluteFill style={{ background: "#000" }}>
          {Defs && <Defs />}
          <AbsoluteFill style={containerStyle}>
            {frame < TITLE_AT && (
              <AbsoluteFill style={{ opacity: s.intro }}>
                <World frame={wf} s={s} />
                {Overlay && <Overlay frame={frame} />}
                <DayCounter frame={frame} day={frame >= 150 ? 2 : 1} changedAt={150} />
                <Narrator frame={frame} from={20} to={82} text="Day one. He starts small." />
                <Narrator frame={frame} from={152} to={198} text="But the voice wakes up too." />
                {JUMP_STARTS.map((j, i) => (
                  <RepPop key={j} frame={frame} at={j + 21} text={String(i + 1)} x={s.ex + 190} y={380} />
                ))}
                <ShadowLine frame={frame} from={166} to={196} text="Quit." x={1250} y={300} />
                <SpeedLines frame={frame} at={HIT_AT} cx={760} cy={600} />
                <Flash frame={frame} at={HIT_AT} />
              </AbsoluteFill>
            )}
            <Sequence from={TITLE_AT}>
              <TitleCard frame={frame - TITLE_AT} word="RISE" whiteLine="Start anyway." accentLine="Day two." fadeOutFrom={80} length={TEST_FILM_FRAMES - TITLE_AT} />
            </Sequence>
          </AbsoluteFill>
          <Letterbox />
          {SFX.map((sfx, i) => (
            <Sequence key={i} from={sfx.at} layout="none">
              <Audio src={staticFile(`sfx/${sfx.file}.wav`)} volume={sfx.volume} />
            </Sequence>
          ))}
        </AbsoluteFill>
      </ThemeCtx.Provider>
    );
  };
  return Film;
};
