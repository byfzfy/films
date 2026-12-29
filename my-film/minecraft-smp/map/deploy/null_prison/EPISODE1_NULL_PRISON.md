# Episode 1: "I Escaped Minecraft's Most Secure Prison"

Real gameplay on the null_prison map, recorded with OBS. One real player: you. Rook, the "cellmate", is a voice in chat played by the datapack, which is why the twist works: you never see Rook, and Rook turns out to be the Warden.
Story beats fire by themselves when you reach each place (`/function np:story/start`), so you just play.

## Story in one line
A new prisoner trusts the voice in the next cell, escapes gate by gate with stolen banner keys, reads the Warden's log, and learns too late that "Rook" planned every step. The lockdown hits, and the tunnel "out" only leads to floor two.

## Beat sheet (about 10 to 12 minutes once edited)

| # | Where | What happens in game (automatic) | You do | Voice-over / live line (suggestion) | Camera |
|---|---|---|---|---|---|
| 1 | Hero cell | Title "NULL PRISON / Day 1" | Look around the cell, the door, the bars | "Day one. No windows, no clock, no way out... supposedly." | `cam/cube_overview` establishing shot, then your POV |
| 2 | Cell | Rook: "Psst. New guy..." (4 chat lines) | Walk to the wall, listen | "Someone's on the other side of this wall." | `cam/hero_cell` |
| 3 | Cell | The Cell Key slides under the door | Pick it up, hold it, stand by the door: the lever flips and the door opens | "He just... gave me a key?" | POV + `cam/hero_door_out` for the door opening |
|   |   | Note: holding the Cell Key opens **every** cell door within 2 blocks. Switch to another hotbar slot once you're out, or you'll open your neighbours' cells while walking past. | | | |
| 4 | Walkway | Rook: "Don't run... I left you a present." When you get close, a glowing brown banner (Warden Key) appears in the big tunnel | Walk (don't sprint) south along the walkway, then west | "Why does Rook know where everything is?" (plant the clue) | `cam/cell_walkway`, then `cam/hub` |
| 5 | Big tunnel | Rook: "The warden's own key. Gate three." | Pick up the Warden Key | | POV close-up of the banner in hand (F1 to hide the HUD) |
| 6 | G3 | Rook: "Banner in the slot. Then the button." | Put the Warden Key in the dropper, press the button: the hidden piston door slides, the banner comes back | "This gate eats keys... and gives them back." | `cam/gate_g3` + POV |
| 7 | Warden's wing | Rook: "The red banner... Gate five." | Open the chest: Exit Key + Armory Key + **Warden Log** book. Read the book on camera. | Read page 2 aloud: "He trusts Rook. Good. Let him run." Pause: "...who is R?" | `cam/warden_chest`, then zoom on the book in the edit |
| 8 | G5 | Rook: "Don't look back." | Run back to G5, insert the Exit Key, press, go through | "Last gate. Don't look back." | `cam/gate_g5` |
| 9 | Past G5 | **BETRAYAL**: LOCKDOWN title, bells, G5 slams shut behind you. Rook: "Thank you for testing my locks, Subject 47." | Turn around, look at the closed gate | Silence. Then: "Rook... was the Warden." | POV, then `cam/gate_g5` reverse |
| 10 | West tunnel | Rook: "You didn't escape. You reached floor two." "TO BE CONTINUED" | Run down the tunnel into the netherrack lands | "Floor... two?" | `cam/west_tunnel`, end on the title |

If something breaks during a take: `/function np:story/jump_<1-10>` restarts from that beat, and `/function np:story/beat` shows the current beat.

## Before each recording session

1. Map ready (see DEPLOY): `/function np:setup`, then wait for "ready: all 8 gates closed".
2. Optional loot: `/function np:loot/restore`.
3. Clean floor items: `/function np:rec/clean_items` (near you).
4. `/time set midnight` isn't needed (the map is underground). `/gamerule doDaylightCycle false` is fine.
5. Start the story at the beginning of the take: `/function np:story/start`. This teleports you into the cell in adventure mode, clears your inventory and closes your cell.
6. Unstable guards: watch what they do on the first test run. If they attack before beat 9, record the beats in pieces and cut.

## Camera shots (spectator)

`/function np:cam/<name>` switches you to spectator and places you there. Get back with `/gamemode adventure` and `/function np:story/jump_<n>`.
Names: `hero_cell`, `hero_door_out`, `cell_walkway`, `cube_overview`, `hub`, `gate_g3`, `warden_chest`, `gate_g5`, `west_tunnel`, `market`.
Record B-roll for each spot: 10 s still, then a slow pan (move the mouse slowly). For moving shots, Minecraft's own smooth camera helps (default key: F8).

## OBS settings (recording)

- Output → Recording: **MKV** container (remux to MP4 afterwards: File → Remux), encoder **AMD HW H.264/HEVC (AMF)** or x264 if there is no AMD GPU, rate control **CQP 18-20**, keyframe 2 s.
- Video: base and output **1920x1080**, **60 fps** (cut to 30 later if needed).
- Audio: track 1 = desktop (game), track 2 = microphone. In Output → Recording, tick tracks 1 + 2 so voice and game stay separate for the edit.
- Source: **Game Capture** of Minecraft (or Window Capture if Game Capture is black).
- Test 10 seconds first and check that the file plays with game sound and mic on separate tracks.

## Minecraft settings for the video

- FOV 70-80, GUI scale 2 or 3, brightness about 60%, render distance 12+.
- Chat on and visible (Rook's lines are part of the story; restyle them as subtitles in the edit). Chat Text Size 1.0, Chat Delay 0.
- F1 hides the HUD for cinematic shots, F3 never on screen. Turn off any FPS overlay or other HUD from your client while recording.
- Music volume 0 (the score is added in the edit). Keep blocks, ambient and player sounds on.

## After recording (editing comes later)
Keep every raw file. Log the takes (beat, take number, good/bad) in a text file next to the recordings. The edit (cuts, zooms, sound design, music, subtitles) starts only once the real footage exists.

## Rehearse offline first (no risk to the server)

`Null Prison - Rehearsal/` is a single-player copy of the map with the pack already installed (Minecraft **1.21.11**, cheats on, creative).
Copy it into your saves folder (PowerShell):

```powershell
Copy-Item -Recurse "$env:USERPROFILE\OneDrive\Escritorio\films\my-film\minecraft-smp\map\deploy\null_prison\Null Prison - Rehearsal" "$env:APPDATA\.minecraft\saves\"
```

Open it, run `/function np:setup`, wait for the green "ready" line, then `/function np:story/start`, and walk the whole episode once.
This world was built from the map files but has not been opened in a real game client yet. If it shows a datapack warning, choose "Safe mode" / vanilla and tell me.
