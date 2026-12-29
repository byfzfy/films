import { interpolate, spring } from "remotion";
import { BIG_JUMP, HIT_AT, JUMP_STARTS, jump } from "../test/TestFilm";
import { FLOOR_Y } from "../../components/theme";

export type State = ReturnType<typeof getState>;

/** The same 10-second story as the test film, as plain numbers every style can draw. */
export const getState = (frame: number) => {
  const lampBase = frame < 8 ? 0 : interpolate(frame, [8, 18], [0.5, 1], { extrapolateRight: "clamp" });
  const flicker = frame < 8 ? 0 : 1 - (frame < 40 ? 0.18 : 0.04) * Math.abs(Math.sin(frame * 1.9));
  const lamp = lampBase * flicker;

  const echoIn = spring({ frame: frame - 150, fps: 30, config: { damping: 14, stiffness: 60 } });
  const echoOut = interpolate(frame, [HIT_AT, HIT_AT + 8], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const echoScale = frame < 150 ? 0 : (0.2 + 1.15 * echoIn) * echoOut;

  const day2 = frame >= 150;
  let ey = FLOOR_Y;
  let sx = 1;
  let sy = 1;
  let arms = 8;
  let brow = frame < 60 ? 0.3 : -0.5;
  let mouth = 0.1;
  let lean = 0;
  let breath = 1;
  let look = 0.3;

  for (const s of JUMP_STARTS) {
    const j = jump(frame, s, 130);
    if (j) {
      ey = FLOOR_Y + j.y;
      sx = j.sx;
      sy = j.sy;
      arms = j.arms;
      brow = -0.7;
      mouth = -0.2;
    }
  }
  if (day2) {
    brow = 0.9;
    mouth = -0.7;
    lean = 5;
    breath = 2.2;
    arms = 6;
    sy = 0.97;
    look = 0.6;
    const j = jump(frame, BIG_JUMP, 160);
    if (j) {
      ey = FLOOR_Y + j.y;
      sx = j.sx;
      sy = j.sy;
      arms = j.arms;
      lean = 0;
      brow = -1;
      mouth = -0.4;
    }
    if (frame >= HIT_AT + 9) {
      brow = -0.8;
      mouth = 0.3;
      lean = 0;
      sy = 1;
      arms = 14;
      breath = 1.4;
    }
  }

  const push = interpolate(frame, [150, HIT_AT], [1, 1.07], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const shakeT = frame - HIT_AT;
  const shake = shakeT >= 0 && shakeT < 9 ? (1 - shakeT / 9) * 12 : 0;
  const shx = Math.sin(frame * 7.1) * shake;
  const shy = Math.cos(frame * 9.3) * shake;
  const intro = interpolate(frame, [0, 12], [0, 1], { extrapolateRight: "clamp" });

  return { lamp, echoScale, day2, ex: 760, ey, sx, sy, arms, brow, mouth, lean, breath, look, push, shx, shy, intro, lampX: 1400, echoX: 1060 };
};
