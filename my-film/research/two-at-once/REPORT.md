# Two videos at once: measured result

Written 2026-12-24, 23:55. Sources: the job table of the website (start and end of every step) and `measure.jsonl` (one look every 30 seconds, 19:03 to 23:52, 577 looks). Films: the nine-minute `everything` and the Short `auto12243`.

## Result
- The Short went from start to "ready for you to look at" in **4 h 28 min** (18:59 to 23:27) while the long film was also being made. Before this change it could not have started until the long film was finished, and that is still drawing.
- In those 268 minutes the Short had work running for 241 minutes, the long film for 240.
- 39 of the long film's 240 minutes were wasted by a reviewer fault (below). Without them: 201 minutes. Both films did useful work **at the same time for about 160 to 174 minutes**. The lower number also leaves out 14 minutes in which the long film waited for my own drawing test.
- The same steps one after the other would add up to about 428 to 442 minutes instead of 268: **at most about 1.6 times as much work in the same time**. This is a calculation and an upper limit, not a second test run: steps that shared the card or waited inside would be shorter alone, so the real gain is smaller.

## What the Short cost the long film
- The drawing of the long film was stopped three times to let the Short through, and one more start had to wait. Together the long film stood still for **about 18 minutes** (22:06, 22:19, 23:11, 23:23).
- Drawing speed of the long preview: alone 7.09 and 6.97 pictures a second, with the Short's agents working 6.78. Final quality: 1.32 a second with one agent working, 1.18 with none. Another way of counting points the other way: preview drawing 6.34 a second with no agent working and 4.37 with one, but that is only 180 seconds, with the start of short runs in it, and other scenes. **Whether agents slow the drawing down is not settled.**

## Making room and going on again
- Real cases: job 425 (preview), 439 and 443 (final quality). Each stopped with "paused" and went on by itself.
- The final has 32,982 pictures. Still to draw at its three starts: 29,809, then 28,321, then 27,957 (job logs). The number only went down: finished pictures were kept.
- Lowest free memory seen: 4.1 GB. Most agents working at once, both films together: 7.

## What went wrong tonight (not counted as gain)
- Reviewer loop of the long film, 19:21 to 20:37: the step never counted as finished. Repaired, with a lasting test.
- My own drawing test held the graphics card 19:32 to 19:46.
- The long film stopped at 22:28 for a real fault (phone hand in the face) and went on at 22:34. Faults like this now go back for repair by themselves, three rounds at most. That new loop has not yet been needed by a real film.

## What did not get faster
- Final drawing of one film. It uses one graphics card, which was 90 % busy on average during the final drawing (103 looks). At 1.18 pictures a second the 27,957 pictures from 23:25 take about 6.6 hours (**estimate**, scenes differ).
- Quality settings were not changed: final is 1920x1080 or 1080x1920 at 60 pictures a second, all checks stay.

## Tested, and how
- Real productions: the two films above. Closed files per agent were read in the start files of real jobs 340 and 341.
- Stand-in tests (order of work, not speed): `test/two.mjs`, `line.mjs`, `crew.mjs`, `match.mjs`, `again.mjs`.
- Not tested: a Normal and a Roblox film at the same time; two final drawings waiting for each other in real life; fewer agents because memory or the card ran short (only in stand-in tests: the pauses above were the Short taking its turn).

## Back to the old way
Setting `films:max` to 1, or copy a backup from `C:/Users/gabri/studio-cache/backup-versions-*` back.
