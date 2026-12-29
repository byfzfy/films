---
name: youtube-packaging
description: "Use when a film has passed QC and needs to be packaged for YouTube. Shorts: exactly five files (FINAL_SHORT.mp4, THUMBNAIL.png, YOUTUBE_TITLE.txt, YOUTUBE_TAGS.txt, YOUTUBE_DESCRIPTION.txt, section 8). Long-form: mastered MP4, compressed preview, one 1280x720 thumbnail chosen from three internal candidates, five title options, description with fan-made and synthetic-voice disclosure, SRT subtitles (words_to_srt.py), chapters, credits, licence report and QC report. Nothing is uploaded or published without the producer's explicit approval."
---

# YouTube packaging

## Deliverables checklist (folder `out/<film>-package/`)
- [ ] `final.mp4` - 1920x1080, 60 fps, H.264, AAC 48 kHz, -14..-16 LUFS, <= -1 dBTP
- [ ] `preview.mp4` - compressed share copy (720p, ~2-4 Mbps)
- [ ] `thumbnail.png` - 1280x720, < 2 MB: the winner of three internal candidates (`youtube-thumbnail-system`)
- [ ] `titles.txt` - five title options
- [ ] `description.txt` - with disclosures, chapters, credits
- [ ] `subtitles.srt`
- [ ] `licence-report.md` - every asset/tool and its licence
- [ ] `qc-report.md` - scorecard + qc_gate output + review files

## 1. Master and verify
```
node scripts/yt-export.mjs out/<film>.mp4                     # -> out/<film>-youtube.mp4, prints before/after loudness
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate -of csv=p=0 out/<film>-youtube.mp4
D:/studio/venvs/audio/Scripts/python -I studio/tools/audio_report.py out/<film>-youtube.mp4 --json out/<film>-package/audio.json
D:/studio/venvs/audio/Scripts/python -I studio/tools/video_report.py out/<film>-youtube.mp4 --json out/<film>-package/video.json
```
Expect h264 1920x1080 60/1 and aac 48000; loudness -14..-16 LUFS, true peak <= -1 dBTP.

## 2. Preview
`ffmpeg -i out/<film>-youtube.mp4 -vf scale=1280:-2 -c:v libx264 -preset slow -crf 28 -c:a aac -b:a 128k out/<film>-package/preview.mp4`

## 3. Thumbnails (three different concepts)
Render from a dedicated Remotion still composition (1280x720) or a frame + text overlay:
`npx remotion still <ThumbComposition> out/<film>-package/thumb-1.png --frame=0`
Rules: one face with a strong emotion, max 3-4 words in Bangers, high contrast, readable at 168x94,
original art only (no creator photos, no Minecraft logos). Concepts: emotion close-up / conflict two-shot / mystery object.

## 4. Titles (five)
Under 60 characters, the hook first, honest (no bait the film does not pay off). Mix: question, stakes, character-name, curiosity, fan-made tag. Example form: "<Character> Found Something He Shouldn't Have (SMP Animation)".

## 5. Description template
```
<2-line hook>

Fan-made animation. Characters are original designs inspired by the personas of <creators>; not affiliated with or endorsed by them.
All voices are computer-made on our own PC. No real person's voice was copied.
<sound credits, printed by studio/sound/credits.py <film>>

Chapters
00:00 <Hook>
00:15 <Scene 1>
...
Credits: Direction, animation and code - <channel>. Tools: Remotion, Blender, Qwen3-TTS.
```
Chapters: first at 00:00, at least 3, each >= 10 s, from the shot list scene starts.
Also tick YouTube's altered/synthetic content disclosure if realistic synthetic voices are used.

## 6. Subtitles (helper tested 2026-12-13)
For each dialogue clip: `speech_check.py <clip.wav> --words <clip>.words.json`, then
```
D:/studio/venvs/audio/Scripts/python -I .claude/skills/youtube-packaging/words_to_srt.py out/<film>-package/subtitles.srt sc1.words.json@12.5 sc2.words.json@40.0
```
(`@seconds` = clip start in the film). Real run: `1 cues -> test.srt`, cue `00:00:12,500 --> 00:00:15,779`.
Then diff cue text against the script and correct names/numbers (ASR wrote "March 2011 - October 4, 2025" for a narrated date).

## 7. Licence report
Table: asset | made by | tool | licence | note. Must list: the voice engine that was really used with its licence (`studio/tools/models.json`),
Remotion (company licence status - check `remotion-license` skill), fonts (Bangers, OFL), every sound from `studio/sound/manifest.json`, music only when the film has any.
Rejected tools must not appear in the film.

## 8. Shorts delivery (director's rule since 2026-12-14; overrides sections 2-4 for Shorts)
Deliver exactly five files in `out/<name>-deliver/`, everything else in `out/<name>-deliver/_internal/` or Obsidian:
- `FINAL_SHORT.mp4` - `scripts/yt-export.mjs` output: 1080x1920, 60 fps, H.264 High yuv420p BT.709, AAC 48 kHz, 180 s at most, -14 LUFS, true peak <= -1 dBTP. Verify with ffprobe + `ffmpeg -af ebur128=peak=true`.
- `THUMBNAIL.png` - the single winner from `youtube-thumbnail-system` (1080x1920 Shorts cover; 1280x720 for long-form).
- `YOUTUBE_TITLE.txt` - ONE title, linted: `python -X utf8 -I .claude/skills/yt-package/title.py --title "..." --thumb "..."` (no duplicate words with the thumbnail, subject survives the mobile cut).
- `YOUTUBE_TAGS.txt` - one comma-separated line (`yt-seo`), real search phrases, <= 500 chars. The channel's default tags always come first and are never dropped (director, 2026-12-25): the website adds them by itself; for a text written by hand run it through `intoText` in `studio/web/lib/tags.mjs` with the saved list (`yt_default_tags`, shown on the upload page). When space runs out, leave out video tags, never defaults.
- `YOUTUBE_DESCRIPTION.txt` - hook lines, "Original animated story. Fiction." (or fan-made/true-story note), "Animated in Blender and Remotion. Voices made by computer on our own PC.", the sound credits from `studio/sound/credits.py`, the music credit exactly as its licence requires if there is music, 3-7 hashtags incl. #shorts.
If the phonk song is not in the file (YouTube in-app sound only), put the "Add sound" instructions in the chat report, not in the description. Send the five with SendUserFile. Reference run: `out/obsession-deliver/` (2026-12-14).

## Approval gate
Package complete + qc_gate APPROVABLE -> send to the producer. Uploading, publishing or scheduling is the producer's action, or needs their explicit yes.

Look numbers up instead of saying you would need to: order of sources in `production-learning`.
