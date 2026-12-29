---
name: youtube-thumbnail-system
description: "Use for every finished video's thumbnail: inspect real rendered frames, check what works in the niche, build three internal candidates as Remotion stills from the actual film (ThumbKit), score them at phone size with thumb_check.py plus an eye check, and deliver only the best as THUMBNAIL.png (1280x720 long-form, 1080x1920 Shorts cover + a matching cover frame in the video)."
---

# YouTube thumbnail system

Combines `canvas-design` (composition thinking: one idea, bold hierarchy, negative space), `yt-package` (title + thumbnail tested together) and `youtube/references/thumbnail-ctr-guide.md`. Everything is drawn in code from the real film: no AI images, no stock, no downloaded art.

## 1. Find the moment (real frames only)
- Render a strip of candidate frames from the finished composition at `--scale=0.33` (`npx remotion still <Film> out/<name>-deliver/_thumbs/rawN.png --frame=N --scale=0.33`) and look at them. Pick 3 different moments: **the emotion peak (close face)**, **the conflict/stakes (both sides visible)**, **the payoff tease (without spoiling the twist)**. Skip flash/transition frames.
- Niche check: look at what thumbnails in animated story / motivational animation do (free: `yt-dlp --flat-playlist -J <channel>/shorts`, then view a few thumbnail URLs, free sources only). Learn patterns (one face, 2-4 words, one hot colour), never copy a design.

## 2. Build three candidates (Remotion stills)
- Add a `<Film>-ThumbCandidate` composition that renders `<Scene f={N} />` from the film inside `ThumbPunch` + `ThumbShade` + `ThumbText` from `src/components/ThumbKit.tsx` (Obsession example: `src/films/obsession/ThumbCandidates.tsx`). Render with `--props` per candidate: `A.png B.png C.png`.
- Text: 2-4 words, Bangers, cream-white + **one** hit word in yellow `#ffe14a` or red `#ff3a3a`, thick ink stroke. Text must say what the title does not.
- Safe zones: Shorts cover (1080x1920) keeps text and faces out of the bottom 22% and right 12% (YouTube UI). Long-form (1280x720) keeps them out of the bottom-right timestamp corner.
- **Never cover a character's face or body with text.** Curiosity yes, misleading no: show only what is in the film.

## 3. Score at phone size and choose
```
python -X utf8 -I .claude/skills/youtube-thumbnail-system/thumb_check.py A.png B.png C.png --sheet out/<name>-deliver/_thumbs/sheet.png --json out/<name>-deliver/_thumbs/report.json
```
Read `sheet.png` (full, feed size, search size on YouTube dark background). Reject anything flagged (low contrast, muddy at feed size, greyish, no focal point, wrong size, >2 MB). **The numbers rank, the eye decides**: on Obsession the metrics put B (tiny characters hidden behind text) one point above A (one huge sweating face); the eye chose A. Lint the title with the chosen text: `python -X utf8 -I .claude/skills/yt-package/title.py --title "..." --thumb "..."`.

## 4. Deliver
- Copy only the winner to `out/<name>-deliver/THUMBNAIL.png`. Candidates and the sheet stay in `_thumbs/` (internal).
- Long-form: exactly 1280x720 PNG < 2 MB. Shorts: 1080x1920 cover **and** the same image/moment as a cover frame inside the video (a 1-2 frame hold at the hook start, or a frame the director can pick in the app's thumbnail picker); say which frame in the report.
- Log the choice and why in Obsidian `Cinematic Film Studio/10 Thumbnail System`.

## 5. Tested on our own covers (2026-12-26)
Proof: Gemini, blind, 270 px wide, 6 rounds each (`research/night-2026-12-26/thumbnails/REPORT.md`). One model's taste, not clicks.
- **Same picture, words moved** from the bottom to the empty top-left: first in 6 of 6. On tall covers the bottom belongs to YouTube's buttons.
- **Words a person in the picture could say, fitting the gesture** ("NOT YOU. HIM." with a pointing arm) beat a caption about it ("PICKED HIM FIRST?") in 6 of 6. Make the last word the biggest and yellow.
- **Closer crop plus words on the empty side** beat the wide shot in 6 of 6 (both changed at once, so it is not known which did it).
- **One big face or the whole conflict? Not settled.** "ME?" with one big face and no rival came last in 6 of 6 (basketball), but one big face beat the old cover with both brothers in 4 of 6 (water). Make both and test.
- `rank.mjs` tells files apart by name only: give old and new different file names, and compare only covers of one video.
