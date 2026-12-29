import {get} from "./core.mjs";
import {nativeModels} from "./engines.mjs";
export const defaults=()=>get("studio-models", {});
/** questions and chats without a film: through the desktop app, or through the command line */
export const viaDesktop=()=>(defaults().native||"desktop")==="desktop";
export const argsFor=id=>["--model",id,"--settings",JSON.stringify({switchModelsOnFlag:false})];
export const pinsFor=id=>({...Object.fromEntries(["HAIKU","SONNET","OPUS","FABLE"].map(k=>["ANTHROPIC_DEFAULT_"+k+"_MODEL",id])),ANTHROPIC_SMALL_FAST_MODEL:id,CLAUDE_CODE_SUBAGENT_MODEL:id});
export let MODEL, ARGS, PINS;
export function refreshModel(){
  const id=defaults().native;
  MODEL=id!=="desktop"&&Object.hasOwn(nativeModels,id)?id:"claude-opus-5-6";
  ARGS=argsFor(MODEL);
  PINS=pinsFor(MODEL);
}
refreshModel();
/** the surroundings of a run: nothing of the Claude app that started us, no key of a paid account, and the lines above */
export const env = () => { const e = {}; for (const [k, v] of Object.entries(process.env)) if (!/^(CLAUDE|ANTHROPIC)/i.test(k)) e[k] = v; return { ...e, ...PINS }; };
/** claude-opus-5-6[1m] and claude-opus-5-6 are the same model */ export const bare = (m) => String(m || "").replace(/\[.*$/, ""), isOurs = (m) => bare(m) === MODEL;
export const nameOf = (m) => bare(m).replace(/^claude-/, "").replace(/-(\d+)-(\d+).*$/, " $1.$2").replace(/^./, (c) => c.toUpperCase());
