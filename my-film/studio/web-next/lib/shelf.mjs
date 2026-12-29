// What the person decided about a project: cancelled, archived, in the Trash, its own name. Every place that starts work asks here first, so a cancelled project stays cancelled.
import { db, q, one, run, get, Bad } from "./core.mjs"; import { isTest } from "./testfilms.mjs";
db.exec("create table if not exists projects(k text primary key, state text default '', name text default '', at integer, data text default '{}'); create table if not exists trash(id text primary key, k text, title text, kind text, state text, at integer, bytes integer, files integer, data text)");
const row = (k) => one("select * from projects where k=?", k || "");
export const shelf = (k) => row(k)?.state || "", nameOf = (k) => row(k)?.name || "";
export function put(k, o) { if (!row(k)) run("insert into projects(k,at) values(?,?)", k, Date.now()); run(`update projects set ${Object.keys(o).map((x) => `${x}=?`).join(",")},at=? where k=?`, ...Object.values(o), Date.now(), k); }
export const forget = (k) => run("delete from projects where k=?", k);
/** not shown in the lists: it is in the archive or in the Trash */
export const hidden = (k) => ["archived", "trashed"].includes(shelf(k));
/** test and example films are left out of the lists of the pages, unless Settings says "show test films". Only the lists: opening one by its name, stopping it and everything the programs do is untouched */
export const showTests = () => !!get("showtests", false), tucked = (k) => isTest(k) && !showTests(), onPage = (L, key) => (showTests() ? L : L.filter((x) => !isTest(key(x))));
const making = (f) => { try { return one("select state from makes where film=?", f)?.state || ""; } catch { return ""; } };
/** nothing may start for it until the person says so */
export const locked = (f) => (!f ? "" : shelf(f) === "trashed" ? "trashed" : making(f) === "cancelled" ? "cancelled" : "");
export function free(f) { const s = locked(f); if (s) throw new Bad(s === "trashed" ? "This project is in the Trash. Restore it first." : "This production was cancelled. Open its menu and press Continue first.", 409); }
/** a folder name that may come back from the Trash is not given to a new video */
export const reserved = (n) => !!one("select 1 from trash where k=?", n);
export const all = () => q("select * from projects");
