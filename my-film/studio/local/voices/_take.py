"""Runs in the voice environment (D:/studio/venvs/qwen), called by say.py. Reads the lines on stdin, writes the takes."""
import json, os, sys, time
os.environ.setdefault("HF_HOME", "D:/studio/hf"); os.environ["HF_HUB_OFFLINE"] = "1"
import torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
J = json.load(sys.stdin); m = Qwen3TTSModel.from_pretrained("D:/studio/models/qwen3tts-voicedesign", device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa")
for q in J["lines"]:
    n = q["takes"]; t = time.time(); torch.manual_seed(q["seed"])
    W, sr = m.generate_voice_design(text=[q["say"]] * n, instruct=[q["act"]] * n, language=[J["language"]] * n, non_streaming_mode=True, max_new_tokens=int(150 + 14 * len(q["say"].split()) * 1.5 + 100))
    for k, y in enumerate(W): sf.write(f"{J['out']}/{q['id']}_r{q['round']}t{k}.wav", y, sr)
    print(json.dumps(dict(id=q["id"], takes=[round(len(y) / sr, 2) for y in W], seconds=round(time.time() - t, 1), gb=round(torch.cuda.max_memory_allocated() / 1e9, 1))), flush=True)
