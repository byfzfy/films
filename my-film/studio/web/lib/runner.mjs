// Runs one job and writes down how it ended. Separate from the website, so a website restart never kills a render.
import { spawn } from "node:child_process"; import fs from "node:fs";
const S = JSON.parse(fs.readFileSync(process.argv[2], "utf8")), out = fs.openSync(S.log, "a"), end = (r) => { fs.writeFileSync(S.result + ".tmp", JSON.stringify(r)); fs.renameSync(S.result + ".tmp", S.result); process.exit(0); };
const env = { ...process.env, PYTHONIOENCODING: "utf-8", ...(S.env || {}) }; for (const k of S.env?.CLEAN ? Object.keys(env) : []) if (/^(CLAUDE|ANTHROPIC)/i.test(k) && !(k in S.env)) delete env[k]; delete env.CLEAN;
const p = spawn(S.cmd, S.args, { cwd: S.cwd, env, windowsHide: true, stdio: [S.input == null ? "ignore" : "pipe", out, out] }); p.on("error", (e) => { fs.appendFileSync(S.log, String(e)); end({ code: -1, error: e.message }); }); if (S.input != null) { p.stdin.on("error", () => {}); p.stdin.end(S.input); } p.on("close", (code) => end({ code }));
