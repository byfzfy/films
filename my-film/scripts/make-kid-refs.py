"""Kid reference voices for Chatterbox, made only from our own Kokoro speech (Apache 2.0): speak slowly, then play faster.
Raising pitch and mouth size together sounds like a smaller person, not a chipmunk.  tools/piper/venv/Scripts/python scripts/make-kid-refs.py"""
import os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); k = Kokoro(f"{R}/tools/kokoro/kokoro-v1.0.int8.onnx", f"{R}/tools/kokoro/voices-v1.0.bin")
T = "Wait, really? That is so cool! I ran all the way here, and I didn't even stop. Can we go again tomorrow? Please? I promise I'll be good this time. Mom said it was okay."
for name, voice, up in (("kid", "af_nova", 1.13), ("kidb", "am_puck", 1.42), ("kidc", "af_kore", 1.1), ("mia", "af_heart", 1.3), ("miab", "af_sky", 1.32)):
    y, sr = k.create(T, voice=voice, speed=1.02 / up, lang="en-us"); n = int(len(y) / up); z = np.interp(np.arange(n) * up, np.arange(len(y)), y).astype(np.float32); sf.write(f"D:/studio/voice/ref/life-{name}.wav", z, sr); print(name, voice, round(n / sr, 1), "s")
