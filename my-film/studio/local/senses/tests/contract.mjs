// Sends ask.mjs the same questions the studio tools send agy, and reads the answers with the tools' own regexes.
// node studio/local/senses/tests/contract.mjs [name ...]     (run tests/run.py first: it makes the files)
import { spawnSync } from "node:child_process"; import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const HERE = path.dirname(fileURLToPath(import.meta.url)).replaceAll("\\", "/"), O = (process.env.SENSES_TESTS || "C:/Users/gabri/studio-cache/senses-tests"), ROOT = path.resolve(HERE, "../../../..").replaceAll("\\", "/");
const ff = (out, ...a) => { if (!fs.existsSync(out)) { const r = spawnSync("ffmpeg", ["-v", "error", "-y", ...a, out], { encoding: "utf8" }); if (r.status) throw new Error(r.stderr); } return out; };
const j = (re) => (t) => JSON.parse(t.match(re)[0]), OBJ = /\{[\s\S]*\}/, ARR = /\[[\s\S]*\]/;
const png = (n, i) => ff(`${O}/${n}.png`, "-ss", "1", "-i", `${O}/good${i}.mp4`, "-frames:v", "1");
const clip1 = ff(`${O}/clip1.wav`, "-i", `${O}/en.wav`), clip2 = ff(`${O}/clip2.wav`, "-i", `${O}/es.wav`), A = png("A", 0), B = png("B", 4);
const music = ff(`${O}/music.wav`, "-ss", "20", "-t", "20", "-i", `${ROOT}/public/audio/auto12242-mix.wav`);
const duel = ff(`${O}/duel.wav`, "-i", music, "-filter_complex", "[0]atrim=2:9,asetpts=PTS-STARTPTS[a];[0]atrim=9:12.5,asetpts=PTS-STARTPTS[x];[0]atrim=13.3:16.8,asetpts=PTS-STARTPTS[y];[x][y]concat=n=2:v=0:a=1[b];anullsrc=r=48000:cl=stereo,atrim=0:1.2[s];[a]aformat=channel_layouts=stereo[a2];[b]aformat=channel_layouts=stereo[b2];[a2][s][b2]concat=n=3:v=0:a=1");
// a watch copy like scene_review's: four scenes, the number in a black box; the third one stands still
const lab = (i) => `drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='${i}':x=14:y=12:fontsize=54:fontcolor=white:box=1:boxcolor=black:boxborderw=10`;
const watch = ff(`${O}/watch.mp4`, ...[0, 4, 1, 5].flatMap((i) => ["-t", "3", "-i", `${O}/good${i}.mp4`]), "-filter_complex", [1, 2, 3, 4].map((n, k) => `[${k}:v]scale=540:960:force_original_aspect_ratio=decrease,pad=540:960:-1:-1,fps=15${n === 3 ? ",loop=loop=44:size=1:start=0,trim=end_frame=45,setpts=N/15/TB" : ""},${lab(n)}[v${k}]`).join(";") + ";[v0][v1][v2][v3]concat=n=4:v=1:a=0[v];[0:a][1:a][2:a][3:a]concat=n=4:v=0:a=1[a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-c:a", "aac");
const sheet = ff(`${O}/sheet.png`, "-i", A, "-i", B, "-filter_complex", "[0]scale=216:384[a];[1]scale=216:384[b];[a][b]hstack", "-frames:v", "1");
const T = {
  receipt_words: [`Listen to this audio file: ${O}/en.wav . Reply on ONE line exactly: RECEIVED; duration=<seconds>; words=<all words that are spoken, in order>. If you cannot hear the file, reply exactly CANNOT_HEAR.`, (t) => /RECEIVED;\s*duration=\s*[\d.]+; words=.*robot/i.test(t)],
  receipt_tone: [`Listen to this audio file: ${O}/tone.wav . Reply on ONE line exactly: RECEIVED; duration=<seconds>; tone=<second at which the tone starts>.`, (t) => Math.abs(+t.match(/tone=\s*([\d.]+)/)[1] - 3.2) < 0.3],
  music: [`Listen to this audio file: ${music} . Is there MUSIC in it? Reply on ONE line exactly: MUSIC; start=<second>; end=<second>  or: NO_MUSIC .`, (t) => /^\W*MUSIC; start=[\d.]+; end=[\d.]+/m.test(t)],
  no_music: [`Listen to this audio file: ${O}/en.wav . Is there MUSIC in it? Reply on ONE line exactly: MUSIC; start=<second>; end=<second>  or: NO_MUSIC .`, (t) => /NO_MUSIC/.test(t)],
  stumble: [`Listen to this audio file: ${duel} . It holds two clips of seven seconds. Which one? Reply with exactly one character: 1, 2, or 0 when neither stumbles.`, (t) => t.match(/[012]/)[0] === "2"],
  listen: [`Listen to these 2 audio files: ${clip1} , ${clip2} . Judge how human. Answer with ONLY a JSON array, best first, one object per clip: {"clip": number, "human": 1-10, "expressive": 1-10, "clear": 1-10, "note": "max 12 words"}`, (t) => j(ARR)(t).length === 2],
  review: [`Listen to this audio file: ${music} . You are a strict film music editor. Answer ONLY with JSON: {"scores":{"music fits the story":n,"voice easy to understand":n,"effects and music together":n},"heard":["three things"],"problems":[{"t":second,"say":"what","fix":"what","big":1-3}]}.`, (t) => !!j(OBJ)(t).scores && /music found from/.test(t)],
  rank: [`Look at these pictures: ${A} , ${B} . They are possible covers. Do not run any commands. Answer with ONLY one JSON object: {"order": [letters, the one you would tap first at the front], "text": {letter: words}, "why_first": "under 25 words", "why_last": "under 25 words"}`, (t) => j(OBJ)(t).order.sort().join("") === "AB"],
  pair: [`Watch these two short clips from an animated YouTube Short: ${O}/good4.mp4 , ${O}/frozen.mp4 . They are two takes of the same moment. Which moves better? Do not run any commands. Answer with ONLY one JSON object: {"better": "A" or "B" or "tie", "defect_in_A": true or false, "defect_in_B": true or false, "why": "max 25 words"}`, (t) => j(OBJ)(t).better === "A" && !j(OBJ)(t).defect_in_A && j(OBJ)(t).defect_in_B],
  scenes: [`@${watch} Watch and listen to this cartoon draft. Name only faults you really see or hear. One line for each fault, exactly like this: SCENE number | KIND | what is wrong and where in the picture | sure 1-10. Then one last line: VOICE | score 1-10 for how human the narrator sounds | reason.`, (t) => /^\W*SCENE\W*3\W*\|\W*boring\W*\|\s*measured/im.test(t) && !/^\W*VOICE\W*\|\D*(\d+(?:\.\d+)?)[^|]*\|/im.test(t)],
  design: [`@${sheet} This sheet shows one small picture from every scene of one cartoon. Answer with exactly five lines and nothing else: PLACES | score 1-10 | biggest weakness. PROPS | score 1-10 | biggest weakness. SURFACES | score 1-10 | weakness. PEOPLE | score 1-10 | weakness. LIGHT | score 1-10 | weakness.`, (t) => (t.match(/^(PLACES|PROPS|SURFACES|PEOPLE|LIGHT) \| not measured \| model opinion:/gm) || []).length === 5 && ![...t.matchAll(/^\W*(PLACES|PROPS|SURFACES|PEOPLE|LIGHT)\W*\|\D*(\d+(?:\.\d+)?)[^|]*\|\s*(.+)/gim)].length],
  scores: [`@${O}/good4.mp4 ${fs.readFileSync(`${ROOT}/studio/knowledge/REVIEW_PROMPT.txt`, "utf8").replace(/\s+/g, " ")}`, (t) => { const s = t.toLowerCase(), g = (k) => s.match(new RegExp(`${k}[^0-9\\n]{0,12}(\\d+(?:\\.\\d+)?)`)); return /character design: not measured - model opinion:/.test(s) && ["character design", "character consistency", "animation movement", "facial acting", "body language", "camera", "lighting", "effects", "story clarity", "emotional impact", "editing and pace", "captions", "voice", "music and sound", "overall"].every((k) => !g(k)); }],
  missing_file: [`Look at ${O}/nothing_here.png`, (t, r) => r.status === 2 && !t],
};
const want = process.argv.slice(2); let ok = 0, n = 0;
for (const [name, [p, good]] of Object.entries(T)) {
  if (want.length && !want.includes(name)) continue;
  const t0 = Date.now(), r = spawnSync("node", [`${HERE}/../ask.mjs`, "--add-dir", O, "--settings", "{}", "-p", p], { encoding: "utf8", env: { ...process.env, STUDIO_ASK_SECONDS: "500" } });
  let pass = false; try { pass = !!good(r.stdout, r); } catch { /* wrong shape */ } n++; ok += pass;
  fs.writeFileSync(`${O}/answer_${name}.txt`, r.stdout + "\n--- stderr\n" + r.stderr);
  console.log(`${pass ? "ok  " : "FAIL"} ${name.padEnd(14)} ${((Date.now() - t0) / 1000).toFixed(1)} s ${pass ? "" : (r.stdout || r.stderr).slice(0, 300).replaceAll("\n", " / ")}`);
}
console.log(`${ok} of ${n} answers usable`);
