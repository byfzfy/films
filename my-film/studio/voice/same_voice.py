"""How much each take sounds like the reference speaker (Chatterbox voice encoder, cosine), CPU.
  D:/studio/venvs/tts/Scripts/python studio/voice/same_voice.py <reference.wav> <out.json> <wav...>"""
import glob, json, os, sys
os.environ.setdefault("HF_HOME", "D:/studio/hf"); os.environ["HF_HUB_OFFLINE"] = "1"
import librosa, numpy as np, torch
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file
from chatterbox.models.voice_encoder import VoiceEncoder
ve = VoiceEncoder(); ve.load_state_dict(load_file(hf_hub_download("ResembleAI/chatterbox", "ve.safetensors"))); ve.eval()
def e(p): y, _ = librosa.load(p, sr=16000); v = ve.embeds_from_wavs([y], sample_rate=16000).mean(0); return v / np.linalg.norm(v)
r = e(sys.argv[1]); F = [q for a in sys.argv[3:] for q in sorted(glob.glob(a))]; o = {q.replace("\\", "/"): round(float(e(q) @ r), 3) for q in F}; json.dump(o, open(sys.argv[2], "w"), indent=1); print(json.dumps(o, indent=1))
