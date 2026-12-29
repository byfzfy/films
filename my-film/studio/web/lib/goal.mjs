// What YouTube asks before a channel earns from ads. One place, because the numbers double on 1 February 2027:
// YouTube Help "Changes to the YouTube Partner Program", support.google.com/youtube/answer/12843009, read 2026-12-25.
// Only channels already in the programme are clearly kept. The page does not say what happens to a channel that has only applied by then.
export const SWITCH = Date.parse("2027-02-01T00:00:00-08:00"), SOURCE = "support.google.com/youtube/answer/12843009", READ = "2026-12-25";
const OLD = { hours: 4000, shorts: 1e7 }, NEW = { hours: 8000, shorts: 2e7 }, n = (x) => x.toLocaleString("en");
/** early access did not change. It opens fan support and shopping, not the money from ads */ export const EARLY = { subs: 500, videos: 3, hours: 3000, shorts: 3e6 };
export const need = (t = Date.now()) => ({ subs: 1000, ...(t < SWITCH ? OLD : NEW) });
export const hours = (t) => n(need(t).hours);
/** for whoever plans or judges a film */ export const line = (t = Date.now()) => `${hours(t)} qualified watch hours${t < SWITCH ? ` (${n(NEW.hours)} from 1 February 2027)` : ""}`;
/** for the pages */ export const show = (t = Date.now()) => ({ ...need(t), early: EARLY, next: t < SWITCH ? { ...NEW, from: SWITCH, days: Math.ceil((SWITCH - t) / 864e5) } : null, source: SOURCE, read: READ });
