// Tells the website which local agents really work at this moment (read by studio/web/lib/workers.mjs). One call of the model = one agent, nothing is made up.
/** crew(say, list of agents that will work, how many parts there are) -> run(id, fn) marks begin and end around the real work. close() always, also after an error */
export function crew(say, L, { of = L.length, done = 0 } = {}) {
  const A = L.map((a) => ({ state: "waiting", ...a })), tell = (list = A) => say({ type: "system", subtype: "agents", agents: list.map((a) => ({ ...a })), done, of });
  return { async run(id, fn) { const a = A.find((x) => x.id === id); if (a) { a.state = "working"; a.since = Date.now(); tell(); } try { const r = await fn(); if (a) { a.state = "done"; done++; } return r; } finally { if (a) { if (a.state !== "done") a.state = "waiting"; tell(); } } }, close: () => tell([]) };
}
