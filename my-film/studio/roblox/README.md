# Filming in Roblox Studio (the director's way since 2026-12-26)
Places are built in Roblox Studio, props and people are made in Blender, every shot is filmed inside Studio in play mode. Claude does voice, captions, sounds and the edit. First film: `promiserock` (24 scenes, 2,536 pictures, none missing).

Order for a film:
1. Story, voice and `studio/blender/<film>/shots.py` as always (skills `blocky-town-stories`, `blocky-*`). Movement, cameras and props come from there.
2. Places: one file `places/<set>.luau` per set of the film, built from `kit.luau` (studs, x right, y up, d away from the camera). Finished: yard (street), room, kit (kitchen), hosp, race (school with track). Moods in `looks.luau`: gold, night, room_day.
3. `bash studio/roblox/make.sh <film> <pid of my old Studio or 0> data` : Blender data -> `files/<film>.rbxlx` -> opens Studio. Leave out `data` when only places, looks or the player changed.
4. In Edit: `return require(game.ReplicatedStorage.Film.Build)()`, then start play and wait for the attribute `Ready` of workspace (client).
5. Look first: attribute `From`, `To`, then `Sheet = "8"` while `video_capture` runs; `take.py` and `sheet.py` turn it into three pictures per scene. One still: `Show = "scene:picture"`.
6. Film: `Reel = "a:b:5"` in pieces of 290 pictures (a recording stops by itself after about 30 s), wait for `Done = "reel"`, stop the recording. `take.py <video> <folder> <total>` keeps one picture per number and names every missing one.
7. Pictures -> mp4 (60 fps) -> the film's own Remotion file with captions and the mix -> qc.py.
8. Stop play, `save_place` (writes the local file), `StopSimulationAsync()`.

Measured: export 55 s, one piece of 290 pictures 26 s, whole film about 5 minutes of filming.

Traps found:
- Client memory for editable meshes is small: `CreateDataModelContentAsync`, then destroy the editable copy. At most 20,000 triangles a mesh (export splits at 15,000).
- Edit view shows the scene white; only play mode is right. Tall picture needs StarterGui portrait and the device "FilmTall".
- Smooth plastic mirrors the sun as a white patch on sleeves: clothes are `Rubber`. Fabric, Carpet and leaf textures look rough close up: `K.smooth` for rooms.
- Light skin loses its colour in the sun: `rich()` in export.py. Neon burns white: use dark colours.
- Night: the moon must stand behind the camera (clock 2.75, latitude 65), plus a soft lamp near the camera.
- After a change of light the picture needs over a second to settle; the player waits 100 drawn pictures.
- Take the middle picture of every number, never the last one: at the edge the next picture shines through.

- Two-hand tools (hammer, broom): never the engine's `"up"`, that is for cups and lets the tool float beside the hand. Give the film its own two-hand poses, see `hamwalk`, `hamup`, `hamlow` and `HAM` in `studio/blender/promiserock/shots.py`.
- After filming always run `python studio/roblox/check.py <pictures> <total> src/films/<film>/film.json`: it names missing pictures and moments that stand still. A late `Show` once froze two whole scenes while the numbers went on counting (fixed in the player on 26 Dec).
- Keep the PC free while filming: with another heavy job a piece of 220 pictures no longer fits in the 30 seconds.

Never: upload assets, publish the place, use catalogue clothes, faces or hair, or the user's own avatar (CharacterAutoLoads is off). Roblox's rules for videos that earn money could not be read: say so at delivery.
