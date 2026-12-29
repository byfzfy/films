# Natural, expressive voices made offline with Kokoro (open-source, Apache 2.0 licence: fine for YouTube).
# Setup (once): tools/piper/venv/Scripts/python -m pip install kokoro-onnx soundfile
#               model files in tools/kokoro (kokoro-v1.0.int8.onnx, voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx releases)
# Run:          tools/piper/venv/Scripts/python scripts/make-kokoro.py [prefix]   -> out/speech/*.wav
#               then  bash scripts/speech-post.sh  and copy out/speech-tmp/*.wav to public/voice/
import os
import sys

import soundfile as sf
from kokoro_onnx import Kokoro

ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "out", "speech")

# role -> (kokoro voice, speed). File names: *-n-* narrator, *-h-* hero (Ember), *-e-* Echo.
ROLES = {
    "narrator": ("bm_george", 0.92),
    "hero": ("am_puck", 1.0),
    "echo": ("am_onyx", 0.8),
    "kid": ("af_sky", 1.08),
}

LINES = [
    # FAR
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
    # Return by Death, 10-second teaser
    ("rbd-n-0", "He has died forty seven times."),
    ("rbd-h-ok", "Okay. Not this time."),
    ("rbd-n-1", "But he remembers every death."),
    ("rbd-h-easy", "Ha! Easy."),
    ("rbd-h-uhoh", "Wait, what?"),
    ("rbd-e-again", "Again."),
    # AGAIN, full film
    ("ag-n-0", "He has died forty seven times."),
    ("ag-n-1", "It started with one night."),
    ("ag-e-again1", "Again."),
    ("ag-h-what", "What... was that?"),
    ("ag-h-missed", "Ha! Missed me!"),
    ("ag-h-yes", "Yes! I did it!"),
    ("ag-e-again2", "Again."),
    ("ag-n-2", "Every death, he learned."),
    ("ag-n-3", "Every death, it grew."),
    ("ag-e-cantwin", "You can't win."),
    ("ag-h-ugh", "Ugh. Again."),
    ("ag-n-4", "Forty seven deaths. Still no way out."),
    ("ag-e-stop", "Just stop."),
    ("ag-h-why", "Why won't it end?"),
    ("ag-h-ok", "Okay. Not this time."),
    ("ag-n-5", "But he remembers every death."),
    ("ag-h-easy", "Ha! Easy."),
    ("ag-h-what2", "Wait, what?"),
    ("ag-h-no", "No, no, no!"),
    ("ag-e-notyou", "Not you."),
    ("ag-h-never", "It was never about me."),
    ("ag-h-look", "Hey! Look out!"),
    ("ag-h-gotcha", "Gotcha."),
    ("ag-k-thanks", "Thank you, mister!"),
    ("ag-e-finally", "Finally."),
    ("ag-n-6", "Some loops end when you stop saving yourself."),
]


def role_of(name: str) -> str:
    if "-e-" in name:
        return "echo"
    if "-k-" in name:
        return "kid"
    if "-h-" in name:
        return "hero"
    return "narrator"


prefix = sys.argv[1] if len(sys.argv) > 1 else ""
os.makedirs(OUT, exist_ok=True)
k = Kokoro(os.path.join(ROOT, "tools", "kokoro", "kokoro-v1.0.int8.onnx"), os.path.join(ROOT, "tools", "kokoro", "voices-v1.0.bin"))
for name, text in LINES:
    if prefix and not name.startswith(prefix):
        continue
    voice, speed = ROLES[role_of(name)]
    samples, sr = k.create(text, voice=voice, speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    sf.write(os.path.join(OUT, name + ".wav"), samples, sr)
    print("wrote", name, f"{len(samples) / sr:.2f}s")
