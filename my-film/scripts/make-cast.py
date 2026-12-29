# Character voices for stickman rivalry Shorts, made offline with Kokoro (Apache 2.0, YouTube-safe).
# Reads a cast file (JSON) and writes one WAV per line to out/speech/, then run: bash scripts/speech-post.sh
#
#   tools/piper/venv/Scripts/python scripts/make-cast.py src/films/<name>/cast.json
#
# cast.json:
# {
#   "prefix": "dis",
#   "roles": { "ego": ["am_puck", 1.08], "anger": ["am_fenrir", 1.0] },   # optional, overrides DEFAULT_ROLES
#   "lines": [ { "id": "ego-1", "role": "ego", "text": "Too easy." } ]
# }
# Output names: <prefix>-<id>.wav. Spell numbers as words. Keep each line 1 to 3 seconds (8 words max).
import json
import os
import sys

import soundfile as sf
from kokoro_onnx import Kokoro

ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "out", "speech")

# Trait cast used by the rivalry format (the reference Shorts give each trait its own voice).
DEFAULT_ROLES = {
    "narrator": ["bm_george", 0.92],
    "ego": ["am_puck", 1.06],  # cocky, quick, showing off
    "anger": ["am_fenrir", 0.98],  # heavy, clipped
    "discipline": ["am_michael", 0.94],  # calm, low, few words
    "talent": ["bm_fable", 1.02],  # breezy, bored
    "lust": ["af_bella", 1.0],  # dreamy
    "shadow": ["am_onyx", 0.8],  # the hidden rival / inner voice, slow
    "crowd": ["af_heart", 1.05],
}


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__ or "usage: make-cast.py cast.json")
        sys.exit(1)
    with open(sys.argv[1], encoding="utf8") as fh:
        cast = json.load(fh)
    roles = {**DEFAULT_ROLES, **cast.get("roles", {})}
    prefix = cast.get("prefix", "cast")
    os.makedirs(OUT, exist_ok=True)
    k = Kokoro(os.path.join(ROOT, "tools", "kokoro", "kokoro-v1.0.int8.onnx"), os.path.join(ROOT, "tools", "kokoro", "voices-v1.0.bin"))
    for line in cast["lines"]:
        voice, speed = roles[line["role"]]
        samples, sr = k.create(line["text"], voice=voice, speed=float(line.get("speed", speed)), lang="en-us")
        path = os.path.join(OUT, f"{prefix}-{line['id']}.wav")
        sf.write(path, samples, sr)
        print(f"{path}  {len(samples) / sr:.2f}s  [{line['role']}:{voice}]  {line['text']}")


if __name__ == "__main__":
    main()
