// Makes a YouTube-ready master of a rendered film, with real audio mastering.
// Usage: node scripts/yt-export.mjs out/<name>.mp4 [--lufs -14] [--tp -1.5] [--fps 30]  ->  out/<name>-youtube.mp4
// Audio: two-pass EBU R128 loudnorm (measure, then linear correction) to -14 LUFS integrated,
// true peak ceiling -1.5 dBTP (stays under -1 dBTP after AAC encoding), 48 kHz.
// Prints before/after loudness so every export has evidence.
import { spawnSync } from "node:child_process";

const args = process.argv.slice(2);
const inp = args.find((a) => !a.startsWith("--") && !/^-?\d/.test(a));
if (!inp) {
  console.error("usage: node scripts/yt-export.mjs out/<name>.mp4 [--lufs -14] [--tp -1.5]");
  process.exit(1);
}
const opt = (k, d) => {
  const i = args.indexOf(k);
  return i >= 0 ? Number(args[i + 1]) : d;
};
const I = opt("--lufs", -14);
const TP = opt("--tp", -1.5);
const FPS = opt("--fps", 30);
const LRA = 11;
const out = inp.replace(/\.mp4$/, "-youtube.mp4");

const run = (a) => spawnSync("ffmpeg", a, { encoding: "utf8", maxBuffer: 64 * 1024 * 1024 });

// pass 1: measure
const m = run(["-hide_banner", "-nostats", "-i", inp, "-vn", "-af", `loudnorm=I=${I}:TP=${TP}:LRA=${LRA}:print_format=json`, "-f", "null", "-"]);
const json = JSON.parse(m.stderr.slice(m.stderr.lastIndexOf("{"), m.stderr.lastIndexOf("}") + 1));
console.log(`before: ${json.input_i} LUFS, true peak ${json.input_tp} dBTP, LRA ${json.input_lra}`);

// pass 2: linear loudnorm with measured values, then encode
const af = `loudnorm=I=${I}:TP=${TP}:LRA=${LRA}:measured_I=${json.input_i}:measured_TP=${json.input_tp}:measured_LRA=${json.input_lra}:measured_thresh=${json.input_thresh}:offset=${json.target_offset}:linear=true,aresample=48000`;
const enc = run([
  "-y", "-loglevel", "error", "-i", inp,
  "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high",
  "-vf", "scale=in_range=full:out_range=tv,format=yuv420p",
  "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
  "-r", String(FPS), "-g", String(Math.round(FPS / 2)), "-bf", "2",
  "-af", af, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out,
]);
if (enc.status !== 0) {
  console.error(enc.stderr);
  process.exit(enc.status ?? 1);
}

// verify the encoded file
const v = run(["-hide_banner", "-nostats", "-i", out, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]);
const s = v.stderr.slice(v.stderr.lastIndexOf("Summary:"));
const gi = s.match(/I:\s+(-?[\d.]+) LUFS/)?.[1];
const gp = s.match(/Peak:\s+(-?[\d.]+) dBFS/)?.[1];
console.log(`after:  ${gi} LUFS, true peak ${gp} dBTP  ->  ${out}`);
if (Number(gp) > -1) console.warn("WARNING: true peak above -1 dBTP");
