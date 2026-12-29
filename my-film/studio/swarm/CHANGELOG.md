# Changelog
2026-12-28 desktop bridge (Claude Pro through the desktop app) built and tested; swarm files, contracts, models downloaded: qwen3.5:9b (Ollama), Qwen3.6-35B-A3B UD-IQ4_XS (C:/Users/gabri/studio-models), llama.cpp b13747 (checksums compared).
2026-12-28 provider manager (studio/web/lib/providers.mjs, codex.mjs): state and reason of every outside AI, visible change of provider between two steps, order, off switches, button "Activate Local AI" (backup: D:/studio/web-data/backup-providers-2026-12-28).
2026-12-28 page AI Team (#/team) and strip on Home: only real rows of the database and measured numbers (studio/web/lib/swarm.mjs, app/pages/team.jsx).
2026-12-28 local worker: forms for idea, story, edit, plan, scenes, correct, fix, critic, proof, join, sound, pack; knowledge base in studio/local/know; own reading of public pages in studio/local/web.
2026-12-28 local eyes and ears (studio/local/senses). The review programs in studio/tools, studio/covers/rank.mjs and studio/voice/narrate.py use them when Gemini cannot work, and their reports say "measured", not "listened" (backup: D:/studio/web-data/backup-senses-2026-12-28).
2026-12-28 repaired: the record of a step says again that Claude's limit was the reason for a change; tests crew and two set their own engine; render.py waits for a living local model instead of failing.
2026-12-28 local worker: thinking budget per task, gives up after the same objection three times instead of circling.

## 2026-12-28, afternoon
- Local idea form: kinds and recipes come from the studio's own lists (styles.mjs, recipes.mjs), for all three styles. One possible value is filled in by the program.
- Local check fails closed: a studio check that crashes, is too slow or does not know the film no longer counts as passed.
- Local plan form works only for Stickman films; the other styles use the free tool loop (not proven yet).
- A Claude desktop session that is closed or runs out while it holds a job is noticed after 20 minutes without a sign (STUDIO_DESKTOP_SILENT), and another AI can take the step.
- The provider test has its own model folder: before, it stopped the real model server.
- studio/local/closed.json: films the local AI may not look at.
- Idea form: examples from our own finished films, first and last line must be spoken words, and a blind comparison decides whether the rewrite or the first version stays (story too).
- 15:58 "Activate Local AI" pressed on the website with all five outside AIs switched off there: loaded in 5 s, no old video was woken up. Short B = auto12282, started on the Create page (Stickman, 20 s, the wish of auto1228, song "Pick for me"). Job 1009 has engine code:local, "instead": Claude Pro.

## 2026-12-28, evening
- Story form lets the local AI choose the song; feelings are bound to the 19 moods of the voice program; the program repairs formalities (tidy); drafts are kept per step; an answer that was cut off is asked again, shorter.
- brain.mjs only ever stops a process that really is llama-server.
- New studio/local/forms/stage.mjs, the stage kit: a program builds walls with numbered holds, ladders, stairs, gaps, bars, blocks, tables, podiums, doorways, flags and lamps exactly and gives every spot a name. The local AI chooses pieces, spots and movements by meaning; it no longer does arithmetic in space. Impossible combinations (dancing while hanging) are refused with the possible answers, the filled scene is read back in plain words and compared with the planned picture. Idea and story know what the stage can show and what not. The camera keeps everybody in the picture who walks, falls or jumps. Checked in real pictures of five test scenes (my own test scenes, not written by the local AI). Backup: D:/studio/web-data/backup-stagekit-2026-12-28.
- Why: the first local-only Short auto12282 was paused by me at scene 6 of 6. Its plan passed every check, but the "wall" was a small thing somebody held and the slipping hero danced. It stays as evidence of the first try. auto12283 was stopped after a minute (I had forgotten the wish). auto12284 is the local-only Short with the same wish as auto1228.
- 17:50 to 17:57: Gabri asked for speed and Opus quality. I first understood "use Claude" and started three Claude workers; Gabri meant the local agents. The workers took no job and wrote nothing, the outside AIs were switched off again, and auto12284 went on with the local AI only. Its first story draft is kept in src/films/auto12284/local/story-by-local-ai; the local AI writes the story again.
- Measured on this PC (Qwen 3.6 35B-A3B, 260 token form): one agent 30.9 tokens/s, two 37.9 together, three 40.3 together. Three local animators work at once in the plan and scenes steps. Copying drafts (ngram-mod) brought nothing for repairs (36.4 without, about the same with). Repairs now rewrite only the wrong part of a form, thinking per scene is 2200 instead of 5000 tokens.
- Story form: scripts of our own finished Shorts as the level to reach; no mouth, no single fingers in the pictures.
- Stick figures of the local AI have eyes and brows now (face=True, finish "round", as in auto12243), and every movement can carry one of nine feelings.
- Live page: the yellow note says who really does the steps when no Claude session is connected.
