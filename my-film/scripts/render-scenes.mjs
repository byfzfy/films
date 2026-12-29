// Per-scene cached render for a Remotion film. Each shot renders to its own file, named by a hash of the
// sources and its frame range. Unchanged shots are reused. Then video is joined and the audio mix rendered.
// Usage: node scripts/render-scenes.mjs <compId> <outDir> <hashGlobsComma> <cutsComma> <total> [--props json]
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, readdirSync, statSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const [comp, outDir, srcList, cutList, totalS] = process.argv.slice(2);
const props = process.argv.includes("--props") ? process.argv[process.argv.indexOf("--props") + 1] : null;
const total = Number(totalS);
const cuts = [...cutList.split(",").map(Number), total];
const walk = (p) => (statSync(p).isDirectory() ? readdirSync(p).flatMap((f) => walk(join(p, f))) : [p]);
const h = createHash("sha256");
for (const f of srcList.split(",").flatMap(walk).sort()) h.update(f).update(readFileSync(f));
const srcHash = h.digest("hex").slice(0, 10);
mkdirSync(join(outDir, "scenes"), { recursive: true });
const npx = process.platform === "win32" ? "npx.cmd" : "npx";
const run = (args) => execFileSync(npx, args, { stdio: "inherit", shell: process.platform === "win32" });

const bundle = join(outDir, "bundle");
run(["remotion", "bundle", "--out-dir", bundle, "--log=error"]);
const list = [];
for (let i = 0; i < cuts.length - 1; i++) {
  const [a, b] = [cuts[i], cuts[i + 1] - 1];
  const file = join(outDir, "scenes", `shot${String(i + 1).padStart(2, "0")}_${a}-${b}_${srcHash}.mp4`);
  if (existsSync(file)) console.log(`cached  ${file}`);
  else {
    console.log(`render  ${file}`);
    run(["remotion", "render", bundle, comp, file, `--frames=${a}-${b}`, "--muted", "--crf=16", "--log=error", "--concurrency=6"]);
  }
  list.push(`file '${file.replace(/\\/g, "/").split("/").pop()}'`);
}
writeFileSync(join(outDir, "scenes", "concat.txt"), list.join("\n"));
const audio = join(outDir, `audio_${props ? "stem" : "mix"}.wav`);
run(["remotion", "render", bundle, comp, audio, "--codec=wav", "--log=error", ...(props ? ["--props", props] : [])]);
console.log(JSON.stringify({ srcHash, scenes: list.length, audio }));
