# Who builds what (2026-12-24)
LIMIT = 100000 lives in `lib/recipes.mjs` (browser-safe), re-exported by `lib/limits.mjs`.
## Main session (pipeline): lib/{make,live,chats,direct,improve,daily,projects,research,autopilot,crew}.mjs, lib/wish.mjs, test/long.mjs, tests of limits in improve.mjs.
## Helper (editor): lib/drafts.mjs, the routes in server.mjs, app/prompt.jsx, app/css/prompt.css, app/pages/{create,improve,today}.jsx, the chat box if it cuts, test/editor.mjs.
- GET `drafts?box=<key>` -> `{ limit, now: {id,text,at}|null, list: [{id, at, made, chars, start, used, film}] }` (newest first, `start` = first 160 characters, whole text never in the list)
- GET `drafttext?id=` -> `{ id, box, text, at }`
- POST `drafts` `{do:"save", box, id|null, text}` -> `{id, at, chars}`. id null = a new draft. When the new text is much shorter than the stored one, the old one is kept as its own entry. `{do:"used", id, film}`, `{do:"empty", box}` (nothing is in the box now), `{do:"remove", id}`.
- Boxes: `auto`, `make-<recipe>`, `improve-<idea>`. Text over the limit is stored too, it only cannot be sent.
- GET `request?film=` -> `{ text, chars }` from the main session's `lib/wish.mjs` export `requestOf(film)`: shown as "What you asked for" on the approval page.
