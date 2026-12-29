// The one place that says which Claude works for StudioCraft. Everything that starts Claude takes its model, its settings and its surroundings from here.
// The full name is needed: "opus" and "best" end in an older model (measured 2026-12-24). When a newer Opus comes out, change this one line.
export const MODEL = "claude-opus-5-6";
/** for every start. Claude may never change to another model by itself: it stops instead */
export const ARGS = ["--model", MODEL, "--settings", JSON.stringify({ switchModelsOnFlag: false })];
/** The program uses small helpers of its own, for reading web pages and for agents that ask for "haiku" or "sonnet". Without these lines they were Haiku (measured 2026-12-24) */
export const PINS = { ...Object.fromEntries(["HAIKU", "SONNET", "OPUS", "FABLE"].map((k) => [`ANTHROPIC_DEFAULT_${k}_MODEL`, MODEL])), ANTHROPIC_SMALL_FAST_MODEL: MODEL, CLAUDE_CODE_SUBAGENT_MODEL: MODEL };
/** the surroundings of a run: nothing of the Claude app that started us, no key of a paid account, and the lines above */
export const env = () => { const e = {}; for (const [k, v] of Object.entries(process.env)) if (!/^(CLAUDE|ANTHROPIC)/i.test(k)) e[k] = v; return { ...e, ...PINS }; };
/** claude-opus-5-6[1m] and claude-opus-5-6 are the same model */ export const bare = (m) => String(m || "").replace(/\[.*$/, ""), isOurs = (m) => bare(m) === MODEL;
export const nameOf = (m) => bare(m).replace(/^claude-/, "").replace(/-(\d+)-(\d+).*$/, " $1.$2").replace(/^./, (c) => c.toUpperCase());
