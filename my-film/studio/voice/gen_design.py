"""Takes with Qwen3-TTS VoiceDesign: same identity text every time, only the performance direction changes.
  D:/studio/venvs/qwen/Scripts/python studio/voice/gen_design.py <script.json> <outdir> <takes> [ids]"""
import json, os, sys, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + "/director.json", encoding="utf8")); S = json.load(open(sys.argv[1], encoding="utf8")); out, takes = sys.argv[2], int(sys.argv[3]); ids = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(out, exist_ok=True)
m = Qwen3TTSModel.from_pretrained("D:/studio/models/qwen3tts-voicedesign", device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa")
for g in S["segments"]:
    if ids and g["id"] not in ids: continue
    todo = [k for k in range(takes) if not os.path.exists(f"{out}/{g['id']}_t{k}.wav")]
    if not todo: continue
    text = " ".join(g["lines"]); t = time.time(); torch.manual_seed(1000 + int(g["id"][1:]) * 17 + todo[0]); W, sr = m.generate_voice_design(text=[text] * len(todo), language=["English"] * len(todo), instruct=[D["identity"] + " Performance: " + D["moods"][g["mood"]]["say"]] * len(todo), max_new_tokens=600)
    for k, w in zip(todo, W): sf.write(f"{out}/{g['id']}_t{k}.wav", w, sr)
    print(g["id"], g["mood"], [round(len(w) / sr, 1) for w in W], f"{time.time() - t:.0f}s, peak {torch.cuda.max_memory_allocated() / 1e9:.1f} GB", flush=True)
