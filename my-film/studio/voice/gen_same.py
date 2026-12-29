"""The storyteller of a long story, always the same person: every part is spoken from ONE reference recording of our own designed voice.
gen_whole.py invents the voice again for every part (and take): fine for a one-minute story in one piece, but a four minute story in three parts got three different men (heard by two blind listeners, 2026-12-23).
  D:/studio/venvs/qwen/Scripts/python studio/voice/gen_same.py <film> <outdir> <reference.wav> <words of the reference .txt> <takes> [parts=6] [only parts 0,3] [first take=0]
Writes w<parts><p>_t<k>.wav like gen_whole.py, so cut_whole.py works on them, and like.json: how much every take sounds like the reference (same speaker = high)."""
import json, os, sys, time, torch, soundfile as sf
os.environ.setdefault("HF_HOME", "D:/studio/hf")
from qwen_tts import Qwen3TTSModel
film, out, ref, txt, n = *sys.argv[1:5], int(sys.argv[5]); parts = int(sys.argv[6]) if len(sys.argv) > 6 else 6; only = [int(q) for q in sys.argv[7].split(",")] if len(sys.argv) > 7 and sys.argv[7] != "all" else range(parts); k0 = int(sys.argv[8]) if len(sys.argv) > 8 else 0
S = json.load(open(f"src/films/{film}/script.json", encoding="utf8")); G = [g for g in S["segments"] if g.get("who", "narrator") == "narrator"]; w_ = [sum(len(l.split()) for l in g["lines"]) for g in G]; cut = [0]; acc = 0; os.makedirs(out, exist_ok=True)
for i, w in enumerate(w_):
    acc += w
    if len(cut) < parts and acc >= sum(w_) * len(cut) / parts: cut.append(i + 1)
cut.append(len(G)); m = Qwen3TTSModel.from_pretrained("D:/studio/models/qwen3tts-base", device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa"); P = m.create_voice_clone_prompt(ref_audio=ref, ref_text=open(txt, encoding="utf8").read().strip()); E = P[0].ref_spk_embedding.float().flatten(); LK = f"{out}/like.json"; R = json.load(open(LK)) if os.path.exists(LK) else {}
for p in only:
    g = G[cut[p]:cut[p + 1]]; json.dump([q["id"] for q in g], open(f"{out}/w{parts}{p}.json", "w")); todo = [k for k in range(k0, k0 + n) if not os.path.exists(f"{out}/w{parts}{p}_t{k}.wav")]
    for i in range(0, len(todo), 3):
        b = todo[i:i + 3]; t = time.time(); torch.manual_seed(500 + 77 * b[0] + p); text = "\n\n".join(" ".join(q.get("say_lines") or q["lines"]) for q in g); W, sr = m.generate_voice_clone(text=[text] * len(b), language=["English"] * len(b), voice_clone_prompt=P * len(b), non_streaming_mode=True, max_new_tokens=1400)
        for k, y in zip(b, W): f = f"w{parts}{p}_t{k}"; sf.write(f"{out}/{f}.wav", y, sr); e = m.create_voice_clone_prompt(ref_audio=f"{out}/{f}.wav", x_vector_only_mode=True)[0].ref_spk_embedding.float().flatten(); R[f] = round(float(torch.cosine_similarity(e, E, 0)), 3)
        json.dump(R, open(LK, "w"), indent=1); print(f"part {p} {[q['id'] for q in g]} takes {b}: {[round(len(y) / sr, 1) for y in W]} s, like {[R[f'w{parts}{p}_t{k}'] for k in b]}, {time.time() - t:.0f}s, peak {torch.cuda.max_memory_allocated() / 1e9:.1f} GB", flush=True)
