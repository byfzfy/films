// Captions, counters and labels of a stick film, written by a program: no AI is needed for this step.
//   node studio/local/forms/overlay.mjs <film> [--y 1370] [--keys "s1:fall,one s2:again"]
import fs from "node:fs"; import { pathToFileURL } from "node:url";
export function overlay(film, { y, keys = {}, root = process.cwd() } = {}) {
  if (!/^[a-z][a-z0-9]*$/.test(film)) throw new Error("the film name has small letters and digits only"); const dir = `${root}/src/films/${film}`, R = JSON.parse(fs.readFileSync(`${dir}/render.json`, "utf8")), F = JSON.parse(fs.readFileSync(`${dir}/film.json`, "utf8")), id = R.composition, name = id.replace(/-/g, "").replace(/^./, (c) => c.toUpperCase()), FR = `${film.toUpperCase()}_FRAMES`, wide = !!F.wide, file = `${dir}/${name}.tsx`;
  for (const k of Object.keys(keys)) if (!F.lines.some((l) => l.id === k)) throw new Error(`there is no line ${k}`); if (y && (y < 200 || y > (wide ? 960 : 1440))) throw new Error("the captions would leave the safe area");
  fs.writeFileSync(file, `import React from "react";
import { AbsoluteFill, getStaticFiles } from "remotion";
import { Captions } from "../../studio/Captions";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import film from "./film.json";
/** Captions and counters of ${film}. Pictures: studio/blender/${film}. Written by studio/local/forms/overlay.mjs */
const D = film as unknown as StickData;
export const ${FR} = D.total;
export const ${name}: React.FC<StickProps> = ({ sound = true, plate, ...p }) => {
  // before the first drawing there is no picture and no mix: the words stand on a plain ground, so that they can be checked
  const have = React.useMemo(() => new Set(plate ? [] : getStaticFiles().map((q) => q.name.replace(/\\\\/g, "/"))), [plate]), bare = !plate && !have.has("life/${film}.mp4"), mix = !!plate || have.has("audio/${film}-mix.wav");
  if (bare) return <AbsoluteFill style={{ backgroundColor: "#2b3360" }}><Captions lines={D.lines} y={${y || (wide ? 930 : 1370)}} keys={${JSON.stringify(keys)}} /></AbsoluteFill>;
  return <StickFilm film={D} name="${film}"${y ? ` capY={${y}}` : ""} keys={${JSON.stringify(keys)}} {...p} plate={plate} sound={sound && mix} />;
};
`);
  const rt = `${root}/src/Root.tsx`; let t = fs.readFileSync(rt, "utf8"); const nl = t.includes("\r\n") ? "\r\n" : "\n";
  if (!t.includes(`./films/${film}/${name}"`)) { const I = [...t.matchAll(/^import .*$/gm)].at(-1); t = `${t.slice(0, I.index + I[0].length)}${nl}import { ${name}, ${FR} } from "./films/${film}/${name}";${t.slice(I.index + I[0].length)}`; }
  if (!t.includes(`id="${id}"`)) { const C = [...t.matchAll(/^\s*<Composition id="[^"]+" component=\{\w+Short\}.*\/>\s*$/gm)].at(-1); if (!C) throw new Error("no place found in src/Root.tsx"); const pad = C[0].match(/^\s*/)[0].replace(/^[\r\n]+/, ""), a = C.index + C[0].trimEnd().length; t = `${t.slice(0, a)}${nl}${pad}<Composition id="${id}" component={${name}} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((${FR} * fps) / 30) }; }} durationInFrames={${FR} * 2} fps={60} width={${wide ? 1920 : 1080}} height={${wide ? 1080 : 1920}} defaultProps={{ sound: true, captions: true, fps: 60 }} />${t.slice(a)}`; }
  fs.writeFileSync(`${rt}.new`, t); fs.renameSync(`${rt}.new`, rt); return { file, id };
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) { const a = process.argv.slice(2), f = (k) => (a.includes(k) ? a[a.indexOf(k) + 1] : undefined); try { const K = Object.fromEntries((f("--keys") || "").split(/\s+/).filter(Boolean).map((x) => [x.split(":")[0], x.split(":")[1].split(",")])); const r = overlay(a[0], { y: +f("--y") || undefined, keys: K }); console.log(`written: ${r.file}, ${r.id} is in src/Root.tsx. Now look: node studio/web/cli.mjs still ${a[0]} 30`); } catch (e) { console.error(e.message); process.exitCode = 1; } }
