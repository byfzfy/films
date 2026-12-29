"""Records the lines of a dialogue film with the permanent cast voices.
  D:/studio/venvs/qwen/Scripts/python studio/voice/cast_lines.py <film> design|clone <takes> [line,line]
design = the character's written voice plus how this line is acted; clone = from our own reference recording. Every take gets a likeness score to the reference (same speaker = high).
Takes go to D:/studio/voice/<film>/<line>-<d|c><n>.wav, scores to takes.json. Choosing is a separate step (listening)."""
import json, os, sys, time, torch, numpy as np, soundfile as sf
from qwen_tts import Qwen3TTSModel
film, how, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); only = sys.argv[4].split(",") if len(sys.argv) > 4 else None; S = json.load(open(f"src/films/{film}/script.json", encoding="utf8")); C = json.load(open(S.get("voices", "studio/series/mommy/voices.json"), encoding="utf8"))["cast"]; out = f"D:/studio/voice/{film}"; os.makedirs(out, exist_ok=True); T = f"{out}/takes.json"; R = json.load(open(T)) if os.path.exists(T) else {}
NR = int(os.environ.get("TAKE_ROUND", 0)); load = lambda k: Qwen3TTSModel.from_pretrained(f"D:/studio/models/qwen3tts-{k}", device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa"); L = [g for g in S["segments"] if g.get("who", "") in C and (not only or g["id"] in only)]
def keep(g, tag, W, sr):
    for i, w in enumerate(W): f = f"{g['id']}-{tag}{i + NR * n}.wav"; sf.write(f"{out}/{f}", w, sr); R[f] = dict(line=g["id"], who=g["who"], sec=round(len(w) / sr, 2)); print(f, R[f]["sec"], flush=True)
if how == "design":
    m = load("voicedesign")
    for g in L: v = C[g["who"]]; torch.manual_seed(31 + 1000 * NR + sum(map(ord, g["id"]))); keep(g, "d", *m.generate_voice_design(text=[g.get("say") or " ".join(g["lines"])] * n, language=["English"] * n, instruct=[v["candidates"][v["chosen"]] + " " + g["act"]] * n))
else:
    m = load("base"); P = {k: m.create_voice_clone_prompt(ref_audio=v["reference"], ref_text=v["reference_text"]) for k, v in C.items() if v.get("reference")}
    for g in L: torch.manual_seed(7 + 1000 * NR + sum(map(ord, g["id"]))); keep(g, "c", *m.generate_voice_clone(text=[g.get("say") or " ".join(g["lines"])] * n, language=["English"] * n, voice_clone_prompt=P[g["who"]] * n))
    E = {k: p[0].ref_spk_embedding.float().flatten() for k, p in P.items()}
    for f, r in R.items(): e = m.create_voice_clone_prompt(ref_audio=f"{out}/{f}", x_vector_only_mode=True)[0].ref_spk_embedding.float().flatten(); r["like"] = round(float(torch.cosine_similarity(e, E[r["who"]], 0)), 3)
json.dump(R, open(T, "w"), indent=1); print("done", len(R))
