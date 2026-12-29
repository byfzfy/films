# Deploying Ironhold to the PebbleHost server (ONLY after the director approves)

Nothing here has been done. The live server is untouched. Each step is a live change.

## 0. Backup first (the server has NO backups today)
1. Panel -> Backups -> **Create manual backup** (0/2 slots used).
2. Also download over SFTP: `world/datapacks/` and `plugins/UnstableSMP/maps/maps.yml`. These are the only existing things this deploy changes.

## 1. Check the zip layout matches the plugin's
Open one existing small map zip, e.g. `plugins/UnstableSMP/maps/lakerek_temple.zip`. If `level.dat` and `region/` sit at its root, `deploy/ironhold_prison.zip` already matches. If they sit inside a folder, re-zip ours the same way.

## 2. Add the map
1. Upload `deploy/ironhold_prison.zip` to `plugins/UnstableSMP/maps/`.
2. Add `- ironhold_prison` to the `open:` list in `maps.yml`.
3. Restart, or use the plugin's own map reload if it has one. The world should appear as `map_ironhold_prison`, like the other `map_*` worlds.

## 3. Add the datapack (doors, keys, vault, cameras)
1. Upload the folder `deploy/world-datapacks/ironhold_prison` to `world/datapacks/`. Paper only loads datapacks from the main world.
2. `/reload` (or restart), then `/datapack list` should show `file/ironhold_prison`.
3. Check the dimension id: `/execute in minecraft:map_ironhold_prison run say ok`.
   - If that errors, find the real id (`/execute in <TAB>`).
   - Rebuild with `python -X utf8 build_prison.py --schem-only --server-dim <id>` and upload `out/datapack-server/ironhold_prison` again.
4. In the map: `/function prison:setup`.

## 4. Smoke test on the server (5 min)
- `/function prison:keys/cell`, walk to the hero cell door A-04: it opens, then closes when you walk away.
- `/execute as <a bot> run function prison:keys/hand_cell`, walk the bot to a cell door. If it doesn't open, the bot is not holding the item in its main hand. Report what `/data get entity <bot> equipment` shows.
- Press the pantry button: the wall block slides away for 10 s.
- `/function prison:keys/vault` at the vault door: it opens column by column. `/function prison:setup` resets everything.

## Alternative: bots build it on camera
`deploy/ironhold_prison.schem` (141x66x148, blocks only):
1. Upload it to `plugins/UnstableSMP/schematics/`.
2. Run `/bot spawn` then `/bot build ironhold_prison 20 fast` in an empty flat area. It is pasted like WorldEdit, so whatever is in the way is removed.
3. The datapack coordinates then won't match, so use this only for the "bots built the prison" B-roll, in a throwaway world.

## Rollback
Delete the zip and the `maps.yml` line, delete `world/datapacks/ironhold_prison`, `/reload`. Or restore the manual backup.
