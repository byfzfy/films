---
name: video-analysis
description: "Use first whenever a rendered video exists and you need objective facts about it - resolution and fps, black frames, frozen frames, duplicate frames, scene cuts, per-second motion (static and spike seconds), contact sheets and frame extraction - via studio/tools/video_report.py and ffmpeg. This is the technical pass; rubric scoring is visual-quality-control and outside opinions are independent-quality-review."
---

# Video analysis (technical pass)

## Run
```
PY=D:/studio/venvs/audio/Scripts/python
$PY -I studio/tools/video_report.py out/<film>.mp4 --json studio/reviews/<film>-video.json --sheet studio/reviews/<film>-sheet.png
$PY -I studio/tools/video_report.py out/<film>.mp4 --frames D:/studio/tmp/<film>-frames --every 2.0   # 1 frame / 2 s at 960 px
$PY -I studio/tools/video_report.py out/<film>.mp4 --expect 1920x1080@30                                # default expectation
```
Frames and scratch images go to `D:/studio/tmp/` (not OneDrive). Reports go to `studio/reviews/`.

## What it checks and pass criteria
| check | pass |
|---|---|
| resolution / fps (ffprobe) | exactly 1920x1080 @ 30 for masters (720p allowed for drafts) |
| black frames (blackdetect) | none except intentional fades at act ends |
| frozen frames (freezedetect) | no freeze > 0.5 s unless it is a deliberate hold with a reason in the shot list |
| duplicate frames | no runs that indicate a stalled render |
| scene cuts | count matches the shot list (+-10%); unexpected cuts = render glitch |
| motion per second (optical flow) | static seconds only where planned; spike seconds checked for jitter/pops |
| contact sheet | timestamps visible; every shot represented |

Real findings on AGAIN (the baseline): frozen 16.8-18.7 s, 87-92 s, and a static title card 141-148 s.
Those became defects in the QC list - a frozen stretch is a defect unless the story calls for stillness
and something still moves (breath, light, particles).

## Sequential frames (required for any motion judgement)
One screenshot can hide sliding, popping and lip-sync errors. For each area of concern, pull 12
consecutive frames as a strip (verified command):
```
ffmpeg -y -ss <t_seconds> -i out/<film>.mp4 -vf "scale=480:-1,tile=4x3" -frames:v 1 D:/studio/tmp/strip_<t>.png
ffmpeg -y -ss <t_seconds> -i out/<film>.mp4 -frames:v 12 -vf scale=640:-1 D:/studio/tmp/seq_<t>_%02d.png
```
Pick timestamps from the report: every frozen range start, every spike second, every shot boundary of
interest, plus 3 random ones.

## Procedure
1. Run the report with `--json` and `--sheet`.
2. Turn every flagged item into a defect line: `t=16.8-18.7s | animation | frozen 1.9 s | blocker`.
3. Pull strips at those timestamps and confirm by eye (false positives: dark scenes trigger blackdetect, slow fades look static).
4. Hand the defect list + strips to `visual-quality-control` and `independent-quality-review`.
5. After fixes, re-run the identical command and compare JSONs - counts must go down.

## Limits
Technical only: it cannot judge acting, appeal or story. A clean report is not approval.
