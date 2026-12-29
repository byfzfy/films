# Natural voices made offline with Piper (open source) and public-domain / CC0 voice models.
# Setup (once):  python -m venv tools/piper/venv  &&  tools/piper/venv/Scripts/python -m pip install piper-tts
#                voices in tools/piper/voices (en_US-norman/john/bryce-medium, all public domain)
# Run:           tools/piper/venv/Scripts/python scripts/make-piper.py   -> out/speech/*.wav
#                then  bash scripts/speech-post.sh  and copy out/speech-tmp/*.wav to public/voice/
import os
import wave

from piper import PiperVoice, SynthesisConfig

ROOT = os.path.join(os.path.dirname(__file__), "..")
VOICES_DIR = os.path.join(ROOT, "tools", "piper", "voices")
OUT = os.path.join(ROOT, "out", "speech")

# role -> (voice model, length_scale: >1 slower)
ROLES = {
    "narrator": ("en_US-norman-medium", 1.08),
    "hero": ("en_US-john-medium", 1.0),
    "echo": ("en_US-bryce-medium", 1.25),
}

# file names: *-n-* narrator, *-h-* hero, *-e-* echo
LINES = [
    ("far-n-0", "March, twenty eleven."),
    ("far-n-1", "One direction. No turning."),
    ("far-n-2", "One year. Still walking."),
    ("far-n-3", "One thousand days. No finish line."),
    ("far-n-4", "Strangers gave. He kept walking."),
    ("far-n-5", "One more block."),
    ("far-n-6", "Ten years gone."),
    ("far-n-7", "The world starts to break."),
    ("far-n-8", "The Far Lands."),
    ("far-n-9", "March twenty eleven, to October fourth, twenty twenty five."),
    ("far-n-10", "Fourteen and a half years."),
    ("far-n-11", "Guinness world record."),
    ("far-n-12", "Raised for charity."),
    ("far-n-13", "True story. Kurt J Mac."),
    ("far-e-turn", "Turn back."),
    ("far-e-nobody", "Nobody is watching."),
    ("rbd-n-0", "What if you could return by death?"),
    ("rbd-n-1", "This time, he remembers."),
    ("rbd-e-again", "Again."),
    ("rbd-h-wait", "Wait. I was dead?"),
]


def role_of(name: str) -> str:
    if "-e-" in name:
        return "echo"
    if "-h-" in name:
        return "hero"
    return "narrator"


os.makedirs(OUT, exist_ok=True)
loaded = {}
for name, text in LINES:
    model, scale = ROLES[role_of(name)]
    if model not in loaded:
        loaded[model] = PiperVoice.load(os.path.join(VOICES_DIR, model + ".onnx"))
    with wave.open(os.path.join(OUT, name + ".wav"), "wb") as w:
        loaded[model].synthesize_wav(text, w, syn_config=SynthesisConfig(length_scale=scale))
    print("wrote", name)
