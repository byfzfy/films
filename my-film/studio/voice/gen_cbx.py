"""Takes with Chatterbox (MIT) cloning our own designed reference clip.
  D:/studio/venvs/tts/Scripts/python studio/voice/gen_cbx.py <script.json> <outdir> <takes> [ids]"""
import json, os, sys, time
os.environ.setdefault("HF_HOME", "D:/studio/hf"); os.environ["HF_HUB_OFFLINE"] = "1"
import soundfile as sf, torch
from chatterbox.tts import ChatterboxTTS
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + "/director.json", encoding="utf8")); S = json.load(open(sys.argv[1], encoding="utf8")); out, takes = sys.argv[2], int(sys.argv[3]); ids = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(out, exist_ok=True); m = ChatterboxTTS.from_pretrained(device="cuda")
for g in S["segments"]:
    if ids and g["id"] not in ids: continue
    ex, cfg, temp = D["moods"][g["mood"]]["cbx"]; t = time.time(); L = []
    for k in range(takes):
        p = f"{out}/{g['id']}_t{k}.wav"
        if os.path.exists(p): continue
        torch.manual_seed(500 + int(g["id"][1:]) * 11 + k); w = m.generate(" ".join(g["lines"]), audio_prompt_path=D["reference"], exaggeration=ex, cfg_weight=cfg, temperature=temp); sf.write(p, w.squeeze(0).cpu().numpy(), m.sr); L.append(round(w.shape[-1] / m.sr, 1))
    print(g["id"], g["mood"], L, f"{time.time() - t:.0f}s", flush=True)
