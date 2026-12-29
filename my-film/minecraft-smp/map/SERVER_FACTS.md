# Production server facts (read-only check, 2026-12-20, via PebbleHost panel in the director's Chrome)

Nothing on the server was changed. No files were saved, no commands sent.

- Host: PebbleHost, plan "8GB Budget", node panel-game-05. Status Running, memory 6.32 / 8 GB in use at check time.
- Server jar: **paper-1.21.11.jar** -> build everything for **Minecraft Java 1.21.11** (Paper).
- server.properties (relevant): level-name=world, gamemode=survival, difficulty=easy, enforce-whitelist=true, allow-flight=false, generate-structures=true. (The file also holds a management secret: never copy it into notes.)
- Plugins: UnstableSMP.jar (Eyesout's Unstable), UnstableSMPFarlands.jar, DistantHorizonsSupport-0.14.0.jar, RecordingWorld.jar, spark. **No WorldEdit / FAWE installed.**
- Worlds on disk: world, world_nether, world_the_end, farlands, spokelands and ~37 `map_*` worlds (incl. `map_null_prison`, `map_law_hq`, `map_capital_city`). Large map zips (maps-1/2/3.zip) sit in the root.
- **Backups: none.** Daily/hourly plan: "No backups". Manual backups 0/2 used. -> Before ANY approved live change: press "Create manual backup" in the panel (director's action/approval), or download the target world folder over SFTP first.

## How the map gets onto the server (no WorldEdit needed)
`plugins/UnstableSMP/schematics/README.txt` says the plugin's bots build `.schem` (WorldEdit), `.litematic` or `.nbt` files from that folder:
- `/bot spawn`, then `/bot build <name> [builders] [slow|fast]` builds in front of the player, facing the player's direction.
- Pasted like WorldEdit: whatever is in the way is removed. Blocks only (no chest contents, sign text or entities).
- `/bot build list`, `/bot build speed fast`, `/bot build stop`, `/bot build continue`.
So the prison ships as Sponge `.schem` files (1.21.11 block ids) uploaded to `plugins/UnstableSMP/schematics/`, in a NEW world or an empty area, after a backup. Bonus shot: the bots building the prison on camera.
