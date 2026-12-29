# Recording day: "I Escaped Minecraft's Most Secure Prison"

Real gameplay on the PebbleHost server (Paper 1.21.11, UnstableSMP). One player: **wemmbu201**. You play, OBS records, and the story fires by itself.
Story and beats: `EPISODE1_NULL_PRISON.md`. Map, gates and keys: `DEPLOY_NULL_PRISON.md`. Every `np:` command below exists in `build_null_prison_pack.py`.

---

## 1. Pre-flight checklist

### OBS
- [ ] Video: base and output **1920x1080, 60 fps**.
- [ ] Output → Recording: **MKV**, AMD AMF H.264 (or x264), CQP 18-20, keyframe 2 s. Remux to MP4 afterwards (File → Remux Recordings).
- [ ] Audio: **track 1 = game (desktop audio)**, **track 2 = microphone**. In Output → Recording, tick tracks 1 and 2.
- [ ] Source: Game Capture of Minecraft (use Window Capture if it shows black).
- [ ] **Test clip first:** record 10 s, talk, and break a block. Play the file in VLC (Audio → Audio Track) and check that track 1 has only game sound and track 2 has only your voice.

### Minecraft client
- [ ] **GUI scale 2 or 3**, FOV 70-80, brightness about 60%, render distance 12+.
- [ ] Music 0%. Keep blocks, ambient, players and hostile creatures on.
- [ ] Chat visible, text size 1.0, delay 0. Rook only talks in chat, so chat is part of the story.
- [ ] **F1** hides the HUD for clean shots. Press it again to bring the HUD back.
- [ ] **F3 off on camera.** Use it only between takes (see the dimension check below).
- [ ] **Lunar Client:** turn off every HUD mod (FPS counter, hit-reg / hit-colour, keystrokes, CPS, coordinates, armour status). They show up in the recording.
- [ ] **Litematica:** its overlay shows in your screenshots. Turn off its rendering in its menu (opens with **M** by default), or launch a profile without it.

### Are you in the right map? (do this every session)
An old broken copy, `map_null_prison_old`, also loads, and its hoppers are empty. Press **F3** and read the dimension line. It must say **`minecraft:map_null_prison`**, not `..._old`.
If it is wrong, an operator runs:
```
/execute in minecraft:map_null_prison run tp wemmbu201 10000799.5 110 10000167.5
```

### Reset the map before each take (stand inside the map, as op)
| Order | Command | What it does |
|---|---|---|
| 1 | `/function np:setup` | Loads all 16 locks, closes all 8 gates and the hero/ally cells, puts the Exit Key, Armory Key and Warden Log back in the warden's chest. **Wait for the green line** "ready: all 8 gates closed...". If red lines show, run it again. |
| 2 | `/function np:loot/restore` | Optional: puts the original loot back (netherite, potions...). Reports "loot restored in N of 431 containers". |
| 3 | `/function np:gates/status` | Every gate should say `closed`. |
| 4 | `/function np:rec/clean_items` | Removes stray dropped items within 40 blocks of you. |
| 5 | `/function np:story/start` | **Start of the take.** Puts you in the cell in adventure mode, clears your inventory, closes your cell, beat 1. Run it yourself, because it acts on whoever types it. |

Other helpers: `/function np:story/beat` (shows the current beat), `/function np:story/jump_<1-10>` (jumps the story to a beat), `/function np:story/stop`, `/function np:keys/<cell|block|warden|exit|armory>` and `/function np:keys/all`, `/function np:gates/toggle_g1` to `toggle_g8` (flips one gate; check `gates/status` first), `/function np:rec/hero_cell_open` / `hero_cell_close`.

**Important about keys during the story:** `story/start` tags you `np_manual`. That means holding a key at a lock does NOT open it for you. You must **put the banner in the dropper and press the button** (that's the shot we want anyway). Guards still open locks just by standing at them. To get auto-open back outside the story: `/function np:rec/manual_off`.

### Guards (Unstable bots and other mobs)
- **Auto-kit is ON by default.** Every guard-type mob within 64 blocks of you is kitted: an Unstable bot or mannequin, villager, illager, zombie, skeleton, iron golem or armor stand. It holds 3 key banners: Block Key in the main hand, Cell Key in the off hand, Warden Key on its head. At any gate it swaps in the key that gate needs, so it opens all 8 gates. A killed guard **drops the 3 banners it is carrying**.
- During beats 1-9, guards never open G3 or G5. Only you do. They **can** open G1, G2, G4, G6, G7 and G8 by walking up to them.
- Kit control: `/function np:bots/kit` (bots within 10 blocks), `/function np:bots/count`, `/function np:bots/unkit`, `/function np:bots/auto_off` / `auto_on`. To keep one mob without keys: `/tag <mob> add np_nokit`.
- **Unstable bot commands:** `/bot spawn` is confirmed (from the plugin's own README). **`/tpbots`, `/kit` and `/prison` are NOT verified. Check with `/help bot` (and `/help` for the others) in game before the session.** Write down the real syntax here:
  - spawn: `/bot spawn` (confirmed)
  - bring bots to me: ________ (check `/help bot`, maybe `/tpbots`)
  - give gear: ________ (check, maybe `/kit`)
  - prison/guard mode: ________ (check, maybe `/prison`)
- After spawning bots, run `/function np:bots/count`. If it says 0, the Unstable bots are not normal entities, so use armor stands, mannequins or villagers as guards instead (vanilla example: `/summon minecraft:armor_stand ~ ~ ~`).
- Difficulty is easy. Zombies, skeletons and illagers **will attack you**. Use them only for a fight scene. Patrol and "watching" guards should be bots, armor stands or villagers.

---

## 2. Scene by scene

`TP` means `/execute in minecraft:map_null_prison run tp @s <x y z>`. You only need the reset if a take fails. Otherwise just keep playing.

| #   | Scene                  | Where                                                               | Do in game                                                                                                                                                                           | Say (one idea, improvise)                 | If the take fails                                                                                                                                                      | Camera tip                                                                                    |
| --- | ---------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| 1   | Wake up in the cell    | Hero cell 10000902.5 110 9999950.5                                  | After `story/start`, wait for the "NULL PRISON / Day 1" title, then look at the bars, the door and the walls                                                                         | "Day one... no windows, no clock."        | `np:setup`, wait for green, then `np:story/start`                                                                                                                      | Look around slowly. Shoot the B-roll later with `np:cam/cube_overview` and `np:cam/hero_cell` |
| 2   | The voice              | Same cell                                                           | Rook talks in chat (4 lines). Walk to the wall and stop                                                                                                                              | "Who's there?"                            | `np:story/start`                                                                                                                                                       | Stand still so the chat is readable. Don't press F1 here                                      |
| 3   | Key under the door     | Cell door 10000906 110 9999950                                      | Pick up the light gray **Cell Key**, hold it, and stand at the door. It opens by itself. **Then switch to another hotbar slot**, or you'll open every neighbour's cell you walk past | "He just... gave me a key?"               | `np:story/start` (it re-closes the cell and resends the key)                                                                                                           | POV on the banner, then B-roll with `np:cam/hero_door_out`                                    |
| 4   | Walk, don't run        | Walkway south, then the big tunnel west (hub 10000838 110 10000086) | Walk (no sprint). A glowing brown banner (**Warden Key**) appears in the tunnel when you get close                                                                                   | "How does Rook know where everything is?" | `/execute in minecraft:map_null_prison run kill @e[type=item,tag=np_story]`, TP 10000824.5 110 10000087.5 (hub camera spot), `np:story/jump_4`, walk east to the key   | Smooth camera (F8) while walking. B-roll with `np:cam/cell_walkway` and `np:cam/hub`          |
| 5   | The Warden Key         | Same spot                                                           | Pick it up and look at it                                                                                                                                                            | "The warden's own key."                   | TP 10000838.5 110 10000086.5, `np:story/jump_5` (it gives you the key if you don't have it)                                                                            | F1 for a clean close-up of the banner in hand                                                 |
| 6   | Gate 3                 | G3 lock 10000796 110 10000012                                       | **Put the brown banner in the dropper, then press the button.** The door slides and the banner comes back                                                                            | "It eats the key... and spits it back."   | `np:gates/status`. If G3 is open, `np:gates/toggle_g3`. Then `np:keys/warden`, TP 10000797.5 110 10000017.5, `np:story/jump_6`                                         | B-roll with `np:cam/gate_g3`                                                                  |
| 7   | Warden's chest and log | Chest 10000820 112 9999913 (past G3)                                | Open the chest: Exit Key (red), Armory Key (black), **Warden Log**. Read page 2 out loud on camera, then pause                                                                       | Read it, pause, then "...who is R?"       | `np:setup` (refills the chest; it also closes G3), wait for green, `np:keys/warden`, TP 10000797.5 110 10000017.5, `np:story/jump_6`, open G3 again, walk to the chest | Hold the book open 3 to 4 s per page (zoom in the edit). B-roll with `np:cam/warden_chest`    |
| 8   | Gate 5                 | G5 lock 10000723 110 10000105 (far west)                            | Run back, put the **Exit Key** in the dropper, press, and go through                                                                                                                 | "Last gate. Don't look back."             | `np:gates/status`. If G5 is open, `np:gates/toggle_g5`. Then `np:keys/exit`, TP 10000730.5 110 10000104.5, `np:story/jump_8`                                           | B-roll with `np:cam/gate_g5`                                                                  |
| 9   | Betrayal               | Just past G5, 10000721 110 10000119                                 | LOCKDOWN title and bells, G5 slams shut, Rook: "Thank you for testing my locks, Subject 47." **Turn around slowly and look at the gate. Say nothing for 3 s.**                       | Silence, then "Rook... was the Warden."   | Same as scene 8 (close G5, Exit Key, TP to G5, `jump_8`, go through again)                                                                                             | No talking over the bells. Reverse angle later with `np:cam/gate_g5`                          |
| 10  | Floor two              | West tunnel 10000640 110 10000065                                   | Run down the tunnel into the netherrack land. "TO BE CONTINUED" appears                                                                                                              | "Floor... two?"                           | TP 10000640.5 110 10000065.5, `np:story/jump_10`                                                                                                                       | Keep running until the title is gone. B-roll with `np:cam/west_tunnel`                        |

**B-roll pass (after the main take):** `/function np:cam/<name>` puts you in spectator at the spot: `hero_cell`, `hero_door_out`, `cell_walkway`, `cube_overview`, `hub`, `gate_g3`, `warden_chest`, `gate_g5`, `west_tunnel`, `market`. Record 10 s still, then one slow pan. Get back with `/gamemode adventure`, a TP, and `np:story/jump_<n>`.

---

## 3. One player: workarounds for "second actor" moments

| Moment | Workaround |
|---|---|
| Rook (cellmate / Warden) | Already solved: the datapack types Rook's lines in chat on cue. You never see Rook, and that is the twist. His voice is added later as offline TTS from the chat lines. |
| Key slid under the door | Automatic at the end of beat 1 (`np:keys/slide_cell_key`). |
| "Someone left me a key" in the tunnel | Automatic at beat 4 (glowing Warden Key). |
| Guards patrolling / watching | Unstable bots (`/bot spawn`; check `/help bot` for move/teleport commands), or armor stands / mannequins / villagers placed along the walkway. They get keys automatically. |
| A guard opens a door (show the system) | A kitted guard walks up to any gate **except G3/G5** (e.g. G4 with the Block Key) and it opens. Or fake it: `np:gates/toggle_g4` while the guard is in frame. |
| Fight a guard and take his keys | Summon one hostile guard (e.g. a vindicator) in a side corridor, kill it, and pick up the 5 dropped banners. **Do this after beat 7 only**, or you'll have the Exit Key too early. |
| Lockdown / alarm | Automatic at beat 9. For extra takes or B-roll: `/function np:rec/alarm`. |
| Gate slams behind you | Automatic at beat 9. For a retake: `np:gates/toggle_g5`. |
| Neighbour prisoner in the next cell | `np:rec/ally_cell_open` / `ally_cell_close` (cell at 10000902.5 110 9999958.5). Put a villager or armor stand inside as the "other prisoner". |
| Reaction shots (your face is not on camera) | Your mic is the reaction. Keep talking short and natural. Silence at beat 9 is on purpose. |

---

## 4. What I need after recording

- **All raw OBS files, untouched**: the MKV originals plus the remuxed MP4s. Don't trim, re-encode or "fix" them. Both audio tracks must stay separate.
- A short take log (a text file next to the videos): file name, scene number, take number, good/bad, anything that broke (for example "bot opened G4 by itself at 12:40").
- B-roll clips are labelled by camera name (`gate_g3`, `hub`...).
- The **narration is written later, from the real footage**, with timestamps and delivery notes. You don't need any script on recording day beyond the one-line ideas above.

## Update 2026-12-21: iron block doors, guards, cells
- The 11 3x3 iron-block doors on the prison's outer wall (e.g. 10001074 111 9999832, by the arrival point) now open for anyone holding any Null key (cell, block, armory, warden, exit) standing next to them, from either side; kitted guards open them too. They shut about 6 s later, never while someone stands in the doorway.
- Behind each is a guard post: chest with loot, barrel, anvil, crafting table, soul lanterns, barred windows over the lava.
- Built live with `function np:iron/build`. If the map is ever re-unpacked from null_prison.zip, run it again.
- Gray Shield guards drop all 5 keys at the killer's feet. Holding the Cell Key next to a cell door opens it.
- Backups: /np_backup_map_null_prison_before_ironposts.tar.gz, /world/datapacks/null_prison_np_v3_before_ironposts.zip.bak
