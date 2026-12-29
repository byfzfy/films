"""Records a story that has a narrator AND characters.  python -X utf8 studio/voice/story_record.py <film> [takes=4] [parts=3]
script.json: every segment has "who" ("narrator" or a name from the film's own voices.json, given as "voices"). Narrator: whole takes (narrate.py). Characters: auditions, a blind listening test, then every line from the chosen voice.
This first step makes the narrator takes and the auditions. Finished files are kept, so it can be stopped and started again."""
import json, os, subprocess, sys
R = os.path.abspath(f"{os.path.dirname(os.path.abspath(__file__))}/../.."); os.chdir(R); sys.path.insert(0, "studio/tools"); from models import gpu; from doing import doing
film = sys.argv[1]; takes = int(sys.argv[2]) if len(sys.argv) > 2 else 4; parts = int(sys.argv[3]) if len(sys.argv) > 3 else 3; S = json.load(open(f"src/films/{film}/script.json", encoding="utf8")); QW, AU = "D:/studio/venvs/qwen/Scripts/python", "D:/studio/venvs/audio/Scripts/python"; D = f"D:/studio/voice/{film}"; B = f"{D}/whole"; W = 0x08000000
run = lambda *a: subprocess.run(a, check=True, creationflags=W); doing("Recording the voices", film)
have = [k for k in range(takes) if all(os.path.exists(f"{B}/w{parts}{p}_t{k}.wav") for p in range(parts))]
with gpu("qwen3-tts-voicedesign"):
    if len(have) < takes: run(QW, "studio/voice/gen_whole.py", f"src/films/{film}/script.json", B, str(takes), str(parts), "0")
    if S.get("voices"): run(QW, "studio/voice/cast_design.py", S["voices"], f"{D}/audition", "3")
run(AU, "-I", "studio/voice/cut_whole.py", film)
if S.get("voices"): run(AU, "studio/voice/cast_check.py", S["voices"], f"{D}/audition")
