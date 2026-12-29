# Forms for Roblox Style and Normal (local AI)

State 2026-12-28. The local model fills the same kind of form as for Stickman; programs write world.py and shots.py for the two finished engines. **film.mjs does not use this yet**: the change stands below. **No picture was drawn or looked at**, and no real model has filled these forms yet.

## Files
| File | What it is |
| --- | --- |
| studio/local/forms/catalog-styles.py | reads both engines without Blender, stops when a movement, face, light or measured place no longer exists |
| studio/local/forms/catalog-blocky.json | 63 movements with their meaning, 24 faces, 21 places with named spots and seats, 13 things, 15 effects, hair, hats, clothes, camera moves with their engine function, how the lips move |
| studio/local/forms/catalog-normal.json | 35 movements (33 offered, the 2 sitting ones are held back), 17 faces, 16 places, 8 things, 9 drawn people, camera moves, how the lips move |
| studio/local/forms/styles-heads.py, heads-blocky.json, heads-normal.json | where the head is in every movement, measured by the engines; the camera is built on it |
| studio/local/forms/people.mjs | the common part: forms, spots to numbers, checks, camera, keys, text of a scene |
| studio/local/forms/blocky.mjs, normal.mjs | what only one style has: clothes, voices, things, touch, world.py, shots.py |
| studio/local/forms/styles_patch.mjs | the exact change of film.mjs as a program |
| studio/local/forms/styles_check.mjs, .py | the tests |

New command after a change of an engine: `python -X utf8 studio/local/forms/catalog-styles.py`, then `node studio/local/forms/styles_check.mjs blocky` and `... normal`. When poses changed also: run the engine in data mode on zzstyle<style>all and then `python -X utf8 studio/local/forms/styles-heads.py <style>`. The test films were deleted after the last run; styles_check.mjs writes them again.

## The change film.mjs needs
`node studio/local/forms/styles_patch.mjs studio/local/forms/film.mjs` writes it (without a target it only prints). It looks for 20 pieces of text and 5 kinds of calls; if one is not there exactly once it stops, writes nothing and names it. In words:
1. `import * as ST` becomes three imports; `STYLES`, `styleOf(film, root)` and `mod(film, root)` choose the module by `animation` in want.json.
2. `write`, `plan.run`, `scenes.run` and `mend` begin with `ST = mod(film, root)`. The helpers `form`, `spotText`, `understood` and `filled` get `ST` as first argument.
3. `write`: film.py comes from `ST.filmPy(old text)`, the overlay list of render.json from `ST.overlay`, and `wide: true` is written when `TM.wide`. Stickman has none of these and keeps its own text.
4. `simple` becomes `(ST.simple || simple)`; `plan.can` takes every style in `STYLES`; `proven` searches examples of the same style.
5. The sentence about walls, holds and "blocks" in the plan prompt becomes `ST.HINT || (old sentence)`; the sentence about faces for the picture check becomes `ST.JUDGE || (old sentence)`.
`c.trait` and `c.colour` exist in all three styles, so prompts and PLAN.md need no change. The head of parts/*.py is right for all three.

Checked against film.mjs of 2026-12-28 19:06:17 (25157 bytes): the patch fits and both modules have all 22 names it takes from `ST`. If the file changed since then, run styles_patch.mjs without a target and styles_check.mjs first.
For the lead: film.mjs calls `chainBad` only in `scenes.run`, not when `plan.run` fills the scenes for the first time (three at once, the scene before may not exist yet). Jumps between two cuts are therefore found late.

## Other files that know only Stickman (not changed)
- **text.mjs, lip sync:** script.json gets `speaker`, but both engines read `who` (Roblox Style) or `role` (both). Without them every line belongs to the narrator and no lips move. Needed per segment: `who` and `role` = the name of the person in lower case, or "narrator". The forms then find the person by name, move the lips and refuse a scene in which the speaker is missing or not watched. Today the local writer only writes "Narrator".
- **overlay.mjs** imports `stick/StickFilm`; Roblox Style and Normal need a Short.tsx on src/studio (example: src/films/auto1225/Auto1225Short.tsx).
- **text.mjs, STAGE:** the idea and story steps tell only Stickman what can be shown. For the others `ST.VOCAB` can be used.

## What the programs do by themselves
- Spots become numbers; two people at one spot get room; hug, push and hand on the shoulder bring one person to the other.
- A seat gets the way in front of it, turning, sitting down and standing up. Leap gets flight and landing. Walks and runs get a speed the legs can do.
- After the last step the feet get .34 s to settle; an earlier movement made them jump.
- The camera keeps everybody it watches in the picture on their whole way, also a head that bends forward or lies down (measured), stays inside the walls and corrects the lens.
- A room in the evening and a wet street are built as their own place.
- A movement that needs a thing (looking at a phone) brings it, and world.py builds it.
- Refused with a reason: a movement nobody would see because the scene ends first, sitting without a seat, a child on a seat for adults, walking up a high step, arriving too late, walking through somebody, a speaker who is not seen, carrying nothing, people too tiny for a phone, more than 3 s without anything new.

## Tests (no model, no pictures)
`node studio/local/forms/styles_check.mjs blocky|normal [wide]` writes the test films zzstyle... again and tests them. Result of the last runs: blocky 82 ok, 0 bad; blocky wide 81 ok; normal 57 ok; normal wide 57 ok. In it:
- Hand-written plans and scenes fit the forms, are accepted, stay the same when tidied twice, and every movement of a form is found in the written keys. Seven wrong forms (Roblox Style) and four (Normal) are refused with the right reason.
- `chainBad` (new in film.mjs on 2026-12-28, 19:06, together with `lookTidy`) exists in both styles: nobody stands somewhere else after the cut. It found real jumps in the hand-written test forms, which were then corrected. `lookTidy` changes nothing here: there is no counter, colours are checked in boardTidy.
- A second film per style uses every offered movement, every place, every light and nearly every face and spot (63 and 33 scenes).
- A third film goes through a changed copy of film.mjs with a stand-in for the model: plan, scenes in parallel, a wrong answer sent back, `scenes` (repair, look, repair, look) and `mend`. Blender and the search in old films were cut out, the "pictures" were an empty file.
- Stickman: the forms of auto12282 (read only; its missing form s6 was replaced by a copy of another one) gave the same 7 files with the old and the changed film.mjs.
- Python: syntax of film.py, world.py, shots.py; every call and argument in world.py exists in the engine; poses, props, things and places exist.

Engine in data mode (Blender really ran, one at a time, 3.3 GB free, all exit 0; the last versions of the test films, tall):

| film | length | motion warnings | looked at people inside the picture |
|---|---|---|---|
| zzstyleblocky (5 scenes) | 603 pictures, 20.1 s, as the forms predicted | 1 | 24 of 24 positions |
| zzstylenormal (4 scenes) | 484 pictures, 16.1 s, as predicted | 0 | 18 of 18 |
| zzstyleblockyall (63 scenes) | 5400 pictures | 8 | 188 of 189 |
| zzstylenormalall (33 scenes) | 2772 pictures | 0 | 99 of 99 |

"Inside" means the middle of the head, at the start, the middle and the end of a scene; hands and props are not measured. The one outside is a landing seen by a circling camera (head low in the picture, .81 from the top).
The first run had 20, 0, 104 and 0 warnings and 10 heads outside. Causes and cures: feet not settled after a walk (.34 s wait), walking off backwards (turn first), sitting down at the end of a walk, bent and jumping heads (measured in heads-*.json), scale of the block body in follow and circle.
The 9 warnings left (Roblox Style): five are a fast hand or a restarting pose (wave twice, jumpjoy, throw, sit_holding: .35 to .52 m in one picture), four are small foot slides of .027 to .034 m while falling or lying down. For comparison, copies of two finished films gave 0 warnings (blockyclassicw, auto1225), so hand-made films still move cleaner; the same check put 3 of 12 heads (blockyclassicw) and 12 of 90 (auto1225) outside the picture there, partly perhaps on purpose (not looked into). After these runs only a text for the model was changed (how much time a way needs); the written films stay the same length and the form tests were repeated.

## Open
- Pictures: no scene of these forms was drawn. Look first at: things lying on the ground (half heights are estimates), hug and hand on the shoulder (distances .62/.86 m and .42/.56/.72 m are chosen, not measured in a picture), built pieces on "plaza" and "meadow", light of the older rooms with the new drawn people.
- **No real model yet:** how well Qwen fills these longer forms is unknown.
- world.py is never executed in data mode. It was checked by reading only (every call and argument exists in the engine).
- Normal: no sitting (the chairs have no measured seats), no jumping, nothing lies on the ground, no built pieces: base-next has no jump=, hold= or GROUND. That needs the engine, which was not to be changed.
- Roblox Style: no hanging or climbing (no such poses), no vehicles in the forms although the engine has them, number, emblem and cape not offered.
- Coordinates of furniture are copied by hand; catalog-styles.py only notices when the line they came from changes.
- Long films: the forms take 16:9 (`wide`), but this was only checked for the text, not in the engine.
