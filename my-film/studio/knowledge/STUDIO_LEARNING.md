# How the studio learns
**Loop for every video:** research -> ideas (`ideas.json`) -> five hooks -> script + stranger test -> voice -> animation -> edit -> review of the real render -> fix -> deliver -> numbers -> this folder.
**Start of a new video:** read FAILED_HOOKS, SUCCESSFUL_HOOKS, STORYTELLING_RULES, NEXT_VIDEO.
**Before upload:** `python -X utf8 studio/tools/retention.py <film>` writes an estimate with times to RETENTION_REPORTS. It is an estimate, never analytics.
**After upload:** `python -X utf8 studio/tools/learn.py due` lists which numbers to read at 24 h, 48 h, 7 d, 30 d. Read them in Studio (read only) and add them with `learn.py add`. Missing numbers stay null.
**Then:** find the second where the graph falls, look at the two lines before it, write one rule here and in the right file.

## Lessons (newest first)
- 2026-12-22: a render that ends without an error can still be wrong. Blender only writes "missing shadows" in its log. The engine now reads the logs and draws doubtful pictures again.
- 2026-12-22: a speed test on ten easy seconds chose settings that failed on the heavy night scenes. Always include the heaviest scene in a speed test.
- 2026-12-22: a tool that returns "0 rounds" has reviewed nothing. Check that the reviewer really got the files.
- 2026-12-22: never keep tools or music in Downloads. ffmpeg is in `D:/studio/tools/ffmpeg/bin`, songs in `D:/studio/assets/music`.
- 2026-12-22: asking a reviewer about a named fault only proves that this fault is gone. Judge the whole film with the frozen question.
- 2026-12-22: a still picture can hide a frozen shot. Always look at a strip of frames 3 apart before the full render.
- 2026-12-22: voice cloning kept the same person but lost the acting. Acting matters more to listeners in our blind test.
- 2026-12-22: "stayed to watch" and views moved together in our 10 Shorts above 900 views (correlation 0.8, Studio export). A hint, not proof.
