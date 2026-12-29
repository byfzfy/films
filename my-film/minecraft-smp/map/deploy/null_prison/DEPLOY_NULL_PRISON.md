# Null Prison: deploy and test guide

The map itself is not changed. Everything is in one datapack (`null_prison_np`) that you can switch off at any time.
Original map backup: `source/null_prison_original.zip` (22,366,908 bytes, untouched).

## What was broken, and what the pack does

| Problem in the map | Cause (measured) | Fix in the pack |
|---|---|---|
| The 8 banner gates in the tunnel maze never open | Each lock only fires when its filter hopper holds 5 banners. On the live map those hoppers are empty, and 4 gates never had a key at all. No key banners exist anywhere in the map. | `/function np:setup` refills all 16 filter hoppers with named key banners and closes every gate |
| Chests and hoppers are empty | The live map has no loot (your report). The original file holds 431 filled containers. | `/function np:loot/restore` puts the original contents back (netherite gear, potions, arrows...) |
| Any banner opens any gate | The comparator only counts items | A wrong item is spat back out with "This lock needs the X Key" |
| Bots can't use doors | Bots don't flip levers or press buttons | Anyone (bot or player) holding the right key in their main hand next to a lock opens a closed gate. Holding the Cell Key next to a cell flips its lever and opens the door. |

Keys (banners with a name, a pattern and a hidden tag):

| Key | Banner | Opens |
|---|---|---|
| Cell Key | light gray | cell doors (lever outside each cell) |
| Warden Key | brown | G1 + G3 (the warden's wing) |
| Exit Key | red | G5 + G2 (the west tunnel out) |
| Armory Key | black | G7 + G8 (the armory; its lock is on the inside) |
| Block Key | gray | G4 + G6 (side passages) |

Escape route (checked by walking simulation on the real blocks, `tests/route_keys.py`):
hero cell → walkway → big tunnel → **G3** (Warden Key) → warden's chest (Exit Key + the Warden Log book) → back to **G5** (Exit Key) → west tunnel → outside.
With every gate closed, the warden's chest and the west tunnel cannot be reached on foot.

## Tested (headless Minecraft 1.21.11, the real prison blocks)

`python -X utf8 tests/np_integration.py`: all **19 checks PASS**. Setup and loot restore are tested **starting with every chunk unloaded** (as on the server when nobody is standing there). The checks cover:
- all 16 filters loaded, all 8 gates closed, Exit Key + Warden Log in the chest, and the setup self-check is clean;
- every gate toggles;
- a bot holding the Block Key opens G4, keeps its key and leaves no duplicate behind;
- a wrong banner is spat back out;
- the Cell Key opens the hero cell, and `hero_cell_close` closes it again;
- loot restore fills the containers and reports the exact number it restored;
- the full story beats 1 to 10 advance in order, the Warden Key spawns near the hero, and G5 slams shut behind the hero;
- there are no function errors.

## Tested again in real Minecraft 1.21.11 (2026-12-20)

The map was opened in the real Minecraft 1.21.11 client (singleplayer copy `Null Prison - Bake`). The pack ran inside the real game and printed:
- `[Null Prison] ready: all 8 gates closed, 16 locks loaded, keys placed.`
- PASS 1: a wrong banner (Block Key) does NOT open G3.
- PASS 2: the player holding the Warden Key opens G3.
- PASS 3: a bot (non-player entity) holding the Block Key opens G4.
- PASS 4: the Cell Key opens the hero cell door.
- `loot restored in 431 of 431 containers`.

After the tests, setup ran again (all gates and cells closed), the loot was restored, and the game saved and quit cleanly. That saved world is now **`null_prison.zip`: the fixed map**. It has the same layout as the original map zip (the original `level.dat`, no test packs). Read back with `python -X utf8 build_fixed_map.py`, it has:
- all 16 lock filters holding 5 keys each, and all 16 lower hoppers holding 1;
- the Exit Key and the Warden Log in the warden's chest;
- the original loot back (465 containers with items).

So the banner doors now work with plain redstone **even without the datapack**. A player who drops the right banner into the lock and presses the button opens the gate. Bots opening doors by holding a key, the reject message and the story still need the datapack.

**Not testable offline (check on the server):**
1. The map's dimension id. The pack is built for `minecraft:map_null_prison`.
2. Whether Unstable's NPC bots count as entities that hold the key in their main hand.
3. What Unstable's guards do near the gates.
4. Whether Unstable empties containers again each time it reopens the map. If it does, run setup and loot restore again.

## Step 1: back up (you do this, in the PebbleHost panel)

PebbleHost shows **Backups 0/2**. Before anything else:
- Panel → Backups → **Create backup**, and wait until it says completed.
- Also download `plugins/UnstableSMP/maps/null_prison.zip`. We already have a copy, but keep your own.

## Step 2: check the dimension id (in game, as op)

Go into the null_prison map, then type:

```
/execute in minecraft:map_null_prison run say ok
```

- If it says `ok`, the server pack is correct. Use `null_prison_np.zip`.
- If you get an error, type `/execute in ` and let tab-complete show the dimension names. Then tell me the right one, or rebuild the pack yourself:
  `python -X utf8 build_null_prison_pack.py --dim <the id>`

## Step 2b: replace the map with the fixed one (after you approve the live change)

1. Back up first (Step 1).
2. PebbleHost File Manager → `plugins/UnstableSMP/maps/`. Upload **`null_prison.zip`** from this folder, replacing the old one (the old one is in your backup, and in `source/null_prison_original.zip` here).
3. Reload the map in Unstable, or restart the server, so it loads the new copy.

## Step 3: install the datapack (after you approve the live change)

1. PebbleHost File Manager → `world/datapacks/` (the main world's folder; datapacks there apply to every world, including the map).
2. Upload `null_prison_np.zip`. A zip works as-is; you don't need to extract it.
3. In game: `/reload`, then `/datapack list` should show `file/null_prison_np.zip`.

**Rollback:** `/datapack disable "file/null_prison_np.zip"`, or delete the zip and `/reload`. The map blocks are never edited. Only hopper and chest contents change, and the PebbleHost backup restores those.

## Step 4: prepare the map before every recording

Stand anywhere inside the null_prison map:

```
/function np:setup             (about 5 s: filters + keys, closes all gates; green "ready" line, or red lines saying what failed)
/function np:loot/restore      (optional, about 4 s: original loot back; reports "loot restored in N of 431 containers")
/function np:gates/status      (shows every gate OPEN/closed)
```

Useful commands:
- `/function np:keys/all`: give yourself every key.
- `/function np:keys/<cell|block|warden|exit|armory>`: give one key.
- `/function np:keys/hand_<key>` as a bot (`/execute as <bot> run function np:keys/hand_warden`): put a key in a bot's hand.
- `/function np:gates/toggle_g1` … `toggle_g8`: open or close one gate by command.
- `/function np:rec/manual_on`: your keys stop opening locks by themselves, so you insert them by hand. The story turns this on automatically.

## Files
- `null_prison.zip`: **the fixed map** (baked in real Minecraft: keys in every lock, keys in the chest, loot back). Built by `build_fixed_map.py`.
- `null_prison_np.zip`: **server** pack (dimension `minecraft:map_null_prison`).
- `null_prison_np_rehearsal.zip`: same pack built for a single-player copy (overworld).
- `Null Prison - Rehearsal/`: offline copy of the map with the pack already installed, for practising (see the episode guide).
- Source: `build_null_prison_pack.py`. Tests: `tests/np_integration.py`, `tests/route_keys.py`, `tests/gate_state.py`, `tests/lock_lab.py`.

## Bigger map: doorways behind the dead-end doors (2026-12-20, baked in real Minecraft 1.21.11)

421 of the 9,013 iron doors opened into a wall or a 1-block gap, all in the east cell towers. 180 of those are doors a player can actually reach (open on one side). The other 232 are sealed in solid walls on both sides, so nobody can see or reach them, and they were left alone.
- `door_probe.py` finds the doors, `expand_doors.py` plans what to build, and real Minecraft built it in the Bake world (3 passes).
- **163 of the 180 reachable doors now open onto real space:**
  - Doorways and corridors (1 to 8 blocks) through to the cell, walkway or hidden gap behind the outer wall.
  - 20 small 3x2 rooms.
  - A pressure plate on the new side, so the iron door opens from there. Corridors into a cell get no plate, so prisoners can't let themselves out.
- 17 doors were left: building behind them would break glass, redstone, lava or the outer wall.
- The planner never cuts redstone, containers, doors, glass, water or lights, and every new space has a floor, so nothing opens onto the void.
- The episode route (G1 to G8, the hero and ally cells) was not touched. The gate/key check of the new zip still passes, with the loot unchanged (465 containers).
- Backups: the world before this change is saved as "Null Prison - Bake (before expand)" in .minecraft/saves, and the old zip as `source/null_prison_before_expand.zip`.

## Bot key kits (datapack `null_prison_np.zip`)

A kitted bot carries every gate key. When it walks up to a lock, the right banner goes into its hand and the gate opens. Tested in real Minecraft: a bot with no key in its hand opened G3, and its hand switched to the Warden Key.
- `/function np:bots/kit`: kit every bot within 10 blocks of you. It holds the Block Key in its main hand and the Cell Key in its off hand.
- `/execute as <bot> run function np:bots/kit_self`: kit one bot.
- `/function np:bots/kit_all`: kit every bot in the loaded map.
- `/function np:bots/auto_on` / `auto_off`: every bot that appears near a player gets the kit automatically.
- `/function np:bots/kit_cells_on` / `kit_cells_off`: kitted bots nearby also open cell doors they walk past. Off by default, so guards don't free the hero by accident.
- `/function np:bots/unkit`: take the kits back from bots within 10 blocks. `/function np:bots/count`: count kitted bots.
- **Careful in the story:** a kitted bot standing next to a closed gate opens it. Don't kit guards that stand near G3 before the hero has the Warden Key, or near G5 after beat 9 slams it shut. Keep `auto_on` off while recording those beats, or tag those guards `np_nokit`.
- Unchecked: whether Unstable's own NPCs are real entities that commands can give items to. If `kit` says "0 bots", they aren't. In that case, use summoned mobs or armor stands as guards.

## Deployed to the live server (2026-12-20, approved by the director)

1. PebbleHost manual backup "Dec-20-2026-18" (7.69 GB) made first. It's kept 7 days; restoring it costs $7.50 on the current plan.
2. `plugins/UnstableSMP/maps/null_prison.zip` was renamed to `null_prison_original.zip.bak`. The new `null_prison.zip` was uploaded; its SHA-256 matched the local file before upload.
3. `null_prison_np.zip` was uploaded to `world/datapacks/` and enabled with `minecraft:reload` (`datapack list` shows `file/null_prison_np.zip`).
4. The server was stopped with 0 players online. The old map world folder was renamed to `map_null_prison_old`, then the server was started. Unstable built `map_null_prison` from the new zip: a pressure plate from the door expansion is there (`NEW-MAP-OK`).
5. The dimension id `minecraft:map_null_prison` is confirmed. `/function np:setup` ran with `#fail = 0`.
- To undo: stop the server, delete `map_null_prison`, rename `map_null_prison_old` back and `null_prison_original.zip.bak` back to `null_prison.zip`, delete `world/datapacks/null_prison_np.zip`, start.
