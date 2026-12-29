# Voice for the "gate" Short (Kokoro, offline). Run: tools/piper/venv/Scripts/python scripts/make-gate-voice.py
import os, soundfile as sf
from kokoro_onnx import Kokoro
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "out", "gate-voice"); os.makedirs(OUT, exist_ok=True)
k = Kokoro(os.path.join(ROOT, "tools/kokoro/kokoro-v1.0.int8.onnx"), os.path.join(ROOT, "tools/kokoro/voices-v1.0.bin"))
N = ("bm_george", 1.07)
LINES = [
 ("n0", N, "Every flame casts a shadow. This boy climbed a thousand stairs to escape his."),
 ("n1", N, "You see, the shadow never chased him. It waited."),
 ("n2", N, "Step ten, it was the size of a boy. Step one hundred, a house."),
 ("n3", N, "Every time he slowed down, it whispered. And every whisper made it taller."),
 ("n4", N, "By step four hundred, he was crawling. The shadow filled the whole tower."),
 ("n5", N, "Then his lantern flickered."),
 ("n6", N, "Here is what nobody tells you. A shadow cannot exist without light."),
 ("n7", N, "So he stopped running. He turned around, and burned brighter."),
 ("n8", N, "The shadow shrank with every step. The brighter he burned, the less room it had."),
 ("n9", N, "At the top, there was no door. Only a sunrise."),
 ("n10", N, "The shadow was never the enemy. It was proof he carried a light."),
 ("e0", ("am_onyx", 0.8), "Rest."),
 ("e1", ("am_onyx", 0.8), "Give up."),
 ("e2", ("am_onyx", 0.8), "Nobody is watching."),
]
for name, (v, sp), text in LINES:
    s, sr = k.create(text, voice=v, speed=sp, lang="en-gb" if v.startswith("b") else "en-us")
    sf.write(os.path.join(OUT, name + ".wav"), s, sr)
    print(name, round(len(s) / sr, 2), "s")
