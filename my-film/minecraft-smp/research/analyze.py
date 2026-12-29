"""Caption + heatmap analysis for YouTube reference videos (free, metadata-only).

Inputs (per video, made by yt-dlp --skip-download):
  raw/<id>.info.json          metadata incl. chapters and heatmap ("most replayed")
  raw/<id>.en-orig.json3      YouTube auto captions (word timing) - or <id>.en.json3

Usage:
  python -X utf8 -I analyze.py [--picks picks.txt] [--raw raw] [--out .]
  picks.txt lines: "<creator> <video_id>"

Outputs: analysis.json (full, incl. caption context) and ANALYSIS.md (stats + short snippets).
Nothing here is watched or heard: captions are ASR text, heatmap is replay intensity
(normalised 0..1 per video), NOT audience retention.
"""
import argparse
import glob
import json
import os
import re
from collections import Counter

SOURCE = "yt-dlp, collected 2026-12-20"
STOP = set("""a an the of in on at to for and or vs versus i my me we our is was are be been
it its this that with from by as into minecraft player players smp how who what
doesn't don't s""".split())
TWIST_WORDS = ["betray", "traitor", "backstab", "lied", "lying", "trap", "set up", "setup",
               "plan", "secret", "spy", "double", "turned on", "wait", "but then", "suddenly",
               "plot twist", "no way", "impossible", "what?", "escape", "caught", "exposed"]
TAG_RE = re.compile(r"\[[^\]]+\]")


def fmt(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


def load_words(path):
    """Return list of (time_s, token) from json3 auto captions."""
    d = json.load(open(path, encoding="utf8"))
    words = []
    for e in d.get("events", []):
        if "segs" not in e:
            continue
        t0 = e.get("tStartMs", 0)
        for s in e["segs"]:
            tok = s.get("utf8", "")
            if not tok.strip():
                continue
            tok = tok.strip().replace("\xa0", " ")
            if TAG_RE.fullmatch(tok):
                tok = tok.lower()
            words.append(((t0 + s.get("tOffsetMs", 0)) / 1000.0, tok))
    words.sort(key=lambda w: w[0])
    return words


def sentences(words):
    out, cur, start = [], [], None
    for t, w in words:
        if start is None:
            start = t
        cur.append(w)
        if re.search(r"[.?!]$", w):
            out.append((start, " ".join(cur)))
            cur, start = [], None
    if cur:
        out.append((start, " ".join(cur)))
    return out


def text_between(words, a, b):
    return " ".join(w for t, w in words if a <= t < b)


def heat_at(heat, t):
    for h in heat:
        if h["start_time"] <= t < h["end_time"]:
            return round(h["value"], 3)
    return None


def heat_peaks(heat, dur, k=5):
    if not heat:
        return []
    skip = dur * 0.05
    cand = [h for h in heat if h["start_time"] >= skip]
    # local maxima first, then strongest
    loc = []
    for i, h in enumerate(heat):
        if h["start_time"] < skip:
            continue
        prev = heat[i - 1]["value"] if i > 0 else -1
        nxt = heat[i + 1]["value"] if i + 1 < len(heat) else -1
        if h["value"] >= prev and h["value"] >= nxt:
            loc.append(h)
    pool = sorted(loc or cand, key=lambda h: -h["value"])
    chosen = []
    for h in pool:
        if all(abs(h["start_time"] - c["start_time"]) > dur * 0.03 for c in chosen):
            chosen.append(h)
        if len(chosen) == k:
            break
    return sorted(chosen, key=lambda h: h["start_time"])


def title_keywords(title):
    toks = re.findall(r"[A-Za-z']+", title.lower())
    return [t for t in toks if t not in STOP and len(t) > 2]


def analyze(vid, creator, raw):
    info = json.load(open(os.path.join(raw, f"{vid}.info.json"), encoding="utf8"))
    dur = info.get("duration") or 0
    heat = info.get("heatmap") or []
    cap = None
    for suf in ("en-orig", "en", "en-US", "en-GB"):
        p = os.path.join(raw, f"{vid}.{suf}.json3")
        if os.path.exists(p):
            cap = p
            break
    res = {
        "id": vid, "creator": creator, "title": info.get("title"), "duration_s": dur,
        "duration": fmt(dur), "views": info.get("view_count"), "upload_date": info.get("upload_date"),
        "channel": info.get("channel"), "chapters": [
            {"start": fmt(c["start_time"]), "title": c["title"]} for c in (info.get("chapters") or [])],
        "has_heatmap": bool(heat),
        "heat_bucket_s": round(dur / len(heat), 1) if heat else None, "caption_file": os.path.basename(cap) if cap else None,
        "caption_kind": "auto (ASR)" if cap and not info.get("subtitles") else ("manual" if cap else None),
        "source": SOURCE,
    }
    ch = info.get("chapters") or []
    if ch:
        res["chapter_count"] = len(ch)
        res["avg_chapter_min"] = round(dur / len(ch) / 60, 2)
    # retention proxy (replay intensity)
    if heat:
        pts = {"30s": 30, "60s": 60, "25%": dur * .25, "50%": dur * .5, "75%": dur * .75}
        res["heat_proxy"] = {k: heat_at(heat, v) for k, v in pts.items()}
        res["heat_mean_after_5pct"] = round(
            sum(h["value"] for h in heat if h["start_time"] >= dur * .05) /
            max(1, len([h for h in heat if h["start_time"] >= dur * .05])), 3)
    if not cap:
        return res
    words = load_words(cap)
    # spoken words only: no [tags], no '>>' speaker-change markers, no pure punctuation
    spoken = [(t, w) for t, w in words if not TAG_RE.fullmatch(w) and re.search(r"[A-Za-z0-9]", w)]
    turns = [t for t, w in words if ">>" in w]
    res["speaker_turns_total"] = len(turns)
    res["speaker_turns_per_min"] = round(len(turns) / (dur / 60), 2) if dur else None
    res["speaker_turns_first_120s"] = len([t for t in turns if t < 120])
    sents = sentences(spoken)
    # WPM per 30 s bucket
    nb = int(dur // 30) + 1
    buckets = [0] * nb
    for t, _ in spoken:
        if int(t // 30) < nb:
            buckets[int(t // 30)] += 1
    res["wpm_by_30s"] = [b * 2 for b in buckets]
    res["wpm_overall"] = round(len(spoken) / (dur / 60), 1) if dur else None
    res["wpm_first_60s"] = sum(buckets[:2])
    # tags
    tags = [(t, w) for t, w in words if TAG_RE.fullmatch(w)]
    res["tag_counts"] = dict(Counter(w for _, w in tags))
    per_min = Counter((w, int(t // 60)) for t, w in tags)
    res["tags_per_minute"] = {
        tag: {str(m): c for (tg, m), c in sorted(per_min.items(), key=lambda x: x[0][1]) if tg == tag}
        for tag in res["tag_counts"]}
    res["music_tag_minutes"] = sorted({int(t // 60) for t, w in tags if w == "[Music]"})
    res["first_30s"] = text_between(words, 0, 30)
    res["first_60s"] = text_between(words, 0, 60)
    res["last_60s"] = text_between(words, dur - 60, dur + 5)
    # title promise
    kws = title_keywords(info.get("title", ""))
    first_hit = {}
    for k in kws:
        stem = k[:5]
        for t, s in sents:
            if stem in s.lower():
                first_hit[k] = fmt(t)
                break
    best = None
    for t, s in sents:
        n = sum(1 for k in kws if k[:5] in s.lower())
        if kws and n >= max(1, min(2, len(kws))):
            best = {"time": fmt(t), "time_s": round(t, 1), "keywords_matched": n, "sentence": s}
            break
    res["title_keywords"] = kws
    res["title_keyword_first_seen"] = first_hit
    res["title_promise_sentence"] = best
    # questions
    qs = [(t, s) for t, s in sents if s.endswith("?")]
    res["question_count"] = len(qs)
    res["questions_per_min"] = round(len(qs) / (dur / 60), 2) if dur else None
    res["questions_first_120s"] = [{"t": fmt(t), "s": s} for t, s in qs if t < 120]
    # twist lexicon timeline
    hits = []
    for t, s in sents:
        low = s.lower()
        found = [w for w in TWIST_WORDS if w in low]
        if found:
            hits.append({"t": fmt(t), "t_s": round(t, 1), "words": found, "s": s})
    res["twist_lexicon_hits"] = hits
    res["twist_lexicon_counts"] = dict(Counter(w for h in hits for w in h["words"]))
    # heatmap peaks with context
    res["heat_peaks"] = [{
        "start": fmt(h["start_time"]), "start_s": round(h["start_time"], 1), "end": fmt(h["end_time"]),
        "value": round(h["value"], 3),
        "end_screen_region": h["end_time"] > dur - 60,
        "context_pm10s": text_between(words, h["start_time"] - 10, h["end_time"] + 10)}
        for h in heat_peaks(heat, dur)]
    return res


def snippet(s, n=14):
    w = (s or "").split()
    return " ".join(w[:n]) + (" ..." if len(w) > n else "")


def write_md(results, path):
    L = ["# Reference video analysis (captions + heatmap)", "",
         f"Source for every number: {SOURCE}. Captions are YouTube auto-ASR text, not watched/heard.",
         "Heatmap = YouTube 'most replayed' replay intensity, normalised 0-1 per video. It is NOT audience retention.",
         "Snippets are cut to 14 words; full caption context is in analysis.json (internal research only).", ""]
    for r in results:
        L += [f"## {r['creator']} - {r['title']} ({r['id']})", "",
              f"- Duration {r['duration']}, views {r['views']:,}, uploaded {r['upload_date']} (source: {SOURCE})",
              f"- Captions: {r.get('caption_kind')}; heatmap: {'yes' if r['has_heatmap'] else 'NO'}; chapters: {len(r['chapters'])}"]
        if "wpm_overall" not in r:
            L += ["- No captions found.", ""]
            continue
        w = r["wpm_by_30s"]
        L += [f"- WPM overall {r['wpm_overall']}; first 60 s: {r['wpm_first_60s']}; first 6 buckets (30 s): {w[:6]}",
              f"- Caption tags: {r['tag_counts']}",
              f"- Questions: {r['question_count']} ({r['questions_per_min']}/min); in first 2 min: {len(r['questions_first_120s'])}",
              f"- Title keywords {r['title_keywords']} first seen: {r['title_keyword_first_seen']}"]
        tp = r["title_promise_sentence"]
        if tp:
            L.append(f"- First sentence with >=2 title keywords at {tp['time']}: \"{snippet(tp['sentence'])}\"")
        if r.get("heat_proxy"):
            L.append(f"- Heatmap bucket width: {r['heat_bucket_s']} s (each value covers this window; for long videos 30s and 60s can fall in the same bucket)")
            L.append(f"- Replay intensity at 30s/60s/25%/50%/75%: {r['heat_proxy']}; mean after first 5%: {r['heat_mean_after_5pct']}")
        L.append(f"- Twist-lexicon counts: {r['twist_lexicon_counts']}")
        L.append(f"- Speaker turns ('>>' markers): {r['speaker_turns_total']} total, {r['speaker_turns_per_min']}/min, {r['speaker_turns_first_120s']} in first 2 min")
        if r["chapters"]:
            L.append(f"- Chapter cadence: {r['chapter_count']} chapters, avg {r['avg_chapter_min']} min")
            L.append("- Chapters: " + "; ".join(f"{c['start']} {c['title']}" for c in r["chapters"]))
        if r.get("heat_peaks"):
            L.append("- Top replay peaks (excl. first 5%; window = one heatmap bucket):")
            for p in r["heat_peaks"]:
                flag = " [END-SCREEN REGION: may be scrubbing/end card]" if p["end_screen_region"] else ""
                L.append(f"  - {p['start']}-{p['end']} (value {p['value']}){flag}")
        L.append("")
    open(path, "w", encoding="utf8").write("\n".join(L))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--picks", default=os.path.join(here, "picks.txt"))
    ap.add_argument("--raw", default=os.path.join(here, "raw"))
    ap.add_argument("--out", default=here)
    ap.add_argument("--dump", help="print caption context (first 60s, peaks, last 60s) for one creator from analysis.json")
    a = ap.parse_args()
    if a.dump:
        for r in json.load(open(os.path.join(a.out, "analysis.json"), encoding="utf8")):
            if r["creator"] != a.dump:
                continue
            print(f"\n===== {r['id']} {r['title']} {r['duration']}")
            print("FIRST60:", r.get("first_60s", ""))
            for p in r.get("heat_peaks", []):
                print(f"PEAK {p['start']}-{p['end']} {p['value']} end={p['end_screen_region']}:", p["context_pm10s"])
            print("LAST60:", r.get("last_60s", ""))
        return
    picks = [l.split() for l in open(a.picks, encoding="utf8") if l.strip()]
    results = []
    for creator, vid in picks:
        if not os.path.exists(os.path.join(a.raw, f"{vid}.info.json")):
            print("missing info json:", vid)
            continue
        results.append(analyze(vid, creator, a.raw))
    json.dump(results, open(os.path.join(a.out, "analysis.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
    write_md(results, os.path.join(a.out, "ANALYSIS.md"))
    print(f"analysed {len(results)} videos -> analysis.json, ANALYSIS.md")


if __name__ == "__main__":
    main()
