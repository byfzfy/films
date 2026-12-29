"""Character voices on this PC, English and Spanish (and what else Qwen3-TTS speaks), with an own check of every recording.
  D:/studio/venvs/audio/Scripts/python -X utf8 studio/local/voices/say.py <job.json> <outdir>
job.json: {"language": "Spanish" | "English", "voices": {"hero": "who this is, in English: age, sex, colour of the voice, accent"},
  "lines": [{"id": "l1", "who": "hero", "text": "what is spoken and checked", "say": "optional: spelled the way it should sound", "mood": "how it is acted, in English", "pace": "slow" | "normal" | "fast"}], "takes": 3, "rounds": 3}
Every line gets several takes. The local ears write down the words of every take. The one with the fewest wrong words, no clipping and the pitch nearest to its character wins. A line whose best take is still wrong is recorded again with another seed.
Voices are invented from a description. This tool has no way to copy a person's voice: that needs the person's written yes and stays outside on purpose.
It measures words, level, pitch and pace. It cannot tell whether the acting is good."""
import json, os, statistics as st, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{HERE}/../../.."); sys.path[:0] = [f"{R}/studio/tools", f"{R}/studio/local/senses"]; os.environ["PATH"] += ";D:/studio/tools/ffmpeg/bin"
from models import gpu
import hear
QW = "D:/studio/venvs/qwen/Scripts/python.exe"; CODE = {"English": "en", "Spanish": "es", "German": "de", "French": "fr", "Italian": "it", "Portuguese": "pt"}; PACE = {"slow": " Slow, with room between the thoughts.", "fast": " Brisk and driving."}; LIMIT = .04
def record(J, out, todo, n):
    L = [dict(id=q["id"], say=q.get("say") or q["text"], act=f"{J['voices'][q['who']]} Native {J['language']} speaker, clear diction, a real person and no announcer. {q.get('mood', '')}{PACE.get(q.get('pace'), '')}", takes=J.get("takes", 3), round=n, seed=1000 * n + sum(map(ord, q["who"])) * 7) for q in todo]
    with gpu("qwen3-tts-voicedesign"):
        r = subprocess.run([QW, "-X", "utf8", f"{HERE}/_take.py"], input=json.dumps(dict(language=J["language"], out=out, lines=L)), text=True, encoding="utf8", capture_output=True, creationflags=0x08000000)
    if r.returncode: raise SystemExit(f"The voice program stopped: {r.stderr[-900:]}")
    return [json.loads(x) for x in r.stdout.splitlines() if x.startswith("{")]
def judge(J, out, q, n, k):
    f = f"{out}/{q['id']}_r{n}t{k}.wav"; F = hear.measure(f, script=q["text"], lang=CODE[J["language"]], model=J.get("ears", "medium")); c = F.get("script_check") or {}; p = (F.get("pitch") or {}).get("median_hz"); return dict(file=f, wrong=c.get("error_rate", 1), faults=[x for x in ("wrong", "missing", "extra") for x in c.get(x, [])], pitch=p if isinstance(p, (int, float)) else None, pace=F.get("speaking", {}).get("words_per_s"), clipped=F.get("clipped_runs", 0) or 0, seconds=F["duration_s"], heard=F.get("text", ""))
def main():
    J = json.load(open(sys.argv[1], encoding="utf8")); out = sys.argv[2].replace("\\", "/"); os.makedirs(out, exist_ok=True); T = {q["id"]: [] for q in J["lines"]}; runs = []; todo = J["lines"]
    if J["language"] not in CODE: raise SystemExit(f"This language is not checked here: {J['language']}")
    for n in range(J.get("rounds", 3)):
        runs += record(J, out, todo, n)
        for q in todo: T[q["id"]] += [judge(J, out, q, n, k) for k in range(J.get("takes", 3))]
        todo = [q for q in todo if min(x["wrong"] for x in T[q["id"]]) > LIMIT]
        if not todo: break
    mid = {w: st.median(P) for w in J["voices"] if (P := [x["pitch"] for q in J["lines"] if q["who"] == w for x in T[q["id"]] if x["pitch"]])}; best = {}
    for q in J["lines"]: m = mid.get(q["who"]); best[q["id"]] = min(T[q["id"]], key=lambda x: (x["clipped"] > 0, x["wrong"] > LIMIT, round(x["wrong"], 2), abs(x["pitch"] - m) if m and x["pitch"] else 999))
    rep = dict(language=J["language"], ok=not todo, not_right=[q["id"] for q in todo], best=best, takes=T, runs=runs, listened="No. Words, level, pitch and pace were measured; nobody judged the acting."); json.dump(rep, open(f"{out}/voices.json", "w", encoding="utf8"), indent=1, ensure_ascii=False)
    for q in J["lines"]: b = best[q["id"]]; print("ok  " if b["wrong"] <= LIMIT else "FAIL", q["id"], q["who"], f"wrong {b['wrong']:.0%}", f"{b['pitch']} Hz, {b['pace']} words/s, {b['seconds']} s,", f"{len(T[q['id']])} takes |", b["heard"])
    sys.exit(0 if rep["ok"] else 1)
if __name__ == "__main__": main()
