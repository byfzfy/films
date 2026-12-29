"""Life film voices with Chatterbox (MIT, offline, GPU). Identity comes from our own Kokoro reference clips
D:/studio/voice/ref/life-<role>.wav (never a real person's voice). Emotion is read from the scene the line belongs to.

  D:/studio/venvs/tts/Scripts/python scripts/make-life-cbx.py out/life-cast.json D:/studio/voice/life/cbx [--takes 2] [--only n000,b012] [--ref narrator=narrator2]
Writes <out>/<id>_t<k>.wav. Pick winners with scripts/life-pick.py.
"""
import json
import os
import sys
import time

os.environ.setdefault("HF_HOME", "D:/studio/hf")
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

import soundfile as sf  # noqa: E402
import torch  # noqa: E402
from chatterbox.tts import ChatterboxTTS  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
REF = "D:/studio/voice/ref/life-{}.wav"
# emotion -> (exaggeration, cfg_weight, temperature)
EMO = {
    "calm": (0.42, 0.5, 0.7),
    "warm": (0.55, 0.42, 0.75),
    "sad": (0.6, 0.32, 0.78),
    "happy": (0.7, 0.45, 0.8),
    "determined": (0.65, 0.4, 0.78),
    "fear": (0.8, 0.35, 0.8),
    "urgent": (0.85, 0.32, 0.8),
    "anger": (0.9, 0.3, 0.8),
}
MOOD2EMO = {"cry": "sad", "sad": "sad", "tired": "sad", "sleep": "calm", "grit": "determined", "focus": "determined",
            "happy": "happy", "smile": "warm", "grin": "happy", "smirk": "warm", "shock": "fear", "angry": "anger", "calm": "calm"}


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def main():
    cast = json.load(open(sys.argv[1], encoding="utf8"))
    out = sys.argv[2]
    takes = int(arg("--takes", "2"))
    only = set(arg("--only", "").split(",")) - {""}
    refmap = dict(p.split("=") for p in arg("--ref", "").split(",") if "=" in p)
    scenes = json.load(open(os.path.join(ROOT, "src/films/life/scenes.json"), encoding="utf8"))
    os.makedirs(out, exist_ok=True)
    model = ChatterboxTTS.from_pretrained(device="cuda")
    for ln in cast["lines"]:
        if only and ln["id"] not in only:
            continue
        i = int(ln["id"][1:])
        sc = scenes[i] if i < len(scenes) else {}
        role = ln["role"]
        if ln["id"].startswith("c"):
            emo = "warm"
        elif ln["id"].startswith("b"):
            who = sc.get("b", [role])[0]
            mood = next((a[5] for a in sc.get("a", []) if a[0] == who), "calm")
            emo = MOOD2EMO.get(mood, "calm")
        else:  # narrator: calm by default, colour from the scene
            moods = [a[5] for a in sc.get("a", [])]
            emo = "sad" if any(m in ("cry", "sad") for m in moods) else "determined" if sc.get("flash") or sc.get("speed") else "warm" if any(m in ("happy", "smile", "grin") for m in moods) else "calm"
        ex, cfg, temp = EMO[ln.get("emotion", emo)]
        ref = REF.format(refmap.get(role, role))
        for k in range(takes):
            f = os.path.join(out, f"{ln['id']}_t{k}.wav")
            if os.path.exists(f) and "--force" not in sys.argv:
                continue
            torch.manual_seed(2000 + k * 7 + i)
            t1 = time.time()
            wav = model.generate(ln["text"], audio_prompt_path=ref, exaggeration=ex + 0.04 * k, cfg_weight=cfg, temperature=temp)
            sf.write(f, wav.squeeze(0).cpu().numpy(), model.sr)
            print(f"{ln['id']}_t{k} {role:8} {emo:10} {wav.shape[-1] / model.sr:5.2f}s gen {time.time() - t1:4.1f}s", flush=True)
    del model
    torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
