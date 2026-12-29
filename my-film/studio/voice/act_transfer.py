"""The acting of one take in the voice of the permanent character: the sound pattern comes from an acted (design) take, the identity from the character's reference.
  D:/studio/venvs/qwen/Scripts/python studio/voice/act_transfer.py <film> <takes per source> <line,line>     writes <line>-x<n>.wav, scores in takes.json. Choosing is a separate step (listening)."""
import glob, json, os, re, sys, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
film, n, only = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(","); S = json.load(open(f"src/films/{film}/script.json", encoding="utf8")); C = json.load(open(S["voices"], encoding="utf8"))["cast"]; out = f"D:/studio/voice/{film}"; T = f"{out}/takes.json"; R = json.load(open(T, encoding="utf8"))
m = Qwen3TTSModel.from_pretrained("D:/studio/models/qwen3tts-base", device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa"); emb = lambda f: m.create_voice_clone_prompt(ref_audio=f, x_vector_only_mode=True)[0].ref_spk_embedding
E = {w: emb(C[w]["reference"]) for w in {g["who"] for g in S["segments"] if g["id"] in only}}
for g in (g for g in S["segments"] if g["id"] in only):
    k = 0; text = " ".join(g["lines"])
    for src in sorted(glob.glob(f"{out}/{g['id']}-d*.wav")):
        P = m.create_voice_clone_prompt(ref_audio=src, ref_text=text); P[0].ref_spk_embedding = E[g["who"]]; torch.manual_seed(11 + k); W, sr = m.generate_voice_clone(text=[text] * n, language=["English"] * n, voice_clone_prompt=P * n)
        for w in W: f = f"{g['id']}-x{k}.wav"; sf.write(f"{out}/{f}", w, sr); e = emb(f"{out}/{f}").float().flatten(); R[f] = dict(line=g["id"], who=g["who"], sec=round(len(w) / sr, 2), source=os.path.basename(src), like=round(float(torch.cosine_similarity(e, E[g["who"]].float().flatten(), 0)), 3)); print(f, R[f], flush=True); k += 1; json.dump(R, open(T, "w"), indent=1)
json.dump(R, open(T, "w"), indent=1); print("done")
