"""QC gate: refuses approval unless every category scores >= the bar AND cites evidence.
Usage: python qc_gate.py scorecard.json [--bar 8]
scorecard.json: {"film": "...", "version": "v3", "scores": {"lip_sync": {"score": 6, "evidence": "studio/reviews/x.md#t=12.4",
                 "reviewer": "gemini"}, ...}}
Exit 0 = APPROVABLE (still needs producer sign-off), exit 1 = BLOCKED. Prints the lowest categories first."""
import json, os, sys

CATS = ["character_design", "consistency", "environment", "animation", "faces", "body_language", "camera",
        "cinematography", "lighting", "vfx", "story", "emotion", "voice_naturalness", "voice_acting", "lip_sync",
        "sfx", "music", "mix", "editing", "technical_reliability"]
bar = float(sys.argv[sys.argv.index("--bar") + 1]) if "--bar" in sys.argv else 8.0
card = json.load(open(sys.argv[1], encoding="utf8"))
sc, problems, rows = card.get("scores", {}), [], []
for c in CATS:
    e = sc.get(c)
    if not e:
        problems.append(f"{c}: NOT SCORED"); continue
    s, ev = e.get("score"), (e.get("evidence") or "").strip()
    if not ev:
        problems.append(f"{c}: score {s} has NO EVIDENCE")
    elif not ev.startswith("http") and not os.path.exists(ev.split("#")[0]):
        problems.append(f"{c}: evidence file missing ({ev})")
    if s is None or s < bar:
        problems.append(f"{c}: {s} < {bar}")
    rows.append((s if s is not None else -1, c, e.get("reviewer", "?")))
for s, c, r in sorted(rows):
    print(f"{s:>4}  {c:<22} ({r})")
extra = sorted(set(sc) - set(CATS))
if extra:
    print("unknown categories ignored:", ", ".join(extra))
print(f"\n{'BLOCKED' if problems else 'APPROVABLE (needs producer sign-off)'}: {len(problems)} problem(s)")
for p in problems:
    print(" -", p)
sys.exit(1 if problems else 0)
