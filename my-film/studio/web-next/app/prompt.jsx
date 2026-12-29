// The big text boxes: "Story idea or wish", the idea of one kind of video, and what should be better about an idea. One box everywhere.
// Nothing is ever cut. What you write is on this device at once and on the computer a second later, so it survives a reload, a crash and a change from the phone to the PC.
import { useEffect, useId, useLayoutEffect, useRef, useState } from "react"; import { Dialog as D } from "radix-ui"; import { Check, CloudOff, Eraser, FileUp, History, LoaderCircle, Maximize2, Trash2, TriangleAlert, Undo2 } from "lucide-react";
import { ago, api, film, useApp, useLive } from "./kit.jsx"; import { Btn, Dialog, Icon, useSmall } from "./ui.jsx"; import { LIMIT } from "../lib/recipes.mjs"; import "./css/prompt.css";

const n_ = (x) => x.toLocaleString("en"), ME = Math.random().toString(36).slice(2, 10), KEY = (b) => `sc-prompt-${b}`, MOST = 4e6, chars = (n) => `${n_(n)} ${n === 1 ? "character" : "characters"}`;
/** how much too long, in words. Empty when it fits */ export const tooLong = (n) => (n > LIMIT ? `${chars(n - LIMIT)} too many. Nothing is cut, but it can only be sent when it is shorter.` : "");
const read = (b) => { try { return JSON.parse(localStorage.getItem(KEY(b))); } catch { return null; } };

// ---- one box: it lives on when the page is left, so a text that is still on its way is never lost
const ALL = new Map(); let gone = 0; const box = (k) => { if (!ALL.has(k)) ALL.set(k, new Box(k)); return ALL.get(k); };
class Box {
  constructor(k) {
    this.k = k; this.subs = new Set(); this.life = gone; this.typing = 0; /* rev: anything changed. gen: another text took the place */ this.rev = 0; this.gen = 0; const o = read(k) || {};
    Object.assign(this, { t: o.t || "", id: o.id ?? null, at: o.at ?? null, /* is exactly this text on the computer? */ ok: o.ok ?? true, /* texts that still have to reach the list of earlier ones */ out: o.out || [], given: o.given || "", undo: null, list: null, note: "", wrong: false, here: true, ready: false });
    if (/^improve-/.test(k)) { /* the older version of this box kept its text under another name: taken over once */ let was = ""; try { was = JSON.parse(localStorage.getItem(`pg-${k}`)) || ""; } catch { /* nothing there */ } if (typeof was === "string" && was.trim()) { if (this.t.trim() && this.t !== was) this.out.push({ text: was }); else Object.assign(this, { t: was, id: null, at: null, ok: false }); } if (this.keep()) try { localStorage.removeItem(`pg-${k}`); } catch { /* private window */ } }
  }
  tell() { this.subs.forEach((f) => f((x) => x + 1)); }
  keep() { if (this.life !== gone) return false; try { if (!this.t && !this.out.length && this.ok && !this.given) localStorage.removeItem(KEY(this.k)); else localStorage.setItem(KEY(this.k), JSON.stringify({ t: this.t, id: this.id, at: this.at, ok: this.ok, out: this.out, given: this.given })); this.here = true; } catch { this.here = false; } return this.here; }
  /** Saved, Saved on this device only, Not saved */
  get state() { return this.ok && !this.out.length ? (this.t.trim() ? "saved" : "") : this.wrong ? (this.here ? "device" : "not") : "saving"; }
  type(t) { if (t === this.t) return; this.rev++; this.t = t; this.ok = false; this.note = ""; this.keep(); this.tell(); this.soon(); }
  soon(ms = 900) { clearTimeout(this.timer); this.timer = setTimeout(() => this.send(), ms); }
  /** another text takes the place of this one: what was there goes to the earlier ones first, and can come back with Undo */
  swap(t, what) { const was = this.t; this.rev++; this.gen++; if (was.trim() && !this.ok) this.out.push({ text: was, id: this.id, base: this.at }); this.undo = what && was.trim() ? { t: was, what } : null; Object.assign(this, { t, id: null, at: null, ok: false, note: "" }); this.keep(); this.tell(); this.soon(0); }
  /** the cursor left the box: what another device did meanwhile may come in now */
  rest() { this.typing = 0; if (!this.ok) this.soon(0); else if (this.missed) { this.missed = 0; this.look(); } }
  back() { const u = this.undo; if (u) this.swap(u.t, ""); }
  /** everything to the computer, one after the other. true = it is there */
  send() { clearTimeout(this.timer); return (this.run ||= this.go().finally(() => { this.run = null; if (this.life === gone && !this.wrong && (!this.ok || this.out.length)) this.soon(300); })); }
  async go() {
    const post = (b) => api("drafts", { box: this.k, from: ME, ...b }, true).finally(() => this.rev++);
    try {
      while (this.out.length) { const o = this.out[0]; await post(o.used ? { do: "used", ...o } : { do: "save", aside: true, ...o }); if (this.life !== gone) return false; this.out.shift(); this.keep(); }
      if (!this.ok) { const t = this.t, g = this.gen, r = t.trim() ? await post({ do: "save", id: this.id, base: this.at, text: t }) : (await post({ do: "empty" }), { id: null, at: null }); if (this.life !== gone) return false; if (this.gen === g) { this.id = r.id; this.at = r.at; if (this.t === t) this.ok = true; } if (r.split) this.note = "This text was changed on another device too. Both are kept: the other one is under Previous drafts."; }
      this.wrong = false; this.keep(); this.tell(); return this.ok;
    } catch (e) { if (this.life !== gone) return false; /* too long to keep is not a problem of the connection */ if (e.message && !e.offline && this.t.length > MOST) this.note = e.message; this.wrong = true; this.keep(); this.tell(); this.soon(8000); return false; }
  }
  /** what the computer has. A text that is not saved yet always stays: the other one is in the list of drafts */
  async look() {
    const v = this.rev; let d; try { d = await api(`drafts?box=${encodeURIComponent(this.k)}`); } catch { this.ready = true; return this.tell(); } if (this.life !== gone) return; this.list = d.list; this.ready = true; const s = d.now;
    /* asked before something changed here: this answer is old, so it is asked again */ if (this.rev !== v || this.run) { this.tell(); clearTimeout(this.later); this.later = setTimeout(() => this.life === gone && this.look(), 400); return; }
    if (this.typing || this.out.length) { this.missed = this.typing; this.tell(); if (!this.ok || this.out.length) this.soon(300); return; }
    if (!this.ok) { if (!this.t.trim() && s && s.id !== this.id) this.take(s); else this.soon(0); }
    else if (s) { if (s.text !== this.t || s.id !== this.id) this.take(s); else this.at = s.at; }
    else if (this.t.trim()) { /* emptied or sent on another device. When the computer does not know this text at all, it is given to it again */ if (d.list.some((x) => x.id === this.id)) this.take({ id: null, at: null, text: "" }); else { Object.assign(this, { ok: false, id: null, at: null }); this.soon(0); } }
    this.keep(); this.tell();
  }
  take(s) { this.rev++; this.gen++; Object.assign(this, { t: s.text, id: s.id, at: s.at, ok: true, undo: null }); }
  /** a start text from another page (an idea from the list): put in once, not again after every reload */
  give(t) { if (!t || t === this.given) return; this.given = t; if (t !== this.t) this.swap(t, "Undo"); else this.keep(); }
  /** the video was really started with this text: only now the box is emptied. Words written meanwhile stay */
  sent(t, f) { this.rev++; this.gen++; const same = this.t === t; if (t.trim()) this.out.push({ used: true, text: t, id: same || this.id ? this.id : null, film: f || null }); Object.assign(this, { undo: null, given: "" }); if (same) Object.assign(this, { t: "", id: null, at: null, ok: true }); else Object.assign(this, { id: null, at: null, ok: false }); this.keep(); this.tell(); return this.send(); }
}
addEventListener("online", () => ALL.forEach((b) => b.wrong && b.soon(0))); addEventListener("pagehide", () => ALL.forEach((b) => !b.ok && b.send()));
/* signed out: kit.jsx removes every text that is on the computer. Only one that did not get there stays */ addEventListener("forget", () => { gone++; ALL.forEach((b) => { clearTimeout(b.timer); clearTimeout(b.later); }); ALL.clear(); });

/** the text of one box. k: auto, make-<kind>, improve-<idea>. first: a text to start with */
export function usePrompt(k, first) {
  const [, up] = useState(0), b = box(k); useEffect(() => { b.subs.add(up); if (first) b.give(first); b.look(); return () => { b.subs.delete(up); b.typing = 0; if (!b.ok) b.soon(0); }; }, [b, first]);
  useLive((m) => { if (m.type === "again" || (m.type === "drafts" && m.data.box === k && m.data.from !== ME)) { if (b.wrong) b.soon(0); b.look(); } });
  return { b, t: b.t, set: (t) => b.type(t), over: Math.max(0, b.t.length - LIMIT), sent: (t, f) => b.sent(t, f) };
}

// ---- files
/** the words in a file: UTF-8, UTF-16 and old Windows files, always whole. Line ends become the ones of a text box */
export function decode(buf) {
  const u = new Uint8Array(buf), as = (c, o) => new TextDecoder(c, o).decode(u); let t;
  if (u[0] === 0xff && u[1] === 0xfe) t = as("utf-16le"); else if (u[0] === 0xfe && u[1] === 0xff) t = as("utf-16be");
  else { let odd = 0, even = 0; const n = Math.min(u.length, 4000); for (let i = 0; i < n; i++) if (!u[i]) i % 2 ? odd++ : even++; if (odd > n / 5 && !even) t = as("utf-16le"); else if (even > n / 5 && !odd) t = as("utf-16be"); else if (odd + even) return null; else try { t = as("utf-8", { fatal: true }); } catch { t = as("windows-1252"); } }
  return t.replace(/^\ufeff/, "").replace(/\r\n?/g, "\n");
}
const mb = (n) => `${(n / 1048576).toFixed(1)} MB`, isText = (f) => /\.(txt|md|markdown|text)$/i.test(f.name) || /^text\/(plain|markdown|x-markdown)$/.test(f.type);
async function open_(f) { if (!isText(f)) throw new Error(`${f.name} is not a text file. Only .txt and .md files can be read here.`); if (f.size > MOST) throw new Error(`${f.name} has ${mb(f.size)}. A text file can have up to 4 MB.`); const t = decode(await f.arrayBuffer()); if (t == null) throw new Error(`${f.name} has no readable text in it.`); if (!t.trim()) throw new Error(`${f.name} is empty.`); return { name: f.name, t }; }

// ---- the box
/** p: from usePrompt. h: height without a choice. foot: more buttons under the text */
export function PromptBox({ p, label, placeholder, name = "prompt", foot, className = "", describe }) {
  const { b, t } = p, { say } = useApp(), small = useSmall(), id = useId(), ta = useRef(), file = useRef(), [full, setFull] = useState(null), [list, setList] = useState(false), [come, setCome] = useState(null), [over, setOver] = useState(false), long = t.length > LIMIT;
  const take = (x, how) => { b.swap(how === "end" ? `${b.t.replace(/\s+$/, "")}\n\n${x.t}` : x.t, "Undo import"); setCome(null); say(`${x.name}: ${chars(x.t.length)} read`); }, files = async (L) => { if (!L.length) return; try { const x = await open_(L[0]); if (b.t.trim()) setCome(x); else take(x); if (L.length > 1) say(`Only one file at a time: ${L[0].name} was read.`); } catch (e) { say(e.message, true); } };
  const hasFile = (e) => [...e.dataTransfer.types].includes("Files"), drop = { onDragOver: (e) => { if (hasFile(e)) { e.preventDefault(); setOver(true); } }, onDragLeave: (e) => { if (!e.currentTarget.contains(e.relatedTarget)) setOver(false); }, onDrop: (e) => { if (!hasFile(e)) return; e.preventDefault(); setOver(false); files([...e.dataTransfer.files]); } };
  const area = (o) => ({ value: t, placeholder, "aria-label": label, "aria-invalid": long || undefined, "aria-describedby": `${id}-n${describe ? ` ${describe}` : ""}`, "data-saved": b.ok || undefined, onChange: (e) => b.type(e.target.value), onFocus: () => { b.typing = 1; }, onBlur: () => b.rest(), ...o });
  const tools = <div className="pr-tools"><Btn kind="quiet" size="s" icon={FileUp} onClick={() => file.current.click()} aria-label="Import a .txt or .md file">Import</Btn><Btn kind="quiet" size="s" icon={History} onClick={() => setList(true)} aria-label="Previous drafts">{small ? "Drafts" : "Previous drafts"}</Btn>{b.undo && <Btn kind="quiet" size="s" icon={Undo2} onClick={() => b.back()} className="pr-undo">{b.undo.what}</Btn>}{t && <Btn kind="quiet" size="s" icon={Eraser} onClick={() => { b.swap("", "Undo clear"); say("Cleared. The text is under Previous drafts."); }}>Clear</Btn>}</div>;
  const line = (live) => <Count b={b} id={live ? `${id}-n` : undefined} />;
  const show = () => setFull({ a: ta.current.selectionStart, z: ta.current.selectionEnd });
  return <div className={`pr${over ? " over" : ""}${long ? " long" : ""} ${className}`} {...drop}>
    <Area {...area({ ta, name })} /><div className="pr-row">{tools}<Btn kind="quiet" size="s" icon={Maximize2} tip="Full screen" onClick={show} className="pr-max" /></div>{line(true)}{foot && <div className="pr-foot">{foot}</div>}
    <input ref={file} type="file" hidden accept=".txt,.md,.markdown,text/plain,text/markdown" onChange={(e) => { files([...e.target.files]); e.target.value = ""; }} />
    {over && <div className="pr-here" aria-hidden="true"><Icon i={FileUp} big />Drop the text file here</div>}
    {full && <Full label={label} at={full} area={area} tools={tools} line={line(false)} close={(s) => { setFull(null); /* Safari does not always say that the cursor left */ b.rest(); if (!small) setTimeout(() => { ta.current?.focus(); s && ta.current?.setSelectionRange(s[0], s[1]); }, 30); }} />}
    {come && <Dialog title="There is already text in the box" close={() => setCome(null)} foot={<><Btn onClick={() => setCome(null)}>Cancel</Btn><Btn onClick={() => take(come, "end")}>Add to the end</Btn><Btn kind="main" onClick={() => take(come)}>Replace</Btn></>}><p>{come.name} has {chars(come.t.length)}. Your text has {chars(t.length)}.</p><p className="u-2 gr-gap">When you replace it, your text stays under Previous drafts.</p></Dialog>}
    {list && <Drafts b={b} close={() => setList(false)} />}
  </div>;
}
const ST = { saved: [Check, "Saved"], saving: [LoaderCircle, "Saving"], device: [CloudOff, "Saved on this device only"], not: [TriangleAlert, "Not saved"] };
function Count({ b, id }) {
  const n = b.t.length, s = ST[b.state], bad = tooLong(n); return <div className="pr-n" id={id}><span className={`u-num${bad ? " u-bad" : ""}`}>{n_(n)} of {n_(LIMIT)}</span>{s && <span className={`pr-s ${b.state}`} title={b.state === "device" ? "Your computer does not answer. It is sent as soon as it does." : b.state === "not" ? "Your computer does not answer and this browser keeps nothing. Do not close the page." : undefined}><Icon i={s[0]} className={b.state === "saving" ? "u-spin" : ""} />{s[1]}</span>}
    {bad && <p className="u-bad" role="alert">{bad}</p>}{b.state === "not" && <p className="u-bad" role="alert">Do not close this page yet: your text is only here.</p>}{b.note && <p role="status">{b.note}</p>}</div>;
}
/** grows with the text up to a point. Its lower edge can be pulled with the mouse, a finger or the arrow keys, and the height is remembered */
const GROWS = CSS.supports("field-sizing", "content"), LOW = 96, top = () => Math.max(260, Math.round(innerHeight * 0.8)), fit = (h) => Math.round(Math.min(top(), Math.max(LOW, h)));
function Area({ ta, name, ...o }) {
  const K = `pr-h-${name}`, [h, set_] = useState(() => { try { return +localStorage.getItem(K) || 0; } catch { return 0; } }), drag = useRef(null), set = (x, done) => { x = x && fit(x); set_(x); if (done) try { x ? localStorage.setItem(K, x) : localStorage.removeItem(K); } catch { /* private window */ } }, now = () => ta.current.offsetHeight;
  const end = (e) => { if (!drag.current) return; const { y, h } = drag.current; drag.current = null; if (Math.abs(e.clientY - y) > 2) set(h + e.clientY - y, true); };
  /* older iPhones cannot let a text box grow by itself */ useLayoutEffect(() => { const e = ta.current; if (GROWS || h) return; e.style.height = "auto"; e.style.height = o.value.length > 4000 ? "340px" : `${e.scrollHeight}px`; }, [o.value, h]);
  return <><textarea ref={ta} style={h ? { height: Math.min(h, top()), maxHeight: "none" } : undefined} {...o} />
    <div className="pr-grip" role="separator" aria-orientation="horizontal" aria-label="Height of the text box" aria-valuemin={LOW} aria-valuemax={top()} aria-valuenow={h || undefined} aria-valuetext={h ? `${h} pixels` : "Grows with the text"} tabIndex={0} onPointerDown={(e) => { if (e.button) return; e.preventDefault(); e.currentTarget.setPointerCapture(e.pointerId); drag.current = { y: e.clientY, h: now() }; }} onPointerMove={(e) => { if (drag.current) set(drag.current.h + e.clientY - drag.current.y); }} onPointerUp={end} onPointerCancel={end} onDoubleClick={() => set(0, true)} onKeyDown={(e) => { const d = { ArrowUp: -24, ArrowDown: 24, PageUp: -120, PageDown: 120 }[e.key]; if (d) { e.preventDefault(); set(now() + d, true); } else if (e.key === "Home") { e.preventDefault(); set(0, true); } }}><i /></div></>;
}
/** the whole screen for the text. It is exactly as high as the part of the screen that the keyboard leaves free, so Done is always there */
function Full({ label, at, area, tools, line, close }) {
  const el = useRef(), ta = useRef(), out = useRef(false), shut = () => { if (out.current) return; out.current = true; const s = ta.current && [ta.current.selectionStart, ta.current.selectionEnd]; if (history.state?.full) history.back(); close(s); };
  useEffect(() => {
    const v = window.visualViewport, size = () => { const e = el.current; if (!e || !v) return; e.style.top = `${v.offsetTop}px`; e.style.height = `${v.height}px`; e.toggleAttribute("data-keys", v.height < innerHeight - 120 || v.height < document.documentElement.clientHeight - 120); }; size(); v?.addEventListener("resize", size); v?.addEventListener("scroll", size);
    /* the back button of the phone closes it and does not leave the page */ history.pushState({ ...history.state, full: 1 }, ""); const pop = () => { if (!out.current) { out.current = true; close(); } }; addEventListener("popstate", pop); return () => { v?.removeEventListener("resize", size); v?.removeEventListener("scroll", size); removeEventListener("popstate", pop); };
  }, []);
  return <D.Root open onOpenChange={(o) => !o && shut()}><D.Portal><D.Content ref={el} className="pr-full" aria-describedby={undefined} onOpenAutoFocus={(e) => { e.preventDefault(); const a = ta.current; a.focus(); a.setSelectionRange(at.a, at.z); if (at.a >= a.value.length) a.scrollTop = a.scrollHeight; }} onCloseAutoFocus={(e) => e.preventDefault()} onInteractOutside={(e) => e.preventDefault()}>
    <header><D.Title className="u-h2">{label}</D.Title><Btn kind="main" onClick={shut}>Done</Btn></header><textarea ref={ta} {...area({})} /><footer>{line}{tools}</footer></D.Content></D.Portal></D.Root>;
}
/** every earlier text of this box */
function Drafts({ b, close }) {
  const { say } = useApp(), [e, err] = useState(null), [ask, setAsk] = useState(null), [L, set] = useState(null), load = () => b.send().then(() => api(`drafts?box=${encodeURIComponent(b.k)}`)).then((d) => { set(d); err(null); }).catch((x) => err(x.message)); useEffect(() => { load(); }, []);
  const back = async (x) => { const d = await api(`drafttext?id=${x.id}`); b.swap(d.text, "Undo restore"); close(); say("Your earlier text is back in the box"); };
  return <Dialog wide title="Previous drafts" close={close}>{!L ? e ? <p className="u-2">{e}</p> : <div className="u-skel" style={{ height: 180 }} role="status" aria-label="Loading" /> : !L.list.length ? <p className="u-2">Nothing yet. Everything you write in this box is kept here, also when you clear it.</p> : <><p className="u-small u-2">Everything you wrote in this box, newest first. It stays until you remove it.</p><ul className="pr-list">{L.list.map((x) => { const on = L.now?.id === x.id; return <li key={x.id} data-on={on || undefined}>
    <div className="tx"><small>{ago(x.at)}, {chars(x.chars)}{x.film ? <>, used for <b>{x.title || film(x.film)}</b></> : x.used ? ", sent to Claude" : ""}</small><p>{x.start}{x.chars > 160 ? " …" : ""}</p></div>
    {ask === x.id ? <div className="ac"><span className="u-small">Remove it for good?</span><Btn size="s" kind="danger" do={async () => { await api("drafts", { do: "remove", id: x.id, box: b.k, from: ME }); setAsk(null); await load(); }}>Remove</Btn><Btn size="s" onClick={() => setAsk(null)}>Keep it</Btn></div> : <div className="ac">{on ? <span className="u-small u-ok">In the box now</span> : <><Btn size="s" do={() => back(x)}>Bring back</Btn><Btn size="s" kind="quiet" icon={Trash2} tip="Remove this draft" onClick={() => setAsk(x.id)} /></>}</div>}</li>; })}</ul>{L.total > L.list.length && <p className="u-small u-2">The newest {L.list.length} of {L.total}.</p>}</>}</Dialog>;
}
