export const models = {
  "gemini-4-neon-high": "Gemini Neon (High)",
  "gemini-4-neon-xhigh": "Gemini Neon (XHigh)",
  "gemini-4-neon-medium": "Gemini Neon (Medium)",
  "gemini-4-neon-low": "Gemini Neon (Low)",
  "gemini-4-carbon-medium": "Gemini Carbon (Medium)",
  "gemini-4-carbon-high": "Gemini Carbon (High)",
  "gemini-4-carbon-low": "Gemini Carbon (Low)",
  "gemini-helium-high": "Gemini Helium (High)",
  "gemini-helium-xhigh": "Gemini Helium (XHigh)",
  "gemini-helium-medium": "Gemini Helium (Medium)",
  "gemini-helium-low": "Gemini Helium (Low)",
  "gemini-4-hydrogen-high": "Gemini Hydrogen (High)",
  "gemini-4-hydrogen-xhigh": "Gemini Hydrogen (XHigh)",
  "gemini-4-hydrogen-medium": "Gemini Hydrogen (Medium)",
  "gemini-4-hydrogen-low": "Gemini Hydrogen (Low)",
  "gemini-pro-orchestrator-neon": "Orchestrator (Neon)",
  "gemini-pro-orchestrator": "Orchestrator (Carbon)",
  "claude-opus-5-5-low": "Claude Opus 5.5 (Low)",
  "claude-opus-5-5-medium": "Claude Opus 5.5 (Medium)",
  "claude-opus-5-5-high": "Claude Opus 5.5 (High)",
  "claude-sonnet-5-5-low": "Claude Sonnet 5.5 (Low)",
  "claude-sonnet-5-5-medium": "Claude Sonnet 5.5 (Medium)",
  "claude-sonnet-5-5-high": "Claude Sonnet 5.5 (High)"
};
export const nativeModels={
  "desktop":"Claude desktop app (your signed-in account)",
  "claude-sonnet-5-6":"Claude Sonnet 5.6",
  "claude-opus-5-6":"Claude Opus 5.6",
  "sonnet":"Sonnet (account default)",
  "opus":"Opus (account default)",
  "haiku":"Haiku (account default)"
};
export const defaultEngine="code:desktop",CHATGPT="code:chatgpt",LOCAL="code:local";
/** who really does the work of an engine, in plain words. "claude-..." and "gemini-..." ids both run through Antigravity, not through your Claude account */
export const isDesktop=id=>id==="code:desktop";
export const providerOf=id=>id===CHATGPT?"ChatGPT (Codex)":id===LOCAL?"Local AI (this PC)":isDesktop(id)?"Claude (desktop app)":nativeId(id)?"Claude (command line)":Object.hasOwn(models,id||"")?(id.startsWith("gemini")?"Gemini":"Claude")+" through Antigravity":"";
export const nativeId=id=>typeof id==="string" && id.startsWith("code:") && Object.hasOwn(nativeModels,id.slice(5)) ? id.slice(5):null;
