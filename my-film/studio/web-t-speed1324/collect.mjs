// node studio/web/collect.mjs <film> sources|words : the two research steps of a new video
import { collect, words } from "./lib/evidence.mjs";
const [f, what] = process.argv.slice(2); if (!/^[a-z][\w-]*$/.test(f || "")) { console.log("which film?"); process.exit(2); } await (what === "words" ? words(f) : collect(f)); process.exit(0);
