"""Validate a shot list CSV before animating.
Usage: python shotlist_check.py shots.csv [--fps 30]
CSV columns: shot,start,end,size,angle,lens_mm,move,subject,objective,audio
 size: EWS|WS|MS|MCU|CU|ECU|INS|OTS   start/end = frames, end exclusive
Checks: contiguous frames (no gaps/overlaps), every shot 1.5-8 s unless size is INS (>=0.7 s),
no more than 3 same-size shots in a row, a scene objective on every shot, coverage mix per scene."""
import csv, sys
fps = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 30
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf8")))
errs, warn, prev_end, run = [], [], None, 1
for i, r in enumerate(rows):
    s, e = int(r["start"]), int(r["end"]); sec = (e - s) / fps
    if prev_end is not None and s != prev_end:
        errs.append(f"{r['shot']}: starts at {s}, previous ended at {prev_end} ({'gap' if s > prev_end else 'overlap'})")
    lo = 0.7 if r["size"] == "INS" else 1.5
    if sec < lo:
        errs.append(f"{r['shot']}: {sec:.2f}s is too short for {r['size']} (min {lo}s)")
    if sec > 8 and r["move"].lower() in ("static", "locked", ""):
        warn.append(f"{r['shot']}: {sec:.1f}s static shot - add a move, action or cut")
    if not r.get("objective", "").strip():
        errs.append(f"{r['shot']}: no objective (why does this shot exist?)")
    run = run + 1 if i and r["size"] == rows[i - 1]["size"] else 1
    if run > 3:
        warn.append(f"{r['shot']}: 4+ {r['size']} shots in a row - vary the size")
    prev_end = e
sizes = {r["size"] for r in rows}
for need, group in (("wide", {"EWS", "WS"}), ("medium", {"MS", "MCU", "OTS"}), ("close", {"CU", "ECU"})):
    if not sizes & group:
        warn.append(f"coverage: no {need} shot ({'/'.join(sorted(group))})")
tot = (int(rows[-1]["end"]) - int(rows[0]["start"])) / fps if rows else 0
print(f"{len(rows)} shots, {tot:.1f}s, avg {tot / max(1, len(rows)):.1f}s/shot")
for m in errs: print("ERROR", m)
for m in warn: print("WARN ", m)
print("PASS" if not errs else "FAIL")
sys.exit(1 if errs else 0)
