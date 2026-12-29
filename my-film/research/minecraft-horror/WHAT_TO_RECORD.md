# I Spent 100 Days Alone. Then I Joined My Own World.

You play and record. Claude does the story, the narrator, the cutting, the sound and the cover.

## The story

You are alone in the world. On day 3 the chat says that a player joined. **It is your own name.**
From then on he is always one step ahead of you: he takes your torches, digs under your house and leaves signs.
Every time you see him he is a little closer, and he looks exactly like you.

**The end (day 100):** you finally stand in front of him. The chat says: "(your name) left the game".
But you are still standing there. So which one of you was real?

## Session 1: days 1 to 10

A Minecraft day is 20 minutes, so 10 days are up to 3 hours 20. All 100 days would be about 33 hours.
Keep this world: every session goes on where the last one stopped.
If session 1 turns out great, it can already be a video of its own.

| Day | What you do | The scare (type it, then act normal for a few seconds) |
|---|---|---|
| 1 | Wood, food, a small house near a dark forest. Say out loud that you are alone. | none |
| 2 | Go mining. Put torches everywhere. | `/fakeSteps @s` in the cave |
| 3 | Come home in the evening. | `/addFakeJoiner YOURNAME`, then open the player list with Tab |
| 4 | Make the house safer: door, fence, light. | `/breakTorches @s 5 25` while you are inside |
| 5 | Look for him outside. | `/spawnFakePlayer @s YOURNAME 40 true`, far away. Do not walk to him |
| 6 | Mine under your house. | `/fakeMining @s` |
| 7 | Find a sign near your house and read it out loud. | place it yourself before: "YOU ARE IN MY HOUSE" |
| 8 | Stay awake all night, hiding inside. | `/fakeSteps @s`, later `/spawnFakePlayer @s YOURNAME 20 true` |
| 9 | Build a trap for him. | no command. Let the silence work |
| 10 | Check the trap. Your own bed is gone and stands inside the trap. | `/spawnFakePlayer @s YOURNAME 8 false`, very close, with your name on him |

Replace YOURNAME with your real player name: then he wears your own skin.
From The Fog also does things by itself. If something good happens, follow it and forget the table.

## While you play

- **Talk all the time**, like to a friend: what you see, what you think, what you are afraid of.
- When something scary happens, stay on it for 5 to 10 seconds. Do not turn away at once.
- Before every new day, say "day four" out loud. Then I find it when I cut.
- Dying is fine. Keep recording and go back.
- Typed commands are cut out. Turn off their answer in the chat with `/gamerule` (send command feedback: false).
- Start Flashback's recording at the same time as OBS.
- Close Discord and other windows, so nothing private gets into the picture.

## OBS, once

1. Settings, Video: Output resolution **1920x1080**, 60 FPS.
2. Settings, Output, Recording: encoder **NVIDIA NVENC**, rate control **CQP**, value **20**. Tick audio tracks **1, 2 and 3**.
3. Edit, Advanced Audio Properties: microphone on tracks **1 and 2**, game or desktop sound on tracks **1 and 3**.
4. Minecraft: Music **0 %**.
5. Record one minute first, stop, and tell Claude. Claude checks picture and sound before you play for hours.
