"""Auditions for a permanent character voice with Qwen3-TTS VoiceDesign.  Every candidate says the same lines in one take.
  D:/studio/venvs/qwen/Scripts/python studio/voice/cast_design.py <voices.json> <outdir> <takes> [character,character]"""
import json, os, sys, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
J = json.load(open(sys.argv[1], encoding="utf8"))["cast"]; out, n = sys.argv[2], int(sys.argv[3]); only = sys.argv[4].split(",") if len(sys.argv) > 4 else list(J); os.makedirs(out, exist_ok=True)
m = Qwen3TTSModel.from_pretrained("D:/studio/models/qwen3tts-voicedesign", device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa")
for c in only:
    for k, idn in J[c].get("candidates", {}).items():
        todo = [i for i in range(n) if not os.path.exists(f"{out}/{c}-{k}{i}.wav")]
        if not todo: continue
        t = time.time(); torch.manual_seed(77 + 13 * todo[0] + sum(map(ord, c + k))); W, sr = m.generate_voice_design(text=[J[c]["audition"]] * len(todo), language=["English"] * len(todo), instruct=[f"{idn} {J[c]['act']}"] * len(todo))
        for i, w in zip(todo, W): sf.write(f"{out}/{c}-{k}{i}.wav", w, sr)
        print(c, k, [round(len(w) / sr, 1) for w in W], f"{time.time() - t:.0f}s", flush=True)
