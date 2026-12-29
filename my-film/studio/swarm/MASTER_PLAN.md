# StudioCraft without external AI: master plan
Started 2026-12-28. The director's order: every external AI (Claude, Gemini, ChatGPT, Antigravity) is an optional upgrade. When all are gone, one button ("Activate Local AI") continues production on this PC, in the SAME pipeline and the same engine (Blender, Remotion, Three.js), quality before speed.

## Facts that decide the design (measured 2026-12-28)
- Graphics card: RTX 5060 with 8,151 MiB (the order said 12 GB; it is 8). The desktop uses 1.2 to 2.5 GB of it. RAM 31.9 GB. C: 97 GB free, D: 28 GB free (keep 15).
- No git in this project, on purpose: file ownership and backups instead of branches.

## Design in six sentences
1. A local engine `code:local` plugs in where the desktop bridge plugs in: same job (prompt, rules, deny), same log format, so the steps of make.mjs, their `good()` checks, pause, resume and Live Studio stay as they are.
2. A small model does not write 200 lines of scene code from a 23 KB text. For plan and scenes it fills a strict form (place, people, poses, camera, beats) from the libraries of the real engine, and a program compiles the form into the real shots.py. Checks (data, music, part check) and local eyes look at the result and send it back.
3. All reviews that Gemini did go through ONE door (`studio/local/senses`), which answers with local eyes and ears.
4. One lock for the graphics card (D:/studio/gpu.lock, studio/tools/models.py): language model, eyes, voice and Blender never work at the same time. The language model is unloaded before a render or a voice.
5. External to external switches by itself at a step boundary, always visible and written down. Local starts only by the button, and hands back at a step boundary.
6. `studio/web/lib/local-short.mjs` (old simple generator) is NOT used by the button.

## Order
vertical slice (idea, story, plan, one scene, eyes) -> button and dashboard -> full Short B with every external provider off -> comparison with Short A (auto1228, Claude) -> failure tests -> independent review.
