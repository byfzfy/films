#!/usr/bin/env node
// The worker's side of lib/desktop.mjs: a Claude session in the desktop app takes StudioCraft jobs with these commands (skill studiocraft-worker).
//   next              waits for a job without using the plan, takes it and prints where it stands. Run it in the background
//   check <id>        is the job still wanted? prints GO ON or CANCELLED
//   done <id> [file]  the answer: a text file, or a JSON file when the job asks for a fixed form (checked here)
//   fail <id> <why>   the job could not be done, said honestly
//   status            who works, what waits
import fs from "node:fs"; import { DIR, state, waiting, working } from "./lib/desktop.mjs";
const [cmd, id = "", ...rest] = process.argv.slice(2), session = process.env.CLAUDE_CODE_SESSION_ID, json = (p) => { try { return JSON.parse(fs.readFileSync(p, "utf8")); } catch { return null; } }, put = (p, o) => { fs.writeFileSync(`${p}.tmp`, JSON.stringify(o, null, 1)); fs.renameSync(`${p}.tmp`, p); };
const mine = () => { const r = working().find((x) => x.id === id); if (!r) { console.log(`CANCELLED: job ${id} was stopped, paused or is not known. Leave it as it is, change nothing more for it, and run next again.`); process.exit(3); } if (r.session !== session) { console.log("Another session has this job."); process.exit(3); } return r; };
if (cmd === "next") {
  if (!session) { console.log("This works only inside a Claude session of the desktop app."); process.exit(1); }
  const open_ = () => working().some((x) => x.session === session && !fs.existsSync(`${DIR}/done/${x.id}.json`)); for (let i = 0; i < 40 && working().some((x) => x.session === session) && !open_(); i++) await new Promise((ok) => setTimeout(ok, 250)); // the website needs a moment to fetch the answer
  if (open_()) { console.log(`You still have job ${working().find((x) => x.session === session).id}. Finish it with done or fail first.`); process.exit(1); }
  for (const d of ["wait", "work"]) for (const f of fs.readdirSync(`${DIR}/${d}`).filter((x) => x.endsWith(".json"))) { const r = json(`${DIR}/${d}/${f}`); if (r && ![...waiting(), ...working()].some((x) => x.id === r.id)) for (const x of [`${DIR}/${d}/${f}`, `${DIR}/work/${r.id}.md`]) fs.rmSync(x, { force: true }); } // what stopped jobs left behind
  const me = `${DIR}/workers/${session}.json`; let last = 0;
  for (;;) {
    if (Date.now() - last > 5000) { last = Date.now(); put(me, { session, pid: process.pid, beat: last }); }
    for (const r of waiting()) {
      const from = `${DIR}/wait/${r.id}.json`, own = `${DIR}/wait/${r.id}.${session.slice(0, 8)}`; try { fs.renameSync(from, own); } catch { continue; } // somebody else was faster
      const took = Date.now(), job = `${DIR}/work/${r.id}.md`, F = r.schema ? `\n\nANSWER FORM: write a JSON file to ${DIR}/answers/${r.id}.json that fits this JSON schema exactly, then: node studio/web/desktop.mjs done ${r.id} ${DIR}/answers/${r.id}.json\n${JSON.stringify(r.schema)}` : `\n\nWHEN YOU ARE FINISHED: write your short final answer to ${DIR}/answers/${r.id}.txt, then: node studio/web/desktop.mjs done ${r.id} ${DIR}/answers/${r.id}.txt`;
      fs.writeFileSync(job, `# StudioCraft job ${r.id}: ${r.title || ""}\n\nWork folder: ${r.cwd}\nCommands in this text are run from C:/Users/gabri/OneDrive/Escritorio/films/my-film.\n${r.tools ? `Use only these tools for the work: ${r.tools.join(", ")}.\n` : ""}${r.deny?.length ? `FORBIDDEN, also with other tools or commands: ${r.deny.join(", ")}\n` : ""}Never publish, upload, delete finished videos, change accounts or start other AI programs for this job. Before each large part run: node studio/web/desktop.mjs check ${r.id}\nIf it cannot be done: node studio/web/desktop.mjs fail ${r.id} "<why>"\n\n${r.rules ? `## Rules\n${r.rules}\n\n` : ""}## Task\n${r.prompt}${F}\n`);
      fs.rmSync(own, { force: true }); put(`${DIR}/work/${r.id}.json`, { id: r.id, pid: r.pid, at: r.at, title: r.title, schema: r.schema, session, took }); console.log(`JOB ${r.id}: ${r.title}\nRead the whole file ${job} and do what it says.`); process.exit(0);
    }
    await new Promise((ok) => setTimeout(ok, 700));
  }
} else if (cmd === "check") { mine(); console.log("GO ON"); }
else if (cmd === "done") {
  const r = mine(); let text = "", data; if (rest[0]) text = fs.readFileSync(rest[0], "utf8");
  if (r.schema) { try { data = JSON.parse(text); } catch (e) { console.log(`This is no valid JSON: ${e.message}. Repair the file and run done again.`); process.exit(1); } const Ajv = (await import("ajv")).default, v = new Ajv({ allErrors: true, strict: false }); if (!v.validate(r.schema, data)) { console.log(`The answer does not fit the form:\n${v.errors.slice(0, 12).map((e) => `${e.instancePath || "/"} ${e.message}`).join("\n")}\nRepair the file and run done again.`); process.exit(1); } }
  put(`${DIR}/done/${id}.json`, { ok: true, text: data === undefined ? text.slice(0, 20000) : "", data }); fs.rmSync(`${DIR}/work/${id}.md`, { force: true }); console.log("Handed over. Run next again in the background.");
} else if (cmd === "fail") { mine(); put(`${DIR}/done/${id}.json`, { ok: false, text: rest.join(" ") || "no reason given" }); console.log("Handed over as not done. Run next again in the background."); }
else console.log(JSON.stringify(state(), null, 1));
