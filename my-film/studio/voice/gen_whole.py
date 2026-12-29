"""Whole-story takes: the narrator performs the full script in one go, so the voice stays the same person from the first word to the last.
  D:/studio/venvs/qwen/Scripts/python studio/voice/gen_whole.py <script.json> <outdir> <takes> [parts=1] [first take number]
parts=2 or 3 splits the story into that many continuous performances.  Then cut the takes into segments with studio/voice/cut_whole.py."""
import json, os, sys, time
os.environ.setdefault("HF_HOME", "D:/studio/hf"); HERE = os.path.dirname(os.path.abspath(__file__))
import torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
S = json.load(open(sys.argv[1], encoding="utf8")); out = sys.argv[2]; n = int(sys.argv[3]); parts = int(sys.argv[4]) if len(sys.argv) > 4 else 1; k0 = int(sys.argv[5]) if len(sys.argv) > 5 else 0; D = json.load(open(f"{HERE}/director.json", encoding="utf8")); os.makedirs(out, exist_ok=True)
BATCH = int(os.environ.get("TAKES_AT_ONCE", 3)); G = [g for g in S["segments"] if g.get("who", "narrator") == "narrator"]; words = [sum(len(l.split()) for l in g["lines"]) for g in G]; tot = sum(words); cut = [0]; acc = 0
for i, w in enumerate(words):
    acc += w
    if len(cut) < parts and acc >= tot * len(cut) / parts: cut.append(i + 1)
cut.append(len(G)); m = Qwen3TTSModel.from_pretrained("D:/studio/models/qwen3tts-voicedesign", device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa")
for p in range(parts):
    g = G[cut[p]:cut[p + 1]]; text = "\n\n".join(" ".join(q["lines"]) for q in g); arc = " Then ".join(f"{q['mood']}: {D['moods'][q['mood']]['say']}" for q in g); ins = D["identity"] + " He " + S.get("style", "performs a short dramatic story") + " in one continuous take at a brisk, gripping pace, always the same voice, with real acting and short natural pauses. The performance moves through these feelings in order. " + arc
    json.dump([q["id"] for q in g], open(f"{out}/w{parts}{p}.json", "w")); todo = [k for k in range(k0, k0 + n) if not os.path.exists(f"{out}/w{parts}{p}_t{k}.wav")]
    for b in (todo[i:i + BATCH] for i in range(0, len(todo), BATCH)):  # several takes at the same time: the card is hardly busy with one
        t = time.time(); torch.manual_seed(1000 + 77 * b[0] + p); w, sr = m.generate_voice_design(text=[text] * len(b), instruct=[ins] * len(b), language=["English"] * len(b), non_streaming_mode=True, max_new_tokens=1400)
        for k, y in zip(b, w): sf.write(f"{out}/w{parts}{p}_t{k}.wav", y, sr)
        print(f"part {p} takes {b}: {[round(len(y) / sr, 1) for y in w]} s audio in {time.time() - t:.0f}s, peak {torch.cuda.max_memory_allocated() / 1e9:.1f} GB", flush=True)
