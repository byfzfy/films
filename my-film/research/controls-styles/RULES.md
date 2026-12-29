# Rules for every helper of this job (2026-12-23)
Read `BRIEF.md` here first: it is the director's request, word for word.
- The director is making videos right now (`auto12233` runs, `auto12232` is paused). Never cancel, pause, change, move or delete a project. Never write into `src/films/auto1223*`, `studio/blender/auto1223*`, their caches, or `D:/studio/web-data`.
- The live website is `studio/web`. Never edit it. The copy for this job is `studio/web-next` (same code). Only the main session installs.
- Never edit: `studio/blender/{base,blank,shadow,mommy,strength,blocky}/*`, `studio/blender/{flat2d,motion,storykit,toonrig,paint,lib,cinema,toon25,shadow25}.py`, `studio/render/*`, `CLAUDE.md`, `AGENTS.md`, permission or settings files. `src/Root.tsx` is only edited with a small exact Edit that adds lines (re-read it right before).
- No git. Never mention git. No command windows (Python: CREATE_NO_WINDOW, Node: windowsHide).
- The PC is shared with a running production: at most ONE own Blender or Remotion process at a time, below normal priority, `--concurrency=2`. Before a render look with `nvidia-smi` and wait while the card is over 6.5 GB. D: has about 5 GB free: big files go to `C:/Users/gabri/studio-cache/<your test film>`.
- Only stop processes you started, by their id. The open Blender window (PID 34892) belongs to the director.
- Nothing is bought, uploaded, published or signed up for. No vidIQ credits, no ElevenLabs, no downloads of assets. No Roblox logos. Nothing of other creators is copied: no characters, stories, scenes, art or sound. We learn techniques only.
- Say honestly what was seen, what was only measured and what is a guess. Nobody here can hear sound. Never invent numbers.
- Test films get names beginning with `zz`. List everything you created at the end, so it can be cleaned up.
- Do not install anything and do not switch anything on. Finish with a report: what is there, what was tested and how, what is weak.
