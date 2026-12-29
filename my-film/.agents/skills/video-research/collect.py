"""collect.py - free, public YouTube data for research (no API key, no credits), via yt-dlp.

  python -X utf8 -I .claude/skills/video-research/collect.py --channel @Handle [--tab shorts] [--n 30] --out a.json
  python -X utf8 -I .claude/skills/video-research/collect.py --search "motivational animation" [--n 30] --out s.json

Writes swipe.py-compatible JSON: [{channel, channel_id, title, views, url, duration, upload_date, subs}].
Feed channel files to:  python -X utf8 -I .claude/skills/yt-viral/swipe.py a.json b.json --min 2.0
Every number comes from yt-dlp's read of the public page at collection time; record the date with it.
Search results mix channels, so swipe.py needs >= 4 videos per channel: use --search to FIND channels,
then --channel on each to measure outliers properly.
"""
import argparse, json, subprocess, sys, datetime

ap = argparse.ArgumentParser()
g = ap.add_mutually_exclusive_group(required=True)
g.add_argument("--channel")
g.add_argument("--search")
ap.add_argument("--tab", default="shorts", choices=["shorts", "videos"])
ap.add_argument("--n", type=int, default=30)
ap.add_argument("--out", required=True)
a = ap.parse_args()

if a.channel:
    h = a.channel if a.channel.startswith(("http", "@")) else "@" + a.channel
    url = (h if h.startswith("http") else f"https://www.youtube.com/{h}") + f"/{a.tab}"
else:
    url = f"ytsearch{a.n}:{a.search}"
fmt = "%(.{channel,channel_id,title,view_count,webpage_url,duration,upload_date,channel_follower_count})j"
cmd = ["yt-dlp", "--no-update", "--skip-download", "--ignore-errors", "--playlist-end", str(a.n), "--print", fmt, url]
p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
rows = []
for line in p.stdout.splitlines():
    try:
        r = json.loads(line)
    except json.JSONDecodeError:
        continue
    if r.get("view_count") is None:
        continue
    rows.append({"channel": r.get("channel"), "channel_id": r.get("channel_id"), "title": r.get("title"),
                 "views": r["view_count"], "url": r.get("webpage_url"), "duration": r.get("duration"),
                 "upload_date": r.get("upload_date"), "subs": r.get("channel_follower_count")})
json.dump(rows, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(rows)} videos with view counts from {url} (collected {datetime.date.today()}) -> {a.out}")
if not rows:
    print(p.stderr[-600:], file=sys.stderr)
