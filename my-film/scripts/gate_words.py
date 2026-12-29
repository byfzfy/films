import json, glob, os, sys
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8")
out = {}
for f in sorted(glob.glob("public/voice/gate-*.wav")):
    name = os.path.basename(f)[5:-4]
    segs, info = m.transcribe(f, word_timestamps=True, language="en")
    words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
    out[name] = {"dur": round(info.duration, 3), "words": words}
    print(name, round(info.duration, 2), " ".join(w["w"] for w in words))
json.dump(out, open("src/films/gate/words.json", "w"), indent=1)
