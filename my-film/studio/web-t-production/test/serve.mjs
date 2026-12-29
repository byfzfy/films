// The website with the data of the last improve test, on port 4866: for looking at rare pages (stopped, failed). No Claude, no internet, nothing of the real studio is touched.
import fs from "node:fs"; import { DatabaseSync } from "node:sqlite";
const D = "D:/studio/web-data-improve-test"; if (!fs.existsSync(`${D}/studio.db`)) throw new Error("run test/improve.mjs first"); fs.writeFileSync(`${D}/mood.json`, JSON.stringify({ wait: 2500 }));
Object.assign(process.env, { STUDIO_WEB_PORT: "4866", STUDIO_WEB_DATA: D, STUDIO_IDEAS: `${D}/ideas.json`, STUDIO_LESSONS: `${D}/lessons.json`, STUDIO_DAILY_OUT: `${D}/reports`, STUDIO_THINK: new URL("./think-improve.mjs", import.meta.url).href, STUDIO_BLOCKY: `${D}/ready.json`, STUDIO_QUIET: "1" });
await import("../server.mjs");
