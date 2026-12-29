// Our own test and example films. This is the only place that knows them. A real film is never on this list: auto12232, blocky3-test and all others stay visible.
const ONE = new Set(["blockytest", "blockydrive", "blockywide", "abnew", "abold", "auto1223", "enginetest"]);
/** k: the name of a film folder, a project or a folder of a finished video */
export const isTest = (k) => { const n = String(k || "").replace(/-(final|deliver)$/, ""); return /^(zz|blockyclassic)/.test(n) || ONE.has(n); };
