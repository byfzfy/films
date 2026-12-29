#!/usr/bin/env node
// StudioCraft's tools for an assistant on this PC (Model Context Protocol over standard input and output). ChatGPT starts it by itself; the website starts it for Claude.
import readline from "node:readline"; process.removeAllListeners("warning"); process.on("warning", () => {}); console.log = console.error;
const CLAUDE = process.env.STUDIO_CALLER === "claude", WHO = CLAUDE ? "Claude" : "ChatGPT"; const { set } = await import("./lib/core.mjs"), { rpc } = await import("./lib/rpc.mjs"); const say = (m) => process.stdout.write(JSON.stringify(m) + "\n");
readline.createInterface({ input: process.stdin }).on("line", async (l) => { let m; try { m = JSON.parse(l); } catch { return say({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "not JSON" } }); } if (m.method === "tools/call" && !CLAUDE) set("chatgpt", Date.now()); const r = await rpc(m, { who: WHO, claude: CLAUDE }); if (r) say(r); }).on("close", () => process.exit(0));
