---
name: video-research
description: "Use before developing any new video idea: research trending Shorts, breakout videos relative to channel size, competitors in animated storytelling and motivational animation, hooks, search terms and gaps; check the channel's own published videos to avoid repeats; rank original ideas by evidence, audience fit and production feasibility; save findings in Obsidian. Free sources only (yt-dlp + swipe.py + web search + browser): never paid tools or credits. Never invent numbers."
---

# Video research (before every new idea)

## Hard rules
- **Never invent** view counts, search volumes, subscriber counts or analytics. Every number carries its source and collection date. No data = write "no data".
- Learn patterns (hook formula, structure, pacing, visual devices); **never copy** a competitor's story, characters or artwork. Our stories are original.
- **Free sources only (director, 2026-12-18).** Never call vidIQ tools that cost credits (outliers, trending, keyword research, similar thumbnails, transcripts, analytics...), never TubeLab, DataForSEO or other paid APIs, and do not ask the director for them. 0-credit vidIQ calls (balance, user_channels) are allowed.

## 1. What we already made (do not repeat)
- List films: `ls src/films/` and each `SHOTLIST.md` first line.
- Our published Shorts (free): `python -X utf8 -I .claude/skills/video-research/collect.py --channel @pkdkedits_291 --out <tmp>/own.json` (channel PKDKedits; flat counts may be missing on new uploads).
- Obsidian `Cinematic Film Studio/09 Shorts Research` holds the **Published ideas** list: update it after every upload.
- Own analytics (retention, CTR, traffic) only exist in YouTube Studio: if the director exports a retention CSV use `yt-retention`. Otherwise there is no own-analytics data: write "no data".

## 2. Trending and breakout Shorts (free)
1. Find channels: `collect.py --search "<niche query>" --n 30` for queries such as "animated motivational short", "stickman animation story", "discipline vs motivation animation", "animated story shorts", "phonk edit animation". Note channels with several high-view results.
2. Measure outliers per channel (>= 4 videos each): `collect.py --channel @X --tab shorts --n 30 --out X.json`, then `python -X utf8 -I .claude/skills/yt-viral/swipe.py *.json --min 2.0`. Breakout = views as a multiple of that channel's own median; small channels with 5x+ outliers are the strongest signal.
3. Recency: prefer uploads from the last 90 days (`upload_date`).
4. Watch the top outliers' first 3 seconds and structure (open the URL in the built-in browser; captions via `yt-dlp --skip-download --write-auto-subs --sub-format vtt`). Record: hook type (`yt-script/hooks.json` formulas), first visual, caption style, beat use, story turn time, ending/loop.

## 3. Search terms
- Free: YouTube search autocomplete via web search / the built-in browser's search suggestions; Google Trends page for relative interest. Record terms, not invented volumes.

## 4. Ideas and ranking
Generate 8-12 original concepts in the channel's lane (dark cartoon look, hook-story, one clear twist, motivational/self-improvement themes). Score each 1-5 on:
| Evidence (outliers on the same theme/format) | Audience fit (our channel, Shorts, phonk energy) | Originality (not a copy, not already published) | Feasibility (best 25 to 50 s, 180 s at most, existing rig/kit, 1-3 characters, days of work on 32 GB RAM) | Hook strength (`hookscore.py`) |
Rank by total; pick the top one autonomously. Write the winner's one-line hook and twist.

## 5. Save to Obsidian
Write/append `Cinematic Film Studio/09 Shorts Research.md` (vault via the obsidian MCP): date, queries, channels and outliers with source URL + views + date, hook patterns, idea table with scores, the chosen idea, and the Published ideas list. Keep it internal; do not send research to the director unless asked.

Look numbers up instead of saying you would need to: order of sources in `production-learning`.
