/** Test of the Three.js block engine (src/blocky): classroom, rain and arena in under five seconds, upright and wide. Not a film for upload. */
import React from "react";
import { Blocky, blockyMeta, planOf } from "../../blocky/Blocky";
import { Story } from "../../blocky/plan";
import tall from "./story.json";
import wide from "../blocky3-test-wide/story.json";

const S = { tall: tall as unknown as Story, wide: wide as unknown as Story };
export const Blocky3Test: React.FC<{ shape: "tall" | "wide" }> = ({ shape }) => <Blocky story={S[shape]} />;
export const blocky3TestMeta = ({ props }: { props: { shape: "tall" | "wide" } }) => blockyMeta(planOf(S[props.shape]));
