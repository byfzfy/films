# Creator notes: scripted SMP editing research (captions + heatmap only)

Collected 2026-12-20 with yt-dlp `--skip-download` (metadata, chapters, heatmap, YouTube auto captions). No video, audio or storyboard images were downloaded. **Nothing was watched or heard.** Raw data: `raw/`. Reproducible numbers: `analysis.json`, `ANALYSIS.md`, made by `analyze.py`.

How to read the evidence:
- **Observation** = what the caption text, caption tags, chapters or metadata contain. **Interpretation** = marked *(interp.)*.
- Every figure: source yt-dlp, collected 2026-12-20.
- **Heatmap** = YouTube "most replayed", replay intensity normalised 0-1 per video, in 100 buckets (one bucket is duration/100: 22 s to 101 s here). It is **not retention**. A peak is a window, not a moment. Peaks in the last 60 s are flagged as the end-screen region (may be scrubbing or the end card).
- **WPM** counts spoken ASR words. It excludes `[tags]` and `>>` speaker-change markers. **Turns/min** = `>>` markers per minute, an ASR dialogue-turn proxy. Some caption files have no markers (CNzhqZu3DIs = 0), so treat it as rough.
- **Caption tags** (`[music]`, `[laughter]`, `[screaming]`) come from ASR. How often they appear depends on the caption style: some files never emit `[laughter]`. They are weak evidence of where music or laughter sits. They do not show which music.
- Every studied video is long-form, from 37 min to 4 h. Note this before copying any pacing into a shorter episode.
- No video had manual subtitles; all captions are ASR. `y8ZDtmZK56M` has no heatmap and no chapters.

---

## 1. ParrotX2 (Parrot)

| id | title | dur | views |
|---|---|---|---|
| y8ZDtmZK56M | 100,000 Player Minecraft War: Nether VS Overworld | 3:59:59 | 6,970,164 |
| CNzhqZu3DIs | Escaping Paragon: The Perfect Minecraft Prison | 46:09 | 14,640,308 |
| 9-j9GWjyWpY | 1000 Players Simulate End Prison in Minecraft | 1:31:40 | 8,147,955 |
| NT2Is90lFoI | Unstable SMP: Civil War FINALE | 1:17:55 | 7,109,745 |
| zMoihcFz2kY | I Exposed a Corrupt Minecraft Civilization | 52:28 | 6,218,304 |
| BWmWZTDxFrk | Escaping the Minecraft Underworld | 1:17:57 | 8,339,633 |

(views/durations: yt-dlp, collected 2026-12-20)

**Hook pattern (first 30 s, paraphrased).**
- CNzh 0:00-0:10 names the prison, calls it perfect and says it exists only to hold him. The setting follows: one obsidian platform above lava.
- CNzh 0:31: the jailer is his former best friend.
- CNzh 0:58: he says there must be a way out.
- 9-j9 and BWmW open with "I'm currently trapped" at 0:00. 9-j9 adds a mystery: he does not know who built the prison or why. BWmW lists his handicaps by about 0:45: he cannot place or break blocks, his coordinates are broken, and he must protect 1,000 under-geared players.
- NT2I, zMoi and y8ZD open with a world-state recap told by the narrator, ending in a personal vow or threat.
- Recurring vow phrase: Parrot promises he will get out or win back "someday, somehow". Found at BWmW ~0:10, CNzh 3:45, 9-j9 7:21 and NT2I in the last 60 s. *(interp.)* It works as a signature line that restates the title promise.

**Title promise timing.**
- Prison/escape videos state it almost at once: CNzh "prison" 0:00 and "escaping" 0:19; 9-j9 "prison" 0:00; BWmW "underworld" 0:03 and "escaping" 0:12.
- The war or exposé titles pay off the title word later: y8ZD "war" 11:25; zMoi "exposed" 50:32.

**Pacing.**
- WPM overall is 95-117, the lowest of the four creators. The first minute runs 125-161 words.
- Turns/min run 0-7.9.
- `[music]` tag rate is 3.8-13.1 per 10 min. `[laughter]` stays at or under 1.3 per 10 min, the least comedic tone of the four.

**Most-replayed moments (what the captions say happens).**
- CNzh 41:32-41:59 (1.0) and 43:50-44:18 (0.854): the warden begs him to hand something over, he answers that it is all his, and then the captions are only `[music]` tags with no dialogue from about 41:41 to 43:02. After that the video is almost wordless to the end (music tags, no subscribe line in the captions). *(interp.)* The emotional climax is carried by picture and music, not words.
- CNzh 33:41 (0.387): the warden lists every item in Parrot's inventory, revealing total surveillance. 38:45 (0.425): the warden admits he kept the spyglass, an object of their old friendship.
- 9-j9 11:00-11:55 (0.453): an inmate reveals that the prison belongs to Spoke, Parrot's friend. 1:16:05 (1.0): a final duel, ending in a surrender demand and `[music]`.
- BWmW 45:12 (1.0): the group sees friends who are dead, called "fake players". The captions show confusion and disbelief.
- NT2I 35:50 (1.0): the hostage/food crisis; the villain asks hostages whether they miss their friends. NT2I 59:13 (0.884): an evacuation order before the battle. 1:14:48 (0.809): the villain claims the kingdom.
- zMoi 18:53-19:24 (1.0): a hired killer arrives to hunt Parrot and his friend.

**Reversals in the captions.**
- CNzh: 0:31 the jailer is a former friend. ~3:10 his first climb out lands him in a second, larger prison. 11:59-13:06 he stages a fake escape route for the watchers while secretly building a stasis teleport. 21:26 he plays friendly games with the warden to learn how he thinks. 29:32 a second staged escape is a trap for a guard. 33:41 the surveillance reveal.
- 9-j9: 11:00 the prison owner is revealed; 1:13:26 a character admits he lied.
- BWmW: 51:26 a boatman refuses passengers and someone is killed. 1:12:29 the gatekeeper says nobody has brought others to the gate before.

**Ending pattern.**
- 4 of 6 end the same way. The narrator sums up the loss or new status, a new threat appears, and a standard CTA follows: subscribe to see what happens next, and watch the other members' perspectives.
- The new threat varies: an ultimatum message read aloud (9-j9), being taken somewhere unknown (BWmW, to the End), or exile plus a vow (NT2I).
- CNzh is the exception: no CTA in the captions, and it ends on about 2.8 min of `[music]` tags.

**Not verified (needs picture/sound).** Camera moves, colour grade, shot length, which music plays and how it is cut, SFX design, subtitle/graphics style, whether the dialogue is voice-acted or live, and what is on screen during the wordless CNzh climax.

---

## 2. Spokeishere (Spoke)

| id | title | dur | views |
|---|---|---|---|
| FEropZ_Tq7Y | 1000 Players Simulate PRISON in Hardcore Minecraft | 2:49:05 | 7,123,982 |
| MaoQ9nXXIxg | I Got Betrayed by my 1000 Player Army... | 37:34 | 1,013,151 |
| 3WzeGqQIqWA | My Best Friend Died on the Unstable SMP | 1:03:04 | 4,648,346 |
| 65jnkBVYfqA | Breaking Hardcore Minecraft to Get Revenge | 38:46 | 3,522,506 |
| 8_Au10osdEo | Unstable SMP: Purgatory | 2:29:04 | 6,325,324 |
| 09kYLH4QQ24 | I Manipulated 1000 Players on the Unstable SMP | 47:04 | 1,231,556 |

**Hook pattern.**
- 3Wze 0:00-0:20 opens with a public ultimatum. Spoke will nuke the capital in one hour unless someone proves his best friend is alive. At ~0:22 the narrator jumps back in time to explain how he got there (flash-forward cold open).
- FEropZ 0:00-0:40 sets the rules: a huge prison, one life, items stripped. Then there are about 40 s with almost no caption words (0:59-1:39, one `[music]` tag), followed by a line welcoming them to their new home. *(interp.)* This is probably a visual reveal of the prison set; not verified.
- 8_Au 0:00: names the prison, gives its size and builder, and states today's goal of freeing every prisoner. A recap of the last attempt follows.
- 09kY opens on comic banter, then narration about his army's power, then a self-mocking subscribe ask at ~0:50.
- 65jn: recap, the villain named, a vow of revenge by 0:50.

**Title promise timing.**
- "prison" at 0:02 (FEropZ); "best friend" at 0:20 (3Wze); "purgatory" at 0:00 (8_Au).
- MaoQ's title word "betrayed" does not appear in the captions until 33:38. The betrayal setup (lost control, overthrown) is narrated at ~0:30 without using the word.

**Pacing.**
- WPM overall is 122-176. MaoQ (176) and 09kY (170) are the fastest of all 24 videos.
- Turns/min run 4.4-10.8.
- Chapters, a real beat-cadence figure: MaoQ has 13 chapters, one every 2.89 min; 3Wze has 19, one every 3.32 min; 09kY has 14, one every 3.36 min; 8_Au has 20, one every 7.45 min.
- Chapter titles are story beats ("Internal betrayal" 09kY 17:09, "Betrayal at the bunker" 8_Au 1:33:00, "Leo's sudden attack" 3Wze 54:50).

**Most-replayed.**
- FEropZ 2:33:52-2:35:34 (1.0): the mastermind is named as the builder of the prison and the man behind everything, and Spoke rallies the prisoners to fight. FEropZ 20:17-21:58 (0.971): a failed breakout, a goodbye between friends who expect to be banned, then a summons to the leader.
- 8_Au 2:21:36 (1.0): the final standoff; the villain threatens to destroy everything with the totem.
- 3Wze 54:14 (1.0): a confrontation with taunts to "do it", then `[music]` tags.
- MaoQ 4:30 (1.0): the rebels announce a new leader who vows to hunt Spoke.
- 65jn 27:55 (0.975): a fight.
- 09kY 42:22 (1.0): Spoke breaks down emotionally, then his empire is attacked.

**Reversals.**
- FEropZ: 1:54:56 an ally learns the plan never included him. 2:33:52 the mastermind reveal. 2:45:16 a secret is exposed.
- 3Wze: 41:48 a supposedly dead friend is found alive (chapter "Reunited with old friend").
- 09kY: 17:09 internal betrayal (chapter).

**Ending pattern.**
- The villain gets the last scene. FEropZ ends on the warden ordering the prisoners prepared and the games to begin; that is the next episode, 8_Au. 3Wze ends on the antagonist's monologue.
- Or a hard cut mid-thought: 65jn's last line is the narrator saying he had forgotten one thing, then `[music]`.
- Or a dark turn: 09kY ends with Spoke declaring that the server needs a correction and an extinction.

**Not verified.** Same list as Parrot. Also what is shown during the FEropZ 0:59-1:39 caption gap.

---

## 3. wemmbumc (Wemmbu)

| id | title | dur | views |
|---|---|---|---|
| JzOZVD8z7YM | Escaping Prison on the Unstable SMP | 1:09:05 | 11,035,590 |
| FET2iLvAeQQ | I Became a Prisoner on the Unstable SMP | 48:03 | 7,744,290 |
| QlW3qCTCfK4 | I Secretly Joined My Enemy's Minecraft Team | 1:01:47 | 6,351,289 |
| j1cyBXZhqTs | I Faked My Death on a Hardcore Minecraft SMP | 57:35 | 12,615,044 |
| _hyFGrcVv5U | I Went to WAR on a Hardcore Minecraft SMP | 55:58 | 8,382,285 |
| KgsTBDRttPg | I Got Hunted By the Minecraft LAW | 1:18:08 | 9,639,044 |

**Hook pattern.**
- JzOZ is the cleanest prison hook in the set:
  - 0:03 he is in prison and scheduled for execution.
  - 0:10-0:25 the faction and its motive (law and order, an election promise to execute him).
  - 0:26 the goal plus a ticking clock (escape before the execution date).
  - 0:38 his last attempt failed and earned him a real-life week in solitary.
  - 0:43 the security, listed as three concrete obstacles: guardians causing mining fatigue, guards hidden in the walls listening, and an airlock on every room.
- FET2 0:00 is a flash-forward: Wemmbu stands with zero items in front of the largest crowd in the game. At ~0:25 the narrator jumps back to show how he got there.
- j1cy ~0:10 frames the premise as a "what if" question about faking a death.
- QlW3 ~0:55: the narrator flags one detail he has not mentioned yet (withheld information).
- _hyF ~0:50: the king privately orders a betrayal of their ally.

**Title promise timing.**
- JzOZ "prison" 0:03, "escaping" 0:26; j1cy "faked death" 0:14; QlW3 "secretly" 0:14.

**Pacing.**
- WPM overall is 122-151, but **the first minute is the densest of all creators: 203-233 words in 60 s in all 6 videos.** Parrot runs 125-161 and Spoke 118-193.
- Turns/min run 6.7-15.2. JzOZ, at 15.2, is the highest in the set: rapid back-and-forth dialogue.
- `[laughter]` reaches 3.0-5.4 per 10 min in JzOZ, FET2, _hyF and KgsT. *(interp.)* Comedy is woven into the prison and hunt videos.

**Most-replayed.**
- JzOZ 58:02-58:44 (1.0): the escape fight against guards; a guard pleads; Wemmbu demands a deal be confirmed.
- JzOZ 11:44 (0.729) and 15:53 (0.607): comic guard-training drills and a marching chant inside the prison.
- JzOZ 27:38 (0.624): a new prisoner arrives (a farmer locked up for nothing; running joke).
- j1cy 51:50-52:24 (1.0): two players realise their attacker was Wemmbu the whole time (identity reveal).
- FET2 27:23 (1.0): an ambush during an escort mission.
- KgsT 1:14:13 (1.0): an arrest threat, then a surprise rescue by a third player.
- QlW3 51:16 (0.794): betrayal or protection at the treasure, with `[music]` tags.

**Reversals.**
- JzOZ: 40:49-40:56 a secret sabotage plan, kept between two people. 58:58 a guard plans to blame two guard deaths on Wemmbu (framing).
- FET2: 9:36 a guard comes out of the wall the moment escape is mentioned (the surveillance is paid off). 36:03 a smuggling discovery.
- _hyF ~0:50: the secret betrayal order.
- j1cy 51:50: identity reveal.

**Ending pattern.**
- Each video ends with a new goal (JzOZ: return to the Farlands for power), a threat note (QlW3), or an overheard line that he is dead (j1cy, last line). Then a short subscribe and other-perspectives CTA.

**Not verified.** Same list. Also whether the guard comedy is scripted or improvised.

---

## 4. FlameFragsMC (Flame)

| id | title | dur | views |
|---|---|---|---|
| 8t8YBu7bdT0 | Escaping Terminus: The Deadliest Minecraft Prison | 1:58:46 | 7,330,640 |
| GbOiO6aNz5A | I Secretly Teamed With My Minecraft Killer | 59:58 | 5,987,618 |
| O8ouRPbdDH4 | I Infiltrated Minecraft's Deadliest Faction | 1:05:51 | 5,593,790 |
| zCqJWe1dczo | I Got Banished from a Hardcore Minecraft Server | 44:45 | 5,101,797 |
| UnFIrVKA9Zc | 1000 VS 1000 Player Minecraft Civil War | 1:24:13 | 4,873,086 |
| rDMwg4wtbjs | Exposing a Player Who Faked His Death | 48:07 | 4,173,382 |

**Hook pattern.**
- 8t8Y 0:00-0:26:
  - the prison is named;
  - three threats are listed (TNT waves wiping progress each day, strong guards, masterminds watching from above), and everything is built to wear prisoners down;
  - he says he was tricked into entering because he thought it was a vault.
  - 0:39 onward is immediate danger in the cell, with many panic lines.
- GbOi 0:00-0:14: dramatic irony. The narrator introduces the assassin hired to kill him, then himself in disguise, teaming with that assassin.
- zCqJ 0:00-0:60: a mystery cold open. The crowd turns hostile and he does not know why. 14 question sentences in the first 2 min.
- rDMw ~0:55: goal, trap built, and the target is on his way.

**Title promise timing.**
- 8t8Y "Terminus/prison" at 0:00 and "escaping" at 0:10.
- GbOi states the premise at 0:00-0:14, though the title words appear later (the keyword search is weak here).

**Pacing.**
- WPM overall is 121-161. 8t8Y, at 160.8, is the fastest prison video.
- 8t8Y has 18 question sentences and 28 speaker turns in the first 2 min, the highest in the set.

**Most-replayed.**
- 8t8Y 40:23-41:34 (1.0): a teammate blows up the base and kills an ally they needed; blame and argument follow.
- 8t8Y 48:42 (0.864): they kill guards and decide to copy the guards' shields to blend in.
- 8t8Y 1:18:23 (0.749): an outside faction plans a breakout.
- GbOi 43:10 (0.885): the assassin learns his teammate was Flame all along. GbOi 23:59 (0.99) is a celebratory return scene.
- zCqJ 20:08 (1.0): an ultimatum to leave his friend, then an ambush with a new weapon.
- UnFI 18:31 (1.0): the villain's speech about starving people is cut off by an aerial attack and panic.
- O8ou 51:21 (1.0): a protective stand ("go through me first"), then an escape to the vault.

**Reversals.**
- 8t8Y:
  - 0:26 a fake vault was the bait.
  - 5:28 the "friend" who lured them was the designer.
  - 33:05 the prison exists because of Flame's own past betrayal of a faction.
  - 1:07:00 a rumour of a secret exit under the lava.
  - 1:43:00-1:43:40 a hidden branch is revealed, and the vault story was built to trap him.
  - The last scene is from the antagonists' side: the leaders argue over who let Flame escape.
- GbOi 43:10: identity reveal.
- O8ou ends on a new quest given in exchange for information.

**Ending pattern.**
- A new quest or deal (O8ou, rDMw), or a vow to stay in exile until he masters combat (zCqJ), or the antagonist's point of view (8t8Y). Then a CTA. O8ou's CTA claims viewers might never see his videos again if they do not subscribe.

**Not verified.** Same list. Also what kind of combat camera is used in the fight peaks.

---

## Cross-creator patterns (caption evidence)

1. **Prison videos state the premise, the stakes and the obstacles within ~45 s:** JzOZ 0:03-0:43, 8t8Y 0:00-0:26, CNzh 0:00-0:58, FEropZ 0:00-0:40.
2. **Flash-forward cold open, then a jump back to explain:** 3Wze 0:00-0:22, FET2 0:00-0:25.
3. **Identity or mastermind reveals land on replay peaks:**
   - 9-j9 11:00 (prison owner);
   - GbOi 43:10 (0.885);
   - j1cy 51:50 (1.0);
   - FEropZ 2:33:52 (1.0).
4. **The jailer is personal:**
   - a former best friend (CNzh 0:31);
   - a friend who lured him in (8t8Y 5:28);
   - a friend who owns the prison (9-j9 11:00).
5. **Surveillance is set up early and paid off:**
   - JzOZ 0:43 (guards listen from the walls) is paid off in FET2 9:36 (a guard comes out of the wall);
   - CNzh 8:16 and 9:14 (watched), then 33:41 (the inventory recital).
6. **Decoy escape, then the real plan:** CNzh 11:59-13:06 and 29:32.
7. **An object motif carries the emotion:** the CNzh spyglass at 1:39, 5:17, 38:15 and 41:18, followed by the 1.0 peak with no dialogue at 41:32.
8. **Comedy breathers inside the prison get replayed:** JzOZ 11:44 and 15:53.
9. **Ending:** a status change plus a new threat or goal, often from the villain's side (FEropZ, 8t8Y, 3Wze, 9-j9), then a short subscribe CTA.

## 10 rules for our original episode, "I Escaped Minecraft's Most Secure Prison"

1. **Premise, stakes and three named security measures by 0:45.** Name the prison and say why the hero is in it. Give a ticking clock and three concrete, visual obstacles. Evidence: JzOZ 0:03-0:43, 8t8Y 0:00-0:26.
2. **Open on a flash-forward to the worst moment, then cut back to explain.** Hold the opening line to one clear image plus a threat. Evidence: 3Wze 0:00-0:22, FET2 0:00-0:25.
3. **Show a failed escape in the first 3-4 minutes, and make it end somewhere worse.** It proves the prison works and raises the stakes. Evidence: CNzh ~3:10 (the escape lands in a second prison); JzOZ 0:38 (past failure meant solitary).
4. **Make the warden personal and smart.** Give him a past bond with the hero and show him one step ahead on screen (he lists the hero's inventory, or knows a secret). Evidence: CNzh 0:31, 27:13, 33:41; 8t8Y 5:28.
5. **Plant surveillance early and pay it off visibly.** Guards in the walls, and a guard who appears the moment escape is whispered. Evidence: JzOZ 0:43 into FET2 9:36; CNzh 9:14.
6. **The secret route is a decoy-plus-real plan the audience is told about.** Let viewers know the decoy is fake while the guards don't (dramatic irony). Evidence: CNzh 11:59-13:06, 29:32; GbOi 0:00-0:14 (an irony-driven premise).
7. **Put the betrayal on an identity or mastermind reveal, and build the edit around it.** Hard cut to the reveal line, then a reaction beat. These moments are replay peaks. Evidence: GbOi 43:10 (0.885), j1cy 51:50 (1.0), FEropZ 2:33:52 (1.0), 9-j9 11:00. Ours must be an original betrayer and motive.
8. **Change the story beat every ~3 minutes, and give the beats chapter titles.** Evidence: MaoQ 2.89 min, 3Wze 3.32 min and 09kY 3.36 min per chapter. In a shorter episode, scale the beat interval down rather than padding.
9. **Let the emotional climax go wordless and let the music carry it, after paying off an object motif.** Evidence: CNzh spyglass (1:39, 5:17, 38:15, 41:18), then `[music]` only from 41:41 to 43:02, at the 1.0 peak. The music itself must be licensed or original; ours will be composed.
10. **Cliffhanger: give the last scene to the antagonist or a new threat, then a short CTA.** Do not end on the hero's victory lap. Evidence: FEropZ (the warden orders the games to begin), 8t8Y (the leaders argue over the escape), 9-j9 (an ultimatum read out), 65jn (the narrator remembers he forgot something, then a hard cut).

Supporting craft notes:
- Front-load the words: Wemmbu runs 203-233 words in the first minute across all 6 videos.
- Allow comedy breathers inside the prison (JzOZ 11:44 and 15:53 replay peaks).
- One signature vow line can recur as a promise reminder (Parrot's "someday, somehow").

## Failures and limits
- `y8ZDtmZK56M`: no heatmap or chapters (published 2026-12-18, possibly too new); captions present.
- All 24 videos: ASR captions only, no manual subtitles. Names are often misspelled.
- `>>` turn markers are missing in some caption files (CNzhqZu3DIs shows 0 turns), so turns/min is not comparable for those.
- The title-keyword search misses premises phrased without the title words (MaoQ "betrayed" first appears at 33:38, GbOi "secretly" at 42:34).
- The twist-word lexicon in `analysis.json` only points to places worth reading. It is not evidence, and the "wait"/"what?" counts are noise.
- yt-dlp warned that no JS runtime was found. This did not affect metadata or captions.
