// The Model Context Protocol messages, the same for the tool server on this PC and the one with a login.
import { TOOLS, use } from "./tools.mjs"; import { Bad } from "./core.mjs"; import "./direct.mjs";
const ABOUT = "StudioCraft is the control panel of the animated YouTube channel Brickmind. Always look things up with these tools before answering a question about the channel, videos, projects or renders. All numbers are measured; if one is null, say why and never estimate it. Publishing, deleting and paying are not possible here: the person does that on the website.", V = ["2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25"];
export async function rpc(m, { who, claude, can, remote }) {
  if (m?.id === undefined) return null; const ok = (result) => ({ jsonrpc: "2.0", id: m.id, result }), no = (code, message) => ({ jsonrpc: "2.0", id: m.id, error: { code, message } });
  try {
    if (m.method === "initialize") return ok({ protocolVersion: V.includes(m.params?.protocolVersion) ? m.params.protocolVersion : "2025-06-18", capabilities: { tools: {} }, serverInfo: { name: "studiocraft", title: "StudioCraft", version: "2.0.0" }, instructions: ABOUT }); if (m.method === "ping") return ok({});
    if (m.method === "tools/list") return ok({ tools: Object.values(TOOLS).filter((t) => (!can || can.includes(t.need)) && !(claude && t.only)).map((t) => ({ name: claude ? t.as : t.name, description: t.about, inputSchema: t.schema, annotations: { readOnlyHint: t.need === "read", destructiveHint: false, openWorldHint: false }, ...(remote ? { _meta: { securitySchemes: [{ type: "oauth2", scopes: [t.need === "read" ? "studio.read" : "studio.make"] }] } } : {}) })) });
    if (m.method === "tools/call") try { const { _pictures = [], ...r } = await use(m.params?.name, m.params?.arguments || {}, who, can); return ok({ content: [{ type: "text", text: JSON.stringify(r, null, 1) }, ..._pictures.map((p) => ({ type: "image", data: p.jpg, mimeType: "image/jpeg" }))], structuredContent: r }); } catch (e) { return ok({ isError: true, content: [{ type: "text", text: e instanceof Bad ? e.message : `Something went wrong: ${e.message}` }], ...(remote && e.code === 403 ? { _meta: { "mcp/www_authenticate": [remote("insufficient_scope", "studio.make")] } } : {}) }); }
    return no(-32601, "not supported");
  } catch (e) { return no(-32603, e.message); }
}
