import { loadFont } from "@remotion/google-fonts/ComicNeue";

export const { fontFamily: FONT } = loadFont("normal", {
  weights: ["700"],
  subsets: ["latin"],
});

export const COLORS = {
  bg: "#06070b",
  floor: "#4a4a50",
  outline: "#6b6b73",
  ember: "#F2A93B",
  emberShade: "#C9801F",
  emberFeature: "#2a1a08",
  accent: "#8B5CFF",
  band: "#D64545",
  white: "#ffffff",
  lamp: "#ffd08a",
  moon: "#b9c6ff",
};

export const W = 1920;
export const H = 1080;
export const FLOOR_Y = 800;
export const BAR = 60;
