---
name: blocky-story-production
description: "Use when a film has animation: blocky / Roblox Style and it is made from start to finish or taken up again: the order of steps, which blocky skill belongs to each, the files each step leaves, the classic Roblox-like body in Blender, building the first 40 seconds first, the shot list, budgets for places and people, and what to do when something is missing."
---

# Making a Roblox Style film

## Purpose
Lead a block film through every step so that it clearly looks like Roblox, without falling back into the normal or the older block style and without losing work after a stop.

## When to use
When `src/films/<film>/style.json` says `{"style": "blocky"}` or the director asked for Roblox Style. No such file means Normal: then use `autonomous-film-production` alone. That skill also holds what is the same for both styles (voice, sound, upload texts, delivery).

## Techniques
**The order**

| Step | Read | Leaves | Ready when |
|---|---|---|---|
| 1 Idea | `blocky-storytelling`, `blocky-competitor-research` | idea with rule in 10 words | drawn people would tell it worse |
| 2 Openings, script | `blocky-storytelling`, `blocky-audience-retention` | `hooks.json` (five types), `script.json` | stranger test passed |
| 3 People and places | `blocky-character-design`, `blocky-environments` | `world.py`, one sheet of people | told apart at 200 pixels |
| 4 Voice | `voice-generation` | `voice.json` | somebody listened, name them |
| 5 Shot list | `blocky-cinematography`, `scene-continuity` | table below, then `shots.py` | every sentence has a scene |
| 6 Acting, light | `blocky-animation`, `blocky-facial-expressions`, `blocky-lighting`, `blocky-rigging` | `film.json`, `plan.json` | movement check clean |
| 7 Stills, strips, repair | `blocky-quality-control` | list of faults with causes | three stills per scene seen |
| 8 Preview, sound, edit | `blocky-rendering`, `professional-sound-design` | preview video, `sound.json` with `"music": null` | reviewed as a whole |
| 9 Full render, checks | `blocky-rendering`, `blocky-quality-control` | video, `qc.json` | nothing open without a reason |
| 10 Packing | `youtube-packaging`, `youtube-thumbnail-system` | delivery folder | the director uploads, never we |

**One look for the whole film** (decision of the director, 2026-12-23): it must look clearly like Roblox.
- Body: `classic`, the Blocky rig of the Roblox Starter Rigs, in Blender (`studio/blender/blocky/`). It is the default. Light: `gold` when nothing else is said.
- Clothes, hair and faces are painted by our code. Never the logo, catalogue clothes, hair or faces, or the HD faces of the rig pack.
- **The rig file stays in `D:/studio/assets/starter-rigs/`.** It is never copied into a film, the project, a delivery or an upload.
- Three.js (`src/blocky/`) still has the old look: not for Roblox Style films until it matches.
- Never put drawn people or the old body into one scene "just for now". Missing something? Build it in the library or change the scene. Otherwise stop and say what is missing.

**The first 40 seconds first** (long films). Build, light and check them completely, with voice, before the rest is animated. Faults of the cast, the light and the pace show there and cost one part, not all. For a Short do the same with the first three scenes.

**The shot list.** One row per scene, before any code:

| scene | starts on word | line | camera and why | who does what | feeling: from, to | rule visible as | light |
|---|---|---|---|---|---|---|---|

- Two columns are special for block films: **rule visible as**, and **feeling from, to**. An empty cell means the scene is not ready.
- Cuts sit on a word: `at=("p1", "door", -.1)`. Faces change on a word too. The voice exists before the final times.
- Nothing changes on the first picture of a scene.

**Plan the effort (working numbers, not measured on viewers)**

| | Short, 25 to 50 s (180 s at most) | Long, 3 to 6 min |
|---|---|---|
| Places | 2 or 3, used in different light | 4 to 6, two of them come back changed |
| People with a face | 2 to 4 | 4 to 7 |
| New things to build | 1, the one of the rule | 2 or 3 |
| Scenes | one per sentence | one per sentence, 2 or more for the long ones |

- Long films come first (4,000 watch hours). A block Short should lead to a long block film with the same rule or hero.
- Spend the time on the opening, the turn and the last scene. Examples in the middle may use ready poses.

**After a stop.** Read `research/roblox-style/PROGRESS.md`, `style.json`, then which files of the table exist. Continue at the first missing one. Finished scenes stay in the render cache.

## How we do it
1. Copy `studio/blender/blockyclassic/film.py` into `studio/blender/<film>/film.py`. Only `shots.py` and `world.py` belong to the film.
2. New people go into `world.py`; new places, poses and effects belong into the library so that the next film has them.
3. Run `node studio/web/cli.mjs data <film>`. Then `src/films/<film>/plan.json` must say `body` classic and `fallback` null.
4. Then stills, strips, preview and full render as in the table.

## Examples from our films
- `studio/blender/blockyclassic/`: five short scenes with the classic body in the street, in `gold`: walking, lifting, sitting and speaking, a face that snaps, a jump. Read its `shots.py` before the first own one. It is a test, not a story.
- `studio/blender/blockytest/`, `blockywide` and `blockydrive` are older tests with the old body. Useful for wide pictures and cars. **Do not copy their line `BODY = "toon"`.**
- Shot list row for the lamp story in `blocky-storytelling`: *lamp2 / "fine" / "I'm fine," she says. / hold, we wait whether the light believes her / mother dries a cup and stops / smile, then worried / kitchen lamp goes out / indoor_evening*.

## Common mistakes
- Building a new place before looking at `studio/blender/blocky/pictures/all_tall.jpg`.
- Animating before the voice is there: every cut moves again.
- Starting the full render to "see how it looks". Stills and strips first.
- Copying a map, catalogue item, logo or sound of Roblox, or a hero of a creator. Sounds only from `studio/sound/` or the free (CC0) sounds of package ZIP A, whose names and authors stand in `template/sfx/credits.json` there. Those ten are allowed, but on 2026-12-23 they are neither in `studio/sound/manifest.json` nor used by a film: enter one there with its licence before you use it. Its other 18 sounds have no usable licence.
- Telling viewers that the film is made by or with Roblox. Say "blocky animation", and never use the logo.

## Quality checks
- `style.json` exists, `film.py` runs `blocky/engine.py`, and `plan.json` says `body` classic with `fallback` null.
- `node studio/web/cli.mjs data <film>` ends with no unexplained movement warning.
- Every scene has a filled "rule visible as".
- All other checks: `blocky-quality-control`.

## Sources
- The look and the way of working: `research/roblox-style/GUIDE-KREELUX.md`; where our fixed rules stay (own voice, 60 pictures a second, no music) stands there too
- `studio/blender/blocky/README.md` (places, things), first lines of `engine.py` (everything a scene can say), `classic.py`. The README starts with the classic body: faces, light, seats, held things and a table of poses to avoid
- Licences: `studio/blender/blocky/assets/CREDITS.md`
- `research/roblox-style/BRIEF.md`, `PROGRESS.md`, packages in `research/roblox-style/packages/`
- `CLAUDE.md` sections 19 to 26

## Proven
- **Nothing with viewers: no Roblox Style film has been published** (2026-12-23).
- Technical only: the older test films went through the whole line and produced moving pictures in both formats. The same for the classic body on 2026-12-23: `blockyclassic` (tall, 11.5 s) and `blockyclassicw` (wide, 10.3 s, three people), frames of both finished videos were looked at. Their sound was only measured, nobody listened. State: `research/roblox-style/PROGRESS.md`.

## Experimental
- The effort table and the order "first 40 seconds first" are working rules; the second comes from the guide.

## Lessons learned
None from a full film yet. After each film: `node studio/web/cli.mjs learn blocky "<rule>" --evidence "<proof>" --film <film>`. Use another category only for a rule that holds in both styles.
